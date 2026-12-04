# Lessons From Our Own Drawings
Tags: tested, lessons, qc, failures, gemini, flux2 klein, z-image, multi-character, duplicates, attribute bleeding, reference sheets, boilerplate, coloring pages
Read this when: before writing any scene or reference-sheet prompt, and when a generated page fails QC.
Level: 5

## Rules (the short version)
1. Never generate a scene before every named character in it has an approved reference sheet ATTACHED as an image; a named child given only in text loses identity on klein (7 of 10 pages), a missing ref makes the model clone an existing face. [tested] book2 scene_02; b2 batch 1 (05-22)
2. With FLUX.2 klein 4B keep 3 or fewer named, face-visible characters per page; with Gemini about 3-5. Hide extra faces (back view, silhouette) or split the moment over two pages. [tested] b2 scene_01 pass vs scene_03/10/12 fail; b1 scene_01/06/07 pass vs scene_04 fail
3. Place characters in separate, readable slots (row, left/centre/right, ring around one centre); never several groups doing parallel activities. [tested] b1 scene_06, scene_07, lineup pass; scene_04 x2 fail
4. Fix duplicates by changing the composition, not by adding "each character appears only once". [tested] b1 scene_04 v1
5. Remove boilerplate sentences that mention "other classmates" unless the scene wants extras; for solo/small scenes add "no other people, nobody else in the picture". [tested] b2 scene_08, scene_10, scene_12
6. Make reference sheets one character per image, full body, front view, neutral expression, no props, no solid-black fills, all identifying items visible, nothing from neighbours at the crop edge. [tested] b2 KOTA/MINA/PIP/DAICHI pass, lineup.png + lineup.v1.png fail, scene_09/12 leaks
7. Bind each prop and emotion in the same clause as its owner's distinctive feature, e.g. "Kota (spiky crest, headband) hugs the basketball, sad", and repeat once at the end. [tested] b2 scene_09 swap, scene_12
8. Change outfits through the refs, not text: klein follows ref clothing over "wear gym clothes instead". [tested] b2 scene_06, scene_12
9. Give adults and non-child characters their own style block without "all children are 8 / big spiky hair". [tested] b2 MS_HOSHI
10. State non-spiky hair as a contrast: "NOT spiky, smooth rounded crew cut". [tested] b2 DAICHI, MS_HOSHI
11. Drop "manga effect lines / shonen" wording or explicitly ban lettering: "no katakana, no sound effects, effect lines as plain strokes". [tested] b1 scene_04 v1 (ドン), zimage_s02
12. Write small accents as "outline only, white inside" (emblems, wristbands, soles, nori, backboard edges); "no solid black" alone does not stop small black fills. [tested] MINA, PIP, KOTA, lineup.png, b1 scene_07, b2 scene_06
13. Avoid tiny signature marks (cheek bandage, pencil behind ear, tied cardigan) on characters who share a silhouette; they are what leaks first. [tested] Kenta's bandage in b2 scene_02/06/10/12, b1 scene_02
14. Put the concrete setting first (ground, furniture, horizon) and keep scene text long relative to the cast list, or the ref layout (row on white) is copied. [tested] b2 scene_01/09 pass vs scene_03/10
15. Say "no words/titles/numbers" on every text-bearing prop (books, clocks, boards); Gemini obeys, klein does NOT (clock numerals in b2 scene_22): on klein leave clocks and floor shadows out and draw them in code. [tested] b1 scene_01, scene_06; b2 scene_22
16. Do content QC on raw images; cleanup/upscale never fixes content. [tested] art300/scene_07
17. Do not use Z-Image Turbo for coloring line art. [tested] zimage_s02
18. Treat exact counts (three spikes) as approximate; judge silhouette identity instead. [hypothesis, weak] KOTA
19. On klein, more than one child per generation breaks "who does what": roles swap (attacker/defender), the hero's sweatband and wristbands bleed onto others, gaze and camera words are ignored. Use the composite route: one child per layer with that child's own sheet, sizes and depth set in compose. [tested] b2 batch 1, 10 of 10 REDO
20. Klein cannot draw a ball in motion from a verb (dribble -> kick, bounce -> disc, pass -> held, miss -> scores). Write the frozen pose with empty hands and draw the ball in code (tools/composite.py shape "ball" with motion strokes). [tested] b2 scene_05, 06, 11, 14, 22
21. Name the hero's signature accessories only inside his own clause; write "bare forehead and bare wrists" for every other child, and remove generic accessory words (wristbands) from the shared style block. [tested] b2 scene_05, 06, 18, 19, 21
22. A blind PASS proves nothing about the story: blind readers missed every role swap and gaze failure; the spec-aware judge caught them. [tested] b2 batch 1
23. Gate every composite LAYER alone before compose: blind-read its verb against the spec action, trace one arm and one hand per sleeve, count digits, tick each signature item on the sheet; for a background count the props, check rim height (about two child heights) and decals. Compose cannot fix a wrong pose. [tested] b2 batch 2 (8/8 REDO: fists not a dribble, one arm not a chest pass, wave not a shot)
24. Compose geometry comes from real life, not typed guesses: same depth = size ratio within the cast ratio (at most about 1.25), feet on the background floor line (a far figure stands higher and is smaller), every action limb at least 3% inside the page, an oval floor shadow under every jumper. [tested] b2 scene_06, 07, 17, 18, 22
25. A code ball is placed from the measured hand of its owner, by verb: dribble = one ball width under an open palm-down hand; pass = on the line between the two pairs of hands, motion strokes trailing to the passer; block = just past the shooter's fingertips with the blocker's palm above it. Size about one face wide. A ball on the wrong hand swaps the roles. [tested] b2 scene_05, 11, 14, 17, 22
26. In a one-child layer there is nobody to look at: write gaze as a direction in the layer's frame ('head and eyes turned to page left'), mood as face and body parts ('eyebrows raised, smiling open mouth'); the sheet's default face (Kenta's scowl) wins over weak mood words. Two-handed actions need a three-quarter front view, never a side view. [tested] b2 scene_06, 07, 11, 17, 22
27. Signature items fall off inside a layer: write each as a concrete shape ('long high ponytail hanging down her back from the bow, hair covering the whole back of the head', 'big round glasses', 'plain wristband with no face and no marks') and tick them per layer; blind readers never report a missing signature. [tested] b2 scene_05, 07, 11, 17
28. Background prompts that name furniture for people or a child's eye height (team bench, sideline, 'seen from low near the floor') bring people in even with 'no people'; write the empty room as bare architecture and list the only objects. [tested] b2 bg 19 (s3 clean), 21 (s1 clean) after the rewrite; bg 18, 19, 21 failed before it
29. Never draw a contact zone (hand pile, handshake, hug, many hands on one trophy) as its own layer: its arms never meet the separately drawn shoulders (orphan hands, floating sleeves, the wristband on the wrong child). Pick a beat of the same text with no contact (the shout with arms up), or pose each child so its arm ends at a planned point and draw only the meeting shapes in code. [tested] b2 scene_19 batch 2 (q3)
30. Compose hygiene, now in tools/composite.py: seal outlines wider (SEAL 6) so a figure's inside is filled white and background lines never run through hair; rebuild art300 from raw on every compose, because a stale art300 made the gate judge an older picture twice. A guest character whose sheet says 'spiky hair' grows the hero's crest unless the layer names his own hair shape ('short fluffy curls close to his head'). [tested] b2 scene_19, 21
31. The sheet wins over the text, so fix a wrong sheet in the sheet: text asked for 'three wavy lines' 6/6 times and the layers drew the sheet's one swoosh logo; 'NOT spiky' and 'outline-only hair' lost 3/3 to DAICHI_J's black patches. Audit every sheet against characters.md (emblem, signature items, no solid black) before a batch; edit small things in code (book2/story/fix_sheets_code.py: erase the logo, draw the emblem, add a cuff, hollow black areas). [tested] b2 scene_19, 21 round 2
32. Klein ignores lean and gaze words in a one-child layer (15/15 arms-up layers symmetric, 0/3 head turns): plan meeting points and gaze in compose (x, flip, the new 'rot' degrees) or ask for a three-quarter view turned to one side; back views all share one nape-fringe template (9/9), so tell back-view children apart by silhouette (size, ponytail over one shoulder, cheek in profile), at most two plain back views per page. [tested] b2 scene_19 round 2
33. Whole-silhouette pasting hides earlier figures: a later arm erased Kota's hand, and the gate blamed his hair. tools/composite.py now prints hidden and hidden_top15 per layer and warns above 10%; order the paste so the hand that must be read comes last, size code props from the nearest child's head (a ball is 0.9-1.2 of a head), and draw small missing props in code ('bottle' shape). [tested] b2 scene_19, 21 round 2

## Details

### Model comparison (our own results only)
| | Gemini 3.1 Flash Image (Figma), Book 1 | FLUX.2 klein 4B Q8_0, 4 steps, CPU runner, Book 2 | Z-Image Turbo | AI Horde |
|---|---|---|---|---|
| Prompt adherence | High: obeys "no numbers/titles", gestures, poses; weak on camera angle (low angle came out eye level) | High for one character; low for props/moods/outfits across several | Ignores "no gray / no text" | Rejected in tests (no logged details) |
| Line quality | Clean, large colorable areas; occasional black fill on naturally black props | Clean lines; habit of spot blacks (hair patches, emblems, bands) | Screentone gray, black hair, framed panel | - |
| Multi-character | ~3-5 fine in slot layouts; 6 in groups duplicates | Reliable up to ~3 face-visible; leaks and extra bodies beyond | Clone faces, wrong bandage owner | - |
| Refs | None used (text only) -> mild accessory bleed | Ref pixels dominate text (clothing, layout, expression) | - | - |
| Speed / cost | Interactive via Figma; per-image speed not logged | Free on GitHub CPU runners; slow, queued in batches (exact times not logged) | Test only | Free, queue-based |
Unverified: exact timings and costs were not recorded; measure next time (see Open questions).

### Failure taxonomy: cause -> fix
- Duplicate character -> too many named figures or parallel groups -> fewer characters, slot layout, unique action per character.
- Cloned face / missing character -> no ref for that character -> make and approve the ref first.
- Attribute bleeding (bandage, pencil, cardigan, sailor collar) -> small marks, shared silhouettes, long shared prompt -> list only characters in scene, big unique markers, bind traits in one clause.
- Hybrid figure (Aiko head on Kota body, b2 scene_10) -> competing descriptions + standing row ref -> fewer characters, bound clauses, concrete setting.
- Swapped props/moods -> props in separate clauses; ref expression (fixed grin) beats text -> bind in owner clause; neutral-expression refs.
- Hero steals the action (b2 scene_12) -> most "hero-looking" ref gets the dramatic pose -> name the actor first and bind the action to their features.
- Unwanted crowd -> boilerplate "other classmates" -> delete it, add "no other people".
- Sticker-sheet / line-up output, no background -> ref is a row on white; setting text too short -> setting first, longer and concrete.
- Wrong outfit -> ref clothing overrides text -> refs in the needed outfit.
- Child-drawn adult -> global child style block -> separate adult block.
- Lettering / SFX -> "manga effect lines", shonen, Z-Image -> ban lettering explicitly, remove wording, avoid Z-Image.
- Solid black areas -> naturally black objects, emblems, ref patches -> "outline only, white inside"; clean ref of black fills.
- Abstract sky arcs (b2 scene_10) -> background objects with no ground anchor -> name the ground and where objects stand.

### Prompt patterns
Worked:
- 2-3 characters, symmetric left/centre/right with one focal prop (b1 scene_06).
- Ring of characters around one centre figure (b1 scene_07).
- Back-of-room camera so extras show only their backs (b2 scene_01).
- Concrete furniture: desks, chalkboard, bench (b2 scene_01, scene_09 background).
- "open book with no words, book spines with no titles, clock face with no numbers".
Failed:
- 6 named kids split over two tables (b1 scene_04).
- "each named character appears only once" as the only fix.
- "manga speed lines and effect lines" + "no text".
- "Kota alone" while boilerplate mentions classmates.
- Separate clauses: "Kota is sad. Aiko is kind. One holds a ball, one a notebook."
- "wear gym clothes instead" with uniform refs.

Snippet:
```
SETTING FIRST: empty outdoor basketball court at sunset, painted ground lines, hoop on a pole standing on the ground at right.
Kota (spiky crest, white headband) sits on the bench hugging the basketball, sad eyes.
Aiko (ponytail, leaf clip) stands left holding a notebook, kind smile.
No other people, nobody else in the picture. Clean black outlines, white fills, no solid black areas,
emblems and wristbands outline only, white inside. No text, no letters, no sound effects.
Again: Kota hugs the ball and is sad; Aiko holds the notebook.
```

### Reference-sheet design rules
- One character per image; never multi-character lineups as refs on 4B-class models (lineup.png, lineup.v1.png).
- Pose shows every identifying item: arms away from body, both wrists and knees visible (PIP hid his band).
- Neutral expression and no props (Kota's grin and ball fought scene_09).
- No solid black anywhere (Daichi's hair patch grew into black hair in scene_12).
- Crop cleanly with margin; no slivers of neighbours (scene_03/09/10 refs).
- Draw a separate ref per outfit the book needs (uniform, gym clothes).
- A crop from an approved earlier book is a valid ref (Ms. Hoshi from Book 1).

### Post-processing lessons
- Threshold + 4x upscale (to 2100x2625) keeps lines crisp and pure B/W and keeps the border, but keeps every content defect (art300/scene_07 nori). QC first, then clean.

## Pitfalls
- A page with hidden faces can "pass" while identities were never actually tested (b2 scene_01): note it in QC.
- One PASS sheet with minor issues (KOTA one wristband) can propagate errors into every scene; fix refs before batching.
- Repeating "only once" or "no X" negatives gives a false sense of control.

## Open questions to test next
1. Gym-clothes refs for Kota and Kenta, rerun scene_06. Expect: gym clothes appear; bandage leak may remain.
2. Remove Kenta's cheek bandage (or make it a large plaster) and rerun scene_10 with 3 characters. Expect: no bandage on Kota.
3. scene_08 without the classmates sentence + "no other people". Expect: empty court.
4. scene_09 with bound clauses + neutral-expression Kota ref. Expect: correct ball/notebook and moods.
5. scene_12 split into two pages (Sho jump; Kenta+Daichi cheering). Expect: Sho keeps the action.
6. Same 3-character prompt with 1 combined ref vs 3 separate ref images. Expect: separate refs reduce leaks (unverified).
7. Gemini vs klein on b2 scene_03 (6 characters). Expect: Gemini better identities but still at least one duplicate.
8. Ban lettering explicitly while keeping "manga effect lines" on Gemini, 3 seeds. Expect: lettering mostly gone; if not, drop the wording.
9. "NOT spiky crew cut" Daichi ref, 3 seeds. Expect: crew cut in at least 2 of 3.
10. Log seconds per image and cost per page for each model. Expect: numbers for the comparison table.

## Sources
- Our own QC logs and images in this repo (pages/raw, book2/pages/raw, book2/story/refs_pending, pages/art300) — checked 2026-11-29
