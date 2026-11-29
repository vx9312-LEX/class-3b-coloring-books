"""Draw one target with stable-diffusion.cpp (sd-cli) + FLUX.2 [klein] 4B on a plain CPU.
Made for GitHub Actions runners (4 CPU / 16 GB), see .github/workflows/draw.yml.

  BOOK_DIR=book2 python tools/ci_draw.py --target 7 --models ~/models --sd ./sd/sd-cli --out out
Writes out/<name>.png and out/<name>.json (prompt, seed, references, seconds).
"""
import argparse
import json
import os
import pathlib
import subprocess
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import prompt as prompt_mod          # noqa: E402
import refs as refs_mod              # noqa: E402
import spec_v2                       # noqa: E402

NOTES = {
    "chars": ("The reference images are character design sheets. Draw the characters named below exactly as they "
              "look in the references (same hair, face, accessories) and in the same black-and-white line-art style. "
              "Do not copy the poses or the plain background. {who} Draw a completely new picture:\n\n"),
    "style": ("Use the reference image ONLY as a sample of the black-and-white line-art drawing style (line weight, "
              "white hair and clothes drawn as outlines, no black fills). The people in the reference are DIFFERENT "
              "characters: do not copy their hair, faces, clothes or accessories. Draw a completely new picture:\n\n"),
    "cover": ("The reference images are black-and-white character design sheets. Keep each named character's design "
              "exactly (hair shape, face, accessories) but paint them in FULL COLOR for a book cover. {who} "
              "Do not copy the poses or the plain background. Draw a completely new picture:\n\n"),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--target", required=True)
    ap.add_argument("--models", required=True)
    ap.add_argument("--sd", required=True)
    ap.add_argument("--out", default="out")
    ap.add_argument("--size", default="816x1024")
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--quant", default="Q8_0")
    ap.add_argument("--steps", type=int, default=4)
    ap.add_argument("--no-refs", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--cover-size", default="1024x1280")
    ap.add_argument("--upscale-model", default="")
    a = ap.parse_args()

    t = a.target
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    v2 = spec_v2.build(t)
    if v2:                                    # page or layer with a v2 spec: one reference image per character
        name, text, seed, mode = v2["name"], v2["text"], (a.seed if a.seed is not None else v2["seed"]), "v2-" + v2["kind"]
        ref_paths, used = ([], []) if a.no_refs else refs_mod.single_refs(v2["ref_ids"], out / f"refs_{name}")
        if used != v2["ref_ids"]:
            print(f"note: references used {used} instead of {v2['ref_ids']}")
    else:
        base = t.split("~")[0]
        variant = int(t.split("~")[1]) if "~" in t else 0
        name = (f"scene_{int(base):02d}" if base.isdigit() else ("cover_art" if base == "cover" else base.replace(":", "_").lower())) \
            + (f"_s{variant}" if variant else "")
        if base == "cover":
            a.size = a.cover_size
        seed = a.seed if a.seed is not None else ((int(base) * 101 if base.isdigit() else 7) + 2000 * variant)
        text = prompt_mod.build(base)
        ref_paths, who, mode = ([], "", "none") if a.no_refs else refs_mod.build_refs(base, prompt_mod.story, out / f"refs_{name}")
        if ref_paths:
            if base == "cover" and mode == "chars":
                mode = "cover"
            text = NOTES[mode].format(who=who) + text if mode in ("chars", "cover") else NOTES[mode] + text
    w, h = (int(v) for v in a.size.split("x"))

    models = pathlib.Path(a.models).expanduser()
    cmd = [a.sd,
           "--diffusion-model", str(models / f"flux-2-klein-4b-{a.quant}.gguf"),
           "--vae", str(models / "flux2-vae.safetensors"),
           "--llm", str(models / "Qwen3-4B-Q4_K_M.gguf"),
           "-p", text, "--cfg-scale", "1.0", "--sampling-method", "euler", "--steps", str(a.steps),
           "-W", str(w), "-H", str(h), "-s", str(seed), "-t", str(os.cpu_count() or 4),
           "-o", str(out / f"{name}.png"), "--diffusion-fa", "-v"]
    for r in ref_paths:
        cmd += ["-r", str(r)]
    if a.dry_run:
        print("NAME:", name, "| SEED:", seed, "| MODE:", mode, "| REFS:", [pathlib.Path(r).name for r in ref_paths])
        print("PROMPT:", text if mode.startswith("v2") else text[:420].replace(chr(10), " / "))
        return
    t0 = time.time()
    res = subprocess.run(cmd)
    secs = round(time.time() - t0)
    if res.returncode != 0 or not (out / f"{name}.png").exists():
        subprocess.run([a.sd, "--help"])
        sys.exit(f"sd-cli failed (exit {res.returncode}) after {secs}s")
    (out / f"{name}.json").write_text(json.dumps(
        {"target": t, "seed": seed, "size": a.size, "quant": a.quant, "steps": a.steps, "seconds": secs,
         "mode": mode, "refs": [p.name for p in ref_paths], "prompt": text}, indent=1), encoding="utf-8")
    print(f"drew {name}.png in {secs}s with {len(ref_paths)} reference image(s)")
    if a.upscale_model:
        up = out / f"{name}_x4.png"
        r2 = subprocess.run([a.sd, "-M", "upscale", "--upscale-model", a.upscale_model,
                             "-i", str(out / f"{name}.png"), "-o", str(up), "-t", str(os.cpu_count() or 4), "-v"])
        print("upscaled" if r2.returncode == 0 and up.exists() else f"upscale failed (exit {r2.returncode})")


if __name__ == "__main__":
    main()
