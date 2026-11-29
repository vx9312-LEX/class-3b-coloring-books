# Animals, Mascots and Creatures (non-human characters that stay the same on every page)
Tags: animals, mascot, creature, sidekick, pet, quadruped, cat, dog, rabbit, horse, bird, dove, wings, legs, tail, joints, hock, backward knee, digitigrade, fish, insect, chibi animal, dot eyes, anthropomorphism ladder, animal ears, kemonomimi, fur, feathers, scales, fantasy creature, dragon, squash and stretch, body language, holding animals, creature sheet, pose library, animal counts, extra legs, species drift, look-alike, originality, olive
Read this when: a page, cast or cover includes any non-human character (pet, bird, mascot, fantasy creature, animal-eared child) and you must design it, write its block and spec counts, draw it small without losing it, or judge one that came back with the wrong legs, wings, species or size.
Level: 3

## Rules (the short version)
1. Write every creature as a body plan with numbers (heads, eyes, ears, legs, wings, tails, hands = 0) and repeat them in its text block, the page spec and the gate review; a creature without counts cannot be judged. [tested: gate tool on a scratch review; no creature page drawn yet]
2. No scene with a creature before it has an approved sheet set (identity view, second view, one motion pose, one image each) and a frozen text block. OLIVE has a 14-word block without counts and no sheet, yet 8 pages of Books 1-2 need her. [tested for people in 09 rule 1; the OLIVE gap is a repo fact]
3. The joint that looks like a backward knee on a hind leg or a bird leg is the ankle: knee forward and high (near the belly, under the feathers), ankle back and off the ground, elbow back. [source]
4. Build a bird as posture line, egg body, small head circle, tail from a point inside the body; a wing is an arm that folds with its tip at the tail; a bird has 2 wings + 2 legs and nothing else. [source]
5. Pick one rung of the anthropomorphism ladder per creature (real, expressive, mascot blob, animal-eared child, humanoid) before designing, and keep it for the whole book. [source: practitioner level; knowledge]
6. Mascot recipe: one body shape + 2-3 marks the species really has + exactly ONE unique feature that changes the outline, on the head or upper body; skip the default kit (blush ovals, pale belly patch, hair tuft, back spikes, open grin). [source]
7. Run the 64 px silhouette test in the sheet pose only: the unique feature must be about 10% of the creature's height (6 px); feather counts do not show, and a pose change moves the blob as much as a new design. [tested: code-drawn doves, not model output]
8. Fix the creature's height in hero-head units on the cast height chart, say it relationally in every scene ("shorter than the girl's head") and accept +/-20% in QC. [knowledge]
9. Budget detail by printed size: main shapes are only 15-22% of a small creature's height and beak, crest or single feathers 4-10%; under 25 mm tall draw 2-4 shapes, from 40 mm allow 2-3 wing feathers, and only from 80 mm is every part colourable for ages 8-12. [tested: code-drawn dove through process.py]
10. Solid dot eyes must print 0.6-5.5 mm wide: smaller dots are erased as specks, 6 mm and more are hollowed into rings; a bird whose eye is 4-5% of its height loses it under about 14 mm tall. [tested: process.py on synthetic dots]
11. Show fur, feathers and scales by the outline only (3-5 tufts, scalloped edges, at most 3 feather rows, 2-3 scale patches); no interior texture strokes, no hatching. [tested for the texture ban in 07 and one Gemini dove; the counts are knowledge]
12. Give the creature its own positively worded style sentence (smooth head, feather-tip wings, bird legs, dot eyes): our style blocks describe children with spiky hair and big eyes. [knowledge; the people version is tested, 09 rule 9]
13. A named creature counts toward the model's character cap (child + bird = 2 named on klein); with 3 or more characters paste the creature as its own layer. [tested for people only]
14. A creature that touches nobody is pasted from an approved pose, not redrawn; pasted poses keep open regions and a separate eye down to about 18 mm tall. [tested: composite.py on a code-drawn dove]
15. Never name a mascot with a noun that is also drawn in the book (OLIVE and the olive tree); if the name is fixed, give it a phrase tag such as "the little dove Olive". [tested: validate_specs.py]
16. Count a mixed page as "Exactly two characters in the picture: one girl and one small bird. No other birds." [tested: the validator needs the literal "Exactly two"; untested on a model]
17. Show feelings through ears, tail, wings, crest and squash or stretch at constant volume; write the body cue in the prompt, not the feeling word. [source for the signals; knowledge for prompts]
18. A child holds an animal the safe way: open flat palm, forearm perch away from the face, lap, both arms under chest and hindquarters, basket; never by ears, tail, wings, legs or neck, never squeezed. [source]
19. Describe a fantasy creature by parts with counts and sizes, not by a species word that drags in a famous design (dragon, unicorn) and never by "cute" or "friendly" alone. [source; knowledge]
20. Run the mascot five-trait look-alike test on every creature sheet: fail at 3 of 5, and already at 2 when head silhouette and face layout both match one famous creature. [knowledge: house rule on top of 04 section 8]

## Details
What [tested] means here: our tools were run on scratch files on 2026-11-29 (synthetic dots, a code-drawn dove built from the rules below, scratch specs and reviews). No model has drawn a creature for us yet, except one small dove picture inside a book (b1 scene_06, Gemini). Model behaviour is [knowledge] or [source] until the test in section 8 runs.

### 1. Body plans, counts and joint directions
Human anatomy is in 01 section 4. The count row goes into the creature block and the spec.

