# The Laws and the Scene Self-Reading Gate
Tags: laws, strict rules, gate, self-reading, blind read-back, review, approval, counts, arithmetic, numbers, human reality, real life, anatomy, proportions, scale, physics, variety, clones, lookalike, duplicates, extras, crowd, creativity, idea line, story match, lesson card, learned, apply, detect, when
Read this when: BEFORE generating any page (to write its spec) and AFTER generating it (to decide pass / fix / redo). Nothing is approved, shown as finished, or put in a book without passing this gate.
Level: 5

## Rules (the short version)
These are the laws of the studio. They exist because the owner of this work asked for them in these words:
vary the people, read every scene yourself, match the story, the numbers and real human life, be creative in
every drawing, check precisely, and learn from everything you do.

1. READ BEFORE YOU BELIEVE. Never accept an image because of what the prompt said. Describe what is really on the page first (blind read-back), then compare with the spec. [tested] b2 scene_01 was approved from memory of the prompt; a re-read found two identical back-view kids and the teacher wearing the hero's wristband.
2. THE NUMBERS MUST ADD UP. Every scene has a spec with countable expectations; record the observed counts; any mismatch is an automatic REDO, with no judgment call. [tested] b2 scene_03 (hero x2), b1 scene_04 (Daichi x2, Nana x2).
3. MEASURE IT AGAINST REAL LIFE. People must be believable humans doing a believable thing: bodies, sizes, contact, physics, gaze, behaviour, clothing for the place. [knowledge]
4. EVERYONE ON THE PAGE IS SOMEONE. No clones: every visible person differs in silhouette from every other; the hero's signature features belong to the hero only; extras come from a designed roster, never from the words "other classmates". [tested] b2 scene_08 crowd of look-alikes, scene_10 hybrid child, scene_03 collage.
5. THE HERO IS NOT ALONE BY ACCIDENT. If the story has friends in the moment, they must be there as themselves. A page where the "friends" are copies of the hero counts as the hero alone, and fails. [tested] b2 scene_03, scene_12.
6. STORY TRUTH BEATS PRETTY. A stranger looking only at the picture must be able to retell the scene sentence: who does what, to whom, feeling what. Swapped roles, props or moods fail even when the drawing is beautiful. [tested] b2 scene_09 (ball and mood swapped), scene_21 (wrong helper).
7. ONE FRESH IDEA PER PAGE. Each page has an "idea line" written before generating (the thing that makes this picture worth looking at) and the review checks that it survived. Never the same camera angle + shot size + main pose on two pages in a row. [knowledge]
8. LEARN OUT LOUD. Every attempt, pass or fail, ends with a four-part lesson card: what I learned, how to apply it, how I know (how to detect it), when it is needed. No card, no closure. [tested] rules written this way were reused the same day (hollow fills, boilerplate crowd).
9. THE GATE IS THE ONLY DOOR. A page is approved only by `scripts/scene_gate.py judge` on a complete review file. No "probably fine", no approving by eye alone, no skipping for speed. [tested] manual approval of b2 scene_01 was wrong.
10. FRESH EYES WHEN YOU CAN. When subagents are available the blind read-back is done by a reader who has NOT seen the prompt; the author of the prompt is the worst judge of the image. [knowledge]
11. FIX THE PLAN, NOT THE ADJECTIVES. If a structural check fails twice (count, roles, clones), change the page design or the method (fewer face-visible characters, composite, stronger model). [tested] "each character appears only once" did not stop duplicates (b1 scene_04 v1).
12. TELL THE OWNER THE TRUTH. Report pass rates, failures and what was learned in plain words; never present an unreviewed page as finished. [knowledge]

## Details

### 1. The scene spec (write it BEFORE generating)
The spec is the contract the picture is judged against. One JSON object per page:

```json
{
  "n": 9,
  "text": ["Aiko sits down next to Kota. \"Can I listen?\" she asks.", "\"At my old school, they said I was too small,\" Kota says softly."],
  "story_sentence": "Kota sits sad hugging his basketball while Aiko sits beside him and listens kindly.",
  "named": [
    {"id": "KOTA", "face_visible": true, "where": "right half, seated on the bench", "action": "hugs the basketball on his lap",
     "emotion": "sad, eyes down, shoulders low", "outfit": "school uniform", "props": ["basketball"]},
    {"id": "AIKO", "face_visible": true, "where": "left half, seated beside him, turned toward him", "action": "holds a small closed notebook on her knees",
     "emotion": "gentle, listening", "outfit": "school uniform", "props": ["notebook"]}
  ],
  "extras": {"min": 0, "max": 0, "who": []},
  "people_total": {"min": 2, "max": 2},
  "props": {"basketball": 1, "bench": 1, "hoop": 1},
  "setting": "wooden bench beside the outdoor school court, chain fence and trees behind, low sun",
  "camera": {"shot": "medium", "angle": "eye-level"},
  "idea": "the low sun sits between the two heads like a shared lamp; long empty court behind shows how alone he felt",
  "reality": ["Kota's feet do not reach flat on the ground (small boy on a bench)", "Aiko's knees point toward Kota"],
  "route": "reference-edit, 2 reference images"
}
```
Rules for specs:
- `named` lists every character who must be recognisable. Keep face-visible named characters within the limit of the chosen method (see `12-character-consistency-methods.md`); the rest go to `extras` (back view / far / roster).
- `extras.who` uses roster ids (section 5), each with its own distinct look. `{"min":0,"max":0}` means the picture must contain nobody else.
- `people_total` = named + extras range. `props` lists only things that can be counted reliably.
- `idea` is one sentence. `reality` lists 1-3 real-life facts this picture must respect.
- If the spec cannot be written (you do not know who stands where), the page is not ready to be generated.

### 2. The blind read-back (after generating)
Before looking at the prompt again, answer from the image alone:
1. How many people? For each, left to right: apparent age, hair shape, headwear / accessories, clothes, what they hold, what they are doing, expression, facing (front / side / back), face visible or not.
2. Which people look like copies of each other (same hair silhouette and same accessories)?
3. Which objects, how many of each? Where is this? Any letters, numbers or logo-like marks?
4. In one sentence: what story does this picture tell?
5. Anything odd (extra limbs, floating objects, merged bodies, strange shapes)?
Write the answers down. Only then open the spec and compare. If the one-sentence story does not match `story_sentence`, the page fails law 6 whatever else is right.

### 3. The count table (arithmetic criteria)
| Count | Pass condition |
|---|---|
| each named character | appears exactly 1 time (0 = missing, 2+ = duplicate) |
| people on the page | within `people_total` min..max |
| look-alike pairs | 0 |
| signature features on the wrong person (hero's headband, another's bandage, ...) | 0 |
| digits on every clearly visible hand | 5 (thumb + 4); hidden or mitten-simple hands are not counted |
| arms / legs / heads per person | at most 2 / 2 / exactly 1; no orphan or merged limbs |
| each counted prop | equals the spec (1 ball means 1 ball) |
| letters, numbers, logo-like marks, sound-effect lettering | 0 |
| team outfits | every player wears the outfit the spec gives them |
| coloring page: solid black / grey / line width | from `scripts/lineart.py check`: solid black <= 0.6 sq in, grey <= 0.01, line >= 1 pt for ages 6-10 |

