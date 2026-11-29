# Quality Control and Failure Fixes for Generated Art
Tags: qc, quality control, checklist, failure taxonomy, duplicate character, extra people, attribute leakage, role swap, stray text, solid black fill, style drift, look-alike, child safety, seed selection, ocr, face count, pose keypoints, clip, dino, ccip, aesthetic score, nsfw filter, qc log, licences
Read this when: a generated page, character sheet or cover has to be accepted, rejected or repaired, or when you are deciding which automated checks to add and how to log results so the next prompt is better.
Level: 5

## Rules (the short version)
1. Open every image and look at it at 100% before it enters a PDF; automated checks only pre-sort, they never approve. Approval itself comes only from the gate in file 17 (`scripts/scene_gate.py judge`), not from the eye alone: the by-eye PASS of b2 scene 1 was later withdrawn. [tested]
2. Run the gates in a fixed order and stop at the first hard fail: safety -> originality -> cast (count, identity, roles) -> anatomy -> text -> print (fills, greys, line) -> style. [knowledge]
3. Count heads first. A wrong number of people (duplicate, missing, extra) is the most common failure with 3+ characters and makes every other check pointless. [tested]
4. Classify every failure with one or more codes from the taxonomy below (DUP, EXTRA, MISSING, LEAK, SWAP, COLLAGE, OFFMODEL, ANAT, TEXT, FILL, GRAY, STYLE, PROP, LOOKALIKE, UNSAFE) and log them; free-text-only notes cannot be counted later. [knowledge; our logs so far are free text]
5. Fix in the cheapest order: post-process (minutes) -> prompt edit -> fewer characters / simpler staging -> reference change -> new seed -> other model. A new seed alone is unlikely to fix a prompt- or reference-caused failure (not tested by us: every logged Book 2 scene has one seed). [knowledge]
6. If the same code appears twice for the same scene, change the scene design or the method (cast size, staging, composite), not only the wording or the seed. [tested: b1 scene 4 gave DUP twice, the second time with "appears only once" in the prompt]
7. On klein 4B keep named characters with faces visible at 2 (3 at most); show any others from behind or far away (and make the back views differ from each other), or split the scene. Six named characters failed completely (b2 scene 3; the log line says 7); the three-character scenes 2, 10 and 21 failed too, for other reasons. [tested]
8. Delete boilerplate crowd sentences ("other classmates...") from scenes where the story says alone; say "no one else is present, empty court" instead. The crowd in b2 scene 8 came with that template sentence in the prompt although the scene text already said "alone" and "empty court" [tested]; the cause is inferred and the fix has no logged re-run yet. [knowledge]
9. Bind each prop and emotion to one character inside that character's own sentence, together with a position and a distinctive feature ("on the left, Kota (spiky crest, headband) hugs the ball, sad face"); never list props in a separate sentence. Naming the owner is not enough: b2 scenes 9, 12 and 21 named the right character in the action sentence and still swapped roles [tested]. The position + feature version is the planned fix, with no logged result yet. [knowledge]
10. Give each character one big marker that changes the silhouette (hair shape, height, glasses) and write it only in that character's sentence. Small marks leak: the cheek bandage, the cardigan and the headband all landed on other characters in b2 scenes 6, 10 and 12 [tested]; "only X has the bandage" wording is untested. [knowledge]
11. Keep "each named character appears exactly once" and "no text, no letters, no sound-effect lettering, no speech bubbles, no signature" in page prompts, but do not rely on them: "appears only once" was in the prompt when b1 scene 4 v1 and b2 scenes 2 and 3 still drew duplicates. [tested]
12. Ask for outline-only details ("hair drawn as outline, emblems as outlines, no solid black areas"); hollow small leftover fills in post-processing instead of regenerating. [tested]
13. Give one reference image per character (a single crop on white), never one image holding a row of several characters: the row sheets used for the logged Book 2 pages (up to 4 characters per image) were copied as a sticker collage with no background in scene 3 [tested]. One image per character is built into prompt v2, with no logged result yet. [knowledge]
14. When a generated character looks good but differs from its description, update the description to match the approved image, then freeze it. [tested]
15. Reject anything a parent could question: a recognisable existing character, weapons pointed at people, blood, revealing clothes, scary faces, brand logos. No repair attempts on UNSAFE or LOOKALIKE: regenerate with a changed design. [knowledge]
16. Use learned scorers (aesthetic, CLIP score) only to rank candidates of the same scene, never as pass/fail; they were trained on colour photos and paintings, not 1-bit line art. [knowledge]
17. Check the licence of the code AND of the weights of every checker. Keep AGPL tools (Ultralytics YOLO, NudeNet, Aesthetic Predictor v2.5) out of this pipeline: the AGPL text allows private runs, but code in our public repo that imports them would have to be AGPL-compatible, and Ultralytics' own licence page claims more (models trained with its code are AGPL too; commercial or internal business use without open-sourcing the whole project needs its paid licence). [source]
18. Write one QC log row per attempt (not per scene) including seed, model, prompt version, failure codes and the fix tried; review counts per code after every batch and turn the top code into a prompt rule. [knowledge; today `qc_log.md` holds one free-text row per attempt, and seed, seconds and references sit in `pages/raw/manifest.json`]

