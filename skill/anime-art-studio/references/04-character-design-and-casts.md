# Character Design and Casts an AI Model Will Not Confuse
Tags: character design, shape language, silhouette, cast, model sheet, turnaround, expression sheet, signature feature, attribute leakage, role swap, duplicates, prompt description, originality, look-alike, children, coloring book
Read this when: you are inventing a character, writing or fixing a character description for prompts, planning a cast for a book, building a reference sheet, or a page came back with swapped/merged/duplicated characters.
Level: 3

## Rules (the short version)
1. Give every character ONE dominant shape (round / square / triangle) and make head, hair and body repeat it. [knowledge]
2. Design the hair silhouette first: it must be recognisable as a solid black blob at 64 px tall. If two cast members' blobs look alike, redesign one. [knowledge]
3. One or two signature features per character, no more; each feature must be unique in the whole cast (never two bandages, two sweatbands, two ponytails). [tested]
4. Signature features must be big line-art shapes on the head or upper body, not colour, not tiny details, not things below the knee. [tested]
5. Spread the cast over at least 4 independent axes: hair silhouette, height/build, head accessory, clothing cut. Any two characters must differ on 3 or more. [knowledge]
6. Write each description as a self-contained block: no "same as", "like X", "taller than Y", "X's friend". Use absolute words (tallest in the picture, head-height counts). [tested]
7. Describe what the model actually drew, not what you wished for: after a sheet is approved, rewrite the text to match the approved image. [tested]
8. Paste the description word-for-word every time; never paraphrase a character between pages. [tested]
9. Cap the picture: FLUX.2 klein 4B = 1 named character is safe, 2 needs strict binding and QC, 3+ is a gamble, 7 failed [tested, small sample]; Gemini = up to 3-4 named, more only as simple background figures [knowledge, unverified: no Gemini rows in the Book 2 log].
10. State the head count and forbid extras in every scene ("exactly two children in the picture, nobody else"). Delete any boilerplate sentence about "other classmates". [tested]
11. Bind props and emotions to a named owner in the same sentence as the name ("KOTA hugs the ball and looks sad"), never in a separate list. [tested]
12. Build a sheet per character before any scene: front full-body neutral pose first, approve, then use that image as reference. No scenes for a character without an approved sheet. [tested]
13. Crop one clean single-figure reference per character; never feed a multi-pose sheet as the reference for a scene (the model copies the sheet layout). [tested]
14. Children's books: 3-4 heads tall, covered everyday clothing, friendly faces, no weapons/blood/scary shapes, antagonists are rivals not villains. [knowledge]
15. Run the look-alike check on every new design: list its top 5 traits; if 3+ together match one famous character, change at least 2 of them. Never put a character, franchise, studio or artist name in a prompt. [knowledge]

## Details

### 1. Shape language (what each shape says)
| Dominant shape | Reads as | Use for | How to build it in anime line art |
|---|---|---|---|
| Circle / oval | friendly, soft, safe, young | gentle kids, mascots, pets, comic relief | round head, bob or fluffy hair, round glasses, round cheeks, puffy sleeves |
| Square / rectangle | stable, strong, reliable, stubborn | the big kind kid, teacher, coach, parent | wide shoulders, crew cut with flat top, blocky torso, thick neck |
| Triangle (point up or sharp spikes) | energetic, fast, competitive, mischievous | hero, rival, the hyper one | spiky hair crest, pointed bangs, sharp eye corners, V-shaped torso |
[knowledge: standard shape-language teaching; the listed sources were not opened, so unverified against them]

- Mix deliberately: a square body with a round face = "gentle giant" (our DAICHI). A round child with one sharp triangle tuft = cute but energetic (our SHO). [tested as designs]
- For children's books keep at least some roundness in every face; pure sharp triangles read as threatening. A rival gets sharper hair and eyebrows, not a scary face. [knowledge]
- 70/30 rule of thumb: about 70% dominant shape, 30% contrast shape. A design that is 50/50 reads as nothing. [knowledge]

### 2. Silhouette test (do it, do not just think it)
Method: fill the character solid black, shrink to about 64 px tall, put all cast silhouettes in a row. Each must be identifiable without interior lines. [knowledge; the 64 px size is our own choice]

