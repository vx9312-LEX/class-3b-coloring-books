"""Batch 2 of the Book 2 composite redo (gate wf_fc421510-055: pages 5, 6, 7, 11, 14, 17, 18, 22 all REDO).
Rewrites only the failed layers with lessons 23-28 (concrete hand shapes, gaze as a page direction, signature
items as shapes, three-quarter front view for two-handed actions, plain shirt back on back views, bare-architecture
backgrounds) and queues three new seeds (~3, ~4, ~5) of each.   BOOK_DIR=book2 python book2/story/redo_batch2.py"""
import json
import pathlib

SP = pathlib.Path(__file__).with_name("specs_v2")
REPO = pathlib.Path(__file__).resolve().parents[2]
TEAM = "in a plain team T-shirt with one big five-pointed star drawn as an outline on the chest, knee-length shorts, white socks and sneakers"
BACK = "in a team T-shirt seen from the back, the back of the T-shirt plain with nothing on it, knee-length shorts, white socks and sneakers"
RIV = "in a Riverside team T-shirt with three wavy lines drawn as outlines on the chest, shorts, socks and sneakers"
BARE = "Bare forehead and bare wrists: nothing on the head and nothing on the wrists."
KOTA = ("Exactly one child on plain white paper. Kota from image 1, " + TEAM + ", with a plain white sweatband across his "
        "forehead below his three big spikes of hair and a plain wristband with no marks on each wrist, all drawn as outlines, ")
ONE = "Exactly one child on plain white paper. {} from image 1, "
PONY = ("her long high ponytail, tied with a big ribbon bow on top of her head, hangs down her back to her shoulder blades, "
        "and her hair covers the whole back of her head")

