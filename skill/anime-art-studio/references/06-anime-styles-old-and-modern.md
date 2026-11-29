# Anime and Manga Style Families (Old and Modern) - Describing Them Without Names
Tags: style, style family, shonen, shojo, retro, 1980s, 1990s, 2000s, modern anime, chibi, super-deformed, kawaii, mascot, kodomo, webtoon, manhwa, flat design, line weight, eyes, hair, shading, proportions, head ratio, age group, coloring book, danbooru tags, natural language prompt, style block
Read this when: you must pick a visual style for a book or page, or turn "make it look like X era/genre" into a prompt that names no artist, studio or franchise.
Level: 4

## Rules (the short version)
1. Never name an artist, studio, magazine, series or character as a style target; describe the style with the five signature slots instead: LINE, EYES, HAIR, PROPORTIONS, FINISH. [knowledge]
2. Write one "style block" (2-4 sentences covering the five slots) per book and paste it verbatim into every page prompt; changing its wording between pages is the main cause of style drift. [knowledge]
3. Pick the style from the buyer's age first, the story second: ages 3-5 = kodomo / kawaii mascot / chibi; ages 6-10 = classic shonen-adventure or simplified modern; teens = modern TV look, shojo, webtoon; adults = detailed shojo, retro, ornate modern. [knowledge]
4. For coloring pages keep only the line-level signatures of a style (shape of eyes, hair clumps, proportions, line weight) and explicitly cancel its tone-level signatures (gradients, screentone, cel shadows, glow). [knowledge]
5. State proportions as a number of heads ("about 3 heads tall"), not as a vague word; chibi is 2-3 heads, young-child style 3-4, kids' adventure 4.5-6, teen/adult characters 6-8. [source for chibi and 6-8, via search summary only (unverified); the middle bands are knowledge]
6. State line weight as a relationship ("thick outer contour, thinner inner lines") plus an adjective, then enforce the real printed thickness in post-processing; models do not obey point sizes. [knowledge]
7. Natural-language models (Gemini image, FLUX.2 klein) want full sentences describing what is visible; tag lists and quality tags like "masterpiece" add little or nothing there. [source: klein card says prompt following depends heavily on prompting style; its example is a plain sentence]
8. Tag-based (danbooru-trained) models want comma-separated tags in the model's own order, with era tags like `year 2007` (Animagine XL 4.0) or `1990s (style)` (danbooru decade tag, unverified), not prose. [source for Animagine order and year tags]
9. Do not use negative phrasing as the only control in natural-language models ("no shading") - also state the positive ("pure black outlines on pure white, every area left empty"). [knowledge]
10. Decade words carry colour and tone baggage (grain, muted palette, film look); for line art add "clean modern digital line art" after the decade description so only the drawing conventions transfer. [knowledge]
11. Younger audience = fewer, larger closed regions: target minimum region size 12 mm (ages 3-5), 5 mm (6-10), 2-3 mm (teens), 1 mm (adults) on the printed page. [knowledge]
12. With FLUX.2 klein keep any style to 1-2 characters per page; simple styles (chibi, kodomo, mascot) fail less often on multi-character pages than detailed ones, but 3+ still needs Gemini or compositing. [tested for the 3+ weakness; style comparison is knowledge]
13. Check the licence of each model before a paid book: FLUX.2 klein 4B = Apache-2.0 (commercial OK); klein 9B = non-commercial; Animagine XL 4.0 = OpenRAIL++-M (commercial OK with conditions); NoobAI-XL = NOT usable (its card prohibits any commercialization, including of generated products); Illustrious XL v0.1 = Fair AI Public License 1.0-SD, card says research-only base, discourages monetization and requires open derivatives - do not use for a paid book. [source]
14. A style is generic; a character is not. Combining a generic era style with a specific famous costume + hair + colour scheme recreates a protected character - always design characters from our own sheets. [knowledge]
15. Test a new style block on one single-character page before queueing a batch (klein costs 35-60 min per image). [tested for cost; process is knowledge]

