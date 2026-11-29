# Drawing Foundations for Anime/Manga (line, form, proportion, perspective)
Tags: fundamentals, line weight, line quality, construction, simple forms, proportions, head units, chibi, child, teen, adult, anatomy, hands, perspective, foreshortening, camera angle, prompt words, qc checklist, practice ladder
Read this when: you need to describe a figure correctly in a prompt, judge whether a generated drawing is "well drawn", or decide which fundamental a failed image is breaking.
Level: 1

## Rules (the short version)
1. Fix the head-count before anything else: decide "N heads tall" per character and write it in the character sheet AND in every prompt. [knowledge]
2. Use these bands: chibi 2-3 heads, young child (4-7 yrs) 4-5, pre-teen (8-12) 5-6, teen (13-17) 6-7, adult 7-8; an older character never has fewer heads than a younger one on the same page. [knowledge]
3. Age is read from ratios, not from height: head size, eye size and position, neck width, shoulder width, hand/foot size, limb length. Change all of them together. [source]
4. Use three line weights only: thick outer contour, medium form lines, thin interior detail [source]; the 3 : 2 : 1 ratio is our own starting value (unverified). [knowledge]
5. For colouring pages every shape must be a closed loop: no gaps in contours, no sketchy double lines, no hatching, no grey. [tested]
6. Thicken lines where forms overlap, touch the ground, or face away from the light; thin them for far objects and tiny details. [source]
7. Judge silhouette first: fill the figure black; if pose and character are not readable, the drawing fails regardless of detail. [knowledge]
8. Build every figure from simple solids (sphere head, box/bean torso, cylinder limbs, wedge feet, mitten hands) before thinking about clothes or hair. [knowledge]
9. Give every pose a line of action (one C or S curve from head to weight-bearing foot) and tilt shoulders opposite to hips for standing poses. [knowledge]
10. Name the camera in every prompt: shot size (full body / knee-up / waist-up / close-up) plus angle (eye level / low angle / high angle) plus view (front / three-quarter / side / back). [knowledge]
11. Put the horizon at the viewer's eye height: for a children's book, eye level of the child hero is the safe default; all same-height standing characters then have the horizon crossing them at the same body point. [knowledge]
12. Avoid strong foreshortening (hand reaching at camera, extreme low angle) on low-budget generators; when needed, describe it as overlap and size ("hand large in the foreground, arm hidden behind it"). [knowledge]
13. Count things in QC: fingers (4 + thumb), limbs, characters, eyes, feet on the ground; counting catches more errors than "looking". [tested]
14. Keep hands simple and visible or deliberately hidden (behind back, in pockets, holding a large object); never half-cropped at the wrist. [knowledge]
15. When an image fails, name the broken fundamental (proportion / construction / line / perspective / gesture) and change only the prompt words for that one. [knowledge]

## Details

### 1. Line: quality and weight hierarchy
Good line is confident (smooth, no wobble or visible hairy re-strokes), closed (ends meet), and
varied on purpose. Sources agree on the default hierarchy: silhouette heaviest, interior lighter,
with weight following space and light rather than being uniform.

| Line role | Relative weight | At 600 DPI on 8.5x11 in (1 pt = 8.3 px) | Used for |
|---|---|---|---|
| Outer contour (silhouette) | 3 | 1.25-2 pt = 10-17 px | outside edge of each figure/object |
| Form lines | 2 | 0.75-1.25 pt = 6-10 px | where one part overlaps another: jaw over neck, arm over torso, hair clumps |
| Detail lines | 1 | 0.5-0.75 pt = 4-6 px | eyelashes, folds, buttons, hair strands, patterns |
| Background | 1-2, always lighter than the figure in front | 4-8 px | scenery, far objects |

The pt/px numbers and the 3 : 2 : 1 ratio are our own starting recommendation; no cited source
gives numeric widths (unverified). [knowledge] For ages 4-8 push everything up one step (contour
up to ~3 pt = 25 px) and delete most weight-1 detail: small hands with crayons struggle with
areas under ~5 mm (own estimate, unverified). Working minimum stroke: keep >= 0.35 pt (3 px at
600 DPI) so 1-bit thresholding does not break it (own estimate, unverified).

