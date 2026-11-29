"""Record one lesson from a drawing attempt in today's journal file (journal/YYYY-MM-DD.md).

  python scripts/log_lesson.py --image scene_12 --model "flux.2-klein-4b" --verdict fail \
      --saw "Kota jumped instead of Sho; Sho's cardigan leaked onto Kota" \
      --cause "4 named characters + action verb far from the name" \
      --rule "Put each character's action right after the name; max 3 named characters for klein 4B" \
      --confidence medium

Each entry is one table row, so later sessions can grep the journal or use scripts/find.py.
When the same rule shows up in 2+ journal entries with strong evidence, promote it into the matching
references file (mark it [tested]) and run scripts/build_index.py.
"""
import argparse
import datetime
import pathlib

HERE = pathlib.Path(__file__).resolve().parent.parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--image", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--verdict", required=True, choices=["pass", "minor", "fail"])
    ap.add_argument("--saw", required=True)
    ap.add_argument("--cause", default="")
    ap.add_argument("--rule", default="")
    ap.add_argument("--confidence", default="medium", choices=["strong", "medium", "weak"])
    ap.add_argument("--date", default=datetime.date.today().isoformat())
    a = ap.parse_args()
    f = HERE / "journal" / f"{a.date}.md"
    f.parent.mkdir(exist_ok=True)
    if not f.exists():
        f.write_text(f"# Learning journal {a.date}\n\n", encoding="utf-8")
    text = f.read_text(encoding="utf-8")
    if "## Attempt log" not in text:
        text += ("\n## Attempt log\n\n| Image | Model | Verdict | What I saw | Likely cause | Rule to try | Confidence |\n"
                 "|---|---|---|---|---|---|---|\n")
    clean = lambda s: s.replace("|", "/").replace("\n", " ").strip()
    text += (f"| {clean(a.image)} | {clean(a.model)} | {a.verdict} | {clean(a.saw)} | {clean(a.cause)} | "
             f"{clean(a.rule)} | {a.confidence} |\n")
    f.write_text(text, encoding="utf-8")
    print(f"logged to {f.relative_to(HERE)}")


if __name__ == "__main__":
    main()
