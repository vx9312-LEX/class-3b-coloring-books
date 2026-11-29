# Hands, Poses, Action, Interactions, Camera Angles and Motion Effects
Tags: hands, fingers, gesture, line of action, dynamic pose, contrapposto, basketball, running, jumping, dribble, jump shot, handshake, hug, high-five, pass, two characters, interaction, camera angle, low angle, high angle, over the shoulder, birds-eye, foreshortening, speed lines, focus lines, impact burst, motion effects, prompt wording, failure modes, extra fingers, role swap
Read this when: a page needs a character doing something (not just standing), two characters touching or exchanging an object, a non-eye-level camera, or manga motion effects, and you must decide the pose, the prompt wording and the QC checks.
Level: 3

## Rules (the short version)
1. Decide the pose as ONE verb + ONE line of action before writing the prompt ("leaps up for a shot, body one long C-curve"); a pose you cannot say in one sentence will not generate cleanly. [knowledge]
2. Show at most 2 fully visible hands per page whenever the story allows; every extra visible hand is an extra chance of a reject. [knowledge]
3. Give every visible hand a job and name it: "right hand holds the ball against his hip", "left hand waves, open palm". Unassigned hands are where extra fingers and melted shapes appear. [knowledge]
4. Prefer the safe hand list (fist, open palm facing camera, mitten grip around a large object, hand on hip, hands behind back, hand in pocket) over delicate finger poses (pointing at camera, peace sign, interlaced fingers, holding thin objects). [knowledge]
5. Bind each prop and each emotion to a character by position AND by appearance in the same sentence ("the boy on the LEFT with the spiky hair and headband holds the basketball and grins"); never list characters first and actions later. [tested]
6. For a contact interaction (handshake, hug, high-five, pass) describe the contact point once, as a single shared object: "their two right hands clasp in the centre of the picture" - not one action per character. [knowledge]
7. Keep interaction pages to exactly 2 characters and say so twice ("exactly two children ... no other people"); 3+ characters on klein gives duplicates, hybrids and role swaps. [tested]
8. Tilt shoulders and hips in opposite directions and put the weight on one leg for any standing pose; parallel shoulders/hips reads as a stiff mannequin. [knowledge]
9. For sports, draw the frame just BEFORE or just AFTER contact (ball leaving the fingertips, foot about to land), not the mid-contact instant - those are the clearest silhouettes and the easiest for the model. [knowledge]
10. Feet off the ground need a ground cue: a small oval shadow outline or a ground line beneath the figure, otherwise a jump reads as floating or as standing. [knowledge]
11. Pick the camera by story purpose (table in Details): low angle = power/triumph, high angle = small/worried, over-shoulder = conversation/facing a challenge, birds-eye = layout/teamwork, eye-level = default calm. Use at most one non-eye-level angle per 3-4 pages. [knowledge]
12. Name the camera in plain photographic words at the START of the prompt ("low-angle shot looking up from the floor") and add one consequence the model can draw ("we see the underside of the hoop above him"). [source]
13. Motion effects for colouring pages: 5-12 long open lines, never dense hatching, never filled black; they must leave colourable regions bigger than ~3 mm at print size. [knowledge]
14. If a generator gives dense/grey speed lines, generate the page WITHOUT effects and add them in code (OpenCV/Pillow line drawing, see snippet) - deterministic, pure 1-bit, free. [knowledge]
15. Check silhouette first in QC: fill the character black mentally (or by threshold) - if the action is not readable from the outline alone, re-pose with limbs away from the torso. [knowledge]
16. Count on every interaction page before accepting: heads, arms per character (2), hands (<= 2 per character), fingers per visible hand (4 + thumb), balls/props (exactly the number asked). [tested]
17. Fix one bad hand by cropping/re-editing that region with a reference-edit model or by hiding it (sleeve, prop, frame edge) rather than re-rolling a whole 35-60 min page. [knowledge]

## Details

