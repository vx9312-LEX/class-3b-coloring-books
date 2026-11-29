# Drawing with Code: SVG, Bezier Construction and Code-Drawn Control Layouts
Tags: svg, bezier, code drawing, procedural, vector, drawsvg, svgwrite, pycairo, skia, pillow, opencv, reportlab, matplotlib, speed lines, border, frame, pattern, screentone, lettering, title, avatar generator, dicebear, starvector, omnisvg, chat2svg, svgdreamer, llm svg, parametric face, chibi, control image, layout, reference image, 1-bit, 600 dpi
Read this when: a page element is geometric or repeated (border, pattern, speed lines, title, simple prop, mascot, layout guide) and you are deciding whether to draw it with code instead of spending an image-model run on it.
Level: 6

## Rules (the short version)
1. Split every page into "geometry" and "drawing": code draws geometry (borders, frames, panels, speed lines, patterns, lettering, page numbers, simple props); image models draw characters and organic scenes. [tested]
2. Never ask an image model for text, a border or a page frame; composite them in code after the cleaning step (`process.py` trims, rescales and hollows whatever passes through it). They are free, exact and identical on all 30 pages. [tested]
3. Code-drawn characters only pass at "icon/chibi/mascot" level (head plus simple body, front or 3/4 view). For a story-scene character, use an image model; a code face next to model-drawn pages looks like an emoji. [tested]
4. Work in one unit system: page in inches, 600 px per inch, line weights in millimetres converted with `px = mm / 25.4 * 600` (1.0 mm = 24 px, 1.5 mm = 35 px). [tested]
5. Draw strokes as closed shapes with round joins and round caps; every colourable region must be fully closed. Verify by counting white connected components after thresholding. [tested]
6. Code-drawn elements must pass the same gates as model art (file 07): smallest colourable region at least 10 mm across for ages 4-6, 6 mm for 6-8, 3-4 mm for our 8-12 books; fills and strokes wider than about 2 mm count as solid black, capped at 0.6 in² per interior page (filled speed-line wedges and a 2.4 mm border each broke that cap). [knowledge] for the sizes, [tested] for the black cap
7. Use cubic Beziers with few nodes: a head outline is 4-6 segments, a hair clump 2-3. More nodes means wobble, not detail. [knowledge]
8. Mirror instead of redrawing: build the left half of a face/prop, reflect it, then break symmetry on purpose (hair parting, head tilt of 3-8 degrees, one raised brow). [knowledge]
9. Make every random element seeded (`random.Random(seed)`), and store the seed in the page manifest, so a page can be rebuilt bit-for-bit with the same library versions. [tested]
10. Rasterise directly at final size (5100 x 6600 px for 8.5 x 11 in) with anti-aliasing, then threshold at 127 to 1-bit; do not draw small and upscale. A simple full page takes about 1 s and about 100 KB as PNG. [tested]
11. For the PDF, prefer true vector for code-drawn layers (reportlab paths) and 1-bit raster for model-drawn art; vector lines stay sharp at any printer resolution. [knowledge]
12. When an LLM writes SVG, give it a grid, a viewBox, a shape budget and a named-parts list, then render and look at the result before accepting; iterate 2-3 times. Never trust unrendered SVG. [knowledge]
13. Use code-drawn layouts (coloured blobs, stick figures, labelled boxes) as a reference image to pin "who stands where" for 3+ character scenes; treat this as an experiment until it is proven on our model. [knowledge]
14. Do not adopt a research text-to-SVG model for production: OmniSVG needs 16-26 GB of GPU memory, StarVector's own README limits it to icons, logos and diagrams, Chat2SVG and IconShop have no licence, and none is shown to produce closed colouring line art. [source]
15. Check the licence of the art, not only of the code: avatar libraries are often MIT code with CC BY or custom-licensed artwork. [source]
16. Convert title text to outlines and use only fonts with an embedding-friendly licence: the SIL OFL FAQ allows use in printed books and embedding in documents. [source]

## Details

