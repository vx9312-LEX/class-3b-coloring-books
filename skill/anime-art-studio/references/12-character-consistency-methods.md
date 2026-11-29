# Character Consistency Methods (same character on every page)
Tags: consistency, character, reference image, multi-reference, flux2, klein, qwen-image-edit, kontext, lora, training, ip-adapter, pulid, instantid, seed, prompt anchor, story generation, compositing, layers, clip, dino, scoring, no-gpu
Read this when: a character must look identical across many pages, a multi-character scene keeps failing (duplicates, swapped roles, mixed-up hair/clothes), or you are choosing between references, a LoRA, an adapter or compositing.
Level: 5

## Rules (the short version)
1. Lock the design before drawing pages: one approved single-character sheet per character plus one fixed text block per character; never change either mid-book. [tested]
2. Send the image AND the words every time: reference image for the look, the same character text block copied verbatim for the attributes. Neither alone holds. [source]
3. Count characters first, then pick the method: 1-2 characters = reference editing on klein 4B; 3+ characters = Gemini, or generate each character alone and composite. [tested]
4. On FLUX.2 klein 4B (CPU) do not ask for 3+ named characters in one pass: it duplicates people, leaks attributes, swaps roles and adds strangers. [tested]
5. Tell the model which reference is who, by position: "Reference image 1 shows, from left to right: A, B." and then place each one in the scene ("A on the left, B on the right"). [tested]
6. Give each character its own reference image when the model allows it (up to its limit); use a combined sheet only when you have more characters than reference slots, max 4 per sheet. [tested]
7. Make every character different in silhouette (hair shape, height, one unique accessory). Two characters with similar hair will be merged no matter the method. [knowledge]
8. End multi-character prompts with a head count: "Exactly two people in the picture, nobody else, no background figures." [knowledge]
9. Seeds do not carry identity. Fix the seed only to A/B a prompt change; change the seed to re-roll a failure. [knowledge]
10. For interaction-free group scenes, composite: draw each character alone on white, cut it out, paste back-to-front on the background, then clean to 1-bit. [knowledge]
11. A character LoRA is the strongest lock but needs a GPU to train (15-40 images, 750-1800 steps). Only worth it for a series of 3+ books with the same cast. [source]
12. Train LoRAs on the klein BASE 4B weights, run them on the distilled 4B at 4 steps. [source]
13. Do not use face-ID adapters (InstantID, PuLID, face IP-Adapter, StoryMaker) for this work: they need a GPU, target real human faces, and depend on InsightFace models that are research-only. [source]
14. Check licences before any commercial page: klein 4B and Qwen-Image-Edit are Apache-2.0 (OK); klein 9B and Kontext dev weights are non-commercial (do not use). [source]
15. Score every page against the sheet: attribute checklist by eye first, DINOv2 cosine on character crops as a second opinion; calibrate the threshold on your own approved pages. [knowledge]

## Details

