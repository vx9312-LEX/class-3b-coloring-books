# Curriculum: growing the drawing skill step by step

Six levels, each built on the one before. A level is "held" only when its mastery check has been passed on
real images and recorded in the journal. When a page fails, find the LOWEST level whose check it breaks and
repair that level first: a wrong hand is level 3, a confused cast is level 3-4, a boring book is level 4, and
no amount of level-5 prompt wording fixes them.

How to use this file
- New to a job: walk the levels in order and do each practice task once (small, cheap images).
- Learning something new: file it under the right level, add it to the matching reference, link it here.
- Reviewing a failure: name the level, re-read that level's reference rules, re-do its practice task.
- Every practice task ends with a four-part lesson card (`scripts/log_lesson.py`).

## Level 1 - See and say (fundamentals and vocabulary)
Goal: describe any figure precisely and judge whether a drawing is well made.
- Read: `01-drawing-foundations.md`, `20-research-and-source-hubs.md` (how to look things up).
- Know: line weight hierarchy, construction from simple forms, head-unit proportions by age, basic perspective words.
- Practice: take three finished images; write a blind read-back for each (laws, section 2) and estimate each figure's height in heads.
- Mastery check: your read-back lets another reader sketch the same layout; your head-unit estimates are within half a head of a careful measurement.

## Level 2 - One face, one head (faces, eyes, hair, expression)
Goal: a single character head that is appealing, on-style and readable from its silhouette.
- Read: `02-faces-eyes-hair-expressions.md`, `06-anime-styles-old-and-modern.md`.
- Practice: design one head; generate it with three expressions (joy, sadness, surprise); check hair is drawn as large clumps with a clear outline and no solid fills.
- Mastery check: all three are recognisably the same person; a stranger names each emotion correctly; `lineart.py check` shows no grey and no large solid black.

## Level 3 - One whole character (body, hands, pose, design)
Goal: a full-body original character with signature features that survive any pose.
- Read: `03-hands-poses-action.md`, `04-character-design-and-casts.md`.
- Practice: write the fixed text block; make the reference sheet (front view, neutral face, arms away, no props); then draw the same character running, sitting and reaching.
- Mastery check: the sheet passes the gate; in all three poses the signature features are present, hands have five digits, joints bend correctly, balance is believable (human-reality checklist H1-H5).

## Level 4 - People together (casts, pairs, composition, variety)
Goal: two or more distinct people in one readable picture, and many pictures that do not repeat.
- Read: `05-composition-and-visual-storytelling.md`, `12-character-consistency-methods.md`, `17-scene-self-reading-gate.md` (roster, variety, count table).
- Practice: design a cast of four with maximally different silhouettes plus a roster of six extras; draw one pair interacting (they touch or exchange something); plan a 10-page shot list with no repeated shot + angle on neighbouring pages.
- Mastery check: a blind reader tells the pair apart, names who does what and feels what; nobody on any page is a copy of anyone else; the shot list passes `validate_specs.py`-style checks (counts add up, variety holds).

## Level 5 - Pages that pass the gate (models, prompts, control, clean-up, QC)
Goal: turn a spec into a finished page that passes every law, by choosing the right method.
- Read: `10-image-models-and-licences.md`, `11-prompting-playbook.md`, `09-lessons-from-our-drawings.md`, `13-control-pose-layout-inpainting.md`, `14-lineart-cleanup-vector-upscale.md`, `16-quality-control-and-failure-fixes.md`, `07-coloring-page-craft-and-print.md`.
- Practice: for one 2-character spec and one 5-character spec: pick the route (single generation vs composite vs stronger model), generate two seeds, run the full gate with independent readers, fix the cheapest way, log the cards.
- Mastery check: both pages reach PASS through `scene_gate.py judge`; you can explain each choice with a rule and its evidence.

## Level 6 - Whole books and new territory (production, covers, code drawing, research)
Goal: a complete, consistent, printable book - and the ability to extend the skill itself.
- Read: `08-colour-covers-and-thumbnails.md`, `15-drawing-with-code-svg.md`, `20-research-and-source-hubs.md`, and the journal.
- Practice: produce a 6-page mini-book (cover, title page, four scenes) end to end, including print files and pre-upload checks; run one research question through the full protocol and one planned A/B experiment from the open-questions list.
- Mastery check: all pages PASS, the files pass the print checks, the pass rate and the lessons are reported honestly, and at least one `[source]` rule was promoted to `[tested]` (or struck out) because of your experiment.

## The self-improvement cycle (never finished)
1. Draw -> gate -> lesson card, for every image (law 8).
2. Weekly or per book: read the journal, promote repeated cards to rules, delete rules that evidence contradicted, update the open-questions list in `09-...`.
3. Pick one open question, design the smallest experiment that answers it (one variable, same seed), run it, record it.
4. When the field moves (new model, new tool): research protocol in `20-...`, then a small test before trusting it.
5. Rebuild the index (`scripts/build_index.py`) so the next session finds everything.
Progress is measured, not felt: first-try pass rate at the gate, number of redraws per page, and the count of
`[tested]` rules are the numbers to watch.
