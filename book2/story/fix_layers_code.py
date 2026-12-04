"""Small code repairs on the least-bad layer seeds that layer_pick (wf_60ab3d0b-9b7) found with one fixable fault.
Only faults code can fix without redrawing a body part: a missing thumb, a star printed on a shirt back, a knee
bandage band, a wrist cuff band. Writes pages/raw/<stem>_fix.png next to the original; compose then uses the _fix file.
   python book2/story/fix_layers_code.py"""
import pathlib

from PIL import Image, ImageDraw

RAW = pathlib.Path(__file__).resolve().parents[1] / "pages" / "raw"
INK = 6                                     # line width close to the layer's own outlines


def band(d, y0, y1, left, right, bow=4):
    """Two slightly curved lines across a limb: a bandage, cuff or wristband (white inside)."""
    for y, (xl, xr) in ((y0, left), (y1, right)):
        pts = [(xl + (xr - xl) * t / 10, y + bow * (1 - (2 * t / 10 - 1) ** 2)) for t in range(11)]
        d.line(pts, fill=0, width=INK, joint="curve")


def thumb(d, a, b, r):
    """A thumb as a rotated ellipse from a (base, overlapping the palm edge) to b (tip): white inside, one closed
    outline; the part of the outline inside the palm reads as the thumb's crease."""
    import math
    cx, cy = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    L = math.hypot(b[0] - a[0], b[1] - a[1]) / 2 + r
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    pts = [(cx + L * math.cos(t) * math.cos(ang) - r * math.sin(t) * math.sin(ang),
            cy + L * math.cos(t) * math.sin(ang) + r * math.sin(t) * math.cos(ang))
           for t in [k * 2 * math.pi / 48 for k in range(48)]]
    d.polygon(pts, fill=255)
    d.line(pts + [pts[0]], fill=0, width=INK, joint="curve")


def drop_inside(im, box):
    """Erase every ink component that lies wholly inside box (a printed mark that touches no outline)."""
    import numpy as np
    import cv2
    a = np.array(im)
    n, lab, st, _ = cv2.connectedComponentsWithStats((a < 128).astype("uint8"), 8)
    for k in range(1, n):
        x, y, w, h = st[k][:4]
        if x >= box[0] and y >= box[1] and x + w <= box[2] and y + h <= box[3]:
            a[lab == k] = 255
    im.paste(Image.fromarray(a))


def hair_back(  # tried on 19/aiko s13: code strands read as a fan, not hair; kept for reference, not used
d, centre, R, crown, n=9, width=3):
    """Hair strands over a bald-looking back of the head: curves from the crown (by the bow) fanning down to a
    scalloped nape hairline, kept inside the head circle."""
    import math
    cx, cy = centre
    ends = []
    for k in range(n):
        th = math.radians(165 - k * (165 - 55) / (n - 1))           # from lower left round to lower right
        ends.append((cx + 0.9 * R * math.cos(th), cy + 0.9 * R * math.sin(th)))
    for e in ends:
        mx, my = (crown[0] + e[0]) / 2, (crown[1] + e[1]) / 2
        ox, oy = mx - cx, my - cy                                     # bow the strand outward from the centre
        L = math.hypot(ox, oy) or 1
        ctrl = (mx + 0.35 * R * ox / L, my + 0.35 * R * oy / L)
        pts = [((1 - t) ** 2 * crown[0] + 2 * (1 - t) * t * ctrl[0] + t * t * e[0],
                (1 - t) ** 2 * crown[1] + 2 * (1 - t) * t * ctrl[1] + t * t * e[1]) for t in [i / 20 for i in range(21)]]
        d.line(pts, fill=0, width=width, joint="curve")
    for a, b in zip(ends, ends[1:]):                                   # scalloped nape hairline
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 0.06 * R)
        d.line([a, mid, b], fill=0, width=width, joint="curve")


def redraw_arc(im, d, c, r, a0, a1, band=16, width=7):
    """Wipe an outline's bumpy stretch (an annulus sector) and redraw it as one smooth elliptical arc."""
    import numpy as np
    a = np.array(im)
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    dx, dy = (xx - c[0]) / r[0], (yy - c[1]) / r[1]
    rr = np.hypot(dx, dy)
    ang = (np.degrees(np.arctan2(dy, dx)) + 360) % 360
    sector = (ang >= a0) & (ang <= a1) & (abs(rr - 1) * min(r) < band / 2)
    a[sector] = 255
    im.paste(Image.fromarray(a))
    d.arc((c[0] - r[0], c[1] - r[1], c[0] + r[0], c[1] + r[1]), a0, a1, fill=0, width=width)


FIX = {
    # 7/kota s10: a star on the back of the T-shirt (sheet: the star is on the chest only) -> erase it
    "scene_07_kota_s10": lambda im, d: d.rectangle((430, 455, 491, 572), fill=255),
    # 14/daichi s11: no knee bandage -> a white band just below his left knee (picture right leg)
    "scene_14_daichi_s11": lambda im, d: band(d, 712, 742, (508, 596), (511, 595)),
    # 18/kota s14: a jagged notch in the ball outline by his left thumb -> wipe it and redraw the smooth arc
    "scene_18_kota_s14": lambda im, d: redraw_arc(im, d, (411, 599), (77, 81), 232, 334),
    # 21/pip s24: a second cuff on the raised right wrist (the sheet has one cuff, on the left wrist) -> erase the
    # band and continue the two forearm edges through it
    "scene_21_pip_s24": lambda im, d: (d.polygon([(204, 339), (248, 307), (276, 335), (231, 372)], fill=255),
                                       d.line([(209, 334), (236, 374)], fill=0, width=7),
                                       d.line([(250, 308), (274, 340)], fill=0, width=7)),
    # 21/pip s13: no cuff on his left wrist (the hand flat on the floor) -> a cuff band on that forearm
    "scene_21_pip_s13": lambda im, d: band(d, 712, 742, (640, 680), (644, 684), bow=3),
}


def main():
    for stem, fn in FIX.items():
        im = Image.open(RAW / f"{stem}.png").convert("L")
        fn(im, ImageDraw.Draw(im))
        im.save(RAW / f"{stem}_fix.png")
        print("wrote", f"{stem}_fix.png")


if __name__ == "__main__":
    main()
