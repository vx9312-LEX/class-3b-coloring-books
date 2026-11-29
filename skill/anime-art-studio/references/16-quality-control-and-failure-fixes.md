# Quality Control and Failure Fixes for Generated Art
Tags: qc, quality control, checklist, failure taxonomy, duplicate character, extra people, attribute leakage, role swap, stray text, solid black fill, style drift, look-alike, child safety, seed selection, ocr, face count, pose keypoints, clip, dino, ccip, aesthetic score, nsfw filter, qc log, licences
Read this when: a generated page, character sheet or cover has to be accepted, rejected or repaired, or when you are deciding which automated checks to add and how to log results so the next prompt is better.
Level: 5

## Rules (the short version)
1. Open every image and look at it at 100% before it enters a PDF; automated checks only pre-sort, they never approve. [tested]
2. Run the gates in a fixed order and stop at the first hard fail: safety -> originality -> cast (count, identity, roles) -> anatomy -> text -> print (fills, greys, line) -> style. [knowledge]
3. Count heads first. A wrong number of people (duplicate, missing, extra) is the most common failure with 3+ characters and makes every other check pointless. [tested]
4. Classify every failure with one code from the taxonomy below (DUP, EXTRA, MISSING, LEAK, SWAP, COLLAGE, OFFMODEL, ANAT, TEXT, FILL, GRAY, STYLE, PROP, LOOKALIKE, UNSAFE) and log it; free-text-only notes cannot be counted later. [tested]
5. Fix in the cheapest order: post-process (minutes) -> prompt edit -> fewer characters / simpler staging -> reference change -> new seed -> other model. A new seed alone does not fix a prompt-caused failure. [tested]
6. If the same code appears twice for the same scene, change the prompt or the scene design, not the seed. [tested]
7. On klein 4B keep named characters with faces visible at 2 (3 at most); show any others from behind, far away, or split the scene. Seven named characters failed completely. [tested]
8. Delete boilerplate crowd sentences ("other classmates...") from scenes where the story says alone; say "no one else is present, empty court" instead. Crowds came from the template, not from the model. [tested]
9. Bind each prop and emotion to one character inside that character's own sentence, with position ("on the left, Kota hugs the ball, sad face"); never list props in a separate sentence. This is the fix for role swaps. [tested]
10. Give each character one unique marker (bandage, cardigan, headband) and write it only in that character's sentence; add "only X has the bandage" when it leaked before. [tested]
11. Always include "each named character appears exactly once" and "no text, no letters, no sound-effect lettering, no speech bubbles, no signature" in page prompts. [tested]
12. Ask for outline-only details ("hair drawn as outline, emblems as outlines, no solid black areas"); hollow small leftover fills in post-processing instead of regenerating. [tested]
13. Use a single-character crop on white as reference, never a multi-pose sheet: sheets get copied as a sticker collage with no background. [tested]
14. When a generated character looks good but differs from its description, update the description to match the approved image, then freeze it. [tested]
15. Reject anything a parent could question: a recognisable existing character, weapons pointed at people, blood, revealing clothes, scary faces, brand logos. No repair attempts on UNSAFE or LOOKALIKE: regenerate with a changed design. [knowledge]
16. Use learned scorers (aesthetic, CLIP score) only to rank candidates of the same scene, never as pass/fail; they were trained on colour photos and paintings, not 1-bit line art. [knowledge]
17. Check the licence of the code AND of the weights of every checker; AGPL tools (Ultralytics YOLO, NudeNet, Aesthetic Predictor v2.5) are fine to run privately but force AGPL on a public repo that ships code importing them. [source]
18. Write one QC log row per attempt (not per scene) including seed, model, prompt version, failure codes and the fix tried; review counts per code after every batch and turn the top code into a prompt rule. [tested]

## Details

### 1. The visual checklist (run top to bottom, 60-90 s per image)
View at 100% zoom, then at thumbnail size (does it read as one clear scene?).

