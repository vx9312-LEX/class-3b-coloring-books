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


FIX = {
    # 7/kota s10: a star on the back of the T-shirt (sheet: the star is on the chest only) -> erase it
    "scene_07_kota_s10": lambda im, d: d.rectangle((430, 455, 491, 572), fill=255),
    # 14/daichi s11: no knee bandage -> a white band just below his left knee (picture right leg)
    "scene_14_daichi_s11": lambda im, d: band(d, 712, 742, (508, 596), (511, 595)),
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
