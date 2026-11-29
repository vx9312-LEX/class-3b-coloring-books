"""Build the KDP interior PDF (8.5x11, B&W, no bleed) and 300 DPI page PNGs.

Order: title, copyright, belongs-to (+blank back), color test (+blank back), 30 scenes each on a
right-hand page with a blank back.  Usage: python tools/build_interior.py [--final]
--final refuses to build if any scene art is missing.
"""
import io
import json
import os
import math
import pathlib
import sys

import cv2
import fitz  # PyMuPDF
import numpy as np
from PIL import Image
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

W, H = 8.5 * inch, 11 * inch
BOOK = json.loads((ROOT / "story" / "book.json").read_text(encoding="utf-8"))
STORY = json.loads((ROOT / "story" / "story.json").read_text(encoding="utf-8"))
ART = ROOT / "pages" / "art600"
APPROVED = set(json.loads((ROOT / "pages" / "approved.json").read_text())["approved"])  # passed visual QC

# recto layout (inside = left).  KDP minimums: inside 0.375", others 0.25".  We use more.
ML, MR, MT, MB = 0.6 * inch, 0.5 * inch, 0.5 * inch, 0.5 * inch
ART_W, ART_H = 7.0 * inch, 8.75 * inch


def ytop(y_in):
    """inches from top -> reportlab y"""
    return H - y_in * inch


def hollow_text(c, text, x, y, font, size, width=1.6, center=True):
    c.saveState()
    t = c.beginText()
    t.setFont(font, size)
    t.setTextRenderMode(1)  # stroke only -> colorable letters
    c.setLineWidth(width)
    c.setLineJoin(1)
    tw = pdfmetrics.stringWidth(text, font, size)
    t.setTextOrigin(x - tw / 2 if center else x, y)
    t.textOut(text)
    c.drawText(t)
    c.restoreState()


def centered(c, text, y, font, size):
    c.setFont(font, size)
    c.drawCentredString((ML + W - MR) / 2, y, text)


def dove_image():
    """Dove-with-olive-branch line drawing, re-smoothed to high resolution."""
    ta = BOOK.get("title_art")
    if not ta:
        return None
    src = ART / f"scene_{ta['scene']:02d}.png"
    if not src.exists():
        return None
    im = np.array(Image.open(src).convert("L"))
    y0, y1, x0, x1 = ta["crop"]
    crop = im[y0:y1, x0:x1]
    g = cv2.GaussianBlur(crop, (0, 0), 2.0)
    g = cv2.resize(g, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC)
    bw = np.where(g < 128, 0, 255).astype(np.uint8)
    buf = io.BytesIO()
    Image.fromarray(bw).convert("1").save(buf, "PNG")
    buf.seek(0)
    return ImageReader(buf), bw.shape[1] / bw.shape[0]


def title_page(c):
    cx = (ML + W - MR) / 2
    d = dove_image()
    if d:
        img, ar = d
        w = 2.8 * inch
        c.drawImage(img, cx - w / 2, ytop(6.9), w, w / ar)
    c.setFillGray(0)
    for k, line in enumerate(BOOK["title_lines"]):
        size = fit_size([line], "Bangers", 64, W - ML - MR - 0.4 * inch)
        hollow_text(c, line, cx, ytop(2.0 + k * 1.0), "Bangers", size, 2.2)
    ss = fit_size(BOOK["subtitle_lines"], "Andika-Bold", 17, W - ML - MR - 0.3 * inch)
    centered(c, BOOK["subtitle_lines"][0], ytop(3.7), "Andika-Bold", ss)
    centered(c, BOOK["subtitle_lines"][1], ytop(4.0), "Andika-Bold", ss)
    centered(c, "30 story scenes to color", ytop(7.3), "Andika", 16)
    centered(c, BOOK["author"], ytop(9.9), "Andika-Bold", 16)


