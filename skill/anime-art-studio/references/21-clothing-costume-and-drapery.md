# Clothing, Costume and Drapery (what characters wear and how to keep it right)
Tags: clothing, clothes, costume, outfit, outfit sheet, outfit id, drapery, folds, pipe fold, zigzag fold, spiral fold, half-lock, diaper fold, drop fold, inert fold, fabric weight, wind, school uniform, sailor collar, gym clothes, jersey, sportswear, team uniform, emblem, stripes, plaid, pattern, pleats, shoes, laces, socks, bags, hats, traditional wear, festival, robe, headscarf, fantasy costume, clothing line, reference edit, continuity, modesty, safety, leaked garment, outfit qc, a/b test, practice task
Read this when: a character needs clothes (new design, new outfit, team kit, festival or fantasy costume), a page came back in the wrong outfit or with a leaked garment, black shoes, a letter-like emblem or scribbly folds, or you are filling the `outfit` part of a page spec.
Level: 3

## Rules (the short version)
1. Give every outfit its own approved reference sheet per character and pass that sheet for the page, because the reference decides the clothes: with no garment words at all the sheet outfit came back complete on 6 of 6 figures, and one outfit sentence against uniform sheets changed 0 of 13 characters. [tested]
2. Keep garment words in ONE place (the outfit block chosen by the spec's `outfit` id) and give each garment ONE name; the fixed character block and the identity tag describe head and body only (no shirt, tie or cardigan). [knowledge; the contradictions it removes are tested]
3. Run the modesty and safety checklist (section 5) on every sheet and page, as a hard gate: loose covering everyday clothes, knee-length shorts and skirts, no low camera on a skirt, wind moves a skirt sideways, helmets and pads on wheels, wrap robes closed left over right. [knowledge]
4. Make a new-outfit sheet from the approved HEAD, not from the whole old sheet: with a full-body seed the model redrew only the top on 3 of 5 sheets and nothing on 2, and copied face, legs, socks and sleeve length from the seed; name every region to replace (top, bottoms, socks, shoes) and what stays. [tested for the full-body seed; the head-only seed and the replace wording are not seen yet]
5. Before judging any outfit result read the `refs` list in the run's JSON: `tools/refs.py` falls back from `KOTA_J` to `KOTA` when the outfit sheet file is missing, and the run goes on with only a log note. [tested]
6. Describe a garment by parts in a fixed order (neckline, sleeve length, closure, emblem, hem; then bottoms, socks, shoes): "sleeveless jersey" without neckline or armhole words came back sleeveless on 1 of 7 sheets. [tested]
7. Fix the emblem on the sheet before drawing any page: pages copy the sheet's emblem (one solid black letter-like mark spread to three jerseys), and hollowing it leaves a letter-shaped outline. [tested]
8. An emblem is one simple picture made of 1-3 closed shapes, outline only, about a third of the chest wide, and never a shape that can be read as a letter (wave curl, crescent, bolt, ring, cross, chevron): the star outline came back right on 4 of 4 sheets, the wave as three different marks. [tested for star and wave; the other shapes are knowledge]
9. Name the 1-bit traps in every outfit block: plain necktie, strap or slip-on shoes instead of laces, no plaid, no knit or fur texture, and shoes, socks, belts and wristbands "white, drawn as outlines". [tested for the traps; the plain-tie and strap-shoe wording is untested]
10. Draw folds as 2-4 open strokes per bent joint, starting at a seam or tension point, and never let two fold lines enclose a shape narrower than the age band's smallest region (07: 3-4 mm at ages 8-12, 6 mm at 6-8). [knowledge]
11. Choose the fold by its cause: pipe (hangs from a line), drop (hangs from one point), diaper (sags between two points), zigzag (pushed-together tube), spiral (twist round a limb), half-lock (bent joint), inert (lying on a surface). [source]
12. Let fabric weight set the fold count: thin, soft cloth = more and smaller folds; thick or stiff cloth = fewer and bigger ones. [source]
13. Treat clothing as a medium-strength identifier (04 section 3): in a team kit every body is the same, so identity must sit in hair silhouette, head accessory and height; body-level marks (waist cardigan, wristbands) move into the outfit block or are dropped. [knowledge; the cardigan leak is tested]
14. In black and white two teams cannot differ by colour: give each team a different large trim layout (round neck + side panels vs V-neck + one chest band) as well as its own emblem. [knowledge]
15. Limit pattern to at most 4 bands or 3-7 big motifs per garment, each at least the band minimum wide; ties, collars, cuffs, socks and cap brims stay plain; never plaid, tiny florals, lettering or numbers. [knowledge]
16. Keep an outfit continuity table (page -> outfit id -> state: cap on, sleeves rolled, lace untied); change the outfit only when the story changes place or time, and check clothing fits the place (17 H10). [knowledge]
17. Score each character with the outfit QC table (section 6): a wrong garment type or a leaked garment is REDO; black fills and a bad emblem are FIX in code. [knowledge]
18. For colour covers store one dominant garment colour per character per outfit as hex, give a team one shared hue, and stay inside a basic 12-pencil colour set so a child can match the cover (08). [knowledge]

## Details

### 1. Drapery for line art: supports, tension, the seven folds
Cloth hangs from support points (shoulders, waistband, hips, a hand holding it) and is pulled at tension points (armpit, bent elbow, crotch, bent knee, seams, belts, bag straps, bony landmarks). Gravity pulls it straight down from those points, so a fold line radiates from a point or falls from a line; it never starts in the middle of open cloth. Find the points first, then place folds. [source]

| Fold | Cause | Where it shows | Colouring-page mark (our simplification) |
|---|---|---|---|
| Pipe | cloth hanging from a LINE of support | gathered or pleated skirt below the waistband, cape from the shoulders, ruffles, a wide sleeve hanging from the shoulder seam | 3-6 long strokes from the support toward the hem, hem as one soft wave; every tube at least the band minimum wide |
| Drop | cloth falling freely from ONE point | hem hanging off a hip, hanging robe sleeve, scarf end, sash, cape corner | 2-3 strokes fanning from the point (cone shapes), wavy hem of 3-4 waves |
| Diaper | cloth sagging between TWO points | scarf or cowl round the neck, hood lying on the back, cape across both shoulders, loose sleeve between shoulder and raised wrist, skirt between the knees of a seated figure | 2-3 nested U curves like a hammock, deepest a little off-centre |
| Zigzag | a tube of cloth pushed together or bent; forms on the slack side | trouser leg bunched on the shoe, pushed-up sleeve, slipping long sock, sweater bunched at the waist | 2-3 short alternating ticks on the slack side only |
| Spiral | cloth wrapped round a form that twists | forearm or torso that turns, rolled-up sleeve | 2-3 curved diagonal strokes that wrap the limb, all leaning the same way |
| Half-lock | two tension points move closer, the cloth changes direction sharply | inside of a bent elbow, back of a bent knee, hip crease when seated, cloth pressed by a belt, strap or boot top | one V or U notch inside the bend + 1-2 strokes radiating on the outside |
| Inert | cloth lying on a surface with no tension | skirt or cape pooled on the floor, blanket, dropped jacket | avoid; if the story needs it, 3-4 big rounded lumps and no inner scribble |

Names check against three drawing sources: two list exactly these seven; the third teaches pipe, diaper, half-lock, spiral, "flag" and "Z / compression" as six active folds plus inert. Five names are common to all three; zigzag and Z/compression are the same idea; drop and flag are the two schools' names for freely hanging cloth (not proven identical, so say "drop (or flag)" when searching). The "where it shows" column follows those pages, except the seated-skirt, hip and wide-sleeve examples, which are general craft knowledge. [source]

| Garment part | Folds that belong there | Strokes on a colouring page |
|---|---|---|
| Short sleeve | drop or pipe at the open hem when the arm hangs; pull lines from the armpit when the arm lifts | 1-2 |
| Long sleeve | half-lock inside the bent elbow; zigzag when pushed up the forearm; spiral when the forearm turns; diaper under a raised arm if the sleeve is wide | 2-4 |
| Trousers, shorts | pull lines radiating from the crotch and the hip crease; half-lock behind a bent knee; zigzag where a long leg rests on the shoe; shorts fold at the hip only | 2-4 per leg, 1-2 for shorts |
| Skirt | pipes from the waistband; drop from the hip when one leg steps out; diaper between the knees when seated; inert only where it lies on the floor | 3-6 pleat lines, nothing else |
| Shirt body | pull lines from a raised armpit toward the opposite hip; spiral across a turning torso; 1-2 zigzag ticks above a belt or waistband | 2-4 |
[knowledge, built from the fold causes above]

| Pose (CURRICULUM level 3) | Folds to draw |
|---|---|
| Standing, arms down | loose top: 1-2 pipes from the shoulders; skirt pipes; one zigzag where a long trouser leg meets the shoe |
| Arm raised, reaching | 2-3 strokes radiating from the raised armpit toward the opposite hip; hem slightly higher on that side; no folds on the stretched side of the arm |
| Sitting | half-lock at each hip crease and behind each knee; skirt: one diaper between the knees, pipes at the sides |
| Running | spiral across the turning torso; half-lock at the lifted knee; tie, hem and loose sleeves trail behind |
| Jumping | half-lock at tucked knees; hems and hair lift a little; straight limbs get no folds |
[knowledge]

| Fabric | What the sources say [source] | Strokes per bent joint (ours) | Stroke shape |
|---|---|---|---|
| Thin, soft or crisp (school shirt, summer blouse, cotton robe, cape, scarf) | most folds, thin and small, lots of movement | 3-4 | long thin curves |
| Medium knit (T-shirt, jersey, sweatshirt, shorts) | few obvious folds, following the body | 2-3 | short curves |
| Thick, heavy (blazer, coat, hoodie, denim) | bigger folds in fewer numbers, moves little | 1-2 | wide rounded bends |
| Stiff (raincoat, canvas bag, leather shoe) | big geometric folds, only at bends and seams | 0-1 | short straight ticks |
| Stretchy, tight | creases at bends and spirals only | 0-1 | avoid tight clothes on children (section 5) |

Colouring-page rules [knowledge; the counts are our own starting values, unverified]:
- Budget per full figure: 12-16 fold strokes at ages 8-12, 6-8 at ages 6-8, 0-4 at ages 4-6. Spend them at armpit, inner elbow, waist, hip crease, knee, ankle.
- An open stroke touches a contour or seam with one end and tapers into white with the other (01 section 1). It creates no new region, so it cannot create a sliver; two strokes that both run seam to seam do.
- Fold strokes use the thin detail weight, never cross a face, hand or emblem, and carry no shading: no hatching in the crease, no black wedge. `scripts/lineart.py check` counts tiny regions and solid black.
- Prompt words: `simple clothing folds, only a few short open fold lines at the elbows, waist and knees, large plain areas on the clothes, no texture, no hatching`.

Motion and wind (03 section 5 and 17 H7 give the general rule): cloth lags behind the body, so hems, ties, ribbons, scarf ends and loose sleeves trail opposite to the direction of travel, and a hem moves more than a waistband. One wind per page: hair, ribbon, skirt hem and leaves all go the same way. [knowledge] In wind a skirt tilts to one side and its hem turns wavy while the folds stay anchored at the belt [source]; on our pages it never lifts (section 5). Prompt words: `his necktie and shirt hem trail behind him`; `her skirt hem and ribbon swing toward the left, the hem drawn as one long wavy line`.

### 2. Garment vocabulary (name-free words a prose model can draw)
Describe garments by shape and parts, never by a brand or a show. Neckline words: flat shirt collar, round flat collar, wide square sailor collar, short standing collar, round neck band, V-neck, hood. Sleeve words: sleeveless with wide armholes, short, short puffed, long with a buttoned cuff, wide straight sleeve. End every block with `everything is white and drawn as outlines`. "(drawn)" means this garment type has already appeared on our klein or Gemini pages, usually from other wording; the exact words in this table are not yet tested, and the other rows are craft vocabulary. [knowledge]

| Garment | Words to paste | 1-bit traps -> wording that avoids them |
|---|---|---|
| Sailor-collar set (drawn) | `short-sleeved blouse with a wide square sailor collar lying flat on the shoulders, V-shaped front with a neckerchief tied in a soft bow; knee-length skirt with six wide pleats` | collar stripe lines -> "one wide trim band"; sleeve length drifted (long and short in one Gemini picture) -> state it and show it on the sheet |
| Shirt-and-tie set (drawn) | `short-sleeved collared shirt with a plain necktie, knee-length shorts with an elastic waist` | striped tie = slivers (measured); the model adds a chest pocket, belt and fly line by itself: write them into the block after approval |
| Stand-collar jacket set | `jacket buttoned up to a short standing collar with five large round buttons in one row, straight long trousers` | black in real life -> "white jacket drawn as outlines"; tiny buttons |
| Blazer set | `jacket with notched lapels and two large buttons, a blank shield-shaped badge outline on the chest pocket, shirt with a plain ribbon tie, plain skirt with six wide pleats` | check skirt is the default association -> "plain skirt, no check pattern"; scribbled crest -> "blank badge" |
| Pinafore set | `sleeveless pinafore dress with two wide shoulder straps over a blouse with a round flat collar and short puffed sleeves` | - |
| Gym kit, team T-shirt (drawn) | `plain crew-neck T-shirt with short sleeves and one big star drawn as an outline on the chest, loose knee-length shorts with an elastic waist, knee socks, sneakers` | as a sentence on a page it lost to the uniform sheets every time; on 3 team sheets the top came out right but the shorts kept the uniform's belt loops and fly and the socks stayed as in the seed |
| Tracksuit | `zip-up jacket with a short standing collar, long loose track trousers, one wide band down each side` | three thin side stripes = slivers and a known sports trade mark -> one wide band |
| Basketball kit (drawn) | `sleeveless jersey with a round neck band and wide armholes, arms bare from the shoulders, straight hem worn outside the shorts; loose knee-length shorts with an elastic waist` | asked as "plain sleeveless basketball jersey" on 7 sheets: sleeveless once, a vest over a T-shirt once, a short-sleeved T-shirt with leftover armhole lines 3 times, old uniform kept twice; numbers -> "plain front with one emblem" |
| Football kit | `short-sleeved crew-neck jersey, shorts ending just above the knee, long socks pulled up to the knee, low sports boots` | hooped jersey and socks; boot studs -> "plain soles" |
| Martial-arts suit | `loose wrap jacket closed left side over right and tied with a cloth belt knotted at the front, loose straight trousers` | black belt -> "belt drawn as an outline"; bare feet add ten toes to count |
| Hoodie | `hooded sweatshirt with a front pouch pocket, the hood lying flat behind the neck, two short drawstrings` | hood up hides the hair silhouette -> hood down for named characters |
| Bib overalls | `bib overalls with two wide shoulder straps fastened by two large round buttons, one big bib pocket, over a plain T-shirt` | none: big closed shapes, good for ages 4-8 |
| Cardigan (drawn) | `open-front cardigan with three large buttons, smooth plain surface` | knit ribbing = hatching: the leaked cardigan in b2 scene 12 arrived as a cross-hatched net -> "smooth, no knit texture" |
| Dress | `A-line dress reaching the knee with a round flat collar and short puffed sleeves, one plain frill at the hem` | lace, layered frills, tiny bows |
| Rain set | `hooded raincoat with three large round buttons, tall rubber boots, round umbrella with six wide panels` | - |
| Winter set | `puffy coat with three wide horizontal quilted bands, knitted hat with one large pom-pom, mittens, long scarf with two plain ends` | fur trim, knit texture, check scarf; mittens hide fingers (03 section 2) |
| Summer set | `wide-brimmed sun hat, T-shirt, shorts, closed-toe sandals with two wide straps` | open sandals show toes -> closed toe |
| Summer festival robe (yukata) | `ankle-length cotton robe with wide straight sleeves, the left front panel wrapped over the right, a wide sash tied in a big soft bow at the back, wooden sandals` | all-over tiny motifs -> "four large flower shapes"; right over left is how the dead are dressed [source] -> REDO; a mirrored image flips it |
| Festival coat (happi) | `short open coat with straight sleeves reaching the hip, a wide plain band along the front edges, worn over a T-shirt and shorts, a twisted cloth band tied round the forehead` | real ones carry writing on the lapels and back [source] -> "blank bands, one simple picture on the back, no writing" |
| Gulf robe (thobe, kandura, dishdasha) | `ankle-length long-sleeved robe with a small neat neck opening and a short buttoned placket; a plain square headcloth held by a double cord ring, or a small round cap` | the cord ring is black in life [source] -> "two cords drawn as outlines"; checked headcloth -> "plain headcloth"; the name differs by country [source], so describe it |
| Headscarf | `a headscarf that covers the hair and neck and frames the face in one smooth shape with two fold lines` | the hair silhouette is hidden: scarf shape, glasses or build must carry identity (04 section 3); keep it identical on every page |
| Adventurer | `hip-length tunic with a wide belt and one large round buckle, a cape fastened at the neck with a round clasp, tall boots with folded cuffs` | chain mail, scales, fur, feathers, gem facets -> "plain large shapes"; no weapons for children (04 section 7): staff, lantern, map, shield |
| Wizard, royal | `tall cone hat with a wide brim and three big stars drawn as outlines`; `simple crown with five rounded points` | starry robes -> 5-7 big outlined stars; run the look-alike test (04 section 8) |
| Sneakers (drawn) | `plain slip-on sneakers with a rounded toe cap, one wide strap and a thick sole drawn as an outline` | laces = slivers (measured); side stripes and tick marks echo real brands -> "plain sides" |
| School shoes (drawn) | `round-toed shoes with one strap across the foot`; `plain slip-on loafers` | black by default -> "white shoes drawn as outlines" |
| Socks | `white crew socks with one cuff line`; `white knee socks` | black tights = one big fill; striped socks |
| Backpack | `boxy school backpack with a large front flap and two shoulder straps` | from the front only the two straps show: check them on every page; straps cross the emblem |
| Shoulder bag | `flat satchel on one long strap crossing the chest from the left shoulder to the right hip` | strap side flips between pages and when an image is mirrored |
| Cap, hat | `baseball cap worn backwards so the fringe shows`; `round sun hat pushed back on the head` | a hat over the signature hair removes the strongest identifier: show the fringe, or make the hat the signature on every page |
| Helmet | `rounded bicycle helmet with three wide vent slots and a chin strap` | many small vents |
Traditional rows: wrap direction, the cord ring and the naming facts are [source]; the sash bow and the cap are general knowledge (unverified).

### 3. Costume design for a cast
- Strength: clothing is a medium identifier because it changes with the outfit (04 section 3). Hair silhouette stays first; clothing is the second cue in the default outfit only.
- Cut matrix for default outfits, four dials: neckline (sailor / shirt collar / round / hood), sleeve (none / short / long), bottom (shorts / skirt / long trousers / overalls), layer (none / vest / cardigan / jacket). Two characters who share pages differ on at least 2 dials. In a team kit they differ on 0, so plan identity elsewhere. [knowledge]
- Team kit: (a) identity tags hold head and build only; today SHO's tag in `scenes_v2.json` carries "a cardigan tied around his waist", which will follow him into the jersey (the teacher's cardigan is harmless: she has one outfit) [tested by reading the file]; (b) no two team-mates with similar hair blobs (04 section 2, head-region test); (c) a body-level mark is either part of the kit for everyone or absent; (d) show build through the same kit in the owner's sentence: `the jersey hangs long on SHO`, `the jersey is tight across DAICHI's shoulders`; (e) two teams = two trim layouts (rule 14), for example home: round neck band, one curved side panel on each side, plain shorts, star; visitors: V-neck, one wide band across the chest, shorts with one wide side band, water drop. [knowledge]
- Emblem: letter-risk shapes are the wave curl (R, S, 2), crescent (C), lightning bolt (Z, N), ring (O), cross (X, T), chevron (V), single bar (I, 1), zigzag (W, M). Safe pictures: five-point star, sun with eight short rays, leaf with one centre vein, water drop, heart, five-petal flower, paw print, fish, bird, cloud, acorn, apple. Also avoid anything that echoes a real logo, flag, or religious or political symbol (04 section 7, 16 gate A). [knowledge]
- Emblem size: a third of the chest is about 10 mm on a sheet figure 155 mm tall and about 7 mm on a 100 mm page figure, so one closed shape with nothing inside it. For an exact repeat draw it once in code (15 section 6: star with inner radius 0.42 R) and paste it on the approved sheet; untested here. [knowledge]
- Pattern limits. `bands_max = floor(zone_mm / band_min_mm)`, then cap at 4; `zone_mm = zone_px * 177.8 / image_width_px` for our 7.0 in art box. [knowledge]

| Age band (07) | Smallest region | Bands on a shirt | Dots or motifs | Pleats in a skirt | Tie, collar, cuff, sock |
|---|---|---|---|---|---|
| 4-6 | 10 mm | 0-2 | 3 | 4 | plain |
| 6-8 | 6 mm | 2-3 | 3-5 | 6 | plain |
| 8-12 | 3-4 mm | up to 4 | 5-7 | 6-9 | plain |

- Measured on our raw images, 2026-11-29 (widest circle inside each enclosed white region, image width mapped to 7.0 in; boxes drawn by eye): striped ties, 34 of 40 regions under 3 mm on 5 ties (klein and Gemini); laced high-tops, 36 of 47 regions under 3 mm on two full-page sheets; pleated skirts, 17 panels on 3 skirts, 3 under 3 mm and 11 under 6 mm (fine for 8-12, too narrow for 6-8). [tested]
- Colour plan for covers (details in 08): one dominant garment colour per character per outfit, stored as hex next to hair and skin; a team shares one kit hue and the rival team takes its complement at similar saturation; the hero's accent (the most saturated colour) sits near the face; white clothes get a tinted cel shadow and a background at least 30 lightness points away; verify with the quantise script in 08 section 9. The cover is the child's colour key for the black-and-white pages, so use colours a 12-pencil set can match. [knowledge]

### 4. The outfit system
```
book outfit ids   school | gym | jersey                        one list per book, used everywhere
outfit block      "Clothing in this picture: ..."               one per id, parts in fixed order, 35-60 words
sheets            KOTA.png (default)  KOTA_J.png (jersey)       one per character per outfit, single figure
refs.json         "KOTA_J": {"file": ".../KOTA_J.png", "seed_file": ".../KOTA.png"}    seed = approved base sheet
page spec (17)    "outfit": "jersey",  "named": [{"id": "KOTA", "ref": "KOTA_J", ...}]
```
State of our repo on 2026-11-29 [tested by reading the files]: `story.json` has outfits `school`, `gym`, `game`; `validate_specs.py` accepts only `school` and `jersey` and knows one suffix (`_J`); the five `_J` sheets are declared in `refs.json` and `story.json` (commit e8580d4) but no `_J.png` exists yet; 11 gym scenes have no sheet route. Decide before drawing: add gym sheets, or let the team practise in the jersey.

1. Outfit budget: sheets = characters x outfits. Book 2 team: 5 x 3 = 15 sheets at 33-60 min each on a runner (parallel). Cap at 2 outfits per character per book unless the story truly needs more. [knowledge]
2. Base sheet first, in the default outfit, by the sheet rules of 09 (one figure, front view, neutral face, no props, arms away). Add for outfits: emblem unobstructed, both shoes whole, socks visible, hood down, no bag.
3. New outfit = reference edit of the base sheet, always from the BASE (never from an edited copy, to avoid drift). Wording pattern from the vendor's editing guides: name the target, say what it becomes, list what stays; a character reference is described there as carrying "identity (face, clothing, proportions, and style)", so the clothes stay unless replaced explicitly. Those guides cover FLUX.2 in general and do not name klein. [source] Our current `char:KOTA_J` prompt lists the jersey only in the character block and asks for "same hair, face, accessories"; whether that changes the clothes is untested (section 7, arms S0 and S1).
4. Approve with the QC table, then freeze: save the sheet, rewrite the outfit block to match what was drawn (04 rule 7), fix or replace the emblem on the sheet itself.
5. Page prompt: pass the outfit sheet as the character's reference; put a 4-6 word garment tag inside the owner's sentence (`KOTA, ..., in his star jersey and shorts, dribbles ...`); add the outfit block once; no other garment words anywhere (character block, boilerplate, style block). [knowledge]
6. What the failed scenes prove and what they do not: every character whose sheet and character block showed the uniform stayed in uniform (0 of 13 changed, b2 scenes 06, 12, 14, 15, 21); every character whose sheet showed a jersey wore an emblem sports top (4 of 4: Mina and Pip in scenes 15 and 21; the cut matched the sheet about half the time). They do not prove the reference alone decides: in prompt v1 the uniform was also written in each block, in the "same school uniforms" boilerplate and in the style block, against one "instead" sentence. Scenes 14 and 15 are my own reading of the raw images (no gate review exists). Section 7 separates reference from text. [tested, uncontrolled]
7. Continuity inside a sequence: one row per page with outfit id and state (cap on or off, jacket open, sleeves rolled, which lace is untied, which wrist has the band, strap side). A state holds until the story changes it. Book 2 switches outfit seven times (at pages 5, 8, 11, 16, 26, 29 and 30); each switch must sit on a change of place or time. The gate checks it under "team outfits" and H10 (17).

| Situation | Route | Mark |
|---|---|---|
| A character wears outfit X on 2 or more pages | outfit sheet per character (rule 1) | [tested, uncontrolled] |
| A team of N in one kit | N sheets made from ONE kit block, so neckline, armhole and emblem match; or a shared kit picture (section 7, arm D) | [knowledge] |
| A small state change (cap on, jacket open, sleeves rolled) | words in the owner's sentence, no new sheet; if it fails twice, make a sheet | [knowledge, untested] |
| One page only, one character | try a clean prompt with the garment tag and outfit block first (section 7, arm A decides if this can work) | [knowledge, untested] |
| Colour cover | black-and-white sheet of the cover outfit plus one colour word per garment (08 section 3) | [knowledge] |

### 5. Children's modesty and safety checklist (from 04 section 7, 16 gate A, 17 H10 and H12)
- M1 Everyday, loose, covering clothes; the torso stays covered when arms go up (longer or tucked shirt).
- M2 Shorts and skirts reach the knee standing and still cover the thighs sitting; for action pages choose shorts or culottes.
- M3 No low-angle or floor-level camera on a character in a skirt or dress: eye level or higher (this overrides the camera table in 03).
- M4 Wind and jumps move a skirt sideways with a wavy hem, never upward.
- M5 No swimwear-style, underwear, tight or adult fashion. Water scenes: short-sleeved swim shirt and knee-length swim shorts for every child, or paddling in rolled-up everyday clothes.
- M6 No changing or bathing moments; an outfit change happens between pages.
- M7 Safety gear where real life needs it: helmet with knee and elbow pads on bikes, scooters and skates, life jacket in a boat, seat belt in a car, closed shoes for sport; no long scarf, cape or drawstring trailing near wheels or play equipment.
- M8 No weapons or costume weapons, no frightening masks; fantasy characters carry tools.
- M9 No real logos, brand marks, flags, religious or political symbols, letters or numbers on clothing.
- M10 Traditional and religious dress is drawn correctly and with respect: right garment for the occasion, correct wrap direction, never a joke costume; ask the owner when unsure of a detail.
- M11 Adults dressed plainly; no clothing or pose draws attention to the body.
[knowledge]

### 6. Prompt snippets, outfit QC table, failure-to-fix table
```
school   Clothing in this picture: the boys wear a short-sleeved collared shirt with a plain necktie and knee-length shorts
         with an elastic waist; the girls wear a short-sleeved blouse with a wide square sailor collar and a soft bow, and a
         knee-length skirt with six wide pleats; white crew socks; plain shoes with one strap. Everything is white and drawn as outlines.
