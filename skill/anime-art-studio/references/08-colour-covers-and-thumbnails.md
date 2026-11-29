# Colour Covers, Picture-Book Colour and Thumbnails
Tags: colour, color, cover, thumbnail, cel shading, palette, hue, value, saturation, hex, title-safe, typography, fonts, back cover, barcode, spine, colourisation, colorization, flat fill, upscaling, esrgan, 300 dpi, cmyk, rgb, print-on-demand, kdp
Read this when: you are making or judging a colour front/back cover, colouring a line-art page, choosing a palette or fonts, or preparing colour art for 300 DPI print.
Level: 5

## Rules (the short version)
1. Judge every cover at thumbnail size first (about 160 px tall, also in greyscale): one big shape, one face, title readable. If it fails there, no detail will save it. [knowledge]
2. Build the picture on value, not hue: the hero must differ from the background by a clear light/dark step that survives a greyscale conversion. [knowledge]
3. Use a small palette: 1 dominant hue (about 60% of the area), 1 supporting (30%), 1 accent (10%), plus white and one dark ink colour. [knowledge]
4. For children aged 4-10, keep colours bright and clean but not neon: saturation roughly 55-85%, value 75-100% for fills; reserve the single most saturated colour for the focal point. [knowledge]
5. Cel-shade with exactly 2 tones per material (base + one hard-edged shadow), optional small highlight; one light direction for the whole image. [knowledge]
6. Never shade by adding black: shift the shadow hue 10-25 degrees toward blue/violet, raise saturation a little, drop value 15-25%. [knowledge]
7. In prompts, name colours in plain words tied to an object ("sunflower-yellow hoodie"), give at most 5, and treat hex codes as a hint only; verify the result by code. [knowledge]
8. Reserve the title zone in the prompt itself ("upper third is plain open sky, nothing important there") and add all text later with code, never with the image model. [tested] for code-placed text, [knowledge] for the reserved zone (no cover generated yet)
9. Keep every text item and face at least 0.375 in inside the trim; art must run 0.125 in past the trim on the three outer sides (bleed). [tested]
10. Title = one bold display font, white or yellow fill, dark outline about 5 pt, solid drop shadow; body text = one very legible sans. Two font families maximum. [tested]
11. Back cover carries: hook heading, 4-6 line blurb, 3 "look inside" page thumbnails, feature line, and a clean white barcode box 2 x 1.2 in (we leave 2.2 x 1.4) in the lower right next to the spine, 0.25 in from the spine and the bottom trim. [tested] for the layout; the corner is (unverified): the printer's help pages disagree, so follow its cover template
12. No spine text under 79 pages (treat 80+ as the safe line); use solid tints, no transparency, in the cover PDF. [source] [tested]
13. Front cover art for 8.5 x 11 with bleed needs 2588 x 3375 px at 300 DPI; generate at about 1024 x 1280 and upscale 4x with an anime ESRGAN model, then downsample to exact size. [source] for the upscale command; the chain is coded but has not produced a cover yet (unverified)
14. Colour a finished line-art page by editing with the line art as reference (hosted model or klein 4B), or by deterministic region flood-fill in code; never use a colourisation model whose licence is non-commercial or missing. [knowledge] for the methods (not yet run here), [source] for the licences
15. Work in sRGB, expect print to be duller than screen, avoid out-of-gamut colours (pure RGB blue, neon green, hot magenta, electric cyan), and always order a printed proof before publishing. [knowledge]

## Details

### 1. Hue, value, saturation for young readers
Think in HSV/HSL, because those three dials map to three separate jobs:

| Dial | Job on a cover | Working range for kids' anime covers |
|---|---|---|
| Value (light/dark) | Readability, focal point, title contrast | Background and hero at least 30 points apart on a 0-100 lightness scale |
| Hue | Mood and brand (warm = friendly/adventure, cool = calm/night/magic) | 2-3 hue families; complementary or split-complementary pair |
| Saturation | Energy and age signal | Fills 55-85%; backgrounds 25-55%; accent up to 95% |

