"""Assemble a composite page from separately drawn layers (the reliable way to put many correct,
distinct characters on one page: each layer has at most two named characters).

  BOOK_DIR=book2 python tools/composite.py 3                       -> pages/raw/scene_03.png from the spec's "compose"
  BOOK_DIR=book2 python tools/composite.py 3 --pick kota=scene_03_kota_s2 --out pages/raw/scene_03.png
  python tools/composite.py --demo bg.png fig1.png fig2.png --out demo.png   (quick test without a spec)

How it works: every figure layer is black line art on blank white. The outside white is flood-filled from the
image border (after sealing small gaps in the outlines), so everything else is the figure's silhouette. The
silhouette (with a thin white halo) is scaled, its lines are thickened to match the background's line weight,
and it is pasted over the background, later layers covering earlier ones. Output is pure black and white.
compose entries: {"layer": id, "x": left, "y": top, "h": height}  as fractions of the page; "flip": true mirrors; "rot": degrees tilts; "hollow": true opens solid black;
                 "file": stem picks a chosen candidate (e.g. scene_03_kota_s2), --pick overrides it.
                 {"shape": "ball"|"clock", "x", "y" (centre), "h" (diameter), "motion", "angle"} is drawn in code on top
                 (a ball in flight or under a palm, a clock with one hand and no numbers: things klein gets wrong).
                 {"shape": "shadow", "x", "y", "w", "h"} oval under a jumper; {"shape": "line"|"path", "pts": [[x, y], ...]}
                 floor line (under the figures) or dashed ball path (on top); {"erase": [x0, y0, x1, y1]} wipes background marks.
"""
import argparse
import json
import os
import pathlib
import sys

import cv2
import numpy as np

REPO = pathlib.Path(__file__).resolve().parent.parent
ROOT = pathlib.Path(os.environ["BOOK_DIR"]).resolve() if os.environ.get("BOOK_DIR") else REPO
SCALE = 2            # work at 2x the generated size so pasted lines stay smooth
SEAL = 6             # px (at generated size) used to seal gaps in outlines before the flood fill
HALO = 3             # px white halo kept around a figure


def to_bw(path, scale=SCALE):
    g = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)
    if g is None:
        sys.exit(f"cannot read {path}")
    g = cv2.resize(g, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC)
    g = cv2.GaussianBlur(g, (0, 0), 0.8 * scale / 2)
    return (g < 140).astype(np.uint8)            # 1 = ink


def stroke_px(ink):
    d = cv2.distanceTransform(ink, cv2.DIST_L2, 5)
    v = d[(ink > 0) & (d > 0)]
    return 4 * float(np.median(v)) if v.size else 0.0


def hollow(ink, core=15, min_area=1200):
    """Solid black patches (hair, hems) copied from an old sheet become outlines: every black area wide enough to hold
    a core x core square and larger than min_area px is whitened inside, leaving its rim. Pupils stay (too small)."""
    k = cv2.getStructuringElement(cv2.MORPH_RECT, (core, core))
    cores = cv2.erode(ink.astype(np.uint8), k)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(cores, connectivity=8)
    big = np.isin(lab, [i for i in range(1, n) if stats[i, cv2.CC_STAT_AREA] >= min_area]).astype(np.uint8)
    grow = cv2.dilate(big, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (core - 8, core - 8)))
    return ink * (1 - grow)


