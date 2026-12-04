"""Batch 18 (gate wf_476b76b9-645: scenes 6 and 17 REDO q6).
  6/bg     the bg prompt still asked for the high camera (spec moved to eye level in batch 16) and s8's backboard is a
           round disc -> eye-level prompt with a plain rectangular backboard
  6/kenta  pupils centred: he shouts at the reader -> head in profile, nose and eyes pointing left
  17/kota  eyes on the viewer; palms mirrored -> head tilted back, eyes on his own fingertips, palms to the viewer
           with the thumbs pointing outward
  17/mina  eyes above the ball -> eyes on the ball just below her palm
  17/nana, 17/yumi  super-chibi (2.5 heads) -> 'about three and a third heads tall, not chibi'
   BOOK_DIR=book2 python book2/story/redo_batch18.py"""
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
HEADS = "about three and a third heads tall like the others in the book, not chibi, "
L = {
 (6, "bg"): ("An empty school gym at eye level, seen from the side: at the upper left a plain rectangular backboard drawn as "
   "an outline with a small square on it, the round hoop rim under it and the empty net hanging straight down; a long "
   "wooden floor below with floorboard lines, the painted key and a big painted free-throw circle on the floor at the "
   "right, whole and with empty floor around it; a plain wall with tall windows behind. No people and no balls."),
 (6, "kenta"): (ONE.format("Kenta") + TEAM + ", his head in profile facing the left side of the picture, his nose and his "
   "eyes pointing to the left: eyebrows raised high, a big friendly smile with his mouth open, calling; his left hand "
   "cupped beside his mouth; his right arm raised high with the open hand waving; feet apart, both sneakers flat on the "
   "floor. " + BARE),
 (17, "kota"): (KOTA + "side view facing right: he jumps with both feet off the ground and knees bent, both arms stretched "
   "up toward the upper right, both hands open with the palms facing the viewer and the thumbs pointing outward, four "
   "fingers spread on each hand, as if the ball has just left his fingertips; his head tilted back, his eyes looking up "
   "at his own fingertips, mouth open in surprise. His hands are empty."),
 (17, "mina"): (ONE.format("Mina") + "in a Riverside team T-shirt with three wavy lines drawn as outlines on the chest, "
   "shorts, socks and sneakers, at the top of a high jump, both feet off the ground with knees bent, three-quarter view "
   "facing left: her long right arm stretched straight up with the open hand, palm facing left, five spread fingers; her "
   "left arm out to the side with the open hand; her long loose hair flying; her eyes looking at a spot just below her "
   "raised palm, calm and focused. Her hands are empty. " + BARE),
 (17, "nana"): (ONE.format("Nana") + HEADS + "in her school uniform, sits on a short plain wooden bench drawn as outlines, "
   "front view, worried, her eyes looking to the right; two round cheer pom-poms drawn as outlines with white inside "
   "droop limply on her lap under her hands."),
 (17, "yumi"): (ONE.format("Yumi") + HEADS + "in her school uniform, with big round glasses drawn as outlines over her "
   "eyes, stands in a front view holding a flat clipboard up with both hands so its top edge is just under her nose and "
   "it covers her mouth; her worried eyes look to the right side of the picture over the clipboard."),
}
SEEDS = {(6, "bg"): (10, 11, 12, 13), (6, "kenta"): (10, 11, 12, 13), (17, "kota"): (10, 11, 12, 13),
         (17, "mina"): (13, 14, 15, 16), (17, "nana"): (14, 15, 16, 17), (17, "yumi"): (6, 7, 8, 9)}


def main():
    for (n, lid), prompt in L.items():
        f = SP / f"scene_{n:02d}.json"
        d = json.loads(f.read_text(encoding="utf-8"))
        next(l for l in d["layers"] if l["id"] == lid)["prompt"] = prompt
        note = "2026-12-04 batch 18: gaze by profile, palms with thumbs outward, house head count, rectangular backboard"
        if note not in d.setdefault("review", []):
            d["review"].append(note)
        f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    targets = [f"{n}/{lid}~{v}" for (n, lid) in L for v in SEEDS[(n, lid)]]
    q = REPO / "queue" / "request.json"
    r = json.loads(q.read_text(encoding="utf-8"))
    r["targets"], r["run"] = targets, r.get("run", 33) + 1
    q.write_text(json.dumps(r, indent=1), encoding="utf-8")
    print(len(targets), "targets, run", r["run"])


if __name__ == "__main__":
    main()
