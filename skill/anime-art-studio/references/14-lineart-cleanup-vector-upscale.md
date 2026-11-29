# Line-art cleanup, extraction, vectorising and upscaling
Tags: lineart, line extraction, sketch, cleanup, threshold, binarize, despeckle, hollow fills, gap closing, trapped ball, flood fill, segmentation, vector, svg, potrace, vtracer, upscale, real-esrgan, waifu2x, opencv, pillow, scikit-image, 1-bit, 600 dpi, licence
Read this when: a generated image is nearly right but has grey shading, colour, solid black fills, specks, broken or thin lines, or is too small, and you must turn it into a print-ready page without regenerating it.
Level: 6

## Rules (the short version)
1. Fix it in the prompt first, in pixels second: a regenerate with "pure black outlines on white, no shading, no solid black areas" beats any filter; use the recipes here only as a rescue or as the standard final pass. [tested]
2. Always work in this order: trim -> enlarge in greyscale -> light blur -> threshold -> despeckle -> (optional repairs) -> save 1-bit. Never enlarge after thresholding. [tested]
3. Our proven final pass: cubic resize to the art box, Gaussian blur sigma = 0.9 x (dpi/300), fixed threshold 150, remove black specks under 0.0004 sq in (144 px at 600 DPI, 36 px at 300 DPI). [tested]
4. For 1-bit line art an AI upscaler is not needed: cubic enlarge + blur + threshold already gives smooth edges. Spend AI upscaling on the colour cover only. [tested]
5. For the colour cover use the 4x anime ESRGAN model on the CI runner (`sd-cli -M upscale --upscale-model ...`), then downsample to the exact size with INTER_AREA. Wired into draw.yml and ci_draw.py, but no cover run had finished on 2026-11-29, so not yet tested. [source]
6. Colour or shaded picture to line art, only for pictures we generated or own: first choice is a reference-edit with the image model ("redraw as clean black line art"); second is a neural extractor (Anime2Sketch, AniLines, MangaLineExtraction: MIT repos; that MIT also covers their weights is an assumption (unverified)); last is the classical dilate-divide or XDoG recipe. [knowledge]
7. Neural extractors output grey, soft, thin lines: always follow them with rule 3, and usually thicken by 1-3 px at 300 DPI for young children. [knowledge]
8. Do not use the "sketch simplification" research models (bobbens/sketch_simplification: code and weights are non-commercial only) or APISR (GPL-3.0 file, but its README says "academic use only") for a book that is sold. [source]
9. Check the licence of every OpenModelDB upscaler one by one: many popular anime models (for example 4x-AnimeSharp, 4x-UltraSharp) are CC BY-NC-SA and cannot be used for a book that is sold. [source]
10. Hollow big black fills (hair, shoes, night sky) only when the core area is large (over about 0.02 sq in); keep pupils, eyebrows and small accents solid and look at every eye afterwards. Simple tool: `python scripts/lineart.py hollow`. [knowledge]
11. Small line gaps do not matter on paper (crayons do not leak). Close gaps only for digital jobs: flood-fill colouring, region counting, colour previews. [knowledge]
12. To split a page into colourable regions use a trapped-ball style segmentation (erode the white space, label, grow back), not a plain flood fill, which leaks through every gap. [source]
13. Keep interiors as 600 DPI 1-bit PNG. Vectorise only things that will be reused at many sizes (emblems, logo, title lettering, spot ornaments) or when a small source shows stair-steps. [knowledge]
14. If you vectorise, use vtracer (MIT, `pip install vtracer`) or potrace/potracer (GPL-2.0-or-later: fine as a separate tool, never copy or import its code into scripts we publish); trace from the clean 1-bit image at 300-600 DPI. [source]
15. Measure, do not guess: after every pass record ink coverage, speck count, tiny white islands and solid-black area (tools/process.py already writes pages/qc_auto.json). [tested]
16. Run heavy models (torch extractors, upscalers) on the GitHub Actions runner, not on the 8 GB laptop; keep the laptop for OpenCV/Pillow passes. [knowledge]

