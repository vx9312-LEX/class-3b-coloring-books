# Coloring-Page Craft and Print Production
Tags: coloring book, line art, line weight, age band, closed regions, gaps, leak, flood fill, solid black, grey, hatching, 1-bit, 600 dpi, threshold, opencv, reportlab, pdf, kdp, margins, gutter, bleed-through, blank back, fonts, qc, preflight
Read this when: you are about to prompt, clean, check or assemble black-and-white coloring pages for print, or a page "looks fine" but you need to prove it is colorable and printable.
Level: 5

## Rules (the short version)
1. Pick the age band first; it fixes line weight, smallest region and element count for the whole book (table in Details). [knowledge]
2. Every shape a child would color must be a closed outline; a gap wider than the pen tip lets colour "run" and breaks digital fill tools. [knowledge]
3. No solid blacks, no greys, no hatching, no screentone, no fur/texture strokes: they steal coloring area and print muddy. Hair and pupils stay as open outlines. [tested]
4. Say all the negatives inside the positive prompt (models here have no negative prompt): "black line art only, pure white background, no shading, no grey, no hatching, no filled black areas, every shape fully closed". [tested]
5. One clear subject group filling 70-85 % of the art box; background limited by the age band; no frame drawn by the model (add the frame in the PDF). [source]
6. Post-process every raw image the same way: trim, upscale to the art box at 600 DPI, light blur, fixed threshold, remove specks, save 1-bit PNG with DPI metadata. [tested]
7. Run the automated QC on every page before a human looks: solid-black area, grey fraction in the raw, ink coverage, tiny white islands, colorable-region count, leak test. [tested]
8. Reject and regenerate rather than repair when QC flags big black fills or grey shading; repair only specks and pin-holes. [tested]
9. Print single-sided: each picture on a right-hand (odd) page, blank back, and tell the buyer so on a tips page. [tested]
10. Keep art inside the safe margins: inside (gutter) >= 0.375 in for 24-150 pages, other edges >= 0.25 in without bleed; we use 0.6 / 0.5 in. [tested]
11. Do not use bleed for coloring interiors: a no-bleed 8.5 x 11 in PDF is simpler and nothing important gets trimmed. [knowledge]
12. Place art at >= 300 DPI effective (we place 600 DPI 1-bit); never let the PDF tool downsample or JPEG-compress line art. [source]
13. Embed every font (TTF with an open licence, registered in reportlab); no system fonts, no transparency, no encryption. [tested]
14. Page count must be >= 24; make it even yourself (KDP rounds an odd count up with a blank page, which would break our blank-back plan); pad with useful pages (name page, colour test, bonus) rather than blanks at the end. [source]
15. Run a PDF preflight script (page size, fonts, image DPI, margins, blank backs) and fix every line before upload. [tested]

## Details

### 1. Age bands: line weight, region size, density
Printed sizes are what matter; convert to pixels with `px = mm / 25.4 * dpi` (1 mm = 23.6 px at 600 DPI, 11.8 px at 300 DPI).

| Band | Outline (printed) | px @600 | Smallest region to color | Elements / page | Background |
|---|---|---|---|---|---|
| 2-4 toddler | 2-3 mm | 47-71 | >= 20 mm across ("thumbprint") | 1 subject, 8-20 big shapes | none, or ground line + sun |
| 4-6 preschool | 1.5-2 mm | 35-47 | >= 10 mm | 1-2 characters + 2-3 props | sparse, 2-3 objects |
| 6-8 early school | 1.0-1.5 mm | 24-35 | >= 6 mm | 2-3 characters, 5-8 objects | simple room / outdoor |
| 8-12 (our books) | 0.6-1.0 mm outer, 0.35-0.5 mm inner | 14-24 / 8-12 | >= 3-4 mm | up to 3-4 characters, full scene | full but uncluttered |
| teen / adult | 0.3-0.6 mm | 7-14 | >= 1.5-2 mm | dense patterns allowed | full |

