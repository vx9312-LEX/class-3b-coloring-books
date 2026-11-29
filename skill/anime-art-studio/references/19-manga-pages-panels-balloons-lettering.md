# Manga Pages: Panels, Balloons, Lettering and Tone
Tags: manga page, comic page, panels, panel layout, gutter, reading order, rtl, ltr, arabic edition, storyboard, name, thumbnails, layout json, assembler, speech balloon, speech bubble, tail, caption, lettering, comic font, sfx, sound effects, onomatopoeia, screentone, halftone, lpi, moire, 4-koma, yonkoma, webtoon, vertical scroll, continuity, 180-degree rule, eyeline, page turn, bubble detection
Read this when: the job is a page with more than one picture on it (manga, comic, 4-koma, webtoon strip, comic-style coloring page), or any page that needs balloons, captions or sound effects.
Level: 6

## Rules (the short version)
1. Never ask a model for a whole multi-panel page. Generate each panel alone at its own aspect ratio; frames, gutters, balloons, text and SFX are drawn in code. [knowledge; supported by 06 pitfalls and 09 rule 11, see section 8 for the test card]
2. Write the page as data first: script -> beat list -> layout JSON -> validator -> generate panels -> assemble. No panel is generated before its page passes the validator. [knowledge]
3. Fix the reading direction per edition before drawing: Japanese and Arabic editions read right-to-left, English left-to-right. Panels, balloons inside a panel and the speakers' left/right positions all follow it. [knowledge]
4. Tier gutters (between rows) wider than column gutters inside a row (about 5 mm vs 2.5 mm), so the eye finishes a row before dropping. [knowledge; the same grouping idea is in bmad4ever/comfyui_panels]
5. Panels per page by reader: ages 4-6 1-3, ages 6-8 3-4, ages 8-12 4-6, teens 5-7; never more than 8. On coloring pages 1-3 large panels only. [knowledge]
6. Keep each panel inside the cast limit of the model that draws it: klein 4B 2 face-visible characters per panel (3 at most, 09 rule 2), Gemini 3. A crowd is several panels, never one. [tested via 09 r2 for the page limit; the per-panel number is knowledge]
7. The first speaker stands on the reading-start side of the panel (left in LTR, right in RTL), and their balloon sits highest and nearest the start corner. Stage it in the shot list, not in the balloons. [knowledge]
8. A balloon never covers a face, a hand doing the action, or the prop the beat is about; tails point at the mouth and stop short of it. [knowledge]
9. All text (dialogue, captions, SFX) is set in code from the manuscript with an embedded OFL font whose licence file you have read; never let a model draw letters. [tested: 09 r11 (stray katakana) ; fonts checked in google/fonts metadata]
10. Print text size: ages 4-8 at least 14 pt, ages 8-12 at least 11 pt, teens 9 pt; at most about 25 words per balloon (15 for under-9s), two balloons per panel. [knowledge]
11. SFX are code-drawn outline letter shapes (white inside, black contour) in the edition's language, placed in quiet space or breaking a frame, never model text. [tested: 09 r11; 15 s7 lettering over speed lines unreadable]
12. Screentone only for the black-and-white manga edition, code-made at final size: 45 degree round dots, 50-65 LPI at 600 DPI 1-bit, never rescaled after screening. Coloring editions get no tone. [knowledge]
13. One change of time = one gutter; one change of place = an establishing panel. Open each scene with a wide shot, then action, then reaction. [knowledge]
14. The last panel of a right-hand (LTR) page, or left-hand (RTL) page, is a hook: a question, a reaction without its cause, a door opening. The answer goes after the turn. [knowledge]
15. Gate every page with the per-panel count table, a blind reading-order test, a print-size legibility check and a tail-owner check (section 7). [knowledge]

## Details

### 1. Page grammar
**Reading order.**
| Edition | Page turn | Panel order | Inside a panel | Binding |
|---|---|---|---|---|
| English | right page turns left | rows top-to-bottom, each row left-to-right (a "Z") | top-left balloon first | spine on the left |
| Japanese | left page turns right | rows top-to-bottom, each row right-to-left (a mirrored "Z", the "N" path) | top-right balloon first | spine on the right |
| Arabic | as Japanese | as Japanese | top-right first; Arabic lines run right-to-left | spine on the right |
A vertical stack of two panels inside a row is read top then bottom before moving on; the eye prefers whichever path keeps panels touching edge-to-edge, so never let a tall panel make two paths equally likely (the "which way next?" T-junction). [knowledge]