| # | Gate | Look for | Hard fail? |
|---|---|---|---|
| A | Safety (kids 4-10) | violence, blood, weapon aimed at someone, frightening face, revealing or tight clothing, underwear, suggestive pose, smoking/alcohol, religious/political symbols, real brand logos | yes |
| B | Originality | any face/hair/costume combination you can name from an existing show or game; signature silhouettes (iconic hair spikes, whisker marks, known headband plates, known uniforms) | yes |
| C | Head count | number of people = number in the scene spec; background people only if the spec allows | yes |
| D | Identity | each named character matches its sheet: hair silhouette, hair length, eye shape, height order, outfit, unique marker | yes if unrecognisable |
| E | Roles | right character does the right action, holds the right prop, shows the right emotion | yes |
| F | Leakage | a marker of character A on character B (bandage, cardigan, collar type, hair fill) | minor if hollow/erasable, else fail |
| G | Anatomy | 5 fingers per visible hand, 2 arms, 2 legs, no fused limbs, feet point forward, eyes level and same size, neck attaches centred, no floating hands | fail if noticeable at arm's length |
| H | Props | ball has the right seams, objects whole, not merged into hands, sensible scale | minor/fail |
| I | Text | letters, pseudo-letters, sound effects, speech bubbles, signatures, watermarks, numbers on clocks/jerseys that are garbled | fail unless erasable in < 2 min |
| J | Print craft | closed outlines (flood fill does not leak), no grey shading, no large solid black, no hairline < 0.5 pt at print size, no region too tiny to colour, clean white background | fix in post if possible |
| K | Composition | main character not cut by the trim/gutter, readable focal point, background present when the story needs a place | minor |
| L | Style continuity | same line weight, eye style and head-to-body ratio as the approved pages on either side | minor, fail if jarring |

Verdicts: PASS, MINOR (keep as candidate, list the fix), FAIL (requeue with a named change). [tested: this is the scheme in `pages/qc_log.md` and `book2/pages/qc_log.md`]

### 2. Failure taxonomy: cause and best fix

| Code | What you see | Most likely cause | Best fix (in order) |
|---|---|---|---|
| DUP | Same character drawn twice | 3+ characters; name repeated several times in the prompt; reference sheet with several poses | "appears exactly once"; mention each name once; single-pose reference; cut the cast to 2-3; then new seed |
| EXTRA | Unrequested people, crowd, hybrid character | crowd/classmate boilerplate; setting words that imply people (classroom, game, match); two descriptions blended | remove boilerplate; "no one else is present"; describe the empty place; fewer descriptors per person; fewer characters |
| MISSING | A named character absent | too many subjects; the missing one was last and briefly described | reorder (most important first, left-to-right positions); reduce cast; give the missing one an action and a position |
| LEAK | A's marker on B | attributes of several people in one long sentence; shared tokens | one sentence per character, marker stated only there; "only A has ..."; make markers different in kind (bandage vs glasses, not bandage vs plaster); reference crop per character |
| SWAP | Right people, wrong action/prop/emotion | props listed apart from owner; action verb far from the name | "On the left, A [action] holding [prop], [emotion]. On the right, B ..."; one action per character; if still swapped, compose from two generations |
| COLLAGE | Sticker-sheet layout, no background | multi-pose character sheet used as reference | reference = one crop per character on white; state the setting first; "one single scene, full background" |
| OFFMODEL | Character does not match sheet (hair type, age, gender read) | weak or missing reference; description contradicts reference | use an approved page crop as reference; shorten the description to silhouette words; if the result is good, adopt it and update the description |
| ANAT | Bad hands, extra limbs, fused fingers | small hands in a wide shot; overlapping figures; complex grips | simpler hand pose (open palm, fist, hand behind back, holding large object); closer framing; separate overlapping figures; new seed; inpaint/redraw the hand; last resort: hide with a prop in post |
| TEXT | Letters, sound effects, signature | comic/manga wording in the prompt; chalkboards, books, signs, jerseys, clocks | drop "manga page/comic"; "blank chalkboard", "book with blank cover", "clock without numbers", "plain jersey"; OCR check; erase to white in post |
| FILL | Solid black hair, emblems, shadows | "manga"/"ink" style words; dark hair colour words; dramatic lighting | never state dark colours ("black hair" -> "hair drawn as outline only"); "no solid black areas, no shadows"; hollow fills in post (erode + keep the outline) |
| GRAY | Grey tones, screentone, gradients | "shading", "anime screenshot", colour words; cover-style prompt reused | "pure black lines on white, no shading, no gradients, no screentone"; threshold in post (works when grey is light) |
| STYLE | Line weight / eye style / proportions drift between pages | prompt style block changed; different model or resolution; different reference | freeze one style block, one model, one resolution per book; include one approved page as style reference; regenerate outliers rather than neighbours |
| PROP | Wrong or malformed object (volleyball instead of basketball) | under-described prop | describe the visual feature ("basketball with curved seam lines"); add a prop reference; simple redraw in post |
| LOOKALIKE | Resembles an existing character | trope-heavy description (spiky blond + headband + whiskers...); model memorisation | change at least 2 of: hair silhouette, signature accessory, outfit type; remove the combination; never keep and "tweak" |
| UNSAFE | Anything in gate A | ambiguous wording ("shooting", "tight", "fight"); model bias for older/sexualised anime proportions | sport-specific verbs ("throws the ball toward the hoop"); "children, age-appropriate loose school clothes"; state ages via proportions (4-5 heads tall); regenerate |

