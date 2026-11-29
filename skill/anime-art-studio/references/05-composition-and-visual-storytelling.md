# Composition and Visual Storytelling for Single-Image Story Scenes
Tags: composition, staging, focal point, rule of thirds, silhouette, foreground, midground, background, negative space, quiet space, shot list, shot size, camera angle, pacing, page turn, text placement, caption, coloring page, character count, manga conventions, speed lines, prompt wording, scene brief
Read this when: you are about to write the prompt for a story scene, plan the 30-scene shot list of a book, or judge whether a generated page "reads" at a glance.
Level: 4

## Rules (the short version)
1. One page = one story beat = one focal point. If the beat needs "and then", it is two pages. [knowledge]
2. Budget characters by model: klein 4B = 1-2 named characters (3 is a gamble: scene 01 passed with 3 named + 2 back views, scenes 10 and 12 failed; 7 failed); Gemini = up to 3-4 (unverified - no Book 2 QC row tests it); anything bigger becomes two pages or a hero + faceless/back-view group. [tested for klein only]
3. Never put "other classmates / people in the background" in a shared boilerplate; state the head count in every prompt ("exactly two children, nobody else in the picture"). [tested]
4. Bind every prop and emotion to its owner in the same sentence as the name, and give each character a fixed screen position (left / right / centre). [tested]
5. Put the most important thing first in the prompt: subject + action, then shot size and angle, then setting, then style lock. FLUX.2 weights early words more. [source]
6. FLUX.2 has no negative prompt: describe what you want ("an empty court, only Kota on it") instead of "no crowd". [source]
7. Say the shot size and the camera height explicitly; otherwise pages tend to come out centred at eye level and the book looks flat (unverified - no source states this default; the guides only say to specify composition). [knowledge]
8. Plan all 30 shots in a table before generating; never use the same shot size more than 2 pages in a row, and never the same size + angle + character count on facing pages. [knowledge]
9. Target mix for 30 pages: about 5 wide, 9 full-figure, 10 medium, 4 close-up, 2 special (bird's-eye, low hero angle, back view, object-only). [knowledge]
10. Squint test: shrink the page to 150 px wide. If you cannot tell who is doing what, the staging failed regardless of line quality. [knowledge]
11. Silhouette test: fill each figure solid black. Arms, props and the key gesture must stick out of the body shape, not overlap the torso. [knowledge]
12. Coloring page backgrounds: 3 depth layers at most, 5-9 large background objects, no texture fields (bricks, leaves, grass blades, crowds), every region closed and at least ~5 mm wide in print. [knowledge]
13. Keep 25-35 % of the page as quiet space (sky, floor, wall); it is where the child's eye rests and where a caption can go. [knowledge]
14. Never ask the image model for caption text; reserve an empty band and set the type in reportlab. [knowledge]
15. Keep faces, hands and the key prop inside the safe box: at least 0.375 in from the binding edge and 0.25 in from the other edges (more if the image bleeds). [source, unverified this session - see Sources]
16. Use manga devices that survive at single-page size (speed lines, focus lines, emotion marks, one inset panel) as sparse open outlines, never as black fills or screentone. [knowledge]

## Details

### 1. The scene brief (fill this before writing any prompt)
A prompt written straight from the story sentence usually stages badly. Fill in seven slots first:

| Slot | Question | Example |
|---|---|---|
| Beat | What changes on this page, in 8 words? | Kota misses the shot and feels alone |
| Focal point | What must the eye hit first? | Kota's face and slumped shoulders |
| Cast | Who exactly, how many, where? | Kota only, centre-left |
| Shot | Size + angle | Wide shot, slightly high angle |
| Layers | Foreground / midground / background | ball rolling away (FG) / Kota (MG) / hoop + one fence line (BG) |
| Quiet space | Where is it empty? | upper right sky |
| Change from previous page | What is different in size/angle/cast? | prev = medium two-shot, eye level |

If the "Beat" slot needs two verbs done by two different people, check the character budget (section 4) before going further.

### 2. Focal point: how to make the eye land
The eye goes to, in rough order of strength: a face (especially eyes looking at the viewer), the point of highest contrast, the most detailed area, an isolated object in empty space, and wherever lines converge. Use two or three of these on the same spot and none elsewhere. [knowledge]

In pure line art there is no colour or tone, so the usable tools are:
- Detail density: put the finest drawing on the focal character; leave the background coarse.
- Line weight: thicker outer contour on the hero (ask for "bold outer contour on the main character, thinner lines for the background").
- Isolation: a ring of white around the hero's head and gesture hand; nothing tangent to them.
- Pointers: other characters' eye-lines, a pointing arm, a floor line, a path or a fence leading toward the focal point.
- Scale: the focal character is the largest head on the page.

Rule of thirds, concretely for a portrait page (e.g. 8.5 x 11 in): divide into a 3 x 3 grid. Put the hero's face on an upper intersection (about 1/3 down, 1/3 in from a side), the eye-line or horizon on the upper or lower third line, never across the middle. Leave the "looking room" on the side the character faces. Use dead-centre symmetry on purpose for only 2-4 pages per book: the calm opening, the triumphant climax, the final group picture. [knowledge]

Leading the reader: in a left-to-right book, action that moves left to right feels like progress, and a character facing right on a right-hand page pulls toward the page turn. A character blocked, sad or going home can face left. For a right-to-left (Arabic) edition, mirror the whole page rather than re-staging. [knowledge]

### 3. Depth: foreground, midground, background
Three layers are enough and each has one job:

| Layer | Job | Coloring-page treatment |
|---|---|---|
| Foreground | Frame or lead-in; gives depth | 1 big simple object cut by the page edge (a ball, a branch, a desk corner, a shoulder seen from behind). Largest closed shapes on the page. |
| Midground | The story: characters and props | Full detail, boldest contour. 50-65 % of page height for the main figure in a medium/full shot. |
| Background | Where we are | 5-9 recognisable objects, drawn as outlines, placed so none touches a head or hand. |

Overlap is the cheapest depth cue: let the foreground object overlap the midground a little, and the midground overlap the background. Avoid tangents (two contours just kissing) - they flatten the picture and create ambiguous regions to colour. [knowledge]

Background simplification ladder (pick a level per page and vary it through the book):
- B0 none: white page, a ground shadow line only. For close-ups and emotion beats. (Risk: looks like a sticker sheet if used with many characters - seen in scene 03.) [tested]
- B1 hint: horizon/floor line + 1-3 props that name the place (hoop, blackboard, bed).
- B2 simple set: one wall or ground plane with 5-9 objects. Default for most pages.
- B3 full establishing: the place is the subject; character small. 3-5 pages per book only.

Things to replace: brick wall -> a few brick clusters at the corners; tree foliage -> one cloud-shaped outline; grass -> a ground line and 3 tufts; crowd -> 2-3 back-view figures or an empty bench; net/fence -> 4-6 wide diamonds; windows of a building -> one row of large panes. Ask for "large open shapes, no shading, no hatching, no solid black areas" and hollow any remaining black bars in post (scene 06 backboard, wristbands, emblems). [tested]

### 4. How many characters can a page carry?
Observed in our own runs (Book 2 QC log):

| Cast on page | klein 4B (CPU runner) | Gemini image | Staging advice |
|---|---|---|---|
| 1 | Best case: 4 of 5 solo character sheets passed (those ran on the sd.cpp v0 runner). No solo story scene has passed yet - scene 08 drew the hero well but added a crowd from the boilerplate. | Reliable (unverified) | Use for emotion beats, openers, any page that must be on-model. |
| 2 | Usable but props/emotions swap (scene 09) and marks leak (bandage moved to the wrong boy, scenes 06/10). | Reliable (unverified) | Fixed left/right slots, different heights, different silhouettes, one prop each. |
| 3 | Gamble: scene 01 passed (3 named + 2 back-view classmates); scenes 10 and 12 gave a hybrid extra person, role swap and clothing leakage. | Usually fine (unverified) | Triangle arrangement; make one a back view or half-cropped. |
| 4+ | Failed (scene 03: 7 characters -> duplicates, wrong outfits, no background). | Risky above 4 (unverified) | Split into two pages, or hero + anonymous group (see below). |

The QC log records the intended cast size only for scenes 01 and 03; the row placement of scenes 06, 09, 10 and 12 is our reading of the notes. The whole Gemini column is expectation, not a logged result.

"Whole class" tricks that keep the count low: [knowledge]
- Hero in front, the group as simplified back-view heads along the bottom edge.
- Over-the-shoulder: one named character's back in the foreground, one facing us.
- Show the group by evidence: a row of school bags, shoes at the door, hands raised from below the frame, a scoreboard.
- Reaction page: follow a group beat with a close-up of one face.
- Composite in code: generate each character alone on white, then paste onto a simple background with Pillow (most control, no leakage; watch that line weights match).

Staging two or three characters so they do not merge: [knowledge]
- Give each a different head height (standing / crouching / sitting) so heads form a diagonal or triangle, not a row.
- Keep a white gap or a clear overlap between figures - never shoulders exactly touching.
- Contrast silhouettes: long hair vs spiky, tall vs small, one with a big prop.
- Everyone looks at the focal point (or at each other); one looking out at the reader breaks the scene unless that is the joke.
- Describe them left to right, one sentence each, starting with the position: "On the left, ... On the right, ...". Put distinguishing marks ("only Kenta has a cheek bandage") in the owner's sentence and nowhere else.

### 5. Shot sizes and angles (vocabulary that models understand)

| Shot | What is visible | Use for | Prompt phrase |
|---|---|---|---|
| Extreme wide / establishing | Place dominates, figure < 1/4 page height | New location, loneliness, scale | "wide establishing shot, the character small in the frame" |
| Wide / full-figure | Head to toe, with room around | Action, sport, body language | "full-body shot, whole figure visible from head to shoes" |
| Medium | Waist or knees up | Conversation, handing over an object | "medium shot from the waist up" |
| Close-up | Head and shoulders | Feelings, decision, surprise | "close-up of the face and shoulders, large expressive eyes" |
| Detail / insert | Hands or an object | A clue, a promise, a gift | "close-up of two hands holding ..., no faces" |
| Over-the-shoulder | Back of A, face of B | Dialogue with only one face to keep on-model | "seen over the shoulder of ..., who is shown from behind" |

| Angle | Feeling | Prompt phrase |
|---|---|---|
| Eye level (child height) | Neutral, friendly; default | "camera at a child's eye level" |
| Low angle | Brave, big, triumphant | "low angle looking up at ..." |
| High angle | Small, worried, lost | "seen from slightly above" |
| Bird's-eye | Map view, patterns, a whole court or table | "top-down view from directly above" |
| Back view | Looking toward a goal or the future | "seen from behind, looking at ..." |
| Dutch tilt | Chaos, a fall, a joke (max 1-2 per book) | "tilted camera, dynamic diagonal composition" |

Diagonals mean motion, horizontals mean calm, verticals mean strength or stillness. A sports page wants a diagonal body line and a ball off-centre; a bedtime page wants horizontals. [knowledge]

### 6. Sequencing 30 scenes: the shot list
Make one table for the whole book before the first generation. Columns: `#`, `beat`, `location`, `cast (n)`, `shot`, `angle`, `background level B0-B3`, `facing`, `energy 1-5`, `model`.

Story arc mapped to 30 pages (adapt the numbers, keep the shape): [knowledge]

| Pages | Story job | Typical shots | Energy |
|---|---|---|---|
| 1-3 | Who and where | 1 establishing, 1 full-figure intro, 1 medium with a friend | 2 |
| 4-8 | The want and the first problem | medium and full-figure, first close-up at the problem | 2-3 |
| 9-14 | Tries and fails, rising | alternate action full-shots with reaction close-ups; one bird's-eye | 3-4 |
| 15-17 | Low point | wide high-angle solo, a detail shot, a quiet close-up; B0/B1 backgrounds | 1-2 |
| 18-21 | Help arrives / idea | two-shots, over-the-shoulder, a detail of the key object | 3 |
| 22-26 | The big try and climax | low angles, diagonals, speed lines; the single most dramatic page here | 4-5 |
| 27-29 | Result and feeling | medium group, close-up smile | 3 |
| 30 | Closing image | centred, calm, echoes page 1 with one thing changed | 2 |

Variety checks to run on the table (automatable from a CSV): [knowledge]
- No shot size repeated more than 2 pages in a row; no identical (size, angle, cast count) on consecutive pages.
- Close-ups are never adjacent to each other; every close-up follows a wider shot that shows where we are.
- Each new location is introduced with a wide or full shot.
- At least 4 different angles used in the book; eye level no more than about 60 % of pages.
- Cast count varies: at least 8 solo pages (they are also the cheapest to get right on klein).
- Energy alternates: a 4-5 page is followed by a 1-3 page (a "breather"), except in the climax run.
- The hero is recognisable on at least 26 of 30 pages (2-4 pages may be object, hands or back view).
- For a coloring book, difficulty also varies: mix pages with ~15-25 large regions and pages with ~40-60 regions; do not put the three densest pages together.
- Route by model: with ~10 Gemini images a day (project assumption, quota unverified), give Gemini the 3-4 character pages and the cover; give klein the solo and two-shot pages.

Minimal checker idea (Python, reads the shot list CSV):
```python
import csv
rows = list(csv.DictReader(open("shotlist.csv", encoding="utf-8")))
for a, b in zip(rows, rows[1:]):
    if (a["shot"], a["angle"], a["cast_n"]) == (b["shot"], b["angle"], b["cast_n"]):
        print("same staging on pages", a["n"], b["n"])
for i in range(len(rows) - 2):
    if rows[i]["shot"] == rows[i+1]["shot"] == rows[i+2]["shot"]:
        print("3 in a row:", rows[i]["shot"], "from page", rows[i]["n"])
```

### 7. Picture-book pacing and the page turn
- Traditional picture books are planned as a 32-page dummy thought of in double-page spreads, with thumbnails for every page before any final art; the thumbnail stage is where composition, pacing and eye direction get solved. [source]
- The page turn is the main dramatic tool: pose a question or start an action on one page and hold the answer until after the turn. [source]
- In a coloring-story book printed single-sided (art on the right, text or blank on the left - recommended so markers do not bleed through), every art page is a page turn. So end each page's caption on a small hook and let the next picture answer it. [knowledge]
- Vary time: a slow moment can take two pages (wide, then close-up of the same instant); a montage ("they practised all week") can be one page with 3 small vignettes - but vignettes mean 3 small drawings of the same character, which klein is likely to treat as three different people (inferred from its duplicate-character failures, not tested on a vignette page); build vignette pages by compositing three solo images in code. [knowledge]
- First and last image should rhyme (same place or pose, changed feeling). It is the cheapest way to make a book feel finished. [knowledge]

### 8. Text placement
- Decide per book, not per page: (a) caption band inside the art page, (b) text on the facing left page, or (c) text under a shorter picture. Keep it identical through the book. [knowledge]
- If (a): reserve a clean band of 15-20 % of page height at the bottom (or top) and tell the model "the bottom fifth of the image is empty white space". Check the band in post (mean pixel value near white) and white-out strays before placing type. [knowledge]
- Children's read-aloud text: 1-3 short sentences per page, 16-24 pt for ages 4-8, generous line spacing (about 130-150 % of the font size), left-aligned or centred, never over line art. [knowledge]
- Set all text with reportlab from the manuscript so it stays editable, sharp and correctly spelled; AI-drawn lettering is unreliable and cannot be translated. For an Arabic edition, shape and reorder the text (arabic-reshaper + python-bidi) before drawing it. [knowledge; arabic-reshaper is MIT, python-bidi is LGPL-3.0 - fine as build tools, see Sources]
- Speech balloons, if used: add them in code as white ellipses with a tail, placed in the quiet space, top-left balloon read first (LTR), at most 2 per page, tails pointing at the mouth without crossing a face. [knowledge]
- Safe area: search snippets of the printer's help pages give, for 24-150 pages, an inside (binding) margin of 0.375 in and outside margins of at least 0.25 in without bleed or 0.375 in with bleed, and bleed of 0.125 in beyond the trim. Keep text at least 0.5 in from every edge to be comfortable. These numbers came from search snippets only - confirm in the printer's own margin table before final layout. [source, unverified]

### 9. Manga conventions that still work on a single page
All of these must be drawn as open outlines or sparse lines so the page stays colourable and 1-bit clean. [knowledge]

| Device | Meaning | How to use on a coloring page |
|---|---|---|
| Speed lines (parallel streaks behind a mover) | Fast motion | 6-12 long thin lines in one direction, only behind the moving object |
| Focus lines (radiating from a point) | Shock, big moment, "look here" | 12-20 lines from the page edges stopping well short of the face; once or twice per book |
| Impact burst | Hit, bounce, catch | A small star-shaped outline at the contact point |
| Emotion marks | Sweat drop, anger cross, sparkle, question mark, steam puff | 1-2 small outline symbols near the head |
| Motion arcs / after-images | Swing, jump path | 2-3 curved lines following the path; avoid after-image copies (models turn them into extra limbs) |
| Inset panel | Reaction or detail inside the scene | One rounded rectangle in a corner, added by compositing a second image, with a 2-3 mm white border |
| Frame break | Energy, depth | Let a hand, ball or hair cross the picture border; do it in code by masking, not by prompting |
| Chibi / super-deformed reaction | Comedy beat | A whole page in 2-3-heads-tall proportion, kept for 1-2 gag pages; do not mix proportions on one page |
| Sound-effect lettering | Loud moment | Hollow outline letters added in code, in the book's language |

Avoid on coloring pages: screentone, solid black hair or backgrounds, heavy cross-hatching, dense multi-panel layouts (regions become too small to colour), and speed-line fields that cover the whole background.

### 10. Prompt wording
Order (most important first, because early words carry more weight on FLUX.2): [source]
1. Medium and purpose in 6-10 words.
2. Cast count and who.
3. Each character: position, action, prop, emotion - one sentence each.
4. Shot size + camera height.
5. Setting in three layers.
6. Quiet space / caption band.
7. Line-art lock (the same closing sentence on every page).

Aim for roughly 30-80 words of scene description plus the style lock; the vendor guide calls that mid-length range the usual sweet spot and reserves 80+ words for complex scenes. [source]

Template:
```
Black-and-white coloring book page, clean anime line art. Exactly {N} {child/children} in the picture, nobody else.
{Position A}, {NAME A: 1-line look} {action} holding {prop}, looking {emotion} at {target}.
{Position B}, {NAME B: 1-line look} {action} ..., {emotion}.
{Shot size}, {camera height/angle}. {Midground place}; in the foreground {one big object};
in the background only {2-4 named objects}, drawn as simple outlines.
{Quiet area} is left empty white. Bold outer contours, thin inner lines, large closed shapes,
pure white background, no shading, no gray, no solid black areas, no text.
```

Worked examples (fixing our own failures):
- Solo page that got a crowd (scene 08) -> "Exactly one child in the picture: Kota, alone on an empty outdoor basketball court. Wide shot from slightly above; Kota small, centre-left, shoulders down, the ball resting at his feet. The benches are empty. Upper right is open sky left white." [tested problem, untested fix]
- Two-shot that swapped roles (scene 09) -> "Exactly two children. On the left, Kota (spiky hair, sweatband) hugs a basketball to his chest and looks down sadly. On the right, Aiko (ponytail) holds an open notebook in both hands and smiles at him. Medium shot at eye level, a gap of floor between them." [tested problem, untested fix]
- Seven-character scene (scene 03) -> split: page A "wide shot, Kota in front facing right, three classmates seen from behind in the lower foreground as simple back-view shapes"; page B "medium two-shot" of the two who speak. Or send it to Gemini with at most 4 named characters. [knowledge]

Useful phrases: "rule of thirds, subject on the left third", "off-centre composition", "diagonal composition", "plenty of empty space above the character", "the whole figure fits inside the frame with a margin, nothing cropped", "characters do not overlap", "each character appears once". Words to keep out of prompts: "crowd", "classmates", "team", "people" (as plurals with no number), "collage", "character sheet", "multiple views" - they invite duplicates. When a reference sheet is passed as an input image, say what it is for ("use image 1 only for Kota's design; draw one single new scene") or the layout of the sheet is copied (scene 03). A reference sheet's outfit also overrides the outfit text (scene 21: school uniform drawn in a jersey scene), so use a sheet that shows the right clothes. [tested + source: state each reference's role]

