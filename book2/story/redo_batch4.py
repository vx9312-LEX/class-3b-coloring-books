"""Batch 4 of the Book 2 composite redo (gate wf_c230f9eb-e3e: scene 19 q6, scene 21 q6).
The sheets were fixed first (book2/story/fix_sheets_code.py): wave lines on MINA and PIP, Pip's cuff, DAICHI_J
without solid black. Lesson 31: the sheet wins over text, so a wrong sheet is fixed in the sheet.
Scene 19: new Daichi (clean sheet); back views told apart by silhouette (Aiko's ponytail over one shoulder with a smooth
nape; Kenta three-quarter from behind with his cheek in profile; Sho kept, smallest by size).
Scene 21: new Pip and Mina from the fixed sheets; both far girls about three and a half heads tall, turned to the boys.
   BOOK_DIR=book2 python book2/story/redo_batch4.py   (writes the specs and queue/request.json)"""
import json
import pathlib

SP = pathlib.Path(__file__).with_name("specs_v2")
REPO = pathlib.Path(__file__).resolve().parents[2]
TEAM = "in a plain team T-shirt with one big five-pointed star drawn as an outline on the chest, knee-length shorts, white socks and sneakers"
BACK = "in a team T-shirt seen from the back, the back of the T-shirt plain with nothing on it, knee-length shorts, white socks and sneakers"
RIV = "in the Riverside team shirt from image 1 with three wavy lines drawn as outlines across the chest, shorts, socks and sneakers"
BARE = "Bare forehead and bare wrists: nothing on the head and nothing on the wrists."
ONE = "Exactly one child on plain white paper. {} from image 1, "
SHORT = "a big head and a short body, about three and a half heads tall like a young child, "
UP = "both arms thrown straight up high above the head, both hands open with five spread fingers"

S19 = {
 "daichi": ONE.format("Daichi") + TEAM + ", front view, standing on both feet: " + UP + "; head tilted up, mouth wide open "
   "in a big happy shout, his hair drawn only as outlines with white inside. " + BARE,
 "aiko": ONE.format("Aiko") + BACK + ", seen from directly behind: she stands on both feet with " + UP + "; her long high "
   "ponytail with a big ribbon bow hangs forward over her right shoulder, and the back of her head is smooth round hair "
   "that ends in one smooth curved line above a bare neck. The face is hidden. " + BARE,
 "kenta": ONE.format("Kenta") + BACK + ", seen from behind and a little from his left side: he stands on both feet with "
   + UP + "; his head is turned so his left cheek, left ear and the tip of his nose show in profile, his swept-back spiky "
   "hair points backward. " + BARE,
}
S21 = {
 "pip": ONE.format("Pip") + RIV + ", his short messy hair and round cheeks as in image 1, a plain cuff on his left wrist "
   "and nothing on his forehead, sits on the floor where he fell, side view facing left: one knee bent up, the other leg "
   "stretched flat on the floor in front of him with its shin and sneaker fully visible, his left hand flat on the floor "
   "behind him, his right arm reaching up toward the upper left with a bent elbow and an open hand with five fingers, "
   "looking up to the upper left with a grateful little smile.",
 "mina": ONE.format("Mina") + RIV + ", " + SHORT + "her long straight hair loose, her hands empty, three-quarter view with "
   "her body and whole head turned toward the left side of the picture, her eyes on something at the left, she claps her "
   "hands in front of her chest, smiling happily, both sneakers drawn as outlines with white inside. " + BARE,
 "aiko": ONE.format("Aiko") + TEAM + ", " + SHORT + "her high ponytail with the big ribbon bow, three-quarter view with "
   "her body and whole head turned toward the left side of the picture, her eyes on something at the left, she claps her "
   "hands in front of her chest, smiling happily. " + BARE,
}


def main():
    f = SP / "scene_19.json"
    d = json.loads(f.read_text(encoding="utf-8"))
    for l in d["layers"]:
        if l["id"] in S19:
            l["prompt"] = S19[l["id"]]
    d.setdefault("review", []).append("2026-12-04 batch 4: clean Daichi sheet; back views told apart by silhouette; "
                                      "ring recomposed with hidden far legs and code bottles")
    f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    f = SP / "scene_21.json"
    d = json.loads(f.read_text(encoding="utf-8"))
    for l in d["layers"]:
        if l["id"] in S21:
            l["prompt"] = S21[l["id"]]
    for c in d["named"]:
        if c["id"] == "KOTA":     # side view facing right: the reaching hand nearest us is his left (lesson 26)
            c["action"] = ("has stopped running and bends forward with his open hand nearest us, wristband drawn as an "
                           "outline, held out to Pip, the two hands a finger-width apart")
    d.setdefault("review", []).append("2026-12-04 batch 4: Pip and Mina from the fixed wave-shirt sheets; far girls "
                                      "three and a half heads tall, turned to the boys")
    f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    targets = [f"19/{k}~{v}" for k in S19 for v in (6, 7, 8)] + [f"21/{k}~{v}" for k in S21 for v in (6, 7, 8)]
    q = REPO / "queue" / "request.json"
    r = json.loads(q.read_text(encoding="utf-8"))
    r["targets"], r["run"] = targets, r.get("run", 16) + 1
    q.write_text(json.dumps(r, indent=1), encoding="utf-8")
    print(len(targets), "targets, run", r["run"])


if __name__ == "__main__":
    main()