Weight modifiers (apply on top of the hierarchy):
- Overlap / contact: thicken slightly where a form sits in front of another or meets the ground.
- Light: lit side thinner, shadow side and crevices (under chin, inside folds) thicker. The cited tutorial also breaks the outline on the lit side; never do that on a colouring page (rule 5).
- Depth: foreground thickest, mid thinner, background thinnest.
- Taper: strokes that end in open air (hair tips, fold ends) taper to a point; strokes that close a shape do not.

Prompt words for line:
```
clean bold black line art, smooth confident outlines, thick outer contour, thinner inner detail lines,
closed shapes, pure white background, no shading, no hatching, no screentone, no grey, no gradients,
large open areas to colour
```
Negative / avoid list (where the model supports negatives; otherwise phrase positively as above):
`sketchy lines, rough pencil, cross-hatching, halftone, grey fill, solid black areas, texture, noise`

QC for line (after 1-bit conversion):
- Stroke width: distance transform on the ink mask, read only on the stroke centre ridge (edge pixels always read ~2 px); ridge 95th percentile should sit in the contour range, ridge 5th percentile >= 3 px.
- Closure: flood-fill white from the page border; then count remaining enclosed white regions. Very few regions = open contours (colour would "leak"); thousands of tiny regions = hatching/texture.
- Specks: connected ink components under ~25 px area are dust; remove or flag.
- Ink coverage: line-art pages normally land around 3-12 % black pixels; above ~15 % suggests fills or hatching. [knowledge - own estimate (unverified), calibrate on our approved pages]

```python
import cv2, numpy as np
g = cv2.imread(p, 0); ink = (g < 128).astype(np.uint8)
dt = cv2.distanceTransform(ink, cv2.DIST_L2, 5)
ridge = (dt > 0) & (dt >= cv2.dilate(dt, np.ones((3, 3), np.uint8)))   # stroke centre pixels only
w = 2 * dt[ridge]                       # rough stroke widths in px
coverage = ink.mean() * 100
n, lab, st, _ = cv2.connectedComponentsWithStats(1 - ink, 4)
areas = st[1:, cv2.CC_STAT_AREA]        # white regions (largest is usually the page background)
tiny = (areas < 400).sum()              # uncolourable regions (< ~0.8 mm side at 600 DPI)
print(coverage, np.percentile(w, 5), np.percentile(w, 95), n - 1, tiny)
```
5th percentile of `w` = thinnest strokes, 95th = "thick contour" estimate. Snippet not yet run on our pages (unverified).

### 2. Construction with simple forms
Think of the figure as a stack of solids; this is what makes a description unambiguous.

| Body part | Solid | Notes for anime |
|---|---|---|
| Cranium | sphere | face plane sliced on the front; jaw is a wedge hanging below |
| Face guide | cross on the sphere | vertical = centre line, horizontal = eye line; both curve with head turn |
| Neck | short cylinder | child: thin and short; adult male: nearly as wide as the jaw |
| Ribcage | egg / rounded box | child: ribcage and pelvis almost one bean shape |
| Pelvis | box / bowl | tilts opposite to the shoulders in a relaxed stand |
| Upper/lower limbs | tapered cylinders | elbows at waist level, wrists at crotch level when arms hang |
| Hands | mitten box + thumb wedge, then 4 fingers | hand length = chin to mid-forehead (adult); smaller for kids |
| Feet | wedge | foot length about 1 head (adult), shorter for kids |

Face placement on the head (front view):
- Realistic adult: eyes at the vertical halfway line of the whole head.
- Anime teen/adult: eyes on or just below the halfway line, eye height about 1/5-1/4 of face height.
- Anime child / chibi: eyes clearly below halfway, eye height up to 1/3 of the face, one eye-width or more apart; nose is a dot or tiny tick halfway between eye line and chin; mouth small, close under the nose; ears from eye line to nose line.
- Younger = rounder cranium, shorter/softer jaw, bigger iris, features packed lower and closer. Older = longer oval, features spread out, smaller iris. [source]

