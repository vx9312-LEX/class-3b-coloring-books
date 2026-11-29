"""Bring pages drawn on GitHub (branch "drawn") into the local book folders.

  python tools/pull_drawn.py book2            -> fetch, copy new scene pages into book2/pages/raw, clean them,
                                                 write previews; character sheets go to <book>/story/refs_pending/
  python tools/pull_drawn.py book2 --approve-ref KOTA MINA   -> move checked character sheets into place
Scene pages still need visual QC before they are added to pages/approved.json.
"""
import argparse
import io
import json
import pathlib
import shutil
import subprocess
import sys
import tarfile

from PIL import Image

REPO = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "tools"))


def book_root(book):
    return REPO if book in (".", "book1") else REPO / book


def approve(book, names):
    import os
    os.environ["BOOK_DIR"] = str(book_root(book))
    import refs as refs_mod
    table = refs_mod.load_refs(book_root(book))
    pend = book_root(book) / "story" / "refs_pending"
    for n in names:
        dest = REPO / table[n]["file"]
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(pend / f"{n}.png", dest)
        print("approved", n, "->", dest.relative_to(REPO))


def pull(book):
    subprocess.run(["git", "fetch", "-q", "origin", "drawn"], cwd=REPO, check=True)
    folder = "book1" if book in (".", "book1") else book
    data = subprocess.run(["git", "archive", "FETCH_HEAD", f"drawn/{folder}"], cwd=REPO, capture_output=True, check=True).stdout
    root = book_root(book)
    raw, pend, prev = root / "pages" / "raw", root / "story" / "refs_pending", root / "pages" / "preview"
    for d in (raw, pend, prev):
        d.mkdir(parents=True, exist_ok=True)
    man_f = raw / "manifest.json"
    man = json.loads(man_f.read_text()) if man_f.exists() else {}
    new_scenes, logs = [], {}
    with tarfile.open(fileobj=io.BytesIO(data)) as tar:
        members = {pathlib.PurePosixPath(m.name).name: m for m in tar.getmembers()
                   if m.isfile() and len(pathlib.PurePosixPath(m.name).parts) == 3}
        for name, m in members.items():
            if name.endswith(".json"):
                logs[name[:-5]] = json.loads(tar.extractfile(m).read().decode("utf-8"))
        for name, m in sorted(members.items()):
            if not name.endswith(".png"):
                continue
            stem = name[:-4]
            blob = tar.extractfile(m).read()
            log = logs.get(stem, {})
            if stem.startswith("char_"):
                (pend / f"{stem[5:].upper()}.png").write_bytes(blob)
                print(f"character sheet {stem[5:].upper()}  ({log.get('seconds', '?')}s)")
                continue
            entry = man.setdefault(stem, {"attempts": []})
            tag = {"source": "github-actions sd.cpp flux2-klein-4b", "seed": log.get("seed"), "seconds": log.get("seconds"),
                   "refs": log.get("refs")}
            if entry["attempts"] and entry["attempts"][-1].get("seed") == tag["seed"] and \
                    entry["attempts"][-1].get("source") == tag["source"]:
                continue                              # already pulled
            dest = raw / name
            if dest.exists():
                dest.rename(raw / f"{stem}.v{len(entry['attempts'])}.png")
            dest.write_bytes(blob)
            entry["attempts"].append(tag)
            new_scenes.append(dest)
            print(f"scene page {stem}  ({log.get('seconds', '?')}s)")
    man_f.write_text(json.dumps(man, indent=1))
    if new_scenes:
        import os
        env = dict(os.environ, BOOK_DIR=str(root))
        subprocess.run([sys.executable, str(REPO / "tools" / "process.py"), *map(str, new_scenes)], check=True, env=env)
        for p in new_scenes:
            im = Image.open(root / "pages" / "art300" / p.name).convert("L")
            im.thumbnail((1000, 1250))
            im.save(prev / p.name)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("book")
    ap.add_argument("--approve-ref", nargs="*")
    a = ap.parse_args()
    if a.approve_ref:
        approve(a.book, a.approve_ref)
    else:
        pull(a.book)