### 1. Hands: simple construction (for judging and for code-drawn fixes)
Proportions that make a hand look right in a child/anime style [knowledge]:
- Hand length (wrist to middle fingertip) is about the height of the face from chin to hairline; chibi/young-kid styles go down to ~2/3 of that.
- Palm is a slightly tapered square "mitten box"; fingers are about as long as the palm; the middle finger is longest, ring and index nearly equal, little finger ends near the last joint of the ring finger.
- Thumb starts low on the side of the palm (near the wrist), on a wedge, and reaches roughly the middle of the index finger's first segment.
- Knuckles lie on an arc, not a straight line; fingertips also form an arc.
- Build order: (1) mitten shape for palm + four fingers as one mass, (2) thumb wedge, (3) split the mitten into fingers with 3 lines, (4) only then joints/nails. For colouring pages stop at step 3: no knuckle wrinkles, no nails, at most one short crease line.
- Children's hands: shorter, rounder fingers, softer taper, no visible tendons.

QC reading: a correct hand passes when the mitten shape is right even if details are simple. Reject when: finger count is not 4 + thumb, two thumbs, thumb on the wrong side for the arm it belongs to (left/right swap), fingers of two characters fused, a hand with no arm, or a third arm.

### 2. Safe / risky hand poses for image models
| Pose | Risk | Notes and prompt wording |
|---|---|---|
| Closed fist (cheer, running) | low | "fists clenched", "pumping one fist in the air" |
| Open palm facing camera (wave, stop, high-five) | low-medium | "waving with an open hand, five fingers spread"; big and frontal is easier than small and angled |
| Mitten grip on a LARGE object (ball, book, backpack strap) | low | object hides most fingers: "holds the basketball with both hands against his chest" |
| Hand on hip / hands behind back / hand in pocket | low | hides fingers completely; good default for the non-acting hand |
| Arms crossed | medium | hands mostly hidden but arms can merge; say "arms folded across the chest" |
| Thumbs-up | medium | usually fine one-handed, frontal; check thumb side |
| Hand resting on another's shoulder | medium | say whose hand and whose shoulder with left/right position |
| Pointing | medium-high | point sideways across the picture, not at the camera (foreshortened finger fails) |
| Holding thin objects (pencil, whistle, spoon) | high | make the object bigger or put it on a table / around the neck |
| Interlaced fingers, praying hands, counting on fingers, peace sign | high | avoid; replace with fists or open palms |
| Handshake / holding hands | high | see section 6; frame wide enough that the clasp is small, or frame so tight it is the only subject |
| Small background hands (crowd) | high | crop crowds at the chest, or show them from behind with arms raised as simple shapes |

Hide/simplify toolkit [knowledge]: long sleeves over the knuckles; wristbands/gloves (a glove turns a hand into a simple shape); hand behind the head, behind the back, in a pocket, behind a prop, behind the other character, or cut by the frame edge ("framed from the waist up, hands out of frame" for dialogue pages); smaller figure in a wide shot with "simple mitten-like hands" for distant characters only.

Wording that helps: "each hand has five fingers" can help on Gemini; on klein, long negative-style lists ("no extra fingers, no deformed hands") tend to be ignored or to pull the concept in - describe the correct pose instead. [knowledge, unverified per model - A/B it when it matters] Official Gemini guidance is to phrase prompts positively (say what is present). [source]