| Plan | Count row | Build in this order | Facts to check |
|---|---|---|---|
| Cat, dog | head 1, ears 2, eyes 2, legs 4, tail 1 | three masses on one spine line: head, large ribcage, smaller pelvis; legs last | Front leg: elbow points back at the chest line, wrist bends forward. Hind leg: knee points forward at the belly, ankle points back and stays off the ground (a Z or lightning bolt). They walk on their toes. Real paws: 5 digits in front (one is a high dewclaw), 4 behind; draw 3-4 toe bumps, never 5 fingers |
| Rabbit | same; ears longer than wide; short round tail | egg body, head, ears | hind legs clearly longer than front legs; at rest the whole long hind foot lies on the ground; eyes on the sides of the head |
| Horse, pony | same + mane; 1 hoof per leg | deep chest, neck rising from it, long legs | the front "knee" is the wrist, the hind "backward knee" (hock) is the ankle and heel, the true knee sits close to the belly; it walks on one toe tip per leg |
| Bird | head 1, beak 1, eyes 2 (1 in side view), wings 2, legs 2, tail 1, arms 0, teeth 0 | posture line, egg body around it, head circle (smaller and less far forward than you think), eye-bill line with the eye on it, tail from a point inside the upper rear of the body, wing, legs | knee hidden in the feathers, the visible backward joint is the ankle; 4 toes: doves and most perching birds 3 forward + 1 back, ducks 3 webbed forward, parrots and woodpeckers 2 + 2 |
| Wing | 2, never more | folded: teardrop on the flank, round at the shoulder, point at the tail. Spread: arm line first (shoulder, elbow, wrist), feathers hang from it | long primaries on the hand (outer part), secondaries on the forearm; real birds: about 10 primaries, 12 tail feathers; draw 4-6 and 3-5. A wing bends only where an arm can |
| Fish | head 1, eyes 2 (1 in side view), tail fin 1, legs 0 | one spindle or teardrop body, fins last | 5 kinds of fins: tail, back and under-tail are single; side (pectoral) and belly (pelvic) fins come in pairs. A side view shows 4-5 fin shapes |
| Insect | body parts 3, legs 6, antennae 2, wings 0, 2 or 4 by design | three beads in a row | all legs and wings grow from the middle bead; butterflies and bees 4 wings, flies 2. A spider is not an insect: 2 body parts, 8 legs, no antennae |

- Memory aid: go on all fours on tiptoe. Your heel is the animal's "backward knee"; your wrist is the horse's front "knee". [knowledge]
- Identity view: side view for quadrupeds, birds and fish (every limb can be counted), front view for blobs and upright characters. A side view shows all four legs, the far pair shifted and partly hidden: never five. [knowledge]
- Two or more sources back each fact in the table (Sources). Exceptions: elbow direction (general anatomy), the cartoon counts (ours), insect leg attachment and the rabbit's resting foot (second source seen in a search summary only).
- Birds: a head drawn too big and too far forward is the classic error [source]. Our first code-drawn dove (head 37% of the height) read as a chick; at 30% it read as a small bird, still not clearly a dove [tested: code drawing]. Construction gives "a bird"; the species comes from its marks (section 4).

### 2. Chibi creatures and eyes
| Level | Head share | Eyes | Rung (section 3) |
|---|---|---|---|
| Natural | cat or dog head about 1/4 to 1/3 of body length; a dove has a small head on a large compact body [source] | small, placed as in nature (rabbit, bird, fish: on the sides) | 1 |
| Expressive | head about 1/3 of total length or height | large dots or beans; an outlined iris only when the eye prints 6 mm tall or more | 2 |
| Sitting chibi animal | 2-2.5 heads tall | dots, or the book's simple anime eye | 2-3 |
| Mascot blob | 1-2 heads, head and body one mass (06 card F) | solid dots, wide apart and low | 3 |

- Cute = the baby schema: bigger head, bigger and lower eyes, rounder forehead, smaller nose and mouth, shorter and thicker limbs. [source]
- Enlarge only a part the species has, and keep its best-known mark first: in a published 20-sheet test a pangolin given giant ears read as a mouse. [source]
- Dot-eye face in numbers: two solid dots about 5 dot-widths apart, a small mouth centred between them and a little lower; a mood change swaps only eyes and mouth [source: the shared face of an MIT kawaii component library with 7 moods]. Aim for 1-3 mm dots in print; hard limits in rule 10.
- One eye type per creature for the whole book, different from the children's eyes (02 eye table). No lashes, brows or iris on an animal unless its sheet shows them. [knowledge]

### 3. The anthropomorphism ladder (pick the rung first)
| Rung | What it is | Counts and hands | Eyes | 06 families | Ages (06 section 4) | Main risk |
|---|---|---|---|---|---|---|
| 1 Real animal | natural proportions and behaviour, never clothed | species plan; paws, hooves or wings | small, placed as in nature | A, B, D, H as pets and background animals | 6-10 and up | leg counts, fur detail too fine to colour |
| 2 Expressive animal (OLIVE) | species plan kept, bigger head, readable face, acts like the animal, at most one accessory | species plan; no hands | large dots or beans | B sidekick, G, E | 3-10 | species marks lost when simplified |
| 3 Mascot blob | one-shape body, nub limbs, 2-3 species marks | a declared mascot plan (for example 2 nub arms, 2 feet, 2 ears, 1 tail) | solid dots | F, E, I | 3-5; bonus pages for 6-10 | look-alikes, default kit, duplicates |
| 4 Animal-eared child | a child from the cast with ears and tail as a costume | human plan + 2 ears + 1 tail, never four ears | the cast's anime eyes | E, G, B, C | 3-10 as a costume | hair identity hidden by a hood (21); leaks to other children |
| 5 Humanoid animal | animal head on an upright, clothed body with hands | human plan + tail; declare the hand rule | anime or large dots | B, D, G | 6-10 and up | hands, head drifting between species |

