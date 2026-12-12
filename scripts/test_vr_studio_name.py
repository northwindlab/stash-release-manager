"""v0.265.13: releases of a studio named VR are VR even without the provider's tag; decided ones (wishlist / library) are not touched."""
import contextlib, os, sqlite3, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "api"))
import release_repo as r

for name, expect in [("Example Tatum VR", True), ("CuRatedVR", True), ("VRHotwife", True), ("AC VR", True), ("PornCornVR", True), ("FAP VR", True),
                     ("Example Flat Studio", False), ("Ellie Idol", False), ("Vrbangers", False), ("", False), (None, False)]:
    assert r.studio_looks_vr(name) is expect, name

class DB:
    def __init__(self):
        self.c = sqlite3.connect(":memory:")
        self.c.execute("CREATE TABLE release (id INTEGER PRIMARY KEY, studio_name TEXT, is_vr INTEGER, status TEXT)")
    @contextlib.contextmanager
    def connect(self):
        yield self.c
db = DB()
rows = [("Example Tatum VR", 0, "new"), ("Example Tatum VR", 0, "backlog"), ("AC VR", 0, "dismissed"), ("AC VR", 0, "sent_to_whisparr"),
        ("CuRatedVR", 0, "imported"), ("Example Flat Studio", 0, "new"), ("FAP VR", 1, "new")]
db.c.executemany("INSERT INTO release (studio_name, is_vr, status) VALUES (?, ?, ?)", rows)
assert r.reclassify_vr_studios(db) == 3
got = db.c.execute("SELECT studio_name, status, is_vr FROM release ORDER BY id").fetchall()
assert got == [("Example Tatum VR", "new", 1), ("Example Tatum VR", "backlog", 1), ("AC VR", "dismissed", 1), ("AC VR", "sent_to_whisparr", 0),
               ("CuRatedVR", "imported", 0), ("Example Flat Studio", "new", 0), ("FAP VR", "new", 1)], got
assert r.reclassify_vr_studios(db) == 0  # nothing left to change
print("ok")

# --- the real database layer: insert marks a VR-named studio, and the "found" order lists the newest finds first ---
import tempfile
os.environ["DATA_DIR"] = tempfile.mkdtemp()
from db import Database  # noqa: E402
rdb = Database(os.path.join(os.environ["DATA_DIR"], "t.sqlite3"))
def scene(i, studio, date): return {"id": i, "title": "T" + i, "date": date, "studio": {"id": "st" + i, "name": studio}, "performers": [], "created": date + "T00:00:00Z"}
with rdb.connect() as conn:
    r.insert_release(rdb, conn, scene("a", "Example Tatum VR", "2026-11-05"), "stashdb", "studio", "x", status="new")
    r.insert_release(rdb, conn, scene("b", "Example Flat Studio", "2026-11-20"), "stashdb", "studio", "x", status="new")
    r.insert_release(rdb, conn, scene("c", "Other Studio", "2026-11-10"), "stashdb", "studio", "x", status="new")
    conn.execute("UPDATE release SET discovered_at = '2026-12-01 10:00:00' WHERE scene_stashdb_id = 'a'")
    conn.execute("UPDATE release SET discovered_at = '2026-12-09 10:00:00' WHERE scene_stashdb_id = 'c'")
    conn.execute("UPDATE release SET discovered_at = '2026-12-05 10:00:00' WHERE scene_stashdb_id = 'b'")
first = lambda page: [x["scene_stashdb_id"] for x in r.query_releases(rdb, statuses=("new",), date_until="2026-11-30", per_page=1, page=page, order="found")["rows"]]
assert [first(1), first(2), first(3)] == [["c"], ["b"], ["a"]], [first(1), first(2), first(3)]   # page by page: the newest finds first
rows = r.query_releases(rdb, statuses=("new",), date_until="2026-11-30", per_page=0)["rows"]
assert {x["scene_stashdb_id"]: x["is_vr"] for x in rows} == {"a": 1, "b": 0, "c": 0}
assert sorted(x["scene_stashdb_id"] for x in r.query_releases(rdb, statuses=("new",), date_until="2026-11-30", per_page=0, vr="non_vr")["rows"]) == ["b", "c"]
print("ok db")

# --- v0.265.14: "undecided" leaves out a scene that is on the wishlist / imported under ANOTHER entity ---
with rdb.connect() as conn:
    r.insert_release(rdb, conn, scene("d", "Studio D", "2026-11-12"), "stashdb", "studio", "x", status="new")
    r.insert_release(rdb, conn, scene("d", "Studio D", "2026-11-12"), "stashdb", "performer", "p", status="imported")
    r.insert_release(rdb, conn, scene("e", "Studio E", "2026-11-13"), "stashdb", "studio", "x", status="new")
ids = lambda **kw: sorted({x["scene_stashdb_id"] for x in r.query_releases(rdb, statuses=("new",), date_until="2026-11-30", per_page=0, **kw)["rows"]})
assert ids() == ["a", "b", "c", "d", "e"] and ids(undecided=True) == ["a", "b", "c", "e"], (ids(), ids(undecided=True))
print("ok undecided")