## Details

### 1. Decision table: what is wrong, what to run
| Symptom in the raw image | Fix | Section |
|---|---|---|
| Soft grey edges, slight JPEG noise | standard final pass | 2 |
| Light grey shading inside shapes | lower the threshold (110-130) or dilate-divide first; raising it turns the grey black | 2, 3 |
| Screentone dot patterns | MangaLineExtraction, or regenerate (a threshold keeps the black dots) | 3 |
| Full colour or cel-shaded picture | model edit -> neural extractor -> XDoG | 3 |
| Dust, dots, stray marks | connected-component despeckle | 4 |
| Pinholes inside thick lines | fill small white holes | 4 |
| Big solid black hair/clothes/sky | hollow into outline | 5 |
| Lines too thin for small children | dilate, or re-weight via skeleton | 6 |
| Broken contours and you need digital fills | endpoint gap closing, trapped-ball | 7 |
| Image under about 1500 px on the long side | enlarge in grey before threshold; AI upscale only for colour | 8 |
| Logo or emblem used at many sizes | vectorise | 9 |

Sizes to remember: art box 7.0 x 8.75 in = 4200 x 5250 px at 600 DPI (22 MP), 2100 x 2625 px at 300 DPI. 1 pt = 8.33 px at 600 DPI = 4.17 px at 300 DPI. Do slow repairs (skeleton, segmentation) at 300 DPI, then enlarge the grey result and re-threshold for 600.

### 2. Standard final pass (threshold) [tested, this is tools/process.py]
```python
import cv2, numpy as np
from PIL import Image
def final_pass(gray, dpi=600, thr=150, speck_in2=0.0004):
    g = cv2.GaussianBlur(gray, (0, 0), sigmaX=dpi / 300 * 0.9)   # rounds stair-steps
    black = g < thr
    n, lab, st, _ = cv2.connectedComponentsWithStats(black.astype(np.uint8), 8)
    small = np.where(st[:, cv2.CC_STAT_AREA] < speck_in2 * dpi * dpi)[0]
    black[np.isin(lab, small[small != 0])] = False
    return black                                                # True = ink
black = final_pass(gray)                                        # gray = page already enlarged to the art box
Image.fromarray(np.where(black, 0, 255).astype(np.uint8)).convert("1").save("p.png", dpi=(600, 600), optimize=True)
```
Choosing the threshold [knowledge]:
- Fixed 150 is right for model line art (ink near 0-40, paper near 240-255). Lower (110-130) thins lines and drops grey shading; higher (170-190) fattens lines and keeps faint ones.
- Otsu (`cv2.threshold(g, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)`) only when the picture is truly two-tone; with mid or dark grey shading it can pick a level above the shading and turn it black (synthetic check: shading at 128 went black, at 170-200 stayed white).
- Uneven paper or scans: Sauvola local threshold: `from skimage.filters import threshold_sauvola; black = g < threshold_sauvola(g, window_size=51, k=0.2)`.
- Faint line ends that break up: hysteresis keeps weak pixels only if attached to strong ones: `from skimage.filters import apply_hysteresis_threshold; black = apply_hysteresis_threshold(255 - g, 60, 120)`.
- Grey shading test before thresholding (from our QC): mid-tones 70-200 that survive a 5x5 opening covering more than 1 % of the page means "shaded: regenerate or pre-clean".

### 3. Colour or shaded image -> line art
Use these only on pictures we generated or own: pulling line art out of someone else's picture is copying, not original work.
Order of preference:
1. Model edit [knowledge]. Give the picture as reference to Gemini image or FLUX.2 klein edit and ask: `Redraw this exact picture as a children's colouring page: clean uniform black outlines on pure white, no colour, no grey, no shading, no hatching, no solid black areas, keep every character and pose unchanged.` Best for keeping eyes and hands readable; costs one generation.
2. Neural extractor (run on CI, CPU torch) [source for existence and licence; speed on our runner unmeasured]:

| Tool | Repo licence | Best for | Notes |
|---|---|---|---|
| Anime2Sketch | MIT | illustrations, any colour art | `python3 test.py --dataroot in --load_size 512 --output_dir out`; the input is squashed to a load_size square (default 512; use a multiple of 256, 1024 for print) and the result resized back to the source size; runs on CPU unless `--gpu_ids` is given; `--model improved` loads the extra "artifact-free" weight (`weights/improved.bin`) for dark or low-contrast images |
| AniLines | MIT | flat cel-style colour art | `python infer.py --dir_in in --dir_out out --mode detail --binarize -1 --device cpu`; `basic` = main structure, `detail` = also backgrounds; authors advise about 1080p input; `--binarize 0..1` thresholds the output; fp16 only matters on CUDA |
| MangaLineExtraction_PyTorch | MIT | screentoned black-and-white manga pages | `python model_torch.py in_dir out_dir` with `erika.pth` beside it (repo releases); removes tone patterns, keeps structure lines; uses CUDA when present, else CPU |
| informative-drawings | MIT | photos -> line drawing | README documents only the `anime_style` checkpoint (other style names unverified); stock `test.py` calls `.cuda()` (GPU or a code edit needed) and resizes to `--size 256` by default; lines are sketchier |
| sketchKeras | Apache-2.0 | historic | 2017 Keras code, hard to install today; skip |
| sketch_simplification | NON-COMMERCIAL | rough pencil -> clean | do not use for sold books |

   Weights of the first three sit on Google Drive or release pages: mirror what you use into the CI cache, pin a checksum, and re-read the licence text at that moment. None of the three READMEs states a separate weights licence, so "MIT covers the weights" is an assumption (unverified) for all of them.
3. Classical, no model [knowledge]:
```python
g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# a) dilate-divide: wipes flat colour and soft shading, keeps dark thin lines
bg = cv2.medianBlur(cv2.dilate(g, np.ones((7, 7), np.uint8)), 21)
lines = cv2.divide(g, bg, scale=255)             # white paper, dark lines
# b) XDoG: finds edges even where there is no drawn line (colour boundaries)
a = cv2.GaussianBlur(g.astype(np.float32) / 255, (0, 0), 1.0)
b = cv2.GaussianBlur(g.astype(np.float32) / 255, (0, 0), 1.6)
d = a - 0.98 * b
x = np.where(d >= 0.01, 1.0, 1.0 + np.tanh(40 * (d - 0.01)))
lines2 = (np.clip(x, 0, 1) * 255).astype(np.uint8)
```
   (a) works when the art already has dark outlines (cel anime). (b) invents lines at colour edges, useful for lineless art but noisy on gradients; blur or bilateral-filter the input first (`cv2.bilateralFilter(img, 9, 50, 9)`). Canny gives double, hairline edges and is a poor choice for colouring pages. Kernel sizes above assume about 1024 px input; scale them with the image.
After any of these, run section 2 and inspect at 100 % zoom: faces first.

### 4. Despeckle and pinholes [knowledge; speck removal tested]
```python
from skimage.morphology import remove_small_objects, remove_small_holes
# scikit-image >= 0.26: max_size (removes sizes <= the value); older releases: min_size= / area_threshold=
black = remove_small_objects(black, max_size=int(0.0004 * dpi * dpi), connectivity=2)   # dust
black = remove_small_holes(black, max_size=int(0.00005 * dpi * dpi))                    # pinholes in ink
```
- Guard the face: specks near eyes may be highlights, pupils, freckles or a mouth dot. Either skip components inside a face box or keep anything larger than about 0.0002 sq in there.
- Tiny white islands (under 0.005 sq in, our QC number) are un-colourable for a child. If a page has many (dense hatching, lace, chain mail), simplify by filling them black only when they sit inside a line cluster; otherwise regenerate with "large simple shapes".
- Do not use median blur as a despeckler on line art: a 5x5 median erases thin lines and rounds eye corners.

