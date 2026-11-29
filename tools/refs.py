"""Reference images for a drawing target, so every page shows the same character designs.

Each book has story/refs.json:  NAME -> {"file": path, "box": [x0, y0, x1, y1]}  (paths relative to the repo).
"seed_file"/"seed_box" is a rough crop used only to draw the clean single-character sheet ("char:NAME").
A book can inherit another book's characters with {"inherit": "relative/path/to/refs.json"}.

build_refs(target) returns (list of PNG paths, text that tells the model who is where, mode).
"""
import json
import os
import pathlib

from PIL import Image

REPO = pathlib.Path(__file__).resolve().parent.parent
ROOT = pathlib.Path(os.environ["BOOK_DIR"]).resolve() if os.environ.get("BOOK_DIR") else REPO
SHEET_H = 640          # height of each character on the sheet
PER_SHEET = 4          # characters per reference image
MAX_SHEETS = 2


def load_refs(book_root=ROOT):
    f = book_root / "story" / "refs.json"
    data = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    out = {}
    if "inherit" in data:
        out.update(load_refs((f.parent / data["inherit"]).resolve().parent.parent))
    out.update({k: v for k, v in data.items() if k not in ("inherit", "style_ref")})
    return out


def style_ref(book_root=ROOT):
    f = book_root / "story" / "refs.json"
    data = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    return data.get("style_ref", "pages/raw/scene_06.png")


def crop_of(entry, seed=False):
    file = entry.get("seed_file") if seed else entry.get("file")
    box = entry.get("seed_box") if seed else entry.get("box")
    if not file or not (REPO / file).exists():
        return None
    im = Image.open(REPO / file).convert("RGB")
    return im.crop(tuple(box)) if box else im


def sheet(crops):
    scaled = [c.resize((max(1, round(c.width * SHEET_H / c.height)), SHEET_H), Image.LANCZOS) for c in crops]
    gap = 40
    w = sum(c.width for c in scaled) + gap * (len(scaled) + 1)
    w += (-w) % 16
    out = Image.new("RGB", (w, SHEET_H + 2 * gap + (-(SHEET_H + 2 * gap)) % 16), "white")
    x = gap
    for c in scaled:
        out.paste(c, (x, gap))
        x += c.width + gap
    return out


def single_refs(ref_ids, out_dir):
    """One reference image per character (law: never a multi-character sheet for a scene).
    Falls back from an outfit variant (KOTA_J) to the base sheet (KOTA) when the variant is not approved yet."""
    out_dir = pathlib.Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    table = load_refs()
    paths, used = [], []
    for i, rid in enumerate(ref_ids, 1):
        crop = crop_of(table.get(rid, {}))
        chosen = rid
        if crop is None and "_" in rid:
            chosen = rid.split("_")[0]
            crop = crop_of(table.get(chosen, {}))
        if crop is None:
            continue
        p = out_dir / f"ref_{i}_{chosen.lower()}.png"
        sheet([crop]).save(p)
        paths.append(p)
        used.append(chosen)
    return paths, used


def build_refs(target, story, out_dir):
    out_dir = pathlib.Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    refs = load_refs()
    if target.startswith("char:"):
        name = target.split(":", 1)[1]
        seed = crop_of(refs.get(name, {}), seed=True)
        if seed is not None:                      # redraw an existing character cleanly from a rough crop
            p = out_dir / "ref_seed.png"
            seed.save(p)
            if refs[name].get("seed_head"):       # outfit variant: the reference shows the head only, so the
                who = name.split('_J')[0].replace('_', ' ').title()   # old clothes cannot be copied
                return [p], (f"The reference image shows only the head of {who}. Keep this head exactly as it is "
                             "(hair shape, face, hair accessories) and draw the whole body under it, wearing the "
                             "clothes described below."), "chars"
            return [p], (f"The reference image shows {name.split('_J')[0].replace('_', ' ').title()} (other people in it must be "
                         "ignored). Redraw this same character alone."), "chars"
        return [REPO / style_ref()], "", "style"   # brand-new character: style sample only
    if target == "cover":
        wanted = story.get("cover", {}).get("chars", [])
    elif target.isdigit():
        wanted = next(s for s in story["scenes"] if s["n"] == int(target))["chars"]
    else:
        return [REPO / style_ref()], "", "style"
    have = [(k, crop_of(refs[k])) for k in wanted if k in refs]
    have = [(k, c) for k, c in have if c is not None][: PER_SHEET * MAX_SHEETS]
    if not have:
        return [REPO / style_ref()], "", "style"
    paths, notes = [], []
    for i in range(0, len(have), PER_SHEET):
        group = have[i:i + PER_SHEET]
        p = out_dir / f"ref_{i // PER_SHEET + 1}.png"
        sheet([c for _, c in group]).save(p)
        paths.append(p)
        names = ", ".join(k.replace("_", " ").title() for k, _ in group)
        notes.append(f"Reference image {i // PER_SHEET + 1} shows, from left to right: {names}.")
    return paths, " ".join(notes), "chars"
