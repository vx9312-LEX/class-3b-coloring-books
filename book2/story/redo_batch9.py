"""Batch 9 of the Book 2 composite redo (gate wf_cb8ed2f1-dfa: scenes 14 and 21 REDO q5-q6).
  14/daichi  hands never on the code ball; long thin arms, not the chubby sheet build -> ball drawn in the layer,
             build words from the sheet (round body, short thick arms), bandage as a wide band above the sock
  21/pip     one sneaker for two shins (16 seeds)   -> both knees up, both sneakers flat side by side (a pose with
             no hidden foot)
  21/mina, 21/aiko  chest marks hidden by clapping hands at far size -> both arms raised high in a cheer, the chest
             mark big and unobstructed
  21/kota    reaching hand read as 4 digits         -> the palm-up hand with the thumb named apart from the fingers
   BOOK_DIR=book2 python book2/story/redo_batch9.py"""
import json
import pathlib

SP = pathlib.Path(__file__).with_name("specs_v2")
REPO = pathlib.Path(__file__).resolve().parents[2]
TEAM = ("in a plain team T-shirt with one big five-pointed star drawn as an outline on the chest only, the shorts hems "
        "drawn as outlines with white inside, knee-length shorts, white socks and sneakers")
RIV = ("in the Riverside team shirt from image 1 with three big wavy lines drawn as outlines across the chest, shorts, "
       "socks and sneakers")
ONE = "Exactly one child on plain white paper. {} from image 1, "
BARE = "Bare forehead and bare wrists: nothing on the head and nothing on the wrists."
SHORT = "a big head and a short body, about three and a half heads tall like a young child, "
CHEER = ("both arms raised high above her head in a cheer, both hands open with spread fingers, so the whole chest of "
         "her shirt is clear and nothing covers it, ")
L = {
 (14, "daichi"): (ONE.format("Daichi") + "a big round head, a chubby round body and short thick arms as in image 1, "
   + TEAM + ", a wide white bandage wrapped around his left knee between the shorts hem and the top of the sock, "
   "three-quarter front view: feet wide apart and both sneakers flat on the floor, knees deeply bent, body bent forward; "
   "one basketball drawn as a white outline with its curved seam lines bounces on the floor between his feet, as wide as "
   "his head, and his right hand is open on top of the ball, fingers spread over it; his left hand is open, low behind "
   "his left knee; head bent, eyes looking down at the ball, tongue out in concentration. " + BARE),
 (21, "pip"): (ONE.format("Pip") + RIV + ", his short messy hair and round cheeks as in image 1, a plain cuff on his left "
   "wrist and nothing on his forehead, sits on the floor where he fell, side view facing left: both knees bent up in "
   "front of him and both sneakers flat on the floor side by side, two sneakers, one for each foot; his left hand flat on "
   "the floor behind him; his right arm reaching up toward the upper left with the hand open, a thumb and four spread "
   "fingers; looking up to the upper left with a grateful little smile."),
 (21, "mina"): (ONE.format("Mina") + RIV + ", " + SHORT + "her long straight hair loose, three-quarter view with her body "
   "and whole head turned toward the left side of the picture, " + CHEER + "smiling happily, both sneakers drawn as "
   "outlines with white inside. " + BARE),
 (21, "aiko"): (ONE.format("Aiko") + TEAM + ", " + SHORT + "her high ponytail with the big ribbon bow, three-quarter view "
   "with her body and whole head turned toward the left side of the picture, " + CHEER + "smiling happily. " + BARE),
 (21, "kota"): ("Exactly one child on plain white paper. Kota from image 1, " + TEAM + ", with the white sweatband on his "
   "forehead and a plain wristband on each wrist drawn as outlines, stands and bends forward from the waist, side view "
   "facing right, holding his open right hand out down and forward to help someone up, palm up and empty, four fingers "
   "together and the thumb sticking out to the side apart from them; his left hand resting on his left knee; a kind, "
   "caring smile, looking down to the right."),
}
SEEDS = {(21, "pip"): (17, 18, 19, 20), (21, "mina"): (9, 10, 11, 12), (21, "aiko"): (9, 10, 11, 12),
         (14, "daichi"): (14, 15, 16, 17), (21, "kota"): (6, 7, 8, 9)}


def main():
    for (n, lid), prompt in L.items():
        f = SP / f"scene_{n:02d}.json"
        d = json.loads(f.read_text(encoding="utf-8"))
        next(l for l in d["layers"] if l["id"] == lid)["prompt"] = prompt
        note = "2026-12-04 batch 9: gate 14/21 layer faults (ball in layer, sheet build, two shoes, clear chest marks)"
        if note not in d.setdefault("review", []):
            d["review"].append(note)
        f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    targets = [f"{n}/{lid}~{v}" for (n, lid) in L for v in SEEDS[(n, lid)]]
    q = REPO / "queue" / "request.json"
    r = json.loads(q.read_text(encoding="utf-8"))
    r["targets"], r["run"] = targets, r.get("run", 24) + 1
    q.write_text(json.dumps(r, indent=1), encoding="utf-8")
    print(len(targets), "targets, run", r["run"])


if __name__ == "__main__":
    main()