def cutout(ink):
    """Return (ink_crop, mask_crop): the figure and its silhouette mask, cropped to the bounding box."""
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * SEAL * SCALE + 1, 2 * SEAL * SCALE + 1))
    sealed = cv2.dilate(ink, k)
    h, w = sealed.shape
    free = (sealed == 0).astype(np.uint8)
    pad = cv2.copyMakeBorder(free, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=1)
    ffmask = np.zeros((h + 4, w + 4), np.uint8)
    cv2.floodFill(pad, ffmask, (0, 0), 2)
    outside = pad[1:-1, 1:-1] == 2
    inside = (~outside).astype(np.uint8)
    # shrink the sealed silhouette back to the real outline plus a small halo
    back = max(SEAL * SCALE - HALO * SCALE, 0)
    if back:
        inside = cv2.erode(inside, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * back + 1, 2 * back + 1)))
    inside = np.maximum(inside, ink)
    n, lab, st, _ = cv2.connectedComponentsWithStats(inside, 8)
    keep = np.zeros_like(inside)
    big = max(st[1:, cv2.CC_STAT_AREA].max() if n > 1 else 0, 1)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] >= 0.004 * big:      # drop specks, keep sparkles and motion marks
            keep[lab == i] = 1
    ys, xs = np.where(keep > 0)
    if not xs.size:
        sys.exit("empty figure layer")
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    return (ink * keep)[y0:y1, x0:x1], keep[y0:y1, x0:x1]


def place(canvas, ink, mask, x, y, hgt, flip, target_stroke, rot=0):
    s = hgt / ink.shape[0]
    size = (max(1, round(ink.shape[1] * s)), max(1, round(hgt)))
    soft = cv2.resize((ink * 255).astype(np.uint8), size, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
    ink2 = (soft > (140 if s < 0.5 else 96)).astype(np.uint8)   # small far figures: keep eyes and fingers open
    mask2 = (cv2.resize((mask * 255).astype(np.uint8), size, interpolation=cv2.INTER_AREA) > 100).astype(np.uint8)
    far = min(1.0, max(0.45, hgt / (0.5 * canvas.shape[0])))       # a figure under half the page gets lighter lines
    grow = target_stroke * far - stroke_px(ink2)
    if grow >= 1.5:                                        # match the background's line weight
        r = int(round(grow / 2))
        ink2 = cv2.dilate(ink2, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)))
        mask2 = np.maximum(mask2, ink2)
    if flip:
        ink2, mask2 = ink2[:, ::-1], mask2[:, ::-1]
    if rot:                                                # tilt a figure toward the action (degrees, + = clockwise)
        h0, w0 = ink2.shape
        M = cv2.getRotationMatrix2D((w0 / 2, h0 / 2), -rot, 1.0)
        c, s_ = abs(M[0, 0]), abs(M[0, 1])
        w1, h1 = int(h0 * s_ + w0 * c), int(h0 * c + w0 * s_)
        M[0, 2] += (w1 - w0) / 2
        M[1, 2] += (h1 - h0) / 2
        ink2 = cv2.warpAffine(ink2, M, (w1, h1), flags=cv2.INTER_NEAREST)
        mask2 = cv2.warpAffine(mask2, M, (w1, h1), flags=cv2.INTER_NEAREST)
        x, y = x - (w1 - w0) / 2, y - (h1 - h0) / 2      # keep the same centre
    H, W = canvas.shape
    x0, y0 = int(round(x)), int(round(y))
    xa, ya, xb, yb = max(x0, 0), max(y0, 0), min(x0 + ink2.shape[1], W), min(y0 + ink2.shape[0], H)
    if xa >= xb or ya >= yb:
        return (x0, y0, x0, y0)
    sub_i = ink2[ya - y0:yb - y0, xa - x0:xb - x0]
    sub_m = mask2[ya - y0:yb - y0, xa - x0:xb - x0]
    region = canvas[ya:yb, xa:xb]
    region[sub_m > 0] = sub_i[sub_m > 0]
    full_i, full_m = np.zeros_like(canvas, bool), np.zeros_like(canvas, bool)
    full_i[ya:yb, xa:xb], full_m[ya:yb, xa:xb] = sub_i > 0, sub_m > 0
    return (xa, ya, xb, yb), full_i, full_m


