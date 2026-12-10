"""v0.265.6: a scene titled only by its performer (casting studios) is offered under Needs review, never grabbed automatically."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "api"))
import indexer_search as s

S = ("Woodman Casting X", "WoodmanCastingX")
P = ["Micky Muffin", "Lorenzo Viota"]
def rel(t, size=2_500_000_000, age=42):
    return {"title": t, "size": size, "age": age, "downloadUrl": "x", "quality": {"quality": {"resolution": 1080}}}

good = "WoodmanCastingX.26.10.25.Micky.Muffin.XXX.1080p.MP4-P0RNL0V3R"
other_site = "AnalVids.26.12.09.Micky.Muffin.XXX.1080p.MP4-P0RNL0V3R"
other_girl = "WoodmanCastingX.26.10.11.Jesie.Rose.XXX.1080p.MP4-P0RNL0V3R"
far = "WoodmanCastingX.26.06.01.Micky.Muffin.XXX.1080p.MP4-P0RNL0V3R"
rels = [rel(other_site), rel(other_girl), rel(far), rel(good)]

assert not s._candidate_plausible("Micky Muffin", "2026-10-10", P, good, S), "must never be an automatic grab"
c = s._select_review_candidate(rels, "Micky Muffin", "2026-10-10", P, [], studio_name="Woodman Casting X", studio_names=S)
assert c and c["title"] == good, c
for t in (other_site, other_girl, far):
    assert s._select_review_candidate([rel(t)], "Micky Muffin", "2026-10-10", P, [], studio_name="Woodman Casting X", studio_names=S) is None, t
# a title with words of its own is not concerned
assert not s._performer_titled_studio_match("Learning Together", "2026-10-10", P, good, S)
print("ok")