Gesture: one line of action through the spine; contrapposto (shoulder line and hip line tilt in
opposite directions) for relaxed standing; symmetrical straight stance only for character sheets
(turnarounds) and for "stiff/formal" acting.

Prompt words for construction and gesture:
```
dynamic pose with a clear line of action, weight on one leg, shoulders tilted, readable silhouette,
arms away from the body, full body visible head to toe, feet on the ground
```
For character sheets instead: `neutral standing pose, arms slightly away from the body, front view, side view, back view, same height in all views`.

QC for construction:
- Silhouette test: threshold + fill the figure; can you still tell the action and who it is?
- Centre line: does the face cross follow the head turn (nose, mouth, chin on one curve)?
- Tangents: lines of two different objects must not just touch or run along each other; they should clearly overlap or clearly separate.
- Balance: drop a vertical from the pit of the neck; it should land between the feet, or on the weight-bearing foot.
- Symmetry pairs: both eyes same size and height relative to the head tilt; both arms same length; both shoes same design.

### 3. Proportions in head-units
One head-unit = top of skull (not hair) to chin. Total height counts the head itself.

| Type | Heads tall | Head width vs shoulders | Legs (crotch to floor) | Eyes | Hands / feet | Typical use |
|---|---|---|---|---|---|---|
| Chibi / super-deformed | 2-3 | shoulders narrower than or equal to head | ~1 head or less, stubby | huge, low on face | mittens, tiny | mascots, comedy, stickers, simplest colouring pages |
| Young child (4-7 yrs) | 4-5 | shoulders about 1-1.25 heads | ~40-45 % of height | large, below halfway | small, chubby, short fingers | picture-book heroes |
| Pre-teen (8-12) | 5-6 | ~1.5 heads | ~45-48 % | large, at/just below halfway | slimmer, still small | school-age cast |
| Teen (13-17) | 6-7 | 1.5-2 heads | ~48-50 % | medium-large | near adult | older siblings, shonen/shojo leads |
| Adult | 7-8 (heroic 8+) | 2 heads (women), 2-2.5+ (men) | ~50 % or more | smaller, at halfway | hand = face length | parents, teachers |
| Elderly | 6-7 (slight stoop) | as adult, rounded | as adult | smaller, narrower | larger knuckles | grandparents |

These bands are stylised conventions: real children are roughly 4 heads at 1 year, 5 at ~4, 6 at
~8, 7 at ~12, 7.5 as adults (from memory, unverified; classic figure-drawing charts reach each
count a few years earlier). Tutorials disagree by about 1 head: one fetched tutorial gives chibi 3,
child 4, pre-teen 5, teen/young adult 6, adult 7, i.e. the low end of our bands. Treat our table
as the house standard, not as a universal fact. One reference defines a super-deformed head as a
third to a half of total height and a typical anime character as about 7-8 heads. [source]

Landmarks to describe or check (adult, 7.5 heads): chin 1, chest line 2, navel/elbows 3,
crotch/wrists 3.75-4, mid-thigh fingertips 4.5, knees 5.5, ground 7.5. For a 4.5-head child: chin 1,
chest 1.75, navel 2.3, crotch 2.6, knees 3.6, ground 4.5. (Approximate craft values, unverified;
set to agree with the leg column above.)

Mixed-age scenes (teacher + children): relative height is what readers notice.
- A 4.5-head child with a head as big as the adult's reaches about the adult's waist to lower chest.
- Children's heads are nearly the same absolute size as adults' (about 85-90 %, unverified); do not shrink the whole child like a small adult.
- State it relationally in the prompt: `the boy's head reaches the teacher's waist`.

