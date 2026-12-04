"""Batch 14 (gate wf_2904bc82-f31: scene 11 REDO q5).
  11/kota  s20 had six digits on the passing hand -> re-roll the one-handed push pass, thumb named apart
  11/bg    bg_s4 was a gym corner (no floor under Aiko's spot) -> a straight side view: the wall/floor line level
           across the whole picture at about 60% of the height, open floor in the middle, cones at the far right
   BOOK_DIR=book2 python book2/story/redo_batch14.py"""
import json
import pathlib

SP = pathlib.Path(__file__).with_name("specs_v2")
REPO = pathlib.Path(__file__).resolve().parents[2]
TEAM = ("in a plain team T-shirt with one big five-pointed star drawn as an outline on the chest only, the shorts hems "
        "drawn as outlines with white inside, knee-length shorts, white socks and sneakers")
KOTA = ("Exactly one child on plain white paper. Kota from image 1, " + TEAM + ", with a plain white sweatband across his "
        "forehead below his three big spikes of hair and a plain wristband with no marks on each wrist, all drawn as outlines, ")
L = {
 (11, "kota"): (KOTA + "three-quarter view turned to the right: he has just made a one-handed push pass to the right: his "
   "right arm stretched straight out toward the right, the hand open with the palm toward the right, four fingers "
   "together pointing up and the thumb apart from them; his left arm hangs at his side with a loose fist; his right foot "
   "steps toward the right; eyebrows knitted in a doubtful frown, eyes to the right. His hands are empty."),
 (11, "bg"): ("An architectural line drawing of the side of an indoor sports hall, seen straight from the side at eye "
   "level: the line where the back wall meets the wooden floor runs straight and level across the whole picture at a "
   "little below the middle, the floor below it with two painted lines running level across; on the back wall in the "
   "middle a short section of wall bars standing on the floor; on the floor at the far right exactly three training cones "
   "in a row, each an outline cone with two open stripes; at the far left a basketball backboard mounted high on the "
   "wall, its hoop and net near the top edge of the picture. Open empty floor in the middle and at the left. No people, "
   "no balls."),
}
SEEDS = {(11, "kota"): (24, 25, 26, 27, 28, 29), (11, "bg"): (6, 7, 8, 9)}


def main():
    for (n, lid), prompt in L.items():
        f = SP / f"scene_{n:02d}.json"
        d = json.loads(f.read_text(encoding="utf-8"))
        next(l for l in d["layers"] if l["id"] == lid)["prompt"] = prompt
        note = "2026-12-04 batch 14: 11/kota five digits named; bg as a level side view with open floor"
        if note not in d.setdefault("review", []):
            d["review"].append(note)
        f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    targets = [f"{n}/{lid}~{v}" for (n, lid) in L for v in SEEDS[(n, lid)]]
    q = REPO / "queue" / "request.json"
    r = json.loads(q.read_text(encoding="utf-8"))
    r["targets"], r["run"] = targets, r.get("run", 29) + 1
    q.write_text(json.dumps(r, indent=1), encoding="utf-8")
    print(len(targets), "targets, run", r["run"])


if __name__ == "__main__":
    main()