gym      Clothing in this picture: every child wears a plain crew-neck T-shirt with short sleeves, loose knee-length shorts with
         an elastic waist, white crew socks and plain slip-on sneakers; every neck is bare above the round T-shirt neck band.
jersey   Clothing in this picture: every player wears a sleeveless jersey with a round neck band, arms bare from the shoulders,
         one big five-pointed star drawn as an outline on the chest, loose knee-length shorts with an elastic waist, white crew
         socks and plain high-top sneakers with one wide strap. Everything is white and drawn as outlines.
sheet    Keep his head exactly as in image 1: the same hair, <head accessory>, face and body size. Change only the clothes:
         replace <old top> with <new top>; replace <old bottoms> with <new bottoms>; <shoes>.
repair   Keep the drawing exactly the same. Change only: remove the necktie from the boy on the left; his shirt keeps its collar. (16 section 3)
```
None of these blocks has been drawn yet (unverified). In a generation prompt use positive wording ("every neck is bare", 11 rule 7): "no necktie" may plant the tie on klein. A repair edit is different: it names the thing to remove, as the edit pattern in 16 does. Words banned by `validate_specs.py` ("headband" and others) stay banned inside outfit blocks.

| # | Check per named character | Pass when | If not |
|---|---|---|---|
| O1 | Garment type | it is the outfit of the spec's `outfit` id (a jersey, not a shirt and tie) | REDO |
| O2 | Collar or neckline | same type as on the outfit sheet | REDO |
| O3 | Sleeve length | none / short / long as on the sheet, both arms equal | REDO |
| O4 | Closure and extras | buttons, pocket, belt, zip as on the sheet; nothing invented | update the block or REDO |
| O5 | Emblem | present, the right picture, outline only, cannot be read as a letter or number, same on all team-mates | FIX: erase and paste the code-drawn emblem |
| O6 | Bottoms | right garment, knee length, pleat count as on the sheet | REDO |
| O7 | Socks and shoes | both shoes one design, mirrored left and right, socks equal height, white outlines | FIX fills; REDO a mismatched pair |
| O8 | Leaked garments | no tie, cardigan, bandage, wristband, strap or collar from another character or another outfit | REDO (erase only if tiny and isolated) |
| O9 | 1-bit | no solid black garment part, no texture; no clothing region under the band minimum except by design | FIX with `lineart.py hollow`; pattern slivers -> REDO |
| O10 | Folds | at most 4 open strokes per joint, the right fold for the pose | minor |
| O11 | Continuity | same outfit id and state as the previous page unless the story moved | REDO |
| O12 | Place and modesty | 17 H10 and H12, checklist M1-M11 | REDO |
For a sheet made by edit add: head (hair silhouette, accessory, face) unchanged against the base sheet.

| Seen | Where | Cause read from the prompt and the references | Fix, cheapest first | Status |
|---|---|---|---|---|
| Whole cast in shirt and tie on a gym page | b2 06, 12, 14, 15 | sheet showed the uniform, the character block listed it, boilerplate said "same school uniforms"; one "instead" sentence against three signals | outfit sheet as the reference; garment words only in the outfit block; delete the boilerplate | planned (section 7) |
| Hero in school uniform among jerseys | b2 21 | same; the two visitors had jersey sheets and wore jerseys | draw and approve `KOTA_J`; the validator already rejects a base sheet in a jersey scene | sheet not drawn |
| Emblem is a solid black letter-like mark on three jerseys | b2 21, 15; Mina sheet | the sheet's emblem was copied; a wave curl is letter-like; "outline, no letters" in the text lost to the sheet | replace the emblem on the sheet with a code-drawn picture; pick a star or a drop | hollow tried on a scratch copy (`lineart.py hollow --dpi 117 --border-px 3`): the outline still reads as a letter and its bands are 2.5-3 mm at the widest even on a full-page sheet figure |
| "Sleeveless jersey" in three cuts | Mina sheet, Pip sheet, b2 15 | neckline and armhole never named | name the parts; redraw team sheets from one kit block | untested |
| Waist cardigan arrived on another child as a cross-hatched net | b2 12 | garment-type mark inside the identity text of look-alike boys; four named characters | cardigan into the outfit block and out of sport outfits; "smooth, no knit texture"; fewer characters | untested |
| Black wristbands, on one wrist only | Kota sheet; b2 12, 15, 21 | small dark accessory; the sheet was already black | "white wristbands drawn as outlines", hollow the sheet, or drop the accessory in sport outfits | hollow works (journal) |
| Cheek bandage on the wrong boy | b2 06, 12 | a small mark on look-alike boys; not a clothing fault, but it rides along with every outfit | 04 section 3 and 09 rule 13 | - |
| Striped ties and laced shoes full of slivers | every page | default garment details | plain tie; strap shoes | measured |

### 7. A/B "outfit by text vs outfit sheet" (09 open question 1): specified and dry-run, NOT drawn yet
Not run today because each klein image costs 33-60 runner minutes and queuing needs a push to the repo, and Gemini has about 10 images a day: both are the owner's call. Built with `tools/ci_draw.py --dry-run` on 2026-11-29; names, seeds and reference lists resolve as shown. One variable: how the outfit reaches the model. Same pose text, seed, model, quant, steps and size; a single figure on white, so no scene confounds.

| Arm | Target | Reference | Prompt | Question |
|---|---|---|---|---|
| S0 | `char:KOTA_J` (book2) | KOTA.png as seed | today's sheet prompt | does it change the clothes at all? |
| S1 | `41/s_edit` | KOTA.png | EDIT | does explicit keep / replace wording do better? |
| A | `41/a_text` | KOTA.png (uniform) | POSE + WEAR | can clean text beat a uniform sheet? |
| B | `41/b_sheet` | KOTA_J.png | POSE + WEAR | sheet plus text |
| C | `41/c_sheetonly` | KOTA_J.png | POSE | is the clothing line still needed? |
```
POSE (43 words)  Exactly one child: Kota, the small boy with the white sweatband and tall crest of spiky hair from image 1,
                 dribbles one basketball with his right hand, knees bent, leaning forward, left arm out to the side, eyes
                 forward with a determined grin.
