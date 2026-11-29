"""Build the full KDP paperback cover PDF (back + spine + front, 0.125 in bleed).

Size from the KDP formula: width = 0.125 + 8.5 + pages*0.002252 + 8.5 + 0.125, height = 11.25 in.
Front art: pages/raw/cover_art.png (colour).  It is upscaled to 300 DPI by enlarging the colours smoothly
and re-drawing the dark ink lines crisply on top (keeps lines sharp without an AI upscaler).
Usage: python tools/build_cover.py
"""
import io
import json
import os
import math
import pathlib

import cv2
import fitz
import numpy as np
from PIL import Image
from reportlab.lib.colors import HexColor, white
from reportlab.lib.units import inch
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

REPO = pathlib.Path(__file__).resolve().parent.parent
ROOT = pathlib.Path(os.environ["BOOK_DIR"]).resolve() if os.environ.get("BOOK_DIR") else REPO
FONTS = REPO / "print" / "fonts"
for name, f in (("Andika", "Andika-Regular.ttf"), ("Andika-Bold", "Andika-Bold.ttf"),
                ("Bangers", "Bangers-Regular.ttf")):
    pdfmetrics.registerFont(TTFont(name, str(FONTS / f)))
BOOK = json.loads((ROOT / "story" / "book.json").read_text(encoding="utf-8"))

BLEED, TRIM_W, TRIM_H = 0.125, 8.5, 11.0
NAVY = HexColor("#1d2a5b")
SKY = HexColor("#8fd3f4")
SUN = HexColor("#ffd23f")
CORAL = HexColor("#ff6b6b")


def page_count():
    return len(fitz.open(ROOT / "print" / "interior.pdf"))


def upscale_art(path, w_px, h_px):
    """Crop to the target aspect, enlarge colours smoothly, re-ink dark lines crisply."""
    src = cv2.imread(str(path), cv2.IMREAD_COLOR)
    h, w = src.shape[:2]
    ar = w_px / h_px
    if w / h > ar:                       # too wide -> crop sides
        nw = int(h * ar); x0 = (w - nw) // 2; src = src[:, x0:x0 + nw]
    else:                                # too tall -> crop bottom a little more than top
        nh = int(w / ar); y0 = int((h - nh) * 0.35); src = src[y0:y0 + nh]
    if src.shape[1] >= w_px:             # already upscaled (4x anime ESRGAN on the runner): just downsample
        out = cv2.resize(src, (w_px, h_px), interpolation=cv2.INTER_AREA)
        return Image.fromarray(cv2.cvtColor(out, cv2.COLOR_BGR2RGB))
    col = cv2.resize(src, (w_px, h_px), interpolation=cv2.INTER_CUBIC)
    col = cv2.bilateralFilter(col, 9, 40, 9)
    gray = cv2.cvtColor(src, cv2.COLOR_BGR2GRAY)
    g = cv2.resize(gray, (w_px, h_px), interpolation=cv2.INTER_CUBIC)
    g = cv2.GaussianBlur(g, (0, 0), 1.2)
    ink = np.clip((95 - g.astype(np.float32)) / 35, 0, 1)[..., None]     # soft-edged crisp line mask
    ink_col = np.array([40, 28, 25], np.float32)                           # very dark navy-black (BGR)
    out = col.astype(np.float32) * (1 - ink) + ink_col * ink
    out = cv2.cvtColor(np.clip(out, 0, 255).astype(np.uint8), cv2.COLOR_BGR2RGB)
    return Image.fromarray(out)


def outlined(c, text, x, y, font, size, fill=white, stroke=NAVY, sw=7, shadow=True):
    tw = pdfmetrics.stringWidth(text, font, size)
    x0 = x - tw / 2
    c.saveState()
    c.setLineJoin(1)
    c.setFont(font, size)
    if shadow:   # solid drop shadow
        c.setFillColor(stroke); c.setStrokeColor(stroke); c.setLineWidth(sw)
        c.drawString(x0 + size * 0.05, y - size * 0.06, text, mode=2)
    c.setStrokeColor(stroke); c.setLineWidth(sw)
    c.drawString(x0, y, text, mode=1)      # thick outline
    c.setFillColor(fill)
    c.drawString(x0, y, text, mode=0)      # fill on top
    c.restoreState()