- The toddler and preschool rows follow an open-source preset file that states printed millimetres (2-3 mm and 1.5-2 mm) and "nothing smaller than a thumbprint"; the other rows are craft judgement. [source]/[knowledge]
- Another generator scales by pixel stroke on a ~1k image (4-6 px under 2 years, 2-4 px ages 3-5, 1-2 px ages 6+), i.e. roughly the same ratios. [source]
- Two-weight hierarchy reads best in anime style: heavier silhouette line, lighter interior line (faces, folds). Keep the ratio about 2:1; more than 3:1 looks like a sticker outline. [knowledge]
- Absolute floor: any printed line must be >= 0.75 pt (0.26 mm, about 6 px at 600 DPI); thinner lines can break up in print. [source]
- Pen tips to design for: crayon ~6-8 mm, washable marker ~2-5 mm, coloured pencil ~1 mm. A region narrower than the tip cannot be coloured cleanly. [knowledge]
- Ink coverage target for kids pages: 4-12 % black pixels; above ~22 % the page is too dense or has fills. [tested] (threshold from our `process.py`)
- Colorable regions (white areas >= 0.05 in², ~32 mm²): about 15-40 for ages 4-6, 40-120 for 8-12. Fewer than 10 usually means a leak merged everything; more than ~200 means clutter. [knowledge]

### 2. Closed regions and why gaps matter
- A child colours "up to the line"; where the line is missing, the colour boundary is ambiguous and markers physically wick through the opening. [knowledge]
- Buyers increasingly scan pages or use the digital file with a bucket-fill tool; one 2 px gap floods the whole background. [knowledge]
- Typical AI gap spots: hair tips, where a hand meets a sleeve, where a foreground object overlaps a background line, the ground line behind legs, unfinished background props near the image border. [tested]
- Acceptable intentional openings: short expression lines (blush marks, motion ticks), eyelash flicks, the ground line running off the art box. Everything with an "inside" must close. [knowledge]
- Prompt wording that helps: "every shape is a fully closed outline", "clean continuous lines", "objects drawn completely, nothing cut off". [source]
- Fix order: (a) regenerate, (b) morphological close with a small kernel, (c) hand-patch with a drawn line segment. Global closing thickens lines, so keep the kernel <= 5 px at 600 DPI. [knowledge]

### 3. No solid blacks, greys, hatching
- Solid black hair/shoes/pupils remove the largest, most fun regions and soak cheap paper; grey tones turn into noisy dots after thresholding; hatching creates hundreds of tiny uncolourable slivers. [knowledge]
- Anime-specific replacements: black hair -> outlined hair mass with 3-6 interior strand lines; pupils -> outlined iris with a small open highlight circle (a tiny filled pupil <= 2 mm is fine); shadows -> nothing; patterned fabric -> large simple motifs (stars, stripes >= 4 mm wide). [tested]
- Allowed black: line junction blobs, tiny pupils, small mouth interiors. Our gate: total "deep" black (strokes wider than 0.08 in / 2 mm) must stay under 0.6 in² per page. [tested]
- Speech text, sound-effect lettering and symbols that look like writing: forbid in the prompt; models produce garbled glyphs. Add real text later in the PDF. [tested]

### 4. Prompt block (copy, then adapt the band line)
```
Children's coloring book page, original anime style, portrait orientation.
Black line art only on a pure white background: no grey, no shading, no hatching,
no screentone, no solid black areas (hair, eyes and shoes are outlines only).
Clean, smooth, continuous outlines; every shape is fully closed so it can be colored.
[BAND LINE]
The drawing fills most of the page; no border, no frame, no text, no letters, no signature.
```
Band lines:
- 2-4: `Extra-thick even outlines. ONE big friendly subject made of about 10-20 large rounded shapes. No background except a ground line.`
- 4-6: `Thick rounded outlines. One or two characters with one or two simple props. Sparse background: two or three simple objects.`
- 6-8: `Bold outlines. Up to three characters, simple background with 5-8 large objects, no small patterns.`
- 8-12: `Medium-bold outer outlines with thinner inner lines. Full scene background kept simple and uncluttered, large open areas, no tiny details.`
Keep this style block word-for-word identical on every page of a book so line weight matches across pages. [tested]

