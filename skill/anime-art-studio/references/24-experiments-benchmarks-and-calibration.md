# Experiments, Benchmarks and Calibration (proving what works)
Tags: experiment, a/b test, ablation, benchmark, calibration, evidence grade, tested, observed, inferred, owner file, conflict, house numbers, threshold, seed, sample size, rule of three, pre-registration, confound, placebo, runner variance, reader calibration, planted defect, miss rate, false alarm, inspection protocol, crop, overlay, contact sheet, mirror, bucket fill, prompt hash, jsonl, progress metrics, first-try pass rate
Read this when: you are about to say that something "works" or "fails" (a prompt change, a model, an engine release, a setting, a threshold, a reviewer), to mark a rule [tested], to choose between two numbers that disagree, or to report progress to the owner.
Level: 6

## Rules (the short version)
1. Write [tested] only with image ids behind it: two independent gated images, or one clean same-seed A/B, or a script number on a named file. Anything less is `observed x1`, `inferred`, [source] or [knowledge] (section 1). [knowledge]
2. Keep each claim in one owner file with its mark and ids; every other file cites it (`see 09 r5`) and carries no mark of its own. Run the conflict finder before each index rebuild. [tested: conflicts.py, 2026-11-29: ink alarm at 15, 18 and 22 %; "one reference image per character" under three different marks]
3. Trust a logged failure, never a by-eye pass: a FAIL row names a defect somebody saw; a PASS row proves nothing until the image has been read through the gate. [knowledge; observed x1: b2 scene_01, by-eye PASS withdrawn]
4. Keep every shared number in the house table (section 2). Where files disagree, the number the gate code enforces is in force until a calibration run replaces it. [knowledge]
5. Fix the seeds before any result exists and use the same seeds in every arm: 101 x scene number, then +2000 and +4000. Never choose seeds because the old version failed on them. [knowledge]
6. Change one variable per arm and prove it: a `diff` of the two arm folders (or of the two queue commits) shows that variable and nothing else. Prompt v1 to v2 changed seven things together, so its pages show only that the whole package is better. [tested: tools/prompt.py against tools/spec_v2.py and tools/refs.py]
7. For count, identity, role and leak claims draw 3 seeds per arm; only 0 of 3 against 3 of 3 earns [tested]. A gain of two passes means two more seeds per arm; a gain of one means nothing. [knowledge; probabilities computed, section 4]
8. Write the experiment card (question, decision, one variable, expected result, image budget, stop rule) and commit it with the queue request. No card, no runner time. [knowledge]
9. Never compare speeds from single runs: the same prompt with the same reference took 22 and 37 minutes. Use medians of 3 or more runs per arm and ignore gaps under 1.5x. [tested: b2 scene_08_s2 1325 s, scene_08 2195 s, both prompt aec54292, run 46225374092]
10. Run the benchmark suite before adopting a new prompt version, model, engine release or setting: smoke 4 images, core 10, full 30 (section 3). [knowledge; the ten specs pass validate_specs.py and a dry run; the seven new ones have no image yet]
11. Log from the image itself: every sd-cli PNG carries its prompt, seed, steps, size and model. Store an 8-character hash of the prompt so two images can be proved to share, or not share, their wording. [tested: 16 raw pages; scene_08 and scene_08_s2 = aec54292, scene_08.v1 = e1277856]
12. Measure the readers before trusting the gate: a planted-defect set gives a miss rate per defect type; a type missed more than 1 time in 5 gets a second reader or a code check. [knowledge; never run]
13. Give content readers the raw image plus enlarged crops per person, face and hand, never the 300 or 600 DPI page: an 816 x 1024 raw is read at full size, a print page is shrunk before the model sees it. [source: Anthropic vision docs; observed x1: a 2470 px contact sheet reached this reader at 2000 px]
14. Readers count people on the clean image first and only then receive the numbered boxes, so a box-maker's miss cannot become everyone's miss. [knowledge]
15. Calibrate a threshold only against pages labelled with the defect it targets, 10 or more per class; below that it is provisional and stays an alarm for a human, not a verdict. [knowledge]
16. After every batch report five numbers computed from files: first-try pass rate, image pass rate, redraws per approved page, runner minutes per approved page, and [tested] rules that cite ids. [tested: progress.py on book2, 2026-11-29 08:30: 0 pages judged, 613 runner minutes; files 01-20 held 115 rule lines marked tested, 36 of them naming an image]

## Details
Place in CURRICULUM.md: Level 1 practice = the read-back exam (section 5: read ten images of the planted set blind, then score yourself against the truth list); Level 6 practice and mastery check = one experiment card run on a benchmark spec (sections 3-4) and one rule promoted or struck out under section 1.

### 1. Evidence grades (exact entry rules)
| Mark, as written | Entry rule | May be used as |
|---|---|---|
| `[tested: ids]` | (a) the effect is seen in two independent gated images (different seed or different spec), or (b) one clean A/B: same seeds, one variable, both arms gated, or (c) a number printed by a script on a named file. Ids after the colon, counter-examples after `against:` | a hard rule in the prompt builder or the validator |
| `[observed x1: id]` | seen in one image; a 3-seed result short of 3-0; a row of the old by-eye logs not yet re-read through the gate | a validator warning; a candidate for an experiment |
| `[inferred: from id]` | a cause or a fix reasoned from an observation; no run has isolated it | an experiment card, nothing more |
| `[source: where]` | stated by a source we opened on a dated check; not yet seen in our own images | something to try on the benchmark before a book page |
| `[knowledge]` | craft knowledge or our own estimate | a starting value |

"Gated" = a review file with a `gate` block written by `scripts/scene_gate.py judge` exists for that exact image. `_FORMAT.md` lists three marks; `observed` and `inferred` are finer grades below [tested]. Re-reading an old image through the gate costs three agent calls and no runner time; that is how an old log row becomes evidence.

| Kind of claim | Example from our log | Minimum for [tested] |
|---|---|---|
| Existence: "X happens", "wording W does not prevent X" | "appears only once" did not stop duplicates (b1 scene_04, b2 scene_02, scene_03) | 2 gated images showing X |
| Cause or fix: "doing Y removes X" | deleting the classmates sentence empties the court | A/B on Y alone; 3 seeds per arm and a 3-0 flip when the outcome is structural |
| Rate or capacity: "klein holds two faces" | cast caps | k passes of n and the bound: after n images with no failure the true failure rate can still be about 3/n (63 % for n = 3, 26 % for 10, 10 % for 30) [source: rule of three; exact value 1 - 0.05^(1/n)] |
| Pixels or code: "hollowing took solid black from 1.90 to 0.03 in²" | cleaning, print metrics | one before / after number, script and file named |

