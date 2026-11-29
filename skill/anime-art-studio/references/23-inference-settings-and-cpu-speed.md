# Inference Settings and CPU Speed (every knob, where the minutes go, how to shorten a klein run)
Tags: inference settings, sampling, steps, sampler, scheduler, sigma, flow shift, cfg, guidance, negative prompt, seed, strength, reference cost, tokens, resolution, canvas, house size, batch, vae, preview, taesd, quantisation, q8_0, q4_0, gguf, threads, flash attention, caching, sd-server, timing model, speed, cpu runner, runner lottery, draft, early abort, experiments, matrix, model cache, queue order, minutes per page, gemini settings, gpt image settings, figma tool, run log, reproducibility, stable-diffusion.cpp, flux2 klein
Read this when: you are about to queue klein jobs, choose a size, step count, quantisation or number of references, estimate how long a page will take, plan a batch or a speed experiment, or set size and quality on a hosted model.
Level: 5

## Rules (the short version)
1. Count tokens before queueing: S = max(512, prompt tokens) + (W x H / 256) x (1 + number of references). Four transformer steps are 88-93% of a job and one step costs about 0.0555 x S + 2.09e-6 x S^2 seconds on a median runner. [tested: 29 job logs]
2. Treat every reference image as one more page of work: at 816x1024, 0 / 1 / 2 / 3 references cost about 18 / 37 / 57 / 81 min on a median machine. Send a reference only for a character whose identity that picture needs; backgrounds and props go text-only. [tested; the 3-reference job ran on a fast machine, 48 min at k 0.59]
3. Expect a 2.4x machine lottery: the same page spec took 22 min in one job and 37 min in another. Read the speed index k from the VAE lines (reference-encode seconds / 58.6, or decode seconds / 127) and never compare timings from different jobs without it. [tested]
4. Compare settings as arms of ONE job on one machine, baseline first and last, one variable per arm, fixed spec and seed. [knowledge]
5. Keep klein at `--cfg-scale 1.0 --steps 4 --sampling-method euler` and pass nothing else for sampling: `-n`, `--guidance`, `--img-cfg-scale`, `--flow-shift`, `--scheduler` and `--cache-mode` are each unused, already automatic, or multiply the step cost by 2-3. [tested: embedded program and logs; source: sd.cpp]
6. House canvas: 816x1024 for pages, sheets and backgrounds (the art box is 7 x 8.75 in, 4:5). 832x1072 (file 13) and 832x1088 (file 10) fit a full-page picture we do not print and cost 7-9% more time. Drafts and figure layers: 640x800 or 512x640. [tested for 816x1024; knowledge for the rest]
7. Keep every klein canvas at or below 4300 image tokens (W x H <= 1,100,800 px): above that line the FLUX.2 schedule formula switches. The cover size 1024x1280 samples with mu 1.32, while pages use 2.22 and an 896x1168 cover (the true cover ratio) would use 2.29. [source: BFL and sd.cpp code; no cover has finished yet]
8. House quantisation: transformer Q8_0 (4.30 GB), text encoder Qwen3-4B Q4_K_M (2.50 GB). The GGUF repo we download from holds only Q4_0 and Q8_0, so `"quant": "Q4_K"` ends in a 404; Q4_0 stays unjudged until S1. [tested: every job so far; source: repo file list]
9. Keep the whole prompt (reference note + scene + style block) under 512 Qwen tokens, about 380-400 English words: sd.cpp pads klein text to 512 and never cuts longer text, while the reference pipeline stops at 512. Every Book 2 v1 scene prompt was 581-1010 tokens; v2 prompts are 168-360. [tested: counts in the logs; source: the 512 window]
10. No bare ( ), [ ] or the word BREAK in a prompt for sd-cli: brackets are emphasis syntax, they are removed from the text and the words inside are weighted x1.1 (round) or /1.1 (square). Use commas or dashes, or escape as `\(`. [tested: our bracketed phrase was logged with weight 1.1]
11. Draft first only where pages usually fail: a draft that costs fraction d of a full run pays when the pass rate p is below 1 - d (one step at full size d = 0.31, 512x640 d = 0.4, 640x800 d = 0.6). Sheets and single-character pages go straight to full size. Unproven until S3 and S6. [knowledge]
12. Never cancel a run with jobs in flight just to change a prompt: a job has no checkpoint, and two such cancels threw away 632 of 1,668 draw-minutes (38%). Queue waves of at most 20 targets: sheets, then risky pages, then easy pages. [tested]
13. Do not look for speed in model reuse: weights load in 1-2 s and the prompt encodes in 4-30 s, so sd-server, `-b` batches and embedding caches save about 1%. [tested: logs]
14. Preview to learn, not to wait: `--preview proj` is free (a 102x128 px picture per step), `--preview vae --preview-interval -N` adds one decode (127 s x k). [source: sd.cpp; not run by us]
15. Log per run: release tag and commit, the three model files, size, steps, seed, rng, references (hash and order), prompt tokens, CPU backend variant, k and the phase seconds. Keep the raw PNG untouched: it embeds the exact program that ran. [tested: `dgl` and `parameters` chunks in our raw pages]
16. Reuse a seed for an A/B only when size, steps, references, quantisation, encoder file and sd.cpp release are all identical. [knowledge + source]
17. Leave the CPU runner when the model predicts more than about 60 min at k = 1 (3+ references, a cover with two references, any 16+-step model): hosted model or GPU notebook, file 10 section 6. [knowledge]
18. Hosted: Gemini takes `aspect_ratio` "4:5" and `image_size` "2K" (1856x2304); GPT image takes `size`, `quality` and `complexity`. The Figma `generate_image` tool exposes only the prompt, a width/height hint and the model name, defaults to a GPT model and takes no reference image. [source: official docs; tool schema read, no call made]

