"""Find what the skill already knows, fast.  Standard library only.

  python scripts/find.py hands                      -> best sections about hands, with the rule lines
  python scripts/find.py "two characters" leakage   -> several words: sections matching most words rank first
  python scripts/find.py --rules prompt              -> only numbered rule lines that match
  python scripts/find.py --tag consistency           -> files whose Tags line contains the tag
  python scripts/find.py --list                      -> every file with its "Read this when" line
Searches references/*.md and journal/*.md.  Prints file:line so the exact spot can be opened with Read.
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent.parent
FILES = sorted((HERE / "references").glob("*.md")) + sorted((HERE / "journal").glob("*.md"))


def out(s=""):
    sys.stdout.buffer.write((s + "\n").encode("utf-8", "replace"))


def header(path):
    text = path.read_text(encoding="utf-8", errors="replace")
    title = next((l[2:].strip() for l in text.splitlines() if l.startswith("# ")), path.stem)
    tags = next((l.split(":", 1)[1].strip() for l in text.splitlines() if l.lower().startswith("tags:")), "")
    when = next((l.split(":", 1)[1].strip() for l in text.splitlines() if l.lower().startswith("read this when")), "")
    level = next((l.split(":", 1)[1].strip() for l in text.splitlines() if l.lower().startswith("level:")), "")
    return title, tags, when, level


def sections(path):
    """Split a file into (heading, start_line, lines)."""
    cur, start, buf = path.stem, 1, []
    for i, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        if line.startswith("#"):
            if buf:
                yield cur, start, buf
            cur, start, buf = line.lstrip("# ").strip(), i, [line]
        else:
            buf.append(line)
    if buf:
        yield cur, start, buf


def search(words, rules_only=False, limit=8):
    words = [w.lower() for w in words]
    hits = []
    for f in FILES:
        title, tags, _, _ = header(f)
        for head, start, lines in sections(f):
            body = "\n".join(lines).lower()
            matched = [w for w in words if w in body]
            if not matched:
                continue
            score = len(matched) * 10 + sum(body.count(w) for w in words) + \
                5 * sum(w in head.lower() for w in words) + 3 * sum(w in tags.lower() for w in words)
            hits.append((score, f, head, start, lines))
    hits.sort(key=lambda h: -h[0])
    if not hits:
        out("nothing found - try fewer or broader words, or --list")
        return
    for score, f, head, start, lines in hits[:limit]:
        rel = f.relative_to(HERE)
        out(f"== {rel}:{start}  [{head}]")
        shown = 0
        for j, line in enumerate(lines):
            low = line.lower()
            is_rule = bool(re.match(r"\s*(\d+\.|-|\*)\s", line))
            if any(w in low for w in words) and (is_rule or not rules_only):
                out(f"   {rel}:{start + j}: {line.strip()[:220]}")
                shown += 1
                if shown >= 6:
                    break
    if len(hits) > limit:
        out(f"... {len(hits) - limit} more sections match")


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        out(__doc__)
        return
    if argv[0] == "--list":
        for f in FILES:
            title, tags, when, level = header(f)
            out(f"{f.relative_to(HERE)}  (L{level or '?'})  {title}\n    when: {when}\n    tags: {tags}")
        return
    if argv[0] == "--tag":
        tag = argv[1].lower()
        for f in FILES:
            title, tags, when, _ = header(f)
            if tag in tags.lower():
                out(f"{f.relative_to(HERE)}  {title}  - {when}")
        return
    if argv[0] == "--rules":
        search(argv[1:], rules_only=True)
        return
    search(argv)


if __name__ == "__main__":
    main(sys.argv[1:])