def copyright_page(c):
    # verso page: inside margin is on the right
    x = 0.75 * inch
    lines = [
        (f"{BOOK['title']}", "Andika-Bold", 12),
        (BOOK["subtitle_lines"][0], "Andika", 11),
        (BOOK["subtitle_lines"][1], "Andika", 11),
        ("", "Andika", 11),
        (f"Copyright © {BOOK['year']} {BOOK['author']}. All rights reserved.", "Andika", 11),
        ("No part of this book may be reproduced or shared in any form without written", "Andika", 11),
        ("permission from the publisher, except for brief quotations in a book review.", "Andika", 11),
        ("Coloring the pages for your own personal use is, of course, encouraged!", "Andika", 11),
        ("", "Andika", 11),
        ("This is a work of fiction. All names, characters, places and events are", "Andika", 11),
        ("products of the author's imagination.", "Andika", 11),
        ("", "Andika", 11),
        ("Coloring tip: every picture has a blank back. When you use markers,", "Andika", 11),
        ("slip a sheet of paper behind the page you are coloring.", "Andika", 11),
        ("", "Andika", 11),
        (f"First edition {BOOK['year']}", "Andika", 11),
    ]
    y = ytop(6.4)
    for text, font, size in lines:
        c.setFont(font, size)
        c.drawString(x, y, text)
        y -= size * 1.45


def speed_burst(c, x0, y0, x1, y1, n=140):
    """Manga speed lines from the page centre, clipped to the safe area, behind a white panel."""
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    c.saveState()
    p = c.beginPath()
    p.rect(x0, y0, x1 - x0, y1 - y0)
    c.clipPath(p, stroke=0)
    c.setLineWidth(1.0)
    R = math.hypot(W, H)
    for i in range(n):
        a = 2 * math.pi * i / n + (0.013 if i % 2 else 0)
        r0 = 2.2 * inch + (i * 37 % 11) * 0.12 * inch
        c.line(cx + r0 * math.cos(a), cy + r0 * math.sin(a), cx + R * math.cos(a), cy + R * math.sin(a))
    c.restoreState()


def belongs_page(c):
    x0, y0, x1, y1 = ML, MB, W - MR, H - MT
    speed_burst(c, x0, y0, x1, y1)
    c.setLineWidth(3)
    c.setFillGray(1)
    c.roundRect(x0 + 0.6 * inch, ytop(8.4), (x1 - x0) - 1.2 * inch, 5.4 * inch, 0.3 * inch, stroke=1, fill=1)
    c.setFillGray(0)
    cx = (x0 + x1) / 2
    hollow_text(c, "THIS BOOK", cx, ytop(4.0), "Bangers", 54, 2)
    hollow_text(c, "BELONGS TO", cx, ytop(4.85), "Bangers", 54, 2)
    c.setLineWidth(1.5)
    lx0, lx1 = x0 + 1.2 * inch, x1 - 1.2 * inch
    for y, label in ((6.0, "Name"), (6.9, "Age"), (7.8, "My favorite character")):
        c.setFont("Andika", 13)
        c.drawString(lx0, ytop(y - 0.05) + 4, label + ":")
        lw = pdfmetrics.stringWidth(label + ":", "Andika", 13) + 6
        c.line(lx0 + lw, ytop(y), lx1, ytop(y))


def shape(c, kind, x, y, s):
    c.setLineWidth(2)
    if kind == "circle":
        c.circle(x, y, s / 2)
    elif kind == "square":
        c.roundRect(x - s / 2, y - s / 2, s, s, s * 0.12)
    elif kind in ("star", "triangle", "diamond"):
        pts = []
        if kind == "star":
            for i in range(10):
                r = s / 2 if i % 2 == 0 else s / 4.6
                a = math.pi / 2 + i * math.pi / 5
                pts.append((x + r * math.cos(a), y + r * math.sin(a)))
        elif kind == "triangle":
            pts = [(x, y + s / 2), (x - s / 2, y - s / 2.4), (x + s / 2, y - s / 2.4)]
        else:
            pts = [(x, y + s / 2), (x + s / 2.6, y), (x, y - s / 2), (x - s / 2.6, y)]
        p = c.beginPath()
        p.moveTo(*pts[0])
        for pt in pts[1:]:
            p.lineTo(*pt)
        p.close()
        c.drawPath(p, stroke=1, fill=0)
    elif kind == "heart":
        p = c.beginPath()
        p.moveTo(x, y - s / 2)
        p.curveTo(x - s * 0.9, y + s * 0.05, x - s * 0.35, y + s * 0.75, x, y + s * 0.22)
        p.curveTo(x + s * 0.35, y + s * 0.75, x + s * 0.9, y + s * 0.05, x, y - s / 2)
        c.drawPath(p, stroke=1, fill=0)


