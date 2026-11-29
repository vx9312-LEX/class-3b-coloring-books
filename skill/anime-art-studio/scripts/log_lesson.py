"""Record a four-part lesson card in today's journal (journal/YYYY-MM-DD.md).  Law 8: learn out loud.

  python scripts/log_lesson.py --image "book2 scene_09" --model "flux.2-klein-4b" --verdict fail \
      --learned "The ball and the sad mood went to the wrong child because both were described away from the names." \
      --apply   "One sentence per character holding identity + prop + emotion + action; repeat the binding once at the end." \
      --detect  "Blind read-back: the reader said the girl hugs the ball. Compare each role in the spec one by one." \
      --when    "Any page with two or more named characters who hold different props or feel different things."
  python scripts/log_lesson.py --from-review pages/reviews/scene_09.json     (takes the card from a gate review file)

All four parts are required; a card without them is refused, so every lesson says what, how, how-we-know and when.
Promote a card into the matching references/ file as a [tested] rule after 2 confirmations or one clean A/B
test, then run scripts/build_index.py.
"""
import argparse
import datetime
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent.parent
PARTS = ("learned", "apply", "detect", "when")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from-review")
    ap.add_argument("--image")
    ap.add_argument("--model", default="")
    ap.add_argument("--verdict", choices=["pass", "fix", "minor", "redo", "fail"])
    for p in PARTS:
        ap.add_argument("--" + p)
    ap.add_argument("--date", default=datetime.date.today().isoformat())
    a = ap.parse_args()
    card = {p: getattr(a, p) for p in PARTS}
    image, model, verdict = a.image, a.model, a.verdict
    if a.from_review:
        rv = json.loads(pathlib.Path(a.from_review).read_text(encoding="utf-8"))
        card = {p: (rv.get("lesson") or {}).get(p) for p in PARTS}
        image = image or rv.get("image") or pathlib.Path(a.from_review).stem
        model = model or rv.get("model", "")
        verdict = verdict or str((rv.get("gate") or {}).get("verdict", "redo")).lower()
    missing = [p for p in PARTS if not card.get(p) or len(card[p].strip()) < 15]
    if missing or not image or not verdict:
        sys.exit("refused: a lesson card needs --image, --verdict and all four parts "
                 f"(learned / apply / detect / when); missing or too short: {missing or ['image/verdict']}")
    f = HERE / "journal" / f"{a.date}.md"
    f.parent.mkdir(exist_ok=True)
    text = f.read_text(encoding="utf-8") if f.exists() else f"# Learning journal {a.date}\n"
    if "## Lesson cards" not in text:
        text += "\n## Lesson cards\n"
    one = lambda s: " ".join(str(s).split())
    text += (f"\n### {one(image)} - {verdict}" + (f" - {one(model)}" if model else "") + "\n"
             f"- Learned: {one(card['learned'])}\n- Apply: {one(card['apply'])}\n"
             f"- Detect: {one(card['detect'])}\n- When: {one(card['when'])}\n")
    f.write_text(text, encoding="utf-8")
    print(f"lesson card logged to {f.relative_to(HERE)}")


if __name__ == "__main__":
    main()
