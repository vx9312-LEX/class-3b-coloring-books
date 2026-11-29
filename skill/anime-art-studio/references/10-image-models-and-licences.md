# Image Models and Licences (late 2026 landscape)
Tags: models, licence, license, commercial use, gemini, nano banana, gpt image, flux, flux.2, flux.3, klein, kontext, qwen-image, qwen-image-edit, z-image, sdxl, illustrious, noobai, animagine, anima, gguf, stable-diffusion.cpp, cpu, github actions, zerogpu, kaggle, colab, multi-character, reference images, decision table
Read this when: you must pick (or re-pick) an image model for a page, sheet or cover, or check whether a model's licence lets us sell the book.
Level: 5

## Rules (the short version)
1. Check the licence on the model's own card/LICENSE file on the day you adopt it, and write the date in the book's production log; licences in this field change between versions of the same family. [source]
2. Default-safe open weights for a sold book are Apache-2.0 only: FLUX.2 klein 4B (and base 4B), Z-Image / Z-Image-Turbo, Qwen-Image, Qwen-Image-Edit (incl. 2509, 2511), Qwen-Image-2512. [source]
3. Do NOT use for our commercial books without a paid licence: FLUX.2 klein 9B, FLUX.2 dev, FLUX.1 Kontext dev, FLUX.1 dev (FLUX Non-Commercial License), Qwen-Image-2.1 (Qwen Research License), NewBie-image (non-commercial), NoobAI-XL (its card bans commercial use of the model AND of generated products). [source]
4. "Bigger number" does not mean "freer": FLUX.3 Image Klein (5.6B) is under the FLUX Kommunity License (free commercial use only under 5M USD annual revenue), not Apache-2.0 like FLUX.2 klein 4B. Usable for us, but read the full text first. [source]
5. Anima: the model is non-commercial, but its card says generated images may be used commercially; running it ourselves to make book pages is the grey edge, so keep it as a style-study/backup model, not the main engine, until the licence text is read in full. [source]
6. For any scene with 3+ named characters, use a hosted reasoning model first (Gemini image: up to 4-5 consistent characters; GPT image: 16 references per third-party hosts, unverified on OpenAI's own docs); small local models (klein 4B) are for 1-2 characters. [tested] for klein failures, [source] for Gemini limits.
7. Split what small models cannot do: generate each character or pair separately, then composite with code, or generate the scene with 2 characters and add the third by a reference edit. [tested]
8. On the free 4-core/16 GB CPU runner only models whose quantised transformer plus text encoder fit in about 10 GB are practical: klein 4B, Z-Image(-Turbo), FLUX.3 klein, Anima, SDXL. Qwen-Image-Edit 20B and FLUX.2 dev 32B are not. [knowledge]
9. Prefer distilled few-step variants on CPU (klein 4 steps, Z-Image-Turbo 8, FLUX.3 klein 16, Anima-Turbo 8-12); a 28-50 step CFG model costs 10-25x more runner time. [source] steps, [knowledge] ratio.
10. Never prompt with artist names, series names or character names, even though the SDXL anime finetunes and Anima understand them; describe features instead. This is an originality rule, not a quality rule. [knowledge]
11. Every Gemini image carries an invisible SynthID watermark (C2PA data on newer models is unverified); this does not block selling, but do not claim the art is hand-drawn, and tick the AI-generated box on the publishing platform. [source] watermark, [knowledge] disclosure.
12. Keep the hosted quota for what only hosted models do well (multi-character scenes, covers, fixing failed pages); spend the free CPU runner on single-character pages and sheets. [tested]
13. Pin exact model file names and quantisation in the workflow file; stable-diffusion.cpp changes CLI options often, so pin its release tag too. [source]
14. Re-run this landscape check every 3 months with the method in "How to refresh this file". [knowledge]

## Details

### 1. Licence cheat-sheet (what the licence means for a book we sell)
| Licence | Sell the pictures? | Catch |
|---|---|---|
| Apache-2.0 | Yes | Keep the notice if you redistribute the weights. Nothing for outputs. |
| CreativeML Open RAIL++-M (SDXL, Animagine XL 4.0) | Yes | Use restrictions (no illegal/harmful content); pass the licence on if you share weights. |
| Fair AI Public License 1.0-SD (NoobAI-XL; Illustrious early releases, unverified) | NoobAI: NO. Others: read the card | Share-alike on the model and merges. NoobAI's card adds a "Commercial Prohibition" covering the model, derivatives and model-generated products. |
| FLUX Kommunity License (FLUX.3 Image Klein) | Yes while annual revenue is under 5M USD | Above that: paid self-hosted licence or API. Output wording not checked by us. |
| FLUX Non-Commercial License (FLUX.2 dev, klein 9B, Kontext dev, FLUX.1 dev) | Treat as NO | Text says outputs may be used commercially, but another clause bans using model-produced data for commercial/production purposes, and "non-commercial purpose" excludes revenue-generating use. Also requires content filtering or manual review. The bfl.ai licence page names FLUX.1 dev, Kontext dev and FLUX.2 dev; klein 9B is not named there, its own card and LICENSE.md say FLUX Non-Commercial License. |
| CircleStone Labs Non-Commercial (Anima) + NVIDIA Open Model License | Card says outputs: yes; model use: non-commercial | Commercial model licence by e-mail to the author. Grey for us. |
| Qwen Research License (Qwen-Image-2.1) | Treat as NO | Research terms; separate agreement for commercial use. |
| Hosted API terms (Google, OpenAI) | Yes, per provider terms | Policy filters, watermarks, quotas; terms not re-read in this pass (see Sources). |

Copyright note [knowledge]: in several jurisdictions purely AI-generated images get weak or no copyright protection. Our protection comes from the human-directed parts: story text, character designs, selection, compositing and layout. Keep the prompts, seeds and edit history as evidence of authorship.

### 2. Hosted models (no hardware needed)
| Model (API id) | References | Resolution | Multi-character | Notes |
|---|---|---|---|---|
| Nano Banana 2.1 (`gemini-nano-banana-2.1`) | 14 total: up to 10 objects + 4 characters | 1K default, 2K, 4K | Best free-ish option for 3-4 characters | Adds extreme ratios 1:4, 4:1, 1:8, 8:1; portrait ratios such as 3:4 and 2:3 (unverified, list not read) |
| Nano Banana 2 (`gemini-3.1-flash-image`) | same 10 + 4 | 0.5K, 1K, 2K, 4K | Same class as above | Cheapest of the strong ones |
| Nano Banana Pro (`gemini-3-pro-image`) | 14 total: 6 objects + 5 characters + 3 style | 1K, 2K, 4K | Strongest for 5 people | API needs billing; limited free quota in consumer app |
| Nano Banana 2 Lite (`gemini-3.1-flash-lite-image`) | not optimised for multiple references | - | 1 character | Do not use for sheet-driven pages |
| Nano Banana legacy (`gemini-2.5-flash-image`) | best with up to 3 (unverified) | about 1K (unverified) | 1-2 characters | Old; avoid for new work |
| GPT Image 2.6 / 2.5 (`gpt-image-2.6-flare`, `-sunburst`; Flare = fast everyday, Sunburst = precise edits) | array of images per edit; no cap stated by OpenAI, hosts report 16 (unverified) | each edge up to 3840 px, multiples of 16, ratio 1:3 to 3:1; on 2.5 anything above 2560x1440 is experimental | Strong, vendor-claimed identity keeping | OpenAI recommends 2.6 for new integrations. Paid per image; no free API tier that we know of |
| GPT Image 2 / 1.5 | multiple | up to about 2K | Good | Older, still available |

How we reach Gemini today [tested]: through the Figma image tool, about 10 images per day, best prompt adherence of everything we tried. The model behind that tool can change without notice; record which one answered if the tool reports it.

Prompt pattern for hosted multi-character scenes (works because the model reasons about each reference) [knowledge]:
```
Image 1 = MINA (short bob hair, star hairclip). Image 2 = DAICHI (spiky hair, scarf).
Image 3 = PIP (small round bird). Draw ONE scene: MINA on the left kneeling,
DAICHI on the right standing, PIP on MINA's shoulder. Exactly two children and one bird,
nobody else. Clean black line art on pure white, no shading, no grey, no text.
```
Always pass "size" with an uppercase K ("2K"), lowercase is rejected. [source]

### 3. Open-weight models (what we can run ourselves)
| Model | Size | Licence / commercial | References | Steps / CFG | Native res | sd.cpp | Free CPU runner? |
|---|---|---|---|---|---|---|---|
| FLUX.2 klein 4B (distilled) | 4B + Qwen3 4B encoder | Apache-2.0 / YES | Multi-reference edit (limit not on card; keep to 1-3) | 4 / 1.0 | about 1 MP | yes, GGUF | YES, our workhorse: 35-60 min/image [tested] |
| FLUX.2 klein base 4B | same | Apache-2.0 / YES | same | about 50 / CFG | about 1 MP | yes | Too slow on CPU; use for LoRA training on a GPU |
| FLUX.2 klein 9B / base 9B | 9B + Qwen3 8B | FLUX NCL / NO | multi | 4 / 1.0 | about 1 MP | yes | Fits but licence blocks it |
| FLUX.2 dev | 32B + Mistral Small 24B | FLUX NCL / NO | up to 10 | 28-50 | up to 4 MP | yes | No (far too big) |
| FLUX.1 Kontext dev | 12B + T5/CLIP | FLUX NCL / NO | 1 (stitch for more) | 20-28 | 1 MP | yes | Licence blocks it |
| FLUX.3 Image Klein (distilled) | 5.6B + Qwen3-VL 4B | FLUX Kommunity / YES under 5M USD revenue | up to 10, bounding-box placement | 16 / 1.0 | 1 MP benchmarks, claims native 4K | yes, GGUF (2026-10) | Should fit (untested); about 4x klein-4B step count |
| Z-Image-Turbo | 6B + Qwen3 4B | Apache-2.0 / YES | none (text-to-image; ControlNet exists) | 8 / no CFG, no negative prompt | 512-2048 px | yes, GGUF | Should fit (untested); about 3x the per-step cost of klein 4B |
| Z-Image (undistilled) | 6B | Apache-2.0 / YES | none | 28-50 / 3-5, negative prompts work | 512-2048 px | yes | Too slow on CPU |
| Qwen-Image / 2512 | 20B + Qwen2.5-VL 7B | Apache-2.0 / YES | n/a (t2i) | 40-50 / true CFG 4 | 1.3-1.7 MP | yes | No (memory and hours) |
| Qwen-Image-Edit 2509 / 2511 | 20B + Qwen2.5-VL 7B | Apache-2.0 / YES | multiple (examples use 2; community practice 1-3) | 40 / true CFG 4 (4-8 with lightning LoRA) | about 1 MP | yes (orig, 2509, 2511) | No; use a ZeroGPU Space or Kaggle GPU |
| Qwen-Image-2.1 | 7B + Qwen3-VL 8B | Qwen Research / NO | up to 10, RGBA output | 40 | 2K | yes | Licence blocks it |
| Anima (Base / Aesthetic / Turbo) | 2B + Qwen3 0.6B | CircleStone NC (+NVIDIA OML); outputs OK per card | none natively (community edit LoRA) | 30-50 / 4-5; Turbo 8-12 / 1 | 512-1536 px | yes, GGUF | YES by size (smallest of all); grey licence |
| Animagine XL 4.0 | SDXL 2.6B UNet | CreativeML Open RAIL++-M / YES | IP-Adapter (SDXL) | 25-28 / 4-7, Euler a | 1024x1024, 832x1216 | yes | Fits; about 56 UNet passes at 28 steps with CFG |
| Illustrious XL (v0.1 - v2.0) | SDXL | v2.0 card tag is creativeml-openrail-m with no licence text; early releases reported as Fair AI Public License (unverified) / UNVERIFIED | IP-Adapter | 20-28 / 4-7 | 1024 (v1+ up to 1536) | yes | Fits |
| NoobAI-XL 1.1 (eps and v-pred) | SDXL | fair-ai-public-license-1.0-sd plus a card clause banning commercial use of model-generated products / NO | IP-Adapter | 25-30 / 5-6, Euler a | 1024 class, 832x1216 | yes (v-pred flag name unverified) | Licence blocks it |
| Chroma | 8.9B, FLUX.1-schnell based (unverified) | Apache-2.0 / YES | none | 26-40 / CFG | 1 MP | yes | Too slow |
| NewBie-image exp | 3.5B (Lumina-type) | Newbie-NC-1.0 / NO | - | - | - | not listed | - |
| Neta Lumina | about 2B, Lumina 2 (size unverified) | Apache-2.0 on the publisher's card / YES | none | 30 / 4-5.5 | 1024 | not listed | - |

Other models now listed in stable-diffusion.cpp that we have NOT evaluated (licence unknown, do not adopt blind): MOSS-Image (5B, edit via LoRA), MiniMax-H3-Image, Krea2, Ideogram4, Lens, PiD, LongCat Image / Edit, Boogu Image, ERNIE-Image, Ovis-Image, HiDream-O1, Fibo 2.0, Iris-3B. [source]

### 4. Strengths and weaknesses for our three products
| Model family | Clean B/W line art | 1 character | 2 characters | 3+ characters | Character from sheet | Colour cover |
|---|---|---|---|---|---|---|
| Gemini image (2 / 2.1 / Pro) | good, sometimes adds grey tone | excellent | excellent | good (4-5 max) | excellent | excellent, 2K-4K |
| GPT Image 2.5 | good | excellent | excellent | good | excellent | excellent |
| FLUX.2 klein 4B | very clean [tested] | good | usable with care | fails: duplicates, attribute leakage, role swaps, extra people [tested] | fair (1-2 refs) | fair, upscale 4x after |
| FLUX.3 klein | expected clean (untested) | - | - | unknown; has box placement which targets exactly our failure | up to 10 refs | - |
| Z-Image-Turbo | good, tends to photoreal unless style is spelled out | good | fair | weak | no reference input | good backgrounds |
| Qwen-Image-Edit 2511 | good | good | good (trained for multi-person consistency) | fair | good | good |
| SDXL anime finetunes | very "anime" line, tag-driven | excellent | fair | weak without regional tools | via IP-Adapter/LoRA only | good, strong anime colour |
| Anima | strong modern anime look | excellent | fair | weak | no | good |

Why small models fail at 3+ characters [knowledge]: one shared text embedding has to bind every attribute to the right person; with a 4B model and a 4B text encoder, the binding blurs after two subjects. Hosted models plan the layout with a large language model first. Fixes that work without a bigger model: separate generations plus compositing; reference edit "add this character at the right, change nothing else"; crop so only two people are in frame; turn the third character into a silhouette or back view.

### 5. Running on the free CPU runner (stable-diffusion.cpp)
Runner facts: public-repo standard runners have 4 vCPU, 16 GB RAM, 14 GB SSD [source]; job limit 6 h [knowledge]; private repos get only 2 vCPU / 8 GB [source], so keep the repo public or expect half speed.

Memory budget rule [knowledge]: transformer GGUF + text-encoder GGUF + VAE + about 3 GB working memory must stay under 14 GB, and all downloads must fit the 14 GB disk.
| Model | Transformer Q4 (approx) | Encoder Q4 (approx) | Verdict |
|---|---|---|---|
| klein 4B | 2.5-3 GB | Qwen3 4B 2.5 GB | fits easily [tested] |
| FLUX.3 klein 5.6B | 3.5-4 GB | Qwen3-VL 4B 2.6 GB | fits (untested) |
| Z-Image-Turbo 6B | 3.5-4.5 GB | Qwen3 4B 2.5 GB | fits (untested) |
| Anima 2B | 1.2-2 GB | Qwen3 0.6B under 1 GB | fits (untested) |
| SDXL | 2.5-3 GB (or 6.9 GB fp16) | built in | fits |
| Qwen-Image-Edit 20B | 12-13 GB | Qwen2.5-VL 7B 5 GB | does not fit |
| FLUX.2 dev 32B | 18+ GB | Mistral 24B 14 GB | impossible |
Sizes above are estimates from parameter counts, not measured; check the GGUF repo file list before queueing.

Skeleton commands (option names from the sd.cpp docs; verify against the pinned release) [source]:
```sh
# FLUX.2 klein 4B, text-to-image, 4 steps
./sd-cli --diffusion-model flux-2-klein-4b-Q4_K.gguf --llm Qwen3-4B-Q4_K_M.gguf \
  --vae flux2_ae.safetensors -p "<prompt>" --cfg-scale 1.0 --steps 4 \
  --sampling-method euler -W 832 -H 1088 --seed 42 -o page.png
# reference edit: add  -r mina_sheet.png  (repeat -r for a second reference)
# FLUX.3 klein: --llm Qwen3-VL-4B-Instruct-Q4_K_M.gguf, same FLUX.2 VAE, --steps 16
# Z-Image-Turbo: --vae ae.safetensors (FLUX.1 VAE), --llm Qwen3-4B-Instruct-2507 GGUF
#   (the docs link a different Qwen3 4B repo than for klein), --steps 8 --cfg-scale 1.0
# Anima Turbo: --vae qwen_image_vae.safetensors --llm qwen_3_06b_base.safetensors, 8-12 steps, cfg 1
```
The model file names above are placeholders; copy the real names from the GGUF repos. The docs now call this flag style "Legacy CLI" and put DGL scripts (`sd-cli -M dgl --script file.dgl`) first, one more reason to pin the release tag. `-W -H --seed -o` were not re-read in this pass (unverified).
Dimensions must be multiples of 16; 832x1088 is close to the 8.5x11 page ratio. Generate at about 1 MP and upscale with code (reference files on post-processing cover the 600 DPI 1-bit step).

Trial order when we have spare runner time [knowledge]: (1) FLUX.3 klein with box placement on a known-failed 3-character scene, (2) Z-Image-Turbo for backgrounds and single characters, (3) Anima-Turbo for style studies. Judge each on the same 3 prompts and seeds as the klein 4B baseline; adopt only if it wins on the failed scenes.

### 6. Where to run free or cheap
| Place | What you get | Good for | Limits |
|---|---|---|---|
| GitHub Actions (public repo) | 4 vCPU, 16 GB, no GPU | klein 4B queue, overnight batches | 35-60 min/image [tested]; 6 h per job; run a matrix for parallel pages |
| Hugging Face ZeroGPU Spaces | Shared big GPU per call | Qwen-Image-Edit 2511, FLUX.3 klein, Z-Image demos | Daily GPU time: about 2 min anonymous, 5 min free account, 40 min PRO, resets 24 h after first use [source]; a Space that asks for the `xlarge` GPU burns quota at 2x. A Space's own licence and model still apply. |
| Kaggle notebooks | T4 x2 (16 GB each), about 30 GPU h/week (user-reported, floats), sessions 9-12 h | Qwen-Image-Edit GGUF, SDXL finetunes, LoRA training | Needs phone verification; unverified exact quota |
| Colab free | T4 when available, no published quota | Quick tests | Sessions cut without warning |
| Gemini via Figma tool | about 10 images/day [tested] | Multi-character pages, covers | Quota; model choice not ours |
| Paid API (Gemini, GPT Image, BFL, fal and similar) | Cents per image | Rescue pages, final covers at 4K | Costs money; check each host's terms |
Using someone else's public Space for production is fragile (queues, removals); for anything repeated, duplicate the logic into our own notebook or workflow.

### 7. Decision table: need -> model
| Need | First choice | Free fallback | Avoid |
|---|---|---|---|
| Single-character B/W colouring page | FLUX.2 klein 4B on runner | Gemini | 20B+ models (waste) |
| Two-character page | klein 4B with both sheets as references, tight prompt | Gemini | SDXL finetunes without regional control |
| 3-5 character page | Gemini image (2.1 / 2 / Pro), each sheet as a labelled reference | Generate pairs on klein 4B then composite; trial FLUX.3 klein boxes | klein 4B alone [tested fail] |
| Character reference sheet (turnaround) | Gemini (ask for front/side/back on one canvas) | klein 4B single views, assemble with Pillow | - |
| Keep character on-model across 30 pages | Hosted model + the same approved sheet every time | Train a klein base 4B LoRA on Kaggle (Apache-2.0) | Relying on seed alone |
| Colour front cover, 2K-4K | Nano Banana Pro / 2.1 at 2K or 4K, or GPT Image 2.6 / 2.5 | klein 4B colour + 4x anime upscaler on runner [tested] | Models capped at 1 MP without upscale |
| Fix one detail on a good page (hand, extra person) | Gemini edit with the page as reference | klein 4B reference edit; or erase with OpenCV | Regenerating the whole page |
| Add a third character into a finished 2-character scene | Gemini / GPT edit | Qwen-Image-Edit 2511 on ZeroGPU or Kaggle | - |
| Background-only or object-only page | Z-Image-Turbo (trial) or klein 4B | - | - |
| Readable text inside the picture | Do not generate it; set type with reportlab | - | Any model's lettering in a kids' book |
| Strong modern-anime look study | Anima or Animagine XL 4.0 with feature tags only | - | Artist/character tags; NoobAI (card bans commercial outputs); Illustrious until licence verified |
| Transparent sticker / RGBA element | Cut out with code from a white-background render | - | Qwen-Image-2.1 (research licence) |

### 8. How to refresh this file (research method)
1. Read the "Important News" list at the top of the stable-diffusion.cpp README: it is the fastest changelog of which new open models are runnable on CPU. `tools/gh_api.py readme leejet/stable-diffusion.cpp`
2. For each new name: open `docs/models/<name>.md` in that repo (component list, steps, CFG), then the model's own Hugging Face card for licence, size, reference limit.
3. Read the LICENSE file itself when the card only shows a short tag; search the text for "commercial", "output", "revenue", "derivative".
4. Estimate CPU fit with the memory rule in section 5, then run the 3-prompt baseline before adopting.
5. Update the tables here, change the "checked" dates, and note what was replaced and why.

## Pitfalls
- Same family, different licence: klein 4B (Apache) vs klein 9B (non-commercial) vs FLUX.3 klein (revenue-capped). File names look alike in a workflow; a wrong download silently changes our legal position.
- A short licence tag can hide a stricter card: NoobAI's tag looks share-alike only, but the card body forbids selling generated images. Read the card body, not just the tag.
- Model cards and mirrors disagree (Illustrious). Only the original publisher's repo counts; mirrors and re-uploads often carry wrong licence tags.
- "Outputs are yours" on a card does not cancel a non-commercial clause on running the model for a paid product. When the two conflict, treat it as not allowed.
- A LoRA or merge inherits the base model's licence. An "Apache" LoRA trained on a non-commercial base is not Apache in practice.
- Quantised re-uploads (GGUF) keep the upstream licence; the converter cannot relax it.
- Tag-trained anime models reproduce existing characters easily when a prompt drifts near a famous design (hair colour + outfit combos). Compare outputs against our own sheets and reject look-alikes.
- Distilled models ignore negative prompts (klein, Z-Image-Turbo, Turbo variants at CFG 1). Say what you want in positive words: "exactly two children", not "no third child".
- Hosted quotas and model versions change silently; a prompt that worked last month may hit a different model. Keep the approved image, not just the prompt.
- ZeroGPU minutes are per account per day, not per Space; one 20B edit call can consume 1-2 minutes.
- Numbers marked "untested" or "approx" in this file are estimates. Do not plan a 30-page batch on them before one real timing run.
- News in this field ages fast: everything here was checked on 2026-11-29 and several facts come from secondary reports (GPT Image 16-reference figure, Kaggle quota).

## Sources
- https://github.com/leejet/stable-diffusion.cpp (README, docs/models/flux2.md, flux3.md, z_image.md, anima.md, qwen_image_edit.md, qwen_image_2.1.md, moss_image.md) — supported models, encoders, steps, GGUF repos; docs/guides/edit.md for `-r` — MIT licence — checked 2026-11-29
- https://huggingface.co/black-forest-labs/FLUX.2-klein-4B — Apache-2.0, 4 steps, about 13 GB VRAM full precision — checked 2026-11-29
- https://bfl.ai/blog/flux2-klein-towards-interactive-visual-intelligence — 4B Apache-2.0, 9B under FLUX Non-Commercial License — checked 2026-11-29
- https://huggingface.co/black-forest-labs/FLUX.2-dev — 32B, FLUX Non-Commercial License; https://bfl.ai/blog/flux-2 — up to 10 references — checked 2026-11-29
- https://bfl.ai/legal/non-commercial-license-terms — output clause, non-commercial definition, filter duty; covers FLUX.1 dev, Kontext dev, FLUX.2 dev — checked 2026-11-29
- https://bfl.ai/blog/flux-3-image-klein — 5.6B, FLUX Kommunity License (under 5M USD revenue), up to 10 references, 16 steps, 8 GB VRAM INT8 — checked 2026-11-29
- https://huggingface.co/Tongyi-MAI/Z-Image — Apache-2.0, 6B, 28-50 steps CFG 3-5, 512-2048 px; Turbo 8 steps no CFG — checked 2026-11-29
- https://huggingface.co/Qwen/Qwen-Image-Edit-2511 — Apache-2.0, 20B, multi-image input, multi-person consistency, 40 steps true CFG 4 — checked 2026-11-29
- https://huggingface.co/Qwen/Qwen-Image-2.1 — Qwen Research License, 7B, up to 10 references, RGBA — checked 2026-11-29
- https://huggingface.co/circlestone-labs/Anima — CircleStone Labs Non-Commercial License plus NVIDIA Open Model License, outputs usable commercially per card, 2B, settings — checked 2026-11-29
- https://huggingface.co/cagliostrolab/animagine-xl-4.0 — CreativeML Open RAIL++-M, commercial use permitted, resolutions, 28 steps CFG 5, stated multi-character and hand limits — checked 2026-11-29
- https://huggingface.co/OnomaAIResearch/Illustrious-XL-v2.0 — card tag creativeml-openrail-m (conflicts with other reports; unverified) — checked 2026-11-29
- https://huggingface.co/Laxhar/noobai-XL-1.1 — fair-ai-public-license-1.0-sd tag; card section "Commercial Prohibition" covers model-generated products; 25-30 steps, CFG 5-6 — checked 2026-11-29
- https://huggingface.co/black-forest-labs/FLUX.2-klein-9B — FLUX Non-Commercial License (own LICENSE.md), filter/review duty — checked 2026-11-29
- https://huggingface.co/lodestones/Chroma — Apache-2.0 — checked 2026-11-29
- https://huggingface.co/neta-art/Neta-Lumina — Apache-2.0, 30 steps CFG 4-5.5 — checked 2026-11-29
- https://huggingface.co/NewBie-AI/NewBie-image-Exp0.1 — Newbie-NC-1.0 weights, non-commercial, 3.5B — checked 2026-11-29
- https://aistudio.google.com/docs/image-generation — Gemini image model ids, reference limits (10 objects + 4 characters; Pro 6 + 5 + 3), 1K/2K/4K, aspect ratios, SynthID — hosted service under Google API terms (terms page not re-read) — checked 2026-11-29
- https://developers.openai.com/api/docs/guides/image-generation — GPT Image 2.6 and 2.5 (Flare/Sunburst), 3840 px per edge, size rules; no reference cap stated, the 16-reference figure is from third-party hosts (fal.ai and others) — hosted service under OpenAI terms (not re-read) — checked 2026-11-29
- https://huggingface.co/docs/hub/spaces-zerogpu — daily ZeroGPU quotas by account tier — checked 2026-11-29
- https://docs.github.com/en/actions/reference/runners/github-hosted-runners — 4 vCPU / 16 GB / 14 GB SSD on public repos, 2 / 8 on private — checked 2026-11-29
- Own production log (Book 2 QC, commit 2442a8a) — klein 4B timings and multi-character failure modes — checked 2026-11-29
