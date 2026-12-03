"""Book 2 batch 1 redo (2026-12-03): pages 5,6,7,11,14,17,18,19,21,22 move to the composite route.

Why (gate run wf_0c6e6ba5-855, all 10 REDO): text-only named children lost their identity, Kota's sweatband and
wristbands bled onto others, klein turned ball actions into kicks/discs/holds, swapped attacker and defender,
ignored gaze, camera and depth words, and filled shadows and clocks. Fix: one child per layer with that child's own
sheet, poses written as frozen contact geometry, sizes and depth set in the compose step, and the ball in motion
and the clock drawn in code (tools/composite.py shapes). Run: python book2/story/redo_batch1.py, then
BOOK_DIR=book2 python tools/merge_specs.py and tools/validate_specs.py.
"""
import json
import pathlib

D = pathlib.Path(__file__).resolve().parent / "specs_v2"
TEAM = ("a plain team T-shirt with one big five-pointed star drawn as an outline on the chest, knee-length shorts, "
        "white socks and sneakers")
RIV = "a Riverside team T-shirt with three wavy lines drawn as outlines on the chest, shorts, socks and sneakers"
BARE = "Bare forehead and bare wrists: nothing on the head and nothing on the wrists."
KOTA = ("Kota from image 1, in " + TEAM + ", with the white sweatband on his forehead and a wristband on each wrist "
        "drawn as outlines, ")
REF = {"KOTA": "KOTA_J", "KENTA": "KENTA_J", "AIKO": "AIKO_J", "DAICHI": "DAICHI_J", "SHO": "SHO_J",
       "MINA": "MINA", "PIP": "PIP", "NANA": "NANA", "YUMI": "YUMI"}


def fig(i, ref, prompt):
    return {"id": i, "kind": "figure", "refs": [ref], "people": 1,
            "prompt": "Exactly one child on plain white paper. " + prompt}


def bg(prompt):
    return {"id": "bg", "kind": "background", "refs": [], "people": 0, "prompt": prompt}


def back(name, ref, hair, extra, outfit=TEAM):
    return fig(name.lower(), ref, f"{name} from image 1, in {outfit}, seen from directly behind: {extra} We see "
               f"the back of {hair} and the back; the face is hidden. " + BARE)


S = {}
S[5] = ([
    bg("An empty school gym seen from under one basket at a child's chest height: a long stretch of empty wooden "
       "floor with painted court lines running straight back into the distance, tall windows and a few wall bars on "
       "the far wall, the far basket small at the end of the court. At the very top edge hangs the bottom of a near "
       "hoop net drawn as outlines. The gym is empty, with no people and no balls."),
    fig("kota", "KOTA_J", KOTA + "runs straight toward the viewer at full speed, body leaning forward, his left "
        "sneaker flat on the floor and his right foot lifted behind him, his right arm reaching down with the open "
        "hand palm-down at hip height beside his right knee, his left arm swinging back, chin up, eyes looking up "
        "above the viewer, fierce and focused. His hands are empty."),
    back("Daichi", "DAICHI_J", "his head with its messy short hair", "he stands with feet apart, his left arm "
         "raised straight up high with the open hand and spread fingers, his right arm relaxed at his side."),
    back("Aiko", "AIKO_J", "her head with the high ponytail and its big ribbon bow", "she stands with her right "
         "arm raised straight up high with the open hand and spread fingers, her left arm at her side."),
], [{"layer": "bg"}, {"layer": "kota", "x": 0.33, "y": 0.28, "h": 0.5},
    {"layer": "daichi", "x": -0.14, "y": 0.42, "h": 0.95}, {"layer": "aiko", "x": 0.7, "y": 0.5, "h": 0.85},
    {"shape": "ball", "x": 0.39, "y": 0.68, "h": 0.065}])