### 1. Decision table: code, model, or both
| Element | Best tool | Why |
|---|---|---|
| Page border, rounded frame, panel gutters | Code | Exact, identical on every page, zero model time |
| Title / "This book belongs to" / page numbers / captions | Code | Models misspell; code is always right |
| Speed lines, focus lines, sunburst, sparkles, stars, bubbles | Code | Pure geometry, seeded randomness. On interior pages draw rays as plain strokes, not filled wedges (section 6) |
| Repeating patterns (dots, scales, waves, checks, clouds, seigaiha-like arcs) | Code | Tiling must be exact |
| Screentone dots (cover or grey interior only) | Code | Not for 1-bit colouring pages: dots are not colourable |
| Simple props: ball, star wand, kite, balloon, cupcake, house front, signpost | Code or LLM-written SVG | 5-25 shapes each |
| Mazes, dot-to-dot, colour-by-number grids, spot-the-difference frames | Code | Logic-driven; image models rarely get them right |
| Mascot / chibi head, emoji-like faces, stickers | Code (parametric) | Acceptable at icon level |
| Story character in a pose, hands, clothing folds, hair with flow | Image model | Code cannot match the gesture and line rhythm |
| Multi-character scene | Image model, optionally guided by a code-drawn layout | See section 8 |
| Bonus activity pages (bookmarks, certificates, name tags) | Code + a pasted model-drawn character | Cheap extra pages |

Rule of thumb: if you can describe it completely with fewer than about 30 primitives, code it. If the charm comes from line rhythm, weight variation or anatomy, generate it.