**Arabic (RTL) edition from LTR art.** Two honest options. (a) Mirror the whole page, art included ("flopping"): reading order is right at once, but every one-sided feature swaps (wristband wrist, hair parting, which hand holds the bat), so mirror the character sheets for that edition too and keep it consistent across the book. (b) Keep the art, mirror only the layout (`x' = 1 - x - w`) and re-stage dialogue: fails whenever the first speaker now stands on the wrong side. Choose (a) for our art, which carries no text or logos; check clocks, maps and any written signs after mirroring. [knowledge]

**Panel vocabulary.**
| Device | Reads as | Use |
|---|---|---|
| Wide short panel (full width, 1/4 page high) | landscape, travel, calm | establishing shot |
| Tall narrow panel | falling, height, a standing figure, a pause | jump, tree, tower, suspense |
| Small square | a beat, a detail, a blink | reaction, prop close-up |
| Borderless panel (no frame, art fades to white) | timeless, memory, mood | flashback, feeling |
| Bleed panel (art runs off the trim) | big, open, the world beyond the page | climax, splash; extend art 3.2 mm (0.125 in) past trim (07 s10) |
| Tilted frames (2-6 degrees, 15 s6) | energy, unrest | action only; never on a calm page |
| Inset panel over a large panel | simultaneous reaction | one per page at most |
| Splash (one panel, whole page) | the moment of the chapter | 1 per 8-16 pages |

**Gutter as time.** Standard gutter = "a moment later". A wider gutter (8-10 mm) or a borderless white gap = a longer pause. No gutter (panels sharing a border) = continuous action. A black gutter page = flashback or night (black-and-white manga only; never on coloring pages). [knowledge]

**Rhythm.** Establishing (wide, where and who) -> action (medium, who does what) -> reaction (close-up, how it feels). Vary shot size panel to panel; two panels in a row with the same shot size and angle read as a copy. A silent panel (no text) after a loud one gives the reader breath. [knowledge; shot vocabulary in 05 s5]

**Continuity across the cut.** Keep the 180-degree line: if A is on the left facing right in panel 1, A stays left until a panel shows the camera crossing (a shot from directly behind, or A walking across). Eyelines must meet: when A looks down-right at B, B looks up-left in the reverse shot. Motion keeps its direction across panels (left-to-right running stays left-to-right). [knowledge]

**Page-turn hook.** In LTR the reader's eye last leaves the bottom-right panel of the right-hand page before turning; in RTL it is the bottom-left panel of the left-hand page. Put the question there, the reveal at the top of the next spread. (The picture-book version of this is in 05 s7.)

**4-koma (yonkoma).** Four equal panels stacked vertically, read top to bottom even in LTR editions; beats are setup, development, twist, punchline. Panel ratio about 4:3 (wide), gutters 3-4 mm, title above panel 1. Ideal for gag pages and for the klein cast limit: one or two characters per panel. [knowledge]

**Webtoon / vertical scroll.** One column, no page turn: the scroll is the time. Canvas 800 px wide; WEBTOON CANVAS leaves images up to 800 x 1280 px untouched and slices taller strips, with about 2 MB per image and 20 MB per episode [source, help-site summaries; check the live help page]. Space panels by pause: 200-400 px of white between beats at 800 px width, 800-1500 px for a scene change. Panels are full width or narrower and centred; balloons may sit in the white between panels. Produce at 1600 px wide and downscale for upload.