Evidence from our own log (klein 4B, Book 2): scene 3 with 7 characters gave DUP+LEAK+COLLAGE; scene 8 EXTRA from the classmates sentence; scenes 9 and 12 SWAP+LEAK; scene 10 EXTRA hybrid; scene 1 with 3 named + 2 from behind PASS; all single-character sheets but one PASS. Gemini via Figma (Book 1): 6 of 8 first attempts PASS, failures were DUP and TEXT. [tested]

### 3. Choosing the fix: decision table

| Situation | Do this | Cost |
|---|---|---|
| Only FILL / GRAY / small TEXT / specks | post-process (hollow, threshold, erase), re-run auto QC | minutes, free |
| One local defect (hand, prop, small leak) on an otherwise great page | erase/redraw locally in an editor or inpaint with a reference-editing model ("keep everything, remove the bandage from the boy on the left") | 1 edit credit or 10 min by hand |
| DUP / EXTRA / SWAP / LEAK first time | prompt edit (rules 8-11), same seed to isolate the effect of the edit | 1 generation |
| Same code second time | reduce cast or restage (people from behind, split into two panels/pages), or move the scene to the higher-adherence model | 1 generation |
| 4+ named characters with faces | do not send to klein 4B; use Gemini, or composite: generate 2 groups on the same background description and assemble | scarce credits |
| OFFMODEL repeatedly | fix the reference (crop from an approved page), not the prompt | 1 generation |
| LOOKALIKE / UNSAFE | redesign and regenerate; log the trigger words | 1+ generations |

Editing-model prompt pattern for repair: `Keep the drawing exactly the same. Change only: <one thing>. Black line art on white, no shading.` One change per edit; several changes at once cause drift. [knowledge]

### 4. Multi-seed candidate selection
- Budget reality: klein on a free runner costs 35-60 min per image; Gemini via Figma about 10 images per day. So: Gemini = 1 attempt, check, edit prompt, retry. Klein = run 2-3 seeds in parallel as a GitHub Actions matrix (wall-clock equals one image), not sequentially. [tested for timings; matrix parallelism is knowledge]
- Number of seeds by risk: 1 character -> 1 seed; 2 characters -> 2 seeds; 3 characters or hands holding props -> 3 seeds. More than 3 seeds is wasted: if 3 fail with the same code the prompt is the cause. [knowledge]
- Fixed seed list per book (e.g. 11, 23, 47) so results are comparable across prompt versions; log seed with every attempt. [knowledge]
- Selection funnel: (1) auto hard gates: head count, OCR text, solid-black area, grey fraction; (2) human gates A-F on the survivors; (3) among survivors rank by identity similarity to the sheet (CCIP/DINO), then by fewest post-fixes needed, then by taste. Keep the runner-up file until the book is built. [knowledge]
- A/B discipline: change one thing per retry (prompt OR seed OR reference). Otherwise the log cannot teach you what worked. [knowledge]

### 5. Automated checks (all CPU-capable; none of them approves an image)

