"""Watch a GitHub Actions run of the "Draw pages" workflow and exit when there is something to look at.

  python tools/watch_run.py RUN_ID --until first   -> exits when the first draw job finishes (or any job fails)
  python tools/watch_run.py RUN_ID --until all     -> exits when the whole run is finished
  python tools/watch_run.py RUN_ID --cancel        -> cancels the run
Uses the GitHub sign-in stored by Git Credential Manager (the token is never printed).
"""
import argparse
import json
import subprocess
import sys
import time
import urllib.request

REPO = subprocess.run(["git", "remote", "get-url", "origin"], capture_output=True, text=True).stdout.strip()
SLUG = REPO.split("github.com/")[1].removesuffix(".git")
API = f"https://api.github.com/repos/{SLUG}"


def token():
    out = subprocess.run(["git", "credential", "fill"], input="protocol=https\nhost=github.com\n\n",
                         capture_output=True, text=True).stdout
    return next((l.split("=", 1)[1] for l in out.splitlines() if l.startswith("password=")), "")


def call(path, method="GET"):
    req = urllib.request.Request(API + path, method=method, headers={
        "Authorization": "Bearer " + token(), "Accept": "application/vnd.github+json",
        "User-Agent": "coloring-book-builder"})
    with urllib.request.urlopen(req, timeout=40) as r:
        body = r.read()
    return json.loads(body) if body else {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run_id")
    ap.add_argument("--until", choices=["first", "all"], default="all")
    ap.add_argument("--cancel", action="store_true")
    ap.add_argument("--max-minutes", type=int, default=235)
    a = ap.parse_args()
    if a.cancel:
        call(f"/actions/runs/{a.run_id}/cancel", "POST")
        print("cancel requested")
        return
    t0 = time.time()
    while True:
        run = call(f"/actions/runs/{a.run_id}")
        jobs = call(f"/actions/runs/{a.run_id}/jobs?per_page=100").get("jobs", [])
        draw = [j for j in jobs if j["name"].startswith("draw")]
        done = [j for j in draw if j["status"] == "completed"]
        failed = [j for j in jobs if j["conclusion"] in ("failure", "timed_out", "cancelled")]
        mins = round((time.time() - t0) / 60)
        if run["status"] == "completed" or failed or (a.until == "first" and done) or mins >= a.max_minutes:
            print(f"run {run['status']} / {run['conclusion']} after watching {mins} min")
            for j in jobs:
                dur = ""
                if j.get("started_at") and j.get("completed_at"):
                    s = time.mktime(time.strptime(j["started_at"], "%Y-%m-%dT%H:%M:%SZ"))
                    e = time.mktime(time.strptime(j["completed_at"], "%Y-%m-%dT%H:%M:%SZ"))
                    dur = f" {round((e - s) / 60, 1)} min"
                step = next((s["name"] for s in j.get("steps", []) if s["status"] == "in_progress"), "")
                print(f"  {j['name']:28s} {j['status']:11s} {j['conclusion'] or '':9s}{dur} {step} id={j['id']}")
            return
        time.sleep(60)


if __name__ == "__main__":
    main()