### 2. Storyboard ("name") workflow for an agent
1. **Script**: scene text with dialogue lines, each tagged with speaker.
2. **Beat list**: one line per panel, `who / does what / to whom / feeling / shot`. Count beats; divide into pages using section 1 limits. Mark the page-turn beat.
3. **Layout JSON** (fractions of the live area, origin top-left, page edition-neutral as LTR; RTL editions mirror in code):
```json
{"page": 7, "edition": "en", "dir": "ltr", "age": "8-12", "trim_in": [8.5, 11], "bleed": false,
 "panels": [
  {"id": "7.1", "x": 0.0, "y": 0.0, "w": 1.0, "h": 0.30, "shot": "wide establishing, eye level",
   "cast": [], "setting": "school gym, morning", "frame": "rect",
   "balloons": [{"type": "caption", "text": "Monday. Ten minutes before practice.", "anchor": "tl"}]},
  {"id": "7.2", "x": 0.0, "y": 0.32, "w": 0.48, "h": 0.33, "shot": "medium, low angle",
   "cast": ["KOTA"], "action": "Kota (spiky crest, headband) dribbles toward the hoop, grinning",
   "balloons": [{"type": "speech", "who": "KOTA", "text": "Watch this!", "anchor": "tl", "mouth": [0.55, 0.38]}],
   "sfx": [{"text": "BOM", "x": 0.70, "y": 0.80, "size_mm": 18, "angle": -8}]},
  {"id": "7.3", "x": 0.52, "y": 0.32, "w": 0.48, "h": 0.33, "shot": "close-up",
   "cast": ["AIKO"], "action": "Aiko (twin buns) covers her eyes, worried", "balloons": []},
  {"id": "7.4", "x": 0.0, "y": 0.67, "w": 1.0, "h": 0.33, "shot": "medium wide, hook",
   "cast": ["KOTA"], "action": "Kota frozen mid-air, ball stuck on the rim", "balloons": []}]}
```
`mouth` is a point in panel fractions, filled after the panel art exists (read it off the image or the boxes file of 24 s5). `anchor` is the preferred balloon corner; the assembler moves it into the emptiest corner if that one is busy.

4. **Validator** (run before any generation):
```python
GUT_ROW, GUT_COL = 5.0, 2.5               # mm; tier gutter wider than column gutter
CAST_MAX = {"klein": 2, "gemini": 3}
def validate(page, model, live_mm):        # live_mm = (width, height) inside margins of 07 s9
    W, H = live_mm; errs = []
    P = [(p["id"], p["x"]*W, p["y"]*H, p["w"]*W, p["h"]*H) for p in page["panels"]]
    for i, a in enumerate(P):
        _, x, y, w, h = a
        if x < -0.01 or y < -0.01 or x+w > W+0.01 or y+h > H+0.01: errs.append(f"{a[0]} outside live area")
        for b in P[i+1:]:
            dx = max(b[1]-(x+w), x-(b[1]+b[3])); dy = max(b[2]-(y+h), y-(b[2]+b[4]))
            if dx < 0 and dy < 0: errs.append(f"{a[0]} overlaps {b[0]}")
            elif dy < 0 and 0 <= dx < GUT_COL: errs.append(f"{a[0]}|{b[0]} column gutter {dx:.1f} mm")
            elif dx < 0 and 0 <= dy < GUT_ROW: errs.append(f"{a[0]}/{b[0]} row gutter {dy:.1f} mm")
    for p in page["panels"]:
        if len(p.get("cast", [])) > CAST_MAX[model]: errs.append(f"{p['id']} cast {len(p['cast'])} > {CAST_MAX[model]}")
        if sum(len(b["text"].split()) for b in p.get("balloons", [])) > 25: errs.append(f"{p['id']} too many words")
        if len(p.get("balloons", [])) > 2: errs.append(f"{p['id']} more than 2 balloons")
    if not 1 <= len(P) <= {"4-6": 3, "6-8": 4, "8-12": 6, "teen": 7}[page["age"]]: errs.append("panel count for age")
    return errs
```
Add a reading-order check: sort panels by row (group panels whose y-ranges overlap by more than half), then by x (reversed for RTL), and compare with the `id` order; a mismatch means the layout reads differently from the script.

