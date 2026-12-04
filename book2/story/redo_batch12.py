"""Batch 12 of the Book 2 composite redo (layer_pick wf_37fca3a8-6ae on batch 9).
The new action tick rejected 21/mina and 21/aiko because batch 9 asked them to cheer with raised arms while the spec
says they clap; the clapping seeds are right for the story, so the layer prompts go back to the spec (claps) and the
picks are 21/aiko s10 (star clear) and 21/mina s11 (wave lines redrawn in code beside her hands if hidden).
21/kota s8 is right except the free hand hangs at his side instead of resting on his knee; the story beat is the
reaching hand, so the layer prompt and spec now say the free hand hangs relaxed (the drawing is the design choice).
Re-rolled: 21/pip (both soles flat by his bottom, cuff named on the hand on the floor), 14/daichi (three-quarter turn,
the free hand a plain open hand with a thumb and four fingers).
   BOOK_DIR=book2 python book2/story/redo_batch12.py"""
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
CLAP = ("three-quarter view with her body and whole head turned toward the left side of the picture, her eyes on something "
        "at the left, she claps her hands in front of her chin, smiling happily, ")
SET = {
 (21, "mina"): ONE.format("Mina") + RIV + ", " + SHORT + "her long straight hair loose, " + CLAP + "both sneakers drawn as outlines with white inside. " + BARE,
 (21, "aiko"): ONE.format("Aiko") + TEAM + ", " + SHORT + "her high ponytail with the big ribbon bow, " + CLAP + BARE,
 (21, "kota"): ("Exactly one child on plain white paper. Kota from image 1, " + TEAM + ", with the white sweatband on his "
   "forehead and a plain wristband on each wrist drawn as outlines, stands and bends forward from the waist, side view "
   "facing right, holding his open right hand out down and forward to help someone up, palm up and empty, four fingers "
   "together and the thumb apart from them; his left arm hangs relaxed at his side; a kind, caring smile, looking down "
   "to the right."),
}
ROLL = {
 (21, "pip"): (ONE.format("Pip") + RIV + ", his short messy hair and round cheeks as in image 1, nothing on his forehead, "
   "sits on the floor where he fell, side view facing left: both knees together pointing up, both sneakers flat on the "
   "floor close to his bottom, two shins and two sneakers; his left hand flat on the floor behind him with a plain white "
   "cuff drawn as an outline around that wrist; his right arm reaching up toward the upper left with the hand open, a "
   "thumb and four spread fingers; looking up to the upper left with a grateful little smile."),
 (14, "daichi"): (ONE.format("Daichi") + "a big round head, a chubby round body and short thick arms as in image 1, "
   + TEAM + ", a wide white bandage wrapped around his left knee between the shorts hem and the top of the sock, body "
   "turned three-quarter toward the left: feet wide apart and both sneakers flat on the floor, knees deeply bent, body "
   "bent forward; one basketball drawn as a white outline with its curved seam lines bounces on the floor between his "
   "feet, as wide as his head, and his right hand is open on top of the ball, fingers spread over it; his left hand is "
   "a plain open hand with a thumb and four fingers, low beside his left knee; head bent, eyes looking down at the ball, "
   "tongue out in concentration. " + BARE),
}
ACT = {(21, "KOTA"): "has stopped running and bends forward with his open right hand, wristband drawn as an outline, "
                     "held out palm up to Pip, the two hands a finger-width apart; his left arm hangs relaxed",
       (21, "MINA"): None, (21, "AIKO"): None}
SEEDS = {(21, "pip"): (21, 22, 23, 24, 25, 26), (14, "daichi"): (18, 19, 20, 21, 22, 23)}


def main():
    for (n, lid), prompt in list(SET.items()) + list(ROLL.items()):
        f = SP / f"scene_{n:02d}.json"
        d = json.loads(f.read_text(encoding="utf-8"))
        next(l for l in d["layers"] if l["id"] == lid)["prompt"] = prompt
        for c in d["named"]:
            if ACT.get((n, c["id"])):
                c["action"] = ACT[(n, c["id"])]
        note = "2026-12-04 batch 12: layer prompts back in line with the spec (claps); 21/pip and 14/daichi re-rolled"
        if note not in d.setdefault("review", []):
            d["review"].append(note)
        f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    targets = [f"{n}/{lid}~{v}" for (n, lid) in ROLL for v in SEEDS[(n, lid)]]
    q = REPO / "queue" / "request.json"
    r = json.loads(q.read_text(encoding="utf-8"))
    r["targets"], r["run"] = targets, r.get("run", 27) + 1
    q.write_text(json.dumps(r, indent=1), encoding="utf-8")
    print(len(targets), "targets, run", r["run"])


if __name__ == "__main__":
    main()
