# Controlling Layout and Fixing Errors (ControlNet, pose, regions, inpainting, outpainting)
Tags: controlnet, t2i-adapter, lineart, lineart_anime, scribble, openpose, depth, canny, flux tools, flux2 klein, reference editing, qwen controlnet union, z-image controlnet, regional prompting, attention couple, gligen, bounding box, layout, stick figure, code-drawn sketch, img2img, strength, inpainting, hands, faces, extra people, outpainting, page ratio, stable-diffusion.cpp, dgl, cpu, composite
Read this when: a page has the wrong number of people, swapped roles, a bad hand/face, or the wrong shape, and you must decide whether to re-prompt, give the model a layout picture, composite in code, or repair a region.
Level: 6

## Rules (the short version)
1. Fix in this order, cheapest first: (a) erase/patch in code, (b) crop-and-edit one region, (c) re-draw with a layout picture, (d) composite separately drawn characters, (e) spend a Gemini slot. Never re-roll a 45-minute seed blindly. [knowledge]
2. For 3+ characters do NOT ask klein 4B for the whole scene in one prompt; draw 1-2 characters per image and assemble in code, or send that scene to Gemini. [tested: scenes 3, 8, 9, 10, 12 failed with duplicates, attribute leakage, role swaps]
3. A layout picture drawn by CODE (mannequins, boxes, a horizon line) is the cheapest control signal we own: it costs 0 model time and is fully original. [knowledge]
4. FLUX.2 (incl. klein) has no ControlNet input; structure is given as a numbered reference image plus a sentence saying what to copy from it. Matching is semantic, not pixel-exact. [source: BFL docs]
5. Always name the role of every reference: "image 1 = pose and positions only, image 2 = the girl, image 3 = the boy". Un-numbered references get mixed. [source: BFL docs] [tested: role notes already used in ci_draw.py]
6. True ControlNet in stable-diffusion.cpp exists for SD 1.5, SDXL and Z-Image only (via DGL scripts in current master). There is none for FLUX.1/FLUX.2/Qwen there. [source: sd.cpp README + docs/dgl, checked 2026-11-29]
7. The only fully Apache-2.0 "real ControlNet on CPU" stack today is Z-Image-Turbo + Z-Image-Turbo-Fun-Controlnet-Union 2.1 (pose, canny, HED, depth, MLSD, scribble, gray, inpaint). Untested by us; plan a trial before relying on it. [source]
8. Regional prompting / attention couple work only on SD1.5/SDXL UNets in ComfyUI/Forge-type UIs (GPU world). Not in sd.cpp, not on FLUX. Our substitute is composite-in-code. [source + knowledge]
9. Control strength: start 0.8 for pose/scribble, 0.5-0.7 for lineart you want re-interpreted, 1.0 only when the control IS the final drawing. End control at ~60-80% of the steps to let the model clean lines. [knowledge; Qwen union card says 0.8-1.0, Z-Image Fun card says 0.65-1.0]
10. img2img strength is quantised by step count: retained steps = floor(steps x strength). With 4-step klein only 0.25 / 0.5 / 0.75 / 1.0 are distinct. [source: sd.cpp inpainting DGL script]
11. Inpaint small things big: crop the bad region with 25-40% padding, upscale the crop to 512-768 px, fix it, shrink, paste back with a feathered mask, then re-binarise the whole page. [knowledge]
12. For black-and-white pages, removing an extra person is usually a CODE job: paint the region white, redraw a few background lines if needed. No model required. [knowledge]
13. Generate at the page ratio from the start (8.5x11 -> 832x1072, both divisible by 16). Outpaint only covers; for interior pages pad with white in code. [knowledge]
14. FLUX.1 Fill / Canny / Depth / Kontext [dev] and FLUX.2 klein 9B / FLUX.2 dev are under non-commercial licences: do not put them in the book pipeline. klein 4B is Apache-2.0. [source]
15. After every fix, re-run the same QC as a fresh page: count heads, hands (5 fingers), check each character against its sheet, check no grey pixels after 1-bit conversion. [tested: QC log habit] 

## Details