### 5. Hollowing solid black fills into outlines [knowledge; the snippet has run only on a synthetic test page]
Ready tool: `python scripts/lineart.py hollow in.png out.png --dpi 300` whitens the core of big fills and leaves a 6 px border (commit 70ac62a reports it tested). The variant below separates "how wide counts as a fill" (max_line_in) from the rim thickness, so outlines up to 0.06 in wide are left alone.
Idea: a fill is any black area that survives an opening with a disc wider than the thickest real line. Replace it by its own rim.
```python
def hollow(black, dpi=300, max_line_in=0.06, rim_in=0.02, min_fill_in2=0.02):   # rim 0.02 in = 6 px = 1.4 pt; a 0.012 in rim is only 0.72 pt
    b = black.astype(np.uint8)
    d = int(max_line_in * dpi) | 1                                  # disc wider than any outline
    fill = cv2.morphologyEx(b, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (d, d)))
    n, lab, st, _ = cv2.connectedComponentsWithStats(fill, 8)
    keep = np.where(st[:, cv2.CC_STAT_AREA] >= min_fill_in2 * dpi * dpi)[0]
    fill = np.isin(lab, keep[keep != 0]).astype(np.uint8)           # only big fills
    r = max(2, int(rim_in * dpi))
    rim = fill & ~cv2.erode(fill, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)))
    return ((b & ~fill) | rim).astype(bool)
```
- Detection number already used by our QC: distance transform of the ink deeper than 0.04 in (stroke wider than 0.08 in) marks a solid area; the page is flagged above 0.6 sq in total.
- Side effects: white highlight streaks inside black hair become closed white shapes with outlines (usually good); the rim is drawn also where the fill touched another black shape, so check for a stray line across the junction.
- Eyes: a close-up pupil wider than about 0.16 in is over the 0.02 sq in limit and gets hollowed too (blank eyes). For close-ups raise min_fill_in2 or mask the eye boxes, and look at every face afterwards.
- After hollowing, large hair becomes one empty shape: acceptable for colouring, but a prompt fix ("hair drawn as outline with a few strand lines, not filled") gives better strands.

### 6. Line weight: measure, thicken, normalise [knowledge]
```python
from skimage.morphology import skeletonize
dist = cv2.distanceTransform(black.astype(np.uint8), cv2.DIST_L2, 5)
sk = skeletonize(black)
width_px = 2 * np.median(dist[sk])                                  # typical stroke width
# thicken by t px each side:
k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * t + 1, 2 * t + 1)); thick = cv2.dilate(black.astype(np.uint8), k)
# uniform weight w px: redraw the skeleton
kw = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (w, w)); uniform = cv2.dilate(sk.astype(np.uint8), kw)
```
- Working targets for the printed page: take them from the age-band table in 07 (the row it marks as our books: outer 0.6-1.0 mm = 1.7-2.8 pt = 14-24 px at 600 DPI, inner 0.35-0.5 mm = 1.0-1.4 pt = 8-12 px). Floor 0.75 pt (about 6 px at 600 DPI), as in 07. All of these are rules of thumb (unverified): confirm on a proof print.
- Dilation closes small white gaps (eye highlights, between fingers). Check tiny-white-island count before and after; if it drops near faces, thicken less.
- Uniform re-weighting from the skeleton destroys tapered anime strokes and solid shapes; use it only for mechanical elements (frames, emblems). Prefer plain dilation for characters.
- Skeletonising 22 MP takes long and much RAM: do it at 300 DPI.