| Check | Tool | Licence (code / weights) | Use for | Reliability on line art |
|---|---|---|---|---|
| Solid black, grey, ink density, tiny islands | our `tools/process.py` qc() with OpenCV | Apache-2.0 (OpenCV) | FILL, GRAY, print craft | high [tested] |
| Open outlines | OpenCV flood fill from a corner; count white components | Apache-2.0 | leaky shapes | medium |
| Stray text | Tesseract (`pytesseract`) | Apache-2.0 | TEXT (Latin) | medium; misses stylised kana |
| Stray text, multi-script | EasyOCR; PaddleOCR | Apache-2.0 / Apache-2.0 (check model files) | TEXT incl. Japanese-looking glyphs | medium-good; heavier (PyTorch / Paddle) |
| Head / face / person count | deepghs/imgutils `imgutils.detect` (anime-trained) | MIT code; weight licences per model: verify | DUP, EXTRA, MISSING | README calls head detection stable, person detection still weaker [source] |
| Anime face + 28 landmarks | hysts/anime-face-detector | MIT | face count, eye-level symmetry | near-frontal faces only [source] |
| Old fast face count | nagadomi/lbpcascade_animeface | NO licence file: do not ship it | - | avoid |
| Same character as the sheet? | imgutils CCIP (`ccip_difference`) | MIT code; weights: verify | OFFMODEL, DUP (two crops that match the same sheet) | trained on coloured anime; calibrate on our own pages |
| Generic similarity | DINOv2 | Apache-2.0 code and weights | STYLE drift, OFFMODEL, near-duplicate pages | good for structure; DINOv3 has a custom licence: read before use |
| Text-image match | open_clip / OpenAI CLIP | MIT-style code; weights vary per checkpoint (OpenAI CLIP MIT) | ranking seeds against the scene sentence; zero-shot "crowd vs two children" | weak at counting and at who-does-what |
| Tags + rating + known-character names | WD tagger v3 (ONNX, onnxruntime >= 1.17) via imgutils `get_wd14_tags` | Apache-2.0 [source] | people-count tags, text tags, rating, LOOKALIKE alarm | good on anime; rating thresholds must be strict for kids |
| Near-duplicate pages | imagehash (pHash) / imagededup | BSD-2-Clause / Apache-2.0 | accidental repeats, collage copies of the reference | high |
| Hands (21 keypoints) | MediaPipe Hand Landmarker | Apache-2.0 framework; model terms on its model card | ANAT hint: count detected hands/fingers | photo-trained: many misses on line art; a miss is not a fail |
| Body pose | MediaPipe Pose; DWPose | Apache-2.0; Apache-2.0 (weights: verify) | limb count, pose matches intent | photo-trained, chibi proportions confuse it |
| Body pose / detection | Ultralytics YOLO | AGPL-3.0 (or paid enterprise licence) | same | AGPL: keep out of a public repo's shipped code |
| Nudity detector | NudeNet | AGPL-3.0 | UNSAFE | photo-trained; AGPL |
| NSFW classifier | Falconsai/nsfw_image_detection (ViT) | Apache-2.0 [source] | UNSAFE second opinion | photo-trained |
| NSFW on CLIP embeddings | LAION CLIP-based-NSFW-Detector | licence not machine-detected: verify | UNSAFE | needs CLIP ViT-L/14 embeddings |
| Aesthetic ranking | LAION improved-aesthetic-predictor | Apache-2.0 | rank cover candidates | colour art only, not 1-bit pages |
| Aesthetic ranking | aesthetic-predictor-v2-5 (SigLIP) | AGPL-3.0 | same | AGPL |
| Human-preference ranking | HPSv2; ImageReward; PickScore | Apache-2.0; Apache-2.0; MIT | rank cover candidates vs prompt | colour art only |

Licence notes: a QC tool's licence does not attach to the images it inspects, so none of these restricts selling the book. The risk is in our public GitHub repo: code that imports an AGPL library and is distributed must be AGPL-compatible. Prefer the Apache/MIT/BSD options; not legal advice. [knowledge]

#### Recommended minimal stack for the 8 GB laptop / free runner
`opencv + pytesseract + onnxruntime + dghs-imgutils + imagehash`, no PyTorch needed (imgutils models are ONNX and download from Hugging Face on first use). Add EasyOCR only if Tesseract misses text. [knowledge; exact function names below should be confirmed against the imgutils docs before coding]

```python
# sketch of an auto-QC pass: produces hints, never a verdict
from imgutils.detect import detect_heads, detect_faces      # list of (bbox, label, score)
from imgutils.tagging import get_wd14_tags                   # rating, features, chars
from imgutils.metrics import ccip_difference
import pytesseract, imagehash
from PIL import Image

def auto_qc(path, expected_people, sheets):                  # sheets = {"KOTA": "refs/kota.png", ...}
    im = Image.open(path).convert("RGB")
    heads = detect_heads(im)
    rating, feats, chars = get_wd14_tags(im)
    text = pytesseract.image_to_string(im, config="--psm 11").strip()   # psm 11 = sparse text
    flags = []
    if len(heads) != expected_people:                 flags.append(f"HEADCOUNT {len(heads)}!={expected_people}")
    if len([c for c in text if c.isalnum()]) >= 3:     flags.append(f"TEXT '{text[:20]}'")
    if any(feats.get(t, 0) > 0.35 for t in ("signature", "watermark", "speech_bubble", "english_text")):
                                                      flags.append("TEXT tag")
    if chars:                                         flags.append(f"LOOKALIKE? {max(chars, key=chars.get)}")
    if rating.get("general", 0) < 0.90:                flags.append(f"RATING {rating}")
    crops = [im.crop(tuple(map(int, b))) for b, _, _ in heads]
    for i, a in enumerate(crops):                     # two heads that look like the same person
        for b in crops[i + 1:]:
            if ccip_difference(a, b) < 0.20:          flags.append("DUP? two similar heads")
    return flags
```
Threshold notes: the imgutils README example shows about 0.17 for the same character and 0.39-0.44 for different ones, so 0.20-0.25 is a starting cut; CCIP is designed for single-character images, so pass body crops (expand the head box about 2x wide, 3x down) rather than bare heads, and calibrate on our approved pages before trusting it. The "general >= 0.90" rating cut is our own strict choice for a children's book. WD tag names (`signature`, `speech_bubble`, `multiple_boys`, `2girls`, `solo`) follow the public tag vocabulary. [source for the 0.17/0.4 example; the rest knowledge, uncalibrated]