def draw_shape(canvas, c, target):
    """Objects the model gets wrong (a ball in motion, a clock) drawn in code: {"shape": "ball"|"clock",
    "x", "y" = centre, "h" = diameter (page-height fraction), "motion": "left|right|up|down|up-left|..." for three
    speed strokes on the trailing side, "angle": clock hand in degrees from 12 o'clock}."""
    H, W = canvas.shape
    cx, cy, r = c["x"] * W, c["y"] * H, c["h"] * H / 2
    t = max(2, int(round(target)))
    pt = lambda x, y: (int(round(x)), int(round(y)))
    cv2.circle(canvas, pt(cx, cy), int(r + t), 0, -1, cv2.LINE_8)            # white disc covers what is behind
    cv2.circle(canvas, pt(cx, cy), int(r), 1, t, cv2.LINE_8)
    if c["shape"] == "ball":                                                  # basketball seams, outlines only
        cv2.line(canvas, pt(cx - r, cy), pt(cx + r, cy), 1, max(2, t * 2 // 3), cv2.LINE_8)
        cv2.ellipse(canvas, pt(cx, cy), (int(r * 0.35), int(r)), 0, 0, 360, 1, max(2, t * 2 // 3), cv2.LINE_8)
        for sgn in (-1, 1):
            cv2.ellipse(canvas, pt(cx + sgn * r * 1.25, cy), (int(r * 0.75), int(r * 0.95)), 0,
                        90 + sgn * 90 - 40, 90 + sgn * 90 + 40, 1, max(2, t * 2 // 3), cv2.LINE_8)
    else:                                                                     # clock: one hand, no numbers
        a = np.radians(c.get("angle", 0))
        cv2.line(canvas, pt(cx, cy), pt(cx + 0.7 * r * np.sin(a), cy - 0.7 * r * np.cos(a)), 1, t, cv2.LINE_8)
        cv2.circle(canvas, pt(cx, cy), max(2, t), 1, -1)
    m = c.get("motion")
    if m:
        dx = (1 if "right" in m else -1 if "left" in m else 0)
        dy = (1 if "down" in m else -1 if "up" in m else 0)
        n = np.hypot(dx, dy) or 1
        ux, uy = -dx / n, -dy / n                                             # trailing side
        px, py = -uy, ux
        for k, off in enumerate((-0.55, 0, 0.55)):
            sx, sy = cx + ux * r * 1.35 + px * off * r, cy + uy * r * 1.35 + py * off * r
            L = r * (0.9 if k == 1 else 0.6)
            cv2.line(canvas, pt(sx, sy), pt(sx + ux * L, sy + uy * L), 1, max(2, t * 2 // 3), cv2.LINE_8)


UNDER = ("shadow", "line", "bottle", "bench", "towel")   # code shapes drawn on the background, before the figures


def outline_polys(canvas, polys, T):
    for poly in polys:
        poly = np.array(poly, np.int32)
        cv2.fillPoly(canvas, [poly], 0)
        cv2.polylines(canvas, [poly], True, 1, T, cv2.LINE_8)


def draw_under(canvas, c, target):
    """{"shape": "shadow", "x", "y" = centre, "w", "h" = oval size (page fractions)}: outline oval under a jumper.
    {"shape": "line", "pts": [[x, y], [x, y], ...]}: a floor line or edge (page fractions).
    {"shape": "bench", "x" = centre, "y" = floor under the legs, "w", "h"}: a plain wooden team bench, seat plank in
    perspective with a front edge, two legs.
    {"shape": "towel", "x" = centre, "y" = bottom, "w", "h"}: a folded towel with fold lines and a fringe."""
    H, W = canvas.shape
    t = max(2, int(round(target * 2 / 3)))
    T = max(2, int(round(target)))
    if c["shape"] == "bench":
        w, h, cx, yb = c["w"] * W, c["h"] * H, c["x"] * W, c["y"] * H
        x0, x1, ys = cx - w / 2, cx + w / 2, yb - h
        leg = 0.07 * w
        legs = [[[x0 + 0.08 * w + dx, ys], [x0 + 0.08 * w + dx + leg, ys], [x0 + 0.08 * w + dx + leg, yb],
                 [x0 + 0.08 * w + dx, yb]] for dx in (0, w * 0.84 - leg)]
        top = [[x0 + 0.04 * w, ys - 0.28 * h], [x1 - 0.04 * w, ys - 0.28 * h], [x1, ys - 0.12 * h], [x0, ys - 0.12 * h]]
        front = [[x0, ys - 0.12 * h], [x1, ys - 0.12 * h], [x1, ys + 0.06 * h], [x0, ys + 0.06 * h]]
        outline_polys(canvas, legs + [top, front], T)
        for k in (1, 2):                                  # plank lines on the seat
            y = ys - 0.28 * h + k * 0.16 * h / 3
            cv2.line(canvas, (int(x0 + 0.04 * w), int(y)), (int(x1 - 0.04 * w), int(y)), 1, t, cv2.LINE_8)
        return
    if c["shape"] == "towel":
        w, h, cx, yb = c["w"] * W, c["h"] * H, c["x"] * W, c["y"] * H
        x0, x1, y0 = cx - w / 2, cx + w / 2, yb - h
        outline_polys(canvas, [[[x0, y0 + 0.1 * h], [x1 - 0.06 * w, y0], [x1, yb - 0.1 * h], [x0 + 0.06 * w, yb]]], T)
        for f in (0.38, 0.68):                            # fold lines
            cv2.line(canvas, (int(x0 + 0.03 * w), int(y0 + f * h)), (int(x1 - 0.03 * w), int(y0 + (f - 0.1) * h)), 1, t,
                     cv2.LINE_8)
        for k in range(6):                                # fringe
            x = x0 + 0.1 * w + k * 0.14 * w
            yy = yb - 0.02 * h - k * 0.016 * h
            cv2.line(canvas, (int(x), int(yy)), (int(x - 0.02 * w), int(yy + 0.16 * h)), 1, t, cv2.LINE_8)
        return
    if c["shape"] == "bottle":                    # "x" = centre, "y" = bottom, "h" = height: a plain water bottle
        h = c["h"] * H
        w, cx, yb = 0.36 * h, c["x"] * W, c["y"] * H
        body = np.array([[cx - w / 2, yb], [cx - w / 2, yb - 0.72 * h], [cx - w / 4, yb - 0.84 * h],
                         [cx + w / 4, yb - 0.84 * h], [cx + w / 2, yb - 0.72 * h], [cx + w / 2, yb]], np.int32)
        cap = np.array([[cx - w / 4, yb - 0.84 * h], [cx - w / 4, yb - h], [cx + w / 4, yb - h],
                        [cx + w / 4, yb - 0.84 * h]], np.int32)
        T = max(2, int(round(target)))
        for poly in (body, cap):
            cv2.fillPoly(canvas, [poly], 0)
            cv2.polylines(canvas, [poly], True, 1, T, cv2.LINE_8)
        return
    if c["shape"] == "shadow":
        cv2.ellipse(canvas, (int(c["x"] * W), int(c["y"] * H)), (int(c["w"] * W / 2), int(c["h"] * H / 2)),
                    0, 0, 360, 1, t, cv2.LINE_8)
    else:
        pts = np.array([[p[0] * W, p[1] * H] for p in c["pts"]], np.int32)
        cv2.polylines(canvas, [pts], False, 1, max(2, int(round(target))), cv2.LINE_8)


def draw_seams(canvas, c, target):
    """{"shape": "seams", "x", "y" = centre, "h" = diameter}: basketball seam lines on a ball the model drew without
    them. Lines go only on white paper inside the circle and stop short of every existing line (fingers stay clean)."""
    H, W = canvas.shape
    cx, cy, r = c["x"] * W, c["y"] * H, c["h"] * H / 2
    t = max(2, int(round(target * 2 / 3)))
    tmp = np.zeros_like(canvas)
    pt = lambda x, y: (int(round(x)), int(round(y)))
    cv2.line(tmp, pt(cx - r, cy), pt(cx + r, cy), 1, t, cv2.LINE_8)
    cv2.ellipse(tmp, pt(cx, cy), (int(r * 0.35), int(r)), 0, 0, 360, 1, t, cv2.LINE_8)
    for sgn in (-1, 1):
        cv2.ellipse(tmp, pt(cx + sgn * r * 1.15, cy), (int(r * 0.75), int(r * 1.05)), 0, 0, 360, 1, t, cv2.LINE_8)
    inside = np.zeros_like(canvas)
    cv2.circle(inside, pt(cx, cy), int(r * 0.97), 1, -1)
    keep_off = cv2.dilate((canvas > 0).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3 * t, 3 * t)))
    canvas[(tmp > 0) & (inside > 0) & (keep_off == 0)] = 1


def draw_mark(canvas, c, target):
    """Team chest marks the model drops on small far figures, drawn on top of the shirt:
    {"shape": "star", "x", "y" = centre, "h" = height}: a five-pointed outline star, white inside.
    {"shape": "waves", "x", "y" = centre, "h" = height of the three lines' block, "w" = width}: three wavy lines."""
    H, W = canvas.shape
    t = max(2, int(round(target * 0.6)))
    cx, cy, h = c["x"] * W, c["y"] * H, c["h"] * H
    if c["shape"] == "star":
        R, r = h / 2, h / 2 * 0.42
        pts = np.array([[cx + (R if k % 2 == 0 else r) * np.sin(k * np.pi / 5),
                         cy - (R if k % 2 == 0 else r) * np.cos(k * np.pi / 5)] for k in range(10)], np.int32)
        cv2.fillPoly(canvas, [pts], 0)
        cv2.polylines(canvas, [pts], True, 1, t, cv2.LINE_8)
        return
    w = c.get("w", 1.4 * c["h"] * H / W) * W
    for k in range(3):
        y = cy - h / 2 + k * h / 2
        xs = np.linspace(cx - w / 2, cx + w / 2, 40)
        pts = np.array([[x, y + h * 0.12 * np.sin(2 * np.pi * (x - xs[0]) / (w / 2))] for x in xs], np.int32)
        cv2.polylines(canvas, [pts], False, 1, t, cv2.LINE_8)


def draw_path(canvas, c, target):
    """{"shape": "path", "pts": [[x, y], ...]}: a dashed line (the way a ball travels), drawn on top."""
    H, W = canvas.shape
    t = max(2, int(round(target * 2 / 3)))
    pts = [np.array([p[0] * W, p[1] * H]) for p in c["pts"]]
    dash = 0.012 * H
    for a, b in zip(pts, pts[1:]):
        L = np.linalg.norm(b - a)
        k = 0.0
        while k < L:
            p, q = a + (b - a) * k / L, a + (b - a) * min(k + dash, L) / L
            cv2.line(canvas, (int(p[0]), int(p[1])), (int(q[0]), int(q[1])), 1, t, cv2.LINE_8)
            k += 2 * dash


def compose(bg_path, items, out_path, shapes=(), erase=()):
    """items: list of (path, x, y, h, flip) with x, y, h as page fractions; x/y None = auto row along the bottom.
    shapes: code-drawn objects (see draw_shape), drawn after the figures."""
    canvas = to_bw(bg_path)
    H, W = canvas.shape
    target = stroke_px(canvas)
    for e in erase:                                       # [x0, y0, x1, y1] page fractions: wipe marks on the background
        canvas[int(e[1] * H):int(e[3] * H), int(e[0] * W):int(e[2] * W)] = 0
    for c in shapes:
        if c["shape"] in UNDER:
            draw_under(canvas, c, target)
    report = []
    placed = []
    for i, (path, x, y, h, flip, *rest) in enumerate(items):
        bw = to_bw(path)
        if len(rest) > 1 and rest[1]:
            bw = hollow(bw)
        ink, mask = cutout(bw)
        hgt = (h or 0.5) * H
        if x is None:
            x = (0.05 + 0.9 * i / max(len(items), 1))
        if y is None:
            y = 0.95 - (h or 0.5)
        box, full_i, full_m = place(canvas, ink, mask, x * W, y * H, hgt, bool(flip), target, (rest or [0])[0] or 0)
        placed.append((len(report), box, full_i, full_m))
        report.append({"layer": pathlib.Path(path).stem, "box_frac": [round(box[0] / W, 3), round(box[1] / H, 3), round(box[2] / W, 3), round(box[3] / H, 3)],
                       "aspect_w_over_h": round(ink.shape[1] / ink.shape[0], 3)})
    for k, (ri, box, full_i, _) in enumerate(placed):     # occlusion: how much of each figure later figures hide
        later = np.zeros_like(canvas, bool)
        for _, _, _, m in placed[k + 1:]:
            later |= m
        tot = full_i.sum()
        top = full_i.copy()
        top[box[1] + int(0.15 * (box[3] - box[1])):, :] = False   # the top 15%: raised hands, heads
        hid, hid_top = (full_i & later).sum() / max(tot, 1), (top & later).sum() / max(top.sum(), 1)
        report[ri]["hidden"], report[ri]["hidden_top15"] = round(float(hid), 3), round(float(hid_top), 3)
        if hid_top > 0.10:
            print(f"WARNING: {report[ri]['layer']}: {hid_top:.0%} of its top (hands/head) is hidden by a later layer")
    for c in shapes:
        if c["shape"] in UNDER:
            continue
        if c["shape"] == "path":
            draw_path(canvas, c, target)
        elif c["shape"] in ("star", "waves"):
            draw_mark(canvas, c, target)
        elif c["shape"] == "seams":
            draw_seams(canvas, c, target)
        else:
            draw_shape(canvas, c, target)
        report.append({"shape": c["shape"], "at": [c.get("x"), c.get("y")], "h": c.get("h")})
    out = np.where(canvas > 0, 0, 255).astype(np.uint8)
    pathlib.Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(out_path), out)
    print(json.dumps({"out": str(out_path), "size": [W, H], "background_stroke_px": round(target, 1), "layers": report}, indent=1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scene", nargs="?")
    ap.add_argument("--pick", action="append", default=[], help="layer=file_stem to use another candidate for a layer")
    ap.add_argument("--out")
    ap.add_argument("--demo", nargs="+")
    a = ap.parse_args()
    if a.demo:
        bg, figs = a.demo[0], a.demo[1:]
        compose(bg, [(f, None, None, 0.55, False) for f in figs], a.out or "demo_composite.png")
        return
    n = int(a.scene)
    spec = next(s for s in json.loads((ROOT / "story" / "scenes_v2.json").read_text(encoding="utf-8"))["scenes"] if s["n"] == n)
    picks = dict(p.split("=", 1) for p in a.pick)
    raw = ROOT / "pages" / "raw"
    path = lambda c: raw / (picks.get(c["layer"], c.get("file", f"scene_{n:02d}_{c['layer']}")) + ".png")
    comp = spec["compose"]
    items = [(path(c), c.get("x"), c.get("y"), c.get("h"), c.get("flip"), c.get("rot", 0), c.get("hollow", False)) for c in comp[1:] if "layer" in c]
    shapes = [c for c in comp if "shape" in c]
    erase = [c["erase"] for c in comp if "erase" in c]
    out = pathlib.Path(a.out or (raw / f"scene_{n:02d}.png"))
    compose(path(comp[0]), items, out, shapes, erase)
    if not a.out:   # keep the cleaned print file in step with the raw page (a stale art300 fooled the gate twice)
        import subprocess
        subprocess.run([sys.executable, str(REPO / "tools" / "process.py"), str(out)], check=True,
                       stdout=subprocess.DEVNULL)


if __name__ == "__main__":
    main()
