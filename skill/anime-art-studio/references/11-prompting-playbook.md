# Prompting Playbook: Image Models, Model by Model
Tags: prompt, prompting, flux2, klein, qwen-image, qwen-image-edit, gemini, nano banana, gpt-image, sdxl, illustrious, animagine, tags, negative prompt, counting, attribute binding, multi-character, reference images, line art, coloring page, templates, cover
Read this when: you are about to write or debug a prompt for any image model, or a page came back with the wrong number of people, swapped roles, leaked attributes or grey shading.
Level: 5

## Rules (the short version)
1. Write the picture, not a wish list: subject + action first, then setting, then style, then constraints; the FLUX.2 family weights early words more heavily. [source]
2. Use full prose sentences for FLUX.2, Qwen, Gemini and GPT image; use comma-separated tags only for SDXL anime checkpoints. [source]
3. State the head count as a number AND enumerate each person by position ("Exactly two children. On the left ... On the right ..."); a bare number alone is not reliable. [tested]
4. Give every character one sentence of their own that contains identity + prop + emotion + action together; never list characters in one block and actions in another. [tested]
5. Delete every boilerplate sentence that mentions people who should not be in the picture; "other classmates" in a shared block produced a crowd in a scene meant to be solitary. [tested]
6. On klein 4B keep named characters to 1-2 per image (3 only with one of them from behind or far away); 4+ named characters fail. [tested]
7. FLUX.2 has no negative prompt, and distilled klein at cfg 1.0 ignores one anyway: describe the wanted state positively ("the court is empty", "hair is white with outline only"). [source]
8. Short "no X" bans are acceptable only for GPT image (documented) and Gemini (unverified: its docs only show positive "keep everything else the same" wording), and only for things that are not drawable nouns you fear (text, watermark); for objects, describe the empty space instead. [source]
9. Keep klein prompts 40-90 words of scene text; style block at most 35 words; cut adjectives before cutting spatial facts. [knowledge]
10. Refer to reference images by order and role ("the boy from the first image", "Image 1: ... Image 2: ..."), and say what each one is for. [source]
11. Never send a multi-character lineup sheet as the reference for a scene: klein copies its layout as a sticker collage. Send one cropped sheet per character, max 4 for klein, 1-3 for Qwen-Image-Edit. [tested]
12. Repeat the full character description in every prompt, even with a reference attached; models have no memory between calls. [source]
13. For coloring pages ask for the physical object: "black ink outline drawing on pure white paper, uniform medium line weight, closed shapes, no shading, no grey, no solid black areas". Then still threshold in post. [tested]
14. Say "drawn as outlines" for dark hair, emblems, wristbands and shoes; otherwise the model fills them solid black. [tested]
15. Change one thing per retry and keep the seed, so you learn which words caused which result; log prompt + seed + verdict. [source]
16. When a scene fails twice for a structural reason (count, roles), change the plan (fewer characters, composite, different model), not the adjectives. [tested]

## Details

### 1. Universal prompt skeleton
Order of blocks (works on every prose model):

```
[COUNT + SUBJECTS]  Exactly two children in a school gym.
[PER-CHARACTER]     On the left, <A: 3-4 identity anchors>, <prop>, <emotion>, <action>.
                    On the right, <B: 3-4 identity anchors>, <prop>, <emotion>, <action>.
[RELATION]          They face each other; <A> hands the ball to <B>.
[SETTING]           Empty basketball court, one hoop behind them, wooden floor lines.
[FRAMING]           Full bodies visible, eye-level, wide margins, portrait page.
[STYLE]             <fixed style block, identical on every page>
[CLOSURE]           Nobody else is in the picture. No lettering.
```

Why this order: BFL states that earlier words carry more weight in FLUX.2 and gives the priority as main subject, key action, critical style, essential context, then secondary details. Our old builder (`tools/prompt.py`) put the style block first and the scene last, which is the opposite; when a page ignores the action, move the scene to the top before anything else. [source + tested failure pattern]

Exception: OpenAI's guide for GPT image orders it scene/background, subject, key details, constraints, and recommends short labelled segments for complex requests. Both orders work on GPT image; keep constraints last. [source]

Identity anchors: pick 3-4 things that survive in line art (hair silhouette, one accessory, one clothing feature, height/age). Colours are useless on a black-and-white page and leak between characters. [knowledge]

### 2. Model by model

