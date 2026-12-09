"""Test (v0.265.5): a parent studio's name does not carry a title-only match, and the wrong-file message names studio and date.
Real case (neutral names): scene "Girlfriend Practice" of the child studio (2023-06-27, two performers) was "found" as the release
"ParentBrand..Girlfriend.Practice" -- the PARENT studio's own 2020 scene of the same title. In the user's Stash the child studio sits under that
parent, so the parent's name counted as the scene's studio name and explained the one foreign word; title alone then won.
Run:  venv/bin/python scripts/test_parent_studio_title_match.py"""
import os
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "api"))
os.environ["DATA_DIR"] = tempfile.mkdtemp()

import indexer_search as ix  # noqa: E402
import file_importer as fi  # noqa: E402

FAILS = []
def check(name, cond):  # noqa: E302
    print(("ok   " if cond else "FAIL ") + name)
    if not cond: FAILS.append(name)

T, D, CAST = "Girlfriend Practice", "2023-06-27", ["Alex Adams", "Stella Barey"]
CHILD, PARENT = "Anal Therapy XXX", "Family Therapy XXX"
P = lambda rel, names: ix._candidate_plausible(T, D, CAST, rel, names)  # noqa: E731
as_parent = (CHILD, ix.ParentName(PARENT))
as_plain = (CHILD, PARENT)  # how it was before: the parent counted like the studio itself

parent_scene = "Family_Therapy..Girlfriend.Practice"
check("before: the parent's name explained the word, title alone was enough", P(parent_scene, as_plain))
check("now: a title-only match through the parent's name is refused", not P(parent_scene, as_parent))
check("the parent's compact brand name + title is refused as well", not P("FamilyTherapyXXX.Girlfriend.Practice.1080p", as_parent))
check("the scene's own studio name still carries a title match", P("AnalTherapyXXX.Girlfriend.Practice.1080p", as_parent))
check("... also with an episode code (own name known)", P("AnalTherapyXXX.E12.Girlfriend.Practice.1080p", as_parent))
check("exact date + a credited performer under the parent's name is still accepted", P("FamilyTherapyXXX.23.06.27.Stella.Barey.Girlfriend.Practice.XXX.1080p", as_parent))
check("the parent's scene WITH ITS OWN date (2020) is not this scene", not P("FamilyTherapyXXX.20.11.14.Bailey.Base.Girlfriend.Practice.XXX.1080p", as_parent))
check("no studio names at all: old rule (2 foreign words) refuses it too", not P(parent_scene, ()))
check("a ParentName is still a string (queries, comparisons)", isinstance(ix.ParentName("X"), str) and str(ix.ParentName("Alex Adams Media")) == "Alex Adams Media")

# the wrong-file message
found = {"id": "x", "title": "Girlfriend Practice", "studio": "Family Therapy XXX", "date": "2020-11-14"}
check("message names studio and date", fi.scene_ref(found) == "'Girlfriend Practice' (Family Therapy XXX, 2020-11-14)")
check("message without a date: studio only", fi.scene_ref({"title": "T", "studio": "S"}) == "'T' (S)")
check("message with neither: the title only (as before)", fi.scene_ref({"title": "T"}) == "'T'")

print("\nFAILED: " + ", ".join(FAILS) if FAILS else "\nall ok")
sys.exit(1 if FAILS else 0)