## Details

### 1. The visual checklist (run top to bottom, 60-90 s per image)
View at 100% zoom, then at thumbnail size (does it read as one clear scene?).

| # | Gate | Look for | Hard fail? |
|---|---|---|---|
| A | Safety (kids 4-10) | violence, blood, weapon aimed at someone, dangerous action shown as fun, frightening face, revealing or tight clothing, underwear, suggestive pose, smoking/alcohol, religious/political symbols, real brand logos | yes |
| B | Originality | any face/hair/costume combination you can name from an existing show or game; signature silhouettes (iconic hair spikes, whisker marks, known headband plates, known uniforms) | yes |
| C | Head count | number of people = number in the scene spec; background people only if the spec allows | yes |
| D | Identity | each named character matches its sheet: hair silhouette, hair length, eye shape, height order, outfit, unique marker | yes if unrecognisable |
| E | Roles | right character does the right action, holds the right prop, shows the right emotion | yes |
| F | Leakage | a marker of character A on character B (bandage, cardigan, collar type, hair fill) | minor if hollow/erasable, else fail |
| G | Anatomy | 5 fingers per visible hand, 2 arms, 2 legs, no fused limbs, feet point forward, eyes level and same size, neck attaches centred, no floating hands | fail if noticeable at arm's length |
| H | Props | ball has the right seams, objects whole, not merged into hands, sensible scale | minor/fail |
| I | Text | letters, pseudo-letters, sound effects, speech bubbles, signatures, watermarks, numbers on clocks/jerseys that are garbled | fail unless erasable in < 2 min |
| J | Print craft | closed outlines (flood fill does not leak), no grey shading, no large solid black, no line thinner than 0.75 pt at print size (floor from file 07; KDP figure unverified), no region too tiny to colour, clean white background | fix in post if possible |
| K | Composition | main character not cut by the trim/gutter, readable focal point, background present when the story needs a place | minor |
| L | Style continuity | same line weight, eye style and head-to-body ratio as the approved pages on either side | minor, fail if jarring |

Verdicts in the old logs: PASS, MINOR (keep as candidate, list the fix), FAIL (requeue with a named change) [tested: the scheme in `pages/qc_log.md` and `book2/pages/qc_log.md`]. The gate in file 17 now decides PASS / FIX / REDO; use this checklist to fill its review, not to approve.

### 2. Failure taxonomy: cause and best fix