| Model | Prompt form | Length | Negatives | Reference images | Licence |
|---|---|---|---|---|---|
| FLUX.2 klein 4B (ours, sd.cpp CPU) | prose, subject first | 40-90 words scene + style | none; cfg 1.0, 4 steps | up to 4; refer by order | Apache-2.0, commercial OK |
| FLUX.2 klein 9B | same | same | none | up to 4 | FLUX Non-Commercial: NOT for our books |
| FLUX.2 dev/pro/flex | prose or JSON | 30-80 words typical, 80+ for complex | not supported | dev ~6; pro 8 at 1 MP output (7 at 2 MP); flex 10 per the prompting guide, but the overview page says 8 via API / 10 in playground for pro and flex | dev weights non-commercial; pro/flex via paid API |
| Qwen-Image | prose; exact text in quotes | medium-long OK | supported (true_cfg 4.0, 50 steps); use " " if nothing to remove | - | Apache-2.0 |
| Qwen-Image-Edit-2509 | prose; who is left/right | medium | supported (true_cfg 4.0, 40 steps; card example passes a single space) | best with 1-3 | Apache-2.0 |
| Gemini image (via Figma) | descriptive paragraph + intent | long is fine | positive wording documented; short bans unverified | up to 14 total; 4 (Flash) or 5 (Pro) characters kept consistent; not the Lite model | service terms; SynthID watermark in every image |
| GPT image | labelled segments | long is fine | explicit exclusions OK | index them: "Image 1 ... Image 2 ..." | service terms |
| SDXL anime (Animagine XL 4.0, Illustrious, NoobAI) | danbooru-style tags | under ~75 tokens per chunk | negative prompt is standard | needs IP-Adapter/ControlNet | see section 2.5 |

#### 2.1 FLUX.2 klein (our workhorse)
- Official position: klein has no prompt upsampling, so the prompt you write is the prompt it gets; write descriptive prose. [source: BFL overview]
- Word order = priority (section 1). [source]
- Lengths from the BFL FLUX.2 guide: 10-30 words short, 30-80 medium (usually ideal), 80+ long for complex scenes. For klein 4B stay in the medium band for the scene part; a third-party klein guide (fal) advises staying under about 100 words because longer prompts confuse it, which matches our results with the long boilerplate block. [source + tested]
- Negative prompts: BFL says FLUX.2 does not support them and to describe what you want instead (their example: describe an empty scene instead of "no people"). The fal guide does describe a `negative_prompt` parameter on fal's hosted endpoint; that conflicts with BFL and does not apply to our local runner. In our runner klein runs at `--cfg-scale 1.0 --steps 4`, where any negative text is mathematically unused. [source + knowledge]
- In practice short closure sentences ("Nobody else is in the picture.") have not hurt, but the positive form does the work: "The court is empty except for Kota." [tested: scene 01 passed with closure; scene 08 failed because of a positive mention of classmates]
- Multi-reference: klein accepts up to 4 references (BFL overview; the model card gives no number). Refer to them by order and role. [source]
- Style words go after the scene, as one compact sentence. Commit to one style; mixing "anime line art" with "painterly" gives mud. [source: fal guide, knowledge]
- No weight syntax like `(word:1.3)`; it is read as literal text. [knowledge]
- JSON prompts are documented for FLUX.2 (fields: scene, subjects[description, position, action], style, lighting, composition ...). Useful to keep `story.json` structured, but flatten to prose for klein 4B: untested here, and JSON spends tokens on punctuation. [source + unverified for klein]
- Text encoder note: klein 4B uses a Qwen3 4B language model as text encoder (not CLIP): our runner loads `Qwen3-4B-Q4_K_M.gguf` via `--llm`, and third-party write-ups say the same; the BFL model card does not name the encoder (unverified at the primary source). It understands sentences and spatial words; "one idea per sentence, no nested clauses" is our working habit, not a documented limit. [tested setup + knowledge]

sd.cpp call shape we use (see `tools/ci_draw.py`):
```
sd-cli --diffusion-model flux-2-klein-4b-<quant>.gguf --llm Qwen3-4B-Q4_K_M.gguf ... -p "<prompt>" \
  --cfg-scale 1.0 --sampling-method euler --steps 4 -r kota.png -r aiko.png
```

Reference wording that works:
```
The first image is the design sheet of Kota. The second image is the design sheet of Aiko.
Draw a new scene with these two children, keeping each child's hair, face and accessories
exactly as in their sheet. Exactly two children. On the left, Kota (the boy from the first
image) ...
```