S[6] = ([
    bg("An empty school gym seen from the side at a slightly high three-quarter view: the backboard and the round "
       "hoop rim high at the upper left, the net drawn as outlines hanging straight down and empty, a long wooden "
       "floor with the painted key and a big painted free-throw circle on the floor at the right, a plain wall with "
       "windows behind. The gym is empty, with no people and no balls."),
    fig("kota", "KOTA_J", KOTA + "has just landed after a jump shot: both sneakers flat on the floor, his right "
        "arm still raised high above his head with the wrist bent forward in the follow-through, his left arm low "
        "at his side, his head tilted back looking up to the upper left, surprised, wide eyes and a round open "
        "mouth. His hands are empty. Three-quarter view, body turned to the left."),
    fig("kenta", "KENTA_J", "Kenta from image 1, in " + TEAM + ", stands with feet apart and spreads both arms "
        "wide to the sides, hands open, empty, fingers spread, calling out with his mouth wide open, eager. "
        "Three-quarter view, body and face turned to the left. " + BARE),
], [{"layer": "bg"}, {"layer": "kota", "x": 0.06, "y": 0.45, "h": 0.48},
    {"layer": "kenta", "x": 0.6, "y": 0.5, "h": 0.42},
    {"shape": "ball", "x": 0.33, "y": 0.1, "h": 0.06, "motion": "up-right"}])

S[7] = ([
    bg("An empty school gym after practice, eye-level view: a long stretch of empty wooden floor with painted "
       "lines, and in the middle of the far wall a double door with both door leaves swung wide open against the "
       "wall, showing an empty bright hallway beyond. A plain wall with a few windows high up. The gym is empty, "
       "with no people and no balls."),
    back("Aiko", "AIKO_J", "her lowered head with the high ponytail and its big ribbon bow", "she walks away from "
         "the viewer with slow steps, head lowered, arms hanging at her sides."),
    back("Sho", "SHO_J", "his lowered head with the tall tuft of messy hair", "he walks away from the viewer with "
         "slow steps, head lowered, a small white towel hanging around the back of his neck over both shoulders, "
         "drawn as an outline."),
    fig("daichi", "DAICHI_J", "Daichi from image 1, in " + TEAM + ", stands upright in a three-quarter view turned "
        "to the right, looking down to the right with a gentle, worried frown and kind eyes; his right hand rests "
        "open and flat on his own chest, fingers together, and his left arm hangs relaxed at his side. " + BARE),
    fig("kota", "KOTA_J", KOTA + "stands in a side view facing right, turned away, hugging one basketball tight "
        "against his chest with both arms wrapped around it like a shield, his head lowered, eyes on the floor, "
        "pouting."),
], [{"layer": "bg"}, {"layer": "aiko", "x": 0.4, "y": 0.4, "h": 0.22}, {"layer": "sho", "x": 0.5, "y": 0.43, "h": 0.19},
    {"layer": "daichi", "x": 0.0, "y": 0.27, "h": 0.7}, {"layer": "kota", "x": 0.6, "y": 0.42, "h": 0.55}])

S[11] = ([
    bg("A school gym at practice seen from the side at eye level: wooden floor with two painted lines, a short "
       "section of wall bars on the back wall, three training cones standing in a row on the floor at the right, "
       "each cone drawn as an outline with two open stripes, and at the far left edge a basketball backboard with "
       "its hoop and net. The gym is empty, with no people and no balls."),
    fig("aiko", "AIKO_J", "Aiko from image 1, in " + TEAM + ", stands facing the viewer with her head turned "
        "toward the left side of the picture: her right hand raised high with only the index finger pointing up, a "
        "closed notebook with a plain blank cover tucked under her left arm, mouth open calling out, a proud, "
        "encouraging smile. " + BARE),
    fig("kota", "KOTA_J", KOTA + "in a side view facing right, has just made a two-handed chest pass: both arms "
        "stretched straight out in front of him at chest height, hands open and empty with the thumbs turned down "
        "and fingers spread, his front foot stepping forward, eyebrows knitted in a doubtful frown, but trying."),
], [{"layer": "bg"}, {"layer": "aiko", "x": 0.45, "y": 0.24, "h": 0.45}, {"layer": "kota", "x": 0.04, "y": 0.38, "h": 0.58},
    {"shape": "ball", "x": 0.83, "y": 0.56, "h": 0.07, "motion": "right"}])