Prompt words by type (pick one line, keep it identical across all pages of a book):
```
chibi:      super-deformed chibi proportions, 2.5 heads tall, very large round head, tiny body, stubby arms and legs, mitten hands
child:      young child about 6 years old, 4.5 heads tall, large round head, big eyes set low on the face, short neck, narrow shoulders, short chubby limbs, small hands
pre-teen:   10-year-old, 5.5 heads tall, slim build, large eyes, slightly longer legs, narrow shoulders
teen:       15-year-old, 6.5 heads tall, slender, longer legs, medium-large eyes, defined neck
adult:      adult, 7.5 heads tall, long legs, shoulders two head-widths wide, smaller eyes, oval face
```
Models follow age words and body-shape words better than the number alone; give both, plus one
relational anchor when several characters share the frame. [knowledge - assumption (unverified), needs an A/B test]

QC for proportion (do it by measuring, not by feel):
1. Measure head height H (skull top to chin) and total height T in pixels on a standing figure. T / H = head count; accept within +/- 0.5 of the sheet value.
2. Check crotch height / T against the leg column above (+/- 5 points).
3. Shoulder width / head width against the table.
4. Across pages: the same character's T/H must not drift more than 0.5; two characters' height ratio must not drift more than ~10 %.
5. Seated/crouched figures: compare head size to hand and torso instead (hand length ~0.6-0.75 H for children, ~0.75-0.8 H for adults).

### 4. Simplified anatomy that actually matters in line art
- Joints bend one way: elbows point back/out, knees point forward. Check each limb has exactly one elbow or knee.
- Arm: upper arm and forearm about equal; elbow at waist; a raised arm drags the shoulder and collar up.
- Leg: thigh and shin about equal; kneecap faces the same way as the toes.
- Hands: palm is a square-ish box, fingers about as long as the palm, thumb starts low on the side of the palm. Child hands: shorter fingers, pudgy, simplified knuckles. Count 5 digits per hand, every time.
- Feet: wedge with a heel; in shoes show sole thickness and a clear toe direction. Left/right feet mirror each other.
- Neck meets the skull behind the jaw, not under the chin centre; in side view it leans forward.
- Hair has volume: the hairline sits on the skull, the outer hair shape floats 5-15 % of head height above it. Describe hair as 3-6 big clumps, not strands.
- Clothes hang from support points (shoulders, waist, hips) and fold at bend points (elbow, knee, armpit, crotch); 2-4 folds per joint is enough for colouring pages.

Prompt words: `simple anatomy, correct hands with five fingers, simple rounded hands, clear elbows and knees, hair drawn as a few large shapes, simple clothing folds`.
Hand-avoidance options when a generator keeps failing: `hands behind back`, `hands in pockets`, `holding a big book with both hands`, `waving with an open palm, fingers together` (fingers together = fewer errors).