## Details

### 1. The five signature slots
Every style family can be written as five short answers. This is also the research method: when you study any reference image, fill these in and you have a name-free prompt.

| Slot | Questions to answer | Example words that models understand |
|---|---|---|
| LINE | Uniform or tapered? Thick or thin? Outer contour heavier? Angular or round? | bold uniform outline, thin delicate lines, tapered brush-pen strokes, heavy outer contour with fine inner lines, angular, rounded |
| EYES | Height vs face? Shape? Highlights? Lashes? Iris detail? | large round eyes about one third of the face, tall oval eyes, narrow sharp eyes, one big highlight, many small sparkles, simple dot eyes, thick upper lash line |
| HAIR | Few big clumps or many strands? Spiky, flowing, helmet-like? | hair drawn as 5-7 large spiky clumps, long flowing strands, smooth rounded bob shape, single ahoge strand |
| PROPORTIONS | Heads tall, limb thickness, hands/feet size | about 2.5 heads tall, short stubby limbs, mitten hands; 7 heads tall, long slim legs |
| FINISH | Shading and texture (cancel for coloring pages) | flat colours, two-tone cel shading, soft gradients, screentone, no shading at all |

### 2. Style family cards
Head counts are typical ranges; sources differ (average anime figure quoted as 6-7 or 7-8 heads). [source]

**A. 1980s retro**
- LINE: medium weight, fairly uniform, hand-inked look, slightly angular; rounded volumes on bodies.
- EYES: medium-large, tall ovals or rounded rectangles, 1-2 crisp highlights, visible lower lash line, iris mostly solid.
- HAIR: big volume, feathered or fluffy masses, chunky clumps with sharp-edged highlight bands.
- PROPORTIONS: 6-7.5 heads; realistic shoulders; noses and mouths drawn more fully than today.
- FINISH (colour): hard two-tone cel shading, limited muted palette, painted backgrounds, film grain.
- Prompt (natural language): `hand-drawn 1980s Japanese animation look: medium-weight inked outlines, tall oval eyes with one crisp highlight, voluminous feathered hair in chunky clumps, fairly realistic body proportions about 7 heads tall`
- Tags: `1980s (style), retro artstyle` (unverified: seen only as LoRA trigger words and in a search summary; danbooru wiki not reachable)
- Coloring-book fit: adults/teens nostalgia; medium detail.

