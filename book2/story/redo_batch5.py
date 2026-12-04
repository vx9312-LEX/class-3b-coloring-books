"""Batch 5 of the Book 2 composite redo (gate wf_2b540f87-c97: scenes 5, 6, 7, 11, 14, 18 all REDO q5-q6).
Every failure lived inside a layer (hands with 4 or 6 digits, gaze, verb, a missing signature), so only the failing
layers are re-rolled, four seeds each (s6-s9), and each set is picked by the hard per-layer gate
(skill/anime-art-studio/workflows/layer_pick.js) before compose.
Prompt changes: plain T-shirt back for back views; Daichi's knee bandage named whenever legs show; Sho's towel by its
hanging ends; gooseneck follow-through for the released shot; a back-of-hands grip for the close-up; gaze as a
three-quarter turn of the whole body (lesson 32).
   BOOK_DIR=book2 python book2/story/redo_batch5.py"""
import json
import pathlib

SP = pathlib.Path(__file__).with_name("specs_v2")
REPO = pathlib.Path(__file__).resolve().parents[2]
TEAM = "in a plain team T-shirt with one big five-pointed star drawn as an outline on the chest, knee-length shorts, white socks and sneakers"
BACK = ("in a team T-shirt seen from the back, the back of the T-shirt plain with no star and nothing on it, knee-length "
        "shorts, white socks and sneakers")
BARE = "Bare forehead and bare wrists: nothing on the head and nothing on the wrists."
ONE = "Exactly one child on plain white paper. {} from image 1, "
KOTA = ("Exactly one child on plain white paper. Kota from image 1, " + TEAM + ", with a plain white sweatband across his "
        "forehead below his three big spikes of hair and a plain wristband with no marks on each wrist, all drawn as outlines, ")
KNEE = "a white bandage wrapped around his left knee, "
HAND5 = "each visible hand has a thumb and four fingers"

L = {
 (5, "kota"): KOTA + "runs straight toward the viewer while dribbling: body leaning forward, left sneaker flat on the floor, "
   "right foot lifted behind him; his right arm hangs down at his side with the open hand flat, palm facing the floor, "
   "at the height of his right knee, as if pushing a ball down; his left fist pumps at his chest; " + HAND5 + "; eyes look "
   "straight ahead past the viewer, fierce and focused. His hands are empty.",
 (5, "aiko"): ONE.format("Aiko") + BACK + ", seen from directly behind: her long high ponytail, tied with a big ribbon bow "
   "on top of her head, hangs down her back to her shoulder blades. Her right arm is raised straight up high with the "
   "open hand, a thumb and four spread fingers; her left arm hangs at her side. The face is hidden. " + BARE,
 (5, "daichi"): ONE.format("Daichi") + BACK + ", " + KNEE + "seen from directly behind: he stands with feet apart, his left "
   "arm raised straight up high with the open hand, the thumb on the side nearest his head and four spread fingers, his "
   "right arm relaxed at his side. We see the back of his head with its messy short hair drawn only as outlines; the face "
   "is hidden. " + BARE,
 (6, "kota"): KOTA + "side view facing left, has just landed after a shot: both sneakers flat on the floor, his right arm "
   "stretched up and forward toward the upper left with the wrist bent forward so the fingers hang down like a swan's "
   "neck, his left hand low at his side; head tilted back, eyes looking up to the upper left, surprised, round open "
   "mouth. His hands are empty.",
 (7, "kota"): KOTA + "turned away from the viewer in a lost profile, seen from behind his left shoulder: he hugs one "
   "basketball against his chest with both arms, his head bowed, only his cheek, the tip of his nose and a pouting lower "
   "lip showing, eyes looking down at the floor, shoulders hunched.",
 (7, "daichi"): ONE.format("Daichi") + TEAM + ", " + KNEE + "stands upright in a three-quarter view turned to the right, "
   "looking down to the right with a gentle, worried frown and kind eyes; his right hand rests open and flat on his own "
   "chest, the thumb on top and four fingers together pointing across the chest; his left arm hangs relaxed at his side. "
   + BARE,
 (7, "sho"): ONE.format("Sho") + BACK + ", seen from directly behind: he walks away from the viewer with slow steps, arms "
   "hanging at his sides. A long white towel hangs around his neck: its two long ends with fringed tips hang down over "
   "both shoulders to the middle of his back. We see the back of his head with the tall tuft of messy hair; the face is "
   "hidden. " + BARE,
 (11, "kota"): KOTA + "three-quarter front view, body turned to the right: he has just made a two-handed chest pass to the "
   "right: both arms stretched straight out in front of his chest toward the right side of the picture, the two hands "
   "side by side a hand-width apart, each on its own wrist, palms facing outward and thumbs pointing down; right foot "
   "stepping forward; eyebrows knitted in a doubtful frown, but trying. His hands are empty.",
 (11, "aiko"): ONE.format("Aiko") + TEAM + ", three-quarter view with her body and whole head turned toward the left side "
   "of the picture, eyes on something at the left: her right hand raised high with only the index finger pointing up, a "
   "closed notebook with a plain blank cover tucked under her left arm, mouth open calling out, a proud, encouraging "
   "smile. " + BARE,
 (14, "daichi"): ONE.format("Daichi") + TEAM + ", " + KNEE + "front view: feet wide apart, both knees deeply bent, body "
   "bent forward; his right arm reaches down between his knees with the open hand flat, palm facing the ground at knee "
   "height, away from his shorts; his left arm reaches back behind his left knee with the open hand ready; " + HAND5 +
   "; head bent forward, eyes looking down at the ground between his feet; tongue out in concentration. His hands are "
   "empty. " + BARE,
 (18, "kota"): "Exactly one child on plain white paper, seen from the waist up. Kota from image 1, " + TEAM + ", with a "
   "plain white sweatband across his forehead below his three big spikes of hair and a plain wristband with no marks on "
   "each wrist, all drawn as outlines, front view, close: he holds one basketball tight against his chest; the backs of "
   "both hands face the viewer, four fingers of each hand curled over the top and sides of the ball, the thumbs "
   "underneath; his body faces the viewer but his head turns to his right and his eyes slide sideways to look back over "
   "his shoulder to the right side of the picture; knitted eyebrows, tense and unsure, one sweat drop on his cheek drawn "
   "as an outline.",
}


def main():
    for (n, lid), prompt in L.items():
        f = SP / f"scene_{n:02d}.json"
        d = json.loads(f.read_text(encoding="utf-8"))
        hit = next(l for l in d["layers"] if l["id"] == lid)
        hit["prompt"] = prompt
        note = "2026-12-04 batch 5: re-roll failing layers under the hard per-layer gate"
        if note not in d.setdefault("review", []):
            d["review"].append(note)
        f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    targets = [f"{n}/{lid}~{v}" for (n, lid) in L for v in (6, 7, 8, 9)]
    q = REPO / "queue" / "request.json"
    r = json.loads(q.read_text(encoding="utf-8"))
    r["targets"], r["run"] = targets, r.get("run", 18) + 1
    q.write_text(json.dumps(r, indent=1), encoding="utf-8")
    print(len(targets), "targets, run", r["run"])


if __name__ == "__main__":
    main()
