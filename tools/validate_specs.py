"""Arithmetic and consistency checks for v2 scene specs (the laws applied BEFORE drawing).

  BOOK_DIR=book2 python tools/validate_specs.py                 -> check story/scenes_v2.json (all scenes + variety)
  BOOK_DIR=book2 python tools/validate_specs.py path/scene.json  -> check one spec file
Errors must be fixed before a page is generated; warnings are judgment calls. Exit code 1 when there are errors.
"""
import json
import os
import pathlib
import re
import sys

REPO = pathlib.Path(__file__).resolve().parent.parent
ROOT = pathlib.Path(os.environ["BOOK_DIR"]).resolve() if os.environ.get("BOOK_DIR") else REPO
WORDS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"]
SHOTS = {"close-up", "medium", "full", "wide", "very wide"}
ANGLES = {"eye-level", "low", "high", "birds-eye", "worms-eye", "over-shoulder", "back-row"}
BANNED = ["other classmates", "other kids", "other children", "classmates in the background", "sound effect",
          "headband", "manga effect", "speech bubble"]
TEAM = {"KOTA", "KENTA", "AIKO", "DAICHI", "SHO"}


def load_book():
    story = json.loads((ROOT / "story" / "story.json").read_text(encoding="utf-8"))
    f = ROOT / "story" / "scenes_v2.json"
    v2 = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    return story, v2


def words(s):
    return len(re.findall(r"[A-Za-z0-9']+", s or ""))


def check_prompt(label, prompt, named_ids, refs, tags, all_ids, total, E, W, min_words=45):
    n = words(prompt)
    if n < min_words:
        E.append(f"{label}: prompt too short ({n} words)")
    if n > 170:
        W.append(f"{label}: prompt long ({n} words); small text encoders drop the end")
    low = prompt.lower()
    for b in BANNED:
        if b in low:
            E.append(f"{label}: banned wording '{b}'")
    for i, rid in enumerate(refs, 1):
        cid = rid.split("_J")[0]
        first = tags.get(cid, cid).split(",")[0]
        if first.lower() not in low:
            E.append(f"{label}: {cid} is a reference but '{first}' is not named in the prompt")
        if f"image {i}" not in low:
            E.append(f"{label}: prompt never says 'image {i}' ({cid})")
    for cid in all_ids:
        first = tags.get(cid, cid).split(",")[0].lower()
        if cid not in named_ids and re.search(r"\b" + re.escape(first) + r"\b", low):
            E.append(f"{label}: prompt names {cid}, who is not in this picture (absent names pull in extra people)")
    if total is not None and total < len(WORDS):
        if total == 0:
            if "no people" not in low and "nobody" not in low:
                W.append(f"{label}: empty scene should say there are no people")
        elif f"exactly {WORDS[total]}" not in low:
            E.append(f"{label}: prompt must state the head count: 'Exactly {WORDS[total]} ...'")