Code version (OpenCV + NumPy; written for 1-bit pages and sheets with one figure per image; NOT yet run - test before relying on it):
```python
import cv2, numpy as np
def silhouette(path, h=64):
    g = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
    ink = (g < 128).astype(np.uint8)
    # close gaps, then fill the outer contour = solid blob
    ink = cv2.morphologyEx(ink, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    cnts, _ = cv2.findContours(ink, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    blob = np.zeros_like(ink); cv2.drawContours(blob, cnts, -1, 1, cv2.FILLED)
    ys, xs = np.where(blob); blob = blob[ys.min():ys.max()+1, xs.min():xs.max()+1]
    w = max(1, round(blob.shape[1] * h / blob.shape[0]))
    return cv2.resize(blob, (w, h), interpolation=cv2.INTER_AREA)
def overlap(a, b):                    # IoU of two blobs padded to same width
    w = max(a.shape[1], b.shape[1])
    pad = lambda m: np.pad(m, ((0, 0), ((w-m.shape[1])//2, w-m.shape[1]-(w-m.shape[1])//2)))
    a, b = pad(a) > 0, pad(b) > 0
    return (a & b).sum() / max(1, (a | b).sum())
```
- Compare only the top 40% of the blob (head + hair) as well as the full figure; kids in uniform have near-identical bodies, so the head must carry identity. [knowledge]
- Suggested gate (unverified threshold, tune on our own sheets): head-region IoU above about 0.80 between two characters = too similar, redesign one. [knowledge]
- Human check still wins: squint at the row. If you need to count spikes to tell two apart, a model will not tell them apart either. [knowledge]

### 3. Signature features: what works for an image model
A signature feature is the one thing a child would draw to say "that is him". Good features are large, structural and visible from every angle.