- Younger audience means fewer hues, bigger flat areas, higher value, warmer mix. Ages 6-10 tolerate more hues and a darker ink colour than toddlers do. [knowledge]
- A background that is lighter and less saturated than the characters pushes them forward (atmospheric separation). The opposite also works (bright hero on deep navy) but then the title must be light. [knowledge]
- Warm colours advance, cool recede: warm hero on a cool sky is the safest default. [knowledge]
- Skin, hair, and one clothing colour define a character; keep those three identical on the cover, in every colour picture, and in the character sheet. Store them as hex in the character JSON. [knowledge]

Starter palettes (sRGB hex; chosen to stay away from the neon RGB extremes, but not measured against a CMYK profile, so judge them on a printed proof):

| Mood | Dominant | Support | Accent | Ink / dark | Light |
|---|---|---|---|---|---|
| Sunny adventure (our cover build) | sky `#8fd3f4` | sun `#ffd23f` | coral `#ff6b6b` (defined, not used yet) | navy `#1d2a5b` | white [tested in the PDF layout, not on paper] |
| Calm bedtime | indigo `#3b4a8c` | lavender `#b9a7e8` | moon yellow `#ffe58a` | deep navy `#161c3d` | cream `#fff6e0` |
| Nature / garden | leaf `#7cc96b` | sky `#a8e0f5` | poppy `#f2553d` | forest `#1f3d2b` | cream `#fffbe8` |
| Candy / festival | pink `#ff9ec4` | mint `#9be7d0` | lemon `#ffe24d` | plum `#4a2350` | white |
| Hero / action | orange `#ff9a3c` | teal `#2bb3b1` | red `#e8413a` | charcoal navy `#1b2238` | pale yellow `#fff3c4` |

### 2. Anime cel shading basics
Cel shading is flat colour plus hard-edged shadow shapes, the look of hand-painted animation cels.

Recipe per material:
1. Flat base colour, no gradient.
2. One shadow tone covering roughly 25-40% of the form, hard edge, placed on the side away from the light and under overhangs (under the fringe on the forehead, under the chin on the neck, inside sleeves, under the hem of a top or jacket, on the leg further from the light). [knowledge]
3. Optional highlight: small hard shapes on hair (a band or zig-zag ring following the head curve), eyes (1-2 white dots, same side in both eyes), and shiny objects. [knowledge]
4. Line art stays on top; use a dark navy or dark brown ink instead of pure black for a softer children's look, or tint lines locally (darker version of the fill). [knowledge]

Shadow colour by code (HSV, hue in degrees): `h = h + 15 toward 250 (blue-violet)`, `s = min(1, s * 1.15)`, `v = v * 0.80`. For skin, shift toward red-pink rather than grey: base `#ffe0c8` gives shadow near `#f2b8a6`. [knowledge]

Light logic: pick one key direction (top-left is the convention) and write it in the prompt; add a thin rim light on the shadow side only for covers that need drama. Cast shadows on the ground anchor characters: a simple soft or hard ellipse under the feet. [knowledge]

Modern look versus classic look: classic cel = 2 tones, thicker lines, limited palette; modern digital anime = same 2 tones plus soft gradient overlays, glow, coloured lines, and a light "bloom". For print covers for children, classic 2-tone with at most one soft gradient in the sky prints most reliably. [knowledge]

### 3. Specifying colour in prompts
Image models follow colour words attached to nouns far better than detached lists or hex codes. [knowledge]

- Good: `a girl with short chestnut-brown hair, a sunflower-yellow hoodie and a sky-blue backpack`.
- Weak: `colours: #ffd23f, #8fd3f4, brown` (the model has to guess which goes where; colours leak between characters).
- Put the colour immediately before the noun, repeat the character's name with its colours each time it appears, and give different characters clearly different dominant colours to reduce attribute leakage (a known klein 4B weakness with 3+ characters). [tested] for the leakage on B/W pages, [knowledge] for the colour remedy
- State the rendering style explicitly, or you get painterly shading:

```
Full-colour anime illustration for a children's book cover. Flat cel shading with
two tones per colour, hard-edged shadows, clean dark navy outlines, bright daylight
from the upper left, no gradients on characters, no text, no letters, no logo.
Palette: sky blue background, warm yellow and coral accents, plenty of white.
The upper third is calm open sky with nothing important in it (space for a title).
```
- Our cover instruction for reference-editing models (in `tools/ci_draw.py`): the references are black-and-white character sheets; keep each named character's design exactly (hair shape, face, accessories) but paint them in full colour. No cover made with it exists in the repo or on the drawn branch yet (both cover previews still show the placeholder), so its result is unverified.
- Hex codes: the FLUX.2 vendor guide says they work when written as "color #RRGGBB" tied to one named object ("the hoodie is color #ffd23f") and still advises checking the render [source]; that guide does not name klein and we have not tried hex on klein 4B (unverified). Tag-prompted SDXL-family models mostly ignore hex [knowledge]. Either way, measure after generation (section 9).
- Words that usually steer saturation and value: "pastel", "soft", "muted" (down); "vivid", "bright", "bold", "saturated" (up); "high-key" (light overall); "at dusk", "night" (dark overall). Avoid "neon", "glowing", "fluorescent" for print. [knowledge]

### 4. Cover composition that reads as a thumbnail
A store listing shows the cover at roughly 100-250 px tall. At that size only three things exist: a silhouette, a colour block, and the first two words of the title. [knowledge]

Layout for a portrait 8.5 x 11 front cover (fractions of trim height from the top):

| Zone | Height | Content |
|---|---|---|
| Title zone | 0-30% | Calm background (sky, wall, flat colour); title in 1-2 lines |
| Hero zone | 25-85% | 1 main character (head at least 1/5 of cover height) plus at most 2 supporting; faces toward the viewer or toward the title |
| Base zone | 85-100% | Ground, subtitle ribbon, author pill; nothing essential in the bottom 0.375 in |

- One focal point: the main character's face. Largest face, highest contrast, most saturated accent near it. [knowledge]
- Fill the frame: the character group should occupy 55-70% of the cover area. Small figures in a big landscape vanish at thumbnail size. [knowledge]
- For a colouring book, the cover should promise the inside: same characters, same line style, visibly "colour-able" shapes; a common device is one part of the picture left as black-and-white line art or a pencil/crayon motif. [knowledge]
- Limit the count: 1-3 characters on the front. Models degrade at 3+ characters, and so does legibility. [tested on B/W scenes; no colour cover generated yet]
- Overlap title and art slightly (hair or a hand crossing behind/in front of a letter) only if you composite by hand; with code-placed text keep the zones separate. [knowledge]
- Aspect: 8.625 x 11.25 in (with bleed) is 0.767; generating at 1024 x 1280 (0.80) leaves a little to crop from the sides. Our script crops sides centred, and crops height 35% from the top and 65% from the bottom when the art is too tall. [tested]

Thumbnail test (renders the front panel of the built cover PDF so the title is included; `print/cover_front_art_300dpi.png` is the art alone, without text). Snippet not run yet:
```python
import json, fitz
from PIL import Image
lay = json.load(open("print/cover_layout.json"))
pg = fitz.open("print/cover.pdf")[0]
pix = pg.get_pixmap(dpi=100, clip=fitz.Rect(lay["front_x0_in"] * 72, 0, pg.rect.width, pg.rect.height))
im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
for h in (100, 160, 250):
    t = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
    t.save(f"thumb_{h}.png"); t.convert("L").save(f"thumb_{h}_grey.png")
```
Pass criteria: title words legible at 160 px; hero silhouette identifiable at 100 px; in greyscale the hero and the title still separate from the background; on a white page and on a dark page the cover edge is still visible (avoid pure-white cover edges; shops have white backgrounds). [knowledge]

### 5. Title-safe space and print geometry
Numbers used by `tools/build_cover.py` (8.5 x 11 paperback, white paper, black-and-white interior): [tested]