### 3. Gesture and line of action
- The line of action is one continuous curve from head through spine to the weight-bearing or leading foot. Use only a straight, a C-curve or an S-curve (Proko's rule; line-of-action.com is stricter and says the main line should be a simple curve, not an S or squiggle - so prefer C when in doubt). [source] C = a single strong push/lean/stretch (jump, throw, reaching, bowing, sadness slump). S = relaxed standing or twisting (contrapposto, turning to look back, dribbling with a twist). Straight = rigid/at attention/shock. [knowledge]
- Opposing tilts: when weight is on one leg, that hip rises and the shoulder on the same side drops; chest and pelvis tilt opposite ways. [knowledge - classic contrapposto; not found on the cited pages] In prompts: "weight on her left leg, right knee relaxed, shoulders tilted".
- Stretch vs pinch: one side of the torso stretches (long smooth curve), the other pinches (short, folded). Asymmetry = life. [knowledge]
- Exaggerate: push the lean 10-20 degrees beyond what feels natural; AI models regress toward upright neutral poses, so prompts need stronger words ("leaning far forward", "fully stretched", "mid-air") than the pose you actually want. [knowledge]
- Head leads: the head tilts/turns toward the intention (the hoop, the friend, the ball) slightly before the body. Eye direction must be stated: "looking up at the hoop", "looking at each other". [knowledge]
- Balance: for a standing pose a vertical from the pit of the neck falls over the supporting foot (or between both feet). Off-balance = moving. Use that deliberately: running and jumping figures SHOULD be off balance. [knowledge]
- Clear silhouette: arms away from the torso, gap between the legs, prop outside the body outline, no limb pointing straight at the camera unless foreshortening is the point. [knowledge]

Emotion through pose (for children's story pages) [knowledge]:
| Emotion | Line of action | Body cues |
|---|---|---|
| Joy/triumph | open C, bending backward | arms up in a V, fists, chin up, feet off the ground |
| Determination | forward lean, straight-ish | low centre, knees bent, fists, brow down |
| Sadness | closed C, bending forward | shoulders dropped, head down, arms close, toes in |
| Shyness | small S | one hand behind the head or holding the other arm, weight shifted back |
| Surprise | straight, leaning back | arms out, fingers spread, wide stance |
| Encouraging a friend | lean toward the other | open palm on shoulder or thumbs-up, head tilted |

### 4. Dynamic poses: making them work in a generator
Prompt skeleton for one acting character (order matters - camera and action first, appearance after):
```
[camera/framing]. [character tag + 2-3 identity anchors] [ACTION VERB phrase with body parts],
[line of action phrase], [left hand job], [right hand job], [legs], [gaze + expression].
[ground cue]. [setting, simple]. [style block: clean black line art colouring page ...].
```
Example (original characters, klein or Gemini):
```
Low-angle full-body shot. A 10-year-old boy with spiky hair and a headband leaps high toward a
basketball hoop, body stretched in one long curve, right arm fully extended above his head with
the ball just leaving his fingertips, left arm bent at his side with a closed fist, knees tucked,
looking up at the hoop with a big open-mouth grin. Both feet clearly off the floor, small oval
shadow outline on the floor below him. Simple gym background with few lines. Black and white
line art colouring page, clean bold outlines, pure white fills, no shading, no grey.
```
Rules of thumb [knowledge]:
- One main action per character. "Runs while waving and looking back and holding a bag" = soup.
- State left/right as picture-left/picture-right for positions ("on the left side of the picture"), and as the character's own side only for hands, and never both in one clause.
- Full-body action needs "full-body shot, head to shoes visible, feet inside the frame" - otherwise the model crops at the knees and the action dies.
- Portrait pages (8.5 x 11): vertical actions (jump, shot, reaching up) fill the page naturally; horizontal actions (sprint, pass) need a diagonal: "running diagonally toward the lower-left corner".
- Diagonals = energy; horizontals/verticals = calm. Tilt the ground line 5-10 degrees only on climax pages. [knowledge]

### 5. Sports and action cookbook
Pick the key frame, then copy the body description. All [knowledge]; basketball items match real technique in simplified form.

| Action | Best key frame | Body description to put in the prompt | Typical failure |
|---|---|---|---|
| Dribble | ball at the top of the bounce, just under the palm | knees bent, back leaning forward, one open hand above the ball (ball NOT touching), other arm out for balance, eyes forward | ball glued to the hand or a second ball on the floor |
| Jump shot | release: ball just above the fingertips | shooting arm straight up with wrist bent forward, guide hand open beside it, toes pointing down, body slightly arched | both hands on the ball like a chest pass; feet on the floor |
| Layup | one knee up, one arm up | "one knee raised high, opposite leg straight, one arm reaching up with the ball on the palm" | two knees up / extra leg |
| Chest pass | arms just extended, ball 1 ball-width in front of the hands | both arms straight out at chest height, palms out, stepping forward on one foot | ball vanishes or is duplicated |
| Catch | ball one ball-width from open hands | hands open, fingers spread, eyes on the ball, knees soft | hands fused into the ball |
| Defence stance | static | wide feet, low hips, both arms out wide with open palms | reads as "surprised" - add "focused frown" |
| Running/sprint | contact-free "flight" frame | body leaning forward 15-20 degrees, opposite arm and leg forward (right arm with left leg), elbows bent ~90 degrees, fists, back foot kicked up | same-side arm and leg forward (robot walk); both feet flat |
| Jumping for joy | apex | knees bent back or tucked, arms in a V, fists, hair and clothes lifted upward, shadow oval below | standing with arms up - add "high in the air, feet far above the ground" |
| Falling/tripping | body diagonal | arms forward, one foot caught, ball rolling away with 2-3 arc lines | looks like lying down - keep one foot touching the floor |
| Tired/resting | static | hands on knees, bent forward, sweat drops, mouth open | fine - low risk |

Ball rules: say "one basketball" and where it is relative to a hand ("one ball-width above his right hand"); describe the seam pattern once ("basketball with curved seam lines") or you may get a volleyball/soccer pattern [tested: scene 02 produced a volleyball-like ball]; QC must count balls. A ball in flight gets 2-3 short arc lines behind it and nothing else.

Secondary motion sells the action cheaply: hair, shirt hem, shoelaces, headband tails trail opposite to the movement; add "hair and shirt blown back by the movement". [knowledge]

### 6. Two-character interactions
General recipe [tested for binding; knowledge for the rest]:
1. Fix positions: "On the LEFT: ... On the RIGHT: ..." one paragraph each, each paragraph containing identity anchors + action + prop + emotion together. Role swaps (scene 09: the wrong child hugged the ball and looked sad) come from separating identity from action.
2. Then ONE sentence for the shared contact, naming the meeting point in the frame.
3. Then counts: "exactly two children, each with two arms, no other people, no background figures".
4. Make the two silhouettes different (height, hair shape, clothing) so attributes cannot blend; a hybrid third character (scene 10) is a sign the descriptions were too similar or too many people were requested.
5. With reference-editing models, pass one reference image per character and refer to them explicitly ("the boy from image 1 on the left, the girl from image 2 on the right"). Google's Nano Banana Pro tips say it can keep multiple characters consistent even together in a group and accepts several input images (6 to 14, varies by surface), but also that consistency across edits may vary and blending can leave artifacts - always QC. [source] Whether the Gemini reached through Figma is that model, and how many references it accepts there, is (unverified).

| Interaction | Camera/framing that works | Contact wording | Safer alternative |
|---|---|---|---|
| Handshake | side view, both in profile, waist-up or full body | "their right hands meet in a single firm handshake in the centre, between them" | fist bump (two fists touching - far more reliable) |
| High-five | side view or slight low angle, arms up | "each raises one arm; their two open palms slap together above their heads, small star burst at the contact" | palms 1 cm apart "about to high-five" with burst lines |
| Hug | 3/4 view, one face visible, other seen partly from behind | "she wraps both arms around his shoulders; his arms around her back; her chin on his shoulder; her hands hidden behind his back" | side hug: one arm around the shoulder, both facing the camera |
| Passing a ball | wide side view, ball in the air between them | "the ball is in mid-air halfway between them, three short arc lines behind it; left child's arms extended after the throw, right child's hands open ready to catch" | handing the ball over: both hold the same ball, one from each side |
| Helping someone up | high-ish angle, one standing, one on the floor | "he reaches down with one hand; she grabs his forearm" (forearm grip hides fingers) | standing child offers an open hand, the other has not taken it yet |
| Talking | over-the-shoulder or two-shot waist-up | no contact; give each a different hand job | - |
| Comforting | eye level, seated side by side | "one hand resting flat on the friend's shoulder" | sitting close, offering a water bottle |
| Team huddle (3+) | birds-eye or from behind | avoid on klein; on Gemini use "seen from above, heads together in a circle, arms over each other's shoulders" | split into two pages or use backs to camera |

Staging rules [knowledge]: leave eye-lines unobstructed; overlap the two figures by no more than ~20% unless hugging; the character the page is about faces the camera more (3/4 front), the partner can be 3/4 back; keep heads at different heights for rhythm; "almost touching" frames (hands about to meet + small burst) read just as clearly to children and fail far less.

Fallback when contact keeps failing after 2 tries: (a) generate each character separately in the matching pose on white and composite in Pillow, hiding the join behind a burst or the prop; or (b) switch model (Gemini for the hard page, klein for the easy ones); or (c) rewrite the beat as the moment before contact.

### 7. Camera angles and when each helps the story
| Angle | Prompt wording | What it tells the reader | Use for | Cost/risk |
|---|---|---|---|---|
| Eye level | "eye-level medium shot" | neutral, friendly, equal | most pages, dialogue, introductions | none; default |
| Low angle (worm's-eye when extreme) | "low-angle shot looking up at ..., camera near the floor" | power, triumph, big challenge, tall opponent/hoop | the winning shot, the hero stands up again, a scary-tall rival | chin/nostril distortion; head becomes small - say "face still clearly visible" |
| High angle | "high-angle shot looking down at ..." | small, lonely, worried, or cute | after a loss, feeling left out, a small pet | big head/small feet; fine in child style |
| Birds-eye/top-down | "birds-eye view from directly above" | layout, plan, teamwork, pattern | court map, huddle, lying on the grass | faces lost - top of heads only; hair identity must be strong |
| Over the shoulder | "over-the-shoulder shot from behind [A], who is seen from the back in the left foreground; [B] faces us" | relationship, confrontation, listening, facing a goal | coach talk, apology, facing the hoop before a free throw | the foreground person may turn to face the camera - say "we see only the back of the head and one shoulder" |
| Dutch tilt | "the whole picture tilted about 10 degrees" | tension, chaos, speed | one climax page at most | looks like an error if overused |
| Close-up | "close-up of the face, head and shoulders only" | emotion beat | decision, tears, grin | no hands - good hand-free page |
| Wide/establishing | "wide shot, small figures, whole gym visible" | place, scale, calm | first page of a chapter | tiny faces and hands degrade; keep figures >= 1/3 page height for colouring |
| Insert/detail | "close-up of two shoes on the free-throw line" | focus on an object | tied laces, the ball on the rim, a note | very reliable, easy to colour |

Sequencing [knowledge]: vary shot size page to page (wide -> medium -> close) more than you vary angle; build to the single most extreme angle at the climax; return to eye level for the ending. For a 25-30 page colouring book aim roughly for 60% eye-level, 15% close-up/insert, 10% low, 10% high/birds-eye, 5% over-shoulder, and count hand-free pages as a budget saver.

Foreshortening (a fist or foot coming at the camera) is the highest-impact and highest-risk device: allow it on at most 1-2 pages, on Gemini rather than klein, and word it by size: "his open hand reaches toward the camera and appears very large in the foreground; his body is smaller behind it". [knowledge]

Model notes: official Gemini guidance says to steer the camera with photographic/cinematic terms and gives low-angle perspective as an example, and to be specific. [source] Writing full sentences instead of keyword lists is a sensible habit but is not stated on the cited page (unverified). FLUX.2 klein's own card warns that prompt following depends heavily on prompting style [source] - on klein keep the camera phrase first and short, and expect high/low angles to be milder than asked. [knowledge]

### 8. Manga motion effects for line art
Vocabulary [source for purpose; knowledge for numbers]:
- Speed lines (parallel): lines along the direction of travel, behind the moving thing. Closer and more numerous = faster; evenly spaced equal lines read as steady speed. [source]
- Focus/concentration lines (radial): lines converging on a point to pull the eye to a face or object; also used for shock or a big moment. [source]
- Impact burst: a spiky star shape or short radial ticks at a contact point (high-five, ball hitting the rim, foot stomp).
- Arc/trail lines: 2-3 curved lines following the path of a ball, arm or leg.
- Small effects: dust puffs at the feet, sweat drops, sparkle stars, "whoosh" curls, emotion marks.

Colouring-book adaptation [knowledge]:
| Effect | Normal manga | Colouring-page version |
|---|---|---|
| Speed lines | 30-100 fine tapered lines, often to solid black | 5-12 lines, 2-3 lengths mixed, same weight as secondary line art, gaps >= 3 mm at print size, never crossing the character |
| Focus lines | dense ring to the frame edge | 12-24 lines in an outer ring only, inner 60-70% of the page left clean around the subject |
| Impact burst | black spiky flash | closed white star outline with 8-12 points (colourable shape) + 4-6 short ticks |
| Motion blur/afterimage | repeated ghost limbs | do NOT use - reads as extra limbs and fails QC; use arc lines |
| Screentone/gradients | common | forbidden (not 1-bit) |

Prompt wording: "a few simple manga speed lines behind him, long clean separate strokes, wide gaps, no hatching, no shading"; "small star-shaped impact burst outline where their hands meet"; "three curved motion lines following the ball". Ask for effects LAST in the prompt. If the output has more than ~15 lines, grey tone, or lines over the face, strip them in post or regenerate without effects and add by code.

Code-drawn effects (deterministic, 1-bit; run after line-art cleanup, before final threshold) [knowledge - this snippet has NEVER been executed (unverified); test on a blank page first. Note: R is the distance to the farthest corner, so with inner=0.62 and a centred subject on a portrait page the lines show only at the top, bottom and corners, none on the left/right sides - lower `inner` to ~0.45 if you want a full ring]:
```python
import numpy as np, cv2
def focus_lines(img, center, n=18, inner=0.62, weight=6, seed=7):
    """img: uint8 grayscale, white=255. Draws n radial lines from the frame edge inward,
    stopping at inner*R so the subject stays clean. weight in px (6 px ~ 0.25 mm at 600 DPI)."""
    h, w = img.shape; rng = np.random.default_rng(seed)
    R = float(np.hypot(max(center[0], w - center[0]), max(center[1], h - center[1])))
    for a in np.linspace(0, 2*np.pi, n, endpoint=False) + rng.uniform(-0.08, 0.08, n):
        r0 = R * (inner + rng.uniform(0.0, 0.12))
        p0 = (int(center[0] + r0*np.cos(a)), int(center[1] + r0*np.sin(a)))
        p1 = (int(center[0] + R*np.cos(a)),  int(center[1] + R*np.sin(a)))
        cv2.line(img, p0, p1, 0, weight, cv2.LINE_AA)
    return img
def speed_lines(img, box, n=8, angle_deg=0, weight=6, seed=7):
    """Parallel lines inside box=(x0,y0,x1,y1), a region BEHIND the mover that is empty."""
    x0, y0, x1, y1 = box; rng = np.random.default_rng(seed); t = np.deg2rad(angle_deg)
    for y in np.linspace(y0, y1, n):
        L = (x1 - x0) * rng.uniform(0.45, 1.0); xs = x0 + rng.uniform(0, (x1 - x0) - L)
        p0 = (int(xs), int(y)); p1 = (int(xs + L*np.cos(t)), int(y + L*np.sin(t)))
        cv2.line(img, p0, p1, 0, weight, cv2.LINE_AA)
    return img
```
To keep lines off the character: build a subject mask (threshold -> dilate 40-60 px at 600 DPI -> flood-fill from the corners to find the outside), draw effects on a separate white layer, then `out = np.where(mask_subject, page, np.minimum(page, fx))`. Re-threshold to 1-bit afterwards.

Placement rules [knowledge]: speed lines sit BEHIND the mover, on the side it came from, parallel to the path; the leading side stays empty so the figure has room to move into ("lead room": about 60% of the free space in front); focus-line centre = the face or the ball, never the page centre by default; one effect type per page.

### 9. Decision table: which model for which pose page
| Page type | First choice | Why |
|---|---|---|
| 1 character, simple action, <= 2 hands | FLUX.2 klein 4B on the runner | free, clean line art, enough adherence [tested] |
| 2 characters, no contact | klein with LEFT/RIGHT paragraphs + refs | works if silhouettes differ; QC for swaps [tested] |
| 2 characters with contact (hug, handshake, pass) | Gemini image (daily quota) | better multi-character adherence than klein in our pages [tested for adherence generally]; spend the limited daily quota here (exact daily number unverified) |
| 3+ characters, any action | Gemini, or split the scene, or composite single-character renders | klein duplicates/merges characters [tested] |
| Extreme angle/foreshortening | Gemini | klein softens angles [knowledge, unverified] |
| Effects only | code | deterministic, 1-bit |

## Pitfalls
- Role swap: prop/emotion ends up on the other character. Cause: identity and action in separate sentences. Fix: one paragraph per character with position + look + action + prop + emotion. [tested, scene 09]
- Duplicate or hybrid person: one character drawn twice or a blend of two. Cause: 3+ characters, similar descriptions, or a name repeated in several sentences on klein. Fix: fewer people, distinct silhouettes, "exactly two", mention each character in one paragraph only. [tested, scenes 02 and 10]
- Wrong ball type or two balls. Fix: "one basketball with curved seam lines", state its location once, count in QC. [tested, scene 02]
- Stiff "standing with arms up" instead of a jump: add feet-off-ground wording, shadow oval, tucked knees, lifted hair/clothes.
- Robot run: same-side arm and leg forward. State "right arm forward with left leg forward".
- Cropped feet/hands at the frame edge in an action shot: add "full body, head to shoes inside the frame, margin around the figure"; or outpaint/pad in post.
- Extra arm in hugs and high-fives: count arms per character; reduce to side hug or almost-touching frame.
- Left/right hand swap (thumb on the wrong side): only visible on open palms - check every open palm.
- Over-the-shoulder flips to both facing the camera: specify "back of the head and one shoulder only, face not visible".
- Low angle makes the face tiny or hidden: add "face clearly visible", or use a mild low angle ("camera at knee height").
- Speed lines turn into grey hatching after thresholding (blobs, moire): keep them few and thick, or draw by code.
- Motion ghosts read as extra limbs to both readers and QC: never ask for afterimages or motion blur.
- Prompt overload: camera + two characters + contact + effects + background detail in one klein prompt degrades everything. Drop the background to "plain" and add effects in post.
- Negative lists ("no extra fingers") are not a fix; pose simplification and hiding are. [knowledge]
- Unverified in this file: per-model behaviour of finger-count phrases, klein's handling of strong angles, every number that is not from a source (line counts, 3 mm gaps, 6 px weight, shot-mix percentages, lean angles, hand proportions - all craft judgement, never measured on our pages), and the never-run effects snippet - test on one page before relying on them.
- Commercial-use terms for Gemini images made through Figma have NOT been checked (unverified): read Google's and Figma's current terms before a Gemini page goes into a book for sale.

## Sources
- https://huggingface.co/black-forest-labs/FLUX.2-klein-4B — model card: unified text-to-image and multi-reference editing, 4-step distilled, limitation that prompt following depends on prompting style — licence Apache-2.0, commercial use allowed; card example uses 4 steps, guidance 1.0, 1024x1024 — checked 2026-11-29 (page read)
- https://huggingface.co/black-forest-labs/FLUX.2-klein-9B — the 9B klein model is under the FLUX Non-Commercial License: do NOT use it for the books — checked 2026-11-29 (page read)
- https://blog.google/products/gemini/image-generation-prompting-tips/ — Gemini app image tips (subject, composition, action, location, style); character consistency is a feature but "may not always get it right" — Gemini image is a hosted service, output use governed by Google's terms (via Figma: also Figma's terms; NOT checked, unverified) — checked 2026-11-29 (page read)
- https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-image-generation-best-practices — photographic/cinematic composition terms (low-angle example), describe what you want instead of what you don't, be specific; says nothing about reference images or character consistency — checked 2026-11-29 (page read)
- https://blog.google/products/gemini/prompting-tips-nano-banana-pro/ — multiple characters kept consistent even in a group; 6-14 input images depending on surface; consistency across edits may vary, blending can produce artifacts — checked 2026-11-29 (page read)
- https://www.proko.com/course-lesson/how-to-draw-gesture/notes — gesture: find the longest action line first; nothing more complex than C, S or straight — tutorial, not a tool — checked 2026-11-29 (page read)
- https://www.creativebloq.com/art/traditional-art/gesture-drawing — gesture drawing overview; page exists but the body could not be read, so it supports no specific claim here (unverified) — checked 2026-11-29
- https://line-of-action.com/article/gesture-basics-1-line-of-action/ — line of action runs down the spine, more curve = more force, find it in the first seconds, avoid S shapes and squiggles; does not cover shoulder/hip tilt — checked 2026-11-29 (page read)
- https://tips.clip-studio.com/en-us/articles/3372 — "Speed Effects with the Special Rule": more and closer lines = more speed, equal thickness and spacing = constant speed, converging lines pull the eye to a point — Clip Studio Paint is paid proprietary software; cited for concepts only, not required — checked 2026-11-29 (page read)
- https://help.clip-studio.com/en-us/manual_en/540_comic/Speed_lines_and_Focus_lines.htm — manual page on drawing speed and focus lines — concepts only — checked 2026-11-29 (page read)
- https://medibangpaint.com/en/use/2022/10/mangatutorialforbeginners13 — beginner focus/effect line tutorial — concepts only — checked 2026-11-29 (page read)
- Project log book2/pages/qc_log.md — scenes 02, 09, 10 failures (duplicate character, volleyball-like ball, role swap, hybrid extra character); single-character Kota sheet pass on klein — own tests
- OpenCV (Apache-2.0), NumPy (BSD-3-Clause), Pillow (MIT-CMU/HPND) — used for the code-drawn effects; all allow commercial use (licences from memory, not re-checked today)
