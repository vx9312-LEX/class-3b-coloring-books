"""Download generated images, record them in pages/raw/manifest.json, clean them, and build QC previews.

Usage: python tools/fetch.py scene_01=URL[@nodeId] scene_02=URL ...
Each new download of the same name keeps the old file as name.vN.png (attempt history).
"""
import json
import os
import pathlib
import subprocess
import sys
import urllib.request

from PIL import Image

REPO = pathlib.Path(__file__).resolve().parent.parent
ROOT = pathlib.Path(os.environ["BOOK_DIR"]).resolve() if os.environ.get("BOOK_DIR") else REPO
RAW = ROOT / "pages" / "raw"
PREV = ROOT / "pages" / "preview"
MAN = RAW / "manifest.json"


def main(args):
    man = json.loads(MAN.read_text()) if MAN.exists() else {}
    done = []
    for a in args:
        name, url = a.split("=", 1)
        node = None
        if "@" in url:
            url, node = url.rsplit("@", 1)
        dest = RAW / f"{name}.png"
        entry = man.setdefault(name, {"attempts": []})
        if dest.exists():
            dest.rename(RAW / f"{name}.v{len(entry['attempts'])}.png")
        req = urllib.request.Request(url, headers={"User-Agent": "coloring-book-builder"})
        with urllib.request.urlopen(req) as r:
            dest.write_bytes(r.read())
        entry["attempts"].append({"url": url, "node": node})
        done.append(str(dest))
    MAN.write_text(json.dumps(man, indent=1))
    subprocess.run([sys.executable, str(ROOT / "tools" / "process.py"), *done], check=True)
    PREV.mkdir(exist_ok=True)
    for d in done:
        stem = pathlib.Path(d).stem
        im = Image.open(ROOT / "pages" / "art300" / f"{stem}.png").convert("L")
        im.thumbnail((1000, 1250))
        im.save(PREV / f"{stem}.png")


if __name__ == "__main__":
    main(sys.argv[1:])
