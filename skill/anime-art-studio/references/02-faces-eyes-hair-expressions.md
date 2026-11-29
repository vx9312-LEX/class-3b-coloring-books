# Anime Faces: Head, Eyes, Hair, Expressions
Tags: face, head construction, eyes, eyebrows, mouth, expression, manpu, sweat drop, sparkle, hair, hair clumps, silhouette, accessories, cast readability, prompt vocabulary, face defects, face qc
Read this when: you are designing a character's head, writing the face/hair part of a prompt, choosing an expression for a scene, or a generated face/hairstyle looks wrong and you need the name of the defect and its fix.
Level: 2

## Rules (the short version)
1. Give every cast member ONE head-only identifier that survives black-and-white: a hair silhouette nobody else has, plus one accessory or mark (goggles, bow, hairpin, bandage, glasses). Colour is not an identifier on a coloring page. [tested]
2. Write the head as a fixed "head block" (hair shape, eye shape, brow, accessory) and paste it word-for-word into every prompt for that character; change only the expression clause. [tested]
3. Put the eye line at or below the vertical middle of the head; lower eyes + bigger eyes + shorter chin = younger. [source] For 6-10 year olds: eye line at 55-60% down from the crown, eye height 1/5 to 1/4 of face height (our working numbers, not measured). [knowledge]
4. Space the eyes one eye-width apart (up to 1.25 for a cute/young look); nose halfway between eye top and chin, mouth just above halfway from nose to chin. [source]
5. An expression is three levers, not one word: brow angle, eyelid/iris exposure, mouth shape. Name all three in the prompt ("brows angled down toward the nose, wide open eyes, small firm closed mouth") instead of only "determined". [knowledge]
6. Draw hair as 5-9 large clumps with a clear outer silhouette, each clump tapering to a point; no individual strands. Prompt "hair drawn as a few large chunky clumps, no fine strands". Fine strands turn to mud at 1-bit. [tested]
7. Hair sits on top of the skull with volume: add 10-15% of head height above the skull line; the hairline starts about 1/4 down from the crown. [knowledge]
8. For coloring pages keep eyes OPEN shapes: outlined iris, one or two white highlight circles, a small pupil; no solid-black iris fill, no gradient. Prompt "eyes are clean outlines with empty white irises and one round highlight, no solid black fill". [tested]
9. Use at most 1-2 manga emotion symbols (manpu) per character per page, drawn as closed outline shapes large enough to color (>= 3 mm at print size). [knowledge]
10. One expression per character per image; in multi-character scenes give each character a DIFFERENT expression and a different head angle so the model does not clone one face onto everyone. [tested]
11. Never rely on a text-to-image model for a face smaller than ~8% of image height; either enlarge the character, reduce the cast in that shot, or turn small background faces away / simplify them to dot eyes. [tested]
12. QC every face at 200% zoom for: eye pair mismatch, iris shape, missing/duplicate highlight, mouth floating off-centre, accessory missing or on the wrong character, fringe merging with eyebrows. Reject, do not "hope it prints fine". [tested]
13. Age is controlled by proportions, not by the word "child": state "about 8 years old, large round head, big eyes set low on the face, small nose drawn as a dot, short chin, round cheeks". [knowledge]
14. No artist names, studio names or existing character names as style targets; describe the look ("1990s cel anime look", "modern clean thin-line anime") in neutral words only. [knowledge]

## Details

### 1. Head construction (front, 3/4, side)
Build: a circle for the skull, a vertical centre line, a horizontal eye line, then hang the jaw below. [knowledge]

| Landmark | Position (0% = crown, 100% = chin), stylised child | Teen/adult anime |
|---|---|---|
| Hairline | 20-25% | 20-25% |
| Brow line | 45-50% | 40-45% |
| Eye line (centre of eye) | 55-60% | 50-55% |
| Nose tip | 75-78% | 72-75% |
| Mouth | 84-87% | 82-85% |
| Ear | top about level with the eye top, bottom at or just below the nose | same |