## Details

### 1. Where the minutes go (measured)
Evidence: 27 finished draws and 2 cancelled ones of 2026-11-29 (runs 1-7), all klein 4B Q8_0 + Qwen3-4B Q4_K_M, 4 steps, euler, `-t 4`, 816x1024, sd.cpp `master-1154-3d0df00`. Phase seconds come from the `-v` job log: `grep -aE "libggml-cpu|s/it|graph completed|drew "`. This closes the "times not logged" note of file 09 and the "cost per reference not measured" notes of files 12 and 13.

| Phase (log line) | 0 refs (`3/bg`) | 1 ref (scene 8) | 2 refs (scene 3, 894-token prompt) |
|---|---|---|---|
| Load three weight files (`loading tensors completed`) | 1.2 s | 1.2 s | 1.2 s |
| Encode prompt (`computing condition graph completed`) | 6.8 s | 6.9 s | 15.0 s |
| Encode references (`computing vae encode graph completed`) | - | 59.4 s | 59.3 + 57.9 s |
| 4 steps (`N/4 - s/it`, `sampling completed`) | 958 s (239.5 each) | 2000 s (500 each) | 3327 s (832 each) |
| Decode (`computing vae decode graph completed`) | 127.0 s | 127.0 s | 127.4 s |
| Total (`drew ... in`) | 1093 s = 18.2 min | 2195 s = 36.6 min | 3588 s = 59.8 min |

The job adds 55-129 s around sd-cli (median 77 s), mostly the model cache. Memory at this size: 4.1 GB transformer weights + 0.8 / 1.4 / 2.1 / 2.7 GB step buffer for 0 / 1 / 2 / 3 references, 2.7 GB per reference encode, 5.3 GB for the decode: fine on 16 GB, not on the 8 GB laptop.
```
S (tokens per step) = max(512, prompt_tokens) + W*H/256 + n_refs * min(W*H, 1048576)/256
step seconds        = k * (0.0555*S + 2.09e-6*S*S)      # fitted on 2 jobs (0 and 2 refs); 8 more jobs at k~1 land within 2%
reference encode    = k * 58.6 s * ref_pixels/835584     decode = k * 127 s * W*H/835584     prompt = 4-30 s
k (machine index)   = reference-encode seconds / 58.6, or decode seconds / 127 at 816x1024
```
Measured step time / model in 29 jobs (name = the `libggml-cpu-*.so` variant the log says was loaded): 0.57-0.61 (5 jobs, `zen4`), 0.88-0.94 (4, `sapphirerapids`), 0.98-1.02 (10, `zen4`), 1.15-1.28 (9: 7 `haswell`, 1 `zen4`, 1 `icelake`), 1.35 (1, `icelake`); mean 1.00. The VAE-based k predicts that ratio within -10% / +7% in every job, including the cancelled 1024x1280 cover (1543 s per step at 1.26). Why two `zen4` speeds exist is unknown: the log has no CPU model, add `lscpu` to the workflow.

Predicted minutes at k = 1, 4 steps (m = measured; multiply by 0.6 for a lucky machine, 1.3 for an unlucky one):
| Canvas (image tokens) | 0 refs | 1 ref | 2 refs | 3 refs |
|---|---|---|---|---|
| 816x1024 (3264) | 18.2 m | 36.6 m | 57 | 81 (m: 48.4 at k 0.59) |
| 640x800 (2000) | 11.6 | 21.6 | 32.6 | 44.8 |
| 512x640 (1280) | 8.1 | 14.0 | 20.5 | 27.4 |
| 816x1024 with 1 step / 2 steps | 6.3 / 10.2 | 11.5 / 19.7 | 17.4 / 30.7 | 24.2 / 43.1 |
| 896x1168 cover (4088) | 22.8 | 46.7 | 75 | - |
| 1024x1280 cover (5120) | 28.7 | 53.9 | 83.7 | 118 |

Rule of thumb: 1000 tokens (a 512x512 patch) cost 5-7 min per run. Count prompt tokens before queueing: `BOOK_DIR=book2 python3 tools/ci_draw.py --target 9 --models x --sd x --dry-run | wc -w`, times 1.25 (scene 8: 243 words, 298 tokens; five v2 prompts agree within 2%; the dry run leaves its reference crops in `out/`). The exact number is the sum of the `split prompt ... to N tokens` log lines. Other models: only a timing run tells; a first guess is klein time x (parameters / 4B) x (steps / 4) [knowledge].