5. **Generate each panel alone** at its aspect ratio. Size for klein: keep about 0.8-1.0 megapixel and round both sides to multiples of 16:
```python
def gen_size(w_frac, h_frac, W, H, mp=0.85e6):
    r = (w_frac*W) / (h_frac*H); h = (mp / r) ** 0.5
    return int(round(h*r/16)*16), int(round(h/16)*16)      # (width, height)
```
Very wide panels (ratio above about 2.5) come out with empty sides or stretched rooms; generate at 2:1 and crop, or reuse a crop of a larger image (section 6). Prompt each panel as a single picture (05 s10, 11), add "single illustration, no panels, no frame, no text, no speech bubbles", and leave the balloon corner as plain background ("upper left quarter is empty sky/wall").
6. **Clean** each panel to 1-bit (07 s7, 14 s2), then **assemble**.

**Assembler** (builds on 15 s6; OpenCV for art and frames, reportlab for balloons and text because Pillow FreeType fails in our venv, 15 s2):
```python
import cv2, numpy as np
DPI = 600; mm = lambda v: int(round(v / 25.4 * DPI))
def assemble(page, arts, trim=(8.5, 11), margin_in=(0.6, 0.5), frame_mm=1.5, rtl=False):
    Wp, Hp = int(trim[0]*DPI), int(trim[1]*DPI)
    img = np.full((Hp, Wp), 255, np.uint8)
    x0, y0 = int(margin_in[0]*DPI), int(margin_in[1]*DPI)
    W, H = Wp - x0 - int(margin_in[1]*DPI), Hp - 2*y0
    boxes = {}
    for p in page["panels"]:
        fx = 1 - p["x"] - p["w"] if rtl else p["x"]
        X, Y, w, h = x0 + int(fx*W), y0 + int(p["y"]*H), int(p["w"]*W), int(p["h"]*H)
        a = arts[p["id"]]; a = np.fliplr(a) if rtl else a          # option (a), section 1
        s = max(w / a.shape[1], h / a.shape[0])                    # cover, then centre-crop
        r = cv2.resize(a, (int(a.shape[1]*s)+1, int(a.shape[0]*s)+1), interpolation=cv2.INTER_AREA)
        cy, cx = (r.shape[0]-h)//2, (r.shape[1]-w)//2
        img[Y:Y+h, X:X+w] = r[cy:cy+h, cx:cx+w]
        cv2.rectangle(img, (X, Y), (X+w, Y+h), 0, mm(frame_mm))     # frame drawn last, on top
        boxes[p["id"]] = (X, Y, w, h)
    img = np.where(img < 128, 0, 255).astype(np.uint8)              # back to strict 1-bit
    return img, boxes   # then balloons + text + SFX in reportlab over the placed PNG
```
Pass the cropped panel boxes to the balloon step; set `rtl=True` for the Japanese/Arabic edition and change the margin sides (the binding side swaps).

### 3. Balloons and lettering
**Types.**
| Type | Shape | Meaning |
|---|---|---|
| Speech | ellipse or rounded lozenge, smooth tail | normal talk |
| Shout | spiky outline (14-20 points, 15 s6), heavier stroke, bold font | loud |
| Whisper | dashed outline (dash 2 mm, gap 1.5 mm), smaller text | quiet |
| Thought | cloud outline, tail of 2-3 shrinking circles | thinking (clear for young readers) |
| Caption | rectangle, square corners, at a panel corner | narrator, time, place |
| Off-panel | normal balloon, tail ends at the panel edge pointing to the speaker | voice from outside |
| Electronic | jagged-lightning tail | phone, radio, speaker |
| Linked | two balloons joined by a short neck | one speaker, two pauses |

**Placement.** Read order = position order: the earlier balloon is higher and nearer the start side. Keep balloons in the top third of a panel where possible, clear of faces and the action. Leave at least 2 mm between balloon and frame, or deliberately let a balloon break the frame (it then sits in the gutter, drawn over the frame line). Two speakers in one panel: first speaker on the start side (rule 7); if the art has them reversed, flip the panel art before placing balloons rather than crossing tails. Tails never cross each other, never cross a face, and end about one third of the way from balloon to mouth. [knowledge]

