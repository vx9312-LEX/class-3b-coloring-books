"""Generate a page with the official FLUX.2 [klein] 4B Space on Hugging Face (Apache-2.0 model),
through the Space's public "Use via API" endpoint. No account needed; the anonymous GPU quota is limited.

Usage (BOOK_DIR selects the book):
  python tools/gen_hf.py 7 --ref story/character_lineup_raw.png --ref pages/raw/scene_05.png
  python tools/gen_hf.py lineup --name lineup --ref ...
  options: --seed N  --name custom  --size 816x1024 (the Space allows at most 1024 px per side)  --extra "more instructions"  --no-process
With --ref, the reference images guide the drawing style and the character designs.
After saving, the image is cleaned (tools/process.py) and a preview is written to pages/preview/.
"""
import argparse
import json
import os
import pathlib
import shutil
import subprocess
import sys
import time

from gradio_client import Client, handle_file
from PIL import Image

REPO = pathlib.Path(__file__).resolve().parent.parent
ROOT = pathlib.Path(os.environ["BOOK_DIR"]).resolve() if os.environ.get("BOOK_DIR") else REPO
RAW, PREV = ROOT / "pages" / "raw", ROOT / "pages" / "preview"
SPACE = "black-forest-labs/FLUX.2-klein-4B"
REF_NOTES = {
    # reference shows the same characters that are in the new picture
    "chars": ("The reference images are character design sheets. Draw the characters named below exactly as they "
              "look in the references (same hair, face, accessories) and in the same black-and-white line-art style. "
              "Do not copy the poses or the plain background. Draw a completely new picture:\n\n"),
    # reference is only a style sample; its characters must NOT appear
    "style": ("Use the reference image ONLY as a sample of the black-and-white line-art drawing style (line weight, "
              "white hair and clothes drawn as outlines, no black fills). The people in the reference are DIFFERENT "
              "characters: do not copy their hair, faces, clothes or accessories. Draw a completely new picture:\n\n"),
}


def build_prompt(target):
    env = dict(os.environ, BOOK_DIR=str(ROOT))
    out = subprocess.run([sys.executable, str(REPO / "tools" / "prompt.py"), target],
                         capture_output=True, text=True, env=env, check=True)
    return out.stdout.strip()


def generate(prompt, seed, refs, w, h, refmode="chars"):
    c = Client(SPACE, verbose=False)
    imgs = [{"image": handle_file(str(r)), "caption": None} for r in refs]
    res = c.predict(prompt=(REF_NOTES[refmode] + prompt) if refs else prompt, input_images=imgs,
                    mode_choice="Distilled (4 steps)", seed=seed, randomize_seed=False,
                    width=w, height=h, num_inference_steps=4, guidance_scale=1.0,
                    prompt_upsampling=False, api_name="/infer")
    out = res[0] if isinstance(res, (list, tuple)) else res
    if isinstance(out, dict):
        out = out.get("path") or out.get("url")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target")
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--ref", action="append", default=[])
    ap.add_argument("--name", default=None)
    ap.add_argument("--size", default="816x1024")
    ap.add_argument("--extra", default="")
    ap.add_argument("--no-process", action="store_true")
    ap.add_argument("--refmode", choices=["chars", "style"], default="chars")
    a = ap.parse_args()
    name = a.name or (f"scene_{int(a.target):02d}" if a.target.isdigit() else a.target.replace(":", "_").lower())
    seed = a.seed if a.seed is not None else (int(a.target) * 101 if a.target.isdigit() else 7)
    w, h = (int(v) for v in a.size.split("x"))
    prompt = build_prompt(a.target)
    if a.extra:
        prompt += "\n" + a.extra
    t = time.time()
    path = generate(prompt, seed, a.ref, w, h, a.refmode)

    RAW.mkdir(parents=True, exist_ok=True)
    man_f = RAW / "manifest.json"
    man = json.loads(man_f.read_text()) if man_f.exists() else {}
    entry = man.setdefault(name, {"attempts": []})
    dest = RAW / f"{name}.png"
    if dest.exists():
        dest.rename(RAW / f"{name}.v{len(entry['attempts'])}.png")
    Image.open(path).convert("RGB").save(dest)
    entry["attempts"].append({"source": "hf-space " + SPACE, "seed": seed, "size": a.size,
                              "refs": [pathlib.Path(r).name for r in a.ref], "refmode": a.refmode, "extra": a.extra})
    man_f.write_text(json.dumps(man, indent=1))
    print(f"saved {dest.name} in {time.time() - t:.0f}s")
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