### 7. Gap closing and region segmentation [knowledge + source for trapped-ball]
When needed: digital flat colour (cover from line art, coloured preview page), counting colourable regions, finding regions too small to colour.
```python
# find open line ends at 300 DPI
sk = skeletonize(black).astype(np.uint8)
nb = cv2.filter2D(sk, -1, np.ones((3, 3), np.float32)) - sk          # neighbour count
ends = np.argwhere((sk == 1) & (nb == 1))                            # (y, x) endpoints
# join pairs closer than gap_px that belong to different strokes
from scipy.spatial import cKDTree
out = black.astype(np.uint8).copy()
for i, j in cKDTree(ends).query_pairs(r=gap_px):
    cv2.line(out, tuple(ends[i][::-1].tolist()), tuple(ends[j][::-1].tolist()), 1, thickness=line_px)
```
Set gap_px to the widest gap you want closed plus about 1.5 x the line width: skeleton ends sit back from each stroke end (synthetic strokes 6, 12, 18 px wide: end-to-end distance = gap + 6, 15, 25 px), so a flat 9 px closes nothing on normal outlines. Refine by rejecting pairs on the same short stroke (hair tips are endpoints too) and by joining an endpoint to the nearest ink along its own direction rather than only to another endpoint. Plain `cv2.MORPH_CLOSE` also closes gaps but glues neighbouring parallel lines together; keep its kernel at or below 3 px.

Trapped-ball style regions (leak-proof without editing the lines):
```python
from skimage.segmentation import watershed, expand_labels
free = (~black).astype(np.uint8)
r = int(0.015 * dpi)                                                 # ball radius: gaps narrower than 2r do not leak
core = cv2.erode(free, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)))
n, markers = cv2.connectedComponents(core, connectivity=4)
dist = cv2.distanceTransform(free, cv2.DIST_L2, 3)
seg = watershed(-dist, markers=markers, mask=free.astype(bool))      # grow regions back to the lines
seg = expand_labels(seg, distance=3 * r)                             # optional: paint under the lines too
```
The full algorithm repeats this with shrinking radii (for example 3 -> 2 -> 1 px at screen resolution) so small regions still get a label, then merges fragments; hepesu/LineFiller (MIT) is a readable reference implementation. Uses for us: `n - 1` is a colourable-region count; regions under 0.005 sq in are "too small"; a region that covers more than about 40 % of the page that is not background means a contour leaked.
Flat colouring from regions: fill each label with a palette colour on a layer under the line art (multiply the ink on top); never recolour the ink pixels themselves.

### 8. Upscaling
Line art (1-bit target) [tested]: enlarge the grey image with `cv2.INTER_CUBIC` (or Lanczos) straight to the final pixel size, then section 2. From a 1024-1536 px generation to 4200 x 5250 this gives clean edges. Downscale only with `cv2.INTER_AREA`.
Colour cover [source; in our CI but not yet tested]: 4x anime ESRGAN on the runner through stable-diffusion.cpp upscale mode (`sd-cli -M upscale --upscale-model RealESRGAN_x4plus_anime_6B.pth -i in.png -o out.png`, the form tools/ci_draw.py runs; draw.yml fetches the weights from the Real-ESRGAN v0.2.2.4 release), then tools/build_cover.py downsamples to 300 DPI with INTER_AREA. On 2026-11-29 the cover run was still queued and no cover art file existed in the repo, so neither this path nor the fallback has run on a real cover. Fallback without a model (also in build_cover.py): cubic enlarge + `cv2.bilateralFilter(col, 9, 40, 9)`, then re-ink dark lines from a blurred grey mask (`ink = clip((95 - g) / 35, 0, 1)`) in a near-black colour.

| Upscaler | Licence | Commercial use | Notes |
|---|---|---|---|
| Real-ESRGAN (RealESRGAN_x4plus_anime_6B, realesr-animevideov3) | BSD-3-Clause (repo) | yes | 6-block anime model is small, sharp, flattens texture; `--outscale` and tile options exist in the Python script; tiles can show seams |
| realesrgan-ncnn-vulkan | MIT | yes | portable exe, needs a Vulkan GPU: not for our CPU runners |
| waifu2x (nagadomi/waifu2x, nunif, waifu2x-ncnn-vulkan) | MIT | yes | gentler, keeps soft shading; noise level 0-3 (ncnn port: -1 = off), power-of-two scales; the ncnn port has a CPU switch (`-g -1`); good second choice for painterly covers |
| Anime4K | MIT | yes | real-time video shaders; not for print stills |
| APISR | GPL-3.0 file, but the README disclaimer says "academic use only" | no: keep it out of sold books | restores degraded, compressed anime frames; 2x and 4x weights on its release page |
| OpenModelDB community models | per model | check each card | 4x-AnimeSharp, 4x-AnimeSharp-lite, 2x-AnimeSharpV3/V4, 4x-UltraSharp and 4x-UltraSharpV2 are all CC BY-NC-SA 4.0 = not for sold books; prefer models marked CC0, CC-BY, MIT, Apache |