### 1. Decision table: which tool for which problem
| Problem | First choice (free, CPU) | Second choice | Avoid |
|---|---|---|---|
| Extra person at the edge / background | Code: white-out polygon, re-binarise | Crop-and-edit: "remove the person, continue the background" | Full re-roll |
| Duplicate of a main character | Re-draw with layout picture + "exactly two children, no one else" | Composite recipe (section 5) | Adding more negative words (klein at cfg 1.0 ignores negatives) |
| Attributes leaked (A has B's hair) | Composite recipe: one character per generation | Gemini with both sheets | Longer prompt |
| Roles swapped (who holds what) | Layout picture with labels by position: "the child on the LEFT holds the kite" | Mirror image in code (`cv2.flip`) if only left/right is wrong and there is no text | - |
| Bad hand | Crop-and-edit at 512-768 px | Hide it: redraw prompt with hand behind back / holding object / in pocket | Whole-page img2img |
| Off-model face | Crop-and-edit with the character sheet as 2nd reference | Paste the head from an approved drawing and edit the seam | - |
| Wrong pose | Layout picture (mannequin) as image 1 | SD1.5/Z-Image pose ControlNet draft, then use the draft as klein reference | - |
| Wrong aspect ratio | Pad with white in code (pages); pad + edit "extend the scene" (cover) | Re-generate at 832x1072 | Stretching |
| Lines messy / grey | Post-process (threshold, despeckle) | Low-strength img2img 0.25-0.5 "clean black line art" | - |

### 2. What each control type is and what picture it expects
| Control | Expects | Good for | Draw it by code? |
|---|---|---|---|
| scribble | thick white strokes on black (ControlNet 1.1 convention; invert our black-on-white sketches) | loose layout, mannequins, big shapes | Yes, easiest |
| lineart / lineart_anime | thin white lines on black, close to final line art | re-inking a sketch, restyling an approved page | Yes if the sketch is good; otherwise derive from an image |
| canny | 1 px white edges on black | keeping an exact silhouette | Yes (`cv2.Canny`, sd.cpp `image::canny`) |
| softedge / HED | soft grey edges | forgiving version of canny | From an image only |
| openpose | coloured skeleton on black, fixed keypoint colours | body pose without fixing clothing shape | Possible, but the colour/keypoint table must match the trained format exactly; copy it from the preprocessor source, do not guess |
| depth | grey map, near = white | staging: who is in front, room perspective | Yes for simple scenes (gradient floor + grey blobs) |
| inpaint | image + mask (white = repaint) | repairs | Mask yes |
[knowledge; verify conventions per model card before a long CPU run]

Why scribble/lineart beat openpose for us: chibi and kid proportions (3-5 heads tall) are far from the adult bodies pose models were trained on, and a code-drawn mannequin already carries the proportions we want. [knowledge]

### 3. Model/tool matrix with licences
| Stack | Control available | Runs in sd.cpp on CPU? | Licence / commercial |
|---|---|---|---|
| FLUX.2 klein 4B (our main) | reference images (multi-ref editing), no ControlNet | Yes (`-r img` repeated; DGL `ref_latents`) | Apache-2.0, commercial OK |
| FLUX.2 klein 9B, FLUX.2 dev; community pose/depth "refcontrol" LoRAs for 9B | better adherence, pose LoRAs | Supported, but too heavy for free CPU runners | FLUX non-commercial licence: NOT for our books |
| FLUX.1 tools: Fill, Canny, Depth [dev]; Kontext [dev] | inpaint/outpaint, edge, depth, instruction edit | Kontext yes; Fill/Canny/Depth not documented in current docs | FLUX.1 [dev] non-commercial licence: NOT for the pipeline (outputs clause exists but running it commercially needs a paid licence; do not rely on it) |
| Z-Image-Turbo + Fun-Controlnet-Union 2.1 | pose, canny, HED, depth, MLSD, scribble (2601+), gray (2602+), inpaint; separate Tile model | Yes via DGL (`controlnet::load family="z_image"`); needs the 2.1 checkpoint layout | Both Apache-2.0 |
| Qwen-Image + InstantX ControlNet-Union | canny, soft edge, depth, pose; scale 0.8-1.0 | Qwen-Image yes; this ControlNet not listed in sd.cpp docs | Apache-2.0; 20B model, too slow for free runners |
| Qwen-Image-Edit 2509 | keypoint/depth/edge/sketch maps as ordinary input images, 1-3 images best | Yes (edit model) | Apache-2.0; heavy (20B) |
| SD 1.5 + ControlNet 1.1 (lineart_anime, scribble, openpose, depth, inpaint) | everything, mature | Yes via DGL (`family="sd1"`), fastest on CPU (512 px) | CreativeML OpenRAIL-M (model and ControlNet 1.1): commercial use allowed with use restrictions; check the specific anime checkpoint's own licence |
| SDXL + ControlNet (union/ProMax: 12 controls + tile/inpaint/outpaint) | everything incl. anime lineart, multi-condition | Yes via DGL (`family="sdxl"`, shown in the IP-Adapter+ControlNet example) | SDXL base OpenRAIL++-M; union ControlNet Apache-2.0; anime SDXL fine-tunes vary (some add no-commercial or share-alike clauses): read each card |
| T2I-Adapter (SDXL sketch/lineart/openpose/depth) | lighter than ControlNet (runs once, not every step) | Not supported in sd.cpp docs | Apache-2.0 (per model cards; unverified today) |
| GLIGEN (boxes + phrases) | bounding-box layout | No; SD 1.x only, ComfyUI/diffusers | OpenRAIL-M weights (unverified today) |
| Regional Prompter / Attention Couple nodes | per-region prompts | No; SD1.5/SDXL UNets only | extension licences are GPL/AGPL-type (tools only, outputs unaffected); unverified today |
| Gemini image (via Figma) | sketch/pose/reference images in the prompt, mask-free edits | cloud, ~10/day | per provider terms |

Rough CPU cost on a 4-core runner (estimates, not measured by us except klein): klein 4B 816x1024 4 steps = 35-60 min [tested]; each extra reference image adds its tokens to every step, so time grows with reference pixels; SD1.5 512x704 20 steps with one ControlNet = minutes, not tens of minutes; SDXL 832x1216 25 steps = likely 30-60+ min; Z-Image-Turbo 8 steps with control = unknown, expect klein-class or slower.

### 4. Code-drawn layout picture (the "stick figure" control)
Draw on the exact output canvas. Thick strokes (about 1% of the long side), no detail, one mannequin per character, a ground line, big prop shapes. Keep heads as circles with a cross for facing direction; kid proportions 4-5 heads tall, chibi 2.5-3.
```python
from PIL import Image, ImageDraw
W, H, S = 832, 1072, 10                       # canvas, stroke
im = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(im)
def kid(cx, foot_y, height, lean=0, arm=("down","down"), facing=0):
    hd = height / 4.5                         # head diameter, 4.5 heads tall
    top = foot_y - height; neck = top + hd; hip = top + hd * 2.7
    d.ellipse([cx-hd/2+lean, top, cx+hd/2+lean, neck], outline="black", width=S)
    d.line([cx+lean+facing*hd*0.2, top+hd*0.2, cx+lean+facing*hd*0.2, neck-hd*0.2], fill="black", width=S//2)  # facing mark
    d.line([cx+lean, neck, cx, hip], fill="black", width=S)                    # spine
    for side, a in zip((-1, 1), arm):
        sh = (cx+lean*0.8+side*hd*0.45, neck+hd*0.25)
        hand = {"down": (sh[0]+side*hd*0.2, hip+hd*0.2), "up": (sh[0]+side*hd*0.6, top-hd*0.3),
                "out": (sh[0]+side*hd*1.3, neck+hd*0.4)}[a]
        d.line([sh, hand], fill="black", width=S)
        d.line([(cx, hip), (cx+side*hd*0.35, foot_y)], fill="black", width=S)  # leg
d.line([0, 930, W, 930], fill="black", width=S//2)                             # ground
kid(260, 930, 520, arm=("up", "down"), facing=1)     # left child waves, looks right
kid(580, 930, 470, arm=("down", "out"), facing=-1)   # right child points, looks left
im.save("layout.png")                                 # for klein/Gemini reference
Image.eval(im.convert("L"), lambda v: 255 - v).save("layout_scribble.png")  # white-on-black for scribble ControlNets
```
Rules for the layout picture: characters must not overlap unless they really touch; leave 6-8% margin for the trim; make height differences obvious (model reads relative size as age); put the tallest/most important figure on a rule-of-thirds line; pass it at 512 px on the long side when used as a klein reference to save tokens (it carries structure, not detail). [knowledge]

Prompt wording when the layout is a reference (FLUX.2 / Gemini / Qwen-Edit):
```
Image 1 is a rough stick-figure layout: copy ONLY the positions, sizes and poses from it, not its drawing style.
Image 2 is Mina (left figure). Image 3 is Daichi (right figure).
Draw exactly two children and nobody else. The child on the left raises her right arm and waves;
the child on the right points at the kite. Clean black-and-white line art, uniform outlines, white background, no shading.
```
Be explicit about what to match ("arm position, stance, head tilt") instead of "use the pose". Separate reference images work better than one collage, but a collage is acceptable for pure layout. FLUX.2 accepts up to 8 references in the hosted models; klein 4B's practical limit on our runner is time, keep to 2-3. [source: BFL docs; klein 4B behaviour with stick figures untested by us]

### 5. Composite-in-code recipe for multi-character scenes (our replacement for regional prompting)
1. Plan the page in the layout picture (section 4). Note each figure's bounding box.
2. Generate the background alone (no people: "empty playground, nobody").
3. Generate each character (or a touching pair) alone on plain white, full body, in the planned pose, with its sheet as reference. klein is reliable at 1-2 figures. [tested]
4. Binarise each character; build its silhouette mask: flood-fill the white from the image border, invert, close holes (`cv2.morphologyEx` close 5x5), dilate 2-3 px so the outline keeps a thin white halo.
5. Scale to the bounding-box height, paste back-to-front (far figures first); where a mask lands, white-out the background, then paste the lines. Feet on the ground line.
6. Optional unify pass: give the composite to klein as the only reference at low change: "redraw this picture as one clean line-art page, keep every figure exactly where it is, same number of people, connect feet to the ground, even line weight". Check counts again afterwards; if the pass adds anyone, keep the raw composite.
7. Normal 1-bit 600 DPI post-process.
Cost: N+1 short single-subject generations can run as parallel Actions jobs, so wall-clock stays near one image. Line weights match if every part is generated at the same pixels-per-head; plan sizes so no part is scaled by more than about 1.5x. [knowledge]

Why regional prompting cannot be copied here: attention couple replaces cross-attention in a UNet per mask region; klein is a DiT with joint attention and sd.cpp exposes no region conditioning (its `regions::` functions only crop and paste pixels). [source: sd.cpp docs/dgl.md "Regions and masks"]

If a GPU/ComfyUI path ever becomes available (SDXL anime checkpoint): base prompt = shared scene + count ("2girls 1boy" style count tags), one region per character with only that character's attributes, regions as vertical bands overlapping 5-10%, plus an openpose or scribble ControlNet from the same layout picture; common attributes (style, line quality) go in the base prompt only. [knowledge]

### 6. Repairing a region (inpainting without an inpainting model)
Crop-and-edit with klein 4B (works with today's pipeline):
```python
import cv2, numpy as np
page = cv2.imread("scene_08.png"); x, y, w, h = 512, 300, 160, 170      # bad hand box
p = int(max(w, h) * 0.35); x0, y0 = max(x-p, 0), max(y-p, 0); x1, y1 = min(x+w+p, page.shape[1]), min(y+h+p, page.shape[0])
crop = page[y0:y1, x0:x1]; s = 640 / max(crop.shape[:2])
big = cv2.resize(crop, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC)
big = cv2.copyMakeBorder(big, 0, (-big.shape[0]) % 16, 0, (-big.shape[1]) % 16, cv2.BORDER_CONSTANT, value=(255,255,255))
cv2.imwrite("fix_in.png", big)
# sd-cli ... -r fix_in.png -W <big width> -H <big height> -p "<edit prompt>" -o fix_out.png
fixed = cv2.resize(cv2.imread("fix_out.png")[:int(crop.shape[0]*s), :int(crop.shape[1]*s)], (x1-x0, y1-y0), interpolation=cv2.INTER_AREA)
m = np.zeros(crop.shape[:2], np.float32); cv2.rectangle(m, (x-x0, y-y0), (x-x0+w, y-y0+h), 1, -1)
m = cv2.GaussianBlur(m, (0, 0), p / 4)[..., None]                       # feathered seam
page[y0:y1, x0:x1] = (fixed * m + crop * (1 - m)).astype(np.uint8); cv2.imwrite("scene_08_fixed.png", page)
```
Edit prompts that work as instructions (one change only, then say what stays):
- Hand: "Fix the hand: one open hand with a thumb and four fingers, simple rounded fingers. Keep the sleeve, arm and all other lines exactly the same. Black line art on white."
- Face: "Redraw the face to match image 2: same eyes, same fringe, small smile. Keep head size, hair outline and body unchanged."
- Extra person: "Remove the small person in the background and continue the fence and sky behind. Change nothing else."
After pasting, threshold again: the blend creates grey pixels along the seam. Check that line thickness in the patch matches (measure with a distance transform; rescale the crop size next time if the patch is thinner). [knowledge; small crops of 512-640 px cost roughly a quarter to a third of a full page on CPU, estimate]

Mask-based inpainting in sd.cpp (current master, DGL): `sample(..., base = clean_latent, denoise_mask = mask)` blends the untouched latent back each step; the documented example is SD 1.5 with an inpainting checkpoint (9-channel `concat` input), strength 0.8, 20 steps, cfg 7, mask thresholded at 128 and grown with a 3x3 max-pool. The `denoise_mask` mechanism is sampler-level, so in principle it applies to other models, but only the SD 1.5 script is documented: treat klein + `denoise_mask` as an experiment. [source for SD1.5; klein unverified]

Automatic face/hand detail pass: sd.cpp has an ADetailer-style DGL workflow (YOLOv8 detection boxes -> masks -> cropped inpaint -> paste). It needs a detector checkpoint converted from a `.pt` file with a Python script that requires `ultralytics` + `torch`; `.pt` is pickle (only from trusted sources) and Ultralytics models/code are AGPL-3.0. For a 25-page book, pick boxes by hand or by the agent looking at the page instead. [source + knowledge]

### 7. img2img refinement
| Strength | Use |
|---|---|
| 0.2-0.35 | clean noise, even out line weight; composition frozen |
| 0.4-0.55 | restyle to our line style, repair small anatomy; layout kept |
| 0.6-0.75 | turn a code sketch or rough composite into a drawing |
| 0.8+ | almost a new image; only colours/blobs survive |
[knowledge] With few-step distilled models the table collapses to the step grid (rule 10); use the base (non-distilled) model or more steps if you need fine control. For klein, "reference edit with a strict keep-everything prompt" is usually a better refinement tool than latent img2img because it preserves lines semantically. [knowledge, partly tested through reference mode]
Two-model trick: get layout from the fast controllable model (SD1.5 + scribble ControlNet at 512x704, a few CPU minutes), then pass that draft to klein as "image 1 = composition" and the sheets as images 2-3. The SD1.5 draft's style and faces do not matter, only its staging. [knowledge]

### 8. Outpainting / fitting the page ratio
- Target sizes (multiples of 16): 8.5x11 page -> 832x1072 (0.776); current project size 816x1024 (0.797) needs about 3% white padding top/bottom; 6x9 cover front -> 832x1248; square -> 1024x1024. [knowledge]
- Interior pages: `cv2.copyMakeBorder(..., BORDER_CONSTANT, value=255)` to the ratio, then draw the page frame. White margin is normal for colouring pages. [knowledge]
- Covers: pad the art onto the full canvas with a neutral blurred/mirrored fill (not flat white, which the model tends to keep as a border), then edit: "extend the scene to fill the whole canvas, continue the sky upward and the grass downward, do not add people or text". Extend by at most 25-30% per pass. [knowledge]
- Leave title space on purpose: reserve the top 25-30% as calm sky in the layout picture instead of outpainting later. [knowledge]

### 9. Running ControlNet in stable-diffusion.cpp (current master, DGL)
```
./bin/sd-cli -M dgl --script sd1-5-controlnet.dgl --check     # validate syntax/types without loading weights
./bin/sd-cli -M dgl --script sd1-5-controlnet.dgl
```
Core lines (SD 1.5; SDXL uses `family = "sdxl"`):
```
control  = controlnet::load(model_path, family = "sd1")
hint     = image::to_f32(tensor::interpolate(image::load("layout_scribble.png"), size = [width, height], axes = [1, 2]), channels = 3)
positive = controlnet::apply(encode_prompt(text, prompt), control, hint, strength = 0.8)
negative = controlnet::apply(encode_prompt(text, negative_prompt), control, hint, strength = 0.8)
```
`controlnet::apply` also takes `start_sigma` / `end_sigma` (active window) and `type` (for union checkpoints); calling it repeatedly stacks controls. `image::canny(image)` makes an edge hint in-script. Z-Image differs: the control image is VAE-encoded and padded to 33 channels (see the shipped `z-image-turbo-controlnet.dgl`, strength 0.8, 8 steps), and control cannot be combined with reference latents in one prediction. [source]
Version warning: our workflow pins release `master-1154-3d0df00`. The docs read today describe a newer master where preprocessing flags (`--image-preprocess`, `--ref-image-args`) were removed and ControlNet/inpaint/ADetailer are DGL-only. Before writing a workflow step, print `sd-cli --help` from the pinned binary and check that `-M dgl`, `--control-net`, `--mask`, `--init-img` exist there; bump the pin deliberately, not by accident. [source + unverified for the pinned build]

## Pitfalls
- Control image polarity wrong (black-on-white fed to a scribble/canny ControlNet): output ignores the layout or draws a white fog. Invert first.
- Control image size differs from the output size: sd.cpp scripts resize it, which distorts proportions if the ratio differs. Draw the layout at the output ratio.
- Control strength 1.0 with a crude mannequin: the model draws literal stick limbs or sausage arms. Drop to 0.6-0.8 or end control early.
- The model copies the mannequin's style ("stick figure") into the art when the layout is a reference image: say "copy only positions and poses, not the drawing style" and keep the layout reference smaller than the character references.
- Reference images inflate CPU time; three 1024 px references can multiply sampling time. Downscale structure references to 512 px.
- klein at cfg 1.0 has no negative prompt: "no extra people" must be phrased positively ("exactly two children, the rest of the scene is empty").
- Inpaint patch has a different line weight or leaves a grey halo: the crop was upscaled too much or the page was not re-thresholded after blending.
- Mask too tight around a hand: the model has no room to redraw the wrist; include 25-40% context.
- Flipping an image to fix left/right also flips emblems, hair partings and any lettering; check the character sheet for asymmetric details first.
- Outpainting from flat white borders: model returns the same white border. Pre-fill the border.
- Licence traps: FLUX.1 tools, Kontext [dev], klein 9B, FLUX.2 dev and most "refcontrol"/pose LoRAs trained for 9B are non-commercial; some anime SDXL checkpoints forbid commercial use or paid services; YOLO detectors are AGPL. Record the licence in the run log before first use.
- Pose ControlNets trained on adult photos stretch chibi/kid bodies toward adult proportions; prefer scribble/lineart control for young characters.
- Counting on a second model pass to "fix" a composite can re-introduce duplicates; always re-count.

## Sources
- https://github.com/leejet/stable-diffusion.cpp (README, docs/models/flux2.md, z_image.md, sd.md, adetailer.md, docs/guides/edit.md, image_preprocessing.md, docs/dgl.md, docs/dgl/sd/sd1-5-controlnet.dgl, sd1-5-inpainting.dgl, z_image/z-image-turbo-controlnet.dgl, ip_adapter/ip-adapter-sdxl-controlnet.dgl, flux2/flux2-klein-4b-edit.dgl) — which controls/edit modes exist, DGL functions, strength-to-steps formula, denoise mask — MIT licence (unverified today; check repo LICENSE) — checked 2026-11-29
- https://docs.bfl.ai/guides/usecases_editing_controlnets — FLUX.2 has no ControlNet inputs; pose/layout by numbered reference images, up to 8 refs, semantic matching, collage slightly worse — checked 2026-11-29
- https://huggingface.co/black-forest-labs/FLUX.2-klein-4B — klein 4B Apache-2.0, multi-reference editing, 4 steps / guidance 1.0 example; 9B is non-commercial — checked 2026-11-29
- https://bfl.ai/legal/non-commercial-license-terms and https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev — FLUX.1 Fill/Canny/Depth/Kontext [dev] under the FLUX [dev] non-commercial licence (via search summary; read the licence file before any use) — checked 2026-11-29
- https://huggingface.co/alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.1 — control types, scale 0.65-1.0, 8-step files, inpaint mode — Apache-2.0 — checked 2026-11-29
- https://huggingface.co/InstantX/Qwen-Image-ControlNet-Union — canny/soft edge/depth/pose, scale 0.8-1.0 — Apache-2.0 — checked 2026-11-29
- https://huggingface.co/Qwen/Qwen-Image-Edit-2509 — keypoint/depth/edge/sketch maps as input images, 1-3 images best — Apache-2.0 (via search summary) — checked 2026-11-29
- https://huggingface.co/xinsir/controlnet-union-sdxl-1.0 — 12 control types incl. anime lineart and scribble, ProMax adds tile/inpaint/outpaint, learned multi-condition fusion — Apache-2.0 — checked 2026-11-29
- https://huggingface.co/thedeoxen/refcontrol-FLUX.2-klein-9B-reference-pose-lora — existence of skeleton-as-reference pose LoRAs for klein 9B (non-commercial base; not for us) — search result only — checked 2026-11-29
- Community notes on attention couple / regional prompter (ComfyUI node pages, search summary) — SD1.5/SDXL only, not FLUX; no controlled comparison found — checked 2026-11-29
- Project QC log (commit 2442a8a) — klein 4B multi-character failures in Book 2 scenes 3, 8, 9, 10, 12; scene 1 approved