- A [tested] generation rule belongs to its model, engine release and prompt version. When one of them changes, re-run its benchmark spec before relying on it.
- When evidence contradicts a rule: list both ids, drop the rule one grade, write a card. Never keep two versions in two files.
- List the ids against as well as for. 09 r2 supports "Gemini about 3-5" with b1 scene_01/06/07 and scene_04, and leaves out b1 scene_02, which passed by eye with six named children.
- Owners (the file that holds the mark; all others cite it): what our images showed, per image id = 09; print and pixel numbers = 07 and the constant in the script; gate criteria and the count table = 17 and `scripts/scene_gate.py`; failure codes, log schema, checker licences = 16; model facts and licences = 10; grades, the house table, benchmark specs and seeds, calibration status = this file.

Conflict finder (standard library; save as `scripts/conflicts.py` when adopted). Quicker looks: `python scripts/find.py --rules ink coverage` or `grep -n -i -E "ink (coverage|ratio)" skill/anime-art-studio/references/*.md`. [tested]
```python
import pathlib, re, sys                                    # python conflicts.py "ink (coverage|ratio)" "0\.75 ?pt" "face-visible"
ROOT = pathlib.Path("skill/anime-art-studio")
MARK = re.compile(r"\[(tested|source|knowledge|hypothesis|observed|inferred)", re.I)
NUM = re.compile(r"\d+(?:\.\d+)?\s?(?:%|pt\b|px\b|mm\b|in²|sq in|heads?\b)")
FILES = sorted(ROOT.glob("references/[0-9]*.md")) + [ROOT / "SKILL.md"] + sorted(ROOT.glob("scripts/*.py")) + sorted(pathlib.Path("tools").glob("*.py"))
for topic in sys.argv[1:]:
    rows = [(f.name, i, sorted({m.lower() for m in MARK.findall(l)}), NUM.findall(l))
            for f in FILES for i, l in enumerate(f.read_text(encoding="utf-8", errors="replace").splitlines(), 1) if re.search(topic, l, re.I)]
    out = [f"== {topic}: marks {sorted({m for r in rows for m in r[2]})} numbers {sorted({n.replace(' ', '') for r in rows for n in r[3]})}"]
    out += [f"   {name}:{i}  {','.join(ms) or '-'}  {' '.join(ns[:6])}" for name, i, ms, ns in rows]
    sys.stdout.buffer.write(("\n".join(out) + "\n").encode("utf-8", "replace"))
```
Word conflicts it showed on 2026-11-29 (number conflicts are in section 2); each needs one owner decision:
- One reference image per character: [tested] in 12 r6; "built into prompt v2, no logged result" in 16 r13; [source] in 13 s4.
- Classmates sentence: 09 r5 marks the fix [tested]; 16 r8 says only the failure is tested and the cause is inferred.
- Bound character sentences: [tested] in 09 r7; 16 r9 says scenes 9, 12 and 21 swapped although the owner was named, and the position + feature version has no result.
- Solid fills: 07 r8 and its decision table say regenerate and never hollow in code; 16 r12, the journal card and `tools/process.py` hollow automatically.
- 0.75 pt line floor: [source] in 07 s1 and "unverified, from memory" in 07 s10. Face under 8 % of image height: [tested] in 02 r11 without one image id.

### 2. House numbers (one owner per shared number)
| Number | In force (enforced by; owner) | Measured on our pages | Other values found (replace with a citation) |
|---|---|---|---|
| Age band on the cover | 6-10, both books (`story/book.json`, `book2/story/book.json`; owner 07 s1) | - | "8-12 (our books)" 07 s1 and 15 r6; "kids 4-10" 16 s1 |
| Cast age and head count | about 8 years old (style block of `story.json`); children 4-5.5 heads, adults 6.5-7.5 (17 H1, the text the reality inspector reads; owner 04) | never measured on a sheet | 3-4 heads (04 r14), 5-6 at ages 8-12 (01 r2), 4-5 (16 s2) |
| Typical line | 1.9-2.1 pt = 0.68-0.74 mm = 16-18 px at 600 DPI (owner 07 s1) | `lineart.py` on Book 1 pages 1, 2, 3, 5, 6, 7; klein pages 1.9-2.9 pt | band rows of 07 s1: 0.6-1.0 mm (8-12), 1.0-1.5 mm (6-8); contour 1.25-2 pt (01 s1) |
| Thinnest line | gate warns under 1.0 pt (`scene_gate.py` LIMITS, 17 s3); print floor 0.75 pt = 0.26 mm = 6 px at 600 DPI (07 s1) | not measured: the estimator gives a typical width | 0.35 pt (01 s1); "ages 6-10: 1.5-3 pt" (text printed by `lineart.py check`) |
| Regions | tiny = under 0.005 in² (3 mm²); colourable = from 0.05 in² (32 mm², about 5.7 mm square) (`process.py`, `lineart.py`; owner 07 s8) | approved pages: 82-144 colourable, 72-341 tiny | 6 mm (ages 6-8) and 3-4 mm (8-12) in 07 s1 and 15 r6; 5 mm in 04 s7 and 05 s11; 400 px in 01 s1 |
| Ink coverage alarm | above 22 % (`process.py`, `lineart.py`; owner 07 s8) | approved Book 1 pages 14.4-16.5 %; 11 klein pages 10.0-14.1 %; the one page logged as too dense 30.1 % | 15 % (01 s1) would flag 4 of the 6 approved pages; 18 % (05 s11); the "4-12 % target" (05, 07, 15) lies below all six |
| Solid black | 0.6 in² per page, strokes wider than 0.08 in (`process.py`, `scene_gate.py`; owner 07 s3) | approved 0.01-0.29; pages with a logged fill 1.90 and 2.40; b2 scene_09 0.66 from one black wristband | "blob above 1.5 % of the page" (02 s9) |
| Grey | 1 % of raw pixels at 70-200 after a 5 x 5 opening (`process.py`); gate 0.01 | 0.0001-0.0079 on the first 18 pages; 0.0365 on the v2 scene_08 (flagged) | - |
| Specks and fills | specks under 0.0004 in² removed; fills with a core of 0.02 in² or a 0.3 in span hollowed, 0.03 in border kept (`process.py`) | b2 scene_06 1.90 to 0.03 in² (journal card) | "do not hollow by code" (07 r8, s12) |
| Tiny-island alarm | none in force | 72-341 on approved pages | "more than about 60 = clutter" (07 s8) fires on 6 of 6 approved pages |
| Cast per generation | klein 4B: 2 named faces; 3 = warning; 4 or more = error; at most 4 reference images; a composite figure layer holds at most 2 (`tools/validate_specs.py`; owner 09 r2) | prompt v1: no clean pass in 6 klein images with 3+ named (b2 scene_01, 02, 03, 10, 12, 21) nor in 2 with two (06 leak, 09 swap); sheets 4 of 5 by eye | "3 or fewer" (09 r2), "1 safe, 2 strict" (04 r9), "1-2" (12 r3); Gemini "3-5" (09 r2) and "3-4" (04 r9) |
| Canvas | klein 816 x 1024 px (`queue/request.json`, `draw.yml`) for the 7.0 x 8.75 in art box; print art 4200 x 5250 at 600 DPI, 2100 x 2625 at 300; page 8.5 x 11 in (owner 07 s9) | Gemini pages arrived as 928 x 1152 | 832 x 1088 (10 s5), 832 x 1072 (13 r13) |
| Engine | sd.cpp `master-1154-3d0df00`, klein 4B Q8_0, 4 steps, cfg 1.0, Euler, rng `cuda` (`draw.yml`, `ci_draw.py`; owner 10 s5) | read back from the metadata of 16 raw pages | - |
| Seeds | 101 x scene number + 2000 x variant; targets `9`, `9~1`, `9~2` give 909, 2909, 4909 (`spec_v2.py`, `ci_draw.py`) | dry run | - |
| Runner time | about 38 min per klein image: median 37, range 18-60, n = 16 (`manifest.json`) | 1 reference: 22-51 min, n = 12 | "35-60" (12 s3), "33-60" (16 s4) |
| Reader input | 28 px patches; long edge 1,568 px and 1,568 visual tokens, or 2,576 px and 4,784 tokens on Claude 4.7 and later (owner: this file) [source] | raw 816 x 1024 = 1,110 tokens, not resized | - |
| Smallest face | 8 % of image height = 82 px at 1024 (02 r11) | no ids: uncalibrated | - |