### 2. Library choice (licences checked 2026-11-29)
| Library | Licence | Use it for | Notes for our 8 GB Windows laptop |
|---|---|---|---|
| OpenCV (`opencv-python-headless`) | Apache-2.0 | Direct raster drawing at 600 DPI, polylines, fillPoly, thresholding, region counting | Already installed; fastest path. [tested] |
| Pillow | MIT-CMU (HPND) | 1-bit conversion, saving with DPI, text with `stroke_width` | In our Windows venv `ImageFont.truetype` fails ("DLL load failed while importing _imagingft: The filename or extension is too long"): every Pillow binary module whose full path is 252 characters or longer fails to load (also ImageMath, ImageMorph, ImageCms), while those at 250 or shorter load. Fix (untested): create the venv in a shorter directory; until then draw text with reportlab or OpenCV. [tested] |
| reportlab | BSD | True-vector paths and outlined text straight into the PDF | Already installed; `canvas.beginPath()`, `curveTo`, text render mode 2 for outline lettering. [knowledge] |
| drawsvg 2.x | MIT | Writing SVG with a pleasant API (Path, Group, Use, clip paths) | Writing SVG is pure Python. PNG export needs Cairo via the optional extras, which is awkward on Windows. [source] |
| svgwrite | MIT (LICENSE.TXT read; GitHub's detector shows none) | Legacy SVG writing | Marked UNMAINTAINED by its author (README: inactive, bug fixes only). Prefer drawsvg or plain f-strings. [source] |
| Plain Python f-strings | none | Writing SVG with zero dependencies | SVG is text; a 30-line helper is enough (snippet below). [knowledge] |
| pycairo | LGPL-2.1-only or MPL-1.1 (dual, per its COPYING file) | High-quality anti-aliased vector raster, PDF/SVG surfaces | PyPI carries Windows wheels (1.29.2, under 1 MB each); LGPL is fine for a tool you only run. Not installed or tried on this machine. [source] |
| skia-python | BSD-3-Clause | Best path quality, path ops (union/difference), stroke-to-fill | Self-contained Windows wheels of about 11 MB (144.1 on PyPI); depends on numpy and pybind11. Not installed or tried on this machine. [source] for the wheels, [knowledge] for the features |
| matplotlib (`matplotlib.path`, `PathPatch`) | PSF-style (BSD-compatible) | Quick Bezier previews, saving SVG/PDF without Cairo | Heavy import; set `figsize` in inches and `dpi=600`, turn the axes off. [knowledge] |
| svgpathtools | MIT | Measuring length and area, splitting, intersecting paths (offset curves only through an example function in its README) | `Path.isclosed()` answers "is this region closed?" in vector space. [source] |
| fontTools | MIT | Extracting glyph outlines as Bezier paths for custom lettering | Lets you warp, arc or inflate letters as shapes. [source] |
| CairoSVG / svglib | LGPL-3.0 | SVG to PNG / SVG to reportlab drawing | CairoSVG needs the Cairo DLL; svglib is pure Python and covers only part of SVG (no masks, limited CSS); its PDF output needs no Cairo, its PNG output needs a renderPM backend. [source] |
| vtracer | MIT | Raster to SVG tracing (the reverse direction) | See file 14. Potrace and its pure-Python port (`potracer`, already in our venv) are GPL-2.0-or-later: fine to run, do not bundle. [source] |

Default stack for this project: draw with OpenCV at 600 DPI (or reportlab vector for the PDF layer), write SVG with f-strings only when an editable vector file is wanted.

### 3. Page maths at 600 DPI
- 8.5 x 11 in = 5100 x 6600 px. Margins: our layout keeps 0.6 in inside and 0.5 in elsewhere (file 07); the KDP minimums listed there are 0.375 in inside (24-150 pages) and 0.25 in outside. The test page drew its border at 0.375 in = 225 px.
- Line weights: copy the book's age band from file 07 so code lines match the model art (our 8-12 books: outer 0.6-1.0 mm = 14-24 px, inner 0.35-0.5 mm = 8-12 px; ages 6-8: 1.0-1.5 mm = 24-35 px). The test page used 28 px (1.2 mm). Border 1.5-1.7 mm (35-40 px). Use at most three weights per page.
- A uint8 page is 34 MB in RAM; a 4x supersample would be 540 MB, so on 8 GB draw at 1x with `cv2.LINE_AA` and threshold. Edges are clean at 600 DPI. [tested]
- Test page (sunburst + parametric face + border + lettering): about 1 s, 102 KB 1-bit PNG, byte-identical on repeat runs. [tested]

### 4. Bezier construction basics
- A cubic segment is `P0, C1, C2, P3`. For a smooth join, the handle leaving a node must point exactly opposite the handle arriving at it.
- Circle from four cubics: handle length = 0.5523 x radius. Ellipse: scale the same construction.
- Sample a cubic to a polyline for OpenCV with 48-64 points per segment; fewer shows facets at 600 DPI on long curves.
- Tapered ("inked") stroke: do not use a constant-width stroke. Build a closed shape from the centre line offset by `+w(t)` and `-w(t)` along the normal, with `w(t) = w_max * sin(pi*t)^0.6`, and fill it (formula not run in our test). This is what gives a manga-pen look; it is also why manga speed lines are thin filled triangles (on our interior pages keep filled shapes narrower than about 1.7 mm, see section 6).
- Keep a parts library as functions returning point arrays (`head(u)`, `eye(u, style)`, `hair_clump(p0, p1, bulge)`), all scaled by one unit `u`. Compose with translate/rotate/mirror matrices.

Minimal sampler (used in our test page):
```python
def bez(p0, p1, p2, p3, n=64):
    t = np.linspace(0, 1, n)[:, None]
    p0, p1, p2, p3 = map(np.array, (p0, p1, p2, p3))
    return (1-t)**3*p0 + 3*(1-t)**2*t*p1 + 3*(1-t)*t**2*p2 + t**3*p3
cv2.polylines(img, [np.round(pts).astype(np.int32)], False, 0, 28, cv2.LINE_AA)
```
Dependency-free SVG writer:
```python
def svg(w_in, h_in, body, px=600):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w_in}in" height="{h_in}in" '
            f'viewBox="0 0 {w_in*px} {h_in*px}"><g fill="none" stroke="#000" '
            f'stroke-linecap="round" stroke-linejoin="round">{body}</g></svg>')
path = lambda d, w=28, fill="none": f'<path d="{d}" stroke-width="{w}" fill="{fill}"/>'
```

### 5. Parametric anime/chibi face (unit `u` = half head width)
Front view, child-friendly chibi proportions. All offsets are from the head centre `(cx, cy)`; y grows downward.
| Part | Construction | Parameter range |
|---|---|---|
| Cranium | Upper half-ellipse, radii `u` x `1.05u`, centred at `cy + 0.05u` | fixed |
| Jaw | Two mirrored cubics from the cheek `(cx -/+ u, cy + 0.05u)` to the chin `(cx, cy + 1.05u)`; controls at `(cx - u, cy + jaw*u)` and `(cx - 0.45u, cy + 1.02u)` | `jaw` 0.45 (pointed, older) to 0.70 (round, younger) |
| Eye line | `cy + 0.28u` (eyes sit below the middle of the head; lower = younger) | 0.15u to 0.35u |
| Eye spacing | Eye centres at `cx -/+ 0.42u`; that leaves a 0.36u gap, three quarters of an eye width (0.48u gives a full eye width) | 0.38u to 0.48u |
| Eye size | Ellipse half-width `0.24u`, half-height `0.34u` | half-height 0.22u (calm, older) to 0.40u (cute) |
| Upper lash | Arc over the top 140 degrees of the eye, 2x line weight, slightly wider than the eye | tilt -10 to +10 degrees for droopy / sharp |
| Highlight | Closed circle, radius `0.28 x` eye half-width, upper-left of the iris, same side in both eyes (do not mirror it) | 1-2 highlights |
| Brow | One cubic `1.6-1.9` eye half-heights above the eye centre | angle carries the emotion |
| Nose | Omit, or a 0.05u tick at `cy + 0.52u` | |
| Mouth | Cubic 0.32u wide at `cy + 0.72u`; `smile` sag 0.10u | -0.08u (sad) to 0.18u (big smile); open mouth = closed D-shape |
| Ears | Small C-curves at `cx -/+ u`, from the eye line to the nose line | hidden by hair for speed |
| Hair | 5-9 closed clumps hung from a hairline at `cy - 0.45u`, each a 2-cubic leaf shape, overhanging the head outline by 0.08-0.15u | vary widths 1 : 1.6 : 0.8, never equal |

Expression presets = brow angle + lid cut + mouth curve: happy (brows flat-high, smile 0.15u), surprised (brows +0.15u, mouth small O, eyes taller), determined (inner brow ends down 15 degrees, flat mouth), sleepy (lid line cuts the eye at 50%). For the craft behind these numbers see file 02.

What our test showed: the construction is correct and print-clean, but the result reads as a generic emoji, with no hair flow, no neck and no weight variation. Adequate for stickers, badges, "draw the missing face" activity pages and layout guides; not adequate as a story character. [tested] The test drew the cranium, jaw, eyes, lashes, highlights, brows and mouth only; the nose, ear, hair, expression-preset and 3/4-view numbers are untested.

3/4 view shortcut: shift all features 0.18u toward the turn side, shrink the far eye width to 70%, move the chin 0.12u toward the turn side, flatten the far cheek. Beyond that (profile, tilt up/down), stop coding and use a model.

### 6. Geometry recipes
Only the radial speed lines and the page border were run and measured; the other recipes are untested geometry notes.

**Speed / focus lines (radial).** `n = 40-70` wedges around a vanishing point; each wedge is a triangle with its tip at radius `r_in * U(1.0, 1.35)` and base at `r_out` beyond the page edge, half-angle `U(0.5, 1.4)` degrees; jitter the angle by +/-30% of the step. Then fill a white circle or the character silhouette to knock out the centre. Filled wedges are for covers only: composited after cleaning, 48 filled wedges gave about 6 in² of solid black by the `process.py` QC measure (gate 0.6 in², file 07) at under 8% ink coverage; passed through `process.py`, its hollowing step cut 30 of the 48 open. On interior pages draw each ray as a plain stroke at the page's line weight (48 strokes of 0.6-1.0 mm: no solid black, 4% ink, no new regions). Hollow wedges only work when few and wide (18 at half-angle 2-3.5 degrees passed with a few slivers to erase; 48 narrow ones left 42 slivers too small to colour). [tested]
```python
tip = (cx + r0*cos(a), cy + r0*sin(a))
base = [(cx + R*cos(a-h), cy + R*sin(a-h)), (cx + R*cos(a+h), cy + R*sin(a+h))]
cv2.fillPoly(img, [np.int32([tip, *base])], 0, cv2.LINE_AA)                # cover: filled wedge
end = (int(cx + R*cos(a)), int(cy + R*sin(a)))
cv2.line(img, (int(tip[0]), int(tip[1])), end, 0, 17, cv2.LINE_AA)      # interior: plain stroke, 0.7 mm
```
**Parallel motion lines.** Same idea with tapered horizontal slivers, lengths `U(0.3, 1.0) x` page width, vertical spacing drawn from a random gap list so they never look evenly ruled.

**Borders and frames.** Rounded rectangle at the margin, 1.5-1.7 mm stroke (35-40 px scores zero on the solid-black check; a 2.0 mm page border already uses 0.25 of the 0.6 in² cap and 2.4 mm scores 2.2 in²) [tested]; a second 0.8 mm line 3 mm inside reads as "designed". Corner ornaments: draw one corner (star, leaf, cloud) and mirror it four times. Themed edge (waves, scallops, bunting): repeat one cubic motif an integer number of times: `count = round(side_length / motif_length)`, then rescale the motif to fit exactly.

**Patterns.** Build one tile, repeat it on a grid, clip to the target shape (mask with `cv2.bitwise_or` or SVG `clipPath`). Half-drop (offset alternate columns by half a tile) hides the grid. Keep each cell at or above the smallest-region size of the book's age band (file 07). Overlapping-arc scales: circles of radius `r` on a grid `(2r, r)` with alternate rows offset by `r`, drawn top to bottom so each row hides the lower half of the one above.

**Sparkles and stars.** A four-point sparkle is four cubics pinched toward the centre (controls at 0.15 of the radius). A five-point star: outer radius `R`, inner `0.42R` (0.382R is the geometric star; 0.42-0.5 looks friendlier and is easier to colour). Scatter with Poisson-disc style rejection so none touch.

**Panels.** Manga-style page split: gutters 4-5 mm, 1.5 mm panel outline, slight diagonals (2-6 degrees) for action. Generate each panel's art at the panel's aspect ratio, then paste; the frame is drawn last, on top.

**Speech bubbles.** Ellipse plus a tail: a triangle whose base is 15-20 degrees of the ellipse, unioned (fill white, then stroke the outer contour only). Shout bubble: 14-20 spikes alternating between radius `R` and `U(1.2, 1.45)R`.

### 7. Title lettering
- Outline ("colour-me") lettering is the standard for colouring books: thick black contour, white inside. Stroke at least 1.2 mm, letter height at least 12 mm, tracking loosened 3-6% so neighbouring outlines do not merge.
- Pillow: `draw.text(xy, s, font=f, fill=255, stroke_width=28, stroke_fill=0)` (not run here: FreeType would not load). reportlab (vector): `t = c.beginText(); t.setTextRenderMode(2); c.setLineWidth(...); c.setFillColorRGB(1,1,1)` (not run in this test). OpenCV fallback when FreeType is unavailable: draw the text twice, first black at thickness `T`, then white at `T - 2*line` (works, but the built-in Hershey fonts look technical, not playful). [tested] for the OpenCV fallback only
- Always put lettering on a knocked-out white panel or banner: in our test, lettering laid directly over speed lines was unreadable. [tested]
- Playful effects by code: arc baseline (place each glyph on a circle, rotate to the tangent), bounce (alternate +/-3% baseline shift and +/-4 degrees rotation, seeded), drop shadow as a second outline offset 2 mm down-right.
- Fonts: use SIL Open Font Licence families (most of the Google Fonts catalogue; `print/fonts` already holds Andika and Bangers) and read each font's own licence file. The OFL FAQ allows use in printed books (1.1) and embedding in documents (1.12), and says the document itself does not fall under the OFL (1.13). Fonts supplied with Windows: Microsoft's FAQ allows selling printed work and document embedding within each font's embedding flags, but forbids copying the font files to other machines, converting or modifying them, so they cannot go into our repo or CI runner; avoid them for the book. Never imitate a franchise logo style. [source]

### 8. Code-drawn layouts as control images
The problem this targets: our local model (FLUX.2 klein 4B) duplicates, swaps or merges characters in scenes of 3 or more.
- stable-diffusion.cpp passes reference images with `-r IMAGE` (repeatable; `tools/ci_draw.py` already does this), and for FLUX.2 klein feeds them as VAE reference latents. ControlNet there exists only for SD 1.5, SDXL and Z-Image, not for FLUX.2 (details in file 13), so a layout acts as a soft reference, not as a hard constraint. [source]
- Layout recipe to try (unverified on our pipeline, run one A/B before relying on it; file 13 section 4 has the mannequin code):
  1. Canvas at the scene's generation size (ours: 816 x 1024). White background. File 13 suggests passing it at about 512 px on the long side to save reference tokens.
  2. One simple mannequin per character (circle head, bean torso, stick limbs), correct relative heights, drawn with 6-8 px black lines. Give each a single distinguishing cue that matches the prompt (long hair blob, cap, tiny creature shape).
  3. Horizon line and 2-3 big background boxes (door, tree, table).
  4. Prompt in the same left-to-right order as the layout, with the wording of file 13: "Image 1 is a rough layout: copy only the positions, sizes and poses from it, not its drawing style. Left: ...; centre: ...; right: ... Exactly three characters."
  5. Pass the layout first and the character sheets after it: `-r layout.png -r mina_sheet.png -r daichi_sheet.png`.
- Expected failure modes: the model traces the stick figures literally (use softer grey blobs instead of lines), or ignores the layout (first lower the count of other references). `--img-cfg-scale` is the image-guidance knob (default: same as `--cfg-scale`, 1.0 in our runs); the edit guide says any value other than 1 uses three predictions per step (positive, negative with image, negative without image), which at our cfg 1.0 should mean roughly triple the run time (inferred, not measured). Its effect on klein 4B and its behaviour in our pinned build (`master-1154-3d0df00`) are unverified: read `sd-cli --help` first. [source]
- Alternative that code makes reliable: generate each character alone (one model run each, klein's strong case), then composite them in code onto a code-drawn or model-drawn background, with a thin white halo around each figure so the contours do not fuse (full recipe: file 13 section 5). Characters drawn in separate runs cannot swap attributes; the cost is that they cannot overlap or touch naturally. [knowledge]
- With Gemini-class edit models, a labelled layout (coloured boxes with names) plus "remove all labels and boxes in the final image" can serve as a positioning aid (unverified by us); always check that no label text survives. [knowledge]

### 9. LLM-written SVG
Works well for: single props, icons, badges, simple animals from basic shapes, decorative frames, diagrams. Fails for: anatomy, hands, hair flow, consistent characters, anything needing more than about 60 well-placed paths.
Prompt skeleton (not yet tried on our pages):
```
Write one SVG. viewBox="0 0 1000 1000". Black strokes only, stroke-width 14,
stroke-linecap and stroke-linejoin round, fill white for every closed shape, no gradients,
no text, no filters. Max 25 elements. Every shape must be closed so a child can colour it;
no gap smaller than 30 units. Subject: <prop>. First list the parts with their bounding
boxes on the 1000-grid, then output the SVG, back-to-front order.
```
Then: render, look, and send back specific corrections ("the handle floats 40 units left of the cup; attach it at x=640"). Having the model plan bounding boxes first and view its own render is the same idea the research systems use (Chat2SVG builds a primitive template and then refines it; a 2026 "render-in-the-loop" paper reports gains from letting the generator see its partial canvas). [source]
Sanitise every generated SVG before use: strip `<script>`, `<foreignObject>`, external `href`/`xlink:href`, `<image>` and event attributes; keep only path, circle, ellipse, rect, line, polyline, polygon, g.

### 10. Research models for vector generation (status 2026-11-29)
| Project | What it does | Licence | Verdict for us |
|---|---|---|---|
| StarVector (1B, 8B) | Image-to-SVG as code generation | Apache-2.0 (repo and 1B weight card) | Its own README says it does not work on natural images or illustrations; icons, logotypes, diagrams and charts only. Not for anime pages. |
| OmniSVG 1.1 (4B, 8B) | Text-to-SVG and image-to-SVG, fine-tuned from Qwen2.5-VL | Apache-2.0 (repo and both weight cards); the MMSVG training set is CC BY-NC-SA 4.0 and the cards do not say what that means for commercial output | README reports 17 GB (4B; its model card says 16 GB) and 26 GB (8B) GPU memory. Not runnable here. |
| Chat2SVG | LLM template + diffusion-guided refinement | No licence file | No licence = no permission. Read the paper for ideas only. |
| SVGDreamer (follow-up paper: SVGDreamer++) | Text-to-SVG by score distillation through a differentiable rasteriser | MIT (uses diffvg, Apache-2.0, plus Stable Diffusion 2.1 base under its own licence) | Per-image GPU optimisation (run time not stated in the README: unverified), many overlapping paths. Not for colouring pages. |
| HiVG, LLM4SVG | Newer tokenisation / LLM approaches | MIT repos | Research code; HiVG links 3B weights, LLM4SVG's weights link is still pending in its README. Weight licences, hardware needs and line-art quality unverified. |
| SVGFusion | Text-to-SVG by diffusion in a vector latent space (paper) | MIT licence file, but the repo holds no code (README: release "coming soon"; last push 2024-12) | Nothing to run. |
| PyTorch-SVGRender | Toolbox of the optimisation-based methods (SVGDreamer, VectorFusion, DiffSketcher, LIVE, CLIPasso, CLIPDraw and others, built on diffvg) | MPL-2.0 | Reference only. |
| IconShop | Text-to-icon transformer | No licence file | Not usable. |
Practical conclusion: for vector output today, a strong general LLM writing SVG with a render-and-fix loop, or tracing a clean 1-bit raster (file 14), beats installing any of these on our hardware. Re-check yearly; search GitHub topics `text-to-svg` and `svg-generation`.

### 11. Procedural avatar generators (study the method, mind the art licence)
| Project | Code licence | Art licence | Note |
|---|---|---|---|
| DiceBear | MIT | Per style: 44 styles CC0 1.0 (for example Lorelei, Notionists, Open Peeps, Thumbs, Shapes), 14 styles CC BY 4.0 (for example Adventurer, Big Smile, Micah, Personas: credit required), 4 under the artist's own "free for personal and commercial use" terms (Avataaars, Bottts and their neutral variants), 1 MIT | Best model of a layered parts system: seed -> choose part per slot -> recolour -> stack. |
| boring-avatars | MIT | generated geometry | Abstract; good pattern ideas. |
| Multiavatar | custom "Multiavatar License v1.0" | same licence | Commercial use is allowed, but repackaging the avatar designs or using them as the product itself is forbidden. |
Do not ship these avatars as our characters: none is anime-styled, CC BY ones need credit lines, and a book of someone else's avatar art is not an original book. What to copy is the architecture: slots (head, eyes, brows, mouth, hair front, hair back, accessory), each with 5-10 hand-tuned variants, chosen by a seed, with compatibility rules (hats hide hair-front).

### 12. Honest limits of code drawing
- No gesture: code lines are mathematically smooth and evenly weighted, so figures look stiff; a model (or a human) gives rhythm and taper for free.
- Complexity explodes: a convincing hand is 40+ tuned curves per pose; clothing folds and hair flow are worse. Time spent quickly exceeds one 45-minute model run.
- No occlusion reasoning: overlaps must be hand-ordered and manually clipped.
- Style mismatch: perfect vector geometry beside slightly organic model line art is visible. Fix by using the same line weights, round caps, and optionally a 1-2 px seeded wobble on code lines.
- Where code is strictly better: exactness, repeatability, text, symmetry, tiling, zero model time, no third-party model or artwork licence to track (fonts excepted), instant iteration.

## Pitfalls
- **Lettering over busy geometry**: unreadable. Knock out a white banner first. [tested]
- **FreeType DLL load failure in Pillow under very long Windows paths**: `ImageFont.truetype` raises ImportError once the venv sits so deep that the module's full path reaches about 252 characters; the working directory does not matter. Put the venv in a shorter directory (untested) or use reportlab text. [tested]
- **Open regions**: a 1 px gap makes two areas one, and digital colourers' fill buckets leak. Count connected components before and after; a sudden drop means a gap opened. [tested]
- **Hairline strokes**: file 07 puts the print floor at 0.75 pt (0.26 mm, about 6 px at 600 DPI; marked unverified there) and our inner lines at 0.35-0.5 mm (8-12 px). Clamp code-drawn line widths to the inner-line weight or above.
- **Tram lines**: the cleaning step in `process.py` hollows any long stroke of about 1.4 mm or wider (1.2 mm = 28 px passes untouched), so a code-drawn border that goes through it comes out as two thin lines. Composite code layers after cleaning. [tested]
- **Too much black**: code layers must pass the gates of file 07: ink coverage 4-12%, flagged above 22% (`(img == 0).mean()`), and solid black (anything wider than 2 mm) under 0.6 in² per page. Our test page had only 10% ink yet scored 8.9 in² of solid black from its filled wedges, 2.4 mm border and fat lettering. [tested]
- **Evenly spaced "random" lines**: without jitter in angle, length and width, speed lines look like a ruler diagram.
- **Perfect symmetry**: mirrored faces look robotic; always add one asymmetric element.
- **SVG stroke scaling**: scaling a group scales stroke widths too; set widths after layout or use `vector-effect="non-scaling-stroke"` (not honoured by every renderer).
- **Renderer differences**: the same SVG renders differently in browsers, Cairo, Skia and svglib (clipping, text, filters). Stick to paths and basic shapes, convert text to paths, then check the actual PNG.
- **Supersampling a full page on 8 GB**: 4x of 5100 x 6600 is over 500 MB per channel; draw at 1x with anti-aliasing instead.
- **Layout traced literally**: stick-figure lines surviving into the final art means the reference was too strong or too line-like.
- **Assuming "MIT" covers the artwork**: check style/art licences separately (DiceBear is the standard example).
- **Unlicensed research repos**: no licence file means all rights reserved, however open the paper sounds.

## Sources
- https://github.com/cduck/drawsvg — SVG writing API, optional Cairo raster extras — MIT — checked 2026-11-29
- https://github.com/mozman/svgwrite — marked UNMAINTAINED by author, README says inactive — MIT (LICENSE.TXT read; GitHub detects none) — checked 2026-11-29
- https://github.com/pygobject/pycairo and https://pypi.org/pypi/pycairo/1.29.2/json — Cairo bindings, Windows wheels on PyPI — LGPL-2.1-only OR MPL-1.1 (COPYING file and PyPI metadata) — checked 2026-11-29
- https://github.com/skia-python/skia-python (moved from kyamagu/skia-python) and https://pypi.org/pypi/skia-python/144.1/json — Skia bindings, Windows wheels about 11 MB — BSD-3-Clause — checked 2026-11-29
- https://github.com/mathandy/svgpathtools — path analysis — MIT — checked 2026-11-29
- https://github.com/fonttools/fonttools — glyph outline extraction — MIT — checked 2026-11-29
- https://github.com/Kozea/CairoSVG and https://github.com/deeplook/svglib — SVG conversion — LGPL-3.0 — checked 2026-11-29
- https://github.com/visioncortex/vtracer — raster-to-SVG tracing — MIT — checked 2026-11-29
- https://github.com/tatarize/potrace — pure-Python Potrace port (PyPI name `potracer`) — GPL-2.0 (package metadata: GPLv2+) — checked 2026-11-29
- https://github.com/joanrod/star-vector and https://huggingface.co/starvector/starvector-1b-im2svg — image-to-SVG model, stated limits (icons/logotypes/diagrams/charts only) — Apache-2.0 — checked 2026-11-29
- https://github.com/OmniSVG/OmniSVG , https://huggingface.co/OmniSVG/OmniSVG1.1_4B , https://huggingface.co/OmniSVG/OmniSVG1.1_8B — tasks, Qwen2.5-VL bases, 16-17 GB / 26 GB GPU memory — Apache-2.0 code and weights; MMSVG dataset CC BY-NC-SA 4.0 — checked 2026-11-29
- https://github.com/kingnobro/Chat2SVG — template-then-refine method — no licence (not usable) — checked 2026-11-29
- https://github.com/kingnobro/IconShop — text-to-icon transformer — no licence (not usable) — checked 2026-11-29
- https://github.com/ximinng/SVGDreamer — score-distillation text-to-SVG on Stable Diffusion 2.1 base — MIT — checked 2026-11-29
- https://github.com/ximinng/HiVG , https://github.com/ximinng/LLM4SVG — newer LLM/tokenisation approaches — MIT — checked 2026-11-29
- https://github.com/ximinng/SVGFusion — licence and README only, no code released — MIT — checked 2026-11-29
- https://github.com/ximinng/PyTorch-SVGRender — toolbox of optimisation-based vector methods — MPL-2.0 — checked 2026-11-29
- https://github.com/BachiLi/diffvg — differentiable rasteriser used by the optimisation methods — Apache-2.0 — checked 2026-11-29
- https://arxiv.org/abs/2604.20730 — "Render-in-the-Loop" SVG generation with intermediate renders; the abstract claims gains over open-weight baselines on MMSVGBench (abstract only, no numbers checked) — checked 2026-11-29
- https://www.dicebear.com/licenses/ — per-style art licences (44 CC0, 14 CC BY 4.0, 4 artist terms, 1 MIT) — code MIT — checked 2026-11-29
- https://github.com/boringdesigners/boring-avatars — geometric avatar generator — MIT — checked 2026-11-29
- https://github.com/multiavatar/Multiavatar — avatar generator — custom Multiavatar License v1.0 (commercial use allowed, no repackaging of the designs) — checked 2026-11-29
- https://github.com/leejet/stable-diffusion.cpp (README, docs/guides/edit.md, docs/models/flux2.md, examples/common/common.cpp, current master) — `-r` reference images (repeatable), `--img-cfg-scale`, klein reference-latent handling, ControlNet for SD 1.5, SDXL and Z-Image only — MIT — checked 2026-11-29
- https://openfontlicense.org/ofl-faq/ — OFL fonts in printed books (1.1), embedding in documents (1.12), documents not covered by the licence (1.13) — checked 2026-11-29
- https://learn.microsoft.com/en-us/typography/fonts/font-faq — Windows-supplied fonts: print output and document embedding allowed, copying, converting or modifying the font files not allowed — checked 2026-11-29
- Own test 2026-11-29: OpenCV 5.1 + Pillow 13, 5100 x 6600 px page (sunburst, parametric face, border, lettering) in about 1 s, 102 KB 1-bit PNG, byte-identical on repeat runs; Pillow binary modules with a full path of 252 characters or longer fail to load; lettering-over-speed-lines readability failure; solid-black and ink-coverage measures (the `process.py` formula) for filled, hollow and stroked speed lines and for the border.