def build():
    pages = page_count()
    spine = pages * 0.002252
    CW = BLEED + TRIM_W + spine + TRIM_W + BLEED
    CH = BLEED + TRIM_H + BLEED
    out = ROOT / "print" / "cover.pdf"
    c = canvas.Canvas(str(out), pagesize=(CW * inch, CH * inch), initialFontName="Andika")
    c.setTitle(BOOK["title"]); c.setAuthor(BOOK["author"])
    I = inch
    back_x1 = BLEED + TRIM_W                   # back trim right edge = spine start
    front_x0 = back_x1 + spine                 # spine end = front trim left edge
    front_cx = front_x0 + TRIM_W / 2

    # ---------- background (back + spine) ----------
    c.setFillColor(SKY); c.rect(0, 0, front_x0 * I + 2, CH * I, stroke=0, fill=1)
    c.saveState()                              # soft manga speed lines on the back
    c.setStrokeColor(HexColor("#b6e2f8")); c.setLineWidth(1.2)   # solid tint (no transparency for KDP)
    bx, by = (BLEED + TRIM_W / 2) * I, (CH * 0.62) * I
    for i in range(90):
        a = 2 * math.pi * i / 90
        r0 = (2.6 + (i * 7 % 5) * 0.25) * I
        c.line(bx + r0 * math.cos(a), by + r0 * math.sin(a), bx + 9 * I * math.cos(a), by + 9 * I * math.sin(a))
    c.restoreState()

    # ---------- front art ----------
    art = ROOT / "pages" / "raw" / "cover_art_x4.png"
    if not art.exists():
        art = ROOT / "pages" / "raw" / "cover_art.png"
    fw, fh = TRIM_W + BLEED, CH                # art runs from the spine fold to the right bleed
    if art.exists():
        im = upscale_art(art, round(fw * 300), round(fh * 300))
        im.save(ROOT / "print" / "cover_front_art_300dpi.png", dpi=(300, 300))
        buf = io.BytesIO(); im.save(buf, "PNG"); buf.seek(0)
        c.drawImage(ImageReader(buf), front_x0 * I, 0, fw * I, fh * I)
    else:
        c.setFillColor(HexColor("#fde2b8")); c.rect(front_x0 * I, 0, fw * I, fh * I, stroke=0, fill=1)
        c.setFillColor(NAVY); c.setFont("Andika-Bold", 30)
        c.drawCentredString(front_cx * I, CH / 2 * I, "[colour cover art pending]")

    # ---------- front text (all >= 0.375 in inside the trim) ----------
    maxw = (TRIM_W - 0.9) * I
    for k, (line, size, fill) in enumerate(zip(BOOK["title_lines"], (86, 96), (white, SUN))):
        while pdfmetrics.stringWidth(line, "Bangers", size) > maxw:
            size -= 1
        outlined(c, line, front_cx * I, (CH - BLEED - 1.55 - k * 1.2) * I, "Bangers", size, fill=fill, sw=5)
    # subtitle ribbon near the bottom
    rx0, rx1 = front_x0 + 0.55, front_x0 + TRIM_W - 0.55
    ry0 = BLEED + 0.95
    c.setFillColor(white); c.setStrokeColor(NAVY); c.setLineWidth(3)
    c.roundRect(rx0 * I, ry0 * I, (rx1 - rx0) * I, 1.05 * I, 0.25 * I, stroke=1, fill=1)
    c.setFillColor(NAVY)
    fs = 19
    while max(pdfmetrics.stringWidth(t, "Andika-Bold", fs) for t in BOOK["subtitle_lines"]) > (rx1 - rx0 - 0.35) * I:
        fs -= 0.25
    c.setFont("Andika-Bold", fs)
    c.drawCentredString(front_cx * I, (ry0 + 0.62) * I, BOOK["subtitle_lines"][0])
    c.drawCentredString(front_cx * I, (ry0 + 0.24) * I, BOOK["subtitle_lines"][1])
    aw = pdfmetrics.stringWidth(BOOK["author"], "Andika-Bold", 14) / I + 0.5
    c.setFillColor(NAVY); c.roundRect((front_cx - aw / 2) * I, (BLEED + 0.38) * I, aw * I, 0.4 * I, 0.2 * I, stroke=0, fill=1)
    c.setFont("Andika-Bold", 14); c.setFillColor(white)
    c.drawCentredString(front_cx * I, (BLEED + 0.51) * I, BOOK["author"])

    # ---------- back cover ----------
    bx0, bx1 = BLEED + 0.6, back_x1 - 0.6
    bcx = (bx0 + bx1) / 2
    h1, h2 = BOOK["back_heading"]
    outlined(c, h1, bcx * I, (CH - BLEED - 1.15) * I, "Bangers", 46, sw=3.5)
    outlined(c, h2, bcx * I, (CH - BLEED - 1.8) * I, "Bangers", 40, fill=SUN, sw=3.5)
    blurb = BOOK["back_blurb"]
    c.setFillColor(white); c.setStrokeColor(NAVY); c.setLineWidth(2.5)
    c.roundRect((bx0 - 0.15) * I, (CH - BLEED - 4.25) * I, (bx1 - bx0 + 0.3) * I, 2.05 * I, 0.2 * I, stroke=1, fill=1)
    c.setFillColor(NAVY); c.setFont("Andika", 15.5)
    y = CH - BLEED - 2.6
    for line in blurb:
        c.drawCentredString(bcx * I, y * I, line); y -= 0.32
    # look-inside thumbnails (interior scene pages)
    thumbs = [ROOT / "pages" / "final" / f"page_{p:02d}.png" for p in [5 + 2 * n for n in BOOK["cover_thumb_scenes"]]]
    tw, th = 2.05, 2.05 * 11 / 8.5
    gap = ((bx1 - bx0) - 3 * tw) / 2
    ty = CH - BLEED - 4.55 - th
    for k, t in enumerate(thumbs):
        tx = bx0 + k * (tw + gap)
        c.setFillColor(white); c.setStrokeColor(NAVY); c.setLineWidth(2)
        c.rect(tx * I, ty * I, tw * I, th * I, stroke=1, fill=1)
        if t.exists():
            c.drawImage(str(t), (tx + 0.04) * I, (ty + 0.04) * I, (tw - 0.08) * I, (th - 0.08) * I)
    c.setFillColor(NAVY); c.setFont("Andika-Bold", 14)
    feats = ["30 story scenes  •  Ages 6-10  •  Single-sided pages",
             "Two easy lines of story under every picture"]
    c.drawCentredString(bcx * I, (ty - 0.35) * I, feats[0])
    c.drawCentredString(bcx * I, (ty - 0.62) * I, feats[1])
    # barcode area: KDP prints its barcode 2 x 1.2 in at >= 0.25 in from spine and bottom trim
    bc_x1 = back_x1 - 0.25
    bc_x0 = bc_x1 - 2.2
    bc_y0 = BLEED + 0.25
    bc_y1 = bc_y0 + 1.4
    c.setFillColor(white); c.rect(bc_x0 * I, bc_y0 * I, (bc_x1 - bc_x0) * I, (bc_y1 - bc_y0) * I, stroke=0, fill=1)
    c.save()

    layout = {"pages": pages, "spine_in": round(spine, 4), "cover_w_in": round(CW, 4), "cover_h_in": CH,
              "front_x0_in": round(front_x0, 4),
              "barcode_box_in": [round(bc_x0 + 0.05, 3), round(CH - bc_y1 + 0.05, 3),
                                 round(bc_x1 - 0.05, 3), round(CH - bc_y0 - 0.05, 3)]}
    (ROOT / "print" / "cover_layout.json").write_text(json.dumps(layout, indent=1))
    pix = fitz.open(out)[0].get_pixmap(dpi=60)
    pix.save(ROOT / "print" / "cover_preview.png")
    return out, layout


if __name__ == "__main__":
    o, l = build()
    print(o, l)