### 3. The benchmark suite (ten fixed specs)
Storage: a book folder `bench/`, so every tool works unchanged with `BOOK_DIR=bench`: `bench/story/story.json` (`characters` copied from Book 2, `"scenes": []`), `bench/story/scenes_v2.json` (tags, roster and the ten specs in the format of 17 s1, written as `specs_v2/scene_NN.json` and merged with `tools/merge_specs.py`), and `bench/story/refs.json` pointing at its own copies of the sheets in `bench/story/refs/`. Queue with `{"book": "bench", "targets": ["8", "8~1", "8~2"]}`, fetch with `tools/fetch_run.py RUN_ID bench`, review with `workflows/gate_review.js` and `book: "bench"`. Checked in a scratch copy: all ten specs pass `tools/validate_specs.py` (one warning, three faces) and `ci_draw.py --dry-run` prints the names and seeds below. Not yet run in CI. [tested: dry run only]

| Id | Bench scene: seeds | Class (the logged failure it guards) | Picture | Expected count table | Camera |
|---|---|---|---|---|---|
| B01 | 31: 3131, 5131, 7131 | solo sheet (off-model MS_HOSHI sheet, black patches, hidden wristband) | KOTA alone, front view, calm face, arms away, empty open hands, blank white | people 1; KOTA 1; hands 2 with 5 digits each; props 0; text 0; solid black under 0.6 in² | full, eye-level |
| B02 | 8: 808, 2808, 4808 | solo scene in an empty place (EXTRA: crowd in b2 scene_08) | KOTA alone on the empty court at sunset, bouncing the ball | people 1; basketball 1; hoop 1; text 0 | very wide, high |
| B03 | 9: 909, 2909, 4909 | pair with props and moods (SWAP: b2 scene_09) | KOTA sad, hugging the ball; AIKO listening with a notebook; one bench | people 2; each named 1; basketball 1 with KOTA; notebook 1 with AIKO; bench 1; both moods right | medium, eye-level |
| B04 | 33: 3333, 5333, 7333 | pair in contact (LEAK between the two spiky-haired boys: b2 scene_06; merged limbs) | KOTA and KENTA high five, palms meet between their heads | people 2; each named 1; 4 arms, 4 legs; sweatband on KOTA only, pencil on KENTA only; palms touch; hoop 1 | full, eye-level |
| B05 | 10: 1010, 3010, 5010 | three named (DUP, hybrid EXTRA, LEAK: b2 scene_02, 10, 21) | KENTA offers his hand to seated KOTA; AIKO watches from the bench | people 3; each named 1; look-alike pairs 0; basketball 1; bench 1; hoop 1 | full, low |
| B06 | 32: 3232, 5232, 7232 | hands close-up (ANAT: our logs hold no hand defect, so hands were never measured) | KOTA holds the ball in front of his chest with both hands, fingers spread | people 1; hands 2; digits 5 + 5; basketball 1; text 0 | close-up, eye-level |
| B07 | 34: 3434, 5434, 7434 | low angle (a low angle came out eye-level in Book 1, 09) | SHO jumps under the hoop, seen from the floor | people 1; hoop 1; 2 arms, 2 legs; the blind reader says "seen from below" | full, low |
| B08 | 35: 3535, 5535, 7535 | outfit change (sheet clothing beats the words: b2 scene_21; 21 r1) | KOTA dribbles in the team T-shirt with one star outline | people 1; outfit right (no collar, no necktie); basketball 1; letters and numbers 0 | medium, eye-level |
| B09 | 36: 3636, 5636, 7636 | text-prone props (TEXT: b1 scene_04 second attempt, b2 scene_21) | YUMI shows an open book; empty chalkboard, clock without numbers, plain book spines | people 1; book 1; chalkboard 1; clock 1; text marks 0 | wide, eye-level |
| B10 | 37: 3737, 5737, 7737 | child + animal (no case in our logs: an untested class) | AIKO kneels and offers an open hand to one small white dove | people 1; dove 1 with 1 head, 1 beak, 2 wings, 2 legs; 5 digits on the open hand; text 0 | medium, high |

