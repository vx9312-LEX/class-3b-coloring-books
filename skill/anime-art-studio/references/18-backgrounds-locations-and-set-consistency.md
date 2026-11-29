# Backgrounds, Locations and Set Consistency (the place as a designed, reusable asset)
Tags: background, location, setting, set design, location sheet, location bible, floor plan, landmark, empty plate, plate reuse, horizon, eye level, camera height, focal, vanishing point, one-point, two-point, three-point, scale chain, foot line, composite, classroom, corridor, gym, court, home, street, park, sky, clouds, trees, water, weather, time of day, sunset, prop sheet, basketball, hoop, desk, bench, blender, freestyle, 3d set, headless, gpl, cc0, mlsd, vanishing-line check, qc, a/b test
Read this when: a place appears on more than one page, a composite page needs an empty plate whose horizon and scale fit separately drawn figures, or a page came back with no background, a changed hoop / ball / bench, people in an "empty" place or a landmark on the wrong side.
Level: 4

## Rules (the short version)
1. Give every recurring place a location entry BEFORE any page is set there: id, floor plan with 3-5 landmarks, a 20-40 word block, named cameras, one approved empty plate per camera. Pages cite `location.id` + `cam`. [tested as a gap: 11 Book 2 pages, no two agree on the hoop, the ball or the bench; the entry itself is untested]
2. Paste the block word-for-word, first in the prompt, then the camera line (which landmark is left / right / centre), then one time-and-weather line. The block never says left or right; the camera line always does. [knowledge; "setting first" is tested in file 09 rule 14]
3. Read left and right off the floor plan, never from memory: a reverse camera swaps sides and loses everything behind it, so put landmarks on at least three sides and never mirror a plate to fake a reverse angle. [tested in code]
4. One level camera per plate, stored as three numbers: horizon (page fraction from the top), camera height (m), focal (page heights). [tested in code]
5. Default camera = the child's eye: 1.10 m for our 8-year-old cast, horizon at 0.40-0.45, focal 0.6-0.7 for plates. At focal 1.0 a portrait page sees only 21 degrees to each side and lost the door, the windows, the hoop and the bench in our test. [tested in code]
6. Foot-line rule: anything standing at foot line v is drawn `real height x (v - horizon) / camera height` page heights tall. It gives the x, y, h of `tools/composite.py`. [tested: two approved sheets on a code-drawn plate]
7. Size h on the whole cut-out, not on the body: hair, raised arms and a held ball are inside the box (Kota's crest makes his box about 1.2 x his body). [tested]
8. Draw the plate no heavier than the figures at their final size: 2 px lines on an 832 px plate matched our sheets; a 4 px plate made the tool thicken a figure shrunk to 47 % until its eyes filled in. [tested]
9. Keep the stage (foot lines 0.70-0.95) and the horizon band clear: at a child-eye camera every child's head sits on the horizon, exactly where fences, far walls and window rows collect. [tested as a problem: scene 09 and the composite test]
10. Check the scale chain by ratio on every plate and page: door 1.6 child heights, desk top 0.5, chair seat 0.3, hoop rim 2.0 and two balls wide, bench seat 0.34, adult woman 1.3. [source for body heights, rim, ball; knowledge for furniture] [tested as a problem: scene 08 rim about 1.4, scene 15 child as tall as the door]
11. Name a place with 5-9 big outline objects, make 3-5 of them landmarks, and simplify by distance: an object s metres big at d metres prints `222 x focal x s / d` mm tall; below the age band's smallest region, merge it or drop it. [knowledge]
12. Write time and weather as objects with sizes, never as moods: "a small half sun sitting on the horizon, no wider than the backboard". "Big setting sun" filled the page (scene 08); "sunset sky" became giant arcs (scene 10). [tested problem, untested fix]
13. Recurring props (ball, hoop, desk, bench, bag) get a one-object sheet and a verbatim block like characters, or are drawn by code and pasted as a layer. [tested problem: 6 balls, 6 seam patterns; code-drawn ball layer tested]
14. An empty plate must be empty: review it through the gate with `people_total` 0..0 and say what is empty ("the bench is empty, chairs pushed in"). [tested problem: scene 08; untested fix]
15. Run the vanishing-line check on the empty plate only (pass = within 0.03 of the stored horizon). It was within 0.003 on five code plates and wrong on pages with figures. [tested]
16. Pick the method from the decision table: code-drawn set + composite for 3+ characters, the approved plate as a reference image for single-generation pages, Blender when a place needs curves or many cameras. Typing the place afresh on every page is what failed. [knowledge; A/B planned]

## Details
"Tested" in this file means a scratch run on 2026-11-29 (numpy + OpenCV plates, two approved character sheets, `tools/composite.py`, `scripts/lineart.py`). No plate or composite page has passed the gate of file 17 yet, and no AI-drawn plate exists.

### 1. Evidence: what our pages did with the place
Read from the raw Book 2 images on 2026-11-29; "(log)" = also in `book2/pages/qc_log.md`.
| Scene | Place in the story | What the page shows of it | Setting fault |
|---|---|---|---|
| 01 | classroom | blank board with tray, two desks with chairs, a floor line | usable, but no door, window or clock: nothing fixes left and right for later pages |
| 02 | outdoor court | floor lines; a hoop cut by the page edge with no pole; volleyball-pattern ball (log) | wrong ball; hoop construction 1 |
| 03 | school yard | nothing: ten figures on white (log: no background) | accidental B0; the prompt gave the place six words |
| 06 | gym | a rim on a slab with a black bar (log); no floor, no wall | hoop construction 2; no gym |
| 08 | court at sunset | hoop on a pole with a strut, fence, trees, clouds, a sun disc filling the page, ten extra children (log: crowd, caused by a boilerplate "other classmates" sentence) | "empty" place populated; rim about 1.4 child heights; hoop construction 3 |
| 09 | bench by the court | backless plank bench, a mesh fence band right behind both heads, trees | fence = texture field at head height |
| 10 | the same bench | a bench with a backrest; no fence, no hoop; large arcs (log: odd arch shapes) | landmark lost, bench redesigned, "sunset" turned into arcs |
| 12 | gym | a rim under a net canopy, one floor arc | hoop construction 4; no gym |
| 14 | gym | one floor line behind a sticker sheet | accidental B0 |
| 15 | gym doorway | open door and wall panels; the tall girl is about as tall as the door | scale chain broken (she should reach about 0.7 of it) |
| 21 | game-day gym | a floor grid and a crowd | no gym landmark |

Counts: 4 hoops in 4 constructions; 6 clearly visible balls with 6 seam patterns, none the standard one; the bench of scenes 09 and 10 (same spot, consecutive pages) is two benches; 18 of the 30 scenes are set in the gym and none of the 5 gym pages drawn shows a wall, a window or a stage. Each page typed its place afresh in 6-20 words.

### 2. The location bible (one entry per place used on 2+ pages)
Book 2 has five such places covering 28 of 30 scenes: classroom, yard, outdoor court, gym, park court. An entry holds:
- **Block** (20-40 words, camera-free): WHAT the place is made of and how each landmark is built. No left / right, no people words, no mood words.
- **Floor plan**: metres, x to the right, z away from the main camera, y up. 3-5 landmarks with a position and a height. Pick one naming object (board = classroom, hoop = court), one or two side-markers that sit on one side only (door wall vs window wall), one ground object for depth (bench, teacher's desk), and at least one landmark behind the main camera for the reverse view.
- **Cameras** (2-3, named A = main, B = reverse, C = side or corner): position, yaw, height, horizon, focal, the computed side of every landmark, one camera line in words, and the plate file.
- **Location sheet**: the empty B3 view from camera A, nothing else in the image (no labels, no second view: a multi-view sheet gets copied as a layout, the lesson of scene 03).
Making an entry: (1) write the plan and the block; (2) render the plan from each camera (section 5) and read off the `sides`; (3) bring the main view into the book's line style once (way 1 or 2 of section 7) and pass it through the gate as a page with nobody on it; (4) freeze it with model, seed and date. A changed block needs a new plate and the reverse; version both (v1, v2) like character blocks (file 12 section 2).
Proposed `story/locations.json` (nothing reads it yet; coordinates are those of our test set):
```json
{"COURT_OUT": {
  "block": "Outdoor school basketball court with painted lines: one hoop with a square backboard on a straight pole, a backless plank bench, a low two-rail fence around the court, and a two-storey school building with large square windows.",
  "landmarks": {"hoop": {"at": [0, 12.6], "top": 3.2, "prop": "HOOP"}, "bench": {"at": [-3.8, 14.8], "top": 0.43, "prop": "BENCH"},
                "fence": {"at": [0, 17], "top": 1.1}, "school": {"at": [-9, 26], "top": 7.0}, "gate": {"at": [5, -18], "top": 2.2}},
  "cams": {"A": {"at": [-0.8, 6.5], "yaw": 0, "height": 1.10, "horizon": 0.45, "focal": 0.70, "plate": "story/locations/COURT_OUT/A.png",
    "sides": {"hoop": "right", "bench": "left", "fence": "centre", "school": "left", "gate": "behind"},
    "line": "Seen from mid-court at a child's eye height, looking at the hoop end: the hoop stands right of centre, the bench on the left, the fence runs across the back, the school building rises behind the fence on the left."}},
  "stage": [0.70, 0.95], "sheet": "story/locations/COURT_OUT/sheet.png"}}
```
Deriving other views without moving anything: the plan is the truth and a camera is a point plus a direction on it; `side()` in section 5 fills `sides`. By hand: turn the plan until the camera looks up the page; landmarks within 30 degrees of the view axis are in frame, left of the axis is left on the page. Tested on a classroom plan (board wall, window wall, corridor wall with two doors, cubby shelf at the back):
| Camera | board | door | windows | teacher's desk | cubby shelf | rear door |
|---|---|---|---|---|---|---|
| A back row, looking at the board | centre | right | left | right | behind | off-page |
| B from the board, looking back | behind | off-page | right (rear ones) | off-page | centre | left |
| C back corner, turned 32 degrees | left | right | off-page | centre | off-page | off-page |
Within one beat keep the cameras on one side of the line between the two main characters, so each keeps its side of the page; switch to the reverse camera only when the story itself turns round (a new arrival, the view from the board). [knowledge]

Page spec (file 17 section 1) gains one field, and `setting` is assembled as block + camera line + time/weather line instead of being typed:
```json
"location": {"id": "COURT_OUT", "cam": "A", "level": "B2", "time": "evening", "weather": "clear", "must_show": ["hoop", "bench"]}
```
`level` is the B0-B3 ladder of file 05 section 3 (how MUCH place a page shows; this file fixes WHICH place and where its parts sit): B1 = 1-2 `must_show` landmarks, B2 = 3, B3 = everything the camera sees, B0 only on purpose. Consecutive pages in one place change camera or shot size (law 7).
Gate: `scene_gate.py` reads only the boolean `observed.setting_ok`. Fill this block in the review and derive the boolean from it:
```json
"setting_check": {"location": "COURT_OUT", "cam": "A", "seen": {"hoop": "right", "bench": "left", "fence": "centre"},
  "design_ok": {"hoop": true, "bench": true}, "invented": [], "people_in_plate": 0, "horizon_obs": 0.46,
  "ratios": {"rim_over_child": 2.0}, "time_weather_ok": true}
```
`setting_ok` is true only when every `must_show` landmark is seen, on the side the camera table gives, built as its prop sheet says; `invented` is empty (no second hoop, no extra door); the horizon is within 0.04; the ratios sit in the ranges of section 3; the time/weather objects are there. Proposed validator checks: the id exists, `must_show` is visible from that camera, the block appears verbatim in the prompt, and a composite page's boxes imply the plate's horizon (section 4).
Empty-plate prompt for an image model (untested; `tools/spec_v2.py` already appends its `EMPTY` sentence to background layers):
```
{block} {camera line} {time/weather line} The place is empty: no people, no animals; {the bench is empty / chairs pushed in / the door is closed}.
The lower third of the picture is open {ground} with only {two or three wide floor lines}, so characters can be added later. {the book's line-art style lock, file 07}
```

### 3. Set construction (beyond file 01 section 5)
A level camera needs three numbers. Focal is in page heights: 0.6-0.7 = wide, 1.0 = normal. A portrait page (832 x 1072) sees `atan(0.39 / focal)` to each side: 21 degrees at 1.0, 29 at 0.7, 33 at 0.6. An object s metres big at d metres is `focal x s / d` page heights big: our 3.2 m hoop was 0.17 at 13.6 m (too small to name the place) and 0.37 at 6.1 m. So keep the main landmark 4-7 m from the camera and cluster the landmarks like a stage set (hoop and bench 7.4 m apart did not fit one page; we moved the bench beside the pole). [tested in code]
| Camera | Height c | Horizon | Focal | The horizon cuts | Use |
|---|---|---|---|---|---|
| child eye, plate | 1.10 m | 0.40-0.45 | 0.6-0.7 | 8-year-old at the eyes, adult woman at the chest, door just above the handle | location sheet, B2 / B3 pages |
| child eye, figure shot | 1.10 m | 0.35-0.45 | 1.0 | same | B1 pages, 1-2 landmarks |
| seated child | 0.85 m | 0.40-0.48 | 0.7-1.0 | standing child at the chest | desk and bench scenes |
| low hero | 0.45 m | 0.62-0.72 | 0.7 | child at the knee | brave beats (still a level camera) |
| adult eye | 1.50 m | 0.30-0.38 | 0.7 | above every child's head | the teacher's view |
Things lower than the camera show their top face, things higher show their underside (we look up into the rim). Put the horizon on a third line, not across the middle (file 05).
Recipes (numbers checked against rendered plates):
- **One-point room** (camera faces a wall D metres away): far floor line at `horizon + focal x c / D`, ceiling at `horizon - focal x (room height - c) / D`, wall width `focal x room width / D` page heights. Classroom D 8.4, c 1.10, focal 0.60, horizon 0.42, 3 m high, 7 m wide: 0.499, 0.284 and 0.64 of the page width. Join the wall corners to the vanishing point (on the horizon, x 0.35-0.65) and run the lines to the page edges. A floor point d metres away lies at `horizon + focal x c / d`.
- **Two-point room or street corner** (camera turned by angle t from the wall direction): vanishing points at `0.5 - focal x (H/W) x tan t` and `0.5 + focal x (H/W) / tan t`, both on the horizon. t = 32 degrees, focal 0.6: 0.02 and 1.74 (measured 0.02 and 1.74). They are never closer than `2 x focal x H / W` page widths (1.5 widths at focal 0.6): two vanishing points inside the page mean fish-eye error.
- **Three-point** (camera tilted by p): third point `focal / tan p` page heights below (looking down) or above (looking up) the centre, and the horizon moves `focal x tan p`. Only for single-generation hero pages; composite plates stay level.
- **Street** = one-point with the road as depth axis: kerb and roof lines to the vanishing point; doors 2.05 m, one storey 3 m, lamp posts 5-8 m.
Scale chain against a child S = 1.27 m (WHO median at 8 years: boys 127.3 cm, girls 126.6). Use body height, not heads: our sheets run from about 3.7 heads (Kota) to 5.2 (Mina).
| Object | Real size | In child heights S | Heads of a 4.5-head child | Quick check |
|---|---|---|---|---|
| door / handle | 2.0-2.1 x 0.8-0.9 m / 1.0 m | 1.6 x 0.67 / 0.8 | 7.3 x 3 | head at 60 % of the door, handle at the shoulder |
| pupil desk top / chair seat | 0.59-0.64 / 0.35-0.38 m | 0.47-0.50 / 0.28-0.30 | 2.2 / 1.3 | hip / knee |
| teacher's desk | 0.72-0.76 m | 0.58 | 2.6 | lower ribs |
| board | lower edge 0.85, top 2.05 m, 3-3.6 m wide | 0.67 to 1.6 | 3 to 7.3 | lower edge at the chest, top = door top |
| window sill / ceiling | 0.9 / 2.7-3.0 m | 0.7 / 2.1-2.4 | 3.2 / 10 | sill at the chest |
| hoop rim | 2.44 m (8 ft, ages 7-8), 2.60 m (mini, under 10), 2.74 m (9 ft, ages 9-11), 3.05 m full size | 1.9 / 2.05 / 2.2 / 2.4 | 9 | two children tall |
| rim / ball / mini backboard | 0.45 / 0.22 / 1.2 x 0.9 m | 0.35 / 0.17 / 0.94 x 0.71 | 1.6 / 0.8 | rim = two balls; board almost one child wide |
| bench seat / low fence | 0.43 / 1.0-1.2 m | 0.34 / 0.8-0.95 | 1.5 / 4 | above the knee / chin |
| adult woman / man | 1.63 / 1.77 m | 1.28 / 1.39 | 5.8 / 6.3 | child's head at her chest |
Add two numbers to every character entry: `height_m` (skull top; Kota about 1.22, Mina 1.45) and `box` (cut-out height / body height on the sheet; Kota 1.20, Mina 1.05, by eye).

### 4. The foot-line rule (where a separately drawn figure goes)
A level camera puts the horizon through everything at camera height. For a thing standing on the ground at foot line `v`:
```
m = (v - horizon) / camera_height      page heights per metre at that depth
h = (z_top - z_low) * m                z_top / z_low = top / bottom of the cut-out above the ground, in metres
y = v - z_top * m                      x = u - aspect * h * (H / W) / 2      (u = centre line, aspect = cut-out width / height)
depth = focal / m                      metres from the camera; nearer layers are pasted later
```
| Foot line v (c 1.10, horizon 0.45) | 0.55 | 0.65 | 0.75 | 0.85 | 0.95 | 1.10 (feet off the page) |
|---|---|---|---|---|---|---|
| child 1.27 m: h | 0.12 | 0.23 | 0.35 | 0.46 | 0.58 | 0.75 |
| adult 1.63 m: h | 0.15 | 0.30 | 0.44 | 0.59 | 0.74 | 0.96 |
| depth at focal 0.7 | 7.7 m | 3.9 m | 2.6 m | 1.9 m | 1.5 m | 1.2 m |
Tested on court camera A (horizon 0.45, c 1.10, focal 0.70): Kota (u 0.30, v 0.86, box 1.46 m, aspect 0.438) gives x 0.146, y 0.316, h 0.544; Mina (u 0.64, v 0.76, box 1.52 m, aspect 0.402) gives x 0.529, y 0.332, h 0.428. On the code-drawn court both stand on the lines, the horizon passes through Kota's headband and Mina's shoulders, and the rim hangs about two Kota-bodies up. `compose` pastes layers in list order (later covers earlier): plate first, then far to near.
Box factors, z_top as a multiple of body height (estimates): standing 1.0 x `box`; both arms up 1.2-1.25; ball held overhead 1.3-1.4; jump: z_low 0.1-0.25; kneeling 0.7; crouching 0.6; sitting on the floor 0.55-0.6; on a 0.43 m bench: z_top about 0.43 m + 0.55 S, z_low 0.05-0.1 m.
Reverse check: two standing figures of equal real height imply a horizon `(h1 x v2 - h2 x v1) / (h1 - h2)`. The boxes typed for scene 3 in `scenes_v2.json` imply about 0.46 (box factors 1.35 and 1.15 assumed): an eye-level camera, while that spec says "low" and its background prompt names no horizon. Compute it before the background layer is drawn.
Limits: exact for a level camera only. Tilted low / high angle pages go to single generation; a composite page marked "low" is an eye-level view from a low height. `validate_specs.py` accepts h from 0.1 to 1.0: full-figure and knee-up layers fit, a prop layer below 0.1 (a ball on the floor is about 0.07) does not yet.
Figures and furniture: a figure that sits on, leans on or holds a set piece is drawn together with it as one figure layer, and the plate leaves that spot empty. A figure BEHIND a piece uses the sandwich: render the piece alone with the same camera and compose plate, figure, piece (tested: Kota behind the front desk, his shoes visible between its legs). Reuse a plate with `BOOK_DIR=book2 python tools/composite.py 3 --pick bg=<stem of the plate file in pages/raw>`.

### 5. Code: plate, landmark sides and figure boxes (run as written, 2026-11-29)
```python
import math, cv2, numpy as np
W, H = 832, 1072                                        # plate size = generation size (px)
def camera(x, z, yaw=0.0, hor=0.42, c=1.10, f=0.60):    # level camera: floor position (m), yaw (deg, 0 = looking along +z),
    return dict(x=x, z=z, a=math.radians(yaw), hor=hor, c=c, f=f)   # horizon (page fraction), height (m), focal (page heights)
def to_cam(p, k):                                       # world (x, y up, z) -> camera space (X right, Y up, Z forward)
    dx, dz = p[0] - k["x"], p[2] - k["z"]
    return (math.cos(k["a"]) * dx - math.sin(k["a"]) * dz, p[1], math.sin(k["a"]) * dx + math.cos(k["a"]) * dz)
def to_page(q, k):                                      # camera space -> page fractions (u from the left, v from the top)
    return (0.5 + k["f"] * (H / W) * q[0] / q[2], k["hor"] - k["f"] * (q[1] - k["c"]) / q[2])
def side(p, k):                                         # where a landmark sits for this camera
    q = to_cam(p, k)
    u = to_page(q, k)[0] if q[2] > 0.25 else None
    return "behind" if u is None else "off-page" if not 0 <= u <= 1 else "left" if u < 0.4 else "right" if u > 0.6 else "centre"
def box(x0, y0, z0, x1, y1, z1, k):                     # the faces of an axis-aligned box that face camera k
    P = lambda i, j, l: ((x0, x1)[i], (y0, y1)[j], (z0, z1)[l])
    F = [(k["x"] < x0, "000 001 011 010"), (k["x"] > x1, "100 101 111 110"), (k["c"] < y0, "000 100 101 001"),
         (k["c"] > y1, "010 110 111 011"), (k["z"] < z0, "000 100 110 010"), (k["z"] > z1, "001 101 111 011")]
    return [[P(*map(int, c)) for c in s.split()] for vis, s in F if vis]
def render(objs, k, lw=2, near=0.25):                   # objs: list of objects; object = list of faces; face = world points
    img, drawn = np.full((H, W), 255, np.uint8), []
    for faces in objs:
        fl = []
        for face in faces:
            q, out = [to_cam(p, k) for p in face], []
            for s, e in zip(q, q[1:] + q[:1]):          # clip the face at the near plane
                if s[2] >= near: out.append(s)
                if (s[2] >= near) != (e[2] >= near):
                    t = (near - s[2]) / (e[2] - s[2]); out.append(tuple(s[i] + t * (e[i] - s[i]) for i in range(3)))
            if len(out) >= 3:
                fl.append((max(p[2] for p in out), [(u * W, v * H) for u, v in (to_page(p, k) for p in out)]))
        if fl: drawn.append((max(d for d, _ in fl), fl))
    for _, fl in sorted(drawn, key=lambda t: -t[0]):    # painter's algorithm: far objects first, white fill hides what is behind
        for _, pts in sorted(fl, key=lambda t: -t[0]):
            ip = np.round(np.array(pts)).astype(np.int32)
            cv2.fillPoly(img, [ip], 255); cv2.polylines(img, [ip], True, 0, lw, cv2.LINE_AA)
    return img
def figure_box(u, foot, z_top, aspect, k, z_low=0.0):   # -> x, y, h for tools/composite.py (page fractions)
    m = (foot - k["hor"]) / k["c"]
    h = (z_top - z_low) * m
    return {"x": round(u - aspect * h * H / W / 2, 3), "y": round(foot - z_top * m, 3), "h": round(h, 3), "depth_m": round(k["f"] / m, 2)}
```
Use: `k = camera(3.5, 0.6)`; a room is one object of six wall quads listed first, then `box(4.6, 0, 7.3, 6.0, 0.74, 7.9, k)` for a teacher's desk, flat quads for board, door and windows; `cv2.imwrite("A.png", render(objs, k))`. Three classroom plates took 0.02 s. After `lineart.py clean` a plate measured 4.1-4.7 % ink, 0.02-0.03 sq in solid black, 23-28 colourable regions, 2-12 tiny ones, lines 2.9 pt by that tool (4 px lines measured 4.8 pt and 1.43 sq in of "solid black" from thin double-outlined parts). Limits: boxes and flat shapes only, so a plate looks like a diagram (file 15 section 12); one cheap upgrade to try is a single reference edit "redraw this exact empty place in our line style, keep every object where it is, add nothing". The test renderer itself is not in the repo.

### 6. Vocabulary cards: 5-9 outline "naming objects" per place
| Place | Naming objects (big closed outlines) | Landmark candidates | Empty-state words | Leave out |
|---|---|---|---|---|
| Classroom | board with chalk tray, teacher's desk, pupil desks with chairs, wall clock with a blank face, door, windows with one mullion, cubby shelf, globe, pot plant | board (front), door (corridor side), windows (other side), cubbies (back) | chairs pushed in, blank board, closed door | posters with writing, timetables, rows of small books |
| Corridor | receding row of doors, row of windows opposite, shoe cubbies, blank notice board, blank door plate, stair rail at the end, a bench | stairs (end), window side, door side | empty corridor, closed doors | floor tile grid, locker vents |
| Gym | wall-mounted hoop, a few wide court lines, wall bars, stage with a curtain, high windows, double doors, ball cart, bleacher steps | stage (one end), hoop (other end), doors (side), wall bars | empty bleachers, balls in the cart | floorboards, crowd, banners with text |
| Outdoor court | hoop on a pole, lane and circle lines, bench, post-and-rail fence, school building with one row of big panes per floor, round-crown tree, water tap | hoop, bench, school, gate | empty bench, empty court | chain-link mesh, gravel dots |
| Home | bed with pillow, desk with lamp, bookshelf with blank spines, window with curtains, rug, door, toy box; or table with chairs, sofa, fridge, blank picture frame | window, door, bed or sofa | made bed, empty chairs | wallpaper, floorboards |
| Street | house fronts with doors and windows, kerb line, crossing of 4-6 wide bars, street lamp, tree in a square, mailbox, blank sign, bicycle | corner shop front, crossing, lamp, big tree | empty pavement, parked bike | bricks, roof tiles, shop lettering |
| Park | path, bench, one big tree, scalloped bushes, slide, swing frame, pond edge, lamp, hill line | slide, pond, big tree, gate | empty swings, empty bench | grass blades, leaf texture |
| Sky and nature kit | sun circle with 6-8 short rays, 2-3 flat-bottomed clouds, round-crown tree, triangle evergreen, two hill arcs, mountain zig-zag, 3-5 long wave lines inside a closed shore, three grass tufts, 2-3 far birds | - | - | anything drawn as a field of marks |
Distance rule in numbers (focal 0.7, art box 8.75 in = 222 mm high, 6 mm smallest region of the 6-8 band): an object stays colourable out to `26 x its size` metres: a 0.9 m window pane to 23 m, the 0.45 m rim to 12 m, a 0.5 m gap between fence rails to 13 m, a 0.1 m net mesh only to 2.6 m. Our 8-12 band (3.5 mm) reaches 1.7 times as far. Beyond that, merge (one outline for the whole net, one row of panes per floor) or drop. A landmark should be at least 0.08 page heights tall. [knowledge]
Weather and time in pure line art (the sky stays white; the child colours it):
| State | Draw it as | Never write |
|---|---|---|
| Day | a small round sun high in one corner, two clouds | rays across the page |
| Evening | a small half-circle sun ON the horizon between two landmarks, no wider than the backboard, five short rays; one outlined street lamp | "sunset sky", "glow", "long shadows", "big setting sun" |
| Night | a thin crescent moon, six outlined five-point stars, two lit windows shown by three ray ticks | dark sky, silhouettes |
| Rain | 12-20 short parallel slanted strokes at least 8 mm apart, two closed puddle ovals with one ripple, an umbrella | sheets of rain, mist |
| Wind | three long curled lines, 4-6 closed leaf shapes, hair and ties trailing one way | fields of speed lines |
| Snow | 15-25 closed circles at least 4 mm wide (smaller ones are deleted as specks by the cleaning step), scalloped snow caps on roofs | dots, blizzard |

### 7. Decision table: five ways to keep a place identical
| Way | What stays identical | Cost | Licence | CPU fit | Status | Use for |
|---|---|---|---|---|---|---|
| 1 Reuse one approved empty plate (crop or zoom up to 1.5x, never flip) and composite the figures | every pixel of the place | plate: seconds by code, or one klein run (33-60 min), or one Gemini image; then nothing per page beyond the figure layers | our own output; OpenCV Apache-2.0 | laptop and runner | compositing on a code plate tested; AI-drawn plate untested | 3+ characters, repeated camera |
| 2 Location sheet or plate as a reference image (`-r` on klein, an input image on Gemini) | objects and style, by meaning, not by pixel | one more reference per klein run (1 reference 33-51 min, 2 references 36 and 60 min in our small sample; klein lists up to 4) | klein 4B Apache-2.0; Gemini terms unverified (file 10) | runner / cloud | untested; the vendor guide names "background from image 3" as a role | single-generation pages where figures touch the set |
| 3 Code-drawn perspective set (section 5) | geometry and landmark sides from any camera | 0.02 s per plate; 40-80 lines of boxes per place | nothing beyond numpy / OpenCV | trivial | tested | the geometric truth behind ways 1, 2 and 5; plates for composites |
| 4 Box-modelled 3D set in Blender, headless, Freestyle lines | geometry from any camera with true hidden lines, curved objects, ready-made CC0 props | unmeasured; a third-party CI repo reports 13-25 s per frame at 24 samples on 2 cores; install `bpy` 5.3.0 (428 MB wheel, Python 3.13 only) | Blender GPL: the output is yours, a published script that imports `bpy` must be GPL-compatible; assets: prefer CC0 | runner yes; laptop unverified | untested | many cameras, round objects, mannequins |
| 5 SD 1.5 + ControlNet draft (file 13) from a plate or wireframe (MLSD straight lines, lineart, scribble, depth) | structure, as a hard constraint; the surface is redrawn | minutes per 576x768 draft (estimate), then one klein run with the draft as "image 1 = composition" | SD 1.5 CreativeML OpenRAIL-M; ControlNet 1.1 weights tagged openrail (use restrictions) | runner | untested | organic places (park, trees) where box sets look dead |
Order for us: 3 as the source of truth, 1 for crowded pages, 2 for touching pages, 4 when 3 is too crude, 5 last.
Way 1 arithmetic: a crop is still a correct level view. New horizon = `(horizon - crop top) / crop height`, new focal = `focal / crop height`, camera height unchanged (a 60 % crop measured within 0.009 of the prediction). Lines grow by the same factor, hence the 1.5x cap (file 13 section 5); a code or 3D set is simply rendered again from the nearer camera. A flip is not a view of the same place.
Way 4 notes [source unless marked]: Freestyle is Blender's edge-based line renderer; it handles faced meshes only, loads the whole view layer into memory, and does not detect edges where faces intersect, so every box must be its own closed mesh resting on the floor. Its strokes are rendered with the scene's own engine, so Cycles on CPU should need no display (inferred from the source and the CI example; not run by us). The Grease Pencil Line Art modifier does find intersections, but Grease Pencil objects have broken command-line renders without a display (bug-tracker report, search summary only): use Freestyle on the runner. Asset licences read: Poly Haven CC0, Kenney CC0, Blender Studio Human Base Meshes CC0 (no child mesh confirmed), MPFB2 code GPLv3 with CC0 assets and no claim on output; marketplace and CC BY-NC models are out. The same tool can pose a base mesh into a mannequin for the layout pictures of file 13 section 4. 3D-assisted backgrounds are an ordinary manga tool: a commercial drawing program converts a 3D layer into outline and tone layers with line-width, depth and detection settings, and its tutorials advise starting at the inking width, thinning distant lines and erasing strays.
```python
# UNTESTED sketch (property names checked in Blender's source). Keep it in its own GPL-licensed file.
import bpy, math
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
sc.render.engine, sc.cycles.device, sc.cycles.samples = "CYCLES", "CPU", 1
sc.render.resolution_x, sc.render.resolution_y, sc.render.film_transparent = 832, 1072, True
sc.render.use_freestyle, sc.render.line_thickness_mode, sc.render.line_thickness = True, "ABSOLUTE", 2.0
bpy.context.view_layer.freestyle_settings.linesets.new("lines")                 # silhouette, border and crease edges
paper = bpy.data.materials.new("paper"); paper.use_nodes = True; nt = paper.node_tree; nt.nodes.clear()   # flat white faces
nt.links.new(nt.nodes.new("ShaderNodeEmission").outputs[0], nt.nodes.new("ShaderNodeOutputMaterial").inputs[0])
for (x, z, y), (sx, sz, sy) in BOXES:                    # our plan (x right, z depth, y up) -> Blender X, Y, Z; centres and sizes in m
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, z, y)); ob = bpy.context.object; ob.scale = (sx, sz, sy); ob.data.materials.append(paper)
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.sensor_fit, cam.data.sensor_height, cam.data.lens = "VERTICAL", 24.0, 24.0 * FOCAL
cam.data.shift_y = HORIZON - 0.5                         # lens shift keeps the camera level; sign and unit unverified
cam.location, cam.rotation_euler = (CAM_X, CAM_Z, 1.10), (math.radians(90), 0, math.radians(-YAW))
sc.render.filepath = "plate.png"; bpy.ops.render.render(write_still=True)       # then flatten on white, threshold, run the checks
```

### 8. Recurring prop sheets
One image per prop: the single object on white in three-quarter view, same line style, outlines only; plus a verbatim block and a scale line; counted props go into the spec's `props` (file 17). Proposed `story/props.json`.
| Prop | Verbatim block | Scale line | Evidence |
|---|---|---|---|
| BALL | one basketball: a plain round ball drawn as a circle with exactly four seam lines, one straight line from top to bottom, one straight line from side to side, and one curved line on each side bowing in toward the centre; white inside, no dots, no pattern | 0.17 child heights wide; the rim is two balls wide | 6 balls, 6 patterns (scenes 02, 03, 06, 09, 12, 14) |
| HOOP | a basketball hoop on one straight pole: a rectangular backboard with a small square outline in its centre, a round rim under that square, and a short net of six wide diamonds; outlines only, white inside | rim two child heights up; board almost one child wide | 4 constructions; black bar in scene 06 |
| DESK | a small school desk: a flat rectangular top on four thin straight legs with one open shelf under the top, and a matching chair with a low backrest | top at a standing child's hip, seat at the knee | scene 01 |
| BENCH | a plain wooden bench without a backrest: one long plank seat on two flat board legs, long enough for three children | seat just above a child's knee | scenes 09 and 10 differ |
| BAG | a boxy school backpack with one big front flap closed by a single buckle strap and two shoulder straps; outlines only | from shoulder to hip of its owner | not drawn yet |
A simple prop is safer by code (file 15): circle, two straight seams and two arcs of circles centred outside the ball made a correct basketball layer that `composite.py` cut out and pasted at h 0.07 for 2.2 m [tested].

### 9. QC for the setting
| Check | How | Pass | Status |
|---|---|---|---|
| Landmark presence and side | the blind reader lists the place's objects left to right; compare with `sides` and `must_show` | all seen, right side, sheet design, nothing invented | checklist, untested on pages |
| Plate contains no people | gate review of the plate with `people_total` 0..0; also no animals, no text | 0 | untested |
| Vanishing-line check | `cv2.createLineSegmentDetector`; drop segments shorter than 5 % of the page height or within 4 degrees of horizontal / 6 of vertical; every pair proposes a point; score = summed length of segments aimed at it within 1.5 degrees; best point, remove its segments, repeat once | y of the best-supported point within 0.03 of the stored horizon; needs 6+ segments | tested: 5 code plates within 0.003, a 60 % crop within 0.009 of `(horizon - top) / crop height`; a second point with few segments was spurious; with figures on the page the figures' lines won |
| Scale chain | measure rim / child, door / child, desk / child in pixels | ranges of section 3 | by eye on scenes 08 and 15 |
| Implied horizon | section 4 formula on two standing figures | within 0.04 of the plate's | computed for the scene 3 spec only |
| Line weight | `composite.py` prints `background_stroke_px`; compare with each sheet's stroke times its scale | plate not heavier | tested (8.0 against 8.0-8.8 at the tool's 2x) |
| Region size for the age band | `lineart.py check` on the cleaned plate and page | plate about 10 tiny regions or fewer; page within file 07 (over about 60 = clutter) | tested: plates 2-12; a page with two full-page sheets shrunk to 62 % and 47 % had 114 tiny regions (laces, stripes, hair): draw figure layers near their final height (file 12 section 9) |
| Stage and horizon band | look at foot lines 0.70-0.95 and at horizon +/- 0.08 behind the planned heads | floor lines only; no fence or window row behind a head | seen failing in scene 09 and our test |
| Time and weather | the named objects exist at the stated size | no rays or arcs crossing a figure | untested |

### 10. Planned A/B and the Level 4 work
A/B "plate reuse vs per-page setting" (not run). Place COURT_OUT, pages 08 (solo), 09 (pair on the bench), 10 (pair plus a runner); same sheets, same specs. Arm A: each page generated whole on klein with block + camera line as text (3 runs). Arm B: one approved plate (section 5, optionally restyled once) plus figure layers placed by the foot-line rule (4 runs; the seated pair is drawn with its bench). Score per page: landmarks seen on the right side out of `must_show`; hoop and bench built the same on all three pages (yes / no); horizon error; rim / child ratio; people in the place who are not in the spec; gate verdict; runner minutes. Adopt B as the default for recurring places if it wins the landmark and design scores on at least 2 of 3 pages without losing a gate verdict; whatever the result, promote or strike rules 1, 12 and 14.
CURRICULUM Level 4, add to the practice: build one location entry (plan with 5 landmarks, block, cameras A and B with their side tables), make one empty plate per camera, review both plates through the gate, then place two approved figures with the foot-line rule and composite them. Mastery check: a blind reader names the place and lists at least 4 of 5 landmarks on the correct side for both cameras; the vanishing-line check is within 0.03; the plates hold 0 people; on the composite the horizon crosses each figure where `camera height / body height` predicts (within 5 % of the figure) and rim / child and door / child sit in the chain; tiny regions stay inside the age band.

## Pitfalls
- Typing the place from memory on each page: the model redesigns the hoop, the bench and the ball every time and nothing looks wrong on any single page. Only a side-by-side read of the book shows it.
- Mirroring a plate for variety or as a "reverse angle": the door moves to the window wall. Render the other camera instead (mirroring for a right-to-left edition flips the whole book, file 05).
- A reverse camera with no landmark behind the main camera shows a blank wall: plan landmarks on three sides.
- Landmarks spread wider than the lens: with focal 0.7 two landmarks must be closer together than about their distance from the camera, or one leaves the page.
- A heavy plate: the tool thickens figure lines up to the plate's weight but never thins them; small faces fill in.
- Sizing h on the body when the cut-out includes a crest, raised arms or a ball: the figure comes out 5-30 % too small.
- Composite boxes typed by feel carry their own horizon; if the plate has another, figures float or sink. Compute the implied horizon first.
- Painter's algorithm limits: when two boxes touch, list the lower one first (desk panels before the top slab); split very long objects (a side fence) into pieces or a near object is hidden wrongly.
- Thin far objects (fence posts, net strings) turn into solid bars or slivers: apply the distance rule, draw a net as one outline with three lines.
- Place words that summon people (classroom, playground, game, bleachers) in a plate prompt: describe the furniture's empty state instead of repeating "nobody".
- Running the vanishing-line check on a finished page: hair spikes, speed lines and limbs out-vote the walls.
- Reusing one plate on consecutive pages with the same shot breaks law 7: change camera or shot size.
- Licence slips: a 3D model from a marketplace or under CC BY-NC inside the set; a `bpy` script pasted into a file under another licence.

## Sources
- `book2/pages/qc_log.md`, `book2/pages/raw/scene_*.png`, `book2/story/story.json`, `book2/story/scenes_v2.json`, `tools/composite.py`, `tools/spec_v2.py`, `tools/validate_specs.py`, `scripts/scene_gate.py`, `scripts/lineart.py` (this repo) — section 1 evidence, the x / y / h inputs, the `EMPTY` sentence, the h range, the boolean `setting_ok` — checked 2026-11-29
- Own scratch test, 2026-11-29 (OpenCV 5.1, numpy 2.5, Python 3.13; code kept outside the repo) — every [tested] number above: plates, landmark sides, focal and distance findings, foot-line placement of the KOTA and MINA sheets, line-weight and tiny-region measurements, sandwich and ball layers, vanishing-line check
- https://github.com/blender/blender (COPYING; build_files/cmake/config/bpy_module.cmake; source/blender/freestyle/intern/blender_interface/BlenderStrokeRenderer.cpp; source/blender/makesrna/intern/rna_scene.cc and rna_camera.cc) — GNU GPL only (file headers GPL-2.0-or-later); Freestyle strokes use the scene's engine; the property names in the sketch — official mirror, read 2026-11-29
- https://projects.blender.org/blender/blender-manual (manual/render/freestyle/introduction.rst, view_layer/line_set.rst, render.rst; grease_pencil/modifiers/generate/line_art.rst; advanced/command_line/render.rst and arguments.rst; render/cameras.rst) — Freestyle limits and edge types, thickness modes, Line Art intersections, `blender -b file.blend -o path -f 1` with arguments run in order, lens shift moves vanishing points — read 2026-11-29 (docs.blender.org itself returned 403)
- https://www.blender.org/about/license/ and https://www.blender.org/support/faq/ — work made with Blender belongs to its maker; shared scripts that call the Python API must be GPL-compatible — pages returned 403, read through a search summary only — 2026-11-29
- https://pypi.org/project/bpy/ — `bpy` 5.3.0 uploaded 2026-11-10, Python 3.13 only, Linux wheel 428 MB — GPL-3.0 — checked 2026-11-29
- https://projects.blender.org/blender/blender/issues/75952 — Grease Pencil objects failing command-line renders — search summary only (page returned 403) — 2026-11-29
- https://github.com/Brunotet/blender-render — small third-party example of `bpy` + Cycles CPU on GitHub Actions with its own timing note — licence not recognised (read only), numbers unverified — checked 2026-11-29
- https://github.com/makehumancommunity/mpfb2 (LICENSE.md) — code GPLv3, bundled assets CC0, no claim on output — checked 2026-11-29
- https://polyhaven.com/license and https://kenney.nl/support — assets CC0, commercial use, no credit required — checked 2026-11-29
- https://www.blender.org/download/demo-files/ — Human Base Meshes bundle listed as CC0 — search summary only — 2026-11-29
- https://help.clip-studio.com/en-us/manual_en/390_filters/Convert_to_lines_and_tones_(EX_only).htm , https://tips.clip-studio.com/en-us/articles/1261 (official) and https://tips.clip-studio.com/en-us/articles/10290 (user tip) — 3D layer to outline and tone layers; line width, depth and detection settings; inking-width and distant-line advice — paid commercial program, not needed by us — checked 2026-11-29
- https://docs.bfl.ai/guides/prompting_guide_flux2 — give each reference a role, including a background image — checked 2026-11-29
- https://github.com/lllyasviel/ControlNet-v1-1-nightly — `control_v11p_sd15_mlsd` straight-line control for SD 1.5 — weights tagged openrail, see file 13 — checked 2026-11-29
- WHO 2007 growth reference, height-for-age percentile tables 5-19 years (boys and girls PDFs linked from https://www.who.int/tools/growth-reference-data-for-5to19-years/indicators/height-for-age) — medians at 8 years 127.3 / 126.6 cm, at 19 years 176.5 / 163.2 cm — tables read 2026-11-29
- https://www.nba.com/news/nba-usa-basketball-youth-basektball-rules — 8 ft basket and size 5 ball (27.5 in) for ages 7-8, 9 ft and size 6 for ages 9-11 — checked 2026-11-29
- Search summaries only, pages not opened: a national mini-basketball rulebook (2.60 m basket under 10, 2.80 m under 12), a national federation's equipment guide (120 x 90 cm boards at mini level), a guide to BS EN 1729-1:2006 (chair seats 260-460 mm, table tops 460-760 mm in six sizes; which size fits which age is from memory) — 2026-11-29
- https://github.com/fogleman/ln — a 3D line-art engine in Go (hidden-line vector output), last push 2019 — MIT — noted as an alternative to Blender, not evaluated — checked 2026-11-29
- Door, board, window, bench, fence and street sizes, box factors, vocabulary cards, weather wording and the 180-degree habit of film staging: general craft knowledge, unverified against a source