- One rung per creature, chosen before designing; a real dog beside a talking dog reads as two different worlds. A published design method lists five similar levels and makes the same rule; it also limits "left-over" animal features on a human to one, since three or more look stitched together. [source: practitioner level]
- Rung 4 is a costume in our books: clip-on ears or a hood pushed back so the hair silhouette stays visible, with its own outfit sheet (21 rule 1). On tag-trained models ear and tail tags pull toward fan art for adults (06 section 6): describe the costume in sentences. [knowledge]
- Rung 5: write the hand rule in the spec (five digits, or mitten hands that are not counted), because the gate counts 5 digits on every clearly visible hand (17 section 3). [knowledge]
- The grey test: remove all colour and ask a stranger which animal it is. A coloring page is that test by nature, so the species must read from shape alone. [source]

### 4. Mascot design: recipe, feelings, size, holding
Recipe [source for steps 2-4, knowledge for the rest]:
1. One dominant shape from 04 section 1 (circle for a friend), its proportions written as numbers: "one round mass for head and body, nine tenths as wide as it is tall, no neck".
2. Two or three species marks, the best-known first. Dove: small round head, short slim beak, long folded wings, fan tail. Rabbit: long ears, round tail, big hind feet. Cat: triangle ears, whiskers, long tail.
3. Exactly one unique feature that changes the outline and survives every pose: something on the head or upper body (crest, bent ear, scarf). A surface pattern is not a signature.
4. Leave out the default kit: models add those parts by themselves and the full stack makes every mascot look the same. One part alone (dot eyes) is fine.
5. Silhouette test in the sheet pose (04 section 2). Its code ran unchanged on single-figure creature images [tested: first run]. A 9% crest showed as 6 px and gave IoU 0.71 against the plain bird, 3 against 5 tail feathers 0.93, folded against spread wings 0.69: compare like poses only.
6. Fix the size in hero-head units and add the creature to the cast line-up (04 section 6).
7. Write the block: name tag, shape, marks, unique feature, counts. No "cute", no "friendly": a model cannot draw an opinion.

OLIVE check: her crest is close to a default-kit part (the head tuft) and shares its feature type with the children's hair tufts (04 rule 3); an olive sprig in her beak would share a type with AIKO's olive-leaf clip. Keep the crest one single curled feather, keep sprigs off pages with AIKO, and let the section 8 test decide. [knowledge]

Feelings without a human face:

| Feeling | Ears | Tail | Wings (bird) | Whole body |
|---|---|---|---|---|
| Friendly, happy | up or softly forward | up; 2-3 short arc lines for a wag | half open, tips up | stretched up, chest open |
| Curious | forward, one tilted | level | folded | head tilted, leaning in |
| Sad, tired | drooping sideways | low, hanging | drooping, tips down | squashed low, head down |
| Scared | flat back on the head | tucked under; a cat's is puffed | pulled tight | squashed small, leaning away |
| Startled | straight up | straight up | flicked open | stretched tall, 3-5 zigzag tufts, crest raised |
| Sleepy, content | relaxed | curled round the body | folded | a round ball, eyes as closed arcs |
- Cat and dog rows follow documented signals: upright tail positive, tucked tail fear, ears flat back fear or defence, play bow an invitation; cockatoos raise the crest to signal and to look bigger [source]. Bird wing poses are cartoon convention. [knowledge]
- Squash and stretch keep the volume: 80% height with 125% width, or 120% height with 83% width; eyes keep their size [source for the volume rule, knowledge for the numbers]. In a prompt write "crouched low and wide like a flattened ball" or "stretched tall on tiptoe".
- Emotion marks (02 rule 9) work on creatures too; at most one or two.

Size chart (H6 scale checks) [source for animal sizes; child measures are approximate knowledge]:

| Creature | Real size | Next to a child of about 8 |
|---|---|---|
| Dove or pigeon (a white release dove is a small white domestic pigeon) | 30-35 cm long, wingspan 62-68 cm, about twice the length | as long as the child's forearm with hand; standing height near one child head |
| Cat | 46 cm head and body, 23-25 cm tall, tail 30 cm | back below the child's knee; sitting, the head reaches the knee |
| OLIVE (proposal, freeze after the sheet) | storybook small | stands 0.7 child head tall, wings folded; spread wingspan about 2 heads |
- On a full-figure page (child about 150 mm, head about 30 mm) OLIVE is about 21 mm tall: the 2-4 shape tier of section 5. On a wide page she drops under 14 mm and loses her eye: stage her nearer, or draw her as a code mark. [tested sizes; staging is knowledge]

Holding and carrying (hand types from 03 section 2):

| Size | Safe and easy to draw | Hand type | Never show |
|---|---|---|---|
| Pocket (bird, mouse) | standing on an open flat palm; perched on a finger or forearm held away from the face; in a hood, pocket or basket | open palm, or hands hidden | a fist round the body, squeezing, holding by wing, leg or tail, the bird at the face |
| Lap (cat, rabbit, puppy) | in the lap; against the chest with one forearm under the chest and one under the hindquarters, all four feet against the child | grip on a large object, hands mostly hidden | lifting by ears, scruff, tail or front legs; on its back; body dangling |
| Walking (dog, lamb) | walking beside; a flat hand resting on the back; food offered on a flat palm | open palm | hugging the neck of a strange dog face to face, pulling tail or ears, disturbing an eating or sleeping animal |
| Ride-on (pony, big gentle creature) | sitting on the back, both fists on a mane tuft or collar, the animal standing or walking | closed fists | standing on its back, wild jumps shown as fun (17 H12) |
- Sources: rabbit handling (support back and rear, never the ears, never on its back, adults lift), bird handling (squeezing injures; children supervised; no shoulder perch for parrots), children's hospital advice (birds not close to the face; ask the owner before patting a dog). The storybook "bird on the shoulder" breaks real advice; in our realistic school stories use palm, forearm or windowsill. [source]

