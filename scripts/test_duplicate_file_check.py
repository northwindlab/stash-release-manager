"""v0.265.9: a downloaded file that is byte-identical (same oshash) to a file the library already has is reported as a duplicate."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "api"))
import file_importer as fi

class Stash:
    def __init__(self, others): self.others = others
    def find_scene_by_path(self, path):
        return {"id": "1", "files": [{"path": path, "fingerprints": [{"type": "oshash", "value": "abc"}]}]}
    def other_files_with_oshash(self, oshash, exclude_path=None):
        assert oshash == "abc"
        return [o for o in self.others if o["path"] != exclude_path]

twin = {"scene": "23906", "title": "Ready", "path": "/data/Ready.mp4"}
assert fi.duplicate_of(Stash([twin]), "/data/GP.mp4") == twin
assert fi.duplicate_of(Stash([]), "/data/GP.mp4") is None
assert fi.duplicate_of(Stash([{"scene": "1", "title": "x", "path": "/data/GP.mp4"}]), "/data/GP.mp4") is None  # itself
class Broken(Stash):
    def other_files_with_oshash(self, *a, **k): raise RuntimeError("stash down")
assert fi.duplicate_of(Broken([]), "/data/GP.mp4") is None  # a failed lookup never blocks
print("ok")