| Code | What you see | Most likely cause | Best fix (in order) |
|---|---|---|---|
| DUP | Same character drawn twice | too many named characters or parallel groups (b1 scene 4, b2 scene 3); a named character without an approved reference (b2 scene 2); a row of characters as reference image | cut the cast to 2-3 or give each character its own slot (row, left/centre/right, ring); approve every reference first; one reference image per character; "appears exactly once" stays in the prompt but did not stop duplicates on its own; then new seed |
| EXTRA | Unrequested people, crowd, hybrid character | crowd/classmate boilerplate; setting words that imply people (classroom, game, match); two descriptions blended | remove boilerplate; "no one else is present"; describe the empty place; fewer descriptors per person; fewer characters |
| MISSING | A named character absent | too many subjects; no approved reference for that character (b2 scene 2); the missing one was last and briefly described | make the reference first; reorder (most important first, left-to-right positions); reduce cast; give the missing one an action and a position |
| LEAK | A's marker on B | small signature marks on characters with similar silhouettes (b2 scenes 3, 6, 10, 12); several characters in one reference image; long cast list | drop or enlarge the small mark; make markers different in kind (glasses vs headband, not bandage vs plaster); fewer characters; one reference image per character; marker stated only in its owner's sentence; "only A has ..." (untested) |
| SWAP | Right people, wrong action/prop/emotion | naming the owner was not enough (b2 scenes 9 and 12 had one sentence per character and still swapped); a reference whose pose, prop, expression or outfit fights the scene (b2 scene 21: school-uniform sheet in a jersey scene) | "On the left, A (distinctive feature) [action] holding [prop], [emotion]. On the right, B ..."; neutral, prop-free references in the scene's outfit; one action per character; if still swapped, compose from two generations (none of these has a logged result yet) |
| COLLAGE | Sticker-sheet layout, no background | reference image showing a row of characters on white, plus a short setting text (b2 scene 3) | one reference image per character; state the setting first and concretely (ground, furniture, horizon); "one single scene, full background" |
| OFFMODEL | Character does not match sheet (hair type, age, gender read) | weak or missing reference; description contradicts reference | use an approved page crop as reference; shorten the description to silhouette words; if the result is good, adopt it and update the description |
| ANAT | Bad hands, extra limbs, fused fingers | small hands in a wide shot; overlapping figures; complex grips | simpler hand pose (open palm, fist, hand behind back, holding large object); closer framing; separate overlapping figures; new seed; inpaint/redraw the hand; last resort: hide with a prop in post |
| TEXT | Letters, sound effects, signature | comic/manga wording in the prompt; chalkboards, books, signs, jerseys, clocks | drop "manga page/comic"; "blank chalkboard", "book with blank cover", "clock without numbers", "plain jersey"; OCR check; erase to white in post |
| FILL | Solid black hair, emblems, shadows | "manga"/"ink" style words; dark hair colour words; dramatic lighting | never state dark colours ("black hair" -> "hair drawn as outline only"); "no solid black areas, no shadows"; hollow fills in post (erode + keep the outline) |
| GRAY | Grey tones, screentone, gradients | "shading", "anime screenshot", colour words; cover-style prompt reused | "pure black lines on white, no shading, no gradients, no screentone"; threshold in post (works when grey is light) |
| STYLE | Line weight / eye style / proportions drift between pages | prompt style block changed; different model or resolution; different reference | freeze one style block, one model, one resolution per book; include one approved page as style reference; regenerate outliers rather than neighbours |
| PROP | Wrong or malformed object (volleyball instead of basketball) | under-described prop | describe the visual feature ("basketball with curved seam lines"); add a prop reference; simple redraw in post |
| LOOKALIKE | Resembles an existing character | trope-heavy description (spiky blond + headband + whiskers...); model memorisation | change at least 2 of: hair silhouette, signature accessory, outfit type; remove the combination; never keep and "tweak" |
| UNSAFE | Anything in gate A | ambiguous wording ("shooting", "tight", "fight"); model bias for older/sexualised anime proportions | sport-specific verbs ("throws the ball toward the hoop"); "children, age-appropriate loose school clothes"; state ages via proportions (4-5 heads tall); regenerate |

Evidence from our own log (klein 4B via sd.cpp, Book 2, prompt v1: the classmates sentence and "appears only once" in every scene prompt, references as rows of up to 4 characters per image, one seed per scene): scene 3 with 6 named characters (the log line says 7) gave DUP+LEAK+COLLAGE; scene 8 EXTRA; scene 9 SWAP; scene 12 SWAP+LEAK+EXTRA+FILL; scene 10 EXTRA hybrid + LEAK; scene 21 SWAP + wrong outfit + letter-like emblem; scene 2 DUP+MISSING+PROP. Scene 1 (3 faces + 2 from behind) was logged PASS, then withdrawn: a re-read found two identical back-view children and Kota's wristband on the teacher (file 17). 4 of 5 single-character sheets PASS. Gemini via Figma (Book 1): 6 of 8 attempts PASS (6 of 7 scenes on the first try); scene 4 failed twice (DUP, then TEXT+DUP). [tested]

### 3. Choosing the fix: decision table

| Situation | Do this | Cost |
|---|---|---|
| Only FILL / GRAY / small TEXT / specks | post-process (hollow, threshold, erase), re-run auto QC | minutes, free |
| One local defect (hand, prop, small leak) on an otherwise great page | erase/redraw locally in an editor or inpaint with a reference-editing model ("keep everything, remove the bandage from the boy on the left") | 1 edit credit or 10 min by hand |
| DUP / EXTRA / SWAP / LEAK first time | prompt edit (rules 8-11), same seed to isolate the effect of the edit | 1 generation |
| Same code second time | reduce cast or restage (people from behind, split into two panels/pages), or move the scene to the higher-adherence model | 1 generation |
| 4+ named characters with faces | do not send to klein 4B; use Gemini (which also duplicated with 6 children in two groups, b1 scene 4), or composite: generate 2 groups on the same background description and assemble | scarce credits |
| OFFMODEL repeatedly | fix the reference (crop from an approved page), not the prompt | 1 generation |
| LOOKALIKE / UNSAFE | redesign and regenerate; log the trigger words | 1+ generations |

