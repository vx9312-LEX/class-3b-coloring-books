"""Code fixes to three Book 2 reference sheets (gate 19/21, second round, lesson 31).

The sheet wins over the text: MINA and PIP had one logo-like swoosh on the chest, so every layer drew it;
DAICHI_J had solid black hair patches and black shorts hems, so every layer copied them.
  - MINA, PIP: erase the swoosh, draw the Riverside emblem as three wavy outline lines.
  - PIP: add the sweatband (an outlined cuff) on his left forearm (viewer's right).
  - DAICHI_J: hollow the solid black hair patches and shorts hems, keeping a thin outline.
Originals are kept as refs_pending/<NAME>_orig.png. Run once:  python book2/story/fix_sheets_code.py
"""
import math
import pathlib
import shutil

from PIL import Image, ImageChops, ImageDraw, ImageFilter

REFS = pathlib.Path(__file__).resolve().parent / "refs"
KEEP = REFS.parent / "refs_pending"


def load(name):
    p = REFS / f"{name}.png"
    orig = KEEP / f"{name}_orig.png"
    if not orig.exists():
        shutil.copy(p, orig)
    return Image.open(orig).convert("L"), p


def waves(d, x0, x1, ys, amp=6, wave=38, width=4):
    for y in ys:
        pts = [(x, y + amp * math.sin(2 * math.pi * (x - x0) / wave)) for x in range(x0, x1 + 1, 2)]
        d.line(pts, fill=0, width=width, joint="curve")


def hollow(im, box, core=9, ring=5):
    """Turn solid black areas inside box into outlines: white where a core x core square is all black."""
    reg = im.crop(box)
    black = reg.point(lambda v: 255 if v < 110 else 0)
    cores = black.filter(ImageFilter.MinFilter(core))
    grow = cores.filter(ImageFilter.MaxFilter(ring))
    reg = ImageChops.lighter(reg, grow)          # paint the grown cores white
    im.paste(reg, box[:2])


def main():
    im, p = load("MINA")
    d = ImageDraw.Draw(im)
    d.rectangle((352, 334, 474, 407), fill=255)
    waves(d, 358, 466, (346, 370, 394))
    im.save(p)

    im, p = load("PIP")
    d = ImageDraw.Draw(im)
    d.rectangle((343, 418, 484, 512), fill=255)
    waves(d, 352, 470, (436, 462, 488))
    c, ax = (530, 514), (-51, 73)                 # forearm centre and direction (elbow -> wrist)
    n = math.hypot(*ax)
    u = (ax[0] / n, ax[1] / n)
    v = (u[1], -u[0])
    a, b = 8, 21                                   # half length along the arm, half width across
    quad = [(c[0] + su * a * u[0] + sv * b * v[0], c[1] + su * a * u[1] + sv * b * v[1])
            for su, sv in ((-1, -1), (-1, 1), (1, 1), (1, -1))]
    d.polygon(quad, fill=255, outline=0, width=4)
    im.save(p)

    im, p = load("DAICHI_J")
    hollow(im, (265, 90, 336, 205))
    hollow(im, (496, 160, 545, 210))
    hollow(im, (240, 730, 580, 790))
    im.save(p)
    print("fixed MINA, PIP, DAICHI_J")


if __name__ == "__main__":
    main()