### 5. Fur, feathers and scales in pure line art
| Surface | Draw | Count | Not |
|---|---|---|---|
| Short fur | smooth outline | 0 marks | strokes inside the body |
| Long or fluffy fur | 3-point zigzag tufts that break the outline at cheeks, chest, haunch, tail tip, crown | 3-5 sites; each tuft at least 3 mm wide at its base | zigzag along the whole outline, "fluffy" or "furry" in the prompt |
| Feathers, small bird | wing one closed teardrop, tail one shape with a scalloped end | 0-2 open comma strokes | separate feathers under 40 mm |
| Feathers, large bird | rows that grow toward the tip: small round coverts, medium secondaries, long pointed primaries | at most 3 rows, 12-16 shapes a wing; three rows read as a full wing, one or two also work [source] | feathers that curl like hair, long and short mixed without order [source] |
| Scales, shell | 2-3 patches of 3-6 scallops (shoulder, hip, tail), or one row of 4-7 belly plates; shell of 5-7 plates | 12-20 shapes | scales all over: an 80 mm creature would get about 100 cells |
| Spots, stripes | closed shapes, stripes 4 mm or wider (07) | 5-7 | tiny dots, filled black spots |
| Whiskers, toes | open strokes | 2-3 a side | closed slivers |
- A scalloped trailing edge is the cheapest feather cue: the only bird we own, Gemini's small flying dove in b1 scene_06, was drawn that way with 2 wings, a fan tail, a dot eye and no hatching [tested: one image]. Its olive leaves print about 1.5 mm wide, too small to colour.
- Dark animals (black cat, crow): "drawn as an outline, white inside" (09 rule 12). [tested for dark objects]
- Smallest scale or feather: the band minimum (07 section 1) plus one line width; for ages 8-12 a pitch of about 4.3 mm, for 6-8 about 7.2 mm. [knowledge: arithmetic]

Detail budget, measured on the code-drawn dove (3 wing feathers, 3 tail feathers, crest, beak; 0.8 mm line; width = widest pen tip that fits) [tested]:

| Printed height | Regions 3.5 mm or wider (ages 8-12) | 6 mm or wider (ages 6-8) | Draw |
|---|---|---|---|
| under 14 mm | 0 | 0 | 2-3 plain strokes or a code mark; no eye |
| 15-25 mm | 1-3 of 10-11 | 0 | body + head one shape, wing one shape, tail one shape |
| 25-40 mm | 3-7 | 0-3 | the same; beak and crest stay tiny and uncoloured |
| 40-80 mm | 7-10 | 3-8 | 2-3 wing feathers, 3 tail feathers |
| 80 mm and up | all (at 120 mm all are 6 mm wide) | 8 to all | feather rows |
- Rule of thumb: main shapes need a height of 7 x the band minimum (25 mm for 8-12, 40 mm for 6-8, 70 mm for 4-6), every part 22 x. A creature for ages 4-6 is therefore the page's main subject or it is not there.
- Overlapping feather shapes left slivers 0.2-0.9 mm wide at most sizes: draw feathers side by side with shared borders. [tested]
```python
import cv2, numpy as np
def region_widths_mm(black, dpi):                 # black: bool crop of the cleaned page around the creature
    n, lab, st, _ = cv2.connectedComponentsWithStats((~black).astype(np.uint8), 4)
    out = []
    for i in range(1, n):
        x, y, w, h, _ = st[i]
        if x == 0 or y == 0 or x + w == black.shape[1] or y + h == black.shape[0]: continue   # page background
        m = cv2.copyMakeBorder((lab[y:y+h, x:x+w] == i).astype(np.uint8), 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=0)
        out.append(2 * cv2.distanceTransform(m, cv2.DIST_L2, 5).max() / dpi * 25.4)
    return sorted(out)                            # compare with the band minimum in 07 section 1
```

### 6. Friendly fantasy creatures
- Formula: ONE base plan from section 1 + one or two borrowed parts (wings, horns, fins, antennae) + one whimsical feature (leaf ears, cloud mane, star-tipped tail). More than three ingredients looks stitched together. [knowledge]
- Declare the limb logic as counts: bird-style "two legs and two wings", or the classic winged quadruped "four legs and two wings, six limbs". Wings grow from the back just behind the shoulders, never from the hips; a bat wing is a hand with 3-4 long fingers and skin between them [source]. Tiny wings, a third of the body or less, read as a baby.
- Child-safe shape language on top of 04 section 1: about 70% round forms; head a third of the height or more; big round pupils, no slits; closed smile or small open mouth, no rows of teeth, at most 1-2 small rounded fangs; claws as round nubs; horns short and round-tipped; 5-7 soft scallops on the back, not spikes. A big creature sits or lies so its eyes are level with the child's and it never looms (17 H12). [knowledge]
- Size tiers: pocket (0.5 head), lap (1-1.5 heads), pony (ride-on), gentle giant (twice the child, always seated). [knowledge]
- Prompt by parts, because species words carry strong habits (fire, spikes, famous designs): "a round pear-shaped creature as tall as the girl's knee, a short blunt snout, two small round-tipped horns, two tiny bat-like wings with three round finger ribs each, four short legs, one thick tail ending in a leaf shape".

