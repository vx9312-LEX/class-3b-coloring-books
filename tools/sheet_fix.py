"""Code fixes for a reference sheet that the gate marked FIX (no redraw).

  python tools/sheet_fix.py IN.png OUT.png --erase x0,y0,x1,y1 [...] --hollow x0,y0,x1,y1 [...] --clear HAND/INNER [...]

--clear  whitens ink deeper than --keep px inside a closed shape (a fist) but only inside INNER: scribbles
         attached to the outline go, the outline band stays.

--erase  removes every black stroke that lies COMPLETELY inside the box (stray scribbles inside a fist,
         scratch marks on a cheek). Strokes that touch the box edge - outlines - are kept, so the
         drawing's real lines are never cut.
--hollow opens solid black fills inside the box (wristband blocks) with the eye-safe rule of
         skill/anime-art-studio/scripts/lineart.py, keeping an outline.
Prints what was removed so the change is reviewable; the gate must re-judge the fixed sheet.
"""
import argparse
import pathlib
import sys

import cv2
import numpy as np

MAX_CLEAR = 700                          # a scribble is a few hundred px; more means the outline would be lost
REPO = pathlib.Path(__file__).resolve().parent.parent


def box(s):
    return tuple(int(v) for v in s.split(","))


def erase_inside(gray, b):
    x0, y0, x1, y1 = b
    sub = gray[y0:y1, x0:x1]
    black = (sub < 160).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(black, 8)
    h, w = black.shape
    gone = 0
    for i in range(1, n):
        x, y, bw, bh, area = st[i]
        if x > 0 and y > 0 and x + bw < w and y + bh < h:
            m = cv2.dilate((lab == i).astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
            sub[m] = 255                      # also the grey anti-aliasing around the stroke
            gone += int(area)
    return gone


def clear_inside(gray, hand, b, keep=4):
    """Whiten ink inside box b that lies deeper than `keep` px inside the filled silhouette of the shape in box `hand`
    (a fist): scribbles attached to the outline go, the outline band itself stays."""
    hx0, hy0, hx1, hy1 = hand
    reg = gray[hy0:hy1, hx0:hx1]
    black = (reg < 160).astype(np.uint8)
    # outside = white pixels connected to the bottom, left or right edge of the hand box (the arm enters from the
    # top, so the fist interior, which connects upward into the arm, is not reached from those edges)
    white = (black == 0).astype(np.uint8)
    n, lab = cv2.connectedComponents(white, connectivity=4)
    edge = set(lab[-1, :]) | set(lab[:, 0]) | set(lab[:, -1])
    edge.discard(0)
    outside = np.isin(lab, list(edge)) & (white == 1)
    sil = (~outside).astype(np.uint8)              # filled silhouette
    depth = cv2.distanceTransform(sil, cv2.DIST_L2, 5)
    x0, y0, x1, y1 = b
    sel = np.zeros_like(black, bool)
    sel[y0 - hy0:y1 - hy0, x0 - hx0:x1 - hx0] = True
    hit = sel & (depth > keep) & (reg < 250)      # ink and its grey anti-aliasing
    if hit.sum() > MAX_CLEAR:
        print(f"  refused: {int(hit.sum())} px would go (more than {MAX_CLEAR}); the shape is probably not closed - check the boxes")
        return 0
    reg[hit] = 255
    return int(hit.sum())


def erase_thin(gray, b):
    """Whiten thin hatch/crease strokes (about 2 px or less) inside the box; thick outlines survive an opening and stay."""
    x0, y0, x1, y1 = b
    sub = gray[y0:y1, x0:x1]
    black = (sub < 160).astype(np.uint8)
    thick = cv2.dilate(cv2.morphologyEx(black, cv2.MORPH_OPEN, np.ones((4, 4), np.uint8)), np.ones((3, 3), np.uint8))
    thin = (sub < 250) & (thick == 0)
    sub[thin] = 255
    return int(thin.sum())


def hollow(gray, b, dpi=96):
    x0, y0, x1, y1 = b
    sub = gray[y0:y1, x0:x1]
    black = sub < 160
    dist = cv2.distanceTransform(black.astype(np.uint8), cv2.DIST_L2, 5)
    inner = dist > 2.5                      # keep about a 2-3 px outline of each solid block
    inner = cv2.dilate(inner.astype(np.uint8), np.ones((2, 2), np.uint8)).astype(bool) & (dist > 2.0)
    sub[inner] = 255
    halo = cv2.dilate(inner.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & (sub >= 120)
    sub[halo] = 255                           # grey specks left at the edge of the opened area
    return int(inner.sum())


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--erase", nargs="*", default=[], type=box)
    ap.add_argument("--clear", nargs="*", default=[], help="HANDBOX/INNERBOX pairs: x0,y0,x1,y1/x0,y0,x1,y1")
    ap.add_argument("--thin", nargs="*", default=[], type=box, help="erase thin strokes only (thick outlines stay)")
    ap.add_argument("--keep", type=int, default=4)
    ap.add_argument("--hollow", nargs="*", default=[], type=box)
    a = ap.parse_args()
    img = cv2.imread(a.src, cv2.IMREAD_GRAYSCALE)
    for b in a.erase:
        print("erase", b, "pixels removed:", erase_inside(img, b))
    for c in a.clear:
        hb, ib = (box(s) for s in c.split("/"))
        print("clear", hb, ib, "pixels removed:", clear_inside(img, hb, ib, a.keep))
    for b in a.thin:
        print("thin", b, "pixels removed:", erase_thin(img, b))
    for b in a.hollow:
        print("hollow", b, "pixels opened:", hollow(img, b))
    cv2.imwrite(a.dst, img)
    print("saved", a.dst)