**B. Classic 1990s-2000s shonen (boys' action-adventure)**
- LINE: bold, confident, visibly tapered pen strokes; thick outer contour; angular folds; speed lines and impact shapes.
- EYES: medium size, angular or wedge-shaped, strong upper lid line, small iris with one highlight; thick expressive eyebrows.
- HAIR: spiky, 5-9 large pointed clumps, strong silhouette readable as a solid shape.
- PROPORTIONS: kids 4.5-5.5 heads, teens 6-7; big hands and feet, dynamic foreshortened poses.
- FINISH (colour): flat colours plus one hard shadow tone; (manga) screentone and hatching.
- Prompt: `classic action-adventure manga style of the late 1990s: bold tapered ink outlines with a heavier outer contour, angular medium-sized eyes with thick eyebrows, spiky hair drawn as a few large pointed clumps, energetic pose, slightly oversized hands and feet`
- Tags: `1990s (style)` or `2000s (style)`, `retro artstyle, spiked hair, thick eyebrows, dynamic pose` (era tag reported as stronger than the broad retro tag - unverified, search summary only)
- Coloring-book fit: best all-round for ages 6-10; big clear shapes, exciting poses. This is our Book default.

**C. Shojo (girls' romance/drama)**
- LINE: thin, delicate, light pressure; long flowing curves; decorative.
- EYES: very large (up to ~1/3 of face height), tall, many highlights and sparkles, long lashes, layered iris detail.
- HAIR: long flowing strands, many fine lines, wind-blown; ribbons and accessories.
- PROPORTIONS: 7-8.5 heads, slim, long legs and neck, small hands, narrow pointed chin.
- FINISH: flowers, sparkles, bubbles and lace patterns as backgrounds; soft pastel colour; (manga) airy screentone.
- Prompt: `delicate romantic girls' manga style: thin graceful outlines, very large sparkling eyes with long lashes, long flowing hair drawn in soft strands, slender elegant proportions, decorative background of flowers and sparkles`
- Tags: `sparkle, long eyelashes, floral background, flower, long hair` (+ decade tag for the older look); a dedicated genre tag is unverified.
- Coloring-book fit: teens and adults (fine detail, small regions). For ages 6-10 use the "simplified shojo" variant: same eyes and flowers, but medium line and hair in 8-12 clumps instead of strands.

**D. Modern 2020s TV-anime look**
- LINE: thin, clean, even digital line; often coloured line in the original (use black for our pages).
- EYES: large, tall, highly detailed iris (gradient, several highlight shapes, reflected light), thin lash line with a few separate lashes.
- HAIR: medium-sized soft clumps with inner strand lines, fine stray hairs, gradient tips, hair shadow on forehead.
- PROPORTIONS: 6-7.5 heads, soft small nose and mouth, rounded face, slim limbs.
- FINISH: soft gradients on top of cel shading, glow, bloom, depth-of-field, photographic lighting.
- Prompt: `contemporary 2020s Japanese TV animation style: thin clean digital outlines, large detailed eyes with layered highlights, soft medium hair clumps with a few fine strands, soft rounded faces with a tiny nose, natural slim proportions`
- Tags: `anime coloring, year 2023` (Animagine XL 4.0 year tag) [source]; `anime screenshot` / `anime screencap` (unverified, wording differs per model). `newest` is a NoobAI-XL date tag (2021-2024) - that model is not licensed for our use, so ignore it.
- Coloring-book fit: teens and adults as-is. For ages 6-10 use "modern-simplified": keep the face, thicken the line, drop iris detail to 1-2 highlights.

**E. Chibi / super-deformed**
- LINE: medium-bold, rounded, uniform.
- EYES: huge relative to face (or simple dots/ovals in the minimal variant), 1-2 big highlights.
- HAIR: the character's normal hairstyle reduced to 3-6 big rounded clumps.
- PROPORTIONS: 2-3 heads tall (extreme: ~1.75); head as wide as or wider than the body; stubby limbs, mitten or simplified hands, tiny or absent nose. [source]
- FINISH: flat colour, minimal shading, cheek blush ovals.
- Prompt: `chibi super-deformed style: the character is only about 2.5 heads tall with a very large round head, small stubby body and limbs, big simple eyes with one large highlight, no nose, bold rounded outlines`
- Tags: `chibi` (plus `full body`); minimal variants `dot eyes`, `solid oval eyes`, `blush stickers`.
- Coloring-book fit: ages 3-8; also sticker sheets, page corners, "meet the characters" pages. Keeps our cast recognisable via hair silhouette + one costume element.

**F. Kawaii mascot**
- LINE: thick, uniform, very round; no sharp corners.
- EYES: small solid dots or ovals set wide and low; tiny mouth close to the eyes.
- HAIR: none or a tuft; body is one simple blob/animal/object shape.
- PROPORTIONS: 1-2 heads (head IS the body), nub limbs.
- FINISH: flat pastel colour, no shading.
- Prompt: `cute kawaii mascot character: a simple rounded body made of one or two shapes, small solid black dot eyes set wide apart, tiny smile, short nub arms and legs, thick uniform rounded outline`
- Tags: `no humans, mascot, simple background, dot eyes, :3` (verify per model).
- Coloring-book fit: ages 2-5; ideal for our companion animal (e.g. a dove sidekick) and for easy pages between hard ones.

**G. Kodomo (young-children's anime)**
- LINE: bold, uniform, rounded; closed simple shapes.
- EYES: simple - large solid ovals or circles with one highlight, little iris detail; eyebrows as single strokes.
- HAIR: one helmet-like shape or 3-5 big clumps, no strand lines.
- PROPORTIONS: 3-4 heads; round cheeks, short thick limbs, simple hands (fingers drawn but short).
- FINISH: flat bright primary colours, no gradients, simple backgrounds with few objects.
- Prompt: `young-children's Japanese cartoon style for preschoolers: bold uniform rounded outlines, characters about 3.5 heads tall with round cheeks, simple oval eyes with one highlight, hair as one simple shape, very simple background with only a few large objects`
- Tags: `chibi` is too strong; try `toon (style), simple background, solid oval eyes` (all unverified) and test - tag vocabulary is weak for this family; prefer natural-language models.
- Coloring-book fit: ages 3-6; the safest choice for the youngest buyers.

**H. Webtoon / manhwa (vertical-scroll digital comics)**
- LINE: thin, crisp, uniform digital line; sharp angular chins and jaws; often coloured line.
- EYES: narrower and more realistic than Japanese styles, sharp outer corners, detailed lashes, glossy gradient irises.
- HAIR: sleek sheets of hair with gradient shine rather than clump outlines.
- PROPORTIONS: 7.5-9 heads, very long legs, broad shoulders (male), small faces, fashion-illustration feel.
- FINISH: full colour, soft airbrush gradients, glow effects, minimal screentone, 3D-assisted backgrounds.
- Prompt: `modern digital webcomic style: crisp thin uniform outlines, tall fashionable characters about 8 heads tall, sharp refined facial features with narrow detailed eyes, sleek glossy hair`
- Tags: no reliable universal tag (unverified); describe features instead: `tall, long legs, sharp jawline`.
- Coloring-book fit: teens/adults (fashion, romance, fantasy costumes). Much of this look lives in colour, so line-only pages can look empty - add costume and pattern detail.

**I. Flat-design modern illustration**
- LINE: none, or one constant-width outline; geometric shapes; faces minimal.
- EYES: dots or simple ovals; sometimes no facial detail.
- HAIR: one flat shape.
- PROPORTIONS: free - often 4-6 heads with oversized limbs or tiny heads; consistent geometric logic.
- FINISH: 3-6 flat colours, no gradients (or one grain texture), strong negative space.
- Prompt: `modern flat vector illustration with anime-inspired faces: constant-width outline, simple geometric shapes, hair as one flat shape, dot eyes, limited palette of five flat colours, no gradients`
- Tags: `flat color, no lineart` (colour) or `lineart, simple background` (line version).
- Coloring-book fit: covers, title pages, icons, activity pages (mazes, spot-the-difference); as a coloring page it suits ages 3-6 when outlined.

### 3. Signature comparison table

| Family | Heads tall | Line | Eye height / face | Hair units | Typical closed regions per page* |
|---|---|---|---|---|---|
| Kawaii mascot | 1-2 | thick uniform | dots | 0-1 | 10-25 |
| Kodomo | 3-4 | bold uniform | 1/5-1/4 | 1-5 | 20-40 |
| Chibi / SD | 2-3 | medium-bold | 1/4-1/3 | 3-6 | 25-60 |
| Classic shonen | 4.5-7 | bold tapered | 1/6-1/5 | 5-9 | 60-150 |
| 1980s retro | 6-7.5 | medium | 1/5 | 6-12 | 80-200 |
| Modern 2020s TV | 6-7.5 | thin even | 1/4-1/3 | 10-20 + strands | 150-350 |
| Shojo | 7-8.5 | thin delicate | 1/4-1/3 | many strands | 200-500 |
| Webtoon / manhwa | 7.5-9 | thin crisp | 1/7-1/6 | sheets | 120-300 |
| Flat design | free | none / constant | dots | 1 | 15-60 |

*Region counts are working estimates [knowledge], not measured; measure ours with connected-components in the QC step and replace these numbers.

### 4. Which style for which age (coloring books)

| Age | Recommended families | Printed line weight (outer / inner) | Min region | Characters per page | Background |
|---|---|---|---|---|---|
| 3-5 | Kodomo, kawaii mascot, chibi | 2.5-4 pt / 2-3 pt | 12 mm | 1 (max 2) | 0-3 big objects |
| 6-10 | Classic shonen-adventure, simplified shojo, modern-simplified, chibi bonus pages | 1.5-2.5 pt / 1-1.5 pt | 5 mm | 1-3 | simple scene, clear horizon |
| Teens | Modern TV look, shojo, webtoon, shonen with detail | 0.75-1.5 pt / 0.5-1 pt | 2-3 mm | 1-4 | full scene |
| Adults | Detailed shojo, retro, ornate modern, pattern-heavy | 0.35-1 pt / 0.35-0.75 pt | 1 mm | any | dense, patterned |

Conversion: 1 pt = 8.33 px at 600 DPI (so 2 pt is about 17 px; 0.5 pt about 4 px). All numbers [knowledge]; validate with a printed proof. Enforce weight in post-processing (dilate/erode the 1-bit image) rather than hoping the model draws it.

Decision shortcut:
- Story for a mixed 4-9 family audience -> classic shonen-adventure body with kodomo simplicity (4.5-5 heads, bold line, 1-highlight eyes). 
- Same cast must appear for two age bands -> keep hair silhouette and costume, change only PROPORTIONS and LINE slots (chibi edition vs standard edition).
- Cover -> any family may use full FINISH (gradients, lighting); inside pages cancel FINISH.

### 5. Turning a colour style into a coloring page
Append this "line-art lock" after the style block (natural-language models):

```
Black-and-white coloring book page. Pure black outlines on a pure white background.
Every shape is a closed outline left completely empty inside for coloring.
No shading, no grey tones, no gradients, no screentone, no hatching, no solid black areas
except the pupils. Clean even line work, no sketch lines, no text, no border.
```

What survives the conversion per family: shonen (almost everything - it is line-driven), kodomo/chibi/mascot (everything), 1980s (shapes survive; replace cel-shadow edges with nothing, do not let the model draw shadow boundary lines), modern 2020s (loses iris gradients and glow - compensate with 2-3 clear highlight shapes in the eye), shojo (keep sparkles/flowers as outlined shapes), webtoon (loses most identity - add fashion detail), flat design (must add an outline).

Shadow-boundary lines are the commonest leftover: the model draws the edge of a cel shadow as a line. Add `do not draw shadow shapes or shadow outlines` when it appears.

### 6. Vocabulary: natural-language vs tag-based models

| Intent | Natural-language (Gemini image, FLUX.2 klein) | Tag-based (danbooru-trained SDXL families) |
|---|---|---|
| Era | "late-1990s hand-drawn TV animation look" | Animagine: `year 2005` style year tags [source]; `1990s (style)`, `retro artstyle` (unverified) |
| Modern | "contemporary 2020s TV animation, thin clean digital line" | `anime coloring`, Animagine `year 2023`; `anime screencap` (unverified) |
| Proportion | "about 2.5 heads tall, large head, stubby limbs" | `chibi`, `full body` |
| Line art | the line-art lock in section 5 | `lineart, monochrome, greyscale, white background, simple background` |
| Flat colour | "flat colours, no gradients" | `flat color` |
| Eyes | "large round eyes with one big white highlight" | `dot eyes`, `solid oval eyes`, `sparkling eyes`, `tareme` (droopy), `tsurime` (upturned), `long eyelashes` (all unverified per model) |
| Hair | "spiky hair drawn as six large pointed clumps" | `spiked hair, short hair, ahoge, hime cut, twintails` |
| Line weight | "bold outline, heavier on the outer contour" | weak control; try `thick outlines` (unverified) and fix in post |
| Quality | none needed; describe medium ("clean professional ink line art") | model-specific: Animagine XL 4.0 ends with `masterpiece, high score, great score, absurdres` |
| Negatives | restate as positives; klein distilled runs at guidance 1.0 so a negative prompt has no effect | real negative prompt: `lowres, bad anatomy, bad hands, text, watermark, signature, blurry, ...`; for a children's book also add `nsfw, sensitive, explicit` |
| Count | "exactly two children: a boy on the left ..., a girl on the right ..." | `1boy, 1girl` first in the prompt |

Tag-model order (Animagine XL 4.0): subject count -> (character, series - we leave these EMPTY for originality) -> rating (`safe`) -> everything else -> quality tags last; CFG 4-7, 25-28 steps, Euler a, 1024x1024 / 832x1216. [source]

Important limits of tag-based anime checkpoints for this project:
- They are trained on fan-art boards, so they know existing characters and artists by name; an unlucky tag combination can drift toward a known character. Never put names in; inspect outputs for resemblance. [knowledge]
- The same boards contain adult material. For a children's product always include the `safe` rating tag (Animagine XL 4.0 ratings: safe / sensitive / nsfw / explicit [source]), put the other ratings in the negative prompt, and reject any page with revealing clothing or suggestive posing at QC. [knowledge]
- SDXL-class models on a 4-core CPU runner are feasible but slow, and 8 GB local RAM is too tight; treat them as an optional experiment, not the main pipeline. [knowledge, unverified timing]
- Licences vary by release (rule 13); of the families named here only Animagine XL 4.0 is cleared for a paid book.

Words that work poorly everywhere: "anime style" alone (gives the model's average, usually glossy modern colour), "manga style" (may add panels, screentone, Japanese text), "cute" without proportions, and any point/pixel measure for line thickness.

### 7. Style-block template and worked example
```
STYLE: <family description, name-free, 1 sentence>.
LINE: <weight + uniform/tapered + contour rule>.
FACES: <eye size/shape/highlights; nose; mouth>.
HAIR: <clump count and shape>.
BODY: <N heads tall; limb and hand notes>.
<line-art lock OR colour finish>
```
Example for a 6-10 story book (classic shonen-adventure, simplified):
```
STYLE: classic late-1990s action-adventure manga look, clean modern digital line art.
LINE: bold black outlines, heavier on the outer contour of each character, slightly thinner inside.
FACES: medium-large angular eyes with one white highlight and solid black pupils, thick eyebrows, small simple nose, wide expressive mouth.
HAIR: each hairstyle drawn as 5 to 8 large clumps, no individual strands.
BODY: children about 5 heads tall with slightly large hands and feet.
+ line-art lock (section 5)
```
Chibi edition of the same cast: change BODY to "about 2.5 heads tall, very large head, stubby limbs, mitten hands", FACES to "big simple oval eyes, no nose", HAIR to "3 to 5 clumps"; keep everything else.

### 8. Research method for a style you do not know yet
1. Collect 5-10 varied examples of the family (different creators, so you extract the family, not one person's hand).
2. Fill the five slots for each; keep only traits present in most examples.
3. Write the style block; generate one single-character test; compare slot by slot; change ONE slot's wording per retry.
4. Record the winning block and the failed wordings in the project's tested-prompts log; mark rules here [tested] once proven.

## Pitfalls
- **Style drift across a book**: eyes get more detailed or lines thinner from page to page. Cause: reworded style block or letting scene text describe style. Fix: verbatim block; scene text describes only who/what/where.
- **Decade word brings grain, sepia or 4:3 frame**: add "clean modern digital line art, plain white background"; in tag models drop `retro artstyle` and keep only the decade tag, or the reverse, and compare.
- **"Manga" produces panels, speech bubbles, pseudo-Japanese text, screentone**: say "single full-page illustration, no panels, no text" and avoid the bare word manga for inside pages.
- **Chibi requested but output is a normal child**: the model ignored the word; give the head count and "head as wide as the body". Opposite failure: `chibi` tag turning a kodomo page into 2-head figures - use head counts instead.
- **Modern look collapses in line art**: thin lines + empty irises look unfinished. Add explicit eye highlight shapes and slightly heavier outer contour.
- **Shojo/modern detail under-prints**: lines under about 0.35 pt (3 px at 600 DPI) break up after 1-bit thresholding; thicken in post or pick a bolder family.
- **Too hard for the age**: test by counting closed regions and measuring the smallest ones; if a 3-5 page has more than ~40 regions or many under 12 mm, simplify the style, not just the scene.
- **Accidental known character**: generic style + distinctive real-world costume/hair/colours. Compare outputs against our own character sheets only; change two or more distinctive attributes if something looks familiar.
- **Attribute leakage looks like a style problem**: on klein, 3+ characters swap hair or outfits regardless of style [tested]; reduce cast or composite, do not keep rewording the style block.
- **Quality tags in natural-language prompts**: "masterpiece, best quality, 8k" can push toward glossy rendered colour and fight the line-art lock; leave them out.
- **Mixing two families in one sentence** ("chibi shojo retro webtoon") gives the model's average. Choose one base family and borrow at most one slot from another.
- **Licence assumption**: "open weights" is not the same as "commercial OK" (klein 9B is non-commercial; NoobAI-XL forbids commercialization; Illustrious requires open derivatives).

## Sources
- https://huggingface.co/black-forest-labs/FLUX.2-klein-4B — klein 4B is Apache-2.0 and stated as available for commercial use (card also references BFL usage policy); distilled, example uses guidance 1.0 and 4 steps; prompt style strongly affects adherence — licence: Apache-2.0 — checked 2026-11-29
- https://huggingface.co/black-forest-labs/FLUX.2-klein-9B — official card: klein 9B falls under the FLUX Non-Commercial License, non-commercial use only — checked 2026-11-29
- https://huggingface.co/cagliostrolab/animagine-xl-4.0 — tag order, quality/score tags, `year N` era tags, negative prompt, CFG/steps/sampler/resolutions — licence: CreativeML Open RAIL++-M, commercial use permitted with licence-copy and notice conditions — checked 2026-11-29
- https://huggingface.co/Laxhar/noobai-XL-1.0 — licence: fair-ai-public-license-1.0-sd plus added terms; card prohibits any commercialization (model, derivatives and model-generated products) and requires derivatives to be open-sourced; date tags old/early/mid/recent/newest (newest = 2021-2024) — NOT usable for our books — card opened, checked 2026-11-29
- https://huggingface.co/OnomaAIResearch/Illustrious-xl-early-release-v0 — licence: fair-ai-public-license-1.0-sd; card calls v0.1 a research base, discourages monetization/closed-source use, requires derivatives to be open with recipes shared; status of generated images for sale not stated (unverified) — card opened, checked 2026-11-29
- https://civitai.com/articles/25464/common-style-tags-recognized-by-illustrious-anima-and-other-danbooru-based-models — decade tags `1980s (style)`, `1990s (style)`, `2000s (style)` and broad `retro artstyle`; decade tag usually preferable; older decades weaker — (unverified) page returned 403 twice, content from search summary only; the two tags `1990s (style)` + `retro artstyle` were additionally seen as LoRA trigger words on model-hosting sites — checked 2026-11-29
- https://tips.clip-studio.com/en-us/articles/4863 and https://en.wikipedia.org/wiki/Chibi_(style) — chibi about 2-3 heads (extreme ~1.75); average anime figure quoted as 6-7 or 7-8 heads — via search summary only, pages not opened (unverified) — checked 2026-11-29
- Unverified in this file (general craft knowledge, needs our own tests): all printed line-weight and minimum-region numbers, region-count estimates, individual danbooru tag names other than the decade/year tags (`thick outlines`, `toon (style)`, `anime screenshot`/`anime screencap`, eye-shape tags, `blush stickers`, `no lineart`), webtoon tag support, SDXL-on-CPU feasibility.
