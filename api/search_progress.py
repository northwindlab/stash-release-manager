"""Progress of the long "Search all stuck scenes / movies" runs (v0.265.4).
The runs go on in a background thread; the page asks `snapshot()` (GET /indexer-search/progress) when it renders and every few seconds while
something runs, so the bar is still there after a reload. In memory only: a sidecar restart ends the run anyway."""
import threading
import time

_lock = threading.Lock()
_jobs = {}


def start(key, total):
    with _lock:
        _jobs[key] = {"running": True, "current": 0, "total": int(total), "label": None, "started_at": time.time(), "finished_at": None}


def update(key, current, label=None):
    with _lock:
        job = _jobs.get(key)
        if job and job["running"]:
            job["current"] = int(current)
            job["label"] = label


def finish(key):
    with _lock:
        job = _jobs.get(key)
        if job:
            job["running"] = False
            job["current"] = job["total"] if job["current"] >= job["total"] - 1 else job["current"]
            job["label"] = None
            job["finished_at"] = time.time()


def is_running(key):
    with _lock:
        return bool(_jobs.get(key, {}).get("running"))


def snapshot():
    """{key: {running, current, total, label, ...}} -- a finished run stays for 10 minutes (the page can say "done"), then it is dropped."""
    now = time.time()
    with _lock:
        for key in [k for k, j in _jobs.items() if not j["running"] and j["finished_at"] and now - j["finished_at"] > 600]:
            del _jobs[key]
        return {k: dict(v) for k, v in _jobs.items()}