### 5. What open-source generators do (studied 2026-11-29)
| Repo (licence) | Generation | Post-processing | PDF / checks | Take-away |
|---|---|---|---|---|
| riverventures/coloring-book (MIT) | Gemini image; prompt template with age-keyed thickness word and element count | none; pastes RGB image on a 150 DPI page | Pillow multi-page PDF, 75 px margin | Good age calibration wording; 150 DPI RGB is too low for a sold book |
| reshard-porter/Colouring_Booking_Generator (no licence: read for ideas only, do not copy code) | hosted image API; style presets with printed-mm line weight, "avoid" lists, IP guard | Otsu threshold clamped to 110-200, speck removal, fills pin-hole white dots, crops with 3 % margin | KDP profile JSON (gutter bands, spine factor), preflight heuristics: colour fraction, black coverage, grey fill away from lines, tiny-region count, duplicate hash | Most complete; mirrors our pipeline; its grey test discounts anti-aliasing by dilating lines first |
| ElliottSax/coloring-books (no licence: ideas only) | SDXL via hosted API; appends "no shading, no gradients, pure black lines on pure white" plus a negative prompt | Lanczos upscale to 2550 x 3300, edge detection / threshold, asserts <= 2 unique colours | reportlab; validates min pixels, DPI tag, binary output; fails loudly instead of silently | Hard-fail validation after every step; an earlier release shipped low-res pages because upscale failed silently |
| hoanghd218/aws-kdp (no licence: ideas only) | agent skills: prompt-writer guide per audience, image generator | technical scan (size, mode, file size) | separate reviewer step: a vision model looks at every page and scores PASS / WARN / REDO; cover checker script | Split roles: writer, generator, reviewer, builder. Kids guide: subject >= 70 % of page, no frames, no overlapping subjects |
| pierceboggan/coloring-book (MIT) | mobile apps calling an image model | n/a (screen use) | n/a | App-oriented, little print craft |
Common pattern across all: fixed style suffix + per-page subject; threshold to pure B&W; upscale to 2550 x 3300 (8.5 x 11 at 300 DPI); reportlab or Pillow PDF. None of them tests for leaks or line weight; that is where our QC adds value. [source]

### 6. What bestselling kids coloring books do (observed conventions, not measured)
- Single-sided pages with a note on the cover or first page ("one design per sheet, no bleed-through"). [knowledge]
- 8.5 x 11 in is the dominant size; 8.5 x 8.5 in for toddlers; 30-50 designs, i.e. 64-110 pages. [knowledge]
- A "This book belongs to" page and a colour/marker test page up front. [knowledge]
- Consistent line weight and character scale from page to page; one bold subject, readable from across a room. [knowledge]
- Story or caption line under the picture for ages 6+, in a rounded, highly legible font, 14-18 pt. [knowledge]
- Thick dark outline on the cover art, full colour, title readable at thumbnail size. [knowledge]
These are general market conventions from craft knowledge; no sales data was collected for this file.

### 7. Post-processing recipe (raw PNG -> 1-bit 600 DPI)
Our `tools/process.py` values, proven on Book 1 and 2: [tested]
1. Read as greyscale; trim the white border (pixels < 200 define content, pad 6 px).
2. Fit into the art box 7.0 x 8.75 in (4:5) at 600 DPI = 4200 x 5250 px with `cv2.INTER_CUBIC`, centred on white.
3. Gaussian blur `sigma = dpi/300 * 0.9` (1.8 px at 600 DPI) to round stair-steps from the upscale.
4. Threshold: black where value < 150. A fixed level keeps line weight identical across pages; Otsu (clamped 110-200) is the alternative when raw contrast varies. [tested]/[source]
5. Remove black specks under 0.0004 in² (144 px at 600 DPI) with `cv2.connectedComponentsWithStats`.
6. Save `Image.fromarray(...).convert("1")` as PNG with `dpi=(600, 600)`, `optimize=True`. Typical file: well under 1 MB.
- Raising the threshold (e.g. 170) thickens lines slightly; lowering (130) thins them. Use this, not dilation, for small weight corrections. [knowledge]
- To thicken more: `cv2.dilate(black, cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)))` with k = 3-7 at 600 DPI; re-run QC because dilation shrinks small regions. [knowledge]
- Do the upscale before the threshold, never after: thresholding a low-res image and enlarging gives jagged lines. [knowledge]
- RAM: one 4200 x 5250 uint8 array is 22 MB; labels (int32) 88 MB. Fine on 8 GB if pages are processed one at a time. [knowledge]