S[14] = ([
    bg("An outdoor school basketball court on a sunny afternoon, seen from low near the ground: painted ground "
       "lines, three training cones drawn as outlines with stripes standing on the ground at the left, a basketball "
       "hoop on a tall pole standing on the ground far behind at the right, a low fence and the school building "
       "with big windows behind. The court is empty, with no people and no balls."),
    fig("aiko", "AIKO_J", "Aiko from image 1, in " + TEAM + ", stands facing the viewer and claps her hands in "
        "front of her chest, laughing happily with her eyes on something low in front of her. " + BARE),
    fig("kenta", "KENTA_J", "Kenta from image 1, in " + TEAM + ", stands facing the viewer, laughing with his eyes "
        "squeezed shut, his right fist raised high, his left hand on his belly. " + BARE),
    fig("daichi", "DAICHI_J", "Daichi from image 1, in " + TEAM + ", front view: he bends forward with his feet wide "
        "apart and both knees bent, both sneakers flat on the ground; his right arm hangs down between his knees "
        "with the open hand palm-down at knee height, his left hand open low beside his left knee; he looks down at "
        "the ground between his feet with his tongue out in concentration. " + BARE),
    fig("kota", "KOTA_J", KOTA + "crouches low with his knees deeply bent, three-quarter view facing right, both "
        "fists pumped up in front of his chest, cheering, looking up to the right with a proud grin."),
], [{"layer": "bg"}, {"layer": "aiko", "x": 0.62, "y": 0.3, "h": 0.24}, {"layer": "kenta", "x": 0.79, "y": 0.29, "h": 0.25},
    {"layer": "daichi", "x": 0.3, "y": 0.27, "h": 0.63}, {"layer": "kota", "x": 0.02, "y": 0.56, "h": 0.4},
    {"shape": "ball", "x": 0.52, "y": 0.86, "h": 0.065}])

S[17] = ([
    bg("A school gym during a game, seen from low on the floor beside the key: the backboard, hoop rim and net "
       "high at the top right, a plain wall with tall windows, painted lines on the wooden floor. The gym is "
       "empty, with no people, no benches and no balls."),
    fig("nana", "NANA", "Nana from image 1, in her school uniform, sits on a short plain wooden bench drawn as "
        "outlines, front view, shoulders low and head bowed, worried. In her two hands on her lap she holds two big "
        "round cheer pom-poms, each a fluffy ball made of many thin paper strips, hanging limp toward the floor."),
    fig("yumi", "YUMI", "Yumi from image 1, in her school uniform, stands in a front view holding a flat clipboard "
        "up with both hands so that it covers her mouth, peeking over its top edge with worried eyes."),
    fig("kota", "KOTA_J", KOTA + "jumps with both feet off the ground, side view facing right, both arms stretched "
        "up toward the upper right with open hands and spread fingers, as if a ball has just left his fingertips; "
        "his hands are empty; eyes wide with surprise."),
    fig("mina", "MINA", "Mina from image 1, in " + RIV + ", is at the top of a high jump, both feet off the ground "
        "with knees bent, three-quarter view facing left: her long right arm stretched straight up with the open "
        "hand, palm facing left, fingers spread, her left arm out to the side for balance, her long loose hair "
        "flying, calm and focused. Her hands are empty. " + BARE),
], [{"layer": "bg"}, {"layer": "nana", "x": 0.03, "y": 0.66, "h": 0.22}, {"layer": "yumi", "x": 0.2, "y": 0.62, "h": 0.25},
    {"layer": "kota", "x": 0.12, "y": 0.33, "h": 0.42}, {"layer": "mina", "x": 0.47, "y": 0.1, "h": 0.62},
    {"shape": "ball", "x": 0.5, "y": 0.2, "h": 0.06}])