Negative wording note: "no shading / no text" style clauses seem to work as style descriptions in our pipeline, but FLUX.2 officially has no negative prompt, so for objects and people always state the positive ("empty benches", "alone") as well. [source + knowledge]

### 11. Page QC for composition (after generation)
Run in this order; stop at the first fail. [knowledge]
1. Count heads. Equal to the brief? Any face appearing twice?
2. Owner check: each prop, mark and emotion on the right character.
3. Thumbnail at 150 px: who, doing what, where - readable in 2 seconds?
4. Focal point: is the most detailed/isolated spot the intended one?
5. Edges: no head, hand or prop cut by the trim or inside the gutter margin; no figure tangent to the border.
6. Quiet space present and caption band clean.
7. Colourability: no region under ~5 mm (about 120 px at 600 DPI), no black fill larger than a small accent, all contours closed (flood-fill from a corner should not leak into a figure).
8. Variety: differs from the previous and next page in at least one of size / angle / cast.

Automatable proxies with OpenCV: ink ratio (black pixels / all pixels; 4-12 % is a comfortable coloring page, above ~18 % is too dense - thresholds are our working guess, calibrate on approved pages), count and size histogram of white connected components (regions to colour), largest black component area, and emptiness of the caption band. [knowledge, unverified thresholds]

