"""Batch 3 of the Book 2 composite redo (gate wf_c18141e6-e66: scene 19 q3, scene 21 q5).
Scene 19: a hand pile drawn as its own layer can never join five separately drawn children (lesson 29), so the
page shows the next beat of the same text - the "ONE TEAM!" shout - with all five arms thrown up from the middle
of the ring: a pose klein draws well and that needs no contact between layers.
Scene 21: Pip with his own short fluffy curls (not Kota's crest); Mina with three clear wavy lines and clean eyes.
   BOOK_DIR=book2 python book2/story/redo_batch3.py   (appends its targets to queue/request.json)"""
import json
import pathlib

SP = pathlib.Path(__file__).with_name("specs_v2")
REPO = pathlib.Path(__file__).resolve().parents[2]
TEAM = "in a plain team T-shirt with one big five-pointed star drawn as an outline on the chest, knee-length shorts, white socks and sneakers"
BACK = "in a team T-shirt seen from the back, the back of the T-shirt plain with nothing on it, knee-length shorts, white socks and sneakers"
RIV = "in a Riverside team T-shirt with three wavy lines drawn as outlines across the chest, shorts, socks and sneakers"
BARE = "Bare forehead and bare wrists: nothing on the head and nothing on the wrists."
ONE = "Exactly one child on plain white paper. {} from image 1, "
KOTA = ("Exactly one child on plain white paper. Kota from image 1, " + TEAM + ", with a plain white sweatband across his "
        "forehead below his three big spikes of hair and a plain wristband with no marks on each wrist, all drawn as outlines, ")
PONY = ("her long high ponytail, tied with a big ribbon bow on top of her head, hangs down her back to her shoulder blades, "
        "and her hair covers the whole back of her head")
UP = "both arms thrown straight up high above the head, both hands open with five spread fingers"

S19 = {
 "kota": KOTA + "front view, standing on both feet: " + UP + ", leaning a little to the right side of the picture; head "
   "tilted up, eyes looking up at his raised hands, mouth wide open in a happy shout, a determined grin.",
 "daichi": ONE.format("Daichi") + TEAM + ", front view, standing on both feet: " + UP + ", leaning a little to the left side "
   "of the picture; head tilted up, eyes looking up at his raised hands, mouth wide open in a big happy shout. " + BARE,
 "aiko": ONE.format("Aiko") + BACK + ", seen from directly behind: she stands on both feet with " + UP + ", her arms leaning "
   "toward the upper right of the picture; " + PONY + ". The face is hidden. " + BARE,
 "kenta": ONE.format("Kenta") + BACK + ", seen from directly behind: he stands on both feet with " + UP + ", his arms leaning "
   "toward the upper left of the picture; we see the back of his head with his swept-back spiky hair; the face is hidden. " + BARE,
 "sho": ONE.format("Sho") + BACK + ", seen from directly behind: he jumps a little with " + UP + "; we see the back of his "
   "head with the tall tuft of messy hair; the face is hidden. " + BARE,
}
S21 = {
 "pip": ONE.format("Pip") + RIV + ", with short fluffy curly hair lying close to his head, round cheeks and big shy eyes, a plain "
   "cuff on his left wrist only and nothing on his forehead, sits on the floor where he fell, side view facing left: one knee up, "
   "the other leg flat on the floor with both shins and both sneakers visible, his left hand flat on the floor behind him, his right "
   "arm reaching up toward the upper left with a bent elbow and an open hand with five fingers, looking up to the upper left with "
   "a grateful little smile.",
 "mina": ONE.format("Mina") + RIV + ", her long straight hair loose, clean thin outlines and normal round eyes, stands facing "
   "the viewer and claps her hands in front of her chest, smiling happily, her head turned a little to the left side of the "
   "picture. " + BARE,
}


def main():
    f = SP / "scene_19.json"
    d = json.loads(f.read_text(encoding="utf-8"))
    d["story_sentence"] = ("At the end of the time-out the five teammates stand in a tight ring and shout ONE TEAM!, all ten "
                           "arms thrown up together from the middle of the ring, Kota and big Daichi facing us with wide "
                           "open happy shouts.")
    act = {"KOTA": "throws both arms straight up from the middle of the ring, his wristbands high", "DAICHI": "throws both arms "
           "straight up from the middle of the ring", "AIKO": "seen from behind, throws both arms up toward the middle",
           "KENTA": "seen from behind, throws both arms up toward the middle", "SHO": "seen from behind, jumps a little with "
           "both arms up toward the middle"}
    for c in d["named"]:
        c["action"] = act[c["id"]]
        c["props"] = []
    d["props"] = {"team bench": 1, "water bottle": 2, "towel": 1, "basketball": 0}
    d["idea"] = ("ten raised hands meet in one bunch above the middle of the ring like the burst at the top of a firework, and "
                 "we look up between three very different heads of hair: a ponytail with a bow, a tiny tuft and swept-back spikes")
    d["reality"] = ["Daichi's head is a full head higher than Kota's; Sho, the smallest, stands at the bottom centre and hides "
                    "neither face", "every raised arm runs unbroken from a shoulder to an open five-fingered hand; nobody "
                    "holds a ball", "a time-out at the bench: all five wear the star team T-shirts and the shout shows only "
                    "as open mouths"]
    d["layers"] = [l for l in d["layers"] if l["id"] != "pile"]
    for l in d["layers"]:
        if l["id"] in S19:
            l["prompt"] = S19[l["id"]]
    d["compose"] = [c for c in d["compose"] if c.get("layer") != "pile"]
    d.setdefault("review", []).append("2026-12-04 batch 3: hand pile dropped (lesson 29); the ONE TEAM! shout with all arms up")
    f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    f = SP / "scene_21.json"
    d = json.loads(f.read_text(encoding="utf-8"))
    for l in d["layers"]:
        if l["id"] in S21:
            l["prompt"] = S21[l["id"]]
    d.setdefault("review", []).append("2026-12-04 batch 3: Pip's own curls (not Kota's crest), Mina's wave lines and clean eyes")
    f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    targets = [f"19/{k}~{v}" for k in S19 for v in (3, 4, 5)] + [f"21/{k}~{v}" for k in S21 for v in (3, 4, 5)]
    q = REPO / "queue" / "request.json"
    r = json.loads(q.read_text(encoding="utf-8"))
    r["targets"], r["run"] = targets, r.get("run", 15) + 1
    q.write_text(json.dumps(r, indent=1), encoding="utf-8")
    print(len(targets), "targets, run", r["run"])


if __name__ == "__main__":
    main()