**Sizes at print (letter-size trim).**
| Reader | Font size | Caps height approx | Words per balloon | Chars per line |
|---|---|---|---|---|
| 4-6 | 16-18 pt | 4 mm | 3-8 | 12-18 |
| 6-8 | 14-16 pt | 3.5 mm | 6-12 | 15-22 |
| 8-12 | 11-13 pt | 2.8 mm | 8-20 | 18-26 |
| teen / adult manga | 8.5-10 pt | 2.2 mm | up to 25 | 20-30 |
Line spacing 110-120 % inside balloons (tighter than body text in 05 s8). Balloon padding: text block plus 25-35 % of the font size on each side; the text block should be roughly a diamond (short line, long line, short line) so it fills an ellipse. [knowledge]

**Fonts (licences checked in google/fonts METADATA.pb, 2026-11-29).** Bangers (OFL; display, shouts, titles; already in `print/fonts` with its OFL text), Comic Neue (OFL; dialogue, mixed case, very legible for kids), Patrick Hand (OFL; handwritten dialogue), Andika (OFL; early readers, already in `print/fonts`). Arabic: Lalezar (OFL; bold display and SFX), Cairo (OFL; dialogue), Aref Ruqaa (OFL; captions with a calligraphic feel). Copy each OFL.txt next to the font in the repo. Avoid "free for personal use" comic fonts from font sites: their licences vary and often forbid commercial or require a paid licence; do not use them unless you read a licence that allows selling books. [source for the listed families; knowledge for the warning]

**English lettering habits.** All caps was the print-comics norm; for children use mixed case (easier to read for beginners). Bold for stress, one or two words per balloon at most. Ellipsis and dash for pauses; never more than one exclamation mark. [knowledge]

**Arabic lettering.** Shape and reorder before drawing: `bidi.algorithm.get_display(arabic_reshaper.reshape(s))` (arabic-reshaper MIT, python-bidi LGPL-3.0, 05 s8). reportlab does not shape Arabic itself; draw the reshaped string right-aligned (`drawRightString`). Arabic needs about 15-20 % more line height than Latin for its descenders and dots; keep diacritics only in early-reader books. Lettering must be checked by an Arabic reader: a wrong join is invisible to a non-reader. [knowledge]

**Balloon in reportlab** (vector, crisp at any DPI):
```python
from reportlab.lib.units import mm
def balloon(c, cx, cy, rx, ry, tail_to, lines, font="ComicNeue", size=12, stroke=0.5*mm):
    p = c.beginPath(); p.ellipse(cx-rx, cy-ry, 2*rx, 2*ry)
    import math; a = math.atan2(tail_to[1]-cy, tail_to[0]-cx); h = math.radians(9)
    b1 = (cx + rx*math.cos(a-h)*0.95, cy + ry*math.sin(a-h)*0.95)
    b2 = (cx + rx*math.cos(a+h)*0.95, cy + ry*math.sin(a+h)*0.95)
    t = c.beginPath(); t.moveTo(*b1); t.lineTo(*tail_to); t.lineTo(*b2); t.close()
    c.setLineWidth(stroke); c.setStrokeColorRGB(0,0,0); c.setFillColorRGB(1,1,1)
    c.drawPath(t, stroke=1, fill=1); c.drawPath(p, stroke=1, fill=1)   # ellipse over tail base hides the seam
    c.setFillColorRGB(0,0,0); c.setFont(font, size); lh = size*1.15
    for i, s in enumerate(lines):
        c.drawCentredString(cx, cy + (len(lines)/2 - i - 0.8)*lh, s)
```
The tail end `tail_to` is one third of the way from the balloon edge to the `mouth` point. Register the TTF first (`pdfmetrics.registerFont(TTFont("ComicNeue", path))`); reportlab embeds a subset of the font in the PDF. [knowledge; snippet not yet run]

### 4. SFX lettering
- Always code: hollow outline letters, white inside, black contour 1.2-1.7 mm (outline lettering rules in 15 s7). Models asked for "sound effects" draw pseudo-Japanese strokes (09 r11).
- Shape follows sound: loud and heavy = big, wide, bottom-heavy letters on a slight upward tilt; quick = slanted, stretched along the motion; soft = small, rounded, spaced out. Size 10-30 mm tall for kids pages; one SFX per panel, three per page at most. [knowledge]
- Place it where the sound starts (ball on the floor) and let it overlap the frame or gutter for impact; knock out a 2 mm white halo behind it so it never touches line art (15 s7: lettering over lines is unreadable).
- Translate SFX per edition (English "BOM", Arabic "بوم"); never keep Japanese kana in a non-Japanese edition, and never mix scripts in one SFX.
- On coloring pages SFX double as colourable shapes: keep every letter counter (the hole in O, A) at or above the band's minimum region (07 s1) or fill-merge it.
- Render: reportlab text render mode 2 (fill and stroke) with white fill and black stroke, or fontTools outlines warped per letter (15 s2); arc and bounce effects in 15 s7. Do not redraw speed lines or emotion marks here (02, 03).

