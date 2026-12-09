"""Test (v0.265.3): a title match that was posted BEFORE the scene is not a "lead" that stops the search from widening.
Real case (neutral names): a new scene "Money talks" (studio Quiet Lane, 20 days ago) got 14 results from the title query -- all older scenes
with the same title -- and the search stopped there, so "QuietLane <date>" was never asked although the studio's own release existed.
Run:  venv/bin/python scripts/test_viable_lead_age.py"""
import os
import sys
import tempfile
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "api"))
os.environ["DATA_DIR"] = tempfile.mkdtemp()

import indexer_search as ix  # noqa: E402

FAILS = []
def check(name, cond):  # noqa: E302
    print(("ok   " if cond else "FAIL ") + name)
    if not cond: FAILS.append(name)

DAY = (datetime.now(timezone.utc) - timedelta(days=20)).strftime("%Y-%m-%d")
CAST = ["Jane Roe", "John Doe"]
old = [{"title": "Money.Talks.8.720p", "age": 150}, {"title": "Money Talks 6", "age": 642}]
fresh = {"title": "Money.Talks.1080p.WEB-DL", "age": 3}
lead = lambda rel, date=DAY: ix._viable_lead(rel, "Money talks", date, CAST, [], [], ("Quiet Lane",))  # noqa: E731

check("title matches from years ago are no lead", not lead(old))
check("a title match posted after the scene date is a lead", lead([fresh]))
check("old + fresh together: the fresh one is the lead", lead(old + [fresh]))
check("no scene date -> nothing can be proven old, still a lead", lead(old, None))
check("a release without an age is never called old", lead([{"title": "Money Talks 6"}]))

print("\nFAILED: " + ", ".join(FAILS) if FAILS else "\nall ok")
sys.exit(1 if FAILS else 0)