- The percentages are my working numbers derived from the relative rules in the tutorials (eyes below the midline, nose halfway from eye top to chin, mouth just above halfway from nose to chin). Treat as a starting grid, not a law. [knowledge]
- Face width at the eye line is roughly 4 to 5 eye-widths: eye, gap, eye plus a narrow margin each side. A wider gap and wider face read younger and softer. [knowledge]
- 3/4 view: the centre line becomes a curve; the far eye is narrower (about 60-70% of the near eye's width) and sits closer to the face edge; the far cheek bulges out slightly below the eye, then cuts in to the chin. The nose points along the centre line. [knowledge]
- Side view: the skull circle extends back behind the ear; the ear sits just behind the vertical middle of the head; the eye is a wedge/triangle shape; the forehead-nose-lip-chin profile for a child is soft with a small upturned nose and a receding short chin. [knowledge]
- Tilt: when the head tilts down, eye line and ear top curve like a smile seen from above and more hair top shows; tilted up, the curve reverses and the chin underside appears. [knowledge]

Head shape as character design (choose one per cast member and never share):

| Jaw/face shape | Reads as | Typical role |
|---|---|---|
| Round, wide cheeks, tiny chin | young, gentle, cute | small child, mascot's friend |
| Soft egg, slightly pointed chin | standard hero/heroine | lead |
| Squarer jaw, flatter cheeks | sturdy, sporty, reliable | big friend, athlete |
| Long oval, narrow chin | older, calm, elegant | teacher, older sibling |
| Inverted triangle, sharp chin | sly, cool, rival | rival, trickster |

### 2. Eyes
Anatomy of an anime eye, in drawing order: thick upper lash line (the heaviest line on the whole face), thin or broken lower line, iris (often a vertical oval, partly hidden under the upper lid), pupil, highlight(s), optional upper-lid crease, optional lashes. [knowledge]

What makes an eye read as...

| Target read | Shape recipe | Prompt words |
|---|---|---|
| Child / innocent | tall round eye, iris 70-80% of eye opening, big highlight, eye set low, wide gap | "very large round eyes set low on the face, big irises, one large round highlight" |
| Cute / gentle | outer corner droops down (tareme), rounded top line, short lashes | "soft downturned outer eye corners, rounded upper lash line" |
| Determined / spirited | outer corner tilts up (tsurime), flatter top line, brow close to the eye, smaller highlight | "slightly upturned outer eye corners, straight firm upper lash line, eyebrows low and close to the eyes" |
| Cool / rival | narrow eye height (about 60% of the cute eye), small iris with white visible, straight top line | "narrow sharp eyes, small irises, straight upper lash line" |
| Sleepy / calm | upper lid covers the top third of the iris, flat line | "half-lidded relaxed eyes" |
| Kind adult | smaller eyes (1/6 of face height), visible crease, eye line near the head middle | "smaller gentle adult eyes with a visible eyelid crease" |
| Mascot / animal | solid dot or bean eyes, no iris detail | "simple black dot eyes" (only place solid black is welcome) |

Era/genre looks (describe, never name a title or artist): [knowledge]

| Look | Eye traits | Use for |
|---|---|---|
| 1970s-80s classic | tall eyes, many star-like highlights, long lashes, dense detail | retro/romance parody; too busy for young colorists |
| 1990s cel | large eyes, angular top line, 2 crisp highlights, pointed chin, thicker outlines | bold coloring pages; lines survive thresholding well |
| 2000s soft "moe" | very large round eyes, low on face, tiny nose and mouth, rounded everything | youngest, cutest cast |
| 2010s-2020s modern digital | medium-large eyes, thin clean lines, detailed layered iris, soft gradients | colour covers; simplify iris for B&W |
| Action/adventure for kids | medium eyes, simple iris (ring + pupil + 1 highlight), strong brows | readable action, best 1-bit result |
| Chibi / super-deformed | eyes 1/3 of face height or dots, no nose, head 1/2 to 1/3 of total height | gags, stickers, page corners |

Coloring-book eye spec (our house style): thick upper line, thin lower line only at the outer third, iris outline as a closed oval, pupil small solid or outlined, exactly one large and one small highlight, both closed circles; both eyes mirror each other and highlights sit on the SAME side in both eyes (light comes from one direction). [knowledge]

### 3. Eyebrows
- Brows carry most of the emotion; eyes without brows are ambiguous. Keep them visible THROUGH the fringe (anime convention: brows and eye outlines are drawn over hair). Prompt: "eyebrows visible over the bangs". [source: convention of drawing eye outlines over hair]
- Design axis per character: thickness (thin line / medium / thick block), shape (arched / straight / short dash / angled), distance to eye. Thick short brows = energetic, comic, stubborn; thin arched = gentle; straight low = serious. [knowledge]
- Angles: inner ends down = anger/determination; inner ends up = worry/sadness; both raised = surprise; one up one down = doubt/smug. Asymmetric brows instantly add personality. [knowledge]

### 4. Nose and mouth
- Nose: front view = a dot, a short tick, or a tiny shadow wedge; often omitted for the cutest faces. 3/4 and side view = a small pointed bump. Never ask for nostrils on child characters. [source: nose simplification is a listed convention]
- Mouth vocabulary:

| Mouth | Shape | Meaning |
|---|---|---|
| Small curve | short upturned line | content, default |
| Open smile | D on its side, flat top, round bottom, tongue as a bump | joy, laughing |
| Wide grin | long curve with a closed teeth band (one shape, no individual teeth) | cheeky, confident |
| Cat mouth | rounded "w" / sideways 3 | mischief, playful [source] |
| Single fang | one small triangle at a mouth corner | feisty, mischievous [source] |
| Small "o" | tiny circle | surprise, curiosity |
| Wavy line | squiggle | nervous, queasy, embarrassed |
| Triangle / inverted V | small pointed shape | pout, grumpy |
| Flat line | short straight dash | deadpan, focused |
| Big shout | large rounded rectangle, uvula optional | yelling, shock |
| Puffed cheeks + tight pout | round cheeks, tiny mouth | sulking, frustration [source] |

- Teeth: draw as one white band or leave the mouth interior open/white; individual teeth look creepy and AI gets them wrong. Prompt: "open smiling mouth, teeth drawn as one simple white band". [knowledge]
- In 3/4 view the mouth shifts toward the far side with the centre line; a mouth left centred on the silhouette is the classic "floating mouth" defect. [knowledge]

### 5. Expression recipes (brow + eye + mouth + optional symbol)

| Emotion | Brows | Eyes | Mouth | Symbol (optional) |
|---|---|---|---|---|
| Happy | relaxed arcs | open, or closed upward arcs "^ ^" | open D smile | small sparkles or flowers nearby |
| Delighted/cute | raised | two thick upward half-circles [source] | open smile | blush ovals on cheeks |
| Excited/amazed | high | wide, star or sparkle highlights [source, flagged uncited there] | big open smile | four-point sparkles around head |
| Determined | inner ends down | wide, small highlight | firm small line or clenched grin | short burst lines behind head |
| Angry (comic) | sharp V | narrowed or white blank | shout or gritted band | cross-shaped vein mark on forehead [source] |
| Sad | inner ends up | lower lid raised, big wobbly highlights | small downturned curve | tear bead at eye corner [source] |
| Crying hard | inner ends up | closed arcs or "> <" | wide wavy open | stream tears [source] |
| Surprised | raised high | round, small pupils, white all around iris | small "o" | 2-3 short radiating shock lines by the head |
| Shocked/horrified | raised | white blank circles | large open rectangle | vertical gloom lines over forehead [source] |
| Nervous/awkward | uneven | glancing sideways | wavy line | one large sweat drop at temple [source] |
| Embarrassed | inner up | "> <" or looking away [source] | wavy or tiny | diagonal hatch blush lines across cheeks [source] |
| Confused | one up, one down | dots or normal | small "o" or tilted line | question mark, or swirl above head |
| Dizzy | loose | spiral eyes [source] | wobbly open | small stars circling |
| Sleepy | relaxed | half-lidded or closed lines | small yawn "o" | "z z z", nose bubble (comic sleep) [source] |
| Smug/proud | one raised | half-lidded | sideways grin or cat mouth | single sparkle near chin |
| Thinking | one lowered | looking up and aside | small flat line, hand on chin | "..." bubble (the source reads it as silence, uncited; thinking is our use) |
| Idea | raised | wide | open smile | light bulb above head |
| Scared | inner up, tight | small irises, wide whites | wavy open with trembling outline | shiver lines around the body (the source lists trembling for anger/shock; fear is our use) |

Manpu rules for children's coloring pages:
- Keep to the gentle set: sparkle, sweat drop, blush, tear bead, question/exclamation mark, light bulb, music note, heart, zzz, motion/shock lines. Skip nosebleeds and similar adult-coded symbols entirely. [knowledge]
- Symbols are closed outline shapes with white inside, floating near (not overlapping) the head; a sweat drop is a teardrop outline about 1/6 of head height. [knowledge]
- Symbols combine: sweat drop + blush lines = flustered; sweat drop + vein = irritated but holding back. Combination clarifies the feeling. [source: search summary only (unverified)]
- Prompt form: "a single large cartoon sweat drop outline beside her temple" / "three small four-pointed sparkle outlines around his head" / "short straight shock lines radiating from the side of the head". Give the count; models over-produce symbols. [knowledge]

### 6. Hair
Structure: hairline and parting first, then three masses, each made of a few clumps: [knowledge]
1. Fringe (bangs): 3-5 clumps falling from the part toward the brows.
2. Sides: 1-2 clumps each side in front of the ears (sidelocks) framing the cheeks.
3. Back/top mass: the silhouette maker (bob, spikes, ponytail, twin tails, bun, braid, long straight, curls).

Clump rules:
- Each clump is a tapered "banana leaf" shape: wide at the root, pointed tip, two smooth curves. Vary widths (big, medium, small) so it does not look like a comb. [knowledge]
- Flow radiates from the crown whorl or the parting; all clumps should trace back to it. [knowledge]
- Interior lines: 1-3 short flow lines per large clump at most. For 1-bit pages, every interior line must either close a region or be clearly a short accent; half-closed slivers become uncolorable specks. [tested]
- Shine: an outlined highlight band or a few outlined lozenges, not a gradient. Or omit. [knowledge]
- Dark hair on a coloring page stays WHITE with an outline; say "hair left white and uncoloured, outline only" or the model floods it black. [tested]
- Hair overlaps the face outline: the fringe shadow/edge sits in front of the forehead; ear either fully shown or fully hidden, not half-dissolved. [knowledge]

Silhouette vocabulary (pick distinct ones across the cast):

| Family | Options | Reads as |
|---|---|---|
| Short | spiky upward, messy tufts, bowl cut, short bob, buzz with tuft | energetic, sporty, plain-spoken |
| Medium | chin bob with blunt fringe, shoulder flip-out, wavy bob, side-swept | friendly, neat, bookish |
| Long | straight to waist, low ponytail, high ponytail, single braid, twin braids | calm, graceful, diligent |
| Tied | twin tails (high/low), side ponytail, twin buns, single top bun, half-up | lively, playful, tidy |
| Texture | big soft curls, tight coils/afro puffs, fluffy cloud hair, drill curls | warm, distinctive, proud |
| Extras | single antenna strand (ahoge), cowlick, long forelock over one eye, swept-up fringe | goofy / mysterious / bold |

Fringe types: blunt straight, parted centre, parted side, swept to one side, M-shaped, short choppy, covering one eye, none (forehead shown). The fringe is the second-best identifier after the back silhouette. [knowledge]

Accessories (must be large, simple, closed shapes): ribbon bow, headband, hairpin (star/flower/leaf/crescent shape), scrunchie, bandana, goggles on forehead, cap worn backwards, headphones round neck, round or square glasses, bandage on nose/cheek, flower crown, hood. Position them with a side: "a star-shaped hairpin on the LEFT side of her fringe (viewer's right)". [knowledge]

### 7. Cast readability from the head alone
Head-ID test: fill each character's head solid black at thumbnail size (64 px tall). If two silhouettes could be confused, redesign one. Then a second test in line art with no bodies: can a child point to "the one with the goggles"? [knowledge]

Differentiate on at least 3 of these 6 axes for every pair in the cast:

| Axis | Values |
|---|---|
| Hair silhouette | short spiky / bob / long / tied / curly / covered |
| Fringe | blunt / parted / swept / none / over one eye |
| Eye shape | round / droopy / upturned / narrow / dot |
| Brows | thin / thick / short dash / hidden |
| Accessory or mark | one unique item each (never two characters with glasses) |
| Head shape and size | round / egg / square / long; relative height in the group |

Example cast card (original, safe to adapt):
```
KID A (lead):    short spiky hair sweeping up at the front in 5 big clumps, thick short eyebrows,
                 large round eyes with slightly upturned corners, goggles pushed up on forehead
KID B (friend):  chin-length bob with a blunt straight fringe, thin arched eyebrows,
                 large soft downturned eyes, star-shaped hairpin on her left
KID C (big pal): very short hair with one tuft at the crown, squarer face, small dot-like eyes,
                 thick straight eyebrows, bandage across the nose
ADULT (teacher): long hair in a low side ponytail over one shoulder, smaller eyes with a lid crease,
                 round glasses, longer oval face
MASCOT:          no hair; round head, bean eyes, tiny beak/mouth
```
Why this works: no two share silhouette, fringe, or accessory, so even when a model leaks one attribute the other two still identify the character and the swap is easy to spot in QC. [tested: attribute leakage is our most common multi-character failure]

### 8. Prompt vocabulary and templates
Model behaviour to respect:
- FLUX.2 klein: no automatic prompt enhancement, so write everything out; plain prose; most important thing first; the guides suggest staying near or under ~100 words; no weight syntax, use phrases like "prominently" instead. [source; "no prompt enhancement" is from a search summary of the BFL guide (unverified); the ~100-word limit comes from a third-party guide, not BFL]
- klein 4B is a step-distilled model run at about 4 steps with guidance 1.0; at guidance 1.0 a negative prompt has little or no effect in most local runners, so phrase everything POSITIVELY ("mouth closed" rather than "no teeth"). Unverified on our sd.cpp build: test before relying on negatives. [knowledge]
- Reference editing: describe what should change, not what the reference already shows; refer to inputs by number ("the girl from image 1"); klein is reported to accept up to 4 references (BFL help pages via search summary, a hosted-API limit; unverified for our local sd.cpp build; the model card gives no number). [source]
- Gemini image (via Figma): accepts longer, structured descriptions and follows per-character clauses better; still paste the same head block verbatim. [tested: best adherence in our project]

Single head / expression sheet template:
```
Black and white line art for a children's coloring book, clean bold outlines, pure white background,
no shading, no grey. Head-and-shoulders view of [NAME], about 8 years old: [HEAD BLOCK].
Expression: [BROWS], [EYES], [MOUTH]. [ONE SYMBOL WITH COUNT, or omit].
Eyes are clean outlines with empty white irises and one round highlight. Hair drawn as a few large
chunky clumps with a clear outer silhouette, left white, no fine strands.
```
Expression sheet (do with a reference-editing model, one edit per expression, same seed):
```
Keep the character from image 1 exactly the same: same hair shape, same hairpin, same face.
Change only the expression to: eyebrows raised high, eyes wide and round, small "o" mouth.
```
Multi-character clause pattern (one sentence per character, position first, head block second, expression last):
```
On the left, [KID A head block], grinning with a wide open smile. In the middle, [KID B head block],
looking up with a small surprised "o" mouth. On the right, [KID C head block], arms crossed,
one eyebrow raised. Exactly three children, each one different, nobody else in the picture.
```

Word bank (neutral, model-friendly):
- Head/face: "round face with full cheeks", "short small chin", "egg-shaped face", "squarer jaw", "head turned three-quarters to the left", "head tilted slightly", "looking over the shoulder", "facing the viewer".
- Eyes: "large round", "tall oval irises", "downturned outer corners", "upturned outer corners", "narrow", "half-lidded", "closed in happy upward arcs", "wide with small pupils", "looking to the side", "one eye winking".
- Brows: "thick short", "thin arched", "straight and low", "angled down toward the nose", "raised", "one raised", "visible over the bangs".
- Mouth: "small closed smile", "wide open laughing mouth", "cheeky grin with teeth as one white band", "small round o", "wavy nervous line", "pout", "tongue sticking out at one corner", "cat-like mouth".
- Hair: "in N big clumps", "spiky tufts pointing up", "blunt straight fringe ending just above the eyebrows", "side-swept fringe", "two high twin tails", "low ponytail over the right shoulder", "single thick braid", "fluffy rounded curls", "one stray strand standing up at the crown".
- Line quality: "uniform bold outline", "thicker outer contour, thinner inner lines", "all shapes closed", "open white areas to color".

### 9. Face/hair defects in AI output and fixes

| Defect | How to recognise | Fix (cheapest first) |
|---|---|---|
| Clone faces | all characters share eye shape and mouth | different expression + head angle + eye-shape words per character; reduce cast; composite from single-character renders |
| Attribute leakage | accessory/hair of A appears on B, or both | unique attributes only (never two of one item); put each character in its own sentence with a position; shorten prompt; generate characters separately and compose with OpenCV |
| Role swap | right designs, wrong positions/actions | lead with positions ("on the left ..."); accept a mirrored layout if the story allows; flip image only if no text/handedness matters |
| Extra/duplicate person | a 4th head in the background, or twin of the lead | "exactly N children, nobody else"; simpler background; crop; white-out in post with a mask and re-run QC |
| Mismatched eyes | different sizes, heights, iris shapes, highlight on opposite sides | make the face bigger in frame; front or mild 3/4 view; regenerate; small fix by mirroring one eye in post for front views |
| Melted small face | face under ~8% of image height becomes blobs | closer shot; fewer characters; draw far faces with dot eyes on purpose; back view |
| Black-flooded hair/iris | large solid black areas | "hair left white, outline only", "empty white irises"; in post, detect big black blobs (connected component area > ~1.5% of page) and reject |
| Strand noise | hundreds of fine hair lines, grey after threshold | "few large clumps, no fine strands"; larger line weight; morphological open/median before threshold; reject if too many tiny components inside hair |
| Fringe eats brows/eyes | brows vanish, eye cut by hair | "eyebrows and eyes fully visible over the bangs"; shorter fringe "ending above the eyebrows" |
| Floating/off-centre mouth or nose | features not on the centre line in 3/4 view | regenerate; prefer front or clear 3/4; avoid extreme tilt words |
| Creepy teeth / realistic lips | individual teeth, lip outlines | "teeth as one simple white band", "simple line mouth, no lips" |
| Aged-up or aged-down | child looks teen (long face, small eyes) or baby | restate proportions (rule 13) rather than the age word; add "short chin, large head" |
| Accessory drift | hairpin changes shape/side between pages; goggles become glasses | fixed wording with side; pick simple iconic shapes (star, bow); use reference image; note the side in the character card and check in QC |
| Ear/hair merge | ear half-dissolved into sidelock | "ears covered by hair" or "ears fully visible"; pick one in the head block |
| Unwanted symbols | random sparkles, hearts, pseudo-text | give exact count or say "plain background around the head, no symbols"; erase in post |
| Grey blush gradient | airbrushed cheeks become dither noise at 1-bit | "blush drawn as two small outlined ovals" or three short hatch lines; or omit blush |
| Asymmetric twin tails/buns | one tail missing or different size | "two matching twin tails, one on each side"; front or 3/4 view; avoid heavy occlusion by props |

Automated checks that are realistic on an 8 GB laptop (Pillow/OpenCV, CPU): [knowledge, partly unverified]
- Face count: an LBP cascade anime-face detector with OpenCV `CascadeClassifier.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(24,24))` returns face boxes; compare the count with the expected cast size to flag extra people or missing faces. Frontal faces only; unverified on pure line art, so calibrate on our approved pages first. The cascade file's repository shows no licence, so treat it as a local QC aid only and do not redistribute the file.
- Face size: flag any detected face whose box height is under 8% of the page height.
- A landmark model (28 points, near-frontal faces) exists under an MIT-licensed project for measuring eye symmetry, but it needs PyTorch; too heavy for routine use here, consider it on the CI runner only.
- Black-blob and speck checks from rule tables above run on the thresholded image with `cv2.connectedComponentsWithStats`.

## Pitfalls
- Relying on colour words ("the red-haired girl") in a black-and-white book: nothing distinguishes her on the page. Recognise it when your character card has no shape-based identifier.
- "Same face syndrome": designing a cast by changing only hair. Recognise it by covering the hair; if you cannot tell them apart, vary eye shape, brows and face shape.
- Naming an emotion only ("angry") gives the model's default, often too intense or too adult for a children's book. Always give the three levers and a softness word ("comic", "pouting", "gentle").
- Too many manpu: a page with sparkles, sweat, blush and shock lines at once reads as noise and leaves nothing to color. Limit to 1-2 per character.
- Over-detailed modern irises look great in colour and print as black blots at 1-bit. Keep a separate, simpler eye spec for B&W pages than for the colour cover.
- Changing the head block wording between pages ("bob" -> "short hair") silently changes the design. Recognise it when a character drifts across pages; diff the prompt text first.
- Left/right confusion: "her left" vs "left of the picture". Always write both once in the character card and use the picture-side wording in prompts.
- Trusting negative wording on a distilled model at guidance 1.0. If "no extra people" does nothing, restate it as a positive count and simplify the scene.
- Symbol meanings are cultural: a nose bubble (sleep) or a drop on the temple (awkwardness, not heat) may puzzle young readers unfamiliar with manga; pair the symbol with a clear facial expression so the feeling reads either way.
- The percent grid in section 1 is a working approximation, not measured from a canonical source; adjust to the approved reference sheets, which always win.

## Sources
- https://www.animeoutline.com/how-to-draw-anime-face-structure/ — relative placement of eyes (below head midline, one eye apart), nose, mouth, ears, brows; gives no hairline position and no percentages — tutorial, no tool — checked 2026-11-29
- https://design.tutsplus.com/tutorials/how-to-draw-anime-heads-and-faces--cms-31884 — circle + centre line + eye line construction; listed in search results, not read (unverified) — checked 2026-11-29
- https://en.wikipedia.org/wiki/Manga_iconography — meanings of eye symbols, sweat drops, blush hatching, vein mark, gloom lines, cat mouth, fang, sleep bubble; the star-eyes-as-excitement and ellipsis entries are flagged as uncited there — text CC BY-SA — checked 2026-11-29
- https://www.japanesewithanime.com/2020/03/sweat-drop.html — small vs large sweat drop usage and combining symbols (via search summary) — checked 2026-11-29
- https://huggingface.co/black-forest-labs/FLUX.2-klein-4B — klein 4B: Apache 2.0, commercial use allowed for the open weights, distilled (example 4 steps, guidance 1.0), multi-reference editing (no maximum stated), prompt following depends on prompt style; says nothing on negative prompts or prompt upsampling — model licence Apache-2.0 (the 9B variant is under a non-commercial licence: do NOT use it for the books) — checked 2026-11-29
- https://fal.ai/learn/devs/flux-2-klein-prompt-guide — subject-first ordering, about 100 words, no weight syntax, numbered image references; its claim that negative prompts work applies to that hosted API and is not confirmed for our local distilled setup — checked 2026-11-29
- https://docs.bfl.ai/guides/prompting_guide_flux2_klein — official klein prompting guide (no prompt upsampling, prose, describe the change in edits, up to 4 references); page returned 404 on direct fetch today, content taken from search summary only (unverified) — checked 2026-11-29
- https://github.com/nagadomi/lbpcascade_animeface — OpenCV LBP cascade for anime faces and the detectMultiScale parameters — NO licence file shown (treat as not cleared for redistribution; internal QC only) — checked 2026-11-29
- https://github.com/hysts/anime-face-detector — anime face + 28-point landmark detector, near-frontal faces, needs PyTorch and Python 3.12+ — MIT — checked 2026-11-29
- Project experience (Book 2 pages, 2026) — multi-character failure modes, 1-bit behaviour of fine lines and black fills, verbatim head-block practice — [tested] marks refer to this
