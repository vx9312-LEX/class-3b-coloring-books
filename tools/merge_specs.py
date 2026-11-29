"""Merge per-scene spec files (<book>/story/specs_v2/scene_NN.json) into <book>/story/scenes_v2.json.

  BOOK_DIR=book2 python tools/merge_specs.py        (then run tools/validate_specs.py)
Scenes with the same number are replaced; tags and roster in scenes_v2.json are kept.
"""
import json
import os
import pathlib

REPO = pathlib.Path(__file__).resolve().parent.parent
ROOT = pathlib.Path(os.environ["BOOK_DIR"]).resolve() if os.environ.get("BOOK_DIR") else REPO


def main():
    f = ROOT / "story" / "scenes_v2.json"
    d = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {"tags": {}, "roster": {}, "scenes": []}
    by_n = {s["n"]: s for s in d.get("scenes", [])}
    merged, bad = 0, []
    for p in sorted((ROOT / "story" / "specs_v2").glob("scene_[0-9][0-9].json")):
        try:
            s = json.loads(p.read_text(encoding="utf-8"))
            by_n[s["n"]] = s
            merged += 1
        except Exception as e:
            bad.append(f"{p.name}: {e}")
    d["scenes"] = [by_n[k] for k in sorted(by_n)]
    f.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"merged {merged} spec files; scenes_v2.json now has {len(d['scenes'])} scenes")
    for b in bad:
        print("UNREADABLE:", b)


if __name__ == "__main__":
    main()