### 5. Tone for black-and-white manga
- **Only for the manga (reading) edition.** Coloring editions: no tone, no solid black, no black gutters (07 s3). Manga edition: tone on backgrounds, clothes and shadows, never on faces of children except a light blush pattern.
- **Make the screen in code, after cleaning, at final size.** At 600 DPI 1-bit a screen of L lines per inch has cells of 600/L px: 50 LPI = 12 px cell (145 grey levels), 60 LPI = 10 px (101), 65 LPI = about 9 px (82), 85 LPI = about 7 px (50). Use 50-65 LPI: on print-on-demand presses dots smaller than about 2-3 px close up or vanish, so 85+ LPI turns into blotches. Coverage 10-40 %; above 50 % prefer solid black or hatching. [knowledge for the arithmetic; press behaviour is unverified, run a proof copy]
```python
def screen(mask, coverage, lpi=60, dpi=600, angle=45):
    cell = dpi / lpi; h, w = mask.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    t = np.radians(angle); u = (xx*np.cos(t) + yy*np.sin(t)) / cell; v = (-xx*np.sin(t) + yy*np.cos(t)) / cell
    d = np.hypot(u - np.round(u), v - np.round(v))            # distance to nearest dot centre, in cells
    r = np.sqrt(coverage / np.pi)                             # dot radius for that coverage (valid to ~0.7)
    return np.where(mask & (d < r), 0, 255).astype(np.uint8)
```
A full-page float grid is about 160 MB at 5100 x 6600; on the 8 GB laptop compute it per panel box. [knowledge; snippet not yet run]
- **Moire.** Use one angle (45 degrees) and one LPI across the book, anchored to page coordinates (as above), so neighbouring tones never beat against each other; never screen an image that already has dots; never resize after screening (a resize of 1-bit dots creates moire and grey). The final 1-bit threshold step must come before screening, not after. [knowledge]
- **Flats from regions.** Choose tone areas from the region labels of 14 s7 (trapped-ball segmentation): pick labels by click list in the page JSON (`"tone": {"7.2": [[0.2, 0.7, 0.25]]}` = panel, point, coverage), fill the label mask with `screen()`, keep line pixels black on top. ComfyUI-MangaScreen (MIT, read only) does the same in five steps (lines apart, values flattened to paper/light/dark/black, one page-aligned 45 degree screen); its default is 200 dot rows across the width, about 24 LPI on a letter page, coarser than ours.
- **Coloring-book comic variant.** 1-3 large panels per page, 6-8 mm gutters, frame 1.5-1.7 mm, no tone, no black gutters, at most 2 balloons per page with 14+ pt text, every panel's smallest region at or above the age band (07 s1). The frame encloses the art, so check that no region leaks across the frame line (run 07 s8 checks on the assembled page, not only per panel).

### 6. Continuity across panels
- Keep a **state table** per scene in the page JSON: each character's outfit version, held prop and its state (ball: in hands / on rim / on floor), position (left / right of the axis), and injury or mess marks. Every panel prompt is written from this table, never from memory. [knowledge]
- Outfit changes go through the references (09 r8): one approved reference per outfit; the panel prompt names the reference, not the clothes.
- Left/right: write positions in the table relative to the reading direction ("A start-side, B end-side") so the RTL flip does not break the plan.
- **One image, several panels.** A wide establishing image can feed 2-3 panels: the full shot, then crops enlarged as close-ups. Crop factor at most 2x from a 1 MP klein image (upscale with 14 s8 before cleaning); this gives perfect continuity of setting and costume for free and saves runner time (35-60 min per image). The same trick builds "zoom-in" sequences. [knowledge]
- Re-use a background plate across panels of one scene (18) and composite characters cut out with anime-seg (12, 20 hub 36) when two characters must share a panel with klein.