### 8. Automated checks
Implemented in `process.py::qc` (run at 300 DPI): [tested]
| Check | How | Flag when |
|---|---|---|
| Solid black | `cv2.distanceTransform` on the black mask; pixels deeper than 0.04 in are "cores"; area of cores x 4 | > 0.6 in² |
| Grey shading | on the raw image: values 70-200, then 5 x 5 morphological open so anti-aliased edges drop out | > 1 % of pixels |
| Ink coverage | mean of black mask | > 22 % |
| Tiny white islands | white connected components (4-connectivity) under 0.005 in² (~3 mm²) | report count; > ~60 on a kids page = clutter |
| Colorable regions | white components >= 0.05 in² | report count; compare with band range |

Extra checks to add (logic sound, thresholds not yet tuned on our pages): [knowledge]
```python
import cv2, numpy as np
def leak_test(black, dpi, gap_mm=0.8):
    """black: bool array. Returns regions that only exist once small gaps are sealed."""
    white = (~black).astype(np.uint8)
    n0, lab0, st0, _ = cv2.connectedComponentsWithStats(white, 4)
    k = max(3, int(gap_mm / 25.4 * dpi) | 1)                       # odd kernel ~ gap width
    sealed = cv2.dilate(black.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
    n1, lab1, st1, _ = cv2.connectedComponentsWithStats(1 - sealed, 4)
    big = lambda st: int((st[1:, cv2.CC_STAT_AREA] >= 0.05 * dpi * dpi).sum())
    bg = st0[1:, cv2.CC_STAT_AREA].max() / white.sum()              # share of white in the largest region
    return {"regions": big(st0), "regions_sealed": big(st1), "background_share": round(float(bg), 3)}
```
- Read it like this: `regions_sealed` clearly larger than `regions` (say +5 or more) means outlines have gaps narrower than `gap_mm`; `background_share` above ~0.75 on a page with characters means a figure is open to the background. Sealing also erases genuinely narrow regions, so compare counts of big regions only. [knowledge]
- Locate the leaks for a human: label the sealed image, and for each sealed region look up which original label it maps to; sealed regions that share one original label are joined by a gap. Paint them in different colours on a preview. [knowledge]
- Line-weight estimate without extra libraries: for line art, `width ~ 2 * black_area / total_contour_perimeter` (`cv2.findContours` + `cv2.arcLength`); or the median of `2 * distanceTransform` over ridge pixels. Convert to mm and compare with the band table. [knowledge]
- Stray text / glyph detection: many small black components of similar height arranged in a row. Cheap proxy: count components with bounding-box height 2-6 mm; a human or vision check is more reliable. [knowledge]
- Colour remnants: `max(R,G,B) - min(R,G,B) > 40` on more than 0.5 % of raw pixels means the model added colour; regenerate. [source]
- Near-duplicate pages: 16 x 16 difference hash, Hamming distance < ~20 of 256 bits = suspiciously similar. [source]
- A vision-model review after the numeric QC (PASS / WARN / REDO per page, checking faces, hands, character count, attribute swaps) catches what pixels cannot. [source]
- Bucket-fill preview: fill every white region >= 0.02 in² with a random pastel, leave lines black. Leaks show instantly as one colour spreading over two objects; it is also a fast way to make a cover mock-up. [source]

### 9. Page layout and bleed-through
- Layout used and passing preflight: 8.5 x 11 in, no bleed; art box 7.0 x 8.75 in; margins inside 0.6 in, others 0.5 in; thin rounded frame 0.07 in outside the art, drawn by reportlab; caption below. [tested]
- Front matter: title, copyright, "belongs to" (+ blank back), colour test page (+ blank back), then each scene on an odd page with a blank even page behind it. [tested]
- Alcohol markers always bleed through 74-90 gsm book paper; water-based markers ghost; crayons and pencils do not. The blank back protects the next picture; advise a scrap sheet behind the page. [knowledge]
- A grey or black-filled back page is a known alternative that hides bleed, but it costs ink quality risk and gives nothing to the buyer; plain blank is the safe default. [knowledge]
- Keep important details (faces, hands) at least 0.25 in further from the gutter than the minimum: thick books do not open flat. [knowledge]
- Perforated pages are not available in print-on-demand paperbacks; do not promise them. [knowledge]