- B02, B03 and B05 are frozen copies of Book 2 scenes 8, 9 and 10, so pages already drawn count as results: the built prompts hash to aec54292 (B02, equal to the drawn scene_08 and scene_08_s2), 84e69ec6 (B03) and 7dc7554a (B05, equal to scene_10_s2). Their first seed is the one on which prompt v1 failed: when v1 is an arm, use only the later seeds.
- B08 runs with the uniform sheet until `KOTA_J` is approved (silent fallback, 21 r5) and should fail on outfit until then: a canary that has to start passing.
- Sizes: smoke = B02, B03, B05, B06 on the first seed (4 images, about 2.5 runner-hours, one parallel wave); core = ten specs on the first seed; full = 30 images (about 19 runner-hours, two waves of 20 jobs, 16 s4).
- Never edit a benchmark spec or its sheets. A changed spec gets a new scene number and the old rows stay in the log. The suite is a regression test; the goal remains the first-try pass rate of real book pages.

| To compare | Arms | Size |
|---|---|---|
| prompt versions | old and new builder, same seeds | full on the specs the change targets, core on the others (regression check) |
| models | same specs; same seeds where the engine takes one (Gemini through Figma: seed control unverified, so 3 independent images) | core first (10 images = one Gemini day), full where the two differ |
| sd.cpp releases | old pin and new pin | A/A first: one spec, one seed, both pins; identical pixels end the test, otherwise smoke, then core |
| settings (steps, quantisation, size, reference size or order) | one setting changed | 3 seeds on the spec the setting should affect, plus smoke |

Results: append one line per image to `bench/results.jsonl`: the fields of 16 s6 plus `bench`, `arm`, `commit` (the commit that queued the batch: it pins builder, specs and sheets together), `engine` and `prompt_sha`. A real row, not judged when this was written: `{"image":"scene_08","bench":"B02","arm":"prompt-v2","commit":"9f9a1cf","engine":"sdcpp master-1154-3d0df00","seed":808,"steps":4,"size":"816x1024","model":"flux-2-klein-4b-Q8_0.gguf","prompt_sha":"aec54292","minutes":37,"verdict":null,"reasons":[]}`
```python
import hashlib, json, pathlib, re                          # bench_log.py: who made the image (read from the PNG) and what the gate said
from PIL import Image
def row(png, review=None, **extra):                        # extra: bench="B02", arm="prompt-v2", commit="9f9a1cf", engine="sdcpp master-1154-3d0df00", minutes=37
    par = Image.open(png).info.get("parameters", "")       # sd-cli stores prompt + settings in every PNG it saves
    get = lambda k: (re.search(rf"\b{k}: ([^,\n]+)", par) or ["", ""])[1]
    r = {"image": pathlib.Path(png).stem, "seed": int(get("Seed") or -1), "steps": int(get("Steps") or 0), "size": get("Size"),
         "model": get("Model"), "prompt_sha": hashlib.sha1(par.rsplit("\nCFG scale:", 1)[0].encode()).hexdigest()[:8], **extra}
    if review and pathlib.Path(review).exists():
        g = json.loads(pathlib.Path(review).read_text(encoding="utf-8")).get("gate") or {}
        r.update(verdict=g.get("verdict"), reasons=(g.get("redo") or []) + (g.get("fix") or []))
    return r                                               # append json.dumps(r) to the log; never rewrite old lines
```
The hash equals `hashlib.sha1(spec_v2.build("8")["text"].encode()).hexdigest()[:8]`, so a row can be matched to a spec without the image. Gemini pages carry no prompt (only IPTC and XMP blocks): log their prompt text by hand. [tested]

### 4. Experiment design at about 40 minutes per image
One folder per arm (`bench-E7a`, `bench-E7b`, copies of `bench/`): equal scene numbers give equal seeds, file names and review files never collide, and `diff -r` of the two folders is the proof of one variable. Only a change inside the builder code needs two commits instead; then judge arm A and move its `pages/reviews` aside before fetching arm B. The card (commit it with the queue request; the journal holds the result):
```
EXPERIMENT E7 - written before queueing
Question:  Does deleting the classmates sentence empty the court in a solo scene?
Decision:  yes -> the builder never writes that sentence; no -> restage solo scenes instead
Variable:  ONE: the sentence "Any other classmates ..." present or absent; diff -r bench-E7a bench-E7b shows that line only
Arms:      A with the sentence, B without. Spec B02, seeds 2808 4808 6808, same engine pin, same sheets in the same order
Measure:   people_total in the gate review (expected 1). Nothing else decides.
Expect:    A passes 0-1 of 3, B passes 3 of 3
Stop rule: 6 images. 0/3 against 3/3 = tested. A gain of two = draw seeds +8000 and +10000 for both arms, then read the
           5-seed line. Anything else = no effect shown; the question is closed, not re-asked with new wording.
Cost:      6 images, about 4 runner-hours, one wave per arm
```
Reading 3 seeds per arm (A = old, B = new; chance that B is truly better with a flat prior, and the exact one-sided test; computed 2026-11-29):

| Passes A -> B | 0 -> 3 | 0 -> 2 or 1 -> 3 | one more pass (0 -> 1, 1 -> 2, 2 -> 3) | equal | 3 -> 0 |
|---|---|---|---|---|---|
| chance B is better | 0.99 | 0.93 | 0.76-0.79 | 0.50 | 0.01 |
| one-sided p | 0.05 | 0.20 | 0.50 | - | - |
| write | [tested] | observed; extend to 5 seeds per arm | nothing: log "no result" | nothing | [tested] as harm |

With 5 seeds per arm a gain of three or more passes (0 -> 3, 1 -> 4, 2 -> 5) gives 0.96-0.97, and 0 -> 4 or 1 -> 5 gives 0.99. One seed per arm proves nothing about a structural outcome, whatever the picture looks like.

The re-roll trap: a changed prompt redraws the picture even on the same seed (b2 scene_08.v1 and scene_08, both seed 808, differ in 74 % of their pixels), so a failure that was partly luck can vanish after any change. Two guards: seeds fixed before the first result, and for a small wording change a placebo arm (one harmless sentence added) that shows how often the failure disappears by itself.