S[18] = ([
    bg("A plain gym wall during a game, kept very simple: one floor line low in the picture, a plain wall, and a "
       "string of small plain triangle pennants with nothing written on them hanging across the wall. Empty, with "
       "no people and no balls."),
    fig("daichi", "DAICHI_J", "Daichi from image 1, in " + TEAM + ", faces the viewer and waves both arms high above "
        "his head with open hands, mouth open, calling eagerly. " + BARE),
    fig("aiko", "AIKO_J", "Aiko from image 1, in " + TEAM + ", faces the viewer, one hand cupped beside her open "
        "mouth calling out, the other arm raised high and waving with the open hand, eager. " + BARE),
    fig("kota", "KOTA_J", KOTA + "stands holding one basketball tight against his chest with both hands, fingers "
        "spread on the ball. His body faces the viewer, but his head turns to his right so his eyes slide sideways "
        "and look back over his shoulder; knitted eyebrows, tense and unsure, one sweat drop on his cheek drawn as "
        "an outline."),
], [{"layer": "bg"}, {"layer": "daichi", "x": 0.03, "y": 0.17, "h": 0.27}, {"layer": "aiko", "x": 0.76, "y": 0.2, "h": 0.24},
    {"layer": "kota", "x": 0.12, "y": 0.2, "h": 1.25}])

S[19] = ([
    bg("The sideline of a school gym court: a long plain team bench along a plain wall, with two folded towels and "
       "two water bottles standing on the bench, all drawn as outlines; wooden floor in front. Empty, with no people "
       "and no balls."),
    fig("kota", "KOTA_J", KOTA + "faces the viewer and leans forward, his right arm stretched forward and down "
        "toward the bottom centre of the picture with the open hand palm-down, his left arm bent at his side, a "
        "determined grin with his mouth wide open, shouting."),
    fig("daichi", "DAICHI_J", "Daichi from image 1, in " + TEAM + ", faces the viewer and leans forward, his right "
        "arm stretched forward and down toward the bottom centre of the picture with the open hand palm-down, a "
        "determined wide grin with his mouth wide open, shouting. " + BARE),
    back("Aiko", "AIKO_J", "her head with the high ponytail and its big ribbon bow", "she leans forward and "
         "stretches her right arm forward and up to the upper right, the open hand palm-down."),
    back("Kenta", "KENTA_J", "his head with the swept-back spiky hair", "he leans forward and stretches his left "
         "arm forward and up to the upper left, the open hand palm-down."),
    back("Sho", "SHO_J", "his head with the tall tuft of messy hair", "he stretches his right arm straight up, the "
         "open hand palm-down, his head tipped up."),
    {"id": "pile", "kind": "object", "refs": [], "people": 0,
     "prompt": "Five children's open hands stacked flat on top of each other in one pile, seen from the side: five "
               "hands palm-down, one on top of another, each with a short piece of forearm coming from a different "
               "direction; the top hand wears one wristband drawn as an outline, the other four wrists are bare. "
               "Only hands and forearms, no bodies and no faces."},
], [{"layer": "bg"}, {"layer": "kota", "x": 0.16, "y": 0.12, "h": 0.55}, {"layer": "daichi", "x": 0.47, "y": 0.06, "h": 0.6},
    {"layer": "aiko", "x": -0.16, "y": 0.45, "h": 0.85}, {"layer": "kenta", "x": 0.72, "y": 0.45, "h": 0.85},
    {"layer": "sho", "x": 0.33, "y": 0.68, "h": 0.6}, {"layer": "pile", "x": 0.34, "y": 0.44, "h": 0.2}])

