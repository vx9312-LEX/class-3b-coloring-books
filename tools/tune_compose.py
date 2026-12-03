"""Change compose entries of a scene spec in place, then re-merge (BOOK_DIR=book2).

  python tools/tune_compose.py 14 daichi file=scene_14_daichi_s2 x=0.3   -> sets keys on the 'daichi' entry
  python tools/tune_compose.py 22 ball x=0.58 y=0.4                       -> 'ball'/'clock' select a shape entry
Values that look like numbers become numbers; 'true'/'false' become booleans; 'none' removes the key.
"""
import json
import os
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(os.environ.get("BOOK_DIR", ".")).resolve()


def val(v):
    if v.lower() in ("true", "false"):
        return v.lower() == "true"
    try:
        return float(v)
    except ValueError:
        return v


def main():
    n, who, sets = int(sys.argv[1]), sys.argv[2], sys.argv[3:]
    f = ROOT / "story" / "specs_v2" / f"scene_{n:02d}.json"
    d = json.loads(f.read_text(encoding="utf-8"))
    hit = next(c for c in d["compose"] if c.get("layer") == who or c.get("shape") == who)
    for kv in sets:
        k, v = kv.split("=", 1)
        if v.lower() == "none":
            hit.pop(k, None)
        else:
            hit[k] = val(v)
    f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("merge_specs.py"))], check=True,
                   stdout=subprocess.DEVNULL)
    print(n, who, hit)


if __name__ == "__main__":
    main()
