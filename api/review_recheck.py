"""Re-check of the Review: Identify Scene cases nobody could resolve (v0.266.0).

A scene without a provider id that the user put on "Later" or "Dismissed" is asked again from time to time: has a provider an entry for the file now?
Two kinds of hit, neither assigns anything:
  exact    -- a hash of the file (OSHASH / MD5 / PHASH, distance 0) is registered at the provider scene
  similar  -- only the picture hash is close: maybe a re-encode, to be checked by the user
A hit that was not reported before puts the scene back on "Open". What was reported stays in `review_hit.seen`, so the same candidate never brings it
back a second time.
"""
import json
import logging
import threading
import time

import history
import scene_compare
import shared_fingerprint
from library_import import _with_retry

logger = logging.getLogger(__name__)

BATCH = 40
DELAY = 0.5
RESULT_KEY = "review_recheck_result"

_lock = threading.Lock()
STATE = {"running": False, "done": 0, "total": 0}

QUERY = """query($t: [ID!]) { findScenes(scene_filter: {tags: {value: $t, modifier: INCLUDES}}, filter: {per_page: -1, sort: "id"}) {
    scenes { id title stash_ids { stash_id } files { path duration fingerprints { type value } } } } }"""


def last_result(db):
    with db.connect() as conn:
        r = conn.execute("SELECT value FROM maintenance_state WHERE key = ?", (RESULT_KEY,)).fetchone()
    return json.loads(r["value"]) if r else None


def _candidates(compare):
    """[(scene, [(ALGORITHM, hash)])] -- tagged, no provider id, marked later or dismissed."""
    stash = compare.get_stash()
    tag_id = stash.find_tag_id(compare.REVIEW_TAG)
    if not tag_id:
        return []
    marks = scene_compare.review_marks(compare.db)
    out = []
    for sc in stash._graphql(QUERY, {"t": [str(tag_id)]})["findScenes"]["scenes"]:
        if sc["stash_ids"] or sc["id"] not in marks or not sc["files"]:
            continue
        fps = [(x["type"].upper(), x["value"]) for x in sc["files"][0]["fingerprints"] if x["type"] in ("oshash", "phash", "md5") and x["value"]]
        if fps:
            out.append((sc, fps))
    return out


def _classify(client, fps, found):
    exact, near = shared_fingerprint.split_exact(client, fps, found, None)
    return [(f, "exact") for f in exact] + [(f, "similar") for f in near]


def _lookup(compare, todo, progress):
    """{scene id: [match]} from every configured provider, and the number of failed lookups."""
    imp = compare.get_importer()
    hits, errors = {}, 0

    def add(sid, provider, client, pairs):
        nonlocal errors
        if not pairs:
            return
        try:
            seconds = client.scene_durations([f["id"] for f, _ in pairs]) if hasattr(client, "scene_durations") else {}
        except Exception:  # noqa: BLE001
            logger.exception("review re-check: lengths from %s failed", provider)
            seconds, errors = {}, errors + 1
        for f, kind in pairs:
            hits.setdefault(sid, []).append({"id": f["id"], "title": f.get("title"), "provider": provider, "provider_name": imp.name_of(provider),
                                             "kind": kind, "seconds": seconds.get(f["id"]), "url": compare._provider_url(provider, f["id"])})

    boxes = list(imp.boxes())
    for box, client in boxes:  # stash-box protocol: many files per request; its PHASH lookup is a similarity search
        for i in range(0, len(todo), BATCH):
            chunk = todo[i:i + BATCH]
            try:
                found = client.find_scenes_by_fingerprints([[{"hash": h, "algorithm": a} for a, h in fps] for _, fps in chunk])
            except Exception:  # noqa: BLE001
                logger.exception("review re-check: lookup at %s failed", box)
                errors += 1
                continue
            for (sc, fps), matches in zip(chunk, found):
                if matches:
                    add(sc["id"], box, client, _classify(client, fps, matches))
            time.sleep(DELAY)
    tpdb = imp.theporndb
    for sc, fps in todo:  # ThePornDB: one hash per request
        if tpdb is not None:
            sure, maybe = {}, {}
            for algorithm, value in fps:
                if algorithm not in ("OSHASH", "PHASH"):
                    continue  # ThePornDB refuses a lookup by MD5 (HTTP 422)
                try:
                    for m in _with_retry(tpdb.find_scenes_by_hash, value, algorithm):
                        (maybe if algorithm == "PHASH" else sure).setdefault(m["id"], m)
                except Exception:  # noqa: BLE001 -- the other hash of the file is still asked
                    logger.exception("review re-check: ThePornDB %s lookup of scene %s failed", algorithm, sc["id"])
                    errors += 1
                time.sleep(DELAY)
            try:
                pairs = [(m, "exact") for m in sure.values()] + _classify(tpdb, fps, [m for i, m in maybe.items() if i not in sure])
                add(sc["id"], "theporndb", tpdb, pairs)
            except Exception:  # noqa: BLE001
                logger.exception("review re-check: ThePornDB candidates of scene %s failed", sc["id"])
                errors += 1
        progress()
    return hits, errors


def _is_new(match, seen):
    key = f"{match['provider']}:{match['id']}"
    if key in seen:
        return False
    return match["kind"] == "exact" or f"~{key}" not in seen


def run(compare, dry_run=False):
    """One pass. `dry_run` asks the providers but writes nothing. Returns {"checked", "exact", "similar", "errors", "hits", "dry_run", "at"}."""
    if not _lock.acquire(blocking=False):
        return {"skipped": True, "reason": "a re-check is already running"}
    try:
        STATE.update(running=True, done=0, total=0)
        todo = _candidates(compare)
        STATE["total"] = len(todo)

        def progress():
            STATE["done"] += 1

        hits, errors = _lookup(compare, todo, progress) if todo else ({}, 0)
        db = compare.db
        out = []
        for sc, _ in todo:
            matches = hits.get(sc["id"]) or []
            seen = scene_compare.hit_seen(db, sc["id"])
            new = [m for m in matches if _is_new(m, seen)]
            if not new:
                continue
            kind = "exact" if any(m["kind"] == "exact" for m in new) else "similar"
            title = sc["title"] or sc["files"][0]["path"].rsplit("/", 1)[-1]
            out.append({"scene_id": sc["id"], "title": title, "kind": kind})
            if not dry_run:
                seen |= {("" if m["kind"] == "exact" else "~") + f"{m['provider']}:{m['id']}" for m in new}
                scene_compare.hit_store(db, sc["id"], sorted(new, key=lambda m: m["kind"] != "exact"), seen)
                scene_compare.set_review_mark(db, sc["id"], None)
        result = {"checked": len(todo), "exact": sum(1 for h in out if h["kind"] == "exact"), "similar": sum(1 for h in out if h["kind"] == "similar"),
                  "errors": errors, "hits": out, "dry_run": dry_run, "at": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())}
        if not dry_run:
            with db.connect() as conn:
                conn.execute("INSERT INTO maintenance_state (key, value) VALUES (?, ?) ON CONFLICT(key) DO UPDATE SET value = excluded.value",
                             (RESULT_KEY, json.dumps(result, ensure_ascii=False)))
            if out:
                history.add("info", "history", "compare", f"Review re-check: {result['exact']} scene(s) with a new exact match, {result['similar']} with a "
                            f"possible one (re-encode?) are back on Open", details={"scenes": [h["scene_id"] for h in out]})
        STATE["result"] = result
        return result
    finally:
        STATE["running"] = False
        _lock.release()