S[21] = ([
    bg("A school gym court seen from low near the floor: wide floorboards with a painted free-throw line across the "
       "foreground, a plain wall behind with a string of small plain triangle pennants with nothing written on "
       "them. Empty, with no people and no balls."),
    fig("mina", "MINA", "Mina from image 1, in " + RIV + ", stands facing the viewer and claps her hands in front "
        "of her chest, smiling happily. " + BARE),
    fig("aiko", "AIKO_J", "Aiko from image 1, in " + TEAM + ", stands facing the viewer and claps her hands in front "
        "of her chest, smiling happily. " + BARE),
    fig("kota", "KOTA_J", KOTA + "stands and bends forward from the waist, side view facing right, holding his open "
        "right hand out down and forward to help someone up, palm up and empty, his left hand resting on his left "
        "knee, a kind, caring smile, looking down to the right."),
    fig("pip", "PIP", "Pip from image 1, in " + RIV + ", with a plain cuff on his left wrist only and nothing on his "
        "forehead, sits on the floor where he fell, side view facing left, one knee up, his left hand flat on the "
        "floor behind him, his bare right hand reaching up toward the upper left, open, looking up to the upper left "
        "with a grateful little smile."),
], [{"layer": "bg"}, {"layer": "mina", "x": 0.05, "y": 0.2, "h": 0.26}, {"layer": "aiko", "x": 0.78, "y": 0.21, "h": 0.22},
    {"layer": "kota", "x": 0.08, "y": 0.22, "h": 0.62}, {"layer": "pip", "x": 0.5, "y": 0.55, "h": 0.38},
    {"shape": "ball", "x": 0.95, "y": 0.9, "h": 0.08, "motion": "right"}])

S[22] = ([
    bg("A school gym court during a game: painted floor lines on the wooden floor, a basketball backboard with hoop "
       "and net high on the wall at the left, a plain wall, open empty floor. Empty, with no people, no balls and "
       "no clock."),
    fig("mina", "MINA", "Mina from image 1, in " + RIV + ", jumps with both feet off the ground, facing the viewer, "
        "both long arms stretched straight up above her head with open empty hands, surprised: eyebrows up, her "
        "mouth a small round O, eyes turned to her left. " + BARE),
    fig("kota", "KOTA_J", KOTA + "faces the viewer, standing on both feet, both arms stretched forward toward the "
        "viewer at chest height after a two-handed pass, hands open and empty, fingers spread, a bright, generous "
        "smile."),
    back("Sho", "SHO_J", "his head with the tall tuft of messy hair", "he leaps off the floor with all his might, "
         "both sneakers off the ground and heels up, both arms raised up in front of him with open hands and spread "
         "fingers, reaching for something high in front of him."),
], [{"layer": "bg"}, {"layer": "mina", "x": 0.2, "y": 0.08, "h": 0.45}, {"layer": "kota", "x": 0.3, "y": 0.26, "h": 0.4},
    {"layer": "sho", "x": 0.45, "y": 0.4, "h": 0.62},
    {"shape": "ball", "x": 0.6, "y": 0.34, "h": 0.07, "motion": "down-right"},
    {"shape": "clock", "x": 0.5, "y": 0.07, "h": 0.1, "angle": -8}])

NOTE = ("2026-12-03 redo after gate run wf_0c6e6ba5-855 (REDO): composite route, one child per layer with that "
        "child's own sheet; the ball in motion (and the clock) drawn in code; sizes and depth set in compose; "
        "Kota's sweatband and wristbands named only in his layer, every other child 'bare forehead and bare wrists'.")

for n, (layers, comp) in S.items():
    f = D / f"scene_{n:02d}.json"
    s = json.loads(f.read_text(encoding="utf-8"))
    s["route"] = "composite"
    s["layers"], s["compose"] = layers, comp
    for c in s["named"]:
        c["ref"] = REF.get(c["id"], c.get("ref"))
        c["layer"] = c["id"].lower()
    s.setdefault("review_notes", []).append(NOTE)
    f.write_text(json.dumps(s, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("updated", f.name, [l["id"] for l in layers])
