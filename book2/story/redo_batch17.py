"""Batch 17 (layer_pick wf_c05e74f1-6e4: 14/daichi none of 6; Klein draws the free hand at the hip or knees and the
body square to the viewer). The free hand now rests on his left knee (a place Klein puts hands by itself), the head is
bowed so the eyes look down at the ball, and the turn is left to compose.
   BOOK_DIR=book2 python book2/story/redo_batch17.py"""
import json
import pathlib

SP = pathlib.Path(__file__).with_name("specs_v2")
REPO = pathlib.Path(__file__).resolve().parents[2]
TEAM = ("in a plain team T-shirt with one big five-pointed star drawn as an outline on the chest only, the shorts hems "
        "drawn as outlines with white inside, knee-length shorts, white socks and sneakers")
P = ("Exactly one child on plain white paper. Daichi from image 1, a big round head, a chubby round body and short thick "
     "arms as in image 1, " + TEAM + ", a wide white bandage wrapped around his left knee between the shorts hem and the top "
     "of the sock, front view: feet wide apart and both sneakers flat on the floor, knees bent, body bent forward; one "
     "basketball drawn as a white outline with its curved seam lines bounces on the floor between his feet, as wide as his "
     "head, and his right hand is open on top of the ball, a thumb and four spread fingers; his left hand rests flat on his "
     "left knee; head bowed, eyes looking down at the ball, tongue out in concentration. Bare forehead and bare wrists: "
     "nothing on the head and nothing on the wrists.")
ACT = ("stands with feet wide apart, knees bent and both feet flat, his open right hand on top of the one basketball as it "
       "bounces on the floor between his feet, his left hand resting on his left knee, tongue out")


def main():
    f = SP / "scene_14.json"
    d = json.loads(f.read_text(encoding="utf-8"))
    next(l for l in d["layers"] if l["id"] == "daichi")["prompt"] = P
    for c in d["named"]:
        if c["id"] == "DAICHI":
            c["action"] = ACT
    d.setdefault("review", []).append("2026-12-04 batch 17: Daichi's free hand on his knee, head bowed to the ball")
    f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    targets = [f"14/daichi~{v}" for v in range(24, 30)]
    q = REPO / "queue" / "request.json"
    r = json.loads(q.read_text(encoding="utf-8"))
    r["targets"], r["run"] = targets, r.get("run", 32) + 1
    q.write_text(json.dumps(r, indent=1), encoding="utf-8")
    print(len(targets), "targets, run", r["run"])


if __name__ == "__main__":
    main()
