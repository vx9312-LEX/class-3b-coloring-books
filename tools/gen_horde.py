"""Generate a page on the AI Horde (aihorde.net), the volunteer-run public image API.
Uses the documented anonymous key "0000000000" (slow queue; anonymous images are shared with the
LAION dataset by the service).  Text-only: no reference images, so characters vary more between pages.

Usage (BOOK_DIR selects the book):
  python tools/gen_horde.py 2 --model "Qwen-Image_fp8"
  options: --seed N --name custom --size 896x1152 --steps 20 --cfg 2.5 --no-process
"""
import argparse
import json
import os
import pathlib
import subprocess
import sys
import time

import httpx
from PIL import Image

REPO = pathlib.Path(__file__).resolve().parent.parent
ROOT = pathlib.Path(os.environ["BOOK_DIR"]).resolve() if os.environ.get("BOOK_DIR") else REPO
RAW, PREV = ROOT / "pages" / "raw", ROOT / "pages" / "preview"
API = "https://aihorde.net/api/v2"
HDR = {"apikey": os.environ.get("HORDE_KEY", "0000000000"), "Client-Agent": "coloring-book-builder:1.0:anonymous"}


def build_prompt(target):
    env = dict(os.environ, BOOK_DIR=str(ROOT))
    out = subprocess.run([sys.executable, str(REPO / "tools" / "prompt.py"), target],
                         capture_output=True, text=True, env=env, check=True)
    return out.stdout.strip()


def generate(prompt, model, seed, w, h, steps, cfg):
    body = {"prompt": prompt, "models": [model], "nsfw": False, "censor_nsfw": True, "r2": True, "slow_workers": True,
            "params": {"width": w, "height": h, "steps": steps, "cfg_scale": cfg, "sampler_name": "k_euler",
                       "seed": str(seed), "n": 1, "karras": False}}
    with httpx.Client(timeout=60, headers=HDR) as c:
        r = c.post(f"{API}/generate/async", json=body)
        if r.status_code != 202:
            sys.exit(f"submit failed HTTP {r.status_code}: {r.text[:400]}")
        jid = r.json()["id"]
        t0 = time.time()
        while True:
            time.sleep(8)
            s = c.get(f"{API}/generate/check/{jid}").json()
            if s.get("faulted") or not s.get("is_possible", True):
                sys.exit(f"job failed: {s}")
            if s.get("done"):
                break
            if time.time() - t0 > 1500:
                c.delete(f"{API}/generate/status/{jid}")
                sys.exit("timed out after 25 minutes in the queue")
        st = c.get(f"{API}/generate/status/{jid}").json()
        gen = st["generations"][0]
        if gen.get("censored"):
            sys.exit("image was censored by the worker")
        return c.get(gen["img"]).content, gen.get("worker_name"), round(time.time() - t0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target")
    ap.add_argument("--model", default="Qwen-Image_fp8")
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--name", default=None)
    ap.add_argument("--size", default="896x1152")
    ap.add_argument("--steps", type=int, default=20)
    ap.add_argument("--cfg", type=float, default=2.5)
    ap.add_argument("--no-process", action="store_true")
    a = ap.parse_args()
    name = a.name or (f"scene_{int(a.target):02d}" if a.target.isdigit() else a.target.replace(":", "_").lower())
    seed = a.seed if a.seed is not None else (int(a.target) * 101 if a.target.isdigit() else 7)
    w, h = (int(v) for v in a.size.split("x"))
    img, worker, secs = generate(build_prompt(a.target), a.model, seed, w, h, a.steps, a.cfg)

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
    entry["attempts"].append({"source": "aihorde", "model": a.model, "seed": seed, "size": a.size, "steps": a.steps})
    man_f.write_text(json.dumps(man, indent=1))
    print(f"saved {dest.name} after {secs}s (worker: {worker})")
    if a.no_process:
        return
    env = dict(os.environ, BOOK_DIR=str(ROOT))
    subprocess.run([sys.executable, str(REPO / "tools" / "process.py"), str(dest)], check=True, env=env)
    PREV.mkdir(parents=True, exist_ok=True)
    im = Image.open(ROOT / "pages" / "art300" / f"{name}.png").convert("L")
    im.thumbnail((1000, 1250))
    im.save(PREV / f"{name}.png")


if __name__ == "__main__":
    main()
