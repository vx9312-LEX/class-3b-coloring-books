"""Batch 10 of the Book 2 composite redo (layer_pick wf_ce4d9348-2e8 and wf_68cab362-454).
Passed: 5/kota s17, 6/kota s16, 7/daichi s16, 17/kota s9, 17/nana s8, 19/sho s9, 19/kenta s11, 19/daichi s9,
22/mina s11, 22/sho s7.
Still failing, with a new approach:
  11/kota, 22/kota  Klein drops the far arm of a two-handed pass in 16 of 16 seeds -> the ball is drawn in the layer,
                    just leaving both palms: two hands touching one ball are drawn as a pair (the ball ties them)
  18/kota           curled fingers on the ball read as 3-4 digits -> forearms crossed over the ball, fingers tucked
                    behind it, the star above it
  19/aiko           the back of the head reads bald -> hair strand lines named over the whole back of the head
   BOOK_DIR=book2 python book2/story/redo_batch10.py"""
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
PASS = ("side view facing right: he pushes " + BALL + " away from his chest toward the right with both hands: both arms "
        "stretched straight out toward the right, one arm just above the other, both open hands pressed against the back of "
        "the ball, fingers spread, the ball just leaving his fingertips; his right foot steps forward to the right; ")
L = {
 (11, "kota"): KOTA + PASS + "eyebrows knitted in a doubtful frown, eyes on the ball.",
 (22, "kota"): KOTA + PASS + "eyes looking to the right after the ball; a bright, generous smile.",
 (18, "kota"): ("Exactly one child on plain white paper, seen from the waist up. Kota from image 1, " + TEAM + ", with a "
   "plain white sweatband across his forehead below his three big spikes of hair and a plain wristband with no marks on "
   "each wrist, all drawn as outlines, front view, close: he hugs " + BALL + " low against his belly with both forearms "
   "crossed over it, his fingers tucked behind the ball, so the big star outline on the chest of his T-shirt shows clearly "
   "above the ball; his body faces the viewer, his head turns to his right and his eyes slide sideways to look over his "
   "shoulder to the right side of the picture; knitted eyebrows, tense and unsure, one sweat drop on his cheek drawn as an "
   "outline."),
 (19, "aiko"): ("Exactly one child on plain white paper. Aiko from image 1, " + BACK + ", seen from directly behind: she "
   "stands on both feet with both arms thrown straight up high above the head, both hands open with the palms facing "
   "forward, a thumb and four fingers spread wide on each hand; the whole back of her head is covered with hair drawn as "
   "many long smooth strand lines from the crown down to the nape, gathered into a long high ponytail tied with a big "
   "ribbon bow that hangs forward over her right shoulder. The face is hidden. Bare forehead and bare wrists: nothing on "
   "the head and nothing on the wrists."),
}
ACT = {(11, "KOTA"): "pushes a two-handed chest pass toward the right: both arms stretched out, both open hands on the "
                     "back of the ball as it leaves his fingertips, his front foot stepping forward",
       (22, "KOTA"): "pushes a two-handed pass forward toward Sho: both arms stretched out, both open hands on the back of "
                     "the ball as it leaves his fingertips"}
SEEDS = {(11, "kota"): (18, 19, 20, 21, 22, 23), (22, "kota"): (10, 11, 12, 13, 14, 15),
         (18, "kota"): (14, 15, 16, 17), (19, "aiko"): (13, 14, 15, 16)}


def main():
    for (n, lid), prompt in L.items():
        f = SP / f"scene_{n:02d}.json"
        d = json.loads(f.read_text(encoding="utf-8"))
        next(l for l in d["layers"] if l["id"] == lid)["prompt"] = prompt
        for c in d["named"]:
            if (n, c["id"]) in ACT:
                c["action"] = ACT[(n, c["id"])]
        note = "2026-12-04 batch 10: the ball in the layer ties both hands; hair strands on the back of the head"
        if note not in d.setdefault("review", []):
            d["review"].append(note)
        f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    targets = [f"{n}/{lid}~{v}" for (n, lid) in L for v in SEEDS[(n, lid)]]
    q = REPO / "queue" / "request.json"
    r = json.loads(q.read_text(encoding="utf-8"))
    r["targets"], r["run"] = targets, r.get("run", 25) + 1
    q.write_text(json.dumps(r, indent=1), encoding="utf-8")
    print(len(targets), "targets, run", r["run"])


if __name__ == "__main__":
    main()