### 7. Keeping a creature the same on every page
Sheet set = pose library. One creature per image (04 section 6, 11 template T1); draw S1 first, approve it, then pass it as the reference for S2 and S3:

| Sheet | View | Serves OLIVE's pages |
|---|---|---|
| S1 identity | side view, standing, wings folded | on the art table (b1 18), in the nest with a nest layer over her lower body (b1 19), on the hoop rim (b2 27) |
| S2 second view | front or three-quarter, head and chest clear | peeking out of the birdhouse (b1 30) |
| S3 motion | flying or landing, wings spread, legs tucked | landing on the windowsill (b1 17), above the picnic (b1 27), above the teams (b2 30) |

OLIVE touches a person on one page only (b1 21, seeds on Nana's hand); 5 of her 8 pages already hold 6-8 characters, far over any single-pass cap. [repo fact]

Fixed block, draft v2 (39 words, absolute words only; pose and size belong to the scene sentence). Rewrite it to match the approved sheet, then freeze it (04 rule 7):
```
OLIVE, one small round dove: egg-shaped body, small round head with one feather crest lying back, short slim beak,
two solid dot eyes, two wings ending in feather tips, short fan tail, two thin legs. White with outlines only.
```
Spec and gate, no code change needed (excerpt of the b1 scene 21 spec) [tested: validate_specs.py and scene_gate.py on scratch files]:
```json
"named": [{"id": "NANA", "ref": "NANA", "where": "left, kneeling at the windowsill", "action": "holds out one open flat hand with seeds", "emotion": "gentle closed smile", "props": ["seeds"]},
          {"id": "OLIVE", "ref": "OLIVE", "where": "centre, standing on Nana's open palm", "action": "bends forward and pecks at the seeds", "emotion": "calm", "props": []}],
"people_total": {"min": 2, "max": 2},
"props": {"dove": 1, "dove_wings": 2, "dove_legs": 2, "dove_tail": 1, "dove_beak": 1},
"reality": ["the dove is shorter than Nana's head and stands on her open hand", "a bird has two wings and two legs and no hands", "the palm stays flat and open"]
```
- `people_total` means characters: people + named creatures (the validator adds named + extras). The reviewer counts the same way, or the gate reports "1 people, spec needs at least 2". Unnamed animals go in `props` only (`"sparrow": 3`).
- The gate then reports each error by name: "OLIVE appears 2 times", "dove_wings: 3 drawn, spec says 2". Put "OLIVE: hands at the wing tips" in `limb_errors` and "crest feather on NANA's hairband" in `signature_misuse`.
- Tag in `scenes_v2.json`: `"OLIVE": "the little dove Olive, one small round bird with one crest feather"`. With the bare name, a prompt about the olive tree (b1 26) fails with "prompt names OLIVE, who is not in this picture".
- Rows to add to the count table (17 section 3) when a creature is on the page: each named creature exactly once; unnamed animals per species as in the spec; legs, wings, tails, heads, beaks as in the body plan; human parts on an animal 0; animal parts on a person 0 (except a rung 4 costume); creature height within +/-20% of the chart.
- Real-life checks to add to `human_reality`: A1 counts match the plan; A2 joints bend the right way; A3 contact and support are real (feet grip, carried animal supported at both ends); A4 scale; A5 behaviour is true to the species and kind; A6 the feeling reads from ears, tail, wings or posture.

Routing:

| Situation | Route | Why |
|---|---|---|
| The creature touches a person | draw child + creature as one unit: 2 named, 2 references | contact cannot be pasted (12 section 9) |
| No contact, 18 mm or taller on the page | paste the approved pose: `composite.py N --pick olive=<pose file stem>` (the PNG lies in the book's `pages/raw`), `h` = height as a page fraction | identical every time, costs no character slot. Pasted at 18-22 mm the test dove kept open regions and a separate eye; at 13 mm the eye merged and the feet fused [tested: code-drawn dove] |
| No contact, under 18 mm | code-drawn mini version (15 rule 3) or 2-3 strokes | exact and free; style match with model pages is untested |
| 3 or more named characters + creature | always composite | cap (04 rule 9) |
| Hosted model | everything in one image, the creature as its own labelled reference (10 section 2 pattern) | Google's limits name "object" and "character" images; which one an animal is, is not stated [source] |
- Generate a paste pose with the small-size design (wing one shape, tail one shape): feathers drawn large only become regions too small to colour when the pose is shrunk. [tested]

### 8. Model behaviour: failures, fixes and the planned klein test
| What you see (16 code) | Likely cause | Fix |
|---|---|---|
| Extra, missing or fused legs or wings (ANAT) | small creature, overlapping limbs, plural words | side view with legs apart; counts in the block; larger in frame; erase a fifth leg in code (13 rule 12) or crop-and-edit (13 rule 11) |
| Species drift: dove turns chick, duck or plain "bird" (OFFMODEL) | marks lost in simplifying; head too big; a part enlarged that the species lacks | name 2-3 species marks first; blind reader answers "which animal?". A published test logged 5 design slips in 20 first-try sheets, among them a frog reading as a chameleon and an owl as a generic owl [source] |
| Human parts on the animal: hands at wing tips, hair, lashes, teeth, shoes (LEAK) | child style block; rung never stated; the figure tail in `tools/spec_v2.py` says "top of the hair to the shoes" | creature style sentence (section 10); "a real bird: wings, no hands"; a creature tail for creature layers |
| Animal parts on a child, or a hybrid (LEAK) | leakage between two named subjects [tested for people: b2 scene_10]; shared feature types | unique feature types across species too; opposite sides of the page; composite |
| Two mascots or a flock (DUP, EXTRA) | plural nouns, sky invites a flock; exact counts get worse with every higher number [source] | "exactly one bird in the whole picture, the rest of the sky is empty"; a named slot; paste |
| Creature fused with a hand, hair or prop | contact at tiny size | larger creature, closer shot, the almost-touching frame (03 section 6) |
| Scale drift (PROP) | no relational anchor | "shorter than her head" in the scene sentence; composite sets `h` exactly |
| Unique feature missing in one view (OFFMODEL) | feature under 10% of the height or surface-only; the published test lost a prop in the front view [source] | enlarge it; repeat it in every view prompt; "the crest stays as long as the beak" (models shrink enlarged parts back [source]) |
| Eye gone, ring eye or blot (FILL) | printed size outside 0.6-5.5 mm; style block says "no black-filled areas" | size the creature; "two small solid dot eyes" |
| Texture, grey, hundreds of tiny regions (GRAY) | "fluffy", "feathery", "realistic" | shape words: "smooth rounded outline, three large feather shapes" |

All rows are [knowledge] for our models except where marked; counting by eye stays the check. Photo-trained animal pose estimators fit a fixed skeleton and cannot report a fifth leg; the one we read needs an AGPL detector (16 rule 17).

Planned test E-OLIVE (not run; needs runner time and the owner's go):
- Step 1: sheet S1, klein 4B text-to-image, two seeds, prompt P2 below. Step 2, after S1 is approved: b1 scene 21 restaged as NANA + OLIVE only, references NANA crop + S1, two seeds, the spec above. Cost: 2 + 2 runner jobs of 35-60 min each.
- Judged by the gate: (a) exactly one girl and one bird; (b) 2 wings, 2 legs, no hands, palm open with 5 digits; (c) the crest stays on the bird, no feather on Nana, no spiky hair on the bird; (d) bird height 0.56-0.84 of Nana's head; (e) dot eyes solid after cleaning; (f) no uninvited olive branch.
- Then one A/B on the same seed: with and without the creature style sentence P1. Promote or strike rules 12, 13 and 16 from the result and log the lesson cards.

### 9. Originality for mascots (extends 04 section 8; not legal advice)
Five mascot traits: T1 species + body blob; T2 head silhouette (ears, horn, crest); T3 face layout (eye type and spacing, mouth, nose, cheek marks); T4 tail, wings, feet; T5 colour scheme, markings, accessory (judge colour for the cover even when the pages are black and white).
- Fail at 3 of 5 against one famous creature; fail at 2 when they are T2 + T3. Fix by changing at least two traits, T2 and T3 first. A mascot has few traits, so each one weighs more. [knowledge]
- Check the name too: not a famous creature's name for the same species. Mascots are often trademarks as well as drawings. [knowledge, unverified]
- High-risk combinations, described without names: a small yellow rodent with long dark-tipped ears, round cheek marks and a zigzag tail; a round blue earless cat robot with a belly pocket and a bell; a white cat face without a mouth and a bow on one ear; a big grey egg-shaped forest spirit with pointed ears, a wide grin and arrow marks on its belly; a white dog with long black ears on a doghouse roof and a tiny yellow bird; ball-shaped limbless birds with heavy angry brows; a round pink ball with stubby arms and big oval feet; a white rabbit with two dot eyes and an X mouth; a blue spiky runner in red shoes and white gloves; a pastel pony with a picture mark on its hip; any head made of one big circle with two round ears on top.
- Doves: the dove with an olive leaf is ancient common heritage (the flood story, early Christian art) [source]. Protected are specific drawings: logo birds of brands and the famous line-drawn peace doves of 20th-century artists [knowledge]. Never trace a published dove; build ours from section 1 and keep the round body, crest and dot eye.
- A general prompt without a design drifts to the average mascot [source]: the default kit is the look-alike zone. Keep the design log of 04 section 8 for every creature.

### 10. Prompt blocks (name-free, positive wording; character blocks word for word)
```
P1 creature style sentence (after the book style block, only on pages with the creature):
The bird is drawn with the same bold outline as the children but more simply: one smooth rounded outline and a few
large feather shapes on the wing and tail. Its head is smooth and round, its wings end in feather tips, its legs are
thin bird legs, and its eyes are two small solid dots.

P2 sheet S1 (text-to-image):
One single small dove standing alone, seen exactly from the side, facing right, wings folded, the whole body from
crest to toes inside the frame. <CREATURE BLOCK> Plain empty white background, nothing else in the picture.
<BOOK STYLE BLOCK> <P1>

P3 sheet S3 (reference edit from S1):
Reference image 1 is the design sheet of the little dove Olive. Draw the same bird again exactly as designed there
(same body, crest feather, beak, eyes and tail), now flying, seen from the side: both wings spread wide above her back,
legs tucked under the body, tail fanned. One bird only, alone on a plain white background.

P4 scene sentences:
contact      On her open flat palm stands the little dove Olive from image 2: one small round bird, shorter than the
             girl's head, wings folded, bending forward to peck at the seeds.
no contact   In the top left corner of the sky flies one small dove with both wings spread; it is the only bird in the
             picture and the rest of the sky is empty.
count        Exactly two characters in the picture: one girl and one small bird. Nobody else and no other birds.

P5 pet in a scene:
A small cat sits beside her left foot, seen from the side: two straight front legs, two folded hind legs, one long
tail curled round its paws, two triangle ears, three whisker strokes on each cheek; its head reaches her knee.
```
Hosted model with labelled images: the pattern in 10 section 2 already shows a bird as its own reference.

### 11. QC table for a page with a creature (fill the gate review from it)
| Check | How | Pass |
|---|---|---|
| Named creature count | count by eye, signature feature by feature | exactly 1 each |
| Body-plan counts | legs, wings, tail, head, beak, ears against the count row | equal; zero human parts |
| Species | blind reader names the animal from the image alone | the right species, not just "a bird" |
| Unique feature | present, on the creature only, about 10% of its height | yes; `signature_misuse` empty |
| Scale | creature height / hero head height | chart value +/-20% |
| Joints, contact, safety | A2, A3, A5 of section 7 and the holding table | no fail |
| Eyes | printed diameter of the dots | 0.6-5.5 mm, solid, separate from the outline |
| Colourable regions | `region_widths_mm` on a crop, or by eye | main shapes at or above the band minimum (07) |
| Line art | `scripts/lineart.py check` | no grey; solid black within the limit |
| Originality | five-trait test, once per sheet | under the fail line |

### 12. Practice ladder (CURRICULUM Level 3, after the human character task)
| Rung | Task | Pass |
|---|---|---|
| 1 One creature, three sheets | write the block; draw S1, S2, S3 as single-creature images | counts right in all three; a blind reader names the species three times; unique feature in all three; line-art check clean |
| 2 Same creature, three feelings and three sizes | happy, sad, startled through ears, tail, wings and squash or stretch; then one pose placed 80, 40 and 20 mm tall with the detail budget | a stranger names each feeling; counts and feature unchanged; at each size the eye survives and the main shapes meet the band minimum |
| 3 Child + creature | one page with contact (creature on an open palm) and one with a pasted creature | gate PASS on both: counts, scale within 20%, no leak in either direction, no second creature |

Mastery check: every rung passes twice in a row with lesson cards logged, and at least one [knowledge] rule of this file is promoted to [tested] or struck out because of the result.

## Pitfalls
- Trusting the species word: "dove" brings the classic flying emblem, "dragon" brings fire and spikes. Describe parts and counts.
- Counting a creature as a prop only: then nothing checks that it appears once, or that it is the same creature as on the last page.
- Counting people without the creature when `people_total` includes it: the gate reports a missing person.
- A style block written for children applied to an animal: big anime eyes, hair, even shoes ("hair to the shoes" is appended to every figure layer).
- Feature counts as identity (three tail feathers, five spots): invisible in the silhouette and treated as approximate by models (09 rule 18).
- Comparing silhouettes across poses: a spread wing changes the blob more than a different bird does.
- A tiny far-away mascot: under 14 mm the dot eye is erased by the speck filter; under 18 mm a pasted eye merges with the outline.
- Whole-body fur, feather or scale texture: hundreds of regions too small to colour, grey after thresholding.
- Four ears on an animal-eared child, or a hood that hides the hair silhouette (21).
- The bird on the shoulder or at the face, an animal lifted by ears or scruff: charming in old cartoons, wrong in real life, and the gate measures real life.
- A mascot name that is also a noun in the story: validator false alarms, and possibly the object itself in the picture (untested).
- Mixing ladder rungs in one book without a story reason.
- Reading this file's [tested] marks as model results: they come from synthetic dots, a code-drawn dove and scratch specs. Re-test on the first real creature sheet.

## Sources
- This repo, read 2026-11-29: `story/characters.md`, `story/story.json`, `book2/story/story.json`, `book2/story/scenes_v2.json` (OLIVE's 14-word block, no sheet, no tag, her 8 pages), `pages/raw/scene_06.png` (the Gemini dove), `tools/spec_v2.py` (figure and empty-scene tails, default style block), `tools/validate_specs.py`, `tools/process.py`, `tools/composite.py`, `scripts/scene_gate.py`.
- Own scratch tests, 2026-11-29, files not kept in the repo: dots of 0.3-8 mm through `process.binarize` + `hollow_big_fills` at 300 and 600 DPI; a code-drawn dove at 12-120 mm tall through the same step with every enclosed region measured; the silhouette code of 04 section 2 on five dove variants; `composite.compose` pasting the dove at 13-100 mm; `validate_specs.py` and `scene_gate.py judge` on scratch specs and reviews for b1 scenes 21 and 26. OpenCV (Apache-2.0), NumPy (BSD-3-Clause), Pillow (MIT-CMU).
- https://en.wikipedia.org/wiki/Digitigrade , https://en.wikipedia.org/wiki/Hock_(anatomy) , https://en.wikipedia.org/wiki/Equine_anatomy — walking on toes; the hock is the counterpart of the human ankle (horses, cats, dogs); horse knee = wrist, true knee near the belly, one toe per leg — text CC BY-SA 4.0 — checked 2026-11-29
- https://line-of-action.com/digitrade-animals-dont-have-backward-knees , https://www.line-of-action.com/article/animal-leg-anatomy-cheat-sheet — for artists: the "backward knee" is the ankle; a bird's upper leg is hidden in the body — tutorial — checked 2026-11-29
- https://tips.clip-studio.com/en-us/articles/2301 — quadrupeds: head, ribcage, pelvis; front leg = arm; the heel does not touch the ground; hind leg as a lightning bolt — tutorial — checked 2026-11-29
- https://en.wikipedia.org/wiki/Cat_anatomy , https://en.wikipedia.org/wiki/Dewclaw , https://en.wikipedia.org/wiki/Dactyly — cats and dogs: 5 digits in front with a dewclaw, 4 behind; three toes forward and one back is the commonest bird foot (the list includes the pigeon order); parrots and woodpeckers 2 + 2 — checked 2026-11-29
- https://en.wikipedia.org/wiki/Rabbit — toes, long hind legs, flat foot at rest, eyes on the sides; a 2022 PeerJ gait study (https://peerj.com/articles/13611) agrees, seen in a search summary only — checked 2026-11-29
- https://en.wikipedia.org/wiki/Bird_anatomy , https://en.wikipedia.org/wiki/Bird_feet_and_legs , https://en.wikipedia.org/wiki/Flight_feather , https://www.fws.gov/lab/featheratlas/id-position.html — wing bones, hidden knee and visible ankle, four toes, web types; primaries on the hand, secondaries on the forearm; most groups have 10 primaries and 12 tail feathers — checked 2026-11-29
- https://en.wikipedia.org/wiki/Columbidae , https://en.wikipedia.org/wiki/Rock_dove , https://en.wikipedia.org/wiki/Release_dove , https://en.wikipedia.org/wiki/Crest_(feathers) — dove build (small head, compact body, short slim bill, some species crested), sizes, release doves are small white domestic pigeons, crests raised as a signal — checked 2026-11-29
- https://northinlet.sc.edu/wp-content/uploads/2022/04/cnps_drawing-birds.pdf — bird drawing handout: posture line, egg body, smaller head circle, head easily too big and too far forward, eye on the bill line, tail from inside the body, feather groups — text extracted from the PDF — checked 2026-11-29
- https://tips.clip-studio.com/en-us/articles/7949 , https://tips.clip-studio.com/en-us/articles/7919 , https://clipstudio.net/how-to-draw/archives/167323 — wings: outer primaries and inner secondaries, tip shapes, mistakes (feathers like hair, sizes without order), three feather rows are enough, a wing moves like an arm, bat wing = long-fingered hand — tutorials — checked 2026-11-29
- https://en.wikipedia.org/wiki/Fish_fin , https://manoa.hawaii.edu/exploringourfluidearth/biological/fish/structure-and-function-fish — paired and single fins, body shapes — checked 2026-11-29
- https://en.wikipedia.org/wiki/Insect , https://sphis.unl.edu/basic-insect-morphology/ — three body parts, six legs and the wings on the thorax, antennae; spiders two parts and eight legs (the second page confirms the three parts only) — checked 2026-11-29
- https://en.wikipedia.org/wiki/Cuteness , https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation , https://en.wikipedia.org/wiki/Cat_communication , https://en.wikipedia.org/wiki/Dog_communication — baby schema features; squash and stretch with constant volume; ear and tail signals — checked 2026-11-29
- https://www.rspca.org.uk/adviceandwelfare/pets/rabbits/company/handling , https://bestfriends.org/resources/bird-handling-techniques , https://www.schn.health.nsw.gov.au/kids-health-hub/safety-and-injury-prevention/home/pets — safe handling of rabbits and birds, children near dogs, cats and birds — checked 2026-11-29
- https://github.com/apimodels/animal-character-sheets — animal design-sheet recipe for a paid hosted model: shape as proportions, one enlarged feature the species has, species marks, outline-changing signature, default-kit exclusion, the note that image models shrink an enlarged feature back to normal, first-try results on 20 animals (9 clean, 6 text errors, 5 design slips) — MIT code (a CC BY 4.0 file also ships, scope not read); ideas only, nothing run — checked 2026-11-29
- https://github.com/CatsMansion/anthropomorphic-character-design — agent skill: five anthropomorphism levels chosen first, one left-over animal feature, grey test; it grades its own rules as practitioner consensus without academic sources — MIT — checked 2026-11-29
- https://github.com/elizabetdev/react-kawaii — shared kawaii face (dot eyes, 7 moods by swapping eyes and mouth); the face numbers are read from its source — MIT — checked 2026-11-29
- https://github.com/JunkyByte/easy_ViTPose — human and animal pose estimation with fixed skeletons; detection through Ultralytics YOLOv8 — Apache-2.0 code, AGPL-3.0 dependency: not for our pipeline — checked 2026-11-29
- https://medibangpaint.com/en/use/2022/08/how-to-draw-cute-mascot-characters , https://design.tutsplus.com/articles/how-to-draw-animals-quickly-render-fur--vector-17833 — mascots from one base shape plus small shapes, simpler is better; fur as clumps and tufts, blank areas, not single hairs — tutorials — checked 2026-11-29
- https://arxiv.org/abs/2406.14774 , https://arxiv.org/abs/2512.02161 — image models are reliable only for small exact counts; a 27-failure-mode benchmark of generated images — abstracts only — checked 2026-11-29
- https://en.wikipedia.org/wiki/Doves_as_symbols , https://en.wikipedia.org/wiki/Kemonomimi — age of the dove and olive symbol; animal ears on otherwise human characters — checked 2026-11-29
- https://docs.bfl.ai/guides/prompting_guide_flux2 , https://aistudio.google.com/docs/image-generation — animals appear only as example subjects, each reference needs a stated role; "object" and "character" reference limits without a definition for animals — FLUX.2 klein 4B Apache-2.0, Gemini under service terms (10) — checked 2026-11-29
- Unverified: every model-behaviour row in section 8 on klein or Gemini; child body measures; head-share numbers in section 2; squash and stretch percentages; the 2-of-5 rule; trademark remarks; style match of a code-drawn mini mascot; whether a pose generated small keeps its line weight.