### 5. Perspective and foreshortening
Core facts:
- Horizon line = camera eye height. Everything above it is seen from below, everything below it from above.
- Parallel edges converge to vanishing points on the horizon: 1-point (facing a wall / looking down a corridor), 2-point (looking at a corner; normal for rooms and streets), 3-point (looking steeply up or down; adds drama and distortion).
- Size shrinks with distance; overlap is the strongest depth cue in line art; far lines get thinner and less detailed.
- Standing figures of equal height on flat ground: the horizon cuts them all at the same body level (for a child-height camera, at the child's eyes; adults are then cut at about the waist/chest).
- Foreshortening: a form pointing at the camera becomes shorter and its near end larger, and near parts overlap far parts. Cylinder cross-sections become rounder ellipses as they turn toward the viewer.

Camera vocabulary to prompt mapping:

| Intent | Prompt words | Effect / risk |
|---|---|---|
| Neutral storytelling | `eye-level view, medium full shot` | safest; fewest anatomy errors |
| Child's world | `camera at child's eye height, adults seen from waist up at frame edge` | makes kids the heroes |
| Small/vulnerable | `high angle view, looking down` | head larger, feet smaller; legs often get too short |
| Brave/tall | `low angle view, looking up` | feet large, head small; chin and nostrils errors |
| Whole scene | `wide shot, full bodies visible, simple background with clear horizon` | faces become small: lose detail at low resolution |
| Emotion | `close-up of the face, shoulders visible` | no body proportion to judge; check face symmetry |
| Depth | `foreground object large and partly cropped, characters in the middle ground, small simple background` | three planes = easy depth |
| Room | `two-point perspective interior, floor lines converging` | check verticals are vertical |

Foreshortening phrased as observable facts (works better than the word itself):
`reaching toward the viewer, the open hand large in the foreground, the forearm mostly hidden behind the hand, shoulder small behind it`.

QC for perspective:
- Extend 3-4 floor/table/window edges: they should meet near one or two points on one horizontal line.
- Verticals (door frames, walls) parallel unless the shot is a strong up/down view.
- Feet sit on the same ground plane: farther characters are higher on the page AND smaller, never just one of the two.
- Scale chain: door about 2 m, adult about 7/8 of the door, table top at adult hip, chair seat at adult knee; child proportions from section 3.
- Cast-less line art has no shadows, so contact must be shown by overlap (feet overlapping floor lines, objects overlapping the table edge).

### 6. Fundamental to failure to fix map
| Symptom in the image | Broken fundamental | Change in prompt / process |
|---|---|---|
| Child looks like a short adult | proportion | add head-count + "large round head, short limbs, narrow shoulders"; remove words like "slender", "tall" |
| Same character taller/older on another page | proportion consistency | reuse the exact body line; attach the character sheet as reference; add relational height anchor |
| Hairy, doubled or grey lines | line quality | "clean bold line art, single confident outlines"; post-process threshold; regenerate if contours open |
| Flat, sticker-like figure | line hierarchy / overlap | ask for "thick outer contour, thinner inner lines", add overlapping foreground object |
| Stiff mannequin pose | gesture | add action verb + "weight on one leg, shoulders tilted, dynamic line of action" |
| Unreadable tangle of limbs | silhouette | "arms away from the body", change view to three-quarter, reduce props |
| Extra/missing fingers, fused hands | anatomy | simplify or hide hands; fingers together; bigger hands in frame (closer shot) |
| Floating characters, tilted room | perspective | name horizon/eye level, "feet on the floor", simplify background to 1 horizon + 2-3 objects |
| Duplicate or merged characters at 3+ people | (model limit, not a drawing fault) | split the scene, fewer characters per frame, or use the stronger-adherence model [tested] |

### 7. Progressive practice ladder
Each rung = one generated or coded test set plus a measurable pass criterion. Do not climb until the rung passes twice in a row. Log results in the QC log.

| Rung | Exercise | Pass criterion |
|---|---|---|
| 1 Line | Single object (apple, cup, star) as pure line art | 1-bit clean, all contours closed, 0 specks, stroke 95th pct in range |
| 2 Hierarchy | Same object with thick contour + thin detail | measurable two-level stroke widths (ratio >= 1.5) |
| 3 Solids | Sphere, box, cylinder, cone at 3 angles | ellipses consistent, box edges converge |
| 4 Head | One head: front, three-quarter, side | feature lines follow the cross; eye line position matches age band |
| 5 Expressions | Same head, 6 expressions | identity stable (hair, eye shape), only brows/eyes/mouth change |
| 6 Proportion chart | Chibi, child, pre-teen, teen, adult side by side | measured T/H within +/- 0.5 of target for each |
| 7 Turnaround | One character front/side/back | same T/H and same costume details in all views |
| 8 Hands and feet | Open palm, fist, pointing, holding; shoes front/side | 5 digits every time, thumb on correct side |
| 9 Gesture | 6 action poses of one character | silhouette test passes for all 6; balance line correct |
| 10 Camera | Same pose at eye level, high, low angle | horizon consistent with stated angle; proportions adapt correctly |
| 11 Figure + simple room | One character in a 2-point interior | feet on floor, scale chain correct, vanishing lines meet |
| 12 Two characters | Different ages interacting | height ratio per sheet, no attribute swap, clear overlap |
| 13 Three+ characters | Group scene | correct count, each identity intact; if it fails, split or composite [tested as weak on the small CPU model] |
| 14 Full page | Final colouring page with foreground/mid/background | all QC blocks above pass + enclosed regions large enough to colour |

How to use the ladder for self-improvement: when a production page fails, find the lowest rung
whose criterion it breaks, rerun that rung's small test with one changed prompt variable, record
which wording fixed it, then promote the wording into the book's prompt template.

## Pitfalls
- Giving only an age ("a 6-year-old") with no body words: models may drift to 6-7 head pre-teens (unverified). Always add the head-count and the shape words.
- Shrinking a child uniformly: produces a miniature adult. The head stays big; the body shrinks.
- Mixing bands on one page without intent (chibi friend next to a 6-head friend) reads as different art styles, not different ages.
- Uniform hairline-thin lines: look elegant on screen, break during 1-bit thresholding and are hard for kids to colour inside.
- Uniformly very thick lines: small features (eyes, fingers) fill in and become black blobs at print size.
- Open contours at hair tips and sleeve ends: invisible at a glance, found only by the flood-fill region count.
- Solid black hair or clothing in a colouring page: wastes colourable area; ask for "hair outlined only, left white".
- "Dynamic perspective" words without a named angle: the model picks a random tilt and floors stop matching between pages.
- Judging proportions on a cropped or seated figure by total height: use head-to-hand and head-to-torso ratios instead.
- Hands half-hidden or cropped at the frame edge are the commonest source of extra fingers; show fully or hide fully.
- Counting hair height as head height inflates H and makes a figure seem to have fewer heads than it has.
- Treating the px/percent thresholds here as fixed: they are starting values; recalibrate on the first 10 approved pages and update this file.
- The multi-character failures (duplicates, attribute leakage, role swaps) are a generator limit; rewriting anatomy words will not fix them.

## Sources
- https://www.clipstudio.net/how-to-draw/archives/163108 — line art guidance: outlines as "holding lines", thicker foreground/outer lines, thinner interior and background, thicker on shadow side and in crevices, quick confident strokes (it also allows building a line in several passes and breaking outlines on the lit side); no numeric widths — tutorial (not a tool) — checked 2026-11-29
- https://tips.clip-studio.com/en-us/articles/1481 — manga inking: thicker outline, thinner inner lines such as clothing wrinkles — tutorial — checked 2026-11-29
- https://cursa.app/en/page/digital-drawing-on-a-tablet-clean-line-art-techniques-line-weight-tapers-and-corners — three pre-chosen line weights (thin interior detail, medium for most contours and main forms, thick for overlaps/shadow side/foreground); gives no ratio or sizes — tutorial — checked 2026-11-29
- https://tips.clip-studio.com/en-us/articles/7059 — age differences: head-unit definition, rounder head and tighter feature spacing when young, larger irises, narrower shoulders, smaller hands/feet; gives no numeric head counts in text — tutorial — checked 2026-11-29
- https://en.wikipedia.org/wiki/Chibi_(style) — super-deformed head is a third to a half of total height; typical anime character about seven to eight heads; minimal detail — text CC BY-SA 4.0 — checked 2026-11-29
- https://www.justcolor.net/?p=9953 — a tutorial with lower head counts than ours: chibi 3, child 4, pre-teen 5, teen/young adult 6, adult 7 (reason our table is a house standard) — tutorial — checked 2026-11-29
- https://easydrawingguides.com/how-to-draw-anime-body-proportions/ — describes chibi/child/teen/adult bodies in words only; gives NO head-count numbers — tutorial — checked 2026-11-29
- https://drawabox.com/lesson/1 — intended source for confident-stroke / box / ellipse exercises; page returned HTTP 403, NOT verified; rungs 1-3 rest on general craft knowledge
- Head-count table, real-child head counts, landmark positions, leg percentages, shoulder ratios, face placement fractions, pt/px line widths, 3:2:1 ratio, QC thresholds and the practice ladder: general craft knowledge and our own recommendations (unverified against any source); calibrate on approved pages.
- Project context (multi-character weakness of the small CPU model, need for closed 1-bit line art, counting-based QC): our own pipeline experience.
