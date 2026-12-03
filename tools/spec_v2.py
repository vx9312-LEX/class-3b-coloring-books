"""Scene specs v2: one contract per page (format: skill/anime-art-studio/references/17-scene-self-reading-gate.md).

<book>/story/scenes_v2.json = {"style": ..., "tags": {ID: short identity phrase}, "roster": {...}, "scenes": [spec, ...]}

Targets:  "9"        whole page from the spec's prompt_scene
          "9~2"      same page, seed variant 2 (several candidates, the gate picks)
          "3/kota"   one layer of a composite page (spec["layers"]), also "3/kota~2"
build(target) -> {"name", "text", "ref_ids", "seed", "kind"} or None when the scene has no v2 spec.
"""
import json
import os
import pathlib
import re

REPO = pathlib.Path(__file__).resolve().parent.parent
ROOT = pathlib.Path(os.environ["BOOK_DIR"]).resolve() if os.environ.get("BOOK_DIR") else REPO
FILE = ROOT / "story" / "scenes_v2.json"

STYLE = ("Black ink outline drawing on pure white paper, a page of a children's coloring book in classic 1990s "
         "Japanese anime style: bold clean outlines of even medium weight, big expressive eyes, childlike proportions. "
         "Every shape is a closed outline left white inside: hair, clothes, shoes, emblems and balls are "
         "white with black outlines. Flat white areas only, no shading, no grey, no black-filled areas, no text. "
         "Every person has one head, two arms with five-fingered hands, two legs and two shoes; seated children show both knees and both shoes.")
FIGURE = ("The figures stand on a completely blank white background: full bodies visible from the top of the hair to "
          "the shoes, no ground line, no shadow, no scenery, nothing else in the picture.")
EMPTY = "The scene is empty: there are no people and no animals anywhere in the picture."
CLOSE = ("The child is drawn from the waist up on a completely blank white background: the top of the hair and both forearms "
         "and hands inside the picture, no scenery, nothing else in the picture.")
OBJECT = "The object is drawn alone on a completely blank white background: no people, no scenery, nothing else."


def data():
    return json.loads(FILE.read_text(encoding="utf-8")) if FILE.exists() else {"scenes": []}


def parse(target):
    m = re.fullmatch(r"(\d+)(?:/([A-Za-z0-9_]+))?(?:~(\d+))?", target)
    if not m:
        return None
    return int(m.group(1)), m.group(2), int(m.group(3) or 0)


def find(n):
    return next((s for s in data().get("scenes", []) if s.get("n") == n), None)


def ref_note(ref_ids, tags):
    if not ref_ids:
        return ""
    parts = [f"Reference image {i} is the design sheet of {tags.get(r.split('_J')[0], r).split(',')[0]}."
             for i, r in enumerate(ref_ids, 1)]
    return (" ".join(parts) + " Draw each of them exactly as designed there (same hair, face, body size and "
            "accessories) in the new pose described below; do not copy the sheet's standing pose or blank background.\n\n")


def build(target):
    p = parse(target)
    if not p:
        return None
    n, layer, variant = p
    spec = find(n)
    if not spec:
        return None
    d = data()
    tags, style = d.get("tags", {}), d.get("style", STYLE)
    seed = n * 101 + 2000 * variant
    name = f"scene_{n:02d}" + (f"_{layer}" if layer else "") + (f"_s{variant}" if variant else "")
    if layer:
        lay = next(l for l in spec["layers"] if l["id"] == layer)
        ref_ids = lay.get("refs", [])
        tail = {"background": EMPTY, "object": OBJECT, "closeup": CLOSE}.get(lay.get("kind"), FIGURE)
        text = ref_note(ref_ids, tags) + lay["prompt"].strip() + "\n\n" + tail + "\n\n" + style
        return {"name": name, "text": text, "ref_ids": ref_ids, "seed": seed, "kind": lay.get("kind", "figure"), "n": n}
    ref_ids = [c.get("ref", c["id"]) for c in spec.get("named", []) if c.get("ref") is not False][:4]
    text = ref_note(ref_ids, tags) + spec["prompt_scene"].strip() + "\n\n" + style
    return {"name": name, "text": text, "ref_ids": ref_ids, "seed": seed, "kind": "page", "n": n}


if __name__ == "__main__":
    import sys
    b = build(sys.argv[1])
    print(json.dumps(b, indent=1) if b else "no v2 spec for this target")
