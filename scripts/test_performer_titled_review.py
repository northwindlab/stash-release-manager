"""v0.265.6: a scene titled only by its performer (casting studios) is offered under Needs review, never grabbed automatically."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "api"))
import indexer_search as s

S = ("Woodman Casting X", "WoodmanCastingX")
P = ["Anna Example", "Max Sample"]
def rel(t, size=2_500_000_000, age=42):
    return {"title": t, "size": size, "age": age, "downloadUrl": "x", "quality": {"quality": {"resolution": 1080}}}

good = "WoodmanCastingX.26.10.25.Anna.Example.XXX.1080p.MP4-P0RNL0V3R"
other_site = "AnalVids.26.12.09.Anna.Example.XXX.1080p.MP4-P0RNL0V3R"
other_girl = "WoodmanCastingX.26.10.11.Lea.Demo.XXX.1080p.MP4-P0RNL0V3R"
far = "WoodmanCastingX.26.06.01.Anna.Example.XXX.1080p.MP4-P0RNL0V3R"
rels = [rel(other_site), rel(other_girl), rel(far), rel(good)]

assert not s._candidate_plausible("Anna Example", "2026-10-10", P, good, S), "must never be an automatic grab"
c = s._select_review_candidate(rels, "Anna Example", "2026-10-10", P, [], studio_name="Woodman Casting X", studio_names=S)
assert c and c["title"] == good, c
for t in (other_site, other_girl, far):
    assert s._select_review_candidate([rel(t)], "Anna Example", "2026-10-10", P, [], studio_name="Woodman Casting X", studio_names=S) is None, t
assert s._performer_titled_studio_match("Anna Example", "2026-10-10", P, good, S) == 15
# v0.265.7: a scene with a title of its own whose release carries another title (case "Girlfriend Practice" 2023-06-27 / "...23.06.15.Eva.Sample.Ready")
GS = ("Anal Therapy XXX", "AnalTherapyXXX")
GP = ["Eva Sample", "Max Sample"]
ready = "AnalTherapyXXX.23.06.15.Eva.Sample.Ready.XXX.1080p.MP4-GRP"
other = "AnalTherapyXXX.23.06.20.Kim.Demo.Trust.Me.XXX.INTERNAL.1080p.MP4-GRP"
closer = "AnalTherapyXXX.23.06.25.Eva.Sample.Something.Else.XXX.1080p.MP4-GRP"
old = "AnalTherapyXXX.22.01.15.Eva.Sample.Ready.XXX.1080p.MP4-GRP"
other_studio = "PerfectGirlfriend.23.06.15.Eva.Sample.Ready.XXX.1080p.MP4-GRP"
assert not s._candidate_plausible("Girlfriend Practice", "2023-06-27", GP, ready, GS)
c = s._select_review_candidate([rel(other), rel(old), rel(other_studio), rel(ready), rel(closer)], "Girlfriend Practice", "2023-06-27", GP, [],
                               studio_name="Anal Therapy XXX", studio_names=GS)
assert c and c["title"] == closer, c  # the nearest date first
for t in (other, old, other_studio):
    assert s._select_review_candidate([rel(t)], "Girlfriend Practice", "2023-06-27", GP, [], studio_name="Anal Therapy XXX", studio_names=GS) is None, t
print("ok")
