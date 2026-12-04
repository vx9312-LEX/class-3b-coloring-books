"""Batch 13 of the Book 2 composite redo (layer_pick wf_521deaa7-7cb on batch 10).
Klein drew no two-handed pass in 28 seeds (11/kota, 22/kota): it draws one arm forward or both arms spread. A
one-handed push pass is a real basketball pass, so scenes 11 and 22 now show a one-handed push pass (spec actions
changed; the story sentence 'makes his first pass' / 'passes the ball forward' is unchanged).
  11/kota  pick s20 (open right palm forward, three-quarter right, knitted frown); the ball is drawn in code just
           past the palm with motion strokes
  18/kota  pick s14 (both hands grip the ball's sides, 5+5 digits, eyes slid right, star visible); the layer prompt
           now describes that grip
  22/kota  re-roll: three-quarter front view, one open hand pushing the ball forward, the other arm relaxed
  19/aiko  four seeds drew the back of the head as an empty circle (bald) and code strands read as a fan -> seen from
           behind and a little from her right side, so the cheek, ear and hairline show
   BOOK_DIR=book2 python book2/story/redo_batch13.py"""
import json
import pathlib

SP = pathlib.Path(__file__).with_name("specs_v2")
REPO = pathlib.Path(__file__).resolve().parents[2]
TEAM = ("in a plain team T-shirt with one big five-pointed star drawn as an outline on the chest only, the shorts hems "
        "drawn as outlines with white inside, knee-length shorts, white socks and sneakers")
BACK = ("in a team T-shirt seen from the back, the back of the T-shirt and both sleeves plain with no star, no letters and "
        "nothing on them, knee-length shorts, white socks and sneakers")
KOTA = ("Exactly one child on plain white paper. Kota from image 1, " + TEAM + ", with a plain white sweatband across his "
        "forehead below his three big spikes of hair and a plain wristband with no marks on each wrist, all drawn as outlines, ")
BALL = "one basketball drawn as a white outline with its curved seam lines"
SET = {
 (11, "kota"): (KOTA + "three-quarter view turned to the right: he has just made a one-handed push pass to the right: his "
   "right arm stretched straight out toward the right with the open hand, five fingers spread, palm toward the right; his "
   "left arm hangs at his side with a loose fist; his right foot steps toward the right; eyebrows knitted in a doubtful "
   "frown, eyes to the right. His hands are empty."),
 (18, "kota"): ("Exactly one child on plain white paper, seen from the waist up. Kota from image 1, " + TEAM + ", with a "
   "plain white sweatband across his forehead below his three big spikes of hair and a plain wristband with no marks on "
   "each wrist, all drawn as outlines, front view, close: he grips " + BALL + " tight in front of his belly with both "
   "hands on its sides, so the star outline on his chest shows above it; his head turns to his right and his eyes slide "
   "sideways to the right side of the picture; knitted eyebrows, tense and unsure, one sweat drop on his cheek drawn as "
   "an outline."),
}
ROLL = {
 (22, "kota"): (KOTA + "three-quarter front view turned to the right: he has just pushed " + BALL + " forward with one "
   "hand: his right arm stretched straight out toward the right, the open hand with five spread fingers right behind the "
   "ball, which flies just in front of his fingertips; his left arm hangs relaxed at his side with an open hand; his front "
   "foot steps forward to the right; eyes looking to the right after the ball; a bright, generous smile."),
 (19, "aiko"): ("Exactly one child on plain white paper. Aiko from image 1, " + BACK + ", seen from behind and a little "
   "from her right side: she stands on both feet with both arms thrown straight up high above the head, both hands open "
   "with the palms facing forward, a thumb and four fingers spread wide on each hand; her head turned so her right cheek, "
   "her right ear and the hairline of her bangs show in profile; her hair pulled up into a long high ponytail tied with a "
   "big ribbon bow, the ponytail hanging down her back. Bare forehead and bare wrists: nothing on the head and nothing on "
   "the wrists."),
}
ACT = {(11, "KOTA"): "has just made a one-handed push pass toward the right: his right arm stretched out with the open "
                     "hand, his front foot stepping forward, the ball flying away to the right",
       (22, "KOTA"): "has just pushed a one-handed pass forward toward Sho: his right arm stretched out with the open "
                     "hand, the ball flying just in front of his fingertips"}
SEEDS = {(22, "kota"): (16, 17, 18, 19, 20, 21), (19, "aiko"): (17, 18, 19, 20)}


def main():
    for (n, lid), prompt in list(SET.items()) + list(ROLL.items()):
        f = SP / f"scene_{n:02d}.json"
        d = json.loads(f.read_text(encoding="utf-8"))
        next(l for l in d["layers"] if l["id"] == lid)["prompt"] = prompt
        for c in d["named"]:
            if (n, c["id"]) in ACT:
                c["action"] = ACT[(n, c["id"])]
        note = "2026-12-04 batch 13: one-handed push pass (Klein draws no two-handed pass); 18 grip as drawn; 19/aiko cheek turn"
        if note not in d.setdefault("review", []):
            d["review"].append(note)
        f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    targets = [f"{n}/{lid}~{v}" for (n, lid) in ROLL for v in SEEDS[(n, lid)]]
    q = REPO / "queue" / "request.json"
    r = json.loads(q.read_text(encoding="utf-8"))
    r["targets"], r["run"] = targets, r.get("run", 28) + 1
    q.write_text(json.dumps(r, indent=1), encoding="utf-8")
    print(len(targets), "targets, run", r["run"])


if __name__ == "__main__":
    main()
