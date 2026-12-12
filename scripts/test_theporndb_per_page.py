"""v0.265.12: ThePornDB refuses more than 25 per page; both global feeds ask for at most 25."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "api"))
import theporndb_client as t

class Resp:
    def __init__(self, data): self._d = data
    def raise_for_status(self): pass
    def json(self): return {"data": self._d}

class Fake(t.ThePornDBClient):
    def __init__(self): self.delay = 0; self.asked = []
    def _get(self, path, params=None):
        self.asked.append((path, params["per_page"]))
        if params["per_page"] > 25: raise RuntimeError("422 per page")
        return Resp([])

c = Fake()
list(c.fetch_recent_movies("2026-01-01"))
try:
    list(c.fetch_recent_scenes("2026-01-01"))
except Exception as e:  # an empty feed that never reaches the watermark is FeedIncomplete by design
    assert type(e).__name__ == "FeedIncomplete", e
list(c.fetch_recent_movies("2026-01-01", per_page=100))   # a caller asking for 100 is cut to 25
assert c.asked == [("/movies", 25), ("/scenes", 25), ("/movies", 25)], c.asked
print("ok")
