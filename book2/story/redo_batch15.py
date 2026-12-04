"""Batch 15 (gate wf_f29c0838-86a: scene 18 REDO q6, only Aiko's layer wrong).
The far-figure line fix made Aiko's face readable for the first time: her hand lay over her mouth (a gasp). Lesson:
never 'cupped' for a calling child; both arms wave high with a wide open smile, mood written as face parts.
   BOOK_DIR=book2 python book2/story/redo_batch15.py"""
import json
import pathlib

SP = pathlib.Path(__file__).with_name("specs_v2")
REPO = pathlib.Path(__file__).resolve().parents[2]
TEAM = ("in a plain team T-shirt with one big five-pointed star drawn as an outline on the chest only, the shorts hems "
        "drawn as outlines with white inside, knee-length shorts, white socks and sneakers")
L = {(18, "aiko"): ("Exactly one child on plain white paper. Aiko from image 1, " + TEAM + ", her high ponytail with the "
     "big ribbon bow, faces the viewer, standing on both feet: both arms raised high above her head waving, both hands "
     "open with a thumb and four spread fingers; a wide open smiling mouth calling out, eyebrows raised, bright happy "
     "eyes. Bare forehead and bare wrists: nothing on the head and nothing on the wrists.")}
ACT = {(18, "AIKO"): "waves both arms high and calls to Kota with a wide open smile"}


def main():
    for (n, lid), prompt in L.items():
        f = SP / f"scene_{n:02d}.json"
        d = json.loads(f.read_text(encoding="utf-8"))
        next(l for l in d["layers"] if l["id"] == lid)["prompt"] = prompt
        for c in d["named"]:
            if (n, c["id"]) in ACT:
                c["action"] = ACT[(n, c["id"])]
        d.setdefault("review", []).append("2026-12-04 batch 15: Aiko waves both arms with an open smile (no hand at the mouth)")
        f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    targets = [f"18/aiko~{v}" for v in (3, 4, 5, 6)]
    q = REPO / "queue" / "request.json"
    r = json.loads(q.read_text(encoding="utf-8"))
    r["targets"], r["run"] = targets, r.get("run", 30) + 1
    q.write_text(json.dumps(r, indent=1), encoding="utf-8")
    print(len(targets), "targets, run", r["run"])


if __name__ == "__main__":
    main()
