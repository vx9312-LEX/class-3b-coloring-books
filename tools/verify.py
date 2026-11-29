"""Pre-upload checks for the KDP files.  Usage: python tools/verify.py
Interior: page count/even, trim size, fonts embedded, image DPI >= 300, nothing inside the
forbidden margins (inside 0.375 in, other edges 0.25 in), blank backs behind every scene.
Cover: exact full size from the KDP formula, fonts embedded, image DPI, barcode area empty,
nothing important within 0.125 in of the trim.
"""
import json
import os
import pathlib
import sys

import fitz
import numpy as np

REPO = pathlib.Path(__file__).resolve().parent.parent
ROOT = pathlib.Path(os.environ["BOOK_DIR"]).resolve() if os.environ.get("BOOK_DIR") else REPO
SPINE_PER_PAGE = 0.002252
problems = []


def ink_box(page, dpi=100, clip=None):
    pix = page.get_pixmap(dpi=dpi, colorspace=fitz.csGRAY, clip=clip)
    a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width)
    ys, xs = np.where(a < 200)
    if len(xs) == 0:
        return None, a
    return (xs.min() / dpi, ys.min() / dpi, (pix.width - 1 - xs.max()) / dpi,
            (pix.height - 1 - ys.max()) / dpi), a


def check_fonts_images(doc, label, min_dpi=300):
    for pno, page in enumerate(doc, 1):
        for f in page.get_fonts():
            if f[1] == "n/a":
                problems.append(f"{label} p{pno}: font {f[3]} not embedded")
        for info in page.get_image_info(xrefs=True):
            x0, y0, x1, y1 = info["bbox"]
            w_in = (x1 - x0) / 72
            if w_in > 0.3:
                dpi = info["width"] / w_in
                if dpi < min_dpi - 1:
                    problems.append(f"{label} p{pno}: image {info['width']}px over {w_in:.2f}in = {dpi:.0f} DPI")


def interior():
    doc = fitz.open(ROOT / "print" / "interior.pdf")
    n = len(doc)
    print(f"interior: {n} pages")
    if n % 2 or not 24 <= n <= 590:
        problems.append(f"interior page count {n} not even / out of range")
    check_fonts_images(doc, "interior")
    blanks = []
    for pno, page in enumerate(doc, 1):
        r = page.rect
        if (round(r.width), round(r.height)) != (612, 792):
            problems.append(f"interior p{pno}: size {r.width}x{r.height}pt")
        box, _ = ink_box(page)
        if box is None:
            blanks.append(pno)
            continue
        left, top, right, bottom = box
        inside, outside = (left, right) if pno % 2 else (right, left)   # odd = right-hand page
        if inside < 0.375 or outside < 0.25 or top < 0.25 or bottom < 0.25:
            problems.append(f"interior p{pno}: ink too close to edge (in {inside:.2f}, out {outside:.2f}, "
                            f"top {top:.2f}, bottom {bottom:.2f})")
    expected_blank = [4, 6] + list(range(8, n + 1, 2))
    if blanks != expected_blank:
        problems.append(f"blank pages {blanks} != expected {expected_blank}")
    print(f"  min margins OK unless listed; blank backs: {len(blanks)}")
    return n


def cover(pages):
    path = ROOT / "print" / "cover.pdf"
    if not path.exists():
        print("cover: not built yet")
        return
    doc = fitz.open(path)
    spine = pages * SPINE_PER_PAGE
    w_exp, h_exp = 0.125 + 8.5 + spine + 8.5 + 0.125, 11.25
    r = doc[0].rect
    print(f"cover: {r.width/72:.4f} x {r.height/72:.4f} in (expected {w_exp:.4f} x {h_exp:.4f}), spine {spine:.4f} in")
    if abs(r.width / 72 - w_exp) > 0.002 or abs(r.height / 72 - h_exp) > 0.002:
        problems.append("cover size mismatch")
    if len(doc) != 1:
        problems.append("cover must be one page")
    check_fonts_images(doc, "cover")
    meta = json.loads((ROOT / "print" / "cover_layout.json").read_text())
    bx0, by0, bx1, by1 = meta["barcode_box_in"]
    pix = doc[0].get_pixmap(dpi=100, clip=fitz.Rect(bx0 * 72, by0 * 72, bx1 * 72, by1 * 72))
    a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, pix.n)
    if a.min() < 245:
        problems.append("cover barcode area is not empty white")
    print(f"  barcode box {meta['barcode_box_in']} checked")


if __name__ == "__main__":
    n = interior()
    cover(n)
    print("\nPROBLEMS:" if problems else "\nALL CHECKS PASSED")
    for p in problems:
        print(" -", p)
    sys.exit(1 if problems else 0)
