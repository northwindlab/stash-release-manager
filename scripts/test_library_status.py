"""When is a scene of the library "good enough" to leave the lists (v0.266.4)? FAKED Stash / Whisparr, throwaway data dir.
Run:  venv/bin/python scripts/test_library_status.py"""
import os
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "api"))
os.environ["DATA_DIR"] = tempfile.mkdtemp()

from routers import releases  # noqa: E402

FAILS = []
def check(name, cond):  # noqa: E302
    print(("ok   " if cond else "FAIL ") + name)
    if not cond: FAILS.append(name)


class Stash:
    def library_heights_by_stash_ids(self, ids): return {i: h for i, h in (("hd", 1080), ("sd", 480)) if i in ids}


class Whisparr:
    def __init__(self, cutoff=None): self.cutoff, self.calls = cutoff, 0
    def get_quality_profile_cutoff_resolution(self, pid):
        self.calls += 1
        if self.cutoff is None: raise ConnectionError("down")
        return self.cutoff
    def find_by_stash_id(self, sid):
        self.calls += 1
        raise ConnectionError("down")


def run(preset, whisparr, own):
    releases._get_stash_client = lambda: Stash()
    releases._get_whisparr_client = lambda: whisparr
    releases.resolve_whisparr_scope_preset = lambda db: preset
    releases.resolve_quality_profiles = lambda db: ({"cutoff_resolution": own}, False)
    releases.resolve_whisparr_quality_profiles = lambda db: (6, None)
    releases.release_repo.clear_image_urls_for_scenes = lambda *a: None
    body = releases.LibraryStatusRequest(scenes=[{"scene_stashdb_id": i} for i in ("hd", "sd", "no")])
    return {k: v["satisfied"] for k, v in releases.library_status(body).items()}


w = Whisparr(2160)
check("no Whisparr: the own limit counts", run("no_whisparr", w, 720) == {"hd": True, "sd": False, "no": False})
check("no Whisparr: it is not asked at all", w.calls == 0)
check("no limit anywhere: having it is enough", run("no_whisparr", w, None) == {"hd": True, "sd": True, "no": False})
check("Whisparr in use: its limit counts", run("bookkeeping_only", Whisparr(2160), 720) == {"hd": False, "sd": False, "no": False})
check("Whisparr down: the own limit stands in", run("bookkeeping_only", Whisparr(), 720) == {"hd": True, "sd": False, "no": False})
sys.exit(1 if FAILS else 0)
