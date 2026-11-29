"""The scene gate: the only door through which a drawing gets approved.
Rules and the meaning of every field: references/17-scene-self-reading-gate.md

  python scripts/scene_gate.py template                      -> print an empty review file to fill in
  python scripts/scene_gate.py judge review.json             -> mechanical verdict: PASS / FIX / REDO / INCOMPLETE
        [--lineart cleaned_page.png --dpi 300]                  (fills the line-art numbers automatically)
        [--approve-file pages/approved.json --id 9]             (PASS adds the id; anything else removes it)
  python scripts/scene_gate.py summary reviews_dir           -> one line per review: verdict and reasons

The reviewer (you, or an independent reader) records what is IN THE IMAGE; this script compares it with the
spec and decides. A reviewer cannot wave a page through: counts either match or they do not.
"""
import argparse
import json
import pathlib
import sys

TEMPLATE = {
    "image": "path/to/image.png",
    "scene": 0,
    "expected": {
        "story_sentence": "who does what, feeling what (one sentence from the spec)",
        "named": {"HERO": {"signature": "features only this character has", "action": "", "emotion": "", "outfit": "", "props": []}},
        "people_total": {"min": 1, "max": 1},
        "props": {"ball": 1},
        "setting": "",
        "idea": "the page's idea line (empty only for old pages made before specs existed)"
    },
    "blind_readback": "What a reader who never saw the prompt says is in the picture (people one by one, objects, place, the story it tells).",
    "observed": {
        "people_total": 0,
        "named_counts": {"HERO": 0},
        "lookalike_pairs": [],
        "signature_misuse": [],
        "roles": {"HERO": {"action_ok": True, "emotion_ok": True, "outfit_ok": True, "prop_ok": True, "note": ""}},
        "props": {"ball": 0},
        "hands": {"visible": 0, "wrong": 0, "note": ""},
        "limb_errors": [],
        "text_marks": [],
        "setting_ok": True,
        "story_match": True
    },
    "human_reality": [{"id": "H1", "item": "proportions fit the age", "result": "pass", "note": ""}],
    "variety": {"camera": "angle + shot size", "same_as_previous_page": False, "distinct_silhouettes": True},
    "creativity": {"survived": True, "note": ""},
    "lineart": {},
    "code_fixable": [],
    "lesson": {"learned": "", "apply": "", "detect": "", "when": ""}
}
LIMITS = {"solid_black_in2": 0.6, "grey": 0.01, "line_pt_min": 1.0}