### 2. What shortens a run (ranked)
| Lever | Effect at k = 1 | Status |
|---|---|---|
| Drop a reference | -18 to -24 min per run at page size | [tested] |
| Give a reference fewer tokens (DGL script, file 13 section 4: start from `docs/dgl/flux2/flux2-klein-4b-edit.dgl`, set width and height, lower the area passed to `fit_reference_area`) | reference at 0.41 MP: 36 -> 27 min; at 0.26 MP: 36 -> 24 min | prediction; identity loss unknown |
| Smaller canvas (references shrink with it automatically) | 640x800 = 0.57-0.64x, 512x640 = 0.36-0.44x | prediction (S3) |
| Fewer steps, drafts only | 1 step = 0.31-0.34x, 2 steps = 0.54-0.56x | prediction (S2, S6) |
| Q4_0 transformer | unknown; the log shows `REPACK = 1`, ggml's packed low-bit kernels | S1 |
| `-t 2` instead of `-t 4`; `--flash-attn auto` (today it is off for VAE and text encoder); FLUX.2 small decoder | unknown; the VAE share is only 6-12% | S7 |
| Download the models instead of restoring the cache | -35 s per job (restore 38-113 s, median 67 s, 48 jobs; download 29-34 s, 5 jobs) | [tested] |
| Prompt at or below 512 tokens | 894 instead of 512 tokens = +5-7% per step | from the fitted model |
| sd-server, `-b`, embedding cache, step cache | 0-1% of runner time | not worth it |

A reference-specific fast path exists upstream (klein 9B "KV": reference keys and values cached after step 1, "up to 2.5 times" faster editing), but only for the 9B weights under the FLUX Non-Commercial License: NOT usable for our books. No 4B version is listed. [source]

