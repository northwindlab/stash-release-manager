"""Tests of the Dismiss status and the provider re-check of Review: Identify Scene (v0.266.0) with a FAKED Stash and providers, throwaway data dir.
Run:  venv/bin/python scripts/test_review_recheck.py"""
import os
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "api"))
os.environ["DATA_DIR"] = tempfile.mkdtemp()

import review_recheck  # noqa: E402
import scene_compare  # noqa: E402
from db import Database  # noqa: E402

review_recheck.DELAY = 0
FAILS = []
def check(name, cond):  # noqa: E302
    print(("ok   " if cond else "FAIL ") + name)
    if not cond: FAILS.append(name)


IDS = {"1": [], "2": [], "3": [], "4": [], "5": [{"stash_id": "x"}]}  # 4 stays "open" (never marked), 5 has an id


class Stash:
    stashdb_endpoint = "https://stashdb.org/graphql"
    theporndb_endpoint = "https://theporndb.net/graphql"
    def find_tag_id(self, name): return "T"
    def _graphql(self, q, v):
        if "findScene(" in q:
            return {"findScene": {"tags": [{"name": "Review: Identify Scene"}]}}
        return {"findScenes": {"scenes": [{"id": i, "title": f"S{i}", "stash_ids": ids, "date": None, "studio": None, "performers": [], "scene_markers": [],
                                          "files": [{"path": f"/data/scenes/{i}.mp4", "duration": 60, "height": 1, "size": 1,
                                                     "fingerprints": [{"type": "oshash", "value": f"o{i}"}, {"type": "phash", "value": f"p{i}"}]}]}
                                         for i, ids in IDS.items()]}}


class Box:
    def __init__(self): self.found, self.prints = {}, {}
    def find_scenes_by_fingerprints(self, sets): return [self.found.get(s[0]["hash"], []) for s in sets]
    def get_scene_fingerprints(self, sid): return self.prints.get(sid, [])
    def scene_durations(self, ids): return {i: 60 for i in ids}


class Importer:
    theporndb = None
    def __init__(self, box): self.box = box
    def boxes(self): return [("stashdb", self.box)]
    def name_of(self, key): return "StashDB"


db = Database(os.path.join(os.environ["DATA_DIR"], "t.sqlite3"))
box = Box()
comp = scene_compare.SceneCompare(db, lambda: Stash(), lambda k: None, os.environ["DATA_DIR"], get_importer=lambda: Importer(box))
status = lambda i: next(x for x in comp.review_scenes()["scenes"] if x["id"] == i)  # noqa: E731

scene_compare.set_review_mark(db, "1", "later")
comp.review_status("1", "dismissed")
scene_compare.set_review_mark(db, "2", "later")
comp.review_bulk_status([{"scene_id": "3", "status": "dismissed"}, {"scene_id": "99", "status": "dismissed"}])
check("dismissed is stored", status("1")["status"] == "dismissed" and status("3")["status"] == "dismissed")
comp.review_status("1", "restore")
check("restore goes back to later", status("1")["status"] == "later")
comp.review_status("1", "dismissed")
check("only marked scenes without id are asked", [s["id"] for s, _ in review_recheck._candidates(comp)] == ["1", "2", "3"])

box.found = {"o1": [{"id": "A", "title": "exact"}], "o2": [{"id": "B", "title": "near"}]}
box.prints = {"A": [{"algorithm": "OSHASH", "hash": "o1"}], "B": [{"algorithm": "PHASH", "hash": "zz"}]}
r = review_recheck.run(comp, dry_run=True)
check("dry run finds one exact, one possible", (r["exact"], r["similar"]) == (1, 1))
check("dry run writes nothing", status("1")["status"] == "dismissed" and status("1")["hit"] is None)
r = review_recheck.run(comp)
check("hits are back on open", status("1")["status"] == "open" and status("2")["status"] == "open" and status("3")["status"] == "dismissed")
check("kinds are told apart", status("1")["hit"][0]["kind"] == "exact" and status("2")["hit"][0]["kind"] == "similar")
comp.review_status("1", "dismissed")
comp.review_status("2", "later")
r = review_recheck.run(comp)
check("the same candidate never brings it back", r["hits"] == [] and status("1")["status"] == "dismissed" and status("2")["status"] == "later")
box.prints["B"] = [{"algorithm": "OSHASH", "hash": "o2"}]
r = review_recheck.run(comp)
check("similar turning exact is news", r["exact"] == 1 and status("2")["status"] == "open")
class Tpdb:
    asked = []
    def find_scenes_by_hash(self, value, algorithm):
        self.asked.append(algorithm)
        if algorithm == "PHASH":
            raise RuntimeError("boom")
        return [{"id": "C", "title": "tpdb"}] if value == "o3" else []
    def get_scene_fingerprints(self, sid): return [{"algorithm": "OSHASH", "hash": "o3"}]


Importer.theporndb = Tpdb()
r = review_recheck.run(comp)
check("a failing hash lookup keeps the other one's hit", status("3")["status"] == "open" and r["errors"] == 2)  # scene 2 is open again and not asked
check("ThePornDB is not asked by MD5", set(Tpdb.asked) == {"OSHASH", "PHASH"})
sys.exit(1 if FAILS else 0)