Upscaler pitfalls: they hallucinate detail in eyes and fingers (compare with the source at 100 %), sharpen JPEG blocks into lines, and turn smooth gradients into bands. Do not run an AI upscaler on an already 1-bit image: it is trained on anti-aliased art and gives wobbly edges; if you only have 1-bit, blur it (sigma 1-1.5) and treat it as grey.

### 9. Vector output: when and how
Worth it: emblems, the publisher logo, title lettering, borders and corner ornaments reused at different sizes; a small source (under about 1000 px) whose curves show steps after thresholding; when you want to edit curves by hand in a vector editor. Not worth it: ordinary interior pages (a 600 DPI 1-bit PNG prints identically, embeds small in the PDF, and keeps every tiny eye detail; a trace rounds corners, drops small specks you wanted, and can produce thousands of paths that slow the PDF).

| Tracer | Licence | Use |
|---|---|---|
| vtracer | MIT | Rust CLI and `pip install vtracer`; black-and-white and colour; fast, linear pipeline. Two generations with different flags: stable 0.6.x `vtracer --input in.png --output out.svg --preset bw --filter_speckle 4`; 1.0 alpha (GitHub release 1.0.0-alpha.4, what the current README describes) `vtracer in.png out.svg --preset bw --filter-speckle 4 --simplify 1.5` |
| potrace (C), potracer (pure Python port, `pip install potracer`) | GPL-2.0-or-later | smoothest curves for pure black-and-white; `potrace -s -t 4 -a 1.0 -O 0.2 in.pbm -o out.svg` (`-t` speck size, `-a` corner smoothness, 0 = polygons); reads PBM/PGM/PPM/BMP, not PNG; the Python port is far slower (its README says about 500x); use as a separate tool only |
| autotrace | GPL-2.0-or-later (library LGPL-2.1-or-later) | the one with centre-line tracing (`autotrace in.png -centerline -output-file out.svg`: strokes instead of outlines); useful for plotter-style single lines, rarely for us |
| Inkscape Trace Bitmap | GPL | manual, interactive; uses potrace inside |
| DiffVG | Apache-2.0 | differentiable rasteriser for optimisation research (fit curves by gradient descent); needs compiling, slow on CPU: not a production tracer for this project |

```python
import vtracer   # pip install vtracer  (MIT; installs stable 0.6.15, whose PyPI page documents this call)
vtracer.convert_image_to_svg_py("emblem_1bit.png", "emblem.svg", colormode="binary", mode="spline",
    filter_speckle=4, corner_threshold=60, length_threshold=4.0, splice_threshold=45, path_precision=2)
# 1.0 alpha (pip install vtracer==1.0.0a4) has a new API instead: vtracer.Config.bw().convert_file("emblem_1bit.png", "emblem.svg")
```
Tips: trace from a clean 1-bit image at 300-600 DPI (tracing a 512 px image just smooths the blur); raise filter_speckle to drop dust, lower corner_threshold to keep sharp corners (hair tips); count paths in the SVG and compare a rasterised copy with the source (XOR pixel difference under about 1 % of ink). To place an SVG in a reportlab PDF use svglib (`svg2rlg` then `renderPDF.draw`; LGPL-3.0-or-later: check before bundling) or rasterise it at 600 DPI and embed as PNG, which is simpler and safer.
Using a GPL program to produce an SVG does not put the SVG under GPL; copying GPL source into our repository would make that code GPL.

