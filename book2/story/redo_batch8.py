"""Batch 8 of the Book 2 composite redo (layer_pick wf_60ab3d0b-9b7: 0 of 7 batch-6 layers passed).
Code-fixed instead (book2/story/fix_layers_code.py): 7/kota s10 (back star erased), 14/daichi s11 (knee bandage),
21/pip s13 (wrist cuff). A code thumb on 6/kota looked pasted on, so that layer is re-rolled.
Re-rolled with poses Klein can draw:
  5/kota   8 of 8 seeds drew fists and no ball -> the ball is the subject, the open hand pressing on top of it
  6/kota   4 digits on the raised palm        -> the thumb named as sticking out sideways, apart from the fingers
  7/daichi a hand always came to the front    -> both hands in the pockets of his shorts (hidden by a real thing)
  11/kota  the far arm vanished in 3/4 view   -> front view, both arms reach to the picture's right side by side
   BOOK_DIR=book2 python book2/story/redo_batch8.py"""
import json
import pathlib

SP = pathlib.Path(__file__).with_name("specs_v2")
REPO = pathlib.Path(__file__).resolve().parents[2]
TEAM = ("in a plain team T-shirt with one big five-pointed star drawn as an outline on the chest only, the shorts hems "
        "drawn as outlines with white inside, knee-length shorts, white socks and sneakers")
KOTA = ("Exactly one child on plain white paper. Kota from image 1, " + TEAM + ", with a plain white sweatband across his "
        "forehead below his three big spikes of hair and a plain wristband with no marks on each wrist, all drawn as outlines, ")
BALL = "one basketball drawn as a white outline with its curved seam lines"
L = {
 (5, "kota"): (KOTA + "dribbling " + BALL + " while running toward the viewer, three-quarter view turned to the left of "
   "the picture: the basketball bounces beside his right knee and his right hand is open and pressing down on top of the "
   "ball, five fingers spread over it; his left arm swings back, the hand loose; body leaning forward, one sneaker on the "
   "floor and the other lifted behind; eyes looking ahead and up, fierce and focused."),
 (6, "kota"): (KOTA + "side view facing left, has just landed after a shot: both sneakers flat on the floor, his right arm "
   "stretched high toward the upper left with the hand open, palm facing forward, four fingers spread and the thumb "
   "sticking out to the side, apart from the fingers; his left arm hangs low at his side; head tilted back, eyes looking "
   "up to the upper left, surprised, round open mouth. His hands are empty."),
 (7, "daichi"): ("Exactly one child on plain white paper. Daichi from image 1, " + TEAM + ", a white bandage wrapped around "
   "his left knee, three-quarter view turned to the right, leaning a little forward toward the right, both hands pushed "
   "into the pockets of his shorts so the hands are hidden, looking down to the right with a gentle, worried frown and "
   "kind eyes, his mouth a little open as he speaks softly. Bare forehead and bare wrists: nothing on the head and "
   "nothing on the wrists."),
 (11, "kota"): (KOTA + "front view: he has just made a two-handed chest pass to the right side of the picture: both arms "
   "stretched out side by side toward the right at chest height, the left arm and the right arm both fully visible, both "
   "hands open with five spread fingers, palms facing the right, a gap between the two hands; his right foot steps toward "
   "the right; his head turned to the right, eyebrows knitted in a doubtful frown. His hands are empty."),
}
ACT = {(7, "DAICHI"): "leans a little toward Kota with both hands in the pockets of his shorts and looks down at him gently"}


def main():
    for (n, lid), prompt in L.items():
        f = SP / f"scene_{n:02d}.json"
        d = json.loads(f.read_text(encoding="utf-8"))
        next(l for l in d["layers"] if l["id"] == lid)["prompt"] = prompt
        for c in d["named"]:
            if (n, c["id"]) in ACT:
                c["action"] = ACT[(n, c["id"])]
        note = "2026-12-04 batch 8: poses Klein can draw (ball as subject, named thumb, hands in pockets, front-view pass)"
        if note not in d.setdefault("review", []):
            d["review"].append(note)
        f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    targets = [f"{n}/{lid}~{v}" for (n, lid) in L for v in (14, 15, 16, 17)]
    q = REPO / "queue" / "request.json"
    r = json.loads(q.read_text(encoding="utf-8"))
    r["targets"], r["run"] = targets, r.get("run", 23) + 1
    q.write_text(json.dumps(r, indent=1), encoding="utf-8")
    print(len(targets), "targets, run", r["run"])


if __name__ == "__main__":
    main()
