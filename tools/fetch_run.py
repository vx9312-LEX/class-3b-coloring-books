"""Download the finished pages of a GitHub Actions "Draw pages" run straight from its artifacts.

  python tools/fetch_run.py RUN_ID book2
Character sheets (char_*.png) go to <book>/story/refs_pending/ for a visual check.
Scene pages go to <book>/pages/raw/ (older attempts kept as .vN.png), then are cleaned and previewed.
Artifacts already fetched are skipped (recorded in <book>/pages/raw/fetched_artifacts.json).
"""
import io
import json
import os
import pathlib
import subprocess
import sys
import zipfile

import httpx
from PIL import Image

REPO = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "tools"))
sys.argv, _args = sys.argv[:1] + ["0"], sys.argv[1:]
import watch_run as w  # noqa: E402

sys.argv = sys.argv[:1] + _args


def download(url):
    r = httpx.get(url, headers={"Authorization": "Bearer " + w.token(), "User-Agent": "coloring-book-builder"},
                  follow_redirects=False, timeout=60)
    if r.status_code in (301, 302, 303, 307, 308):
        return httpx.get(r.headers["location"], timeout=180).content   # signed URL: no token
    r.raise_for_status()
    return r.content


def main(run_id, book):
    root = REPO if book in (".", "book1") else REPO / book
    raw, pend, prev = root / "pages" / "raw", root / "story" / "refs_pending", root / "pages" / "preview"
    for d in (raw, pend, prev):
        d.mkdir(parents=True, exist_ok=True)
    seen_f = raw / "fetched_artifacts.json"
    seen = set(json.loads(seen_f.read_text())) if seen_f.exists() else set()
    man_f = raw / "manifest.json"
    man = json.loads(man_f.read_text()) if man_f.exists() else {}
    arts = w.call(f"/actions/runs/{run_id}/artifacts?per_page=100")["artifacts"]
    scenes = []
    for a in arts:
        if a["id"] in seen or a["expired"]:
            continue
        with zipfile.ZipFile(io.BytesIO(download(a["archive_download_url"]))) as z:
            names = [n for n in z.namelist() if "/" not in n]
            logs = {n[:-5]: json.loads(z.read(n)) for n in names if n.endswith(".json")}
            for n in names:
                if not n.endswith(".png"):
                    continue
                stem, blob, log = n[:-4], z.read(n), logs.get(n[:-4], {})
                if stem.startswith("cover_art"):
                    (raw / n).write_bytes(blob)
                    print(f"cover image {n}  {log.get('seconds', '?')}s")
                    continue
                if stem.startswith("char_"):
                    (pend / f"{stem[5:].upper()}.png").write_bytes(blob)
                    print(f"character sheet {stem[5:].upper()}  {log.get('seconds', '?')}s")
                    continue
                entry = man.setdefault(stem, {"attempts": []})
                dest = raw / n
                if dest.exists():
                    dest.rename(raw / f"{stem}.v{len(entry['attempts'])}.png")
                dest.write_bytes(blob)
                entry["attempts"].append({"source": "github-actions sd.cpp flux2-klein-4b", "run": run_id,
                                          "seed": log.get("seed"), "seconds": log.get("seconds"), "refs": log.get("refs")})
                scenes.append(dest)
                print(f"scene page {stem}  {log.get('seconds', '?')}s")
        seen.add(a["id"])
    man_f.write_text(json.dumps(man, indent=1))
    seen_f.write_text(json.dumps(sorted(seen)))
    if scenes:
        env = dict(os.environ, BOOK_DIR=str(root))
        subprocess.run([sys.executable, str(REPO / "tools" / "process.py"), *map(str, scenes)], check=True, env=env)
        for p in scenes:
            im = Image.open(root / "pages" / "art300" / p.name).convert("L")
            im.thumbnail((1000, 1250))
            im.save(prev / p.name)
    if not arts:
        print("no artifacts yet")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