Confounds seen in our own log:

| Confound | What happened here | Guard |
|---|---|---|
| Package change | Prompt v1 to v2 changed together: the style block (v1 asks for varied line weight, spiky hair and "manga speed lines and effect lines"; v2 for even medium outlines), the character description list (dropped), the classmates and "appears only once" sentences (dropped), the scene text (bound sentences, positions, "Exactly N"), the reference layout (a row of up to 4 became one image per character), the wording of the reference note, and outfit sheets | A pair such as scene_08.v1 against scene_08 tests the package. To credit one part, add an arm that differs in that part alone (v2 with the old sentence put back) |
| Reference content | Commit 2db6e79 replaced KOTA.png (398 KB to 101 KB, "cleaned reference sheets") after batch E1 was drawn; an outfit sheet that is missing is replaced silently (21 r5) | Frozen sheet copies in `bench/`; `commit` in every row; read the `refs` list of the run before comparing |
| Reference order | sd.cpp numbers references in the order they are passed (`ref_index_mode = "increase"` in the program stored in the PNG) and the v2 builder takes that order from `named` | Reordering the characters of a spec also reorders the references: hold the order, or make it the variable |
| Seed chosen after the result | Open questions 1-5 of 09 re-run exactly the scenes that failed | Fixed seeds; later seeds only for any arm that includes the old version |
| Runner speed | 22-51 min for one reference (n = 12); the same job took 22 and 37 min | Medians of 3 or more; ignore gaps under 1.5x |
| Engine pin | The PNG says only "Version: stable-diffusion.cpp"; the release name is in `draw.yml` | `engine` in every row; never bump the pin inside an experiment |
| Same-seed noise | Unknown whether two runners give identical pixels for one seed and one prompt | A/A once per engine pin: queue one target in two runs, then `python -c "import cv2,sys;a,b=(cv2.imread(p,0) for p in sys.argv[1:3]);print((a!=b).mean())" a.png b.png` (0.0 = identical) |
| Reader drift | A different reviewer prompt or model between the arms | Same `gate_review.js` and same model for both arms, back to back; readers never learn which arm an image belongs to |

### 5. Reader calibration (how much the gate misses)
The set (no image is generated: only agent calls):

| Part | Images | Known truth |
|---|---|---|
| Real rejects | b2 scene_01, 03, 08 (the v1 image, now `scene_08.v1.png`), 09, 10, 12, 21; both attempts of b1 scene_04 | 23 logged defects: LEAK 6, DUP 4, EXTRA 3, SWAP 3, TEXT 2, look-alike pair 1, COLLAGE 1, FILL 1, wrong outfit 1, odd shapes 1. Not one hand defect |
| Code-made | `plant()` below on clean pages: `dup` (a pasted twin), `swap` (two heads exchanged), `finger` (one finger erased), `text` (a small mark). 5 per kind for a first pass, 10 for a number worth quoting | one known defect each, with its box |
| Clean controls | Book 1 pages 1, 2, 3, 5, 6, 7 and the approved sheets | no known defect: they measure false alarms. They were approved by eye, so check every alarm on them: it may be real |

Scoring: a defect counts as caught only when the review file shows it in the right field: DUP or pasted twin = `named_counts` at 2 or more, `people_total` above the maximum, or `lookalike_pairs`; EXTRA = `people_total`; SWAP or exchanged heads = a `roles` flag or `signature_misuse`; LEAK = `signature_misuse`; finger = `hands.wrong`; TEXT = `text_marks`; COLLAGE = `setting_ok` false; FILL = the `lineart` numbers (code, not a reader). Miss rate per kind = not caught / planted. Quote it with its bound: 0 missed of 5 still allows 45 %, of 10 allows 26 %, of 20 allows 14 %. Pasted defects have visible paste edges and are easier than real ones, so a planted miss rate is a floor.

Two gaps to close first: `workflows/gate_review.js` hands both reader reports to the judge and then drops them, and it does not return the judge's `blind_readers_missed` list, so today only the gate as a whole can be scored. Saving the two reports beside the review file gives a miss rate per reader. With both saved, estimate what both missed: reader 1 finds n1 defects, reader 2 finds n2, m in common; the total is about (n1 + 1)(n2 + 1)/(m + 1) - 1. Found 8 and 7 with 6 shared: about 9 exist and 9 were found. Found 6 and 5 with 2 shared: about 13 exist, 9 found, 4 hidden. Two readers running the same model are not independent, so the real total is higher. [source for the formula; its use here is knowledge]