### 1. Why characters drift (so you know which lever to pull)
| Symptom | Cause | Lever |
|---|---|---|
| Face/hair slightly different each page | Text alone under-specifies a design | Add reference image; shorten and freeze the text block |
| Hair of A on body of B (attribute leakage) | Tokens of two characters blend in attention | Spatial binding (left/right), distinct silhouettes, separate refs, or composite |
| Same character drawn twice | Model fills the "N people" slot with the strongest reference | Head-count sentence; fewer characters; composite |
| Roles swapped (A does B's action) | Action not bound to a name+position | "On the left, A (short spiky hair) is holding the kite. On the right, B ..." |
| Extra unknown people | Scene words imply a crowd (classroom, festival, street) | Say "empty classroom", "nobody else"; add crowd later as a separate layer |
| Outfit changes | Outfit absent from prompt or reference is a bust only | Full-body sheet; outfit in the fixed block |

### 2. The character lock: sheet + text block
- Sheet: one character, full body, front view (optionally 3/4 and back), neutral pose, plain white background, same line-art style as the pages. Crop tight; keep about 640 px tall per character for reference use (our `tools/refs.py` uses `SHEET_H = 640`). [tested]
- Text block (25-40 words, fixed order): name, age band/height cue, hair (length, shape, fringe), eyes, outfit top-to-bottom, ONE unique accessory. Example:
  `Mina, a girl about 9 years old, shoulder-length straight hair with a blunt fringe and a star hair clip, large round eyes, sailor-collar school dress, knee socks, small satchel.`
- Store both in the repo (`story/refs.json` + description file). A changed description must trigger a new sheet, and the reverse. [tested]
- For black-and-white pages describe shapes, not colours ("hair drawn as white outline shapes"), because colour words do nothing in line art and can cause black fills. [tested]

### 3. Reference-image editing models (no training)
| Model | Refs per call | Licence (weights) | Commercial? | Runs on 16 GB CPU runner? | Notes |
|---|---|---|---|---|---|
| FLUX.2 klein 4B (distilled) | multi-reference supported; exact cap for klein not stated in the docs we read (dev is about 6) | Apache-2.0 | Yes | Yes, 35-60 min/image [tested] | 4 steps, guidance 1.0; about 13 GB as bf16, use GGUF quant on CPU |
| FLUX.2 klein base 4B | same | Apache-2.0 | Yes | Slower (many more steps) | Use for LoRA training, not CPU drawing |
| FLUX.2 klein 9B / base 9B | same | FLUX Non-Commercial | NO | No (about 29 GB) | Skip |
| FLUX.2 dev | about 6 | FLUX dev non-commercial | NO for weights use | No | Skip |
| FLUX.2 pro / flex (API) | 8 at 1 MP (pro), 10 (flex) | Paid API | Yes (paid) | n/a | Best open-ended multi-ref; costs money |
| Qwen-Image-Edit-2509 / 2511 | multi-image; card example fuses 2 people | Apache-2.0 | Yes | Unverified: 20B model, likely too slow/heavy | 2511 claims better multi-person fusion; 40 steps, true_cfg 4.0 |
| FLUX.1 Kontext dev | 1 natively (stitch for more) | FLUX.1 dev Non-Commercial | NO for weights use | Heavy | Skip for commercial books |
| Gemini image (via Figma) | several | Service terms | Check plan terms | n/a (hosted), about 10/day [tested] | Best adherence for 3+ characters |

How to prompt multi-reference (FLUX.2 style, works for Qwen too): state the role of each image explicitly. [source]
```
Reference image 1 shows Mina. Reference image 2 shows Daichi.
Draw both exactly as in the references (same hair, face, clothes, accessories), same black-and-white line-art style.
Scene: a park path. On the left, Mina (shoulder-length hair, star clip) kneels and ties her shoe.
On the right, Daichi (short spiky hair, cap) stands holding a kite.
Exactly two people in the picture, nobody else. Clean outlines, white background areas, no shading, no grey.
```
- Repeat one or two identifying words in brackets after each name; it re-binds name to look inside the scene sentence. [knowledge]
- Qwen's own example gives no "image 1 / image 2" syntax; it describes subjects by content and position ("the X on the left, the Y on the right"). Position wording is the portable part. [source]
- Cost on CPU: every reference adds image tokens, so time grows with reference count and size. Keep refs small (about 640 px tall, sides multiples of 16) and send only characters that appear in the scene. [knowledge]
- stable-diffusion.cpp passes references as extra latents with increasing index (`ref_latents=[...]`, `ref_index_mode="increase"` in its klein edit script), resized to at most about 1 MP; the legacy CLI takes a reference with `-r`. So order matters and "image 1/2" follows the order you pass them. [source]

### 4. Separate reference per character vs combined sheet
| Situation | Use | Why |
|---|---|---|
| 1 character | One tight full-body crop | Maximum pixels on the design |
| 2 characters, model takes 2+ refs | One image each | No cross-contamination inside one image |
| 3-4 characters, limited slots/time | One combined sheet, equal heights, 40 px gaps, named left-to-right | Fewer tokens; this is what `refs.py` builds (4 per sheet, max 2 sheets) [tested] |
| 5+ characters | Do not do it in one pass | Composite or split the scene into two panels |
Combined-sheet rules: same scale for all, wide white gaps, no overlap, order in the sheet = order in the sentence = left-to-right order in the scene when possible. A sheet that looks like a line-up tends to be copied as a line-up, so describe the scene poses strongly. [knowledge]
Style-only reference: when a character has no sheet yet, pass an approved page as a style sample and say the people in it are different people who must not appear. [tested]

### 5. Seed and prompt anchoring (cheap, always on)
- Template order: `[style block] + [reference roles] + [character blocks, verbatim] + [scene: place, positions, actions] + [head count] + [line-art constraints]`. Only the scene part changes between pages. [knowledge]
- Same seed + different prompt gives a different person. Seed locks noise, not identity. Use seed for: reproducibility (log it in the page JSON), A/B of one wording change, deterministic re-runs. [knowledge]
- Re-roll ladder for a failed page: (1) new seed, (2) simplify the action, (3) drop to 2 characters / move one off-panel, (4) switch method (Gemini or composite). Do not spend more than 2 CPU runs on step 1. [knowledge]
- "One prompt for the whole story" trick (1Prompt1Story idea): models keep identity better when all frames are described in one text. Text-only version for agents: keep the identity sentence first and identical; never paraphrase it. [source]

### 6. Character LoRA training
When: same cast across several books, or a character that references cannot hold (unusual hair, mascot creature). Not possible on the 8 GB laptop or the CPU runners.

| Tool | Licence | Strength |
|---|---|---|
| ostris/ai-toolkit | MIT | Easiest for FLUX.2 klein, Qwen-Image(-Edit), Kontext, Z-Image; YAML config or web UI; used in the official klein guide |
| kohya-ss/sd-scripts | Apache-2.0 | Most documented for SDXL/SD1.5 anime LoRAs; script-driven, good for Colab/Kaggle notebooks |
| Nerogar/OneTrainer | AGPL-3.0 | Desktop GUI, masks, many models. AGPL covers the tool code, not your LoRA; fine to use, do not redistribute modified code without source |

Numbers from the official klein LoRA guide [source]:
- Train on `FLUX.2-klein-base-4B`; inference on distilled `FLUX.2-klein-4B`, 4 steps.
- Style LoRA: 15-40 images, long edge 1024 px or more, one `.txt` caption per image; best checkpoint usually at 750-1500 steps.
- Edit (reference to target) LoRA: 50-200 pairs in `reference/` and `target/` folders, add one `control_path:` line; peaks around 1000-1750 steps; example lr 1e-4.
- Save every 250 steps and choose by looking at samples, not loss (loss keeps falling after overfit).
- 1800 steps takes under an hour on a 24 GB card (about half a dollar rented).
- Captions: describe everything you want to stay changeable; do NOT describe the thing being learned; use an invented trigger word.

Character LoRA adaptation [knowledge]:
- 15-30 images of the ONE character: 40% close/bust, 40% full body, 20% back/side; varied poses and expressions; same outfit unless you caption outfits.
- Bootstrap the dataset from your own approved pages and sheets (crop each character alone, white background). All your own output, so no licence problem.
- Caption = trigger + what varies: `m1na_char, full body, running, side view, smiling`. Leave hair/eyes/outfit out so they bind to the trigger.
- One LoRA per character; stacking two character LoRAs in one image leaks again. Use LoRA + position prompts, or LoRA per layer when compositing.
- Overfit signs: every output has the dataset pose, backgrounds vanish, lines thicken. Step back one checkpoint or lower strength to 0.7-0.8.

Where to train without owning a GPU:
| Place | Free? | Fits | Caveat |
|---|---|---|---|
| Kaggle notebooks | Free weekly GPU quota (reported as about 30 h on 16 GB T4 cards; the quota floats and Kaggle publishes no fixed number - read it in account settings) (unverified) | SDXL LoRA with sd-scripts comfortably; klein 4B is about 13 GB so it is tight and needs quantisation/low-VRAM options (unverified) | Session time limits; save checkpoints often |
| Google Colab free | Free T4 when available [knowledge] (unverified) | SDXL/SD1.5 LoRA | Disconnects; no guarantee |
| Rented 24 GB GPU | About 0.5-1 USD per LoRA | klein 4B, Qwen | Needs a card; ask the user first |
| GitHub Actions CPU | Free | Nothing practical | Do not attempt training on CPU |
Running a LoRA afterwards: stable-diffusion.cpp loads LoRAs, so a trained klein 4B character LoRA can be used on the same free CPU runner (verify the flag with `--help`; LoRA on quantised GGUF can cost extra time). [knowledge]

### 7. Adapters: IP-Adapter, PuLID, InstantID
| Adapter | Base | Code licence | Blocker for us |
|---|---|---|---|
| IP-Adapter (general) | SD1.5 / SDXL | Apache-2.0 | Copies style/overall look more than exact design; needs the SD/SDXL stack; anime SDXL checkpoints have their own licences (check each) |
| IP-Adapter FaceID, InstantID | SDXL | Apache-2.0 | Need InsightFace face models (research/non-commercial); built for real faces, weak on anime line art |
| PuLID / PuLID-Flux | SDXL / FLUX.1 dev | Apache-2.0 | Same InsightFace dependency; FLUX.1 dev is non-commercial; sd.cpp supports it only for FLUX.1 (dev/schnell), only PuLID v0.9.x weights, only through its DGL scripts |
| UNO, EasyControl, OminiControl | FLUX.1 | Apache-2.0 | Subject adapters for FLUX.1 dev (non-commercial base), GPU only |
Verdict: with FLUX.2 / Qwen-Edit / Gemini, native multi-reference editing replaces adapters. Adapters only make sense if you move to an SDXL anime model on a GPU, and then general IP-Adapter + character LoRA + ControlNet lineart is the usual stack. [knowledge]

### 8. Story / comic research code on GitHub (ideas to borrow, not tools to run)
| Repo | Idea | Base | Licence | Useful lesson |
|---|---|---|---|---|
| HVision-NKU/StoryDiffusion | Consistent self-attention: frames in a batch share attention | SD1.5/SDXL, wants 20+ GB GPU | Apache-2.0 | Needs 3+ prompts per batch (5-6 better): identity is stabler when frames are generated together |
| NVlabs/consistory | Training-free shared attention + anchor images | SDXL | NVIDIA source licence: non-commercial research/evaluation only, NVIDIA processors only | "Anchor" idea: first 2 good images become references for the rest |
| FireRedTeam/StoryMaker | Face + clothes + body consistency, multi-person | SDXL + InsightFace | No licence file (all rights reserved) | Shows outfit must be conditioned, not just face |
| donahowe/AutoStudio, TheaterGen | LLM plans a layout (boxes per character), then each subject is generated in its box | SD1.5/SDXL | No licence file | Layout-first planning = our compositing route |
| byliutao/1Prompt1Story | All frames in one concatenated prompt, re-weighted | SDXL (unverified) | MIT | Keep the identity text identical and first |
| UCSC-VLAA/story-iter (Story-Adapter) | Iterative: draw all pages, then redraw each using ALL previous pages as references | SDXL + IP-Adapter | MIT | A second pass with approved pages as refs fixes outliers |
| Murray-Wang/CharaConsist | Point-tracking attention for fine details and background consistency | FLUX.1 | No licence file | Details (emblems, clips) drift first; check them explicitly |
| TencentARC/SEED-Story, xichenpan/ARLDM | Trained story models | custom | custom / MIT | Not applicable without training data |
DreamStory was not found under a stable repo name during this check (unverified). "No licence" means you may read it but not reuse the code.
Three ideas that transfer to our no-GPU pipeline: (a) anchors: approve page 1-2 first, reuse crops from them as extra refs; (b) layout-first: decide who stands where before drawing; (c) iterate: redraw only outlier pages with the best pages as references.

### 9. Layered compositing for line art (the 3+ character escape hatch)
Use when characters do not touch each other. For hugs, hand-holding, carrying: draw that pair as ONE unit (2 characters in one pass), or use Gemini.
1. Plan: thumbnail with boxes (x, y, height) per character; set heights from the cast height chart.
2. Background: generate the empty scene ("empty park, nobody, no people"), same line style.
3. Characters: one generation each, single reference, pose described, "alone, full body, plain white background, nothing else". Generate near the final pixel height so line weight matches.
4. Clean each layer to 1-bit (see the post-processing reference file).
5. Cut-out mask: flood-fill white from the image border = outside; everything else (lines + enclosed white) is the opaque body. Close small gaps in the outline first (morphological close, 3-5 px) or the fill leaks inside.
6. Paste back-to-front: body area is painted white first (erases background lines behind), then the lines on top. Feet slightly lower for nearer characters; overlap 5-15% to feel grouped.
7. Add contact: a short ground line or grass tufts under feet; redraw nothing else.
8. Final pass to 1-bit at 600 DPI; check line weights match within about 20%; if not, dilate/erode the thin layer by 1 px.
```python
import cv2, numpy as np
def cutout(bw):                      # bw: uint8, 0 = line, 255 = paper
    closed = cv2.morphologyEx(255 - bw, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    paper = 255 - closed
    h, w = paper.shape
    ff = paper.copy(); mask = np.zeros((h + 2, w + 2), np.uint8)
    for x, y in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]:
        if ff[y, x] == 255: cv2.floodFill(ff, mask, (x, y), 128)
    return (ff != 128).astype(np.uint8)   # 1 = character body (opaque)
def paste(page, layer_bw, body, x, y):
    h, w = layer_bw.shape; roi = page[y:y + h, x:x + w]
    roi[body == 1] = 255                      # erase background behind the body
    roi[(body == 1) & (layer_bw < 128)] = 0   # draw the character's lines
```
Optional unifying pass [knowledge, untested here]: feed the finished collage as the single reference to the edit model with "redraw this exact picture as clean line art, keep every person, pose and position" - it turns a 3-character problem into a 1-image edit. Check that nobody was merged or dropped.

### 10. Automatic consistency scoring
- First line of defence is a checklist read from the image by the agent: head count; per character: hair shape, fringe, accessory, outfit, relative height; no extra people; roles correct. Log pass/fail per item in the page JSON. [tested as manual QC]
- Embedding score as second opinion [knowledge]: crop each character (by planned box or by eye), pad to square on white, embed with DINOv2 ViT-S/14 or B/14 (code and weights Apache-2.0, runs on CPU in seconds), cosine similarity against the sheet crop.
- CLIP image similarity (OpenAI CLIP, MIT) reacts more to style/scene than to identity; use CLIP text-image score for "does the page match the scene text", DINO for "is it the same character". [knowledge]
- Thresholds are NOT universal, least of all for 1-bit line art. Calibrate: embed 5-10 approved crops of the same character (positive pairs) and crops of different characters (negative pairs); set the alarm line midway. Re-calibrate per book. [knowledge]
- Identity-margin test catches swaps: for a crop meant to be A, require `sim(crop, sheet_A) - max(sim(crop, sheet_other)) > 0.05` (starting value, tune). [knowledge]
```python
import torch, torch.nn.functional as F
from PIL import Image
from transformers import AutoImageProcessor, AutoModel
proc = AutoImageProcessor.from_pretrained("facebook/dinov2-small")
net = AutoModel.from_pretrained("facebook/dinov2-small").eval()
def emb(path):
    im = Image.open(path).convert("RGB")
    with torch.no_grad():
        return F.normalize(net(**proc(images=im, return_tensors="pt")).last_hidden_state[:, 0], dim=-1)
score = float(emb("crop_mina_p07.png") @ emb("sheet_mina.png").T)
```
(Installing torch is fine on a CI runner; on the 8 GB laptop use the small model only.)

### 11. Ranked decision guide for a no-GPU setup
| Rank | Method | Cost | Holds identity | Use for |
|---|---|---|---|---|
| 1 | Sheet + fixed text block + single/dual reference on klein 4B (CPU runner) | Free, 35-60 min | Good for 1-2 characters | Most pages |
| 2 | Gemini image with the same sheets and blocks | Free, about 10/day | Best for 3+ and for interactions | Hard pages only; ration the quota |
| 3 | Per-character generation + compositing (section 9) | Free, N+1 runs per page | Excellent (each layer is a 1-character job) | 3-6 characters without contact |
| 4 | Re-stage the scene: 2 in front, others as back view / silhouette / off-panel / separate inset panel | Free | n/a | When the story allows |
| 5 | Second pass on outliers with approved pages as extra references (anchor/iterate idea) | Free, 1 extra run | Medium | Pages that are close but off |
| 6 | Character LoRA trained on free Kaggle/Colab or a rented hour, then used on the CPU runner | Free to about 1 USD, half a day of setup | Strongest | Multi-book series, mascots |
| 7 | Paid multi-reference API (FLUX.2 pro/flex) | Per image | Very good up to 8-10 refs | Only if the user approves spending |
| - | Face-ID adapters, klein 9B, Kontext dev, FLUX.2 dev | - | - | Do not use (GPU and/or non-commercial) |
Quick picker: 1 char = rank 1. 2 chars = rank 1 with left/right binding. 3+ chars touching = rank 2. 3+ chars not touching = rank 3. Crowd = rank 4 (unnamed crowd as its own background layer). Always finish with section 10.

## Pitfalls
- Reference is a bust but the page is full body: the model invents the outfit differently each time. Always sheet the full body.
- Combined sheet copied literally: characters stand in a row facing front. Strengthen pose words or switch to separate refs.
- Sending sheets of characters who are not in the scene: they show up anyway. Filter refs per scene.
- Similar twins (two girls with long hair): no prompt trick fixes it; redesign one silhouette.
- Paraphrasing the character block "for variety": this is the top cause of slow drift.
- Composite looks pasted: mismatched line weight, no overlap, no ground contact, different eye-level. Fix scale and add contact lines.
- Flood-fill cut-out leaks through an open outline and erases the inside of the character; close gaps before filling and check mask area is at least 30% of the box.
- LoRA trained on distilled klein, or picked by lowest loss: washed out or overfit. Train on base, pick by samples.
- Trusting a DINO number without calibration: line art similarity is high between ANY two anime kids; use the margin test, not the raw value.
- Licence slip: a workflow found online quietly uses klein 9B, FLUX.1 dev, Kontext dev or InsightFace. Check every model file in the chain.
- Using a real artist's or existing character's image as reference: forbidden here; references must be our own generated/approved sheets.

## Sources
- https://huggingface.co/black-forest-labs/FLUX.2-klein-4B - multi-reference editing in one model, 4 steps, guidance 1.0, about 13 GB - Apache-2.0, commercial use allowed - checked 2026-11-29
- https://huggingface.co/black-forest-labs/FLUX.2-klein-9B - about 29 GB, 4 steps - FLUX Non-Commercial License, NOT for commercial use - checked 2026-11-29
- https://docs.bfl.ai/guides/prompting_guide_flux2 - describe each reference's role ("subject from image 1 ..."), repeat detailed identical character descriptions, reference caps (pro 8 at 1 MP, flex 10, dev about 6), sizes multiple of 16, up to 4 MP - paid API / per-model licences - checked 2026-11-29
- https://huggingface.co/blog/black-forest-labs/flux-2-klein-lora - LoRA numbers: train on base 4B, 15-40 images, 750-1800 steps, edit LoRA 50-200 pairs with control_path, pick by samples - checked 2026-11-29
- https://huggingface.co/Qwen/Qwen-Image-Edit-2511 - multi-image input, improved multi-person consistency, 40 steps / true_cfg 4.0 - Apache-2.0 - checked 2026-11-29
- https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev - single-image editing with character reference - FLUX.1 dev Non-Commercial License for the weights (card says outputs may be used commercially; we still avoid it) - checked 2026-11-29
- https://github.com/leejet/stable-diffusion.cpp (docs/models/flux2.md, docs/dgl/flux2/flux2-klein-4b-edit.dgl, docs/models/pulid.md) - klein 4B files, reference latents with increasing index, `-r` reference flag, PuLID only for FLUX.1 - MIT - checked 2026-11-29
- https://github.com/ostris/ai-toolkit - trainer supporting FLUX.2 klein base, Qwen-Image-Edit, Kontext - MIT - checked 2026-11-29
- https://github.com/kohya-ss/sd-scripts - LoRA training scripts - Apache-2.0 - checked 2026-11-29
- https://github.com/Nerogar/OneTrainer - GUI trainer - AGPL-3.0 - checked 2026-11-29
- https://github.com/tencent-ailab/IP-Adapter , https://github.com/instantX-research/InstantID , https://github.com/ToTheBeginning/PuLID , https://github.com/bytedance/UNO - adapters - code Apache-2.0; face variants depend on InsightFace models - checked 2026-11-29
- https://github.com/deepinsight/insightface - README licence section: code MIT, but the pretrained models are for non-commercial research purposes only - checked 2026-11-29
- https://github.com/HVision-NKU/StoryDiffusion - consistent self-attention, 3+ prompts, 20+ GB GPU - Apache-2.0 - checked 2026-11-29
- https://github.com/NVlabs/consistory - anchor images, shared attention - NVIDIA licence, non-commercial research/evaluation only - checked 2026-11-29
- https://github.com/FireRedTeam/StoryMaker - face+clothes consistency, uses InsightFace - no licence file - checked 2026-11-29
- https://github.com/donahowe/AutoStudio - layout-planned multi-subject generation - no licence file - checked 2026-11-29
- https://github.com/byliutao/1Prompt1Story - single concatenated prompt - MIT - checked 2026-11-29
- https://github.com/UCSC-VLAA/story-iter - iterative global-reference refinement, up to 100 frames - MIT - checked 2026-11-29
- https://github.com/Murray-Wang/CharaConsist - fine-detail consistency on FLUX.1 - no licence file - checked 2026-11-29
- https://github.com/facebookresearch/dinov2 - image embeddings for similarity - Apache-2.0 - checked 2026-11-29
- https://github.com/openai/CLIP - text-image and image-image similarity - MIT - checked 2026-11-29
- Own pipeline (`tools/refs.py`, `tools/ci_draw.py`, Book 2 QC log) - combined sheets of up to 4, left-to-right naming, klein 4B failures on scenes with 3+ characters - checked 2026-11-29