| Strength | Feature type | Examples | Note |
|---|---|---|---|
| Strong | Hair silhouette | one tall crest, twin buns, single high ponytail, round bob, big curls, long braid over shoulder | visible in every pose; top priority |
| Strong | Head accessory | forehead sweatband, wide headband, big ribbon bow, round glasses, cap worn backwards, goggles on forehead | sits next to the face, where the model attends most |
| Strong | Body build / height | tallest and broadest, smallest, tall and lean | needs an explicit comparison in the scene text |
| Medium | Upper-body clothing cut | sailor collar vs shirt and tie, hoodie, cardigan tied at waist, jersey emblem | changes when the outfit changes, so never the only signature |
| Weak | Small marks | cheek bandage, freckles, hair clip, pencil behind ear, tooth gap | these MIGRATE between characters (our scenes 06 and 10: one boy's cheek bandage appeared on another) |
| Useless in B/W | Colour | hair colour, eye colour, shirt colour | invisible on a coloring page; only for the colour cover |
| Avoid | Text / numbers | jersey numbers, name tags | models garble text; KDP coloring pages should have none |

Rules of thumb:
- Exactly 1 strong + at most 1 medium/weak feature per character. Every extra detail raises the chance it lands on the wrong person. [tested]
- No shared feature TYPES among characters who appear together: if one has a sweatband, nobody else has a headband; if one has a cheek bandage, nobody else has a knee bandage. Our cast broke this (two bandages, sweatband + wristbands on two boys, two ponytails) and those are exactly the items that leaked. [tested]
- Small solid-black accessories (wristbands, emblems) come out as black fills; ask for "drawn as an outline, white inside". [tested]
- Asymmetry (side ponytail, clip on the left) is frequently mirrored or dropped. Keep it as flavour, never as the identifier. [knowledge]

### 4. Designing a cast: the distinctness matrix
Fill this table before writing any prompt. Each column must have as few repeats as possible; no two rows may match in more than one column.

| Name | Shape | Hair silhouette (blob words) | Heads tall / build | Head accessory | Clothing cut | Role in one word |
|---|---|---|---|---|---|---|
| KOTA | triangle | tall 3-spike crest, short sides | 3.5 / small | forehead sweatband | shirt + tie | hero |
| DAICHI | square | flat crew cut, 3 chunky tufts | 4 / biggest, broad | none | untucked shirt | gentle giant |
| YUMI | circle | chin-length round bob | 3.5 / small | big round glasses | sailor collar | bookworm |
| AIKO | triangle-soft | one high ponytail, big bow | 3.75 / average | bow (is the accessory) | sailor collar | friend |
(Excerpt of our Class 3-B cast; the full sheet is in book2/story/characters.md.)

Hair silhouette vocabulary that models separate well (pick each one at most once per cast): tall spiky crest; flat-top crew cut; round bob; single high ponytail; twin low pigtails; two buns; long loose straight hair to the waist; big fluffy curls (afro-like puff); short bowl cut; long single braid; messy hair with one antenna tuft; shaved sides with a top knot. [knowledge]

Caution from testing: hair texture words are weaker than hair shape words. "Fluffy curly hair" came back spiky under a style block that demanded "big spiky hair for everyone"; the style block overrode the character. Keep style-block hair words neutral ("a unique hairstyle for each character") when the cast includes non-spiky designs. [tested]

Height and build:
- Use head counts, stylised anime range (not real anatomy): age 6-8 about 3-3.5 heads (very cute) to 4 heads; age 9-11 about 4.5-5; teen 6-6.5; adult 7-7.5. [knowledge, unverified]
- Make height differences at least half a head between neighbours, or the model evens everyone out. [knowledge]
- Say height in the scene sentence in absolute terms: "DAICHI is the tallest and widest person in the picture; SHO's head only reaches DAICHI's chest." [knowledge]

Cast size planning by model:
| Model | Named characters per image that hold | What we saw |
|---|---|---|
| FLUX.2 klein 4B (sd.cpp, CPU) | 1 reliable; 2 unreliable; 3+ a gamble | 7 named (scene 03) = duplicates, wrong clothes, collage with no background; 2 named = role swap (scene 09) or a leaked bandage (scene 06); multi-character scenes 10 and 12 failed; one pass with 3 named + 2 back-view classmates (scene 01) |
| Gemini image (via Figma) | 3-4 with references (unverified: not in the Book 2 log) | better adherence in our experience; quota of about 10/day is our working figure (unverified), so reserve it for group scenes |
[tested on Book 2 scenes 01-12: 8 scene renders, 1 pass, 1 minor, 6 fails; far too few to give a failure rate, so treat the counts as guidance]

Consequences for story planning: write scenes so that most pages have 1-2 named characters; group pages go to the stronger model; extra kids become "three simple background children seen from behind, no faces" rather than named cast. [tested/knowledge]

### 5. Writing the description block for prompts
Why separation matters: in diffusion models attributes spread between subjects through shared attention, so "A with X and B with Y" often gives both a bit of X and Y; research calls this semantic leakage between subjects and wrong attribute binding, and reports it is worst when subjects look or sound alike. [source] Shorter, more distinct, spatially separated descriptions should reduce it. [knowledge]

Template (one line per character, always the same order of slots):
```
NAME (boy|girl, age, build in absolute words): HAIR SILHOUETTE; HEAD ACCESSORY; eyes/expression default; ONE small mark at most; OUTFIT top, bottom, shoes.
```
Rules for the text:
- Name in CAPITALS and unique in sound and first letter (KOTA / KENTA is a bad pair: both K, both -TA, both spiky boys. They got each other's features). Prefer names that differ in first letter, length and ending: KOTA, DAICHI, YUMI, NANA, PIP. [tested for the failure; fix is knowledge]
- No cross-references. Bad: "the same height as Sho", "Kota's friend", "same uniform as the boys". Good: "small, 3.5 heads tall". Relations go in the scene text, not the character block. [tested: cross-references preceded our role swaps and hybrids]
- Order = importance: hair first, accessory second. Put the identifier first so it is never the part that gets cut or dropped. [knowledge, unverified for klein's and Gemini's text encoders]
- Aim for 25-45 words per character; long blocks add more details that can leak. [knowledge; the word counts are our own rule of thumb, unverified]
- Only include characters that are IN the picture. A description of an absent character invites the model to draw them (our 7-description prompts gave crowds). [tested]
- Outfit changes go in a separate "Clothing in this picture" line that ends with "keep every character's hair, face and accessories exactly as described". [tested]

Scene sentence pattern that binds roles (use left/centre/right slots):
```
Exactly two children in the picture, nobody else, empty gym behind them.
On the LEFT: KOTA, sitting on the bench, hugging a basketball to his chest, looking sad.
On the RIGHT: AIKO, standing, holding an open notebook toward him, smiling kindly.
```
- One character per sentence, position first, then name, then action, prop, emotion. Never "Kota and Aiko, one sad with a ball and one with a notebook". [tested: scene 09 swapped ball and notebook when props were not bound]
- Give different poses and different levels (sitting vs standing, near vs far). Identical poses encourage clones. [knowledge]
- With references, state each image's job: "Image 1 is KOTA. Image 2 is AIKO. Use them only for how each character looks; draw a new pose and a full background." Gemini's guide recommends clear references plus a distinct name per character [source]; the "Image 1 is ..." wording is our own practice [knowledge].

### 6. Model sheets, turnarounds, expression sheets
What each sheet is for:
| Sheet | Content | When to make it |
|---|---|---|
| Hero reference (mandatory) | 1 figure, full body, front or 3/4 view, neutral standing pose, default outfit, plain white background | first, for every character |
| Turnaround | front, 3/4, side, back at the same height, feet on one ground line, head-height guide lines across | only for main characters, and only if a back/side view is needed in the book |
| Expression sheet | 6 heads: neutral, happy, sad, angry/determined, surprised, shy/embarrassed | main characters; helps you write emotion words that this design actually shows |
| Outfit sheet | same pose in each outfit (school, gym, game) | when the book has outfit changes |
| Cast line-up | everyone side by side on one ground line, in height order | once, to check heights and silhouettes; great as a back-of-book bonus page |

How to generate them with our tools:
- One figure per image is the reliable unit. Ask for a multi-view turnaround in one image only on the stronger model; on klein 4B generate views separately using the approved hero image as reference. [tested for single-figure reliability; turnaround advice is knowledge]
- Sheet prompt skeleton: style block + "Character reference sheet: one single character, full body from head to shoes, standing straight, facing the viewer, arms slightly away from the body, plain white background, nothing else in the picture." + the character block. [tested shape of prompt]
- Approve, then freeze: (a) save the image in the refs folder, (b) rewrite the text description to match what was drawn (we changed "low ponytail" to long loose hair and "curly" to spiky after approval), (c) record it in refs.json with model, seed and date. [tested]
- If the model cannot draw a design after 2 tries, the design is the problem: simplify it or borrow a good crop of that character from an approved page (we did this for the teacher). [tested]
- For scenes, crop the reference to a single clean figure, about 512-768 px on the long side, white background. A full multi-pose sheet used as reference produced a "sticker sheet" collage with no background. [tested]
- Sheet QC checklist: signature feature present and large; correct build; five fingers; no solid black patches (hair especially); all areas closed and colourable; no text. [tested]

Expression vocabulary for kids' pages (keep to clear, readable faces): big open-mouth smile; determined grin with lowered eyebrows; wide-eyed surprise with small round mouth; teary eyes and wobbly mouth; puffed cheeks pout; shy smile looking down with blush lines (blush as 3 short lines, not grey tone). [knowledge]

### 7. Children-appropriate design checklist
- Proportions: 3-4 heads tall, large head, short limbs, round cheeks, small nose (dot or tiny line), big eyes with large simple highlights. [knowledge]
- Clothing: everyday, loose, fully covering; shorts and skirts at knee length; no swimwear-style, tight or adult fashion; adults dressed plainly. Avoid any pose or camera angle that emphasises the body. [knowledge]
- Content: no weapons, blood, injuries beyond a small bandage, smoking/alcohol, horror imagery, or religious/political symbols and real logos. Rivals show sportsmanship. [knowledge]
- Diversity through shape, not stereotype: vary hair types, builds, glasses, mobility aids if the story fits; never use exaggerated ethnic caricature features. [knowledge]
- Coloring-book fit: each feature should enclose an area a child can colour (at least about 5 mm wide at print size, unverified rule of thumb); replace solid black hair with outlined locks; avoid tiny patterns on clothes (use one big emblem or 3-4 wide stripes). [tested for black fills; size is knowledge]
- Line-art legibility: accessories must survive thresholding to 1-bit at 600 DPI, so draw them with gaps at least as wide as the line itself. [knowledge]

### 8. Originality and look-alike risk check
Not legal advice; these are working rules to stay well away from trouble. In general a name or a bare idea ("spiky-haired energetic boy") is not protected, but a distinctive, well-developed character's specific combination of traits can be, and names/logos can be trademarks. [knowledge, unverified against primary legal sources in this pass]

The five-trait test (run on every new character and on every approved sheet image):
1. List the 5 most recognisable traits: hair silhouette, signature accessory, outfit, face marks, pose/prop.
2. Ask: would a fan say one specific famous character's name on seeing these? If 3 or more of the 5 match one character, it fails.
3. Fix by changing at least 2 traits, starting with hair silhouette and the accessory. Changing only colour is not enough for B/W art.
4. Check the name too: do not reuse a famous character's name with a similar design or the same sport/theme.

High-risk combinations to avoid by construction (described generically on purpose):
- Any iconic hair silhouette that is itself the brand of a hero (extreme star-burst spikes, a single specific antenna curl with a specific outfit, twin tails with odango buns and a sailor suit plus tiara).
- Forehead protectors/headbands with a symbol plate, whisker marks, lightning or star scars, straw hats, goggles-on-head paired with a monster partner, round glasses plus forehead scar.
- Uniform + emblem + number layouts that copy a known sports series team; mascots that are a round yellow/blue/pink creature with the same ear/tail shapes as a famous one.
- Genre conventions alone (sailor-collar school uniform, spiky shonen hair, speed lines) are fine; the risk is the specific combination. [knowledge]

Prompt hygiene:
- Never write character, series, studio, brand or artist names, including "in the style of ...". Describe the era and craft instead ("late-1990s shonen anime line art, bold varied line weight"). [tested as our practice]
- Always include "original character designs" in the style block. [tested as our practice]
- Models still drift toward famous designs when a description is near one (spiky blond hero types especially). Inspect every sheet; if it reminds you of someone, regenerate with a changed hair silhouette. A reverse image search on the approved sheet is a cheap extra check. [knowledge]
- Keep a design log (date, prompt, model, seed, the edits you made). It documents independent creation and the human selection/arrangement work. [knowledge]
- Our own mascot note: a white dove with an olive leaf is a common-heritage symbol and safe as an idea, but keep its drawing distinct from existing brand logos (round body, crest feather, simple eye). [knowledge]

### 9. Worked template: one character sheet entry
Copy this block per character into the book's characters file.
```
## PIP
Role: shy smallest player on the visiting team; becomes brave in scene 21.
Dominant shape: circle (round head, round cheeks) with a soft-spike hair top.
Heads tall / build: 3.25 heads, the smallest child in any picture he is in, narrow shoulders.
Hair silhouette (blob words): short hair with five soft upward spikes, like a little crown.
Signature feature 1 (strong): the five-spike crown hair.
Signature feature 2 (weak, optional): one outlined sweatband on the LEFT wrist.
Unique-in-cast check: nobody else has crown hair; wristband type clashes with KOTA's
  wristbands -> never put PIP and KOTA in one klein image; or drop PIP's wristband.
Face default: big round shy eyes, small closed smile, round cheeks.
Outfits: game = plain sleeveless jersey with one big wave emblem drawn as an outline, knee-length shorts, sneakers.
Prompt block (paste word-for-word, 34 words):
  PIP (boy, 7, the smallest child in the picture, round cheeks): short hair with five soft
  upward spikes like a little crown, big round shy eyes, small closed smile, one outlined
  sweatband on his left wrist.
Never say in prompts: curly, fluffy (model draws spikes; text was changed to match the approved sheet).
Reference image: book2/refs/pip_v0.png (single figure crop, approved 2026-11-28, klein 4B, 45 min).
Silhouette check: head IoU vs KOTA 0.xx, vs SHO 0.xx (fill in; redesign if above about 0.80).
Look-alike check: traits = crown hair, round cheeks, wristband, wave jersey, shy pose -> no famous match. Date + initials.
Known failure modes: comes out the same height as others -> add "his head reaches only the shoulder of the child next to him".
```

### 10. Decision table: a page came back with the cast wrong
| Symptom | Likely cause | Fix (in order) |
|---|---|---|
| Same character drawn twice | too many named characters; two similar descriptions; multi-pose reference sheet | reduce to 2 named; add "exactly N children, each one different"; crop refs to one figure |
| A's accessory on B | shared feature type; weak small marks; long prompt | remove the mark from the prompt for this page, or make feature types unique in the cast; put the two characters on opposite sides |
| Roles/props swapped | props listed apart from names | one sentence per character: position, NAME, action, prop, emotion |
| Extra people | boilerplate about classmates; absent characters described | delete those lines; "nobody else in the picture, empty background of ..." |
| Hybrid character (mixed hair + clothes) | cross-references, "same as"; too many characters | self-contained blocks; split the scene into two pages or composite two single-character renders |
| Wrong hair type | style block hair words override | neutral style hair words; describe hair as a shape, not a texture |
| Everyone the same height | relative height only in the character block | absolute height sentence in the scene text |
| Still failing after 2 tries on klein | model limit | move the page to Gemini, or render characters separately and compose with OpenCV on a separately drawn background |

## Pitfalls
- Designing on paper for humans, not for the model: subtle differences (eyebrow thickness, lash length, 5 spikes vs 3 spikes) do not survive. Differences must be countable by a blob.
- Over-decorating: 5-6 small details per character looks rich in text and guarantees leakage. Our worst-leaking items were all small marks.
- Similar names and similar roles ("friend of X") blur identities for the model as well as for the reader.
- Updating a description mid-book: any wording change shifts the design. Version the block (v1, v2) and regenerate the sheet if it changes.
- Using the reference sheet itself as scene reference: the model reproduces the sheet layout.
- Trusting the description instead of the image: the approved image is the truth; the text must be edited to follow it.
- Solid black hair or emblems: fails the coloring-book requirement; ask for outlines and check in QC.
- Believing "original" because no name was typed: resemblance comes from trait combinations, so the five-trait test is still required.
- Small-sample warning: our model limits come from about a dozen generations; re-test when the model, quantisation or step count changes.

## Sources
- book2/pages/qc_log.md and book2/story/characters.md (this repo) — our own tested results: duplicates, leaked bandage/pencil, role swap, hybrid character, sticker-sheet collage, curly-to-spiky drift, black fills — checked 2026-11-29
- https://huggingface.co/black-forest-labs/FLUX.2-klein-4B — klein 4B does text-to-image and multi-reference editing in one model; card warns output may not match prompts; no stated reference-count limit; also warns that rendered text may be distorted — licence: Apache 2.0, card says open weights are available for commercial use (the 9B klein variants are under the FLUX Non-Commercial License, confirmed on the 9B card: NOT for commercial use without a separate licence from Black Forest Labs) — checked 2026-11-29 (model cards read; licence text itself not opened)
- https://deepmind.google/models/gemini-image/prompt-guide/ — advice to upload clear reference images and give each character a distinct name for consistency — proprietary service; output usage governed by Google/Figma terms (check the current terms before publishing) — checked 2026-11-29
- https://blog.google/products/gemini/prompting-tips-nano-banana-pro/ — Pro model can take up to 14 input images, but the page says the number varies by surface (it gives 6 to 14), so unverified for the Figma route; says several characters can stay consistent in a group but gives no number — checked 2026-11-29
- https://arxiv.org/abs/2403.16990 — "Be Yourself: Bounded Attention for Multi-Subject Text-to-Image Generation": semantic leakage between subjects comes from the attention layers blending their visual features, worst for similar subjects — research paper, abstract read only — checked 2026-11-29
- https://arxiv.org/abs/2404.13766 — "Object-Attribute Binding in Text-to-Image Generation: Evaluation and Control": diffusion models struggle to bind attributes to the right object — research paper, abstract read only — checked 2026-11-29
- https://waltdisney.org/sites/default/files/2020-04/T&T_ShapeLang_v9.pdf — one-page museum PDF; the file exists but its text could not be read, so what it says about shape language is unverified — checked 2026-11-29
- https://www.creativebloq.com/art/digital-art/how-shape-can-make-or-break-your-character-art and https://3dsense.net/blogs/shape-language-in-character-design-communicating-through-geometry — shape meanings and the solid-black silhouette test (search summaries only, unverified) — checked 2026-11-29
- Not verified in this pass: copyright/trademark statements in section 8 (general knowledge; a PDF of the US Copyright Office Compendium ch. 300 could not be read), head-count proportions, the 0.80 IoU threshold and its code, word-count limits, the 5 mm colouring area, Gemini's 3-4 character capacity and its daily quota.
