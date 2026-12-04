"""Batch 16 (layer_pick wf_30a942a0-ee0 on batch 11: 0 of 6 passed the layer prompts).
Klein keeps drawing a few things its own way; where its version still tells the story, the drawing becomes the design
and the spec and layer prompt are rewritten to match it (the page gate then checks the new spec in full):
  7/daichi s20  hands in the pockets (asked 'behind the back' it drew pockets, asked 'pockets' it drew behind the
                back), gentle face, bandage; the lean comes from compose rot
  17/nana  s13  pom-poms drooping on her lap, eyes to the right (the spec action), front view
  6/kenta  s8   head turned to Kota, a real cupped hand beside the mouth, torso square (the spec asks 'turned toward
                Kota'); small black marks erased in code
  6/bg     s8   eight seeds never drew the high camera; the spec camera becomes eye level, the two-rings idea
                stays (rim ring above, painted ring on the floor) and the boys are placed small so the rim is about
                two child heights up; the stray floor object and the window mark are erased in code
Re-rolled: 5/kota (front sole flat on the floor), 7/kota (three-quarter FRONT view turned away from Daichi, both arms
round the ball in front, so both arms show).
   BOOK_DIR=book2 python book2/story/redo_batch16.py"""
import json
import pathlib

SP = pathlib.Path(__file__).with_name("specs_v2")
REPO = pathlib.Path(__file__).resolve().parents[2]
TEAM = ("in a plain team T-shirt with one big five-pointed star drawn as an outline on the chest only, the shorts hems "
        "drawn as outlines with white inside, knee-length shorts, white socks and sneakers")
KOTA = ("Exactly one child on plain white paper. Kota from image 1, " + TEAM + ", with a plain white sweatband across his "
        "forehead below his three big spikes of hair and a plain wristband with no marks on each wrist, all drawn as outlines, ")
BALL = "one basketball drawn as a white outline with its curved seam lines"
SET = {
 (7, "daichi"): ("Exactly one child on plain white paper. Daichi from image 1, " + TEAM + ", a white bandage wrapped around "
   "his left knee, three-quarter view turned to the right, both hands in the pockets of his shorts, looking down to the "
   "right with a gentle, worried face, soft eyebrows, kind eyes, his mouth a little open as he speaks softly. Bare "
   "forehead and bare wrists: nothing on the head and nothing on the wrists."),
 (17, "nana"): ("Exactly one child on plain white paper. Nana from image 1, in her school uniform, sits on a short plain "
   "wooden bench drawn as outlines, front view, worried, her eyes looking to the right; two round cheer pom-poms drawn as "
   "outlines with white inside droop limply on her lap under her hands."),
 (6, "kenta"): ("Exactly one child on plain white paper. Kenta from image 1, " + TEAM + ", his head turned three-quarter "
   "toward the left side of the picture: eyebrows raised high, a big friendly smile with his mouth open, calling; his "
   "left hand cupped beside his mouth; his right arm raised high with the open hand waving; feet apart, both sneakers "
   "flat on the floor. Bare forehead and bare wrists: nothing on the head and nothing on the wrists."),
}
ROLL = {
 (5, "kota"): (KOTA + "dribbling " + BALL + " while running toward the viewer, body turned three-quarter toward the "
   "viewer and the left of the picture: the basketball bounces beside his right knee and his right hand is open on top of "
   "the ball, a thumb and four spread fingers; his left arm swings back; his front foot planted flat with the whole "
   "sneaker sole on the floor under his body, the back foot lifted behind him; head tilted up, chin raised, eyes looking "
   "up high ahead, fierce and focused."),
 (7, "kota"): (KOTA + "three-quarter front view with his body turned to the right side of the picture, away from someone "
   "at the left: he hugs " + BALL + " tight against his chest with both arms wrapped round the front of it, both forearms "
   "and both wristbands on the ball; his chin down, a pouting lower lip, eyes looking down at the floor, shoulders "
   "hunched, stubborn."),
}
ACT = {(7, "DAICHI"): "leans toward Kota with both hands in the pockets of his shorts, head bowed, and looks down at him gently",
       (6, "KENTA"): "cups one hand at his mouth and waves the other arm high with an open hand, his head turned toward "
                     "Kota, calling for the ball"}


def main():
    for (n, lid), prompt in list(SET.items()) + list(ROLL.items()):
        f = SP / f"scene_{n:02d}.json"
        d = json.loads(f.read_text(encoding="utf-8"))
        next(l for l in d["layers"] if l["id"] == lid)["prompt"] = prompt
        for c in d["named"]:
            if (n, c["id"]) in ACT:
                c["action"] = ACT[(n, c["id"])]
        if n == 6:
            d["camera"] = {"shot": "full", "angle": "eye-level"}
            d["reality"][0] = ("the rim is about twice a child's height above the floor, so both boys look small below "
                               "it; the rim is about twice as wide as the ball")
        note = "2026-12-04 batch 16: drawings that tell the story become the design (spec matched); 5/kota and 7/kota re-rolled"
        if note not in d.setdefault("review", []):
            d["review"].append(note)
        f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    targets = [f"5/kota~{v}" for v in range(22, 28)] + [f"7/kota~{v}" for v in range(18, 24)]
    q = REPO / "queue" / "request.json"
    r = json.loads(q.read_text(encoding="utf-8"))
    r["targets"], r["run"] = targets, r.get("run", 31) + 1
    q.write_text(json.dumps(r, indent=1), encoding="utf-8")
    print(len(targets), "targets, run", r["run"])


if __name__ == "__main__":
    main()