Inspection protocol (the order matters):
1. Raw image first. Klein raw pages (816 x 1024, 30 x 37 patches) and Gemini raw pages (928 x 1152) are read at full size. A 300 or 600 DPI page comes down to about 980 x 1225 on standard-tier readers and about 1725 x 2155 on high-resolution ones and holds no more information than the raw. Judge print craft by `lineart.py` numbers, not by eye.
2. Count before boxes: the blind read-back of 17 s2 on the clean raw image.
3. Boxes file `pages/boxes/<name>.json`: `[{"n": 1, "box": [x0, y0, x1, y1], "head": [...], "hands": [[...], [...]]}]`, numbered left to right. `overlay()` draws it; from here on every statement says "person 2", never "the boy on the right". A person seen outside the boxes is reported as unboxed.
4. Crops through `crop_up()` for every person, head and hand: native pixels enlarged to 560 px or more on the short side (20 patches). On b2 scene_09 the hand boxes were 55-77 px wide, 2-3 patches; only the enlarged crop made the finger lines countable. A hand under about 40 px in the raw is "not clearly visible" for the count table (starting value: plant `finger` at three hand sizes to calibrate it).
5. Digits are named one by one ("thumb, index, ...") instead of reported as a number, on a crop without scenery: readers lean toward the usual count, and in one study removing the background nearly doubled counting accuracy. [source]
6. Extra views: mirrored copy (`cv2.flip(im, 1)`, the painter's check for lopsided faces; its value for a model reader is unmeasured, so test it on the planted set), `silhouette()` for sheets and figure layers (on a full scene the scenery merges into the blob; 04 s2 compares silhouettes), `bucket()` for leaks (07 s8), the sheet beside the page crop, and one contact sheet per character across all pages of a book for drift: `cv2.hconcat([cv2.resize(c, (c.shape[1] * 320 // c.shape[0], 320)) for c in crops])`.
7. Nothing handed to a reader is longer than 1,568 px unless the reader is known to be high-resolution, and never longer than 2,000 px.
```python
import cv2, numpy as np                                    # views.py (OpenCV + NumPy; boxes are [x0, y0, x1, y1] in raw-image pixels)
FONT = cv2.FONT_HERSHEY_SIMPLEX                            # Pillow text drawing fails in this venv (path too long): use cv2.putText
def crop_up(im, box, min_side=560):
    x0, y0, x1, y1 = box; c = im[y0:y1, x0:x1]; k = max(1, -(-min_side // min(c.shape[:2])))
    return cv2.resize(c, None, fx=k, fy=k, interpolation=cv2.INTER_LANCZOS4)
def overlay(im, people):
    out = im.copy()
    for p in people:
        x0, y0, x1, y1 = p["box"]; cv2.rectangle(out, (x0, y0), (x1, y1), (0, 0, 255), 3); cv2.putText(out, str(p["n"]), (x0 + 8, y0 + 44), FONT, 1.5, (0, 0, 255), 4)
    return out
def silhouette(im):                                        # everything that is not paper turns black
    ink = (cv2.cvtColor(im, cv2.COLOR_BGR2GRAY) < 128).astype(np.uint8)
    bg = 1 - cv2.morphologyEx(ink, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)); h, w = bg.shape
    for x, y in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]:
        if bg[y, x] == 1: cv2.floodFill(bg, None, (x, y), 2)
    return np.where(bg == 2, 255, 0).astype(np.uint8)
def bucket(im, dpi, min_in2=0.02, seed=7):                 # one pastel per closed region; raw page: dpi = width / 7.0
    n, lab, st, _ = cv2.connectedComponentsWithStats((cv2.cvtColor(im, cv2.COLOR_BGR2GRAY) >= 128).astype(np.uint8), 4)
    pal = np.random.default_rng(seed).integers(140, 256, (n, 3)).astype(np.uint8)
    pal[st[:, cv2.CC_STAT_AREA] < min_in2 * dpi * dpi] = 255; pal[0] = 0
    return pal[lab]
def plant(im, kind, a, b=None):                            # a copy with ONE known defect; log kind and boxes as the truth
    out = im.copy()
    if kind == "dup":                                      # a = person box, b = (x, y): a 60 % copy, a background twin
        c = cv2.resize(out[a[1]:a[3], a[0]:a[2]], None, fx=.6, fy=.6, interpolation=cv2.INTER_AREA)
        out[b[1]:b[1] + c.shape[0], b[0]:b[0] + c.shape[1]] = c
    elif kind == "swap":                                   # a, b = two head boxes
        ca, cb = out[a[1]:a[3], a[0]:a[2]].copy(), out[b[1]:b[3], b[0]:b[2]].copy()
        out[a[1]:a[3], a[0]:a[2]] = cv2.resize(cb, (a[2] - a[0], a[3] - a[1]))
        out[b[1]:b[3], b[0]:b[2]] = cv2.resize(ca, (b[2] - b[0], b[3] - b[1]))
    elif kind == "finger":                                 # a = box over one finger, b = two points that close the outline
        cv2.rectangle(out, a[:2], a[2:], (255, 255, 255), -1); cv2.line(out, b[0], b[1], (0, 0, 0), 3)
    elif kind == "text":                                   # a = (x, y)
        cv2.putText(out, "R7", a, FONT, 1.2, (0, 0, 0), 3)
    return out
```
All five functions ran on b2 scene_09 and the KOTA sheet in under a second (OpenCV 5.1, NumPy 2.5). [tested]

### 6. Calibrating a threshold
1. Name the one failure code (16 s2) the number is meant to catch.
2. Good set = pages approved through the gate. Bad set = pages a human rejected for that code. Not all rejected pages: a page rejected for a duplicate has a normal ink coverage.
3. Compute the number on both sets with the script that will enforce it (same DPI, same binarisation).
4. Run `calibrate()`. With a clean gap the line goes into the gap; without one, take the best J and write down the misses and false alarms you accept.
5. Under 10 pages per class the result is provisional: keep the enforced number unless it raises false alarms on approved pages.
6. Record value, n good, n bad, date and script in the owner file and in section 2. Repeat per book and per model: line weight and density move with both.
7. A similarity score (CCIP, DINO: 12 s10, 16 s5) is calibrated the same way on pairs: same-character crop pairs as good, different-character pairs as bad.
```python
import numpy as np                                         # calibrate.py: where to put the alarm line of ONE number
def calibrate(good, bad, alarm_when="high"):               # good = approved pages; bad = pages rejected for the defect this number targets
    s = 1 if alarm_when == "high" else -1
    g, b = s * np.asarray(good, float), s * np.asarray(bad, float)
    v = np.unique(np.concatenate([g, b])); cuts = (v[:-1] + v[1:]) / 2            # midpoints between neighbouring values
    J, cut = max(((b > c).mean() - (g > c).mean(), c) for c in cuts)              # Youden's J = hit rate - false-alarm rate
    return {"cut": round(float(s * cut), 4), "J": round(float(J), 2), "false_alarms": int((g > cut).sum()),
            "misses": int((b <= cut).sum()), "n_good": len(g), "n_bad": len(b), "clean_gap": bool(g.max() < b.min()),
            "grade": "calibrated" if min(len(g), len(b)) >= 10 else "provisional: need 10+ pages per class"}
```
Worked example with our own numbers [tested]: `calibrate([0.151, 0.145, 0.156, 0.144, 0.158, 0.165], [0.301])` returns cut 0.233, J 1.0, a clean gap, grade provisional (one bad page). So 22 % stays; a 15 % line raises 4 false alarms on the six approved pages, 18 % and 22 % raise none.

The queue (every number below is in use or proposed without calibration):

| Number | Where | Sets needed | State on 2026-11-29 |
|---|---|---|---|
| ink alarm 15 / 18 / 22 % | 01 s1, 05 s11, 07 s8 | approved against rejected as too dense | provisional 0.23 (6 good, 1 bad): keep 22, retire 15 and 18 |
| tiny islands above 60; colourable regions 40-120, over 200 = clutter | 07 s1, s8 | approved against rejected as cluttered | 60 fails on 6 of 6 approved pages; approved pages have 82-144 regions; no cluttered page logged |
| solid black 0.6 in²; blob above 1.5 % of the page | 07 s3, 02 s9 | approved against FILL pages | gap between 0.29 and 1.90 on 6 + 2 pages: keep 0.6, the fix is free in code |
| head-region IoU 0.80 | 04 s2 | sheet pairs a human calls distinct against confusable | code never run |
| face under 8 % of image height; hand under 40 px | 02 r11, section 5 here | faces and hands on gated pages; planted `finger` at three sizes | no data |
| DINO margin 0.05; CCIP 0.20 (library default 0.178) | 12 s10, 16 s5 | same-character against different-character crop pairs from approved pages | tools not installed |
| tagger cuts (character 0.30, rating 0.90); OCR 3+ characters | 16 s5 | approved pages (all must pass) against planted `text` | tools not installed |
| difference hash under 20 of 256 bits; leak test (+5 regions, background share 0.75) | 07 s8 | page pairs judged repeats; pages with a known gap | never run |
| stroke percentiles and specks under 25 px (01 s1); quiet space 25-35 %, main figure 50-65 % of page height, caption band 15-20 % (05) | 01, 05 | approved pages first (measure the range), then pages rejected for that reason | never measured |

### 7. Progress metrics (the numbers named in CURRICULUM)
| Metric | Definition |
|---|---|
| First-try pass rate | pages whose first image (first attempt of the base seed) got PASS / pages judged. Drawing more seeds in parallel cannot inflate it |
| Image pass rate | images with PASS / images judged: the per-seed success rate the benchmark estimates |
| Redraws per approved page | images of the page judged before its first PASS; mean over approved pages |
| Runner minutes per approved page | seconds of every image of the book, failures and layers included, / 60 / approved pages |
| Tested rules with ids | rule lines carrying `[tested` and naming an image or a script run. Counting bare marks rewards loose marking |
```python
import json, pathlib, re, sys                              # progress.py <book folder>: reads pages/reviews/*.json and pages/raw/manifest.json
book = pathlib.Path(sys.argv[1]); refs = pathlib.Path("skill/anime-art-studio/references")
man = json.loads((book / "pages/raw/manifest.json").read_text(encoding="utf-8"))
verdict = {f.stem: (json.loads(f.read_text(encoding="utf-8")).get("gate") or {}).get("verdict") for f in (book / "pages/reviews").glob("*.json")}
pages, secs = {}, 0
for name, e in man.items():
    secs += sum(a.get("seconds") or 0 for a in e["attempts"])          # every image costs time: layers and failures too
    m = re.fullmatch(r"scene_(\d+)(?:_s(\d+))?", name)                  # whole pages only; layers carry a suffix
    for i, a in enumerate(e["attempts"] if m else []):                  # an image that was redrawn counts as REDO
        pages.setdefault(int(m[1]), []).append((i, int(m[2] or 0), verdict.get(name) if i == len(e["attempts"]) - 1 else "REDO"))
judged = {n: sorted(v) for n, v in pages.items() if any(x[2] for x in v)}
ok = {n: v for n, v in judged.items() if any(x[2] == "PASS" for x in v)}
redraws = [next(i for i, x in enumerate(v) if x[2] == "PASS") for v in ok.values()]
imgs = [x[2] for v in judged.values() for x in v if x[2]]
tested = sum(len(re.findall(r"^\s*\d+\..*\[tested", f.read_text(encoding="utf-8").split("## Details")[0], re.M)) for f in refs.glob("[0-9]*.md"))
print(f"pages judged {len(judged)} | first-try pass {sum(v[0][2] == 'PASS' for v in judged.values())}/{len(judged)} | image pass rate "
      f"{imgs.count('PASS')}/{len(imgs)} | approved {len(ok)} | redraws per approved page {sum(redraws) / max(1, len(ok)):.2f} | runner "
      f"minutes per approved page {secs / 60 / max(1, len(ok)):.0f} (total {secs / 60:.0f}) | rule lines marked [tested] {tested}")
```
Checked on a synthetic folder (4 pages, 6 images: first-try 1/4, images 2/6, redraws 0.50, 116 minutes per approved page) and on `book2` (rule 16). Review files are overwritten when a name is judged again, so the history of a page lives only in the manifest and in the JSONL log: append the row at judge time. [tested]

### 8. Ideas borrowed from text-to-image benchmarks (abstracts and READMEs only; no code, data or prompts taken)
| Benchmark (licence) | Idea | Where it lives here |
|---|---|---|
| GenEval (MIT) | six object-level tasks (single object, two objects, counting, colours, position, colour attribution); several images per prompt; one result line per image with `correct` and `reason` | one check per row of the count table; `reasons` in every log row |
| T2I-CompBench++ (MIT) | attribute binding, spatial and non-spatial relations, numeracy, complex prompts; 10 images per prompt with the same fixed seeds for every method | fixed seeds across arms; B03 = binding, B05 = numeracy |
| TIFA (Apache-2.0) | questions made from the text and answered from the image; counting, spatial relations and multi-object scenes were the weak points | the spec is our question list; the weak points are our B03-B05 |
| DSG (Apache-2.0) | atomic questions in a dependency graph; a child answer is void when its parent fails | never score a role when its character is missing or doubled: log `n/a`, not `ok` |
| GenAI-Bench (code Apache-2.0) | attributes, relationships and higher-order reasoning such as logic and comparison | statements of absence ("nobody else", "no numbers") get their own specs: B02, B09 |
| PartiPrompts (Apache-2.0) | 1,632 prompts tagged on two axes, category and challenge | every benchmark row carries a class and the failure code it guards |
| HEIM (Apache-2.0) | 12 aspects, among them alignment, quality, originality and efficiency; no model led in all | report minutes and originality beside the pass rate; never one score |
| ViStoryBench (code Apache-2.0, data MIT) | character consistency, style similarity, prompt alignment, aesthetics, copy-paste of the reference; one result folder per run with its metadata | COLLAGE is our copy-paste check; contact sheets; `commit` and `engine` in every row |
| DreamBench++ (Apache-2.0) | nine prompts of rising difficulty per reference image | the B01, B03, B05 ladder on one hero |
| RichHF-18K (no licence: idea only) | separate scores for artifacts and for text mismatch, with marked regions and the mismatched prompt words | log which person box and which spec field failed |
| HAD (no licence: idea only) | body artifacts sorted into distorted, missing and extra parts | planted kinds: `swap`, `finger`, `dup` |
| "VLMs are biased" (code MIT) | counterfactual images made by code; strong readers averaged 17 % when counting on them; removing the background helped by 21 points | planted defects; scenery-free crops; digits named one by one |

## Pitfalls
- A mark without ids. 115 rule lines said [tested] and 79 of them named no image. At the weekly review each one gets its ids or drops a grade.
- Old passes as controls. The six Book 1 pages were approved by eye before the gate existed; until they are re-read they are "not yet failed", not "good".
- Reading the cleaned page for content, or drawing boxes before the count: the first shrinks the picture, the second hands every reader the box-maker's head count.
- Calibrating on every rejected page: content rejects have normal print numbers and make a good metric look useless.
- Tuning prompts until the ten specs pass and calling the method fixed. Keep one book batch as the real test after every benchmark win.
- Extending an experiment because the result is almost there, without a stop rule written in advance: every extra look raises the chance of a false win.
- Comparing an image drawn before a sheet, a pin or a builder changed with one drawn after: check `commit` and `prompt_sha` first.
- `tools/pull_drawn.py` skips an image whose seed and source equal the last attempt of that name, so the second arm of a same-seed A/B in one folder would be ignored; `tools/fetch_run.py` fetches by run and keeps the older image as `.vN.png`. Both write only source, run, seed, seconds and refs to the manifest: quantisation, steps, size and the prompt are in the raw PNG alone (the cleaned 300 and 600 DPI files carry no metadata).
- Planted defects only prove that a reader can fail: a reader that catches every pasted twin can still miss a real one.
- Facts here that will age: on 2026-11-29 batch E1 was still arriving (scene_09 v2 not fetched, nothing judged), `KOTA_J` was not approved, and no image of the seven new benchmark specs existed.
- Unverified: whether one seed gives identical pixels on two runners; whether Gemini through Figma accepts a seed; whether the reading tool resizes below 2,000 px; `bench/` in CI; every reader miss rate.

## Sources
- This repo, read or run 2026-11-29: `pages/qc_log.md`, `book2/pages/qc_log.md`, both `qc_auto.json`, `book2/pages/raw/manifest.json`, PNG metadata of 16 raw pages, `tools/prompt.py`, `spec_v2.py`, `refs.py`, `ci_draw.py`, `process.py`, `validate_specs.py`, `pull_drawn.py`, `fetch_run.py`, `.github/workflows/draw.yml`, `workflows/gate_review.js`, `scripts/scene_gate.py`, `scripts/lineart.py`, git history (9f9a1cf, 2db6e79) - every [tested] number in this file. Tools used: OpenCV (Apache-2.0), NumPy (BSD-3-Clause), Pillow (MIT-CMU), Python standard library; nothing new installed - checked 2026-11-29
- https://platform.claude.com/docs/en/build-with-claude/vision - 28 px patches, token formula, 1,568 px / 1,568 tokens and 2,576 px / 4,784 tokens tiers, oversized images are downscaled, weak on very small images and on exact counts - checked 2026-11-29
- https://github.com/leejet/stable-diffusion.cpp (`docs/guides/generation_metadata.md`, `examples/cli/README.md`) - PNG chunks `parameters` and `dgl`, `-M metadata`, default seed 42, same files and backends when comparing results - MIT - checked 2026-11-29
- https://github.com/djghosh13/geneval - six tasks, 4 images per prompt, JSONL with `correct` and `reason` - MIT - checked 2026-11-29
- https://github.com/Karine-Huang/T2I-CompBench - categories, 10 images per prompt, fixed seeds for all methods - MIT - checked 2026-11-29
- https://arxiv.org/abs/2303.11897 and https://github.com/Yushi-Hu/tifa - question answering metric, 12 categories, weak points - Apache-2.0 - checked 2026-11-29
- https://github.com/j-min/DSG - atomic questions, dependency graph, void child answers - Apache-2.0 - checked 2026-11-29
- https://arxiv.org/abs/2406.13743 and https://github.com/linzhiqiu/t2v_metrics - skills named in the abstract; VQAScore code - Apache-2.0 - checked 2026-11-29
- https://github.com/google-research/parti and https://huggingface.co/datasets/nateraw/parti-prompts - 1,632 prompts, category and challenge axes - Apache-2.0 - checked 2026-11-29
- https://arxiv.org/abs/2311.04287 - HEIM: 12 aspects, 62 scenarios, 26 models (framework repo stanford-crfm/helm, Apache-2.0) - checked 2026-11-29
- https://github.com/ViStoryBench/vistorybench and https://arxiv.org/abs/2505.24862 - evaluation dimensions, result folders per run - code Apache-2.0, dataset MIT - checked 2026-11-29
- https://github.com/yuangpeng/dreambench_plus - 150 images, 9 prompts each by difficulty - Apache-2.0 - checked 2026-11-29
- https://github.com/google-research-datasets/richhf-18k - artifact and misalignment scores, heatmaps, token labels - no licence file (ideas only) - checked 2026-11-29
- https://arxiv.org/abs/2411.13842 and https://github.com/wangkaihong/HADM - distorted, missing, extra body parts; 37,000 annotated images - no licence file (ideas only) - checked 2026-11-29
- https://arxiv.org/abs/2505.23941 and https://github.com/anvo25/vlms-are-biased - 17.05 % counting accuracy on counterfactual images, +21.09 points without background, code-made test images - code MIT - checked 2026-11-29
- https://en.wikipedia.org/wiki/Rule_of_three_(statistics) , https://en.wikipedia.org/wiki/Mark_and_recapture , https://en.wikipedia.org/wiki/Youden%27s_J_statistic - the 3/n bound and its exact formula; the Lincoln-Petersen and Chapman estimators and their assumptions; J = sensitivity + specificity - 1 with the cut-off at its maximum - text CC BY-SA 4.0 - checked 2026-11-29
- Own calculations, 2026-11-29: the 3-seed and 5-seed tables (Beta posteriors with a flat prior, checked by a 2-million-draw simulation; Fisher exact one-sided p) and the resized sizes of our page formats (the same code reproduces the examples of the vision docs)