#### 2.2 Qwen-Image / Qwen-Image-Edit
- Apache-2.0, commercial use allowed. Too heavy for our CPU runner at useful speed (20B model); treat as an option if a GPU or hosted endpoint appears. [source + knowledge]
- Qwen-Image defaults from the model card: 50 steps, true_cfg_scale 4.0, negative prompt a single space when there is nothing to remove. Because true CFG is on, a real negative prompt works here ("grey shading, gradients, solid black fill, extra people"). [source]
- The card appends a quality suffix (", Ultra HD, 4K, cinematic composition."). Do not use it for line art; it pushes toward rendered, shaded images. [source + knowledge]
- Native sizes: 1328x1328, 1140x1472 (3:4), 1056x1584 (2:3), 1664x928 (16:9). [source]
- Qwen-Image-Edit-2509: multi-image input, best with 1-3 images; the card lists person+person, person+product and person+scene; it claims native ControlNet-style input (keypoint, depth, edge maps), but only keypoint and sketch examples are shown. The card's example simply names each subject and where it stands (left / right, facing each other). [source]
- Use for: putting two approved character sheets into one scene, or re-posing a character from a stick-figure pose map.

#### 2.3 Gemini image (through Figma, ~10/day)
- Google's guidance: describe the scene in rich detail, in full sentences. [source] Stating the purpose of the image and refining over several turns were not found on the page when re-checked (unverified).
- Which Gemini image model Figma calls is not confirmed; the limits below depend on it (unverified).
- For edits, name the single thing to change and say everything else stays exactly the same. [source]
- Refer to inputs as "the first image", "the second image". To protect a face or emblem, describe it and say it must remain unchanged. [source]
- Limits: up to 14 reference images in total; character consistency for up to 4 characters (Flash-class) or 5 (Pro-class); the Lite model is not built for multiple references. So Gemini is the right tool for our 3-5 character scenes that klein cannot do. [source]
- Sticker/illustration template from the docs: style + subject + visual qualities (bold outlines, flat shading) + background colour. [source]
- Every output carries a SynthID watermark [source]; it is invisible, so it should not show in print [knowledge].
- Spend the daily quota only on scenes klein failed for structural reasons (3+ named characters, hand-to-hand interaction). [tested workflow]

#### 2.4 GPT image
- All of this comes from an OpenAI cookbook page written for gpt-image-1.5 and now marked archived; newer models may differ.
- Structure: scene, subject, key details, constraints; say the intended use ("a printable children's coloring book page") because it sets the polish level. [source]
- Explicit exclusions are respected ("no watermark, no extra text"). Put literal text in quotes. [source]
- Edits: "change only X" + "keep everything else the same", and repeat the keep-list on every turn to limit drift. [source]
- Multi-image: label inputs by index and say how they interact ("Image 1: character sheet of the boy. Image 2: character sheet of the girl. Place both in ..."). [source]
- Use high input fidelity when faces/designs must survive an edit. [source]
- We have no tested results with GPT image in this project. [unverified]

#### 2.5 Tag-based SDXL anime checkpoints
- Format is tags, not sentences. Animagine XL 4.0's documented order: subject tag (`1girl`, `1boy`, `1other`), [character], [series], rating, then everything else, ending with quality tags `masterpiece, high score, great score, absurdres`. We skip character and series tags entirely (originality rule). [source]
- Children's product: these checkpoints are trained on unfiltered fan-art boards and can produce adult content. Always put the card's safest rating tag in the prompt (exact word not re-checked; `safe` is unverified), and inspect every output by eye. [knowledge]
- Documented negative: `lowres, bad anatomy, bad hands, text, error, missing finger, extra digits, fewer digits, cropped, worst quality, low quality, low score, bad score, average score, signature, watermark, username, blurry`. [source]
- Settings: CFG 4-7 (5), 25-28 steps (28), Euler a; sizes include 1024x1024, 832x1216, 896x1152, 1216x832. [source]
- Count tags are the strongest counting tool in this family: `2boys`, `1girl 1boy`, `solo`, plus `multiple boys` is to be avoided. Add `solo` to forbid extras. [knowledge]
- Line-art tags: `monochrome, lineart, greyscale` is wrong for us (invites grey); use `monochrome, lineart, white background, simple background, no shading` and negative `greyscale, shading, gradient, screentone, color`. [knowledge]
- CLIP sees 75 tokens per chunk; tags past the first chunk weaken. Put count, subject and line-art tags first. [knowledge]
- Multi-character attribute binding is weak in plain tags (the Animagine card itself warns multi-character scenes need careful prompting). Needs regional prompting; not worth it on our hardware. [source + knowledge]
- Licences: Animagine XL 4.0 is CreativeML Open RAIL++-M; its card lists commercial use as permitted. Illustrious XL v1.0 carries only the label "sdxl-license" with no commercial terms on the card: read the linked licence before use (unverified). NoobAI XL carries only the label "fair-ai-public-license-1.0-sd"; the card does not reproduce the terms, so anything about its conditions is unverified: avoid for paid books until the full text is read. [source]
- These checkpoints are trained on fan-art tag sets: never use artist tags or character tags, and check output for accidental resemblance to known characters. [knowledge]