### 3. Glossary: every knob, and whether it matters on distilled klein 4B
| Knob (sd-cli flag) | What it does | Matters for us? |
|---|---|---|
| Steps (`--steps`) | number of denoising passes; time is linear in it | YES. 4 is the distilled count [source: model card]. 1-2 are draft candidates, 6-8 unproven at +25% time per step (S2) |
| Sampler (`--sampling-method`) | how each step moves the latent | Keep `euler` (deterministic, the documented choice). Ancestral and SDE samplers add fresh noise every step and belong to many-step models |
| Scheduler, sigmas (`--scheduler`, `--sigmas`) | the noise level each step starts from | Leave on auto: the log says `flux2`, about 1.00, 0.965, 0.902, 0.754, 0 at page size. Three of the four steps start above 90% noise; whether the layout is already fixed after step 1 is S6's question |
| Flow shift (`--flow-shift`) | pushes the schedule toward high noise | Automatic: mu 2.22 from 3264 image tokens and 4 steps (2.05-2.24 across our page and draft sizes and step counts; rule 7 for larger canvases). Do not set |
| CFG scale (`--cfg-scale`) | true classifier-free guidance: a second forward pass with the negative prompt | MUST be 1.0 (the flag's default is 7.0). At 1.0 only the positive branch runs and the `-n` text is never even encoded: our embedded program reads `negative_text = positive_text` [tested] |
| Distilled guidance (`--guidance`, default 3.5) | a number fed INTO guidance-distilled models | No-op: klein 4B has no guidance input (log: `guidance_embed = false`) [tested] |
| "True CFG" | other pipelines' name for cfg > 1 with a real negative (Qwen-Image 4.0, klein BASE 4.0 at 20-50 steps) | Not for the distilled model; it is why base models cost 10-25x more |
| Image guidance (`--img-cfg-scale`) | extra pull toward the reference image | Leave unset (= cfg scale = 1). Any other value runs three predictions per step [source] |
| Seed (`-s`) | picks the starting noise (`--rng cuda` software generator by default) | For A/B and re-rolls; carries no identity (file 12 rule 9). CLI default 42; ours is scene x 101 + 2000 x variant |
| Strength (`--strength` with `-i`) | how far img2img re-noises the input | Coarse: with 4 steps the gentlest level is sigma 0.754, three quarters noise (file 13 rule 10). A gentle refine would need `--sigmas 0.4,0.2,0` (untested) |
| References (`-r`, repeatable) | reference latents join the token sequence on every step | The biggest cost knob: each is rescaled to about the output area (our Kota sheet became 832x1008 for an 816x1024 page) and adds as many tokens as the page |
| Size, aspect (`-W -H`) | pixels in multiples of 16; tokens = W x H / 256 | YES: time is close to linear in tokens |
| Batch (`-b N`) | N images one after another in one process, seeds seed, seed+1, ... | No gain per image; saves only job setup, and wall-clock grows N times |
| VAE, preview decoder (`--vae`, `--preview`, `--taesd`, `--vae-tiling`) | latent to pixels | Decode = 127 s x k. FLUX.2 small decoder (Apache-2.0) claims 1.4x faster decoding: worth 36 s at most, untested. Tiling saves memory, not time |
| Transformer quantisation (GGUF file, `--type`) | bits per weight of the 4B model | Q8_0 is the house file. Q4_0 (2.46 GB): speed and line quality unknown (S1). Transformers tolerate low-bit weights better than conv UNets [source: ComfyUI-GGUF] |
| Text-encoder quantisation (`--llm` file) | bits per weight of Qwen3-4B | Runs once per image, so speed does not matter; it changes how the prompt is understood. Q4_K_M today; Q8_0 (4.28 GB) fits the runner and is an untested adherence experiment |
| LoRA strength (`<lora:name:0.8>` + `--lora-model-dir`) | scales a trained add-on | None in use. On quantised GGUF weights sd.cpp applies it at run time, adding work to every step [source]; file 12 section 6 |
| Threads (`-t`) | CPU threads | We pass 4 (all vCPUs); unset means the physical-core count. Untested (S7) |
| Step caches (`--cache-mode`) | skip steps that changed little | No: they need 4-8 warm-up steps or start at 15% of a long run |

### 4. sd.cpp option map (read at the pinned tag; print `sd-cli --help` after every pin bump)
| Need | Flags | Notes | Read in |
|---|---|---|---|
| Basics | `-W -H` (512), `--steps` (20), `-s` (42; negative = random), `-o`, `-p` or `--prompt-file`, `-r`, `-i --strength --mask` | closes the "flags not re-read" note of file 10 | `examples/common/common.cpp`, `examples/cli/main.cpp` |
| Attention | `--flash-attn on / off / auto`, per module with `,vae=on` | auto = on for CPU. Our `--diffusion-fa` is deprecated (log warning) and means `off,diffusion=on` | `docs/guides/backend.md`, `performance.md` |
| Threads | `-t N` | default = physical cores | `common.cpp`, `src/core/util.cpp` |
| VAE memory | `--vae-tiling`, `--vae-tile-size 256`, `--vae-tile-overlap 0.5` | decode already retries with tiles when an allocation fails | `docs/guides/performance.md` |
| Preview | `--preview none / proj / tae / vae`, `--preview-interval N / -N / 0`, `--preview-path p_%03d.png`, `--preview-noisy`, `--taesd FILE --taesd-preview-only` | shows the denoised estimate; `proj` has a FLUX.2 matrix; `vae` = one full decode per preview | `examples/cli/main.cpp`, `src/dgl/ops/preview.cpp`, `docs/models/taesd.md` |
| Step skipping | `--cache-mode easycache / dbcache / taylorseer / cache-dit / spectrum`, `--cache-option`, `--scm-mask` | for 20+ step runs | `docs/guides/caching.md` |
| Prompt cache | `--conditioning-cache-size` (4) | per process only | `docs/guides/caching.md` |
| Many images per load | `-b N`; `sd-server` (same model flags, 127.0.0.1:1234, `POST /sdcpp/v1/img_gen`, `GET /sdcpp/v1/jobs/{id}` with progress and preview, `POST .../cancel`); `-M dgl --script` | whether `sd-server` is inside our release zip is unverified | `src/api/generation.cpp`, `examples/server/README.md`, `api.md` |
| Weight type | `--type q4_0 ...` (convert at load), `-M convert`, `--linear-type i8` (GPU only) | prefer a published GGUF | `docs/guides/quantization_and_gguf.md`, `int8_convrot.md` |
| What ran | `-M metadata --image raw.png`; `-v`; `--log-level debug` | prints the embedded program without loading a model | `docs/guides/generation_metadata.md` |

### 5. The canvas, settled
| Product | House size | Tokens | Why | Status |
|---|---|---|---|---|
| Interior page, background layer | 816x1024 | 3264 | fills the 7 x 8.75 in art box of `tools/process.py` and `build_interior.py` with 16 px to spare; 5.13x to 600 DPI | [tested: every Book 2 page] |
| Character sheet | 816x1024 | 3264 | 4 of 5 first sheets passed at this size; the sheet feeds every page, do not economise | [tested] |
| Draft of a page | 640x800 (or 512x640) | 2000 / 1280 | exact 4:5; a draft tests the prompt and layout, not the seed | untested (S3) |
| Figure layer of a composite | the figure's box on the page, at least 512x640 | 1280+ | equal pixels per head keep line weights equal (file 13 section 5); 1 reference at 512x640 = 14 min instead of 37 | untested |
| Colour cover on klein | 1024x1280 today (`--cover-size`); proposed 896x1168 | 5120 / 4088 | 896x1168 is the front-with-bleed ratio 0.767, stays under 4300 tokens, costs 20% fewer tokens, and x4 still exceeds 2588x3375 px | no cover has finished |
| Gemini page | `aspect_ratio` 4:5, `image_size` 2K | - | 1856x2304: 2.3x to 600 DPI instead of 5.1x | [source] |

Why not the page ratio: the picture is printed in the art box above the caption, not on the whole 8.5 x 11 page. An 832x1072 image fits that box by height and leaves 0.2 in of white at the sides (832x1088: 0.3 in) while costing 7-9% more time. An exact 4:5 alternative, 832x1040, buys nothing visible.

### 6. Experiments S1-S7 (none has run; fill the table, then promote results to rules)
One job per experiment (or per seed where noted), arms back to back on one machine; setup steps as in `draw.yml`, `timeout-minutes: 350`, upload `exp/`. Fixed specs: `8` (1 character, 1 reference, seed 808), `9` (2 characters, 2 references, seed 909), `3/bg` (no people, no reference, seed 303). Experiment cards, evidence grades and the 3-seed rule for count claims are in file 24; its bench specs B02 and B03 are frozen copies of scenes 8 and 9 and can stand in here. For speed claims this file's method replaces "medians of several jobs": same job, same machine, and k as a cross-check.
```sh
export BOOK_DIR=book2; M=~/models; mkdir -p exp; lscpu | grep -E "Model name|per core" | tee exp/cpu.txt
arm()  { n=$1; shift; python3 tools/ci_draw.py --models $M --sd "$SD_BIN" --out exp/$n "$@" 2>&1 | tee exp/$n.log; }
prep() { python3 -c "import sys; sys.path.insert(0,'tools'); import spec_v2, refs; b=spec_v2.build('$1'); open('exp/p.txt','w',encoding='utf-8').write(b['text']); print(' '.join('-r '+str(p) for p in refs.single_refs(b['ref_ids'],'exp/refs')[0]))"; }
raw()  { n=$1; shift; mkdir -p exp/$n; "$SD_BIN" --diffusion-model $M/flux-2-klein-4b-Q8_0.gguf --vae $M/flux2-vae.safetensors \
  --llm $M/Qwen3-4B-Q4_K_M.gguf --prompt-file exp/p.txt --cfg-scale 1.0 --sampling-method euler --steps 4 -W 816 -H 1024 \
  -t ${T:-4} --diffusion-fa -v -o exp/$n/out.png "$@" 2>&1 | tee exp/$n.log; }
# S1 quantisation, about 1.8 h at k = 1
curl -fL --retry 5 -o $M/flux-2-klein-4b-Q4_0.gguf https://huggingface.co/leejet/FLUX.2-klein-4B-GGUF/resolve/main/flux-2-klein-4b-Q4_0.gguf
arm S1a_q8 --target 8 --quant Q8_0; arm S1b_q4 --target 8 --quant Q4_0; arm S1c_q8 --target 8 --quant Q8_0
# S2 steps: job A about 1.6 h, job B about 2.6 h; both contain 4 steps as the anchor
for s in 1 2 3 4; do arm S2_s$s --target 8 --steps $s; done
for s in 4 6 8;   do arm S2b_s$s --target 8 --steps $s; done
# S3 draft size: one job per SEED in 909 2909 4909, about 1.8 h each
for z in 816x1024 640x800 512x640; do arm S3_${SEED}_$z --target 9 --seed $SEED --size $z; done
# S4 reference count, about 3.2 h; needs the scratch book described below
for r in 0 1 2 3; do BOOK_DIR=exp_book arm S4_r$r --target 91$r --seed 1010; done
# S5 three seeds in one process (808, 809, 810) against three separate jobs: raw S5_s808 -s 808 $R, ...
R=$(prep 8); raw S5_batch -s 808 -b 3 $R
# S6 previews at every step; repeat with -s 2909
R=$(prep 9); raw S6_vae -s 909 $R --preview vae --preview-interval 1 --preview-path "exp/S6_vae/p_%03d.png"
raw S6_proj -s 909 $R --preview proj --preview-interval 1 --preview-path "exp/S6_proj/p_%03d.png"
# S7 free flags on the text-only spec, about 18 min per arm (the last flash-attention flag on the line wins, per backend.md)
prep 3/bg > /dev/null; raw S7a -s 303; T=2 raw S7b_t2 -s 303; raw S7c_fa -s 303 --flash-attn auto; raw S7d -s 303
```
| ID | Question | What to read |
|---|---|---|
| S1 | Does Q4_0 change speed or line quality? | seconds per step; line numbers; faces and hands side by side |
| S2 | Are 1-3 steps usable as drafts; do 6-8 steps repair hands or lines? | same head count and layout as 4 steps?; line numbers |
| S3 | Does a low-res draft predict the count, role and leak failures of the full page? | gate codes per arm; how often draft and full page agree |
| S4 | What does each reference buy? Four copies of spec 10 as scenes 910-913 in `exp_book/story/scenes_v2.json`, with `"ref": false` on 3, 2, 1, 0 named characters and the matching "from image N" words removed; `exp_book/story/refs.json` = `{"inherit": "../../book2/story/refs.json"}` | identity of each character against its sheet; seconds per step |
| S5 | Is one process for several seeds cheaper, and is seed 809 the same picture both ways? | runner seconds, wall-clock, pixel difference |
| S6 | From which step are head count and layout final? Decides early abort and the one-step draft | first step whose preview matches the final; extra seconds |
| S7 | Do `-t 2` or `--flash-attn auto` change speed or pixels? | seconds per step, decode seconds |

Read-out per arm: `python skill/anime-art-studio/scripts/lineart.py check exp/S1b_q4/scene_08.png --dpi 117` (816 px = 7.0 in, so the numbers come out in page inches and points), `grep -aE "libggml-cpu|s/it|graph completed|drew " exp/S1b_q4.log`, then the gate of file 17.

| Arm | k | s per step | total s | line pt | grey | solid in2 | gate codes | same count + layout as baseline? |
|---|---|---|---|---|---|---|---|---|
| S1a_q8 / S1b_q4 / S1c_q8 | | | | | | | | |
| S2_s1 / s2 / s3 / s4 | | | | | | | | |
| S2b_s4 / s6 / s8 | | | | | | | | |
| S3 816x1024, seeds 909 / 2909 / 4909 | | | | | | | | |
| S3 640x800, same seeds | | | | | | | | |
| S3 512x640, same seeds | | | | | | | | |
| S4_r0 / r1 / r2 / r3 | | | | | | | | |
| S5_batch / S5_s808 / s809 / s810 | | | | | | | | |
| S6_vae steps 1-4 / S6_proj steps 1-4 | | | | | | | | |
| S7a / S7b_t2 / S7c_fa / S7d | | | | | | | | |

Draft arithmetic to apply once S3 and S6 are in: going straight to full size costs F / p per approved page; drafting costs d x F / p + F, so it wins when d < 1 - p. At p = 0.2 a 512x640 draft (d = 0.36 with 2 references) cuts the cost per approved page by 44%; at p = 0.8 it adds 16%. A draft at another size is a different picture: it tests the prompt. Only a same-size, same-seed draft (1 step, or a step preview) tests the seed.

Early abort, once S6 names the step to trust (sketch for `tools/ci_draw.py`, untested). A check can be automatic only where counting is easy, e.g. a figure layer on white (separate ink blobs = figures); a full scene needs eyes, so there use a separate one-step draft job instead.
```python
p = subprocess.Popen(cmd + ["--preview", "proj", "--preview-interval", "1", "--preview-path", str(out / f"{name}_p%03d.png")])
while p.poll() is None:                                   # preview files are numbered from 000 = after step 1
    time.sleep(20); f = out / f"{name}_p000.png"
    if f.exists() and not looks_right(f, expected_figures):
        p.terminate(); sys.exit(f"aborted {name} after step 1")   # saves 3 of the 4 steps
```

### 7. Batch planning
- Limits [source]: 256 jobs per matrix, 20 concurrent jobs on the Free plan (our `max-parallel: 20`), 6 h per job (workflow timeout 240 min), 50 re-runs per run, standard runners free on public repositories. More in file 16 section 4.
- Model cache [tested]: the Q8_0 set is a 6.5 GB cache that restores slower than a fresh download (section 2). The repository limit is 10 GB and unused entries go after 7 days [source], so a second quantisation set (about 5.3 GB) would push the first one out: download the extra file instead.
- Order of a wave (20 targets or fewer): (1) sheets, they gate every page; (2) risky pages as drafts: 2+ named characters, props changing hands, 2 references; (3) full-size runs of the drafts that passed, plus easy pages, backgrounds and layers. Seeds per risk: file 16 section 4.
- Wall-clock is not the limit: 30 one-reference pages are about 18 runner-hours but two waves of 40-50 min. The limit is the pass rate, so track minutes per approved page = all draw-minutes (drafts, failures, cancelled jobs) / pages that passed the gate. Book 2 on 2026-11-29: 1,668 minutes inside the Draw step over all 7 runs, sheets and cancelled jobs included (Actions step timings; the 613 min in file 24 counts only attempts recorded in the manifest), 0 gate-approved scene pages, 4 of 5 first sheets usable.
- Composite pages: scene 3 as background + 3 figure layers costs 18 + 37 + 57 + 57 = 169 min at page size, about 98 min with layer canvases (512x640 single, 640x800 pair). [prediction]
- Move a job off the CPU runner when section 1 predicts more than 60 min at k = 1, when a model needs 16+ steps, or for any training: file 10 section 6.

### 8. Hosted settings (official docs only)
| Setting | Gemini image API | GPT image API | Figma `generate_image` tool |
|---|---|---|---|
| Size | `response_format.image_size`: "512px" (3.1 Flash only), "1K" (default), "2K", "4K"; uppercase K | `size`: 1024x1024, 1536x1024, 1024x1536, `auto`, or any WxH in multiples of 16, edge <= 3840, ratio 1:3 to 3:1, 655,360-8,294,400 px (above 2560x1440 experimental on 2.5) | `width`, `height` up to 2048 only pick the nearest supported ratio; real pixels may differ |
| Aspect | `response_format.aspect_ratio`: 4:5, 3:4, 2:3, 1:1 and others (14 ratios on 2.1 and 3.1 Flash, 10 on Pro); none given = follows the input image, else 1:1 | through `size` | through width and height |
| 4:5 pixels | 464x576 (512px), 928x1152 (1K), 1856x2304 (2K), 3712x4608 (4K) | e.g. 1024x1280, 1536x1920 | reported in the result |
| Quality | no quality knob; `thinking_level` (2.1: minimal / medium / high; 3.1 Flash: minimal / high) | `quality` low / medium / high / xhigh / max / auto; `complexity` low / medium / high (default high) | hidden |
| Reference slots | 2.1 and 3.1 Flash: 10 objects + 4 characters; Pro: 6 + 5 + 3 style, 14 in total; Lite: not for several references | several input images per edit, no cap stated; `input_fidelity` is documented only for the older GPT-Image-2, where it is fixed high | none: text only |
| Seed, negative prompt, steps | not on the page | not on the page | none |
| Model | five ids, file 10 section 2 | 2.5 / 2.6 Flare and Sunburst | `model`: `gemini-3.1-flash-image`, `gemini-3.1-flash-lite-image`, `gpt-image-2.5-flare` (the default), `gpt-image-2.5-sunburst` |

- Through the Figma tool always name the model, ask for 1600 x 2000 (4:5) and log the model and pixel size the result reports. Each call spends Figma AI credits.
- The sheets-as-references recipes of files 10-12 cannot run through this tool. Routes that carry images (a Weave model run after reading its contract with `weave_find_model`, or the API) cost credits and need the owner's OK. [unverified]
- No hosted seed: the approved image file is the only record. Gemini's 512px tier is the cheap draft (747 output tokens against 1120 / 1680 / 2520).

### 9. Run log and seed comparability
`tools/ci_draw.py` writes target, seed, size, quant, steps, seconds, mode, refs and prompt; `manifest.json` keeps only seed, seconds, refs and run. Add, all readable from the log or the workflow:
| Field | Source |
|---|---|
| `sd_release`, `sd_commit` | `SD_RELEASE`; log line `commit 3d0df00` |
| model file names with size or sha256 | the command, `ls -l ~/models` |
| `sampler`, `scheduler`, `cfg`, `rng`, `threads`, `flash_attn` | command and embedded program (`euler`, `flux2`, 1.0, `cuda`, 4, `off,diffusion=on`) |
| references: name, sha256, order, encoded size | `refs_<name>/`; program line `tensor::interpolate(..., size = [832, 1008])` |
| `prompt_tokens` | sum of the `split prompt ... to N tokens` lines |
| `backend`, `region`, CPU model | `libggml-cpu-<variant>.so`, `Region:`, `lscpu` |
| `t_text`, `t_enc[]`, `t_step[]`, `t_decode`, `k` | phase lines of section 1 |
| run, job, attempt, exit code; verdict and codes | Actions context; file 16 section 6 |

The raw PNG is the ground truth: `Image.open(p).text["dgl"]` (Pillow) or `sd-cli -M metadata --image p.png` returns the program with paths, seed, steps, scheduler and the full prompt. Cleaned 1-bit files and re-saved sheets have lost it.

| What changed | What the same seed gives |
|---|---|
| nothing | the same picture (identical pixels expected; across machine classes unverified, the S2 anchor arms test it) |
| prompt wording only | same noise, related layout: the valid A/B |
| steps | same noise, another schedule: related layout, other detail |
| width or height | another noise shape: a different picture |
| reference set, order or crop | a different picture |
| quantisation of transformer or text encoder | similar layout expected, details differ (S1) |
| sd.cpp release, sampler, scheduler, `--rng` | assume different until re-tested |
| `-b` index | seed + i, which is not our scene x 101 + 2000 x variant scheme |

### 10. Keeping this file true
1. After every pin bump: `python scripts/gh_api.py file leejet/stable-diffusion.cpp docs/guides/performance.md` (also `backend.md`, `caching.md`, `sampling.md`, `examples/common/common.cpp`), and diff the flags of section 4 against `sd-cli --help` in a job log.
2. After every batch: pull the phase lines of each job log (section 1), compute measured step time / model, and refit the two constants from one job without and one with two references at k near 1 when the ratio drifts past 10%.
3. Every 3 months, or when a hosted result surprises: re-read the two hosted pages of section 8 and the tool's parameter list.
4. When an S experiment finishes: fill its row, then move the result into the rules here and into the file that owns the topic (09 for lessons, 10 for models, 13 for sizes), with the image ids file 24 asks for.

## Pitfalls
- Forgetting `--cfg-scale 1.0`: the default 7.0 adds a negative pass to every step (double time) on a model distilled without it.
- Reading "8~2 was faster than 8" as a setting effect: it was the machine (k 0.59 against 1.0). Check k first.
- Cancelling a run to fix one prompt: every in-flight job is lost. Let running jobs finish or cancel before they start.
- A prompt over 512 tokens passes silently: sd.cpp does not cut it. Count the words of a dry run (x 1.25) before queueing and read the `split prompt` lines of the job log afterwards.
- Brackets vanish: "Kota (spiky crest, headband) hugs the ball" reaches the model as "Kota spiky crest, headband hugs the ball" with extra weight. Files 09, 11 and 16 show bracketed examples, and the builders themselves emit brackets (`ref_note` in `tools/spec_v2.py`, `NOTES` in `tools/ci_draw.py`): use commas for sd-cli. Whether the x1.1 weight helps or hurts on klein is untested.
- Asking for `Q4_K`, or caching two quantisation sets: 404 in the first case, cache thrash above 10 GB in the second.
- Shrinking a reference file to save time: sd.cpp rescales every reference to the output area. Only fewer references, a smaller canvas or a DGL script help.
- Expecting gentle img2img from a 4-step model: the lowest re-noise level is three quarters noise.
- A cover at 1024x1280 with two references: 84 min at k = 1, a different sigma regime, and a decode buffer near 8 GB (estimate).
- Using a tiny autoencoder for the final decode: saves at most 6% and softens lines. Previews only.
- More steps as a quality dial: +8 min per extra step with one reference, and no evidence yet (S2).
- `-b` batches in production: three pages share one machine's luck and finish three times later.
- The Figma tool's default model is a GPT model: name the model on every call, and remember it cannot take our sheets.

## Sources
- https://github.com/leejet/stable-diffusion.cpp at release `master-1154-3d0df00` (identical to master on 2026-11-29 by GitHub compare) — option tables (`examples/common/common.cpp`, `examples/cli/main.cpp`, `examples/cli/README.md`), `docs/guides/performance.md`, `backend.md`, `caching.md`, `sampling.md`, `quantization_and_gguf.md`, `int8_convrot.md`, `generation_metadata.md`, `edit.md`, `docs/models/flux2.md`, `taesd.md`, `lora.md`, `examples/server/README.md`, `api.md`, `recipes/flux2-klein-4b.json`; source: `src/api/generation_image.cpp` (reference rescale), `generation_program.cpp` (negative prompt only encoded when cfg is not 1), `generation.cpp` (batch seed + i), `src/dgl/ops/predictor.cpp` (cfg 1 = positive branch only; image guidance = three branches), `src/dgl/ops/preview.cpp`, `src/conditioning/conditioner.hpp` (klein: pad to 512, no cut, layers 9/18/27), `src/core/util.cpp` (bracket emphasis, physical cores), `src/runtime/denoiser.hpp` (FLUX.2 schedule) — MIT — checked 2026-11-29
- https://github.com/black-forest-labs/flux2 (`src/flux2/sampling.py`) — schedule formula with the switch above 4300 image tokens — code Apache-2.0 — checked 2026-11-29
- https://huggingface.co/black-forest-labs/FLUX.2-klein-4B — 4 steps, guidance 1.0, `Flux2KleinPipeline` — Apache-2.0, commercial use allowed — checked 2026-11-29
- https://huggingface.co/leejet/FLUX.2-klein-4B-GGUF — only `flux-2-klein-4b-Q4_0.gguf` (2,460,378,560 B) and `-Q8_0.gguf` (4,300,629,440 B) — tagged Apache-2.0 — checked 2026-11-29
- https://huggingface.co/unsloth/Qwen3-4B-GGUF — Q4_K_M 2,497,281,312 B, Q8_0 4,280,405,792 B — Apache-2.0 — checked 2026-11-29
- https://huggingface.co/Comfy-Org/flux2-klein-4B — `split_files/vae/flux2-vae.safetensors` — tagged Apache-2.0 — checked 2026-11-29
- https://huggingface.co/black-forest-labs/FLUX.2-small-decoder — drop-in decoder, about 1.4x faster and smaller, encoder unchanged — Apache-2.0 — checked 2026-11-29, untested
- https://huggingface.co/black-forest-labs/FLUX.2-klein-9b-kv — cached reference keys and values, "up to 2.5 times" faster editing — FLUX Non-Commercial License: NOT for commercial work — checked 2026-11-29
- https://huggingface.co/docs/diffusers/main/en/api/pipelines/flux2 — `max_sequence_length` 512, text layers (9, 18, 27), guidance ignored for step-distilled models, FlowMatchEulerDiscreteScheduler, KV pipeline — diffusers is Apache-2.0 — checked 2026-11-29
- https://github.com/city96/ComfyUI-GGUF — README: transformer models suffer less from quantisation than conv UNets; separate quantised text-encoder loader; LoRA on GGUF experimental — Apache-2.0 — checked 2026-11-29
- https://aistudio.google.com/docs/image-generation — `aspect_ratio`, `image_size`, pixel and token tables, reference limits, `thinking_level`, default behaviour — hosted service terms — checked 2026-11-29
- https://developers.openai.com/api/docs/guides/image-generation — `size` rules, `quality`, `complexity`, `n`, `partial_images`, formats, "up to 2 minutes" — hosted service terms — checked 2026-11-29
- https://docs.github.com/en/actions/reference/limits , https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching , https://docs.github.com/en/billing/concepts/product-billing/github-actions — 6 h per job, 256 matrix jobs, 20 concurrent jobs, 10 GB cache, 7-day eviction, free standard runners on public repositories — checked 2026-11-29
- Figma `generate_image` tool definition as offered in this workspace (parameters and model list read; no image generated) — checked 2026-11-29
- Own evidence — job logs and step timings of Actions runs 1-7 (29 jobs with step times, 48 cache restores), `book2/pages/raw/manifest.json`, the `dgl` and `parameters` text chunks of `book2/pages/raw/scene_08.png`, `tools/ci_draw.py`, `tools/refs.py`, `tools/spec_v2.py`, `tools/process.py`, `tools/build_interior.py`, `tools/build_cover.py`, `.github/workflows/draw.yml` — checked 2026-11-29