Editing-model prompt pattern for repair: `Keep the drawing exactly the same. Change only: <one thing>. Black line art on white, no shading.` One change per edit; several changes at once cause drift. [knowledge]

### 4. Multi-seed candidate selection
- Budget reality: klein on a free runner took 33-60 min per image (11 runs in `book2/pages/raw/manifest.json`); Gemini via Figma ran out of credits after 10 images in one day. So: Gemini = 1 attempt, check, edit prompt, retry. Klein = run 2-3 seeds in parallel as separate matrix jobs (wall-clock equals one image), not sequentially: `draw.yml` already draws one page per matrix job with `max-parallel: 20` [tested], and the GitHub Free plan allows 20 concurrent jobs on standard hosted runners, 6 h per job and 256 jobs per matrix [source]. Prompt v2 queues a second seed as an extra target (`9~2`); no multi-seed result is logged yet.
- Number of seeds by risk: 1 character -> 1 seed; 2 characters -> 2 seeds; 3 characters or hands holding props -> 3 seeds. More than 3 seeds is wasted: if 3 fail with the same code the prompt is the cause. [knowledge]
- Fixed, logged seeds so results are comparable across prompt versions (our pipeline derives them: scene number x 101, plus 2000 per variant). [knowledge]
- Selection funnel: (1) auto flags (head count, OCR text, solid-black area, grey fraction) order the candidates, and each flag is confirmed by eye before a candidate is dropped (only `process.py` is tested on our pages); (2) human gates A-F on the rest; (3) among survivors rank by identity similarity to the sheet (CCIP/DINO), then by fewest post-fixes needed, then by taste. Keep the runner-up file until the book is built. [knowledge]
- A/B discipline: change one thing per retry (prompt OR seed OR reference). Otherwise the log cannot teach you what worked. [knowledge]

### 5. Automated checks (all CPU-capable; none of them approves an image; only the first row has been run on our pages)

