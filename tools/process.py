"""Turn a raw AI line-art image into clean, pure black-and-white print art.

raw PNG -> trim white border -> smooth upscale to the art box -> threshold (pure 1-bit)
-> remove specks -> save 600 DPI (for the PDF) and 300 DPI (pages/) bitmaps + a QC report.

Usage: python tools/process.py pages/raw/scene_07.png [more files...]
"""
import json
import os
import pathlib
import sys

import cv2
import numpy as np
from PIL import Image

REPO = pathlib.Path(__file__).resolve().parent.parent
ROOT = pathlib.Path(os.environ["BOOK_DIR"]).resolve() if os.environ.get("BOOK_DIR") else REPO
ART_W_IN, ART_H_IN = 7.0, 8.75          # art box on the page (4:5)
SPECK_MAX_IN2 = 0.0004                   # black specks smaller than this are removed


def trim(gray, thr=200, pad=6):
    ys, xs = np.where(gray < thr)
    if len(xs) == 0:
        return gray
    y0, y1 = max(ys.min() - pad, 0), min(ys.max() + pad, gray.shape[0])
    x0, x1 = max(xs.min() - pad, 0), min(xs.max() + pad, gray.shape[1])
    return gray[y0:y1, x0:x1]


def fit(gray, dpi):
    bw, bh = int(ART_W_IN * dpi), int(ART_H_IN * dpi)
    h, w = gray.shape
    s = min(bw / w, bh / h)
    nw, nh = int(round(w * s)), int(round(h * s))
    up = cv2.resize(gray, (nw, nh), interpolation=cv2.INTER_CUBIC)
    canvas = np.full((bh, bw), 255, np.uint8)
    ox, oy = (bw - nw) // 2, (bh - nh) // 2
    canvas[oy:oy + nh, ox:ox + nw] = up
    return canvas


def binarize(gray, dpi):
    g = cv2.GaussianBlur(gray, (0, 0), sigmaX=dpi / 300 * 0.9)
    black = g < 150
    # remove tiny black specks
    n, lab, stats, _ = cv2.connectedComponentsWithStats(black.astype(np.uint8), 8)
    speck_px = SPECK_MAX_IN2 * dpi * dpi
    small = np.where(stats[:, cv2.CC_STAT_AREA] < speck_px)[0]
    small = small[small != 0]
    removed = len(small)
    if removed:
        black[np.isin(lab, small)] = False
    return black, removed


def hollow_big_fills(black, dpi, min_area_in2=0.02, min_span_in=0.3, border_in=0.03):
    """Turn large solid black areas (hair masses, wristbands, emblems) into outlines a child can colour.
    Only fills whose core is >= min_area_in2 or >= min_span_in wide are opened; pupils, buttons and bold
    outlines up to about 0.06 in wide stay solid.  Returns the number of fills opened."""
    b = black.astype(np.uint8)
    dist = cv2.distanceTransform(b, cv2.DIST_L2, 5)
    core = (dist > border_in * dpi).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(core, 8)
    opened = 0
    for i in range(1, n):
        area = st[i, cv2.CC_STAT_AREA] / dpi / dpi
        span = max(st[i, cv2.CC_STAT_WIDTH], st[i, cv2.CC_STAT_HEIGHT]) / dpi
        if area >= min_area_in2 or span >= min_span_in:
            black[lab == i] = False
            opened += 1
    return opened


def qc(raw_gray, black, dpi):
    # 1) solid black fill: pixels deeper than 0.04 in inside black strokes (stroke wider than 0.08 in)
    dist = cv2.distanceTransform(black.astype(np.uint8), cv2.DIST_L2, 5)
    deep = dist > 0.04 * dpi
    n, lab, stats, _ = cv2.connectedComponentsWithStats(deep.astype(np.uint8), 8)
    blobs = sorted([int(a) for a in stats[1:, cv2.CC_STAT_AREA]], reverse=True)
    # area of the black blob each deep core belongs to (approximate: core area x 4)
    big_fill_in2 = sum(blobs) / dpi / dpi * 4
    # 2) gray shading in the raw image: mid-tones that survive an opening (not just anti-aliased edges)
    mid = ((raw_gray > 70) & (raw_gray < 200)).astype(np.uint8)
    mid = cv2.morphologyEx(mid, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    gray_frac = float(mid.mean())
    # 3) ink coverage and tiny white islands (hard-to-color areas)
    ink = float(black.mean())
    white = (~black).astype(np.uint8)
    n2, lab2, st2, _ = cv2.connectedComponentsWithStats(white, 4)
    tiny = int(((st2[1:, cv2.CC_STAT_AREA] / dpi / dpi) < 0.005).sum())
    regions = int(((st2[1:, cv2.CC_STAT_AREA] / dpi / dpi) >= 0.05).sum())
    flags = []
    if big_fill_in2 > 0.6:
        flags.append("large solid black areas")
    if gray_frac > 0.01:
        flags.append("gray shading in raw")
    if ink > 0.22:
        flags.append("very dense ink")
    return {"solid_black_in2": round(big_fill_in2, 2), "largest_cores_px": blobs[:3],
            "raw_gray_frac": round(gray_frac, 4), "ink_coverage": round(ink, 3),
            "tiny_white_islands": tiny, "colorable_regions": regions, "flags": flags}


def process(path):
    path = pathlib.Path(path)
    raw = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)
    raw_t = trim(raw)
    out = {}
    for dpi in (600, 300):
        g = fit(raw_t, dpi)
        black, removed = binarize(g, dpi)
        opened = hollow_big_fills(black, dpi)
        img = Image.fromarray(np.where(black, 0, 255).astype(np.uint8)).convert("1")
        dest = ROOT / "pages" / ("art600" if dpi == 600 else "art300")
        dest.mkdir(parents=True, exist_ok=True)
        img.save(dest / (path.stem + ".png"), dpi=(dpi, dpi), optimize=True)
        if dpi == 300:
            out = qc(fit(raw_t, 300), black, 300)
            out["specks_removed"] = removed
            out["fills_opened"] = opened
    out["file"] = path.name
    return out


if __name__ == "__main__":
    reports = [process(p) for p in sys.argv[1:]]
    qc_file = ROOT / "pages" / "qc_auto.json"
    allq = json.loads(qc_file.read_text()) if qc_file.exists() else {}
    for r in reports:
        allq[r["file"]] = r
        print(json.dumps(r))
    qc_file.write_text(json.dumps(allq, indent=1))