def color_test_page(c):
    cx = (ML + W - MR) / 2
    hollow_text(c, "COLOR TEST PAGE", cx, ytop(1.35), "Bangers", 52, 2)
    centered(c, "Try your crayons, pencils and markers here before you start!", ytop(1.9), "Andika", 14)
    rows = ["Crayons", "Colored pencils", "Markers", "Gel pens", "Something else"]
    kinds = ["circle", "star", "heart", "square", "triangle", "diamond"]
    s = 0.78 * inch
    for r, label in enumerate(rows):
        y = ytop(2.8 + r * 1.45)
        c.setFont("Andika-Bold", 13)
        c.drawString(ML + 0.15 * inch, y + 0.55 * inch, label)
        for k, kind in enumerate(kinds):
            shape(c, kind, ML + 0.75 * inch + k * 1.17 * inch, y - 0.05 * inch, s)
    centered(c, "Each picture in this book has a blank back, so colors won't spoil the next scene.",
             ytop(10.25), "Andika", 11.5)


def fit_size(lines, font, size, maxw):
    while size > 12 and max(pdfmetrics.stringWidth(t, font, size) for t in lines) > maxw:
        size -= 0.25
    return size


def scene_page(c, sc, final):
    x = ML + ((W - ML - MR) - ART_W) / 2
    y = ytop(0.5) - ART_H
    src = ART / f"scene_{sc['n']:02d}.png"
    if src.exists() and sc["n"] in APPROVED:
        c.drawImage(str(src), x, y, ART_W, ART_H)
    else:
        if final:
            raise SystemExit(f"missing art for scene {sc['n']}")
        c.setFont("Andika-Bold", 28)
        c.drawCentredString(x + ART_W / 2, y + ART_H / 2, f"[art pending - scene {sc['n']}]")
    # manga panel frame
    c.setLineWidth(3.2)
    c.roundRect(x - 0.07 * inch, y - 0.07 * inch, ART_W + 0.14 * inch, ART_H + 0.14 * inch, 0.1 * inch)
    size = fit_size(sc["text"], "Andika", 15.5, ART_W)
    c.setFont("Andika", size)
    cx = x + ART_W / 2
    c.drawCentredString(cx, ytop(9.72), sc["text"][0])
    c.drawCentredString(cx, ytop(9.72) - size * 1.4, sc["text"][1])
    c.setFont("Andika-Bold", 9)
    label = f"{sc['n']} / 30" if sc["n"] < 30 else "30 / 30  •  THE END"
    c.drawCentredString(cx, ytop(10.6), label)


def build(final=False):
    out = ROOT / "print" / "interior.pdf"
    c = canvas.Canvas(str(out), pagesize=(W, H), initialFontName="Andika", initialFontSize=12)
    c.setTitle(BOOK["title"])
    c.setAuthor(BOOK["author"])
    c.setSubject(BOOK["subtitle"])
    title_page(c); c.showPage()
    copyright_page(c); c.showPage()
    belongs_page(c); c.showPage()
    c.showPage()                       # blank back
    color_test_page(c); c.showPage()
    c.showPage()                       # blank back
    for sc in STORY["scenes"]:
        scene_page(c, sc, final); c.showPage()
        c.showPage()                   # blank back so colors don't spoil the next picture
    c.save()
    return out


def export_pngs(pdf):
    dest = ROOT / "pages" / "final"
    dest.mkdir(parents=True, exist_ok=True)
    doc = fitz.open(pdf)
    for i, page in enumerate(doc, 1):
        if not page.get_text().strip() and not page.get_images():
            continue  # skip blank backs
        pix = page.get_pixmap(dpi=300, colorspace=fitz.csGRAY)
        im = Image.frombytes("L", (pix.width, pix.height), pix.samples)
        im = im.point(lambda v: 0 if v < 140 else 255).convert("1")
        im.save(dest / f"page_{i:02d}.png", dpi=(300, 300), optimize=True)
    return len(doc)


if __name__ == "__main__":
    final = "--final" in sys.argv
    pdf = build(final)
    n = export_pngs(pdf)
    print(f"{pdf} pages={n} size={pdf.stat().st_size/1e6:.1f} MB")