- Bleed 0.125 in on top, bottom and outer edges. Full cover width = 0.125 + 8.5 + spine + 8.5 + 0.125; height = 11.25 in.
- Spine width = page count x 0.002252 in (white paper, B/W interior); our 66 pages give 0.1486 in. Cream paper is 0.0025 and premium colour 0.002347 in per page; a third-party calculator lists standard colour at 0.002252 (unverified). All of these were read as search summaries of the printer's help pages, so confirm in the printer's cover calculator. [source]
- Text safety: the printer's minimum is small (0.125 in), but trimming drifts; we keep all text and faces 0.375 in or more inside the trim, and title width at most trim width minus 0.9 in. [tested]
- Front art runs from the spine fold to the right bleed edge: 8.625 x 11.25 in = 2588 x 3375 px at 300 DPI.
- Spine text needs at least 79 pages (one help page words it as "more than 79" and the printer's own cover tool wants 80, so treat 80+ as the safe line); our 66-page colouring book has a plain coloured spine. [source]
- Barcode: the printer prints its own barcode in a 2 x 1.2 in white box on the back cover, on top of whatever is there, so keep that area plain. Our build leaves a 2.2 x 1.4 in white box in the lower right of the back panel, 0.25 in from the spine and the bottom trim. Search summaries of the printer's help pages disagreed on the corner (lower right on some, lower left on others), so the corner is (unverified): download the official cover template for the exact book and follow it. A self-supplied barcode needs the same 2 x 1.2 in area, pure black, 300 DPI or vector, at least 0.25 in from the spine and the trim. [source, via search summaries]
- Minimum 300 DPI for cover images; the printer suggests at most 600 DPI to keep the file under its 650 MB limit. [source, via search summaries]

### 6. Typography pairing
| Role | Font (licence) | Notes |
|---|---|---|
| Title / headings | Bangers (SIL OFL 1.1) | Comic/manga energy, all-caps; in our repo with its licence file [tested] |
| Body, subtitle, blurb | Andika (SIL OFL 1.1) | Designed for beginning readers: single-storey a and g, clear l/I/1 [tested] |
| Rounder, younger title | Luckiest Guy, Chewy (Apache-2.0) | Verified in the Google Fonts repo under `apache/` [source] |
| Softer alternatives | Fredoka, Baloo 2, Nunito, Lilita One (SIL OFL 1.1) | Each sits under `ofl/` in the Google Fonts repo with an OFL.txt; copy that file when bundling [source] |

- OFL and Apache fonts may be embedded in commercial books; keep the licence text file next to the font in the repo. Do not use fonts that came with an OS or an app without checking their embedding terms. [knowledge]
- Title size: each title line about 10-13% of cover height (86-96 pt on an 11 in page), auto-shrunk to fit width. [tested]
- Legibility stack for a title over art: fill (white or accent yellow) + outline in the ink colour (5 pt on our 86-96 pt title; 3.5 pt for 40-46 pt headings) + solid offset shadow (about 5% of font size right, 6% down). Draw shadow, then outline, then fill. [tested in the PDF over a flat placeholder, not yet over real art]
- Two lines, different fills (white then yellow) reads as a logo and separates series name from book name. [tested]
- Text over busy art needs a container: rounded white ribbon with ink-colour border (3 pt) for the subtitle, solid ink-colour pill with white text for the author. [tested]
- Contrast target for small text: at least 4.5:1 luminance ratio (the web accessibility threshold is a convenient yardstick); navy `#1d2a5b` on white is about 13.7:1. [knowledge]
- Never ask the image model to render the title; it misspells and you cannot move it (the klein 4B model card itself warns that rendered text may be inaccurate [source]). Prompt "no text, no letters, no sound effects", and drop wording such as "manga effect lines" if lettering still appears (file 09). [tested on B/W pages]

### 7. Back-cover design
Top-to-bottom order that works for a children's colouring/story book: [tested]

1. Two-line hook heading in the title font (46 and 40 pt), same white/yellow scheme as the front.
2. Blurb in a white rounded box: 4-6 short centred lines, 15-16 pt, written to the adult buyer (what the child gets, age range, what is inside).
3. Three "look inside" interior page thumbnails, each about 2.05 in wide with a 2 pt ink border, evenly spaced. Showing real pages is a strong selling element for colouring books. [knowledge]
4. One or two feature lines in bold 14 pt (scene count, age range, single-sided pages).
5. Barcode clearance box in the lower corner next to the spine (corner unverified, see section 5).

Background: a single flat tint taken from the front cover's dominant colour, with a quiet pattern (our radial speed lines in a slightly lighter solid tint). Keep the back calmer than the front; it must not compete. Use solid colours rather than alpha transparency, because print workflows flatten transparency and that can shift colour or leave thin seams; our build script was changed to solid tints for this reason. [tested as a pipeline choice; the exact failure it prevents is not documented]

### 8. Colouring a line-art page consistently
Decision table:

| Need | Method | Cost | Consistency |
|---|---|---|---|
| Painted colour cover from B/W character sheets | Reference-edit model: sheets in, "paint in full colour" prompt | 1 hosted image or 35-60 min on the CPU runner | Good for 1-2 characters [tested] |
| Colour version of an existing B/W page, lines must not move | Hosted edit model with the page as reference: "colour this exact drawing, do not change any line" + palette words | 1 hosted image | Good; diff the lines afterwards |
| Many pages with identical character colours (picture book) | Code flood-fill of regions from the 1-bit line art, colours from a per-character palette JSON, then code cel shadow | Free, seconds | Exact, but needs region-to-colour mapping |
| Back-cover thumbnails, sample pages | Use the B/W pages as they are | Free | n/a |

Code flat-fill sketch (deterministic "flats", the same first step human colourists use):
```python
import cv2, numpy as np
ink = cv2.imread("page.png", 0) < 128                      # True where line
closed = cv2.dilate(ink.astype(np.uint8), np.ones((5, 5), np.uint8))  # close small gaps
n, lab = cv2.connectedComponents((closed == 0).astype(np.uint8), connectivity=4)
out = np.full((*ink.shape, 3), 255, np.uint8)
for region_id, bgr in region_colours.items():              # mapping chosen once per page
    m = cv2.dilate((lab == region_id).astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
    out[m] = bgr                                           # grow each fill a few px so it reaches under the line
out[ink] = (40, 28, 25)                                    # dark navy-black ink on top (BGR)
```
Practical notes: gaps in line art make regions leak, so close gaps first and reject regions that touch the page border unexpectedly; map regions to colours by sampling a low-resolution AI-coloured version of the same page (majority colour per region, then snap to the nearest palette entry). That hybrid gives AI colour choice with exact, repeatable palette colours and untouched lines. [knowledge, not yet run in this project]

Open-source colourisation tools and their licences (checked on GitHub today):

| Tool | Licence | Commercial use | Fit for us |
|---|---|---|---|
| lllyasviel/style2paints (V4/4.5) | Apache-2.0 | Allowed by code licence | Old TensorFlow app, layered output; realistically needs a GPU; untested here |
| pfnet/PaintsChainer | MIT | Allowed | 2017-era Chainer code; dated quality; untested |
| orashi/AlacGAN | MIT | Allowed | Research code with colour hints; dated |
| ali-vilab/MangaNinjia (MangaNinja) | CC BY-NC 4.0 | NOT allowed | Strong reference-following, but do not use for the books |
| tellurion-kanata/colorizeDiffusion | Custom/unclear on GitHub; model card lists CC BY-NC 4.0 | Treat as NOT allowed | Skip |
| robbyant-research/AniDoc | Repo Apache-2.0; a third-party listing calls the model non-commercial, base video model has its own terms | Unverified, treat as NOT allowed | Video-oriented anyway |
| qweasdd/manga-colorization-v2 | No licence file | NOT allowed (all rights reserved by default) | Skip |
| kvfrans/deepcolor | No licence file | NOT allowed | Skip |
| Acly/krita-ai-diffusion | GPL-3.0 (plugin code) | Tool use is fine; outputs follow the underlying model licence | Needs a GPU or cloud backend |
| FLUX.2 klein 4B via stable-diffusion.cpp | Model Apache-2.0 (see file 10), runtime MIT | Allowed | Our working path [tested] |

No licence file means no permission: skip such repos even if the code is public. A permissive code licence does not cover the weights or the training data; read the model card as well. [knowledge]

### 9. Checking colours by code
```python
from PIL import Image
im = Image.open("cover_art.png").convert("RGB").resize((256, 320))
q = im.quantize(colors=8, method=Image.MEDIANCUT)
pal = q.getpalette()[:24]; counts = sorted(q.getcolors(), reverse=True)
for n, idx in counts: print(f"{n/ (256*320):5.1%}  #{pal[3*idx]:02x}{pal[3*idx+1]:02x}{pal[3*idx+2]:02x}")
```
Read the output against the plan: is the dominant colour really about 60%? Is the accent under 15%? Do the character's hair/clothes clusters sit near the sheet's hex values (per-channel difference under about 25)? Also compute mean HSV saturation; above about 0.8 overall means the print will look duller than the screen. [knowledge]

### 10. Upscaling colour art to 300 DPI
Required pixels = inches x 300. Front with bleed 2588 x 3375; a full-bleed 8.5 x 8.5 picture-book page is 2625 x 2625.

| Tool | Licence | Runs on | Notes |
|---|---|---|---|
| stable-diffusion.cpp upscale mode with `RealESRGAN_x4plus_anime_6B.pth` | Runtime MIT; Real-ESRGAN repo BSD-3-Clause | CPU runner | What we use; 4x in one pass [tested] |
| xinntao/Real-ESRGAN-ncnn-vulkan | MIT | Vulkan GPU (incl. many integrated GPUs) | Portable binary; not tried on the laptop |
| bilibili/ailab Real-CUGAN, nihui/realcugan-ncnn-vulkan | MIT | GPU / Vulkan | Anime-specific, 2x-4x, denoise levels |
| nagadomi/waifu2x | MIT | GPU/CPU | Older, gentle, good at 2x |
| upscayl/upscayl | AGPL-3.0 | Desktop GUI, Vulkan | AGPL binds the software, not your images; GUI only |
| chaiNNer-org/chaiNNer | GPL-3.0 | Desktop GUI | Node-based batch pipelines |
| Our OpenCV fallback | own code | Laptop CPU, seconds | Cubic enlarge + bilateral smooth of colour, then re-ink dark lines from a blurred grey mask [tested] |

Command form (standalone upscale): `sd-cli -M upscale --upscale-model RealESRGAN_x4plus_anime_6B.pth -i cover_art.png -o cover_art_x4.png`. [source] Our runner downloads the weights from the Real-ESRGAN v0.2.2.4 release only for the cover target. [tested]

Order of operations: generate (about 1 MP) -> 4x AI upscale (1024 x 1280 becomes 4096 x 5120) -> crop to aspect -> downsample with area interpolation to the exact 300 DPI pixel size -> place in the PDF. Downsampling after over-upscaling hides ESRGAN artefacts. [tested]

Anime upscalers keep lines crisp and flats clean but invent texture in gradients and can "melt" tiny faces or hands; always inspect faces at 100%. General photo upscalers add noise-like texture to flat cel colour; prefer the anime models. [knowledge]

### 11. RGB, CMYK and print-on-demand
- Screens are RGB light; presses are CMYK ink with a smaller gamut. Bright RGB colours with no ink equivalent get pulled to the nearest printable colour and look flatter. [knowledge]
- The printer's cover guidance recommends CMYK images, yet RGB PDFs are accepted and converted on their side; our reportlab pipeline outputs sRGB and passed. Treat CMYK conversion as optional and the printed proof as the real test. [source] [tested for acceptance; colour match not yet judged on paper]
- Colours that shift most: pure blue `#0000ff` (goes purple), neon green `#00ff00`, magenta-pink `#ff00ff`, electric cyan `#00ffff`, very saturated orange. Safer cousins: `#2a5bd7`, `#4fbf5a`, `#e0489a`, `#35bfe0`, `#ff8a2a`. [knowledge]
- Dark areas: a mid-dark navy or brown prints richer than large fields of RGB black; very heavy ink coverage can crack on the spine fold and scuff under matte lamination. [knowledge]
- Matte lamination lowers contrast and saturation slightly; glossy keeps colour punchy and suits children's covers. Lift midtones 3-5% if choosing matte. [knowledge]
- Optional soft-proof on the laptop: Pillow `ImageCms` can convert sRGB to a CMYK ICC profile and back for a preview; you must supply a profile file whose licence allows it, and results depend on the profile, so use it only to spot big shifts. [knowledge, not run here]
- Black-and-white interiors are a separate job (1-bit, 600 DPI); see file 07.

## Pitfalls
- Beautiful at full size, mud at thumbnail: too many characters, mid-value everything, thin title. Fix by cropping in and raising value contrast.
- Title placed over hair or busy background: unreadable even with outline. The cure is in the prompt (reserved calm zone), not in the font.
- Character colours differ between cover and sheet (hair shade, hoodie colour): readers notice. Compare dominant clusters against the sheet's hex values before approval.
- Colour leakage between characters in one prompt (one child's hoodie colour on another): give each a distinct dominant colour, repeat name + colour, or generate characters separately and composite. [tested for attributes in general]
- Soft airbrush shading or 3D-render look when you wanted cel: add "flat cel shading, hard-edged shadows, no gradients" and remove words like "detailed", "cinematic lighting", "volumetric".
- Image-model text on the cover (fake letters, signatures, watermarks): reject and regenerate with "no text"; also a possible sign of memorised training art.
- Upscaler halos or doubled lines around ink: downsample after upscaling, or use the re-ink fallback.
- Faces or hands inside the bleed/trim danger zone get cut; check with the 0.375 in guide drawn on the preview.
- Transparency or soft alpha shadows in the PDF: replace with solid tints. [tested]
- Barcode box forgotten or covered by art: the printer overprints a white box anyway, possibly on a character.
- Using a "free" colourisation repo without a licence file or with CC BY-NC: not usable for a sold book.
- Pure white cover edge disappears on a white shop page; pure saturated RGB prints dull; both are invisible on your own monitor.
- Spine multiplier copied from a different paper type shifts the whole front cover sideways.

## Sources
- tools/build_cover.py, tools/ci_draw.py, .github/workflows/draw.yml in this repo — all [tested] geometry, fonts, palette, upscale order, cover prompt — checked 2026-11-29
- https://kdp.amazon.com/help/topic/G201953020 (read only as search-result summaries, page not opened) — bleed 0.125 in, 300 DPI minimum, 79-page spine-text rule, spine formula 0.002252 in/page for white paper, barcode 2 x 1.2 in, CMYK recommendation, single PDF with back+spine+front — checked 2026-11-29
- https://github.com/leejet/stable-diffusion.cpp (docs/models/esrgan.md) — standalone `-M upscale --upscale-model FILE -i INPUT` — MIT — checked 2026-11-29
- https://github.com/xinntao/Real-ESRGAN — RealESRGAN_x4plus_anime_6B anime upscale model — BSD-3-Clause — checked 2026-11-29
- https://github.com/xinntao/Real-ESRGAN-ncnn-vulkan — portable Vulkan upscaler — MIT (LICENSE file read) — checked 2026-11-29
- https://github.com/bilibili/ailab (Real-CUGAN/LICENSE) — anime super-resolution — MIT — checked 2026-11-29
- https://github.com/nihui/realcugan-ncnn-vulkan — MIT — checked 2026-11-29
- https://github.com/nagadomi/waifu2x — MIT — checked 2026-11-29
- https://github.com/upscayl/upscayl — GUI upscaler — AGPL-3.0 — checked 2026-11-29
- https://github.com/chaiNNer-org/chaiNNer — node-based image processing — GPL-3.0 — checked 2026-11-29
- https://github.com/lllyasviel/style2paints — layered line-art colourisation — Apache-2.0 — checked 2026-11-29
- https://github.com/pfnet/PaintsChainer — MIT — checked 2026-11-29
- https://github.com/orashi/AlacGAN — MIT — checked 2026-11-29
- https://github.com/ali-vilab/MangaNinjia — reference line-art colourisation — CC BY-NC 4.0, non-commercial — checked 2026-11-29
- https://github.com/tellurion-kanata/colorizeDiffusion and https://huggingface.co/tellurion/ColorizeDiffusion — non-standard repo licence; model card metadata CC BY-NC 4.0 (seen via search summary) — treat as non-commercial — checked 2026-11-29
- https://github.com/robbyant-research/AniDoc — repo Apache-2.0; weights/base-model terms not verified — checked 2026-11-29
- https://github.com/qweasdd/manga-colorization-v2, https://github.com/kvfrans/deepcolor — no licence file, not usable commercially — checked 2026-11-29
- https://github.com/Acly/krita-ai-diffusion — GPL-3.0 — checked 2026-11-29
- https://github.com/google/fonts (apache/luckiestguy, apache/chewy) — Apache-2.0 fonts — checked 2026-11-29
- https://github.com/silnrsi/font-andika — Andika — SIL OFL 1.1 — checked 2026-11-29; Bangers OFL text is in print/fonts/OFL-Bangers.txt
- Colour theory, cel-shading, typography and gamut guidance not tied to a URL above is general craft knowledge, marked [knowledge].