### 10. Memory and speed on the 8 GB laptop [knowledge]
- 22 MP uint8 = 22 MB; a float32 distance transform = 88 MB; float64 = 176 MB. Use float32, delete intermediates, process one page at a time.
- `connectedComponentsWithStats` on 22 MP is fine; `np.isin(lab, ids)` with thousands of ids is the slow part: build a boolean lookup table instead (`lut = np.zeros(n, bool); lut[ids] = True; mask = lut[lab]`).
- skimage `skeletonize`, `watershed` and scipy KD-tree steps: run at 300 DPI (5.5 MP).

## Pitfalls
- Thresholding before enlarging: gives stair-stepped edges that no later step fully repairs. Sign: visible 2-4 px steps on curves at 600 DPI.
- Threshold too high on shaded art: grey shading turns into black blotches; ink coverage jumps above about 22 %.
- Threshold too low: thin lines (eyelashes, mouth) break into dashes; speck count rises sharply.
- Despeckle too aggressive: pupils' highlights, nostril dots, freckles, small stars and text dots vanish. Compare component counts inside the face before and after.
- Extractor on already clean line art: no gain; expect softer, greyer lines, and edge filters such as XDoG can double thick lines (unverified for the neural tools). Use extractors only on colour or shaded sources.
- Extractor at 512 px (Anime2Sketch default) then enlarged 8x: mushy faces. Feed 1024 px or more.
- Hollowing with too small a disc: thick outlines are treated as fills and become double lines ("tram lines"). Keep max_line_in above the thickest real outline. `lineart.py hollow` has the same trap: with its default 6 px border a long outline about 12 px wide (2.9 pt at 300 DPI) or more is split in two, so set `--border-px` above half the thickest outline (synthetic check).
- Closing gaps with a big morphological kernel: fingers fuse, eyes fill in.
- Flood fill leaking through a 1 px gap: one colour floods the background; detect by region area.
- AI upscaler tiling seams and invented eye detail on covers; always view at 100 %.
- Non-commercial model slipping in through a "best anime upscaler" list or a ComfyUI/chaiNNer preset: read the model card licence every time, and the README too (APISR has a GPL-3.0 LICENSE file but a README disclaimer of academic use only).
- Vector trace of a full page: thousands of nodes, slow PDF, rounded eye corners, no visible gain over 600 DPI 1-bit.
- Saving a 1-bit page as JPEG or as 8-bit grey with anti-aliasing: grey fringes print as halftone dots. Save PNG mode "1" with dpi metadata.