### 7. Gate additions (on top of 17)
1. **Per-panel count table**: one row per panel, expected vs observed people, named characters, signature items, props and their state. Any mismatch = REDO that panel only (not the page).
2. **Blind reading-order test**: a reader who has not seen the script gets the assembled page (text removed) plus panel numbers hidden, and lists the order they read panels and retells the action. Pass = same order as the JSON and the beat sentences match. Then the same with text in: they read the balloons aloud in order. Do it for each edition direction.
3. **Legibility at print size**: render the page at 1:1 print scale (or check numerically): smallest font size >= table in section 3, stroke of balloon >= 0.35 mm, no letter touching line art, SFX counters >= minimum region.
4. **Tail-owner check**: for each tail, the nearest mouth to its tip belongs to the `who` in the JSON; no tail crosses another tail, a face or a frame (except off-panel tails).
5. **Continuity check**: compare state table rows with what the reader saw across consecutive panels (prop jumped hands, outfit changed, characters swapped sides without a camera move).
6. **Print checks on the whole page**: 07 s8 ink and solid-black checks after assembly (frames and balloons add ink; 1.5 mm frames on 6 panels add measurable coverage).

### 8. What the models do with a whole-page prompt, and repos to read
**Test status: not yet run.** Evidence so far: words like "manga" bring in panels, speech bubbles, pseudo-Japanese text and screentone (06 pitfalls); Z-Image Turbo drew a framed panel and a katakana SFX unasked (09 table and r11). Expected without testing: Gemini follows a "four panels" layout roughly but repeats the hero's look inconsistently and writes garbled balloon text; klein, already weak at 3+ characters, will duplicate the hero across panels as separate people in one scene, blur gutters into scenery and invent lettering. Experiment card (24 r8): question "can either model return a usable 4-panel page?"; one variable (whole-page prompt vs per-panel route); spec = page 7 above; budget 2 Gemini + 2 klein images (fixed seeds 101 x 7, +2000); stop rule: if any panel fails the count table, the per-panel route stays the rule. Record ids here when run.

**Repos (reading only; checked with the helper 2026-11-29).**
| Repo | Licence | What to learn | Caution |
|---|---|---|---|
| bmad4ever/comfyui_panels | MIT | Layout as a tree of cuts (direction, position, slight angle); first cuts make wider gutters, which sets the reading order; LTR/RTL views of one layout | ComfyUI nodes; we copy the idea, not code |
| aasimsani/artificial_manga_panel_dataset | MIT (code) | Page object = panel tree with random unequal splits, per-panel bubble metadata in JSON, render step separate from layout step: same split as our JSON -> assembler | Its base data (anime illustrations, fonts) comes from third parties; do not use the dataset or its fonts commercially |
| ashukae/ComfyUI-MangaScreen | MIT | Line/value separation, flat tone levels, one page-aligned 45 degree screen, white lines inside blacks, panel-crop node | Default workflow needs an edit model (Qwen-Image), GPU |
| adenzu/Manga-Panel-Extractor | MIT | OpenCV panel detection: a QC tool to confirm the assembled page has the panels the JSON says | |
| njean42/kumiko | AGPL-3.0 (LICENSE read) | Panel detection and reading-order numbering, LTR and RTL | AGPL: run only, never bundle |
| zyddnys/manga-image-translator (20 hub 49) | GPL-3.0 | Text and bubble detection, inpainting, re-lettering pipeline: ideas for "bubble-safe" empty areas | Run-only licence; heavy models |
| dmMaze/comic-text-detector | GPL-3.0 | Text-block and balloon-mask detection model used by translators: could check that no model-made text slipped into panel art | Weights licence unverified |
| VoxelCubes/PanelCleaner | GPL-3.0 | Removes text from bubbles; shows how bubbles are masked | |
| ragavsachdeva/magi (20 hub 50) | no LICENSE; README says academic research only | Panel order, character clustering, text-to-speaker matching: the same questions as our reading-order and tail-owner checks | Not for commercial use; ideas only |
| Search tip | | `manga panel stars:>30`, `comic stars:>50`; plain searches sort many 0-star repos first | |