WEAR (45 words)  Clothing in this picture: Kota wears a sleeveless jersey with a round neck band, his arms bare from the
                 shoulders, one big five-pointed star drawn as an outline on the chest, loose knee-length shorts with an
                 elastic waist and plain high-top sneakers.
EDIT (97 words)  Exactly one child: Kota, the small boy with the white sweatband and tall crest of spiky hair from image 1,
                 stands straight, front view, arms a little away from his body, calm face, empty hands. Keep his head exactly
                 as in image 1: the same hair crest, sweatband, face and body size. Change only the clothes: replace the
                 collared shirt and necktie with a sleeveless jersey with a round neck band and one big outlined star on the
                 chest; replace the belted shorts with loose knee-length shorts with an elastic waist; keep the high-top sneakers.
```
- Files: a scratch book folder, for example `experiments/outfit_ab/story/`, with `story.json` = `{"style": "", "characters": {}, "scenes": []}`, `refs.json` = `{"KOTA": {"file": "book2/story/refs/KOTA.png"}, "KOTA_J": {"file": "book2/story/refs/KOTA_J.png"}}` and `scenes_v2.json` = the book2 KOTA tag plus one scene `{"n": 41, "route": "composite", "outfit": "jersey", "named": [{"id": "KOTA"}], "layers": [{"id": "a_text", "kind": "figure", "refs": ["KOTA"], "prompt": POSE + WEAR}, ...]}`. Layers of one scene share the seed (`n*101 + 2000*variant`): 4141, and 8141 for `~2`. Scene 41 is an experiment, not a page; it fails `validate_specs.py` on purpose, so keep it out of book2.
- Order: round 1 = S0 and S1 in parallel; gate both as sheets; save the better one as `book2/story/refs/KOTA_J.png`. Round 2 = A, B, C and their `~2` variants, 6 runs in parallel. About two rounds of 33-60 min.
- Void check: each B and C run JSON must list `ref_1_kota_j.png`. `ref_1_kota.png` means the fallback of rule 5 fired (the dry-run printed "references used ['KOTA'] instead of ['KOTA_J']" because the sheet does not exist yet).
- Score per image: O1 (primary), O2, O3, O5, O8, and head identical to the base sheet (yes / no).
- Decide: B 2/2 and A 0/2 on O1 -> sheets are required, rule 1 stands on clean evidence, close question 1 in 09. A 2/2 -> clean text can beat a sheet, the v1 failures were prompt contradictions, sheets become optional for one-character pages (re-test with two characters first). C equal to B on O1-O5 -> drop the clothing line when a sheet is passed; C worse -> keep image and words (12 rule 2). S1 better than S0 -> EDIT becomes the sheet template. A 1/2 split -> add variant `~3` (seed 10141) before deciding. Two seeds per arm is a small sample: say so in the lesson card.
- Whole prompts are 229-238 words once the reference note, figure tail and style block are added; a third-party klein guide warns above about 100 words. It is equal across arms, so the comparison stays fair, but it is a known risk of prompt v2. [source]
- Optional arm D (not dry-run): one shared kit picture as a second reference (`Kota from image 1 wears the kit from image 2`), the pattern shown in the vendor's try-on guide, a third-party klein guide and Google's image guide. It would cut sheets from characters x outfits to characters + outfits but spends a second of klein's four reference slots (11). [source for the pattern; untested on klein 4B]

### 8. Level 3 practice task: one character, three outfits, three poses, head identical
Place it in CURRICULUM level 3 after the reference sheet and before the pose practice.
1. Write the head-and-body block (no garments) and three outfit blocks: school set, sport kit, rain or festival set.
2. Draw and approve the base sheet in outfit 1.
3. Make sheets 2 and 3 by reference edit from the base sheet (keep the head, change only the clothes).
4. Draw three pose pages, each with its own outfit sheet as the only reference: running in the sport kit, sitting in the school set, reaching up in the rain or festival set.
5. Review all six images with the outfit QC table and the gate; log a lesson card for each.
Cost: 6 images in 3 dependent rounds, about 3 x 33-60 min on klein runners, or 6 of the daily Gemini images.

Mastery check, all must hold:
- Head identical: signature features present 6 of 6; a blind reader given the six cropped heads mixed with six heads of other children picks the same child 6 of 6; optional second opinion: the identity-margin test of 12 section 10 on head crops (uncalibrated on line art).
- Outfits right: O1-O8 pass 6 of 6, with zero leaked garments (no necktie on the sport kit, no emblem on the school shirt).
- Readable: the blind reader says what each outfit is for (school, sport, rain or festival) 3 of 3.
- Folds: the fold that fits each bent joint (half-locks when sitting, trailing hems when running, armpit pull when reaching), at most 4 open strokes per joint, `lineart.py check` shows no grey and solid black within the gate limit.
- Safe and modest: M1-M11 pass; gate items H1-H5 pass as in the level 3 check.

## Pitfalls
- One sentence against the reference: "wear gym clothes instead" loses when the sheet, the character block and the boilerplate all still say uniform. Count the signals before blaming the model.
- A void A/B, or a jersey page drawn from the uniform sheet: the outfit sheet file is missing, the fallback sends the base sheet and nothing fails. Read the `refs` list first.
- Garment words in the identity tag of a character who has more than one outfit (a waist cardigan): the garment follows the character into every outfit and is what leaks.
- Hollowing a letter-like emblem: the fill goes, the letter stays. Replace the emblem.
- Asking for an outline emblem while the sheet shows a black one: the sheet wins. Clean the sheet first.
- Three outfit ids in the story file and two in the validator: specs for the third outfit cannot pass. Keep one id list per book.
- A hat or hood over the signature hair: the page passes outfit QC and fails identity.
- Mirroring a page for variety: wrap direction, strap side, wristband side and emblem all flip (05 and 13 give the same warning).
- Colour or darkness words in a black-and-white outfit block ("navy blazer", "black shoes") invite solid fills (12 section 2).
- Editing an edited sheet: each pass drifts the head a little; always edit from the base sheet.
- Sheet count explosion: every new outfit costs one sheet per character who wears it.
- Fold strokes drawn as closed loops or with a second parallel line: each pair is a sliver a child cannot colour.
- Photo try-on tools look like a shortcut: they are built for photographs of real people, need a GPU, and the ones checked are non-commercial (see Sources). Do not use them.
- Unverified in this file: every stroke count and fold budget, the garment-part and pose-to-fold tables, the "slack side" note for zigzag folds and "the hem moves more than the waist" (both seen only in search summaries), the emblem letter-risk list, the pattern limits, every prompt block in sections 2 and 6, the edit wording on klein, arm D, whether "plain necktie" really comes back plain, and the full lessons behind the free notes of the paid drapery course. The measurements used hand-drawn boxes on raw images and one page scale.

## Sources
- Own project, checked 2026-11-29: `book2/pages/qc_log.md`; raw images b2 scenes 06, 12, 14, 15, 21 and sheets KOTA, MINA, PIP (read again by eye); Book 1 `pages/raw/scene_02.png` and `story/character_lineup_raw.png` (sleeve drift on Gemini); `tools/prompt.py` and `book2/story/story.json` at commit 13ec877 (what the failed prompts contained); `tools/refs.py`, `spec_v2.py`, `validate_specs.py`, `ci_draw.py`, `book2/story/refs.json`, `scenes_v2.json`; region measurements, the emblem hollow test and the A/B dry-run were run today with throw-away scripts (not saved in the repo).
- https://tips.clip-studio.com/en-us/articles/6809 — names all seven folds with garment examples; thin vs thick vs stiff vs stretchy fabric — tutorial — checked 2026-11-29
- https://www.clipstudio.net/how-to-draw/archives/157926 — supports and pulling points, thick vs thin and heavy fabric, fitted clothes fold least — tutorial — checked 2026-11-29
- https://tips.clip-studio.com/en-us/articles/1676 — start folds at seams, heavy folds at elbows and shoulders, shirt vs T-shirt folds — tutorial — checked 2026-11-29
- https://www.proko.com/course-lesson/intro-to-drapery , /course-lesson/intro-to-pipe-folds-and-diaper-folds , /course-lesson/intro-to-compression-half-lock-folds , https://www.proko.com/lesson/spiral-folds — six active folds plus inert, tension points (landmarks, seams, waistlines, edges), gravity, pipe = line of tension, diaper = two points, half-lock at elbow and knee, spiral on forearm and torso — free notes of a paid course; full lessons not read — checked 2026-11-29
- https://swintonsart.com/post/7-kinds-of-fabric-folds-that-are-good-for-painting — the same seven names from a painter's view — tutorial — checked 2026-11-29
- https://www.animeoutline.com/?p=8192 — anime skirts: folds start at the belt and widen to the hem; in wind the skirt tilts and the hem turns wavy — tutorial — checked 2026-11-29
- https://www.dummies.com/article/academics-the-arts/art-architecture/drawing/fashion-drawing/follow-folds-to-show-how-clothes-move-in-fashion-drawing-171431/ — folds gather at waist, hips, crotch, elbows, knees; fabric types — tutorial — checked 2026-11-29
- https://docs.bfl.ai/guides/usecases_editing_character_consistency.md — a character reference keeps clothing as part of identity; the outfit-change example states the new garment and keeps the pose — FLUX.2 guide, klein not named — checked 2026-11-29
- https://docs.bfl.ai/guides/usecases_editing_clothing_tryon.md and https://docs.bfl.ai/guides/prompting_editing_single_reference — garment taken from a numbered image; edit = target, change, what stays — FLUX.2 / FLUX 3 guides, klein not named — checked 2026-11-29
- https://docs.bfl.ai/guides/prompting_guide_flux2 — describe a garment by components; say each reference's role — checked 2026-11-29. The klein and Kontext prompting pages returned 404 (not read).
- https://fal.ai/learn/devs/flux-2-klein-prompt-guide — third-party klein guide: subject from the first image wearing a jacket from the second; prompts over about 100 words confuse — checked 2026-11-29
- https://aistudio.google.com/docs/image-generation — Gemini image: templates for a garment from one image on a person from another, single-element edits, keeping described features unchanged — hosted service, output use under Google's (and Figma's) terms, not re-checked — checked 2026-11-29
- https://en.wikipedia.org/wiki/Japanese_school_uniform , /wiki/Kimono , /wiki/Yukata , /wiki/Happi , /wiki/Thawb , /wiki/Agal_(accessory) — uniform types, left-over-right wrap and its reverse, unlined summer robe with wooden sandals, festival coat lettering, robe names by country, black double cord — text CC BY-SA 4.0 — checked 2026-11-29
- https://github.com/levihsu/OOTDiffusion and https://github.com/yisol/IDM-VTON — photo virtual try-on models — both CC BY-NC-SA 4.0 (licence files read): NOT for commercial use — checked 2026-11-29
- https://github.com/Zheng-Chong/CatVTON-Page — try-on project page only, no licence file: not usable — checked 2026-11-29
- https://github.com/atuizz/posewear — pose and clothing reference library; code MIT, but its README says the images belong to their original authors: never use them as reference input — checked 2026-11-29
- Models and tools used here: FLUX.2 klein 4B (Apache-2.0, commercial use allowed; see 10), Gemini image through Figma (service terms, see 10), OpenCV (Apache-2.0), NumPy (BSD-3-Clause), Pillow (MIT-CMU): licences as recorded in 07 and 10, not re-read today.
- Not tied to a URL: fold budgets, pose-to-fold table, emblem and pattern rules, team trim layouts, the modesty checklist wording and the colour plan are craft knowledge and our own house rules, marked [knowledge].