### 10. KDP paperback basics (re-check the live help pages before each upload)
| Item | Value | Mark |
|---|---|---|
| Trim | 8.5 x 11 in (612 x 792 pt) is a standard size | [tested] |
| Minimum pages | 24; KDP rounds an odd count up to even by adding a blank page, so deliver an even count | [source] |
| Inside margin | 0.375 in (24-150 p), 0.5 (151-300), 0.625 (301-500), 0.75 (501-700), 0.875 (701-828) | [source] |
| Outside/top/bottom | >= 0.25 in without bleed, >= 0.375 in with bleed | [source] |
| Bleed file size | add 0.125 in width and 0.25 in height (8.625 x 11.25) | [source] |
| Image resolution | >= 300 DPI; about 600 DPI suggested as a practical ceiling; keep the file well under 650 MB | [source] |
| Line weight | >= 0.75 pt (0.01 in, 0.3 mm) (unverified today: not found in the 2026-11-29 search, from memory of the KDP image guide) | [knowledge] |
| Grey fills | if used at all, >= 10 % tint (lighter may vanish); we use none (unverified today, same as line weight) | [knowledge] |
| Fonts | embedded, fully if possible; flatten transparency; no encryption or locks | [source] |
| Spine width | pages x 0.002252 in (white paper), x 0.0025 (cream); spine text only above 79 pages (one KDP page says 80: treat 80+ as the safe rule) | [source] |
| Cover | one PDF: back + spine + front, 0.125 in bleed all round; barcode zone 2.0 x 1.2 in, lower right of back, >= 0.25 in from spine and trim, kept empty white | [tested]/[source] |
- Cover width formula we verify: `0.125 + 8.5 + spine + 8.5 + 0.125` by 11.25 in. [tested]
- KDP's own help pages disagree on the barcode corner (one says lower left, one lower right of the back cover); lower right matches the cover template, so download the official template for the exact title and follow it. [source]
- Paper for black-ink interiors is uncoated, 50-61 lb (74-90 gsm) depending on the printing location; plan for the thin end. [source]

### 11. PDF assembly with reportlab
```python
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont("Andika", "print/fonts/Andika-Regular.ttf"))   # embeds the font
W, H = 8.5 * inch, 11 * inch
c = canvas.Canvas("print/interior.pdf", pagesize=(W, H), initialFontName="Andika", initialFontSize=12)
for n, png in enumerate(scene_pngs, 1):          # 600 DPI 1-bit PNGs, 4200 x 5250
    x = 0.6 * inch                               # odd page: inside margin is on the left
    c.drawImage(png, x, 1.2 * inch, 7.0 * inch, 8.75 * inch)
    c.setFont("Andika", 14); c.drawCentredString(W / 2, 0.75 * inch, captions[n])
    c.showPage(); c.showPage()                   # picture page + blank back
c.save()
```
- Effective DPI = image pixels / placed inches; 4200 px over 7.0 in = 600. reportlab does not resample, it embeds the pixels (as 8-bit RGB, see below). [tested]
- Set `initialFontName` to an embedded font, otherwise blank pages can still reference a non-embedded base font. [tested]
- reportlab does NOT keep a mode "1" PNG as 1-bit: `ImageReader.getRGBData` converts every mode other than L/RGB/CMYK to 8-bit RGB (read in our installed reportlab 5.1.2, `lib/utils.py`). Pixels and sharpness are unchanged and the stream is Flate-compressed, but the PDF is larger than a true 1-bit embed. Resulting file size not measured (unverified); if the interior gets large (> ~100 MB), convert to mode "L" first (a third of the raw data) or use img2pdf for lossless 1-bit embedding. [source]
- Hollow (outline) lettering for colourable titles: text render mode 2/1 with a stroke width ~1.6 pt and white fill. [tested]
- Preflight (`tools/verify.py`, PyMuPDF): page count even and 24+, every page 612 x 792 pt, fonts embedded, images >= 300 DPI, rendered ink box respects 0.375 / 0.25 in margins with odd/even inside swapped, blank pages exactly where expected, cover size and empty barcode box. [tested]

