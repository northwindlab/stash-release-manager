"""v0.265.11: "Anna Example Ls" (StashDB tags the performer with the studio's initials) is searched and matched as "Anna Example"."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "api"))
import indexer_search as s

SN = ("Lancelot Styles", s.ParentName("AnalVids"))
assert s.strip_studio_initials(["Anna Example Ls"], SN) == ["Anna Example"]
assert s.strip_studio_initials(["Anna Example Ls", "Max Sample"], SN) == ["Anna Example", "Max Sample"]
assert s.strip_studio_initials(["Anna Example Xy"], SN) == ["Anna Example Xy"]   # not the studio's initials
assert s.strip_studio_initials(["Monroe Ls"], SN) == ["Monroe Ls"]            # two words: nothing to strip
assert s.strip_studio_initials(["Anna Example Ls"], ("Lancelot",)) == ["Anna Example Ls"]
title = "Deep Balls For The Sample Title Of The Sexy Anna Example Ls"
perf = s.strip_studio_initials(["Anna Example Ls"], SN)
good = "AnalVids.26.11.11.Anna.Example.XXX.1080p.MP4-P0RNL0V3R"
assert s._candidate_plausible(title, "2026-11-11", perf, good, SN), "the right release must be acceptable"
assert not s._candidate_plausible(title, "2026-11-11", perf, "AnalVids.26.12.11.Eva.Sample.XXX.1080p", SN)
assert not s._candidate_plausible(title, "2026-11-11", perf, "AnalVids.26.11.11.Other.Girl.XXX.1080p", SN)
q = s._build_queries(title, perf, "Lancelot Styles", "2026-11-11", ["AnalVids"])
assert any(x.startswith("Anna Example") and "Ls" not in x.split() for x in q), q
print("ok", q[:4])
