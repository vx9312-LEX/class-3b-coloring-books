"""Build the exact image-generation prompt for a scene (or the character lineup).

Usage: python tools/prompt.py 7        -> prompt for scene 7
       python tools/prompt.py lineup   -> character reference lineup
The style block is copied word-for-word into every prompt so all pages match.
"""
import json
import os
import pathlib
import sys

REPO = pathlib.Path(__file__).resolve().parent.parent
ROOT = pathlib.Path(os.environ["BOOK_DIR"]).resolve() if os.environ.get("BOOK_DIR") else REPO
story = json.loads((ROOT / "story" / "story.json").read_text(encoding="utf-8"))


def build(arg: str) -> str:
    style = story["style"]
    chars = story["characters"]
    if arg == "lineup":
        kids = story.get("lineup", ["KENTA", "AIKO", "DAICHI", "YUMI", "SHO", "NANA"])
        who = "\n".join("- " + chars[k] for k in kids)
        names = ", ".join(k.replace("_", " ").title() for k in kids)
        scene = (f"Character reference lineup: the {len(kids)} characters stand side by side in a row, "
                 "full body, front view, friendly poses, plain white background. From left to right: "
                 f"{names}.")
        return f"{style}\n\nCharacters (draw exactly as described):\n{who}\n\nScene: {scene}"
    if arg == "cover":
        cv = story["cover"]
        who = "\n".join("- " + chars[k] for k in cv["chars"])
        outfit = story.get("outfits", {}).get(cv.get("outfit", ""), "")
        return (f"{cv['style']}\n\nCharacters (draw exactly as described):\n{who}\n"
                f"{outfit}\n\nScene: {cv['image']}")
    if arg.startswith("char:"):
        k = arg.split(":", 1)[1]
        note = story.get("sheets", {}).get(k, "standing in a friendly pose")
        scene = (f"Character reference sheet: {chars[k].split(' (')[0].title()} alone, one single character, full body, "
                 f"front view, {note}, plain white background.")
        return f"{style}\n\nCharacter (draw exactly as described):\n- {chars[k]}\n\nScene: {scene}"
    n = int(arg)
    sc = next(s for s in story["scenes"] if s["n"] == n)
    who = "\n".join("- " + chars[k] for k in sc["chars"])
    extra = ("Any other classmates are 8-year-old children in the same school uniforms "
             "with simple, varied hairstyles. Each named character appears only once in the picture. No sound-effect lettering or symbols that look like writing.")
    outfit = story.get("outfits", {}).get(sc.get("outfit", ""), "")
    if outfit:
        extra += "\n" + outfit
    return (f"{style}\n\nCharacters (draw exactly as described):\n{who}\n{extra}\n\n"
            f"Scene: {sc['image']}")


if __name__ == "__main__":
    print(build(sys.argv[1]))