### 12. Decision table: QC result -> action
| Symptom | Action |
|---|---|
| "large solid black areas" | regenerate with "hair/shoes are outlines only"; do not try to hollow fills by code |
| "gray shading in raw" | regenerate; if faint, raise threshold to 170 and re-check islands |
| "very dense ink" or > 200 regions | simplify the scene text (fewer props), move up a band line |
| regions jump after sealing | preview bucket-fill, patch 1-3 gaps by hand or regenerate |
| lines thinner than band | threshold up, or dilate k = 3-5, re-run QC |
| specks removed > ~300 | raw is noisy/textured; regenerate |
| garbled letters anywhere | regenerate with "no text, no letters, no symbols that look like writing" |

## Pitfalls
- Trusting a thumbnail: gaps, grey and specks are invisible at screen size. Always inspect the bucket-fill preview or zoom to 100 % at 300 DPI.
- Thresholding before upscaling, or upscaling with nearest-neighbour: jagged print.
- Adaptive / edge-detection "line art" filters on shaded images: double lines and noise. Generate true line art instead.
- JPEG anywhere in the chain: ringing around lines becomes specks after threshold. Keep PNG end to end.
- Morphological closing with a big kernel to "fix gaps": fuses eyelashes, fingers and small regions.
- Model-drawn border frames: uneven, cut by the trim step, and they make the background one sealed region that hides leaks. Trim them and draw the frame in the PDF.
- Art placed symmetric on the page: the gutter side looks cramped. Shift toward the outside edge (0.6 in inside vs 0.5 in outside).
- Odd page count, or a picture landing on an even page after inserting front matter: backs are no longer blank. The preflight's expected-blank list catches it.
- DPI metadata missing on the PNG: harmless in reportlab (size is set in inches) but other tools then place it at 72 DPI. Always write the tag.
- Copying code from repos with no licence: "no licence" means all rights reserved. Learn the idea, write it fresh.
- Font licences: only use fonts whose licence allows embedding in a sold book (SIL OFL fonts such as Andika are fine).
- Fixed thresholds in this file (0.6 in², 1 %, 22 %) were tuned for the 8-12 band; a toddler book needs its own bounds for region count and line weight.

## Sources
- Local `tools/process.py`, `tools/verify.py`, `tools/build_interior.py`, `tools/prompt.py` — tested pipeline, thresholds, layout, preflight — project code — checked 2026-11-29
- https://github.com/riverventures/coloring-book — age-calibrated prompt template, Pillow PDF — MIT — checked 2026-11-29
- https://github.com/reshard-porter/Colouring_Booking_Generator — style presets with printed line weights, print-ready cleanup, preflight heuristics, KDP profile values — no licence (ideas only, no code reuse) — checked 2026-11-29
- https://github.com/ElliottSax/coloring-books — prompt suffix, validation gates (2550 x 3300, 300 DPI, binary) — no licence (ideas only) — checked 2026-11-29
- https://github.com/hoanghd218/aws-kdp — kids prompt guide, vision-review step — no licence (ideas only) — checked 2026-11-29
- https://github.com/pierceboggan/coloring-book — app-style generator, little print content — MIT — checked 2026-11-29
- https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6 — trim, bleed, margin bands (read via search summary, not opened directly) — checked 2026-11-29
- https://kdp.amazon.com/en_US/help/topic/G201857950 — submission guidelines: 300 DPI, fonts, flattening, page minimums (via search summary) — checked 2026-11-29
- https://kdp.amazon.com/en_US/help/topic/G202145060 — 600 DPI ceiling / 650 MB confirmed via search summary; line weight 0.75 pt and 10 % grey fill not re-confirmed (unverified) — checked 2026-11-29
- https://kdp.amazon.com/en_US/help/topic/G201834180 — paper weights 50-61 lb (74-90 gsm) for black ink (via search summary) — checked 2026-11-29
- Tools: OpenCV (Apache-2.0), Pillow (MIT-CMU/HPND), NumPy (BSD-3), reportlab open-source edition (BSD), PyMuPDF (AGPL-3.0 or paid licence; used only as a local checker, its licence does not attach to the book files), img2pdf (LGPL-3.0), SciPy (BSD-3) — all usable for commercial book production; licences from general knowledge, re-confirm on each project page — checked 2026-11-29
- Fonts: Andika, Bangers (SIL Open Font License 1.1: embedding in sold books allowed) — from general knowledge — checked 2026-11-29