L = {
 (5, "kota"): KOTA + "runs straight toward the viewer while dribbling: body leaning forward, left sneaker flat on the floor, right foot "
   "lifted behind him; his right arm hangs down at his side with the open hand flat, palm facing the floor, five fingers spread, "
   "at the height of his right knee, as if pushing a ball down; his left fist pumps at his chest; eyes look straight ahead past "
   "the viewer, fierce and focused. His hands are empty.",
 (5, "aiko"): ONE.format("Aiko") + BACK + ", seen from directly behind: " + PONY + ". Her right arm is raised straight up high "
   "with the short sleeve edge showing and the open hand with five spread fingers; her left arm hangs at her side. The face is hidden. " + BARE,
 (6, "kota"): KOTA + "three-quarter view facing left, has just landed after a shot: both sneakers flat on the floor, his right arm "
   "stretched straight up high above his head with the wrist bent forward so the fingers point down like a swan's neck, his left "
   "hand low at his side; head tilted back, eyes looking up to the upper left, surprised, round open mouth. His hands are empty.",
 (6, "kenta"): ONE.format("Kenta") + TEAM + ", three-quarter view with his chest and face turned to the left side of the picture: "
   "eyebrows raised high, a big friendly smile with his mouth open, calling; his left hand cupped beside his mouth, his right arm "
   "raised high with the open hand waving; feet apart. Eager and happy. " + BARE,
 (7, "aiko"): ONE.format("Aiko") + BACK + ", seen from directly behind: she walks away from the viewer with slow steps, arms "
   "hanging at her sides; " + PONY + ". The face is hidden. " + BARE,
 (7, "sho"): ONE.format("Sho") + BACK + ", seen from directly behind: he walks away from the viewer with slow steps, arms hanging "
   "at his sides. A small white towel, drawn as an outline, lies across the back of his neck and over both shoulders. We see the back "
   "of his head with the tall tuft of messy hair; the face is hidden. " + BARE,
 (7, "kota"): KOTA + "three-quarter view facing right: he holds one basketball low against his belly with both arms wrapped around "
   "it, his chin above the ball, his mouth visible in a small pout, eyes looking down at the floor to the right, shoulders hunched.",
 (11, "kota"): KOTA + "three-quarter front view, body facing the viewer and turned a little to the right: he has just made a "
   "two-handed chest pass to the right: both arms stretched straight out in front of his chest toward the right side of the picture, "
   "both hands open with five spread fingers and the thumbs pointing down; two arms and two hands clearly visible; right foot "
   "stepping forward; eyebrows knitted in a doubtful frown, but trying. His hands are empty.",
 (11, "aiko"): ONE.format("Aiko") + TEAM + ", stands facing the viewer with her head and eyes turned to the left side of the "
   "picture: her right hand raised high with only the index finger pointing up, a closed notebook with a plain blank cover tucked "
   "under her left arm, mouth open calling out, a proud, encouraging smile. " + BARE,
 (11, "bg"): "An architectural line drawing of the side of an indoor sports hall at eye level: a wooden floor with two painted "
   "lines; on the back wall a short section of wall bars; on the floor at the right exactly three training cones in a row, each an "
   "outline cone with two open stripes; at the far left a basketball backboard mounted high on the wall, its hoop and net near the "
   "top edge of the picture, far above the floor. The floor is bare; the only objects are the wall bars, the three cones and the hoop.",
 (14, "daichi"): ONE.format("Daichi") + TEAM + ", front view, dribbling a ball between his legs: feet wide apart, both knees deeply "
   "bent, body bent forward; his right arm reaches down between his knees with the open hand flat and palm facing the ground at "
   "knee height, the hand away from his shorts; his left arm reaches back behind his left knee with the open hand ready; head bent "
   "forward, eyes looking down at the ground between his feet; tongue out in concentration. The T-shirt hem hangs straight over the "
   "waistband. His hands are empty. " + BARE,
 (14, "bg"): "An architectural line drawing of an outdoor school basketball court on a sunny afternoon, seen from a low point: "
   "painted ground lines; on the ground at the left exactly three training cones, each an outline with two open stripes; at the "
   "right a tall pole with the backboard and hoop high up near the top edge of the picture; a low fence and a school building with "
   "big windows behind. The ground is bare; the only objects on it are the three cones and the hoop pole.",
 (17, "kota"): KOTA + "side view facing right: he jumps with both feet off the ground and knees bent, both arms stretched up toward "
   "the upper right with both hands open, five spread fingers each, as if the ball has just left his fingertips; eyes wide looking "
   "up to the upper right, mouth open in surprise. His hands are empty.",
 (17, "mina"): ONE.format("Mina") + RIV + ", at the top of a high jump, both feet off the ground with knees bent, three-quarter "
   "view facing left: her long right arm stretched straight up with the open hand, palm facing left, five spread fingers; her left "
   "arm out to the side with the open hand, five fingers; her long loose hair flying; eyes looking up to the upper left, calm and "
   "focused. Her hands are empty. " + BARE,
 (17, "yumi"): ONE.format("Yumi") + "in her school uniform, with big round glasses drawn as outlines over her eyes, stands in a "
   "front view holding a flat clipboard up with both hands so its top edge is just under her nose and it covers her mouth; her "
   "worried eyes look to the right side of the picture over the clipboard.",
 (17, "nana"): ONE.format("Nana") + "in her school uniform, sits on a short plain wooden bench drawn as outlines, front view, head "
   "bowed and shoulders low, worried, her eyes looking to the right side of the picture. In her lap she holds two big round cheer "
   "pom-poms drawn as outlines of many thin strips, white inside, hanging limp toward the floor.",
 (18, "kota"): KOTA.replace("Exactly one child on plain white paper.", "Exactly one child on plain white paper, seen from the waist up.")
   + "front view, close: both forearms are in the picture and both hands wrap around one basketball held against his chest, the "
   "fingers of each hand curled around the sides of the ball, a wristband on each wrist; his body faces the viewer but his head "
   "turns to his right and his eyes slide sideways to look back over his shoulder to the right side of the picture; knitted "
   "eyebrows, tense and unsure, one sweat drop on his cheek drawn as an outline.",
 (22, "kota"): KOTA + "three-quarter front view, body turned toward the right side of the picture: he has just thrown a two-handed "
   "chest pass to the right: both arms stretched straight out from his chest toward the right with both hands open, five spread "
   "fingers, thumbs down; two arms and two hands clearly visible; front foot stepping forward to the right; eyes looking to the right "
   "after the ball; a bright, generous smile. His hands are empty.",
 (22, "mina"): ONE.format("Mina") + RIV + ", jumps facing the viewer with both knees bent and both feet tucked up off the ground, "
   "both long arms stretched straight up with open hands, five spread fingers each; her eyes turned down to the left side of the "
   "picture, surprised, mouth a small round O. Her hands are empty. " + BARE,
 (22, "sho"): ONE.format("Sho") + BACK + ", seen from directly behind: he leaps high off the floor with all his might, both knees "
   "bent and both feet tucked up behind him, the soles of both sneakers showing, both arms raised up in front of him with open "
   "hands and spread fingers, reaching for something high in front of him; his whole body including both feet inside the picture. "
   "We see the back of his head with the tall tuft of messy hair; the face is hidden. " + BARE,
}


def main():
    targets = []
    for (n, lid), prompt in L.items():
        f = SP / f"scene_{n:02d}.json"
        d = json.loads(f.read_text(encoding="utf-8"))
        lay = next(l for l in d["layers"] if l["id"] == lid)
        lay["prompt"] = prompt
        if (n, lid) == (18, "kota"):
            lay["kind"] = "closeup"
        note = "2026-12-04 batch 2: layers rewritten after gate wf_fc421510-055 (lessons 23-28)"
        if note not in d.setdefault("review", []):
            d["review"].append(note)
        f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
        targets += [f"{n}/{lid}~{v}" for v in (3, 4, 5)]
    q = REPO / "queue" / "request.json"
    r = json.loads(q.read_text(encoding="utf-8"))
    r["targets"], r["run"] = targets, r.get("run", 14) + 1
    q.write_text(json.dumps(r, indent=1), encoding="utf-8")
    print(len(targets), "targets, run", r["run"])


if __name__ == "__main__":
    main()