### 3. Counting people
What works, strongest first:
1. Fewer people in the plan. One or two is reliable on klein; three is a coin flip; seven produced duplicates and a collage. [tested]
2. Number word + enumeration by position: "Exactly two children: one boy on the left, one girl on the right." [tested: scene 01 passed with every person given a place]
3. Name the anonymous people explicitly and make them unimportant: "two classmates seen from behind in the front corners". Counted, placed, faceless: they cannot steal a named character's design. [tested: scene 01]
4. Closure sentence last: "Nobody else is in the picture." [knowledge]
5. For solitary scenes say why the place is empty: "The gym is empty after school; Kota is alone." [knowledge]

What backfires:
- "Each named character appears only once" (abstract rule; duplicates still happened in scenes 03 and 12). [tested]
- Any sentence describing optional extras ("any other classmates are ..."): the model draws them. [tested: scene 08]
- Listing 5+ descriptions in a bullet block: the model treats it as a lineup and draws a row. [tested: scene 03]
- Plural nouns where you mean one ("children playing"). Use "one boy". [knowledge]

### 4. Binding props, emotions and actions to the right character
Failures seen: role swap (the wrong child holds the ball and is sad, scene 09), accessory leak (one child's cheek bandage or cardigan appears on another, scenes 06, 10, 12), hybrid extra character (scene 10). All came from prompts shaped as "character list" + separate "scene" paragraph. [tested]

Fixes:
- One sentence per character, everything inside it: "On the left, Kota, a boy with a spiky hair crest and a sweatband, hugs a basketball to his chest and looks down sadly." [tested direction, knowledge]
- Anchor by position (left/right/foreground/background) and repeat the anchor instead of pronouns: write "the boy on the left", never "he". [knowledge]
- Make silhouettes differ hard: one long hair, one spiky; one tall adult, one small child; one sitting, one standing. Similar boys in the same uniform are what leak. [tested + knowledge]
- Put a unique accessory in only one description. If two characters share a bandage/headband type, expect swaps: redesign or drop one for that scene. [tested]
- State the negative space of an accessory positively for the other character: "Kota's cheeks are clean and smooth." Use sparingly (max one such line). [knowledge]
- Emotion as a face description, tied to the name: "Aiko smiles with open mouth and raised eyebrows", not "a happy and a sad child". [knowledge]
- Hand-to-hand interactions (passing, high five, hug) are the hardest; say whose hands touch what: "Kota's two hands hold the ball out; Aiko's hands reach toward it, not yet touching." [knowledge]

### 5. Line-art / coloring-page wording
Reusable style block (33 words; identical on every page of a book):
```
Black ink outline drawing on pure white paper, children's coloring book page, clean anime
style, uniform medium-thick lines, closed shapes, large open areas to color, no shading,
no grey, no solid black areas.
```
- "Outline" and "coloring book page" do more than "line art", which often brings hatching. [tested]
- Add per subject where needed: "hair is white, drawn as outlines only", "emblem drawn as an outline", "wristbands white with outlines", "chalkboard is white with a border". Each of these fixed a real black-fill defect. [tested]
- Ask for "simple background with few large shapes" for ages 4-8; "detailed background" creates un-colorable confetti. [knowledge]
- "Wide white margin around the drawing, nothing cut off at the edges" keeps trim safe. [knowledge]
- Lettering: "no lettering, no sound-effect symbols" is needed for school scenes (boards, jerseys, posters). Better: "the poster shows a simple star shape". [tested + knowledge]
- BFL stresses lighting for photo-like work; for line art leave lighting out completely. Any lighting word (sunset, glow, dramatic) invites shading. [knowledge]
- Whatever the prompt, finish with the threshold + despeckle pass; prompts reduce grey, they never guarantee 1-bit. [tested]

### 6. Templates (fill the <slots>; keep the sentences)

T1. Character sheet (one character, klein text-to-image)
```
One single <age>-year-old <boy/girl>, <name>, standing alone, full body from head to shoes,
front view, <pose note>. <Hair silhouette>. <Face/expression>. <Outfit top>, <outfit bottom>,
<shoes>. <One unique accessory>. Plain empty white background.
<STYLE BLOCK> Hair, emblem and accessories drawn as outlines only.
```
Do not ask for turnarounds ("front, side, back") from klein 4B in one image: it tends to draw three different children. One view per image. [knowledge, consistent with tested duplication behaviour]

T2. One-character scene
```
<Name>, a <age>-year-old <boy/girl> with <2-3 anchors>, <action verb + prop> in <place>.
<Expression sentence>. <Place> is empty except for <name>: <2-3 large background objects>.
Full body visible, <camera: eye-level / slightly low>, wide white margin.
<STYLE BLOCK>
```

T3. Two-character interaction (klein with two references)
```
The first image is the design sheet of <A>. The second image is the design sheet of <B>.
Draw a new scene. Exactly two children in <place>.
On the left, <A>, <anchors>, <prop>, <expression>, <action>.
On the right, <B>, <anchors>, <prop>, <expression>, <action>.
<One relation sentence: who looks at / gives to whom>.
Behind them: <2 large background objects>. Nobody else is in the picture.
<STYLE BLOCK> New full-page scene with background, not a character sheet.
```
The last sentence blocks the "sticker sheet" failure. [tested failure, knowledge fix]

T4. Crowd scene (do NOT send to klein 4B as one prompt)
Decision:
| Need | Route |
|---|---|
| 1-2 named + anonymous group | klein: named characters big in front; "a row of five small classmates far in the background, seen from behind, simple shapes" |
| 3-5 named characters | Gemini with one sheet per character (max 4-5), template below |
| 6+ named characters | redesign the scene (split into two pages) or composite separately drawn figures in code |
```
A printable black-and-white coloring book page. <Place>, <moment>.
Exactly <N> people, placed from left to right:
1. <A>: <anchors>; <action>; <expression>. (first image)
2. <B>: ... (second image)
3. <C>: ... (third image)
Each person appears once. Keep every design exactly as in its reference image.
Background: <3 large objects>. <STYLE BLOCK> No lettering.
```
Numbered lists are fine for Gemini/GPT image; for klein convert to sentences. [source for labelled segments on GPT; knowledge]

T5. Colour cover
```
<Hero A> and <Hero B> <one shared action> in <place>, <mood: bright, cheerful>.
<A> on the left: <anchors + colours: hair colour, shirt colour>. <B> on the right: <...>.
Vivid flat anime colours with clean dark outlines, soft simple cel shading, bright daylight.
Both heroes in the lower two thirds; the top third is calm open sky, left empty.
Portrait format. No lettering anywhere.
```
- Leave title space by describing what fills it ("calm open sky"), then set the title in code with reportlab/Pillow; never let the model write the title. [knowledge]
- Colours are bound per object ("Kota's sweatband is red"); FLUX.2 also accepts hex codes attached to a named object ("the jersey is color #1E90FF"). [source]
- Lighting words are welcome here, unlike on line-art pages. [source]

### 7. Debug table (symptom -> prompt change)
| Symptom | First change | If it repeats |
|---|---|---|
| Character drawn twice | enumerate by position; remove lineup-style bullet list | cut cast to 2; move to Gemini |
| Extra people | delete every mention of others; add positive emptiness | crop/erase in post if at the edge |
| Role or prop swap | merge prop + emotion into the character's own sentence; use left/right | give the prop a physical tie: "pressed to his chest with both arms" |
| Accessory leak | remove the accessory from this scene, or make the other character's silhouette more different | generate characters separately and composite |
| Hybrid new character | too many descriptions: cut cast | - |
| No background / collage | add "new full-page scene with background, not a character sheet"; send cropped single-character refs | drop refs, text only |
| Solid black areas | "drawn as outlines only" for that item | hollow in OpenCV |
| Grey shading | remove lighting/mood words; "no shading, no grey" | threshold in post |
| Scribble text | describe a shape on the sign instead | erase in post |
| Action ignored | move action to sentence one; shorten style block | simplify the pose |

## Pitfalls
- Style-first prompts: a 60-word style paragraph before the subject starves the action of weight. Seen as "correct style, wrong story".
- Copying SDXL habits to FLUX/Qwen/Gemini: `masterpiece, best quality`, `(weights:1.2)` and long negative lists are noise or get drawn literally.
- Copying photo advice to line art: lens, film stock and lighting terms from official guides add shading.
- "Don't draw X" on a no-negative model plants X. Scene 08's crowd came from a sentence that merely mentioned classmates.
- Trusting references to carry identity: without the written anchors the model blends sheets; with a lineup sheet it copies the sheet layout.
- Changing five things between retries: at 35-60 minutes per image you learn nothing. One change, same seed.
- Assuming a licence from the family name: klein 4B is Apache-2.0 but klein 9B and FLUX.2 dev weights are non-commercial.
- Unverified items in this file: the official klein prompting page returned 404 twice on the check date (its content here comes from the BFL overview, the FLUX.2 guide, a search summary and a third-party guide); klein's text encoder at the primary source; JSON prompts on klein 4B; which Gemini model Figma uses and whether Gemini honours short bans; Illustrious and NoobAI licence terms; all GPT image advice in our own pipeline.

## Sources
- https://docs.bfl.ai/guides/prompting_guide_flux2 — subject+action+style+context, early words weigh more, 10-30/30-80/80+ word bands, no negative prompts, JSON schema, hex colours, reference limits (pro 8 at 1 MP, flex 10, dev ~6), repeat character description per panel — checked 2026-11-29
- https://docs.bfl.ai/flux_2/flux2_overview — klein: no prompt upsampling, up to 4 references, 4-step distilled; klein 4B Apache-2.0, klein 9B FLUX Non-Commercial; pro/flex 8 references via API, 10 in playground — checked 2026-11-29
- https://docs.bfl.ai/guides/prompting_guide_flux2_klein — official klein guide (prose, word order); page returned 404 when fetched, only search summary seen (unverified) — checked 2026-11-29
- https://huggingface.co/black-forest-labs/FLUX.2-klein-4B — Apache-2.0 (commercial OK), example code uses 4 steps and guidance 1.0, text-to-image + multi-reference editing; no reference limit and no text encoder named — checked 2026-11-29
- https://fal.ai/learn/devs/flux-2-klein-prompt-guide — third-party: prompts over 100 words confuse, subject-environment-style order, "first/second image" wording, one aesthetic, fixed seed while changing the prompt; also describes a negative_prompt parameter (conflicts with BFL) — checked 2026-11-29
- https://huggingface.co/Qwen/Qwen-Image — Apache-2.0; 50 steps, true_cfg 4.0, blank negative, quality suffix, native resolutions — checked 2026-11-29
- https://huggingface.co/Qwen/Qwen-Image-Edit-2509 — Apache-2.0; 1-3 input images optimal, person+person/product/scene, claimed keypoint/depth/edge control, 40 steps, true_cfg 4.0 — checked 2026-11-29
- https://aistudio.google.com/docs/image-generation (moved from ai.google.dev/gemini-api/docs/image-generation) — describe the scene, templates, single-change edits, "first/second image", 14 references, 4 (Flash) / 5 (Pro) consistent characters, SynthID — service terms apply — checked 2026-11-29
- https://developers.openai.com/cookbook/examples/multimodal/image-gen-1.5-prompting_guide — order scene/subject/details/constraints, labelled segments, explicit exclusions, "change only X / keep everything else", index input images (page marked archived) — service terms apply — checked 2026-11-29
- https://huggingface.co/cagliostrolab/animagine-xl-4.0 — tag order, quality tags, negative prompt, CFG/steps/sizes, multi-character caveat — CreativeML Open RAIL++-M (commercial allowed) — checked 2026-11-29
- https://huggingface.co/OnomaAIResearch/Illustrious-XL-v1.0 — tags or natural language, native 1536 px — "sdxl-license" label, commercial terms not on card (verify) — checked 2026-11-29
- https://huggingface.co/Laxhar/noobai-XL-1.1 — Fair AI Public License 1.0-SD label; terms not read in full (verify before any commercial use) — checked 2026-11-29
- Project evidence: book2/pages/qc_log.md (scenes 01, 03, 06, 08, 09, 10, 12), tools/prompt.py, tools/ci_draw.py — source of all [tested] marks