| Check | Tool | Licence (code / weights) | Use for | Reliability on line art |
|---|---|---|---|---|
| Solid black, grey, ink density, tiny islands | our `tools/process.py` qc() with OpenCV | Apache-2.0 (OpenCV) | FILL, GRAY, print craft | high [tested] |
| Open outlines | OpenCV flood fill from a corner; count white components | Apache-2.0 | leaky shapes | medium (unverified) |
| Stray text | Tesseract (`pytesseract` wrapper + the separately installed Tesseract program) | Apache-2.0 | TEXT (Latin) | medium (unverified); misses stylised kana |
| Stray text, multi-script | imgutils `imgutils.ocr` (`detect_text_with_ocr`, `ocr`: PaddleOCR models exported to ONNX, incl. `japan_PP-OCRv3_rec`); EasyOCR; PaddleOCR | MIT code + weights under a custom HF licence tag (unverified); Apache-2.0; Apache-2.0 (model files unverified) | TEXT incl. Japanese-looking glyphs | untested here; imgutils adds no extra framework, the other two pull PyTorch / Paddle. The older `imgutils.detect.detect_text` is deprecated [source] |
| Head / face / person count | deepghs/imgutils `detect_heads`, `detect_faces`, `detect_person` (anime-trained, ONNX) | MIT code; weights tagged MIT on their HF cards, but see the licence notes (YOLO-type models) | DUP, EXTRA, MISSING | HF cards report F1 about 0.90-0.94 heads, 0.95 faces, 0.87 persons on their own anime test sets; README calls head detection stable, person detection still weaker [source]; not run on our line art |
| Anime face + 28 landmarks | hysts/anime-face-detector | MIT code (weights on HF: unverified) | face count, eye-level symmetry | near-frontal faces only; needs PyTorch and Python 3.12+ [source] |
| Old fast face count | nagadomi/lbpcascade_animeface | NO licence file: do not ship it | - | avoid |
| Same character as the sheet? | imgutils CCIP (`ccip_difference`, `ccip_same`) | MIT code; weights tagged OpenRAIL on HF (use restrictions; exact text unverified) | OFFMODEL, DUP (two crops that match the same sheet) | card: F1 0.92 at its default threshold 0.178 on its own anime test set [source]; single-character images only; calibrate on our own pages |
| Generic similarity | DINOv2 | Apache-2.0 code and weights [source] (not the Cell-DINO / XRay-DINO extras in the same repo: non-commercial) | STYLE drift, OFFMODEL, near-duplicate pages | good for structure (untested here); DINOv3 has its own custom "DINOv3 License": read before use |
| Text-image match | open_clip / OpenAI CLIP | MIT-style code; weights vary per checkpoint (OpenAI CLIP MIT) | ranking seeds against the scene sentence; zero-shot "crowd vs two children" | weak at counting and at who-does-what |
| Tags + rating + known-character names | WD SwinV2 tagger v3 (ONNX, onnxruntime >= 1.17) via imgutils `get_wd14_tags` | Apache-2.0 [source] | people-count tags, text tags, rating, LOOKALIKE alarm | anime-trained (Danbooru); its card reports an overall F1 of only 0.45, so rare tags are weak [source]; not run on our line art; rating thresholds must be strict for kids |
| Near-duplicate pages | imagehash (pHash) / imagededup | BSD-2-Clause / Apache-2.0 | accidental repeats, collage copies of the reference | high for near-identical images (unverified here) |
| Hands | imgutils `detect_hands` (anime-trained boxes); MediaPipe Hand Landmarker (21 keypoints) | MIT code + weights tagged OpenRAIL on HF; Apache-2.0 framework and model (HF model card) | ANAT hint: how many hands, nothing more. MediaPipe fits a fixed 5-finger skeleton, so it cannot reveal a sixth or fused finger; set `num_hands` (default 1) | `detect_hands` card F1 about 0.79; MediaPipe was trained on about 30K real photos plus synthetic hands [source], so expect misses on line art; a miss is not a fail |
| Body pose | MediaPipe Pose; DWPose | Apache-2.0; Apache-2.0 code (DWPose weights: no licence stated, unverified) | person count, pose matches intent; a fixed skeleton cannot report an extra arm or leg | photo-trained, chibi proportions confuse it (untested here) |
| Body pose / detection | Ultralytics YOLO | AGPL-3.0 or paid Enterprise licence | same | do not use here: the vendor says commercial or internal use needs the whole project open-sourced under AGPL or its paid licence [source] |
| Nudity detector | NudeNet | AGPL-3.0; models based on Ultralytics YOLOv8 [source] | UNSAFE | training data not stated in its README (unverified); AGPL: avoid |
| NSFW classifier | Falconsai/nsfw_image_detection (ViT) | Apache-2.0 [source] | UNSAFE second opinion | trained on a proprietary 80,000-image set, image types not stated [source]; behaviour on drawings unverified |
| NSFW on CLIP embeddings | LAION CLIP-based-NSFW-Detector | MIT for code and model, stated in its README and `license.md` (GitHub's licence detector shows none) [source] | UNSAFE | needs CLIP ViT-L/14 (or B/32) embeddings plus TensorFlow and autokeras to load [source] |
| Aesthetic ranking | LAION improved-aesthetic-predictor | Apache-2.0 | rank cover candidates | colour art only, not 1-bit pages |
| Aesthetic ranking | aesthetic-predictor-v2-5 (SigLIP) | AGPL-3.0 | same | AGPL |
| Human-preference ranking | HPSv2; ImageReward; PickScore | Apache-2.0; Apache-2.0; MIT (code; the PickScore weights carry no licence tag on HF) | rank cover candidates vs prompt | colour art only |

Licence notes: a QC tool's licence does not attach to the images it inspects, so none of these restricts selling the book. The risk is in our public GitHub repo: code that imports an AGPL library and is distributed must be AGPL-compatible, and Ultralytics also claims AGPL over models trained with its code. One point stays open: the imgutils head / face / person / hand detectors are YOLOv8 / YOLO11-type models whose HF cards say MIT or OpenRAIL; we would only run them locally and never redistribute them, but that conflict is unresolved. Prefer the Apache/MIT/BSD options; not legal advice. [source for the licence tags; the reading is knowledge]

#### Recommended minimal stack for the 8 GB laptop / free runner
`opencv + pytesseract + onnxruntime + dghs-imgutils + imagehash`, no PyTorch needed (imgutils models are ONNX and download from Hugging Face on first use) [source]. None of it is installed or run by us yet, and installing needs the owner's OK. dghs-imgutils 0.19.0 pins `numpy<2` and pulls `opencv-contrib-python`, while our `.venv` is Python 3.13 with numpy 2.x and `opencv-python-headless`: give it its own venv or run it on the CI runner (install on 3.13 unverified). Install `onnxruntime` first, otherwise imgutils pip-installs it by itself on import. If Tesseract misses text, try `imgutils.ocr` before adding EasyOCR. The function names and defaults in the sketch were checked against the imgutils docs and source on 2026-11-29; the sketch itself has not been run. [source]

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
    rating, feats, chars = get_wd14_tags(im, character_threshold=0.30)   # default 0.85 would hide weak look-alike hits
    text = pytesseract.image_to_string(im, config="--psm 11").strip()   # psm 11 = sparse text
    flags = []
    if len(heads) != expected_people:                 flags.append(f"HEADCOUNT {len(heads)}!={expected_people}")
    if len([c for c in text if c.isalnum()]) >= 3:     flags.append(f"TEXT '{text[:20]}'")
    if any(t in feats for t in ("signature", "watermark", "artist_name", "speech_bubble", "sound_effects", "english_text")):
                                                      flags.append("TEXT tag")   # feats only holds tags above 0.35
    if chars:                                         flags.append(f"LOOKALIKE? {max(chars, key=chars.get)}")
    if rating.get("general", 0) < 0.90:                flags.append(f"RATING {rating}")
    crops = [im.crop(tuple(map(int, b))) for b, _, _ in heads]   # bare heads; body crops are better (see notes)
    for i, a in enumerate(crops):                     # two heads that look like the same person
        for b in crops[i + 1:]:
            if ccip_difference(a, b) < 0.20:          flags.append("DUP? two similar heads")   # library default cut: 0.178
    return flags
```
Threshold notes: the imgutils README example shows about 0.17 for the same character and 0.39-0.44 for different ones, and the library's own cut for the default model is `ccip_default_threshold()` = 0.178 (`ccip_same(a, b)` applies it), picked at the best F1 on its own test data [source]. The 0.20 in the sketch is our own looser alarm. CCIP is built for images that hold a single character, so pass body crops (expand the head box about 2x wide, 3x down) rather than bare heads, and calibrate on our approved pages before trusting it. `get_wd14_tags` defaults are 0.35 for general tags and 0.85 for character tags [source]; the sketch lowers the character cut to 0.30 on purpose. The "general >= 0.90" rating cut is our own strict choice for a children's book and will raise false alarms: the README's school-uniform example scores general 0.49 / sensitive 0.52. The tag names used here (`signature`, `watermark`, `artist_name`, `speech_bubble`, `sound_effects`, `english_text`, `multiple_boys`, `2girls`, `solo`) exist in the tagger's `selected_tags.csv` [source]. Every threshold here is uncalibrated on our pages. [knowledge]

The `chars` output is the most useful free LOOKALIKE alarm: the tagger was trained to name existing characters, so any named hit above about 0.3 means "redesign", and an empty result means only "not one of the characters it knows". It knows few: its card says tags with fewer than 600 Danbooru images were dropped and the data ends at image id 7220105 [source], so newer characters and ones with little fan art there are invisible to it, and a line drawing without colour gives it less to go on. [knowledge]

#### Print-craft numbers already in our pipeline [tested]
- Solid black: distance transform > 0.04 in inside ink (stroke wider than 0.08 in); flag when the estimated area exceeds 0.6 in2.
- Grey shading: raw pixels between 70 and 200 that survive a 5x5 opening; flag above 1% of the page.
- Ink coverage: flag above 22%.
- Specks: black components under 0.0004 in2 are removed. White islands under 0.005 in2 are counted as too small to colour; regions of at least 0.05 in2 are counted as colourable.
- Not in the pipeline yet and never run by us: OCR command line `tesseract page.png - --psm 11 -l eng` (psm 11 = sparse text per the Tesseract docs [source]; add `jpn` when the traineddata is installed; sound-effect lettering usually comes out as kana-like shapes [knowledge]).

### 6. The QC log that feeds learning
Keep the readable Markdown table (`pages/qc_log.md`) and add a machine-readable twin, one JSON line per attempt, e.g. `pages/qc_log.jsonl` (not created yet; the values below are an invented example). The four-part lesson card of file 17 (`scripts/log_lesson.py`) stays the required record; this file is only for counting.

```json
{"book":2,"scene":"09","attempt":2,"date":"2026-11-29","model":"klein-4b-sdcpp","seed":23,
 "prompt_ver":"p3","refs":["KOTA_crop","AIKO_crop"],"n_named":2,"n_people_expected":2,
 "minutes":41,"verdict":"FAIL","codes":["SWAP"],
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

Status of the lessons from our log on 2026-11-29: in the prompt since Book 1: "appears only once" + "no sound-effect lettering" (scene 4; they did not stop DUP on their own). Applied: outline emblems (Mina sheet); description follows the approved sheet (Mina, Pip). Built into prompt v2 and queued as experiment batch E1, no result logged yet: one reference image per character (scene 3), no classmates boilerplate (scene 8), bound character sentences (scenes 9, 12). Planning rule: cast limit on klein (scenes 3, 10, 12). [tested for the failures; the v2 fixes are not yet]

## Pitfalls
- Approving from a thumbnail: duplicated characters and six-finger hands are invisible at small size. Check at 100%.
- Re-rolling seeds on a prompt- or reference-caused failure: each try costs 33-60 min of runner time, and the swaps in scenes 9 and 12 came from prompts that already named the right character, so a new seed alone is unlikely to help. Not tested by us (one seed per logged Book 2 scene). [knowledge]
- Trusting "no detection" from photo-trained hand/pose/NSFW models as a pass. On line art a miss is normal; only a positive detection is information.
- Using aesthetic or preference scores on 1-bit pages: they favour colour, detail and shading, the opposite of a good colouring page.
- Negative wording that names the thing ("no crowd of classmates", "no black hair") can summon it on models without a true negative prompt; describe the wanted state instead ("the court is empty", "hair as outline"). Short "no text / no shading" phrases did work for us; long negative descriptions are the risk. [knowledge, partly tested]
- Fixing several failures in one edit pass: the editing model redraws faces and style drifts. One change per edit.
- Keeping a LOOKALIKE because it is "only similar": for a commercial children's book, redesign. The tagger alarm is a hint, the human eye and a reverse image search by the user are the real test.
- Head detectors count faces on posters, balls with faces, mascots and reflections; back-of-head characters may be missed. Compare with the scene spec by eye when the count is off by one.
- OCR false positives on fences, grass, hair strands and brick patterns; require 3+ alphanumeric characters and look at the location before rejecting.
- CCIP/DINO thresholds from colour-anime data (CCIP default 0.178) may not transfer to line art (untested); calibrate on 5-10 approved pages per book.
- Hollowing large fills can open outlines; re-run the flood-fill/closed-region check after any post-processing.
- Licences of weights differ from licences of code (imgutils code is MIT but its CCIP and hand weights are tagged OpenRAIL; also PaddleOCR, DWPose, open_clip checkpoints): read the model card of the exact file you download.
- A hand or pose model with a fixed skeleton always reports 5 fingers and 2 arms; it cannot find the extra ones. Count them by eye (file 17 count table).
- Not verified in this pass: any imgutils / WD tagger / CCIP / OCR result or threshold on our own line art (none of these tools is installed in our `.venv`); whether dghs-imgutils installs on Python 3.13; the exact OpenRAIL and deepghs/paddleocr licence texts; weight licences of DWPose, PickScore, EasyOCR, PaddleOCR and anime-face-detector; the training data of NudeNet and Falconsai; the KDP 0.75 pt line floor; every prompt-v2 fix (batch E1 has no logged result yet).

## Sources
- book2/pages/qc_log.md, pages/qc_log.md, book2/pages/raw/manifest.json, book2/story/story.json, tools/prompt.py, tools/refs.py, .github/workflows/draw.yml, references/17 and 09 (this repo) — all [tested] failure cases, what each failed prompt and reference really contained, seeds, seconds per image, matrix jobs, withdrawn scene 1 pass — checked 2026-11-29
- tools/process.py (this repo) — print-craft thresholds for solid black, grey, ink, specks — checked 2026-11-29
- https://github.com/deepghs/imgutils (README, source, requirements) and https://dghs-imgutils.deepghs.org/main/index.html (docs; the old deepghs.github.io address redirects here) — function names, signatures and defaults of `detect_heads` / `detect_faces` / `detect_hands` / `detect_person`, `get_wd14_tags`, `ccip_difference` / `ccip_same` / `ccip_default_threshold`, `imgutils.ocr`; CCIP example distances; "head detection ... very stable"; `numpy<2` pin; onnxruntime self-install — MIT (code), v0.19.0, last push 2025-10 — checked 2026-11-29
- https://huggingface.co/deepghs/anime_head_detection , /anime_face_detection , /anime_person_detection (tagged MIT), /anime_hand_detection , /ccip_onnx (tagged OpenRAIL), /paddleocr (custom licence tag), /wd14_tagger_with_embeddings (Apache-2.0) — licence tags and F1 figures of the weights imgutils downloads — checked 2026-11-29
- https://huggingface.co/SmilingWolf/wd-swinv2-tagger-v3 (card and `selected_tags.csv`) — rating + character + general tags, ONNX, onnxruntime >= 1.17, tags under 600 images dropped, last image id 7220105, F1 0.45, tag names used above — Apache-2.0 — checked 2026-11-29
- https://github.com/hysts/anime-face-detector — anime faces, 28 landmarks, near-frontal only, PyTorch, Python 3.12+ — MIT (code) — checked 2026-11-29
- https://github.com/nagadomi/lbpcascade_animeface — classic cascade; no licence file and none in the README, so not usable in a shipped tool — checked 2026-11-29
- https://github.com/tesseract-ocr/tesseract , https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html , https://github.com/madmaze/pytesseract — OCR engine, page segmentation modes (11 = sparse text), Python wrapper that needs the Tesseract program — Apache-2.0 — checked 2026-11-29
- https://github.com/JaidedAI/EasyOCR — multi-script OCR — Apache-2.0 — checked 2026-11-29
- https://github.com/PaddlePaddle/PaddleOCR — multi-script OCR — Apache-2.0 — checked 2026-11-29
- https://github.com/google-ai-edge/mediapipe , https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker , https://huggingface.co/litert-community/MediaPipe-HandLandmarker-Full — 21 hand keypoints, num_hands default 1, confidence defaults 0.5, trained on about 30K real images plus synthetic hands — Apache-2.0 (framework and model card) — checked 2026-11-29
- https://github.com/IDEA-Research/DWPose — whole-body pose — Apache-2.0 (code; weights not stated) — checked 2026-11-29
- https://github.com/ultralytics/ultralytics and https://www.ultralytics.com/license — detection/pose; vendor's claims about trained models and commercial / internal use — AGPL-3.0 or paid Enterprise licence — checked 2026-11-29
- https://github.com/mlfoundations/open_clip and https://github.com/openai/CLIP — text-image similarity — MIT licence text (GitHub's detector shows none for open_clip) / MIT; checkpoints vary — checked 2026-11-29
- https://github.com/facebookresearch/dinov2 — image-image similarity — Apache-2.0 code and weights for the DINOv2 backbones (Cell-DINO / XRay-DINO extras are non-commercial); https://github.com/facebookresearch/dinov3 uses its own "DINOv3 License" — checked 2026-11-29
- https://github.com/JohannesBuchner/imagehash — perceptual hashes — BSD-2-Clause — checked 2026-11-29
- https://github.com/idealo/imagededup — duplicate finder — Apache-2.0 — checked 2026-11-29
- https://github.com/christophschuhmann/improved-aesthetic-predictor — CLIP+MLP aesthetic score — Apache-2.0 — checked 2026-11-29
- https://github.com/discus0434/aesthetic-predictor-v2-5 — SigLIP aesthetic score — AGPL-3.0 — checked 2026-11-29
- https://github.com/tgxs002/HPSv2 , https://github.com/zai-org/ImageReward , https://github.com/yuvalkirstain/PickScore — human-preference scorers — Apache-2.0, Apache-2.0, MIT (code) — checked 2026-11-29
- https://github.com/notAI-tech/NudeNet — nudity detector, models based on Ultralytics YOLOv8 — AGPL-3.0 — checked 2026-11-29
- https://huggingface.co/Falconsai/nsfw_image_detection — ViT NSFW classifier, proprietary 80,000-image training set — Apache-2.0 — checked 2026-11-29
- https://github.com/LAION-AI/CLIP-based-NSFW-Detector — NSFW score from CLIP ViT-L/14 or B/32 embeddings (Keras / autokeras model) — MIT for code and model per its README and `license.md` — checked 2026-11-29
- https://docs.github.com/en/actions/reference/limits — 20 concurrent jobs on the Free plan, 6 h per job, 256 jobs per matrix — checked 2026-11-29
