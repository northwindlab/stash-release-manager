"""Test (v0.265.4): progress of "Search all stuck scenes / movies" -- start/update/finish/snapshot, a finished run is kept then dropped.
Run:  venv/bin/python scripts/test_search_progress.py"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "api"))
import search_progress as sp  # noqa: E402

FAILS = []
def check(name, cond):  # noqa: E302
    print(("ok   " if cond else "FAIL ") + name)
    if not cond: FAILS.append(name)

check("nothing runs at first", sp.snapshot() == {} and not sp.is_running("stuck_scenes"))
sp.start("stuck_scenes", 87)
sp.update("stuck_scenes", 12, "Money talks")
j = sp.snapshot()["stuck_scenes"]
check("running with position, total and title", j["running"] and j["current"] == 12 and j["total"] == 87 and j["label"] == "Money talks")
check("two runs side by side", (sp.start("stuck_movies", 3), set(sp.snapshot()) == {"stuck_scenes", "stuck_movies"})[1])
sp.finish("stuck_scenes")
j = sp.snapshot()["stuck_scenes"]
check("finished: not running, label gone, still listed", not j["running"] and j["label"] is None and j["finished_at"])
sp.update("stuck_scenes", 5, "late")
check("an update after the end changes nothing", sp.snapshot()["stuck_scenes"]["label"] is None)
sp._jobs["stuck_scenes"]["finished_at"] -= 700
check("a run finished > 10 minutes ago is dropped", "stuck_scenes" not in sp.snapshot() and "stuck_movies" in sp.snapshot())
sp.start("stuck_scenes", 2)
check("a new run replaces the old numbers", sp.snapshot()["stuck_scenes"]["current"] == 0 and sp.is_running("stuck_scenes"))

print("\nFAILED: " + ", ".join(FAILS) if FAILS else "\nall ok")
sys.exit(1 if FAILS else 0)