### 4. The human-reality checklist (measure against real life)
Mark each item pass / fail / na with a note. One fail = the page is not approved.
- H1 Proportions fit the age AND the approved sheets: each child matches its approved character sheet within about half a head (our house style is about 3.2-3.6 heads for 8-year-olds, set by the approved sheets); adults 6.5-7.5 heads; an adult is clearly taller (a child's head top near her chest). Calibrated 2026-11-29: the earlier fixed 4-5.5 band failed pages for matching the approved design.
- H2 Relative heights match the character sheets and life: a child of about 8 stands roughly four-fifths of an adult woman's height, head top near her chest or shoulder; the tall kid is visibly taller than the small ones.
- H3 Joints bend the right way: elbows and knees fold in the natural direction; no arm longer than mid-thigh when hanging; left and right hands on the correct sides (thumbs toward the body's midline when palms face back).
- H4 Contact is real: hands actually wrap or touch what they hold; feet meet the ground; a seated body rests on the seat; a handshake has two right hands meeting.
- H5 Balance: weight is over the supporting foot or the figure is clearly in motion; nobody floats unless jumping.
- H6 Object scale: a youth basketball is about one child head wide (about 22 cm); the hoop rim is far above the children (roughly twice a child's height: 2.4-3 m); desks reach about hip height of a seated child's elbow, chairs fit the children.
- H7 Physics: thrown or bouncing things follow an arc; hair, ties and clothes trail opposite to the motion; liquids and nets hang down.
- H8 Gaze and attention: eyes look at the person or thing the moment is about; listeners face speakers.
- H9 Emotion reads in face AND body: sad = lowered head, dropped shoulders; joy = open chest, raised arms; shy = turned-in feet, hands hidden.
- H10 Behaviour and clothing fit the place and time: jerseys during the game, uniforms in class, shoes on feet; children act as real children would there.
- H11 A group of people looks like a real group: different heights, builds, hair types, some with glasses or hair accessories; nobody is a copy.
- H12 Safe and gentle for children: no dangerous action shown as fun, nothing frightening, modest clothing, nothing a parent or teacher would frown at.
Numbers above are approximate guides from general knowledge (average heights, youth ball size 5, youth rim heights); when a scene depends on one, check a reliable source.

### 5. Variety and creativity
- Roster: design the recurring extras once per book (8-12 children and a few adults), each with a distinct hair silhouette, height, build and at most one accessory, and none sharing the hero's signature features. Use roster ids in specs; never write "other kids".
- On one page: every pair of visible people must differ in at least hair silhouette or height/build plus one more feature. If two back views would look the same, give one a hat, braids, a hood or a different height.
- Across pages: keep a shot list with camera angle and shot size per page; consecutive pages may not repeat the same pair with the same main pose. Aim for at least five different shot types in a 30-page book and change the setting or time of day regularly.
- Idea line: something specific and visible (an unusual angle, a meaningful gesture, a funny background detail, a recurring hidden friend, a satisfying pattern to colour). "A nice picture of X" is not an idea.
- Creativity never overrides clarity for young children: one focal action, readable silhouettes, room to colour.

### 6. Verdict rules (mechanical)
`python scripts/scene_gate.py judge <review.json>` applies them:
- REDO: any count mismatch, look-alike pair, signature misuse, wrong role / prop / emotion / outfit, wrong setting, lost story sentence, human-reality fail, same shot as the previous page, or idea not present.
- FIX: only code-fixable problems remain (solid black areas -> `lineart.py hollow`; a stray mark or tiny text-like squiggle -> erase in code). Fix, re-run the checks, judge again.
- PASS: nothing left. Only PASS writes the page into the approved list.
- INCOMPLETE: the review misses the blind read-back or one of the four lesson parts; nothing can be approved.

### 7. The lesson card (four parts, always)
```
Learned: what is now known that was not known before (one or two sentences, causal).
Apply:   exactly what to do differently next time (a prompt pattern, a spec rule, a tool, a number).
Detect:  how this was found and how to spot it again (the check, the signal in the image, the test that proves it).
When:    the situations where this matters (which page types, models, counts, ages).
```
Record it with `python scripts/log_lesson.py --image ... --model ... --verdict ... --learned ... --apply ... --detect ... --when ...`.
A passing page also gets a card: say what made it work, so it can be repeated on purpose.
Tell the owner the important cards in plain language.

### 8. Doing the gate with independent reviewers
When subagents or a workflow tool are available, run per image:
1. Blind reader (sees only the image): section 2 answers as structured data.
2. Human-reality inspector (sees only the image): section 4 checklist, per person, plus hand and limb counts.
3. Judge (sees image, spec, character sheets and both reports): fills the review file (template: `scripts/scene_gate.py template`), including the lesson card.
Then run `scene_gate.py judge` yourself; the script, not the reviewer, decides the verdict.
Two readers with different lenses catch different things; identical readers mostly repeat each other.
A ready workflow script does all of this for a batch: `workflows/gate_review.js`
(args: `{root, book, names: ["scene_09", "scene_09_s2", "scene_03_kota"], model}`; it writes one review file
per image, runs the gate tool, and logs lesson cards for the batch). Seed variants (`_s2`) of the same page are
reviewed side by side so the best candidate that passes can be promoted.

### 10. Reference sheets: what "right" means (decided 2026-11-30)
- Expression: a sheet shows the character's APPROVED default expression (the base design: Kenta determined, Sho cheerful), not a forced neutral face. Three tries at forcing calm faces failed because the seed head carries its expression; quiet or sad pages get their emotion from body facts in the page prompt, and a separate quiet-head reference is made only if a page fails twice on mood.
- Hands on a sheet: relaxed, fingers together with a visible thumb; mitten-simple hands are fine, scribbled or merged fingers are not.
- Small clothing details follow what the model reliably draws when harmless (crew socks); signature items below the neck must be written into the body text (Daichi's knee bandage).

## Pitfalls
- Reading the image with the prompt still in mind: you will see what you asked for. Read first, compare second.
- Counting "boys" instead of identities: two different boys are fine, the same boy twice is not; check signature features one by one.
- Back views hide identity problems: a page can pass only because faces are hidden; note it and make the back views differ.
- Treating a variety or creativity miss as "minor": the owner asked for both on every page.
- Passing a page because the batch is late. A late correct book beats an early wrong one.

## Sources
- The owner's instructions of 2026-11-29 (variety, self-reading, story + arithmetic + human-reality standards, creativity, four-part lessons, strict rules).
- Our own QC logs and images (pages/qc_log.md, book2/pages/qc_log.md, journal/2026-11-29.md) - checked 2026-11-29.
- Body proportion, child/adult height, youth basketball size and rim height figures are approximate general knowledge (unverified against a primary source).