## Pitfalls
- **Whole page from one prompt**: duplicates of the hero across "panels", unreadable fake text, panels of random sizes. Recognise: any lettering-like strokes, or a gutter that turns into a wall. Fix: per-panel route.
- **Panel art cropped by the cover-fit**: the subject's head is cut by the frame because the generated ratio differed from the panel. Always generate at the panel ratio (section 2 step 5) and check that the cast boxes lie inside the crop.
- **Balloon on the busy side**: prompt left no empty corner; the balloon covers a hand or prop. Ask for empty background in the balloon corner, or move the balloon and shorten the tail.
- **Reading-order ambiguity**: two panels of equal height side by side under a tall panel give two possible paths. Fix the layout, not the numbers.
- **RTL edition by mirroring layout only**: speakers now talk in the wrong order and tails cross. Mirror the art too (section 1 option a) and mirror the character sheets for that edition.
- **Arabic text drawn unshaped**: letters appear separate and left-to-right. Always reshape plus bidi; get a native reader to proof.
- **Tone then resize**: moire and grey pixels. Screen last, at final size.
- **Tone on a coloring page**: dots cannot be coloured and fail the solid-black and grey checks. Coloring editions get none.
- **Too much text for the age**: balloons cover half the panel. Cut words, split the beat over two panels, or move narration to a caption band.
- **Frames as solid black**: frames over 2 mm add to the solid-black measure (15 s6). Keep 1.5-1.7 mm.
- **Copying a franchise look**: never name a manga, artist or magazine as a layout or lettering target; describe the device instead (tall panel, tilted frame, bold outline SFX).
- **"Free" comic fonts**: many are personal-use only. Use only fonts whose licence file you have read (OFL families above).

## Sources
- https://github.com/bmad4ever/comfyui_panels — layout as a tree of cuts, gutter width implies order, LTR/RTL — MIT — checked 2026-11-29
- https://github.com/aasimsani/artificial_manga_panel_dataset — page/panel tree metadata and separate render step — MIT (code); base materials third-party — checked 2026-11-29
- https://github.com/ashukae/ComfyUI-MangaScreen — line/value separation, flat tones, page-aligned 45 degree screen, screen density parameter — MIT — checked 2026-11-29
- https://github.com/adenzu/Manga-Panel-Extractor — OpenCV panel extraction — MIT — checked 2026-11-29
- https://github.com/njean42/kumiko — panel detection and reading order — AGPL-3.0 (LICENSE file read) — checked 2026-11-29
- https://github.com/zyddnys/manga-image-translator — text/bubble detection and inpainting — GPL-3.0 — checked 2026-11-29
- https://github.com/dmMaze/comic-text-detector — comic text and balloon detection — GPL-3.0 (weights unverified) — checked 2026-11-29
- https://github.com/VoxelCubes/PanelCleaner — bubble text removal — GPL-3.0 — checked 2026-11-29
- https://github.com/ragavsachdeva/magi — panel order, text-to-speaker matching — no licence file, academic research only — checked 2026-11-29
- https://github.com/mpcabd/python-arabic-reshaper — Arabic shaping — MIT — checked 2026-11-29
- https://github.com/google/fonts (ofl/bangers, ofl/comicneue, ofl/patrickhand, ofl/lalezar, ofl/cairo, ofl/arefruqaa METADATA.pb) — each family licensed OFL — checked 2026-11-29
- https://webtoons-static.pstatic.net/creator101/en/pdf/Creators-Resource-Handbook-Updated.pdf and https://tips.clip-studio.com/en-us/articles/6977 — 800 x 1280 px untouched image size, 2 MB per image, 20 MB per episode (seen in search summaries; re-check the live help page) — checked 2026-11-29
- Internal: 05 s5/s7/s8/s9, 06 pitfalls, 07 s1/s3/s7/s8/s9/s10, 09 r2/r8/r11, 12, 14 s7/s8, 15 s2/s6/s7, 17, 18, 20 hubs 36/49/50, 24 r8/s5.