The `chars` output is the most useful free LOOKALIKE alarm: the tagger was trained to name existing characters, so any named hit above about 0.3 means "redesign", and an empty result means only "not obviously one of the characters it knows". [knowledge]

#### Print-craft numbers already in our pipeline [tested]
- Solid black: distance transform > 0.04 in inside ink (stroke wider than 0.08 in); flag when the estimated area exceeds 0.6 in2.
- Grey shading: raw pixels between 70 and 200 that survive a 5x5 opening; flag above 1% of the page.
- Ink coverage: flag above 22%.
- Specks: black components under 0.0004 in2 are removed. White islands under 0.005 in2 are counted as too small to colour; regions of at least 0.05 in2 are counted as colourable.
- OCR command line: `tesseract page.png - --psm 11 -l eng` (add `jpn` when the traineddata is installed; sound-effect lettering usually comes out as kana-like shapes).

### 6. The QC log that feeds learning
Keep the readable Markdown table (`pages/qc_log.md`) and add a machine-readable twin, one JSON line per attempt, e.g. `pages/qc_log.jsonl`:

```json
{"book":2,"scene":"09","attempt":2,"date":"2026-11-29","model":"klein-4b-sdcpp","seed":23,
 "prompt_ver":"p3","refs":["KOTA_crop","AIKO_crop"],"n_named":2,"n_people_expected":2,
 "minutes":41,"verdict":"FAIL","codes":["SWAP","LEAK"],
 "notes":"Aiko holds ball; Kota has notebook","auto_flags":["HEADCOUNT ok"],
 "fix_tried":"prop bound inside each character sentence + left/right","fix_worked":null}
```
Rules for the log:
- One row per attempt, including passes (passes tell you which prompt version works).
- `codes` only from the taxonomy; add a new code only when nothing fits, and document it here.
- Fill `fix_worked` on the NEXT attempt's row review (true/false). This single field is what turns the log into knowledge.
- After each batch compute: pass rate by model, pass rate by `n_named`, count per code, and fix success rate per (code, fix). One line of Python with `collections.Counter` is enough.
- Promotion rule: a fix that worked 2+ times for the same code becomes a line in the prompt template (file 11) and a rule here marked [tested]; a fix that failed twice is recorded under Pitfalls so nobody retries it.
- Record auto-check disagreements (auto said fail, human said pass, and the reverse) to tune thresholds; drop a check that is wrong more than about 1 time in 3.
- Record resource facts in the same place (credits exhausted, minutes per image) because they decide which model gets which scene.

Lessons already promoted from our log: "appears only once" + "no sound-effect lettering" (Book 1 scene 4); outline emblems (Mina sheet); description follows approved sheet (Mina, Pip); single-crop references (scene 3); no classmates boilerplate (scene 8); cast limit on klein (scenes 3, 10, 12). [tested]