## Sources
- tools/process.py, tools/build_cover.py, tools/ci_draw.py, .github/workflows/draw.yml and skill scripts/lineart.py in this repository — the tested final pass and QC numbers; the cover upscale command, model file and fallback (code only, no finished cover run); the hollow tool — checked 2026-11-29
- https://github.com/Mukosame/Anime2Sketch (README, test.py, data.py, model.py) — sketch extractor for illustrations, CPU by default, load_size 512 squashed to a square, `--model improved` artifact-free weight — MIT (repo; weights licence not stated separately) — checked 2026-11-29
- https://github.com/zhenglinpan/AniLines-Anime-Lineart-Extractor (README, infer.py) — basic/detail modes, binarize option, 1080p advice, comparison with other extractors — MIT (repo; weights licence not stated separately) — checked 2026-11-29
- https://github.com/ljsabc/MangaLineExtraction_PyTorch (README, model_torch.py) — structural line extraction from screentoned manga, erika.pth in releases, CPU fallback — MIT (repo; weights licence not stated separately) — checked 2026-11-29
- https://github.com/carolineec/informative-drawings (README, test.py) — photo to line drawing, anime_style pretrained model, `.cuda()` calls and `--size 256` default — MIT — checked 2026-11-29
- https://github.com/lllyasviel/sketchKeras — early U-Net sketch extractor — Apache-2.0 — checked 2026-11-29
- https://github.com/bobbens/sketch_simplification — rough sketch cleanup models; README states code and models are for non-commercial use only — NOT commercial — checked 2026-11-29
- https://github.com/hepesu/LineFiller (README, inference.py) — trapped-ball passes with radius 3, 2, 1, then flood fill and a merge step — MIT — checked 2026-11-29
- https://github.com/xinntao/Real-ESRGAN — anime 6B model, animevideov3, tile and outscale options — BSD-3-Clause — checked 2026-11-29
- https://github.com/xinntao/Real-ESRGAN-ncnn-vulkan — portable Vulkan build and model names — MIT (LICENSE file and README badge; the GitHub licence field shows no SPDX id) — checked 2026-11-29
- https://github.com/leejet/stable-diffusion.cpp (docs/models/esrgan.md) — standalone `sd-cli -M upscale --upscale-model FILE -i INPUT` — MIT — checked 2026-11-29
- https://github.com/nagadomi/waifu2x , https://github.com/nagadomi/nunif , https://github.com/nihui/waifu2x-ncnn-vulkan — waifu2x original, current PyTorch version, ncnn port (noise -1..3, scale 1-32, `-g -1` = CPU) — MIT — checked 2026-11-29
- https://github.com/Kiteretsu77/APISR — anime super-resolution for degraded sources — GPL-3.0 licence file, README disclaimer "released for academic use only": NOT commercial — checked 2026-11-29
- https://github.com/bloc97/Anime4K — real-time anime video upscaling shaders — MIT — checked 2026-11-29
- https://github.com/OpenModelDB/open-model-database — per-model licence field; data/models/4x-AnimeSharp.json, 4x-AnimeSharp-lite.json, 2x-AnimeSharpV3.json, 2x-AnimeSharpV4.json, 4x-UltraSharp.json and 4x-UltraSharpV2.json all list CC-BY-NC-SA-4.0 — database GPL-3.0, models vary — checked 2026-11-29
- https://github.com/visioncortex/vtracer (README on master and at tag 0.6.15, crates/vtracer-py) and https://pypi.org/project/vtracer/ — raster to SVG; 0.6.x flags and `convert_image_to_svg_py` signature; 1.0 alpha positional CLI, `--simplify`, `Config` API; linear pipeline versus potrace — MIT — checked 2026-11-29
- https://github.com/tatarize/potrace — pure Python potrace port (`pip install potracer`), turdsize/alphamax parameters, about 500x slower than C — GPL-2.0-or-later — checked 2026-11-29
- https://potrace.sourceforge.net/potrace.1.html — potrace `-s`, `-t`, `-a`, `-O`, `-o` flags and PNM/BMP input — GPL-2.0-or-later (a paid non-GPL edition exists) — checked 2026-11-29
- https://github.com/autotrace/autotrace — tracer with `-centerline` mode — program GPL-2.0-or-later, library LGPL-2.1-or-later — checked 2026-11-29
- https://github.com/BachiLi/diffvg — differentiable vector rasteriser — Apache-2.0 — checked 2026-11-29
- https://pypi.org/project/svglib/ — SVG to reportlab drawing — LGPL-3.0-or-later — checked 2026-11-29
- https://scikit-image.org/docs/stable/api/skimage.morphology.html — `max_size` replaces `min_size` / `area_threshold` from 0.26 — BSD-3-Clause — checked 2026-11-29
- Not verified today: exact speed of the extractors and upscalers on a 4-core CPU runner; that the MIT repo licences also cover the extractor weights; informative-drawings style names other than anime_style; line-weight targets per age and the 0.75 pt floor; the cover upscale on a real cover (run still queued); behaviour of neural extractors on clean line art. The snippets of sections 2-7 and 10 ran without error on a synthetic page on 2026-11-29 (OpenCV 5.1, scikit-image 0.26, NumPy 2.5); hollowing, gap-closing and trapped-ball code has not yet been run on our pages.