def judge(rv):
    redo, fix, incomplete, warn = [], [], [], []
    exp, obs = rv.get("expected") or {}, rv.get("observed") or {}

    if len((rv.get("blind_readback") or "").strip()) < 40:
        incomplete.append("blind read-back is missing (law 1)")

    counts = obs.get("named_counts") or {}
    for cid in (exp.get("named") or {}):
        c = counts.get(cid)
        if c is None:
            incomplete.append(f"no observed count for {cid}")
        elif c == 0:
            redo.append(f"{cid} is missing")
        elif c > 1:
            redo.append(f"{cid} appears {c} times")

    total, rng = obs.get("people_total"), exp.get("people_total") or {}
    if total is None:
        incomplete.append("people on the page were not counted")
    else:
        if rng.get("min") is not None and total < rng["min"]:
            redo.append(f"{total} people, spec needs at least {rng['min']}")
        if rng.get("max") is not None and total > rng["max"]:
            redo.append(f"{total} people, spec allows at most {rng['max']}")

    for key, label in (("lookalike_pairs", "look-alike people"), ("signature_misuse", "signature feature on the wrong person"),
                       ("limb_errors", "limb error"), ("text_marks", "text or logo-like mark")):
        for item in obs.get(key) or []:
            redo.append(f"{label}: {item}")

    for cid, r in (obs.get("roles") or {}).items():
        for k, label in (("action_ok", "action"), ("emotion_ok", "emotion"), ("outfit_ok", "outfit"), ("prop_ok", "prop")):
            if r.get(k) is False:
                redo.append(f"{cid}: wrong {label}" + (f" ({r['note']})" if r.get("note") else ""))

    for name, n in (exp.get("props") or {}).items():
        seen = (obs.get("props") or {}).get(name)
        if seen is None:
            incomplete.append(f"prop not counted: {name}")
        elif seen != n:
            redo.append(f"{name}: {seen} drawn, spec says {n}")

    hands = obs.get("hands") or {}
    if hands.get("wrong"):
        redo.append(f"{hands['wrong']} hand(s) with a wrong finger count" + (f" ({hands['note']})" if hands.get("note") else ""))
    if obs.get("setting_ok") is False:
        redo.append("wrong setting")
    if obs.get("story_match") is False:
        redo.append("the picture does not tell the scene's story (law 6)")
    elif obs.get("story_match") is None:
        incomplete.append("story match not judged")

    hr = rv.get("human_reality") or []
    if not hr:
        incomplete.append("human-reality checklist is missing (law 3)")
    for h in hr:
        if str(h.get("result", "")).lower() == "fail":
            redo.append(f"real-life check {h.get('id', '?')} failed: {h.get('note') or h.get('item', '')}")

    var = rv.get("variety") or {}
    if var.get("same_as_previous_page"):
        redo.append("same camera and shot as the previous page (law 7)")
    if var.get("distinct_silhouettes") is False:
        redo.append("two people share a silhouette (law 4)")

    cre = rv.get("creativity") or {}
    if exp.get("idea"):
        if cre.get("survived") is False:
            redo.append("the page's idea line is not visible (law 7)")
        elif cre.get("survived") is None:
            incomplete.append("idea line not judged")
    else:
        warn.append("no idea line in the spec (old page): add one before redrawing")

    la = rv.get("lineart") or {}
    if la.get("solid_black_in2", 0) > LIMITS["solid_black_in2"]:
        fix.append(f"solid black {la['solid_black_in2']} sq in -> lineart.py hollow")
    if la.get("grey", 0) > LIMITS["grey"]:
        fix.append(f"grey shading {la['grey']} -> threshold / clean")
    if la and la.get("line_pt", 9) < LIMITS["line_pt_min"]:
        warn.append(f"thin lines ({la['line_pt']} pt)")
    for item in rv.get("code_fixable") or []:
        fix.append(f"fix in code: {item}")

    lesson = rv.get("lesson") or {}
    for part in ("learned", "apply", "detect", "when"):
        if len(str(lesson.get(part, "")).strip()) < 15:
            incomplete.append(f"lesson card part missing: {part} (law 8)")

    verdict = "INCOMPLETE" if incomplete else "REDO" if redo else "FIX" if fix else "PASS"
    return {"verdict": verdict, "redo": redo, "fix": fix, "incomplete": incomplete, "warnings": warn}


def out(s=""):
    sys.stdout.buffer.write((s + "\n").encode("utf-8", "replace"))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("template")
    j = sub.add_parser("judge")
    j.add_argument("review")
    j.add_argument("--lineart")
    j.add_argument("--dpi", type=int, default=300)
    j.add_argument("--approve-file")
    j.add_argument("--id")
    s = sub.add_parser("summary")
    s.add_argument("dir")
    a = ap.parse_args()

    if a.cmd == "template":
        out(json.dumps(TEMPLATE, indent=2))
        return
    if a.cmd == "summary":
        for f in sorted(pathlib.Path(a.dir).glob("*.json")):
            rv = json.loads(f.read_text(encoding="utf-8"))
            g = rv.get("gate") or judge(rv)
            why = "; ".join((g["incomplete"] + g["redo"] + g["fix"])[:4])
            out(f"{f.stem:22s} {g['verdict']:10s} {why[:230]}")
        return

    path = pathlib.Path(a.review)
    rv = json.loads(path.read_text(encoding="utf-8"))
    if a.lineart:
        try:
            sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
            import lineart
            rv["lineart"] = lineart.metrics(a.lineart, a.dpi)
        except Exception as e:                      # numbers stay empty; the review is still judged
            out(f"(line-art numbers not computed: {e})")
    g = judge(rv)
    rv["gate"] = g
    path.write_text(json.dumps(rv, indent=1, ensure_ascii=False), encoding="utf-8")
    out(f"{path.stem}: {g['verdict']}")
    for label in ("incomplete", "redo", "fix", "warnings"):
        for item in g[label]:
            out(f"  [{label}] {item}")
    if a.approve_file and a.id is not None:
        f = pathlib.Path(a.approve_file)
        data = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {"approved": []}
        ids = [str(x) for x in data.get("approved", [])]
        if g["verdict"] == "PASS" and str(a.id) not in ids:
            ids.append(str(a.id))
        if g["verdict"] != "PASS" and str(a.id) in ids:
            ids.remove(str(a.id))
        data["approved"] = sorted({int(x) if x.isdigit() else x for x in ids}, key=lambda v: (isinstance(v, str), v))
        f.write_text(json.dumps(data) + "\n", encoding="utf-8")
        out(f"  approved list: {data['approved']}")
    sys.exit(0 if g["verdict"] == "PASS" else 2 if g["verdict"] == "FIX" else 3)


if __name__ == "__main__":
    main()
