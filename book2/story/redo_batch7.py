"""Batch 7 of the Book 2 composite redo (gate wf_92677732-3d7: scenes 17, 18, 19, 22 all REDO q4-q6).
Layer faults the gate found, each re-rolled with four new seeds and picked by layer_pick before compose:
  17/kota  a raised hand with 4 digits             -> open palms facing forward, the one shape Klein draws well
  17/nana  one black hatched pom-pom mass          -> two separate round pom-poms, white inside, one in each hand
  18/kota  the ball hid the star on his chest      -> ball held low at the belly, the star outline above it
  19/sho   same round spiky crown as Kenta         -> ONE tall single tuft like a candle flame, short hair round it
  19/kenta same crown as Sho                       -> long spikes swept back flat toward the nape
  19/daichi legs drawn as one cup, 'R' on a sleeve -> seen from the hips up, plain sleeves
  19/aiko  raised hand with 4 digits               -> re-roll, same idea
  22/kota  pass arms missing                       -> the 11/kota wording (palms pushed flat, gap between hands)
  22/mina  one leg, determined brows               -> two bent legs each with its own sneaker, eyebrows raised high
  22/sho   4 digits, hair mass too big             -> small single tuft, open palms
   BOOK_DIR=book2 python book2/story/redo_batch7.py"""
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
ONE = "Exactly one child on plain white paper. {} from image 1, "
BARE = "Bare forehead and bare wrists: nothing on the head and nothing on the wrists."
RIV = "in the Riverside team shirt from image 1 with three wavy lines drawn as outlines across the chest, shorts, socks and sneakers"
PALMS = "both hands open with the palms facing forward, a thumb and four fingers spread wide on each hand"
UP = "both arms thrown straight up high above the head, " + PALMS
TUFT = ("his hair is short and close to the head all round, with ONE single tall tuft standing straight up from the top "
        "of his head like a candle flame")

L = {
 (17, "kota"): (KOTA + "side view facing right: he jumps with both feet off the ground and knees bent, both arms stretched "
   "up toward the upper right, " + PALMS + ", as if the ball has just left his fingertips; eyes wide looking up to the "
   "upper right, mouth open in surprise. His hands are empty."),
 (17, "nana"): (ONE.format("Nana") + "in her school uniform, sits on a short plain wooden bench drawn as outlines, front "
   "view, head bowed and shoulders low, worried, her eyes looking to the right side of the picture. She holds two separate "
   "round cheer pom-poms, one in each hand, resting on her knees: each pom-pom is a round puff drawn as an outline with a "
   "few thin strip lines and white inside, no black."),
 (18, "kota"): ("Exactly one child on plain white paper, seen from the waist up. Kota from image 1, " + TEAM + ", with a "
   "plain white sweatband across his forehead below his three big spikes of hair and a plain wristband with no marks on "
   "each wrist, all drawn as outlines, front view, close: he holds one basketball low in front of his belly with both "
   "hands, so the big star outline on the chest of his T-shirt shows clearly above the ball; the backs of both hands face "
   "the viewer with the fingers curled round the ball; his body faces the viewer but his head turns to his right and his "
   "eyes slide sideways to look over his shoulder to the right side of the picture; knitted eyebrows, tense and unsure, "
   "one sweat drop on his cheek drawn as an outline."),
 (19, "sho"): (ONE.format("Sho") + BACK + ", seen from directly behind: he jumps a little with " + UP + "; we see the back "
   "of his head: " + TUFT + "; the face is hidden. " + BARE),
 (19, "kenta"): (ONE.format("Kenta") + BACK + ", seen from behind and a little from his left side: he stands on both feet "
   "with " + UP + "; his head is turned so his left cheek, left ear and the tip of his nose show in profile; his hair is "
   "combed straight back: long flat spikes lying back along the head and pointing down to his nape, none standing up. "
   + BARE),
 (19, "daichi"): (ONE.format("Daichi") + TEAM + ", both sleeves plain with no letters, seen from the hips up, front view: "
   + UP + "; head tilted up, mouth wide open in a big happy shout, his messy short spiky hair drawn only as outlines with "
   "white inside. " + BARE),
 (19, "aiko"): (ONE.format("Aiko") + BACK + ", seen from directly behind: she stands on both feet with " + UP + "; her long "
   "high ponytail with a big ribbon bow hangs forward over her right shoulder, and the back of her head is smooth round "
   "hair that ends in one smooth curved line above a bare neck. The face is hidden. " + BARE),
 (22, "kota"): (KOTA + "three-quarter front view, body turned to the right, both arms fully visible from the shoulders: he "
   "has just thrown a two-handed chest pass to the right: both arms stretched straight out toward the right side of the "
   "picture at chest height, both hands open with all five fingers spread, palms pushed flat toward the right, the two "
   "hands apart with a gap between them, neither hand touching the other; front foot stepping forward to the right; eyes "
   "looking to the right after the ball; a bright, generous smile. His hands are empty."),
 (22, "mina"): (ONE.format("Mina") + RIV + ", her long straight hair loose, jumps facing the viewer with both arms "
   "stretched straight up, " + PALMS + "; both knees bent and both legs tucked up under her, two legs each with its own "
   "sneaker; her eyebrows raised high and her eyes wide, looking down to the left side of the picture, surprised, mouth a "
   "small round O. Her hands are empty. " + BARE),
 (22, "sho"): (ONE.format("Sho") + BACK + ", seen from directly behind: he leaps high off the floor with both knees bent "
   "and both feet tucked up behind him, the soles of both sneakers showing, both arms raised up in front of him, " + PALMS +
   ", reaching for something high in front of him; his whole body including both feet inside the picture. We see the back "
   "of his head: " + TUFT + "; the face is hidden. " + BARE),
}
SEEDS = {(19, "kenta"): (9, 10, 11, 12), (19, "daichi"): (9, 10, 11, 12), (19, "aiko"): (9, 10, 11, 12),
         (22, "mina"): (9, 10, 11, 12), (18, "kota"): (10, 11, 12, 13), (17, "kota"): (6, 7, 8, 9)}


def main():
    for (n, lid), prompt in L.items():
        f = SP / f"scene_{n:02d}.json"
        d = json.loads(f.read_text(encoding="utf-8"))
        next(l for l in d["layers"] if l["id"] == lid)["prompt"] = prompt
        note = "2026-12-04 batch 7: gate 17/18/19/22 layer faults re-rolled (digits, star, look-alike hair, legs)"
        if note not in d.setdefault("review", []):
            d["review"].append(note)
        f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    targets = [f"{n}/{lid}~{v}" for (n, lid) in L for v in SEEDS.get((n, lid), (6, 7, 8, 9))]
    q = REPO / "queue" / "request.json"
    r = json.loads(q.read_text(encoding="utf-8"))
    r["targets"], r["run"] = targets, r.get("run", 22) + 1
    q.write_text(json.dumps(r, indent=1), encoding="utf-8")
    print(len(targets), "targets, run", r["run"])


if __name__ == "__main__":
    main()
