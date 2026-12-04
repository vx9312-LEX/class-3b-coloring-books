"""Batch 11 of the Book 2 composite redo (gate wf_b77de181-38c: scenes 5, 6, 7, 17 REDO q6).
layer_pick now ticks every part of the spec action (lesson card: picks passed layers the gate then failed on action).
  5/kota   s17 had a leg stub              -> both legs named: front sole flat on the floor, back leg bent behind
  6/bg     side view, idea lost            -> spec camera 'high' written as architecture: seen from just above and
                                              behind the rim, the free-throw circle large and whole on the floor
  6/kenta  square-on face                  -> body AND face three-quarter to the left, cupped hand at the mouth
  7/kota   one arm on the ball             -> three-quarter back view, both forearms crossed over the ball, both
                                              wristbands showing
  7/daichi upright, sideways glance        -> hands clasped behind his back (spec action changed to match: hidden
                                              hands are what Klein draws), upper body leaning forward, head bowed
  17/nana  pom-poms in the lap, eyes front -> pom-poms hanging down at her sides like wilted flowers, eyes right
   BOOK_DIR=book2 python book2/story/redo_batch11.py"""
import json
import pathlib

SP = pathlib.Path(__file__).with_name("specs_v2")
REPO = pathlib.Path(__file__).resolve().parents[2]
TEAM = ("in a plain team T-shirt with one big five-pointed star drawn as an outline on the chest only, the shorts hems "
        "drawn as outlines with white inside, knee-length shorts, white socks and sneakers")
KOTA = ("Exactly one child on plain white paper. Kota from image 1, " + TEAM + ", with a plain white sweatband across his "
        "forehead below his three big spikes of hair and a plain wristband with no marks on each wrist, all drawn as outlines, ")
ONE = "Exactly one child on plain white paper. {} from image 1, "
BARE = "Bare forehead and bare wrists: nothing on the head and nothing on the wrists."
BALL = "one basketball drawn as a white outline with its curved seam lines"
L = {
 (5, "kota"): (KOTA + "dribbling " + BALL + " while running toward the viewer, three-quarter view turned to the left of "
   "the picture: the basketball bounces beside his right knee and his right hand is open and pressing down on top of the "
   "ball, five fingers spread over it; his left arm swings back; two legs: the front leg straight with its sneaker sole "
   "flat on the floor, the back leg bent behind him with its own sneaker lifted; body leaning forward; eyes looking up "
   "at something high ahead, fierce and focused."),
 (6, "bg"): ("An empty school gym seen from high above, from just above and behind the basketball hoop: the round hoop "
   "rim and its empty net drawn as outlines in the top foreground of the picture, and far below them the wooden floor "
   "with the painted key and a big painted free-throw circle, large and whole in the lower half of the picture, with "
   "empty floor all around it. The gym is empty, with no people and no balls."),
 (6, "kenta"): (ONE.format("Kenta") + TEAM + ", his body and his face both turned three-quarter toward the left side of "
   "the picture: eyebrows raised high, a big friendly smile with his mouth open, calling; his left hand cupped beside his "
   "mouth; his right arm raised high with the open hand waving, a thumb and four spread fingers; feet apart, both "
   "sneakers flat on the floor. Eager and happy. " + BARE),
 (7, "kota"): (KOTA + "seen in a three-quarter view from behind his left shoulder, turned away from the viewer, the back "
   "of his T-shirt plain with no star: he hugs " + BALL + " against his chest with both forearms crossed over the front "
   "of the ball, both wristbands showing on the ball, his fingers tucked behind it; head bowed, only his cheek, the tip "
   "of his nose and a pouting lower lip showing, eyes looking down, shoulders hunched."),
 (7, "daichi"): (ONE.format("Daichi") + TEAM + ", a white bandage wrapped around his left knee, three-quarter view turned "
   "to the right: both hands clasped behind his back so they are hidden; his upper body leans forward toward the right "
   "and his head is bowed, looking down to the right at someone small; a gentle, worried face with soft eyebrows and kind "
   "eyes, his mouth a little open as he speaks softly. " + BARE),
 (17, "nana"): (ONE.format("Nana") + "in her school uniform, sits on a short plain wooden bench drawn as outlines, her "
   "body three-quarter turned to the right, head bowed and shoulders low, worried, her eyes looking to the right. Her "
   "arms hang down at her sides and each hand holds one round cheer pom-pom hanging down beside the bench like a wilted "
   "flower: each pom-pom a round puff drawn as an outline with a few thin strip lines and white inside, no black."),
}
ACT = {(7, "DAICHI"): "leans toward Kota with both hands clasped behind his back, head bowed, and looks down at him gently"}
SEEDS = {(5, "kota"): (18, 19, 20, 21), (6, "bg"): (6, 7, 8, 9), (6, "kenta"): (6, 7, 8, 9),
         (7, "kota"): (14, 15, 16, 17), (7, "daichi"): (18, 19, 20, 21), (17, "nana"): (10, 11, 12, 13)}


def main():
    for (n, lid), prompt in L.items():
        f = SP / f"scene_{n:02d}.json"
        d = json.loads(f.read_text(encoding="utf-8"))
        next(l for l in d["layers"] if l["id"] == lid)["prompt"] = prompt
        for c in d["named"]:
            if (n, c["id"]) in ACT:
                c["action"] = ACT[(n, c["id"])]
        note = "2026-12-04 batch 11: gate 5/6/7/17 action parts (legs, turn, both forearms, lean, drooping pom-poms, high camera)"
        if note not in d.setdefault("review", []):
            d["review"].append(note)
        f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    targets = [f"{n}/{lid}~{v}" for (n, lid) in L for v in SEEDS[(n, lid)]]
    q = REPO / "queue" / "request.json"
    r = json.loads(q.read_text(encoding="utf-8"))
    r["targets"], r["run"] = targets, r.get("run", 26) + 1
    q.write_text(json.dumps(r, indent=1), encoding="utf-8")
    print(len(targets), "targets, run", r["run"])


if __name__ == "__main__":
    main()
