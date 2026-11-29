"""Line-art helpers for coloring pages (needs: pip install pillow numpy opencv-python-headless).

  python scripts/lineart.py check page.png [--dpi 300]
      Reports solid-black area, grey/shading area, ink coverage, number of colourable regions, tiny regions,
      and an estimated typical line width - the numbers a coloring page is judged by.
  python scripts/lineart.py clean raw.png out.png --width-in 7 --height-in 8.75 [--dpi 600]
      Trim white border, fit into the box, smooth-upscale, threshold to pure 1-bit, remove specks.
  python scripts/lineart.py hollow in.png out.png [--dpi 300] [--min-area-in2 0.02] [--min-span-in 0.3] [--border-px 6]
      Turn solid black blobs (hair, wristbands, emblems) into outlines a child can colour.
Works on any black-on-white line art (AI output, scans, code-drawn).
"""
import argparse
import sys

import cv2
import numpy as np
from PIL import Image


def load_gray(p):
    g = cv2.imread(p, cv2.IMREAD_GRAYSCALE)
    if g is None:
        sys.exit(f"cannot read {p}")
    return g


def check(p, dpi):
    g = load_gray(p)
    black = g < 128
    dist = cv2.distanceTransform(black.astype(np.uint8), cv2.DIST_L2, 5)
    deep = dist > 0.04 * dpi                     # stroke wider than ~0.08 in = a fill, not a line
    solid_in2 = deep.sum() / dpi / dpi * 4
    mid = ((g > 70) & (g < 200)).astype(np.uint8)
    mid = cv2.morphologyEx(mid, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats((~black).astype(np.uint8), 4)
    areas = st[1:, cv2.CC_STAT_AREA] / dpi / dpi
    widths = 2 * dist[black & (dist > 0)]
    typical = float(np.median(widths)) if widths.size else 0.0
    print(f"size: {g.shape[1]}x{g.shape[0]} px at {dpi} dpi = {g.shape[1]/dpi:.2f} x {g.shape[0]/dpi:.2f} in")
    print(f"ink coverage: {black.mean():.3f}   (0.08-0.18 is typical for kids' pages; >0.22 = too busy)")
    print(f"solid black: {solid_in2:.2f} sq in   (aim < 0.6; larger = fills a child cannot colour)")
    print(f"grey/shading: {mid.mean():.4f}   (aim < 0.01; real line art is black or white)")
    print(f"colourable regions (>=0.05 sq in): {(areas >= 0.05).sum()}   tiny (<0.005 sq in): {(areas < 0.005).sum()}")
    print(f"typical line width: {typical:.1f} px = {typical / dpi * 72:.2f} pt   (ages 3-5: 3-6 pt, 6-10: 1.5-3 pt)")


def clean(src, dst, w_in, h_in, dpi):
    g = load_gray(src)
    ys, xs = np.where(g < 200)
    if xs.size:
        g = g[max(ys.min() - 6, 0):ys.max() + 6, max(xs.min() - 6, 0):xs.max() + 6]
    bw, bh = int(w_in * dpi), int(h_in * dpi)
    s = min(bw / g.shape[1], bh / g.shape[0])
    up = cv2.resize(g, (int(g.shape[1] * s), int(g.shape[0] * s)), interpolation=cv2.INTER_CUBIC)
    canvas = np.full((bh, bw), 255, np.uint8)
    oy, ox = (bh - up.shape[0]) // 2, (bw - up.shape[1]) // 2
    canvas[oy:oy + up.shape[0], ox:ox + up.shape[1]] = up
    black = cv2.GaussianBlur(canvas, (0, 0), dpi / 300 * 0.9) < 150
    n, lab, st, _ = cv2.connectedComponentsWithStats(black.astype(np.uint8), 8)
    small = np.where(st[:, cv2.CC_STAT_AREA] < 0.0004 * dpi * dpi)[0]
    black[np.isin(lab, small[small != 0])] = False
    Image.fromarray(np.where(black, 0, 255).astype(np.uint8)).convert("1").save(dst, dpi=(dpi, dpi))
    print(f"wrote {dst} ({bw}x{bh}, 1-bit, {len(small) - 1 if len(small) else 0} specks removed)")


def hollow(src, dst, min_area_in2, min_span_in, border_px, dpi):
    """Hollow only big fills (hair masses, large emblems, wristbands); small blobs such as pupils stay solid."""
    g = load_gray(src)
    black = (g < 128).astype(np.uint8)
    dist = cv2.distanceTransform(black, cv2.DIST_L2, 5)
    core = (dist > border_px).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(core, 8)
    out = g.copy()
    changed = 0
    for i in range(1, n):
        area_in2 = st[i, cv2.CC_STAT_AREA] / dpi / dpi
        span_in = max(st[i, cv2.CC_STAT_WIDTH], st[i, cv2.CC_STAT_HEIGHT]) / dpi
        if area_in2 >= min_area_in2 or span_in >= min_span_in:
            out[lab == i] = 255          # interior becomes white; a border of border_px stays black
            changed += 1
    cv2.imwrite(dst, out)
    print(f"wrote {dst}: hollowed {changed} solid area(s)")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check"); c.add_argument("img"); c.add_argument("--dpi", type=int, default=300)
    k = sub.add_parser("clean"); k.add_argument("src"); k.add_argument("dst")
    k.add_argument("--width-in", type=float, default=7.0); k.add_argument("--height-in", type=float, default=8.75)
    k.add_argument("--dpi", type=int, default=600)
    h = sub.add_parser("hollow"); h.add_argument("src"); h.add_argument("dst")
    h.add_argument("--min-area-in2", type=float, default=0.02); h.add_argument("--min-span-in", type=float, default=0.3)
    h.add_argument("--border-px", type=int, default=6); h.add_argument("--dpi", type=int, default=300)
    a = ap.parse_args()
    if a.cmd == "check":
        check(a.img, a.dpi)
    elif a.cmd == "clean":
        clean(a.src, a.dst, a.width_in, a.height_in, a.dpi)
    else:
        hollow(a.src, a.dst, a.min_area_in2, a.min_span_in, a.border_px, a.dpi)


if __name__ == "__main__":
    main()