## Pitfalls
- Sticker-sheet page: several characters floating on white with no ground line or overlap. Cause: reference sheet copied as layout, or cast too large. Fix: lower the cast, name the reference's role, describe floor and background. [tested]
- Uninvited extras: a generic crowd sentence in the style boilerplate overrides "alone". Keep boilerplate about line style only; put all people in the per-page text. [tested]
- Role swap and attribute leakage: prop or bandage lands on the other child. Put position + name + prop + emotion in one sentence; give the pair very different silhouettes; prefer Gemini or compositing for critical two-shots. [tested]
- Hybrid extra character: a blend of two descriptions appears as a third person when 3+ are described. Reduce to 2, or make the third a back view. [tested]
- Thirty medium shots at eye level: each page is fine, the book is boring. Caught only by the shot list, never by per-page QC.
- Everything centred: a common result when no framing is given (unverified as a model default). Ask for the third-line placement and looking room.
- Background competing with the hero: equal line weight and detail everywhere. Ask for thinner, simpler background outlines; thin the background in post if needed.
- Tangents and merges: a background line running exactly along a head or arm contour makes one ambiguous shape. Regenerate or erase a gap.
- Cropped feet or top of hair in "full-body" shots: add "whole figure visible with a margin above the head and below the shoes" and generate on a slightly taller canvas, then crop.
- Text baked into the image: garbled letters on signs, jerseys and balloons. Ask for blank signs and outline emblems, add real text in code.
- Close-up overload: close-ups are easy to get on-model, so the shot list drifts toward them; the reader loses the sense of place. Keep them to about 4 of 30.
- Speed lines turned into grey mush after 1-bit thresholding: too many thin lines too close. Ask for "a few long, widely spaced lines".
- Mirroring a page for variety or an RTL edition flips asymmetric marks (bandage side, emblem, any lettering). Mirror only pages without such marks or fix them in post.

