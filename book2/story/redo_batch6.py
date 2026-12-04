"""Batch 6 of the Book 2 composite redo (layer_pick wf_4a23a2d9-497: 7 of 13 layers had no passing seed).
Passed and kept: 5/aiko s6, 5/daichi s6, 7/sho s7, 11/aiko s7, 18/kota s9, 17/mina s9.
Failed on hands in every seed: Klein ignores fine hand words (palm-down, gooseneck, flat on chest). So the hands are
either hidden by something real (arms wrapped round the ball, hands clasped behind the back), shown in the one shape
Klein draws well (an open palm with five spread fingers), or the verb is carried by the object (the ball drawn inside
the layer, touching the hand, for the dribble and the between-the-legs bounce).
   BOOK_DIR=book2 python book2/story/redo_batch6.py"""
import json
import pathlib

SP = pathlib.Path(__file__).with_name("specs_v2")
REPO = pathlib.Path(__file__).resolve().parents[2]
TEAM = ("in a plain team T-shirt with one big five-pointed star drawn as an outline on the chest only, the shorts hems "
        "drawn as outlines with white inside, knee-length shorts, white socks and sneakers")
KOTA = ("Exactly one child on plain white paper. Kota from image 1, " + TEAM + ", with a plain white sweatband across his "
        "forehead below his three big spikes of hair and a plain wristband with no marks on each wrist, all drawn as outlines, ")
ONE = "Exactly one child on plain white paper. {} from image 1, "
KNEE = "a white bandage wrapped around his left knee, "
BARE = "Bare forehead and bare wrists: nothing on the head and nothing on the wrists."
BALL = "one basketball drawn as a white outline with its curved seam lines"
RIV = "in the Riverside team shirt from image 1 with three wavy lines drawn as outlines across the chest, shorts, socks and sneakers"

L = {
 (5, "kota"): (KOTA + "three-quarter front view turned to the left of the picture, running fast while dribbling " + BALL +
   ": the ball bounces low beside his right knee and his right hand is open wide on top of the ball, fingers spread over it; "
   "his left arm swings back; body leaning forward, one sneaker on the floor and the other lifted behind; eyes fixed "
   "ahead, fierce and focused."),
 (6, "kota"): (KOTA + "side view facing left, has just landed after a shot: both sneakers flat on the floor, his right arm "
   "stretched high toward the upper left with the hand open, palm facing forward, a thumb and four fingers spread wide; "
   "his left arm hangs low at his side; head tilted back, eyes looking up to the upper left, surprised, round open mouth. "
   "His hands are empty."),
 (7, "kota"): (KOTA + "turned away from the viewer in a lost profile, seen from behind his left shoulder, the back of his "
   "T-shirt plain with no star: both arms wrapped tightly around " + BALL + " held against his chest so his hands are hidden "
   "behind the ball; head bowed, only his cheek, the tip of his nose and a pouting lower lip showing, eyes looking down, "
   "shoulders hunched."),
 (7, "daichi"): (ONE.format("Daichi") + TEAM + ", " + KNEE + "three-quarter view turned to the right, leaning a little "
   "forward toward the right, both hands clasped behind his back so they are hidden, looking down to the right with a "
   "gentle, worried frown and kind eyes, his mouth a little open as he speaks softly. " + BARE),
 (11, "kota"): (KOTA + "three-quarter front view, body turned to the right, both arms fully visible from the shoulders: he "
   "has just made a two-handed chest pass to the right: both arms stretched straight out toward the right side of the "
   "picture at chest height, both hands open with all five fingers spread, palms pushed flat toward the right, the two "
   "hands apart with a gap between them, neither hand touching the other; right foot stepping forward; eyebrows knitted "
   "in a doubtful frown. His hands are empty."),
 (14, "daichi"): (ONE.format("Daichi") + TEAM + ", " + KNEE + "three-quarter front view: feet wide apart and both sneakers "
   "flat on the floor, knees deeply bent, body bent forward; " + BALL + " is bouncing on the floor between his feet and "
   "his right hand is open on top of the ball, fingers spread over it; his left hand is open with five spread fingers, low "
   "behind his left knee; head bent, eyes looking down at the ball, tongue out in concentration. " + BARE),
}
PIP = (ONE.format("Pip") + RIV + ", his short messy hair and round cheeks as in image 1, a plain cuff on his left wrist and "
       "nothing on his forehead, sits on the floor where he fell, side view facing left: his right knee is bent up with that "
       "sneaker flat on the floor close to his hip; his left leg is stretched straight out far to the left with its own "
       "sneaker at the far left end, a wide gap of empty floor between the two sneakers; his left hand flat on the floor "
       "behind him; his right arm reaching up toward the upper left with the hand open, a thumb and four spread fingers; "
       "looking up to the upper left with a grateful little smile.")
ACT = {
 (5, "KOTA"): "dribbles one basketball at full speed toward the basket and the viewer, leaning forward, his open right "
              "hand on top of the ball as it bounces beside his right knee, left arm swinging back",
 (6, "KOTA"): "has just landed from his jump shot, both feet on the floor, his right arm still raised high with the hand "
              "open and fingers spread, left arm low at his side",
 (7, "KOTA"): "hugs one basketball against his chest with both arms wrapped round it, his shoulder turned toward Daichi",
 (7, "DAICHI"): "leans a little toward Kota with both hands clasped behind his back and looks down at him gently",
 (11, "KOTA"): "has just pushed a two-handed chest pass toward the right: both arms stretched straight out at chest "
               "height, both hands open with spread fingers, palms toward the right, his front foot stepping forward",
 (14, "DAICHI"): "stands with feet wide apart, knees bent and both feet flat, his open right hand on top of the one "
                 "basketball as it bounces on the floor between his feet, his left hand open low behind his left knee",
}


def main():
    for (n, lid), prompt in list(L.items()) + [((21, "pip"), PIP)]:
        f = SP / f"scene_{n:02d}.json"
        d = json.loads(f.read_text(encoding="utf-8"))
        next(l for l in d["layers"] if l["id"] == lid)["prompt"] = prompt
        for c in d["named"]:
            if (n, c["id"]) in ACT:
                c["action"] = ACT[(n, c["id"])]
        note = "2026-12-04 batch 6: hands hidden by a real thing, open spread palms, or the ball drawn in the layer"
        if note not in d.setdefault("review", []):
            d["review"].append(note)
        f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    targets = [f"{n}/{lid}~{v}" for (n, lid) in L for v in (10, 11, 12, 13)] + [f"21/pip~{v}" for v in (13, 14, 15, 16)]
    q = REPO / "queue" / "request.json"
    r = json.loads(q.read_text(encoding="utf-8"))
    r["targets"], r["run"] = targets, r.get("run", 21) + 1
    q.write_text(json.dumps(r, indent=1), encoding="utf-8")
    print(len(targets), "targets, run", r["run"])


if __name__ == "__main__":
    main()