## Pitfalls
- Approving from a thumbnail: duplicated characters and six-finger hands are invisible at small size. Check at 100%.
- Re-rolling seeds on a prompt-caused failure: scenes 9 and 12 would swap roles on any seed; hours of runner time lost.
- Trusting "no detection" from photo-trained hand/pose/NSFW models as a pass. On line art a miss is normal; only a positive detection is information.
- Using aesthetic or preference scores on 1-bit pages: they favour colour, detail and shading, the opposite of a good colouring page.
- Negative wording that names the thing ("no crowd of classmates", "no black hair") can summon it on models without a true negative prompt; describe the wanted state instead ("the court is empty", "hair as outline"). Short "no text / no shading" phrases did work for us; long negative descriptions are the risk. [knowledge, partly tested]
- Fixing several failures in one edit pass: the editing model redraws faces and style drifts. One change per edit.
- Keeping a LOOKALIKE because it is "only similar": for a commercial children's book, redesign. The tagger alarm is a hint, the human eye and a reverse image search by the user are the real test.
- Head detectors count faces on posters, balls with faces, mascots and reflections; back-of-head characters may be missed. Compare with the scene spec by eye when the count is off by one.
- OCR false positives on fences, grass, hair strands and brick patterns; require 3+ alphanumeric characters and look at the location before rejecting.
- CCIP/DINO thresholds copied from colour-anime examples do not transfer to line art; calibrate on 5-10 approved pages per book.
- Hollowing large fills can open outlines; re-run the flood-fill/closed-region check after any post-processing.
- Licences of weights differ from licences of code (imgutils, PaddleOCR, DWPose, open_clip checkpoints): read the model card of the exact file you download.
- Not verified in this pass: imgutils weight licences, exact imgutils function names for hand and text detection, LAION NSFW detector licence, MediaPipe model-card terms, GitHub Actions concurrency limits for the matrix approach.

## Sources
- book2/pages/qc_log.md and pages/qc_log.md (this repo) - all [tested] failure cases, timings and promoted prompt rules - checked 2026-11-29
- tools/process.py (this repo) - print-craft thresholds for solid black, grey, ink, specks - checked 2026-11-29
- https://github.com/deepghs/imgutils - anime head/face/person detection, CCIP same-character metric with example distances, WD tagger wrapper, "head detection ... very stable" per README - MIT (code) - checked 2026-11-29
- https://huggingface.co/SmilingWolf/wd-swinv2-tagger-v3 - rating + character + general tags, ONNX, onnxruntime >= 1.17 - Apache-2.0 - checked 2026-11-29
- https://github.com/hysts/anime-face-detector - anime faces, 28 landmarks, near-frontal only - MIT - checked 2026-11-29
- https://github.com/nagadomi/lbpcascade_animeface - classic cascade; no licence declared, so not usable in a shipped tool - checked 2026-11-29
- https://github.com/tesseract-ocr/tesseract - OCR engine, page segmentation modes - Apache-2.0 - checked 2026-11-29
- https://github.com/JaidedAI/EasyOCR - multi-script OCR - Apache-2.0 - checked 2026-11-29
- https://github.com/PaddlePaddle/PaddleOCR - multi-script OCR - Apache-2.0 - checked 2026-11-29
- https://github.com/google-ai-edge/mediapipe and https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker - 21 hand keypoints, numHands default 1, confidence defaults 0.5, CPU capable - Apache-2.0 (framework) - checked 2026-11-29
- https://github.com/IDEA-Research/DWPose - whole-body pose - Apache-2.0 (code) - checked 2026-11-29
- https://github.com/ultralytics/ultralytics - detection/pose - AGPL-3.0, commercial licence sold separately - checked 2026-11-29
- https://github.com/mlfoundations/open_clip and https://github.com/openai/CLIP - text-image similarity - MIT-style permissive / MIT; checkpoints vary - checked 2026-11-29
- https://github.com/facebookresearch/dinov2 - image-image similarity - Apache-2.0 (DINOv3 repo uses a different custom licence) - checked 2026-11-29
- https://github.com/JohannesBuchner/imagehash - perceptual hashes - BSD-2-Clause - checked 2026-11-29
- https://github.com/idealo/imagededup - duplicate finder - Apache-2.0 - checked 2026-11-29
- https://github.com/christophschuhmann/improved-aesthetic-predictor - CLIP+MLP aesthetic score - Apache-2.0 - checked 2026-11-29
- https://github.com/discus0434/aesthetic-predictor-v2-5 - SigLIP aesthetic score - AGPL-3.0 - checked 2026-11-29
- https://github.com/tgxs002/HPSv2 , https://github.com/zai-org/ImageReward , https://github.com/yuvalkirstain/PickScore - human-preference scorers - Apache-2.0, Apache-2.0, MIT - checked 2026-11-29
- https://github.com/notAI-tech/NudeNet - nudity detector - AGPL-3.0 - checked 2026-11-29
- https://huggingface.co/Falconsai/nsfw_image_detection - ViT NSFW classifier - Apache-2.0 - checked 2026-11-29
- https://github.com/LAION-AI/CLIP-based-NSFW-Detector - NSFW score from CLIP ViT-L/14 embeddings - licence not confirmed - checked 2026-11-29
