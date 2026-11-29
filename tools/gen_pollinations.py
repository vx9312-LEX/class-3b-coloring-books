"""Generate a page with the Pollinations API (fallback when Figma AI credits are used up).

Key: env POLLINATIONS_KEY or the file .secrets/pollinations.key (git-ignored).
Usage (BOOK_DIR selects the book):
  python tools/gen_pollinations.py 7                       -> scene 7, saved as pages/raw/scene_07.png
  python tools/gen_pollinations.py lineup --name lineup     -> character lineup
  options: --model black-forest-labs/flux.2-klein-4b  --seed 7  --ref path.png (repeatable)  --name custom
With --ref the reference images go to /v1/images/edits (used for style + existing character designs).
After saving, the image is cleaned (tools/process.py) and a preview is written to pages/preview/.
"""
import argparse
import base64
import json
import os
import pathlib
import subprocess
import sys
import time
import urllib.parse

import httpx
from PIL import Image

REPO = pathlib.Path(__file__).resolve().parent.parent
ROOT = pathlib.Path(os.environ["BOOK_DIR"]).resolve() if os.environ.get("BOOK_DIR") else REPO
RAW, PREV = ROOT / "pages" / "raw", ROOT / "pages" / "preview"
BASE = "https://gen.pollinations.ai"
W, H = 1344, 1680          # 4:5, multiples of 16, under 2.36 MP
REF_NOTE = ("Use the attached reference images ONLY for the drawing style and for the exact designs of the "
            "characters who appear in them; do not copy their poses or backgrounds. Draw a completely new picture:\n\n")


def key():
    k = os.environ.get("POLLINATIONS_KEY")
    f = REPO / ".secrets" / "pollinations.key"
    if not k and f.exists():
        k = f.read_text().strip()
    if not k:
        sys.exit("no Pollinations key (set POLLINATIONS_KEY or .secrets/pollinations.key)")
    return k


def build_prompt(target):
    env = dict(os.environ, BOOK_DIR=str(ROOT))
    out = subprocess.run([sys.executable, str(REPO / "tools" / "prompt.py"), target],
                         capture_output=True, text=True, env=env, check=True)
    return out.stdout.strip()


def generate(prompt, model, seed, refs):
    hdr = {"Authorization": f"Bearer {key()}", "User-Agent": "coloring-book-builder"}
    with httpx.Client(timeout=300) as c:
        for attempt in range(4):
            if refs:
                files = [("image", (pathlib.Path(r).name, open(r, "rb").read(), "image/png")) for r in refs]
                data = {"prompt": REF_NOTE + prompt, "model": model, "size": f"{W}x{H}", "seed": str(seed)}
                r = c.post(f"{BASE}/v1/images/edits", headers=hdr, data=data, files=files)
            else:
                q = urllib.parse.urlencode({"model": model, "width": W, "height": H, "seed": seed, "nologo": "true"})
                r = c.get(f"{BASE}/image/{urllib.parse.quote(prompt)}?{q}", headers=hdr)
            if r.status_code in (429, 502, 503):
                time.sleep(int(r.headers.get("Retry-After", 15)))
                continue
            if r.status_code != 200:
                sys.exit(f"HTTP {r.status_code}: {r.text[:400]}")
            if r.headers.get("content-type", "").startswith("image/"):
                return r.content
            body = r.json()
            item = body["data"][0]
            if item.get("b64_json"):
                return base64.b64decode(item["b64_json"])
            return c.get(item["url"]).content
    sys.exit("gave up after retries")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target")
    ap.add_argument("--model", default="black-forest-labs/flux.2-klein-4b")
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--ref", action="append", default=[])
    ap.add_argument("--name", default=None)
    a = ap.parse_args()
    name = a.name or (f"scene_{int(a.target):02d}" if a.target.isdigit() else a.target)
    seed = a.seed if a.seed is not None else (int(a.target) * 101 if a.target.isdigit() else 7)
    img = generate(build_prompt(a.target), a.model, seed, a.ref)

    RAW.mkdir(parents=True, exist_ok=True)
    man_f = RAW / "manifest.json"
    man = json.loads(man_f.read_text()) if man_f.exists() else {}
    entry = man.setdefault(name, {"attempts": []})
    dest = RAW / f"{name}.png"
    if dest.exists():
        dest.rename(RAW / f"{name}.v{len(entry['attempts'])}.png")
    tmp = RAW / f"{name}.download"
    tmp.write_bytes(img)
    Image.open(tmp).convert("RGB").save(dest)
    tmp.unlink()
    entry["attempts"].append({"source": "pollinations", "model": a.model, "seed": seed,
                              "refs": [pathlib.Path(r).name for r in a.ref]})
    man_f.write_text(json.dumps(man, indent=1))

    env = dict(os.environ, BOOK_DIR=str(ROOT))
    subprocess.run([sys.executable, str(REPO / "tools" / "process.py"), str(dest)], check=True, env=env)
    PREV.mkdir(parents=True, exist_ok=True)
    im = Image.open(ROOT / "pages" / "art300" / f"{name}.png").convert("L")
    im.thumbnail((1000, 1250))
    im.save(PREV / f"{name}.png")
    print("saved", dest)


if __name__ == "__main__":
    main()