## Sources
- book2/pages/qc_log.md (this repository) - all [tested] claims: klein 4B results for 1 / 2 / 3 / 7 characters, the crowd boilerplate, role swap, attribute leakage, sticker-sheet layout, black fills - checked 2026-11-29
- https://docs.bfl.ai/guides/prompting_guide_flux2 - most important elements first, 30-80 words as the usual range, no negative prompts, explicit spatial placement, per-subject description/position/action, state the role of each reference image - model licence not stated on that page (see note below) - page opened and confirmed 2026-11-29
- https://docs.bfl.ai/guides/prompting_guide_t2i_advanced - foreground / midground / background layering in prompts - seen via search snippet only - checked 2026-11-29
- https://fal.ai/learn/devs/flux-2-klein-prompt-guide - third-party guide: lists missing composition and missing spatial relationships as common mistakes, subject first in the prompt, prompts over 100 words confuse the model. It does NOT say the model defaults to centred compositions. It describes a negative_prompt parameter, which conflicts with the vendor guide above; we follow the vendor guide - page opened 2026-11-29
- https://ai.google.dev/gemini-api/docs/image-generation (now redirects to https://aistudio.google.com/docs/image-generation, not opened) and https://blog.google/products-and-platforms/products/gemini/image-generation-prompting-tips/ - shot type first in the prompt template; framing terms such as wide shot, close-up, low angle - search snippets only - checked 2026-11-29
- https://writersrumpus.com/2013/11/22/3-ways-to-pace-your-picture-book/ - 32-page dummy, thinking in spreads, thumbnails, page turn used to delay an answer - checked 2026-11-29
- https://www.highlightsfoundation.org/?p=12445 - picture-book dummy and testing page turns - search snippet only - checked 2026-11-29
- Printer margin/bleed numbers (0.375 in inside, 0.25 / 0.375 in outside, 0.125 in bleed, 24-page minimum) - from search-result snippets of the print-on-demand help centre; the page itself was NOT opened under this skill's research rules, so verify in the printer's own table before layout - 2026-11-29
- Licence notes - checked 2026-11-29: FLUX.2 klein 4B weights are Apache-2.0, commercial use allowed (https://huggingface.co/black-forest-labs/FLUX.2-klein-4B); klein 9B and FLUX.2 dev weights are under the FLUX Non-Commercial License (their model cards on the same site) - do not use them for the books. GitHub licence fields: opencv/opencv Apache-2.0, mpcabd/python-arabic-reshaper MIT, MeirKriheli/python-bidi LGPL-3.0 (copyleft applies to the library, not to PDFs made with it). Unverified: Pillow (GitHub shows no standard licence id; believed MIT-CMU), reportlab open-source edition (believed BSD), and the Gemini terms for commercial use of generated images.
- Everything marked [knowledge] is general illustration, film-staging and manga craft knowledge, not tied to one source.