def check(spec, story, v2, E, W):
    n = spec.get("n")
    L = f"scene {n}"
    tags, roster = v2.get("tags", {}), v2.get("roster", {})
    chars = set(story["characters"])
    base_ids = {c for c in chars if not c.endswith("_J")}
    for k in ("n", "text", "route", "outfit", "story_sentence", "named", "extras", "people_total", "props", "setting",
              "camera", "idea", "reality"):
        if k not in spec:
            E.append(f"{L}: missing '{k}'")
    if E and any(e.startswith(L + ": missing") for e in E):
        return
    orig = next((s["text"] for s in story["scenes"] if s["n"] == n), None)
    if orig and spec["text"] != orig and not spec.get("text_changed"):
        E.append(f"{L}: story text differs from story.json (set text_changed and give a reason, or restore it)")
    named = spec["named"]
    ids = [c["id"] for c in named]
    if len(set(ids)) != len(ids):
        E.append(f"{L}: a named character is listed twice")
    for c in named:
        if c["id"] not in base_ids:
            E.append(f"{L}: unknown character {c['id']}")
        for k in ("where", "action", "emotion"):
            if not c.get(k):
                E.append(f"{L}: {c['id']} has no {k}")
    ex = spec["extras"]
    who = ex.get("who", [])
    if not (ex.get("min", 0) <= len(who) <= ex.get("max", 0)) and ex.get("max") is not None:
        E.append(f"{L}: extras.who has {len(who)} entries, outside min..max {ex.get('min')}..{ex.get('max')}")
    wid = [w.get("id") for w in who]
    if len(set(wid)) != len(wid):
        E.append(f"{L}: the same extra appears twice (no clones)")
    for w in wid:
        if w not in roster:
            E.append(f"{L}: extra {w} is not in the roster")
    pt = spec["people_total"]
    if pt.get("min") != len(named) + ex.get("min", 0):
        E.append(f"{L}: people_total.min {pt.get('min')} != named {len(named)} + extras.min {ex.get('min', 0)}")
    if ex.get("max") is not None and pt.get("max") != len(named) + ex.get("max", 0):
        E.append(f"{L}: people_total.max {pt.get('max')} != named {len(named)} + extras.max {ex.get('max', 0)}")
    cam = spec["camera"]
    if cam.get("shot") not in SHOTS:
        E.append(f"{L}: camera.shot '{cam.get('shot')}' not in {sorted(SHOTS)}")
    if cam.get("angle") not in ANGLES:
        E.append(f"{L}: camera.angle '{cam.get('angle')}' not in {sorted(ANGLES)}")
    if len(spec["idea"]) < 40:
        E.append(f"{L}: idea line too thin - name something specific and visible")
    if not 1 <= len(spec["reality"]) <= 4:
        E.append(f"{L}: give 1-3 real-life facts the picture must respect")
    if spec["outfit"] not in ("school", "jersey"):
        E.append(f"{L}: outfit must be 'school' or 'jersey'")
    total = pt.get("min") if pt.get("min") == pt.get("max") else None
    if spec["route"] == "klein":
        visible = [c for c in named if c.get("face_visible", True)]
        refs = [c.get("ref", c["id"]) for c in named if c.get("ref") is not False]
        if len(visible) > 3:
            E.append(f"{L}: {len(visible)} face-visible named characters in one generation (limit 2, 3 at most)")
        elif len(visible) == 3:
            W.append(f"{L}: 3 face-visible named characters in one generation is risky on klein 4B")
        if len(refs) > 4:
            E.append(f"{L}: more than 4 reference images")
        for c in named:
            r = c.get("ref", c["id"])
            if r and spec["outfit"] == "jersey" and c["id"] in TEAM and not str(r).endswith("_J"):
                E.append(f"{L}: {c['id']} plays in a jersey scene but uses the school-uniform sheet (use {c['id']}_J)")
            if r and spec["outfit"] == "school" and str(r).endswith("_J"):
                E.append(f"{L}: {c['id']} uses the jersey sheet in a school-uniform scene")
        check_prompt(L, spec.get("prompt_scene", ""), set(ids), refs, tags, base_ids, total, E, W)
    elif spec["route"] == "composite":
        layers = {l["id"]: l for l in spec.get("layers", [])}
        if not layers:
            E.append(f"{L}: composite page without layers")
        seen = []
        for l in layers.values():
            refs = l.get("refs", [])
            if l.get("kind") == "background":
                if refs:
                    E.append(f"{L}/{l['id']}: a background layer takes no character references")
                check_prompt(f"{L}/{l['id']}", l["prompt"], set(), [], tags, base_ids, None, E, W, min_words=20)
                continue
            if len(refs) > 2:
                E.append(f"{L}/{l['id']}: more than 2 named characters in one figure layer")
            seen += [r.split("_J")[0] for r in refs]
            for r in refs:
                cid = r.split("_J")[0]
                if spec["outfit"] == "jersey" and cid in TEAM and not r.endswith("_J"):
                    E.append(f"{L}/{l['id']}: {cid} needs the jersey sheet ({cid}_J)")
            ltotal = l.get("people", len(refs))
            check_prompt(f"{L}/{l['id']}", l["prompt"], {r.split('_J')[0] for r in refs}, refs, tags, base_ids, ltotal, E, W, min_words=30)
        if sorted(seen) != sorted(ids):
            E.append(f"{L}: layers draw {sorted(seen)} but the page names {sorted(ids)} (each exactly once)")
        comp = spec.get("compose", [])
        if not comp or layers.get(comp[0].get("layer"), {}).get("kind") != "background":
            E.append(f"{L}: compose must start with the background layer")
        for cpos in comp:
            if "erase" in cpos:
                if len(cpos["erase"]) != 4:
                    E.append(f"{L}: erase needs [x0, y0, x1, y1]")
                continue
            if "shape" in cpos:                     # code-drawn object (tools/composite.py)
                sh = cpos["shape"]
                if sh in ("ball", "clock") and not 0.02 <= cpos.get("h", 0) <= 0.2:
                    E.append(f"{L}: bad code shape {cpos}")
                elif sh in ("line", "path") and len(cpos.get("pts", [])) < 2:
                    E.append(f"{L}: {sh} needs at least two points")
                elif sh == "bottle" and not 0.02 <= cpos.get("h", 0) <= 0.2:
                    E.append(f"{L}: bad bottle {cpos}")
                elif sh not in ("ball", "clock", "shadow", "line", "path", "bottle", "bench", "towel", "star", "waves", "seams"):
                    E.append(f"{L}: unknown code shape {sh}")
                continue
            if cpos.get("layer") not in layers:
                E.append(f"{L}: compose uses unknown layer {cpos.get('layer')}")
            if "h" in cpos and not 0.1 <= cpos["h"] <= 1.4:   # above 1.0 = a figure cropped by the page edge
                E.append(f"{L}: layer height {cpos['h']} out of range")
    else:
        E.append(f"{L}: route must be 'klein' or 'composite'")


def main():
    story, v2 = load_book()
    E, W = [], []
    if len(sys.argv) > 1:
        spec = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
        check(spec, story, v2, E, W)
    else:
        scenes = sorted(v2.get("scenes", []), key=lambda s: s["n"])
        for s in scenes:
            check(s, story, v2, E, W)
        cams = [(s["n"], s.get("camera", {}).get("shot"), s.get("camera", {}).get("angle")) for s in scenes]
        for a, b in zip(cams, cams[1:]):
            if b[0] == a[0] + 1 and a[1:] == b[1:]:
                E.append(f"scenes {a[0]} and {b[0]}: same shot and angle on consecutive pages ({a[1]}, {a[2]})")
        if len(scenes) >= 20:
            kinds = {c[1:] for c in cams}
            if len(kinds) < 6:
                E.append(f"only {len(kinds)} different shot/angle pairs in the book (need 6+)")
            comp = [s["n"] for s in scenes if s.get("route") == "composite"]
            print(f"{len(scenes)} scenes, {len(kinds)} shot/angle pairs, composite pages: {comp}")
    for w in W:
        print("warning:", w)
    for e in E:
        print("ERROR:", e)
    print("OK" if not E else f"{len(E)} error(s)")
    sys.exit(1 if E else 0)


if __name__ == "__main__":
    main()
