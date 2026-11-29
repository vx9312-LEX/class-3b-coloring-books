"""Rebuild INDEX.md from the headers of references/*.md (title, Level, Tags, Read this when)
and list the journal entries.  Run after adding or editing any reference file.

  python scripts/build_index.py
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent.parent


def field(text, name):
    m = re.search(rf"^{name}\s*:\s*(.+)$", text, re.I | re.M)
    return m.group(1).strip() if m else ""


def main():
    rows = []
    tags_to_files = {}
    for f in sorted((HERE / "references").glob("*.md")):
        if f.name.startswith("_"):
            continue
        t = f.read_text(encoding="utf-8", errors="replace")
        title = next((l[2:].strip() for l in t.splitlines() if l.startswith("# ")), f.stem)
        level = field(t, "Level") or "?"
        when = field(t, "Read this when")
        tags = [x.strip().lower() for x in field(t, "Tags").split(",") if x.strip()]
        n_rules = len(re.findall(r"^\s*\d+\.\s", t.split("## Details")[0], re.M))
        rows.append((level, f.name, title, when, n_rules, len(t.splitlines())))
        for tg in tags:
            tags_to_files.setdefault(tg, []).append(f.name)
    rows.sort(key=lambda r: (r[0], r[1]))
    out = ["# Index of what the skill knows", "",
           "Auto-built by `scripts/build_index.py` - do not edit by hand. Levels follow CURRICULUM.md.", "",
           "| Level | File | Topic | Read this when | Rules | Lines |", "|---|---|---|---|---|---|"]
    for level, name, title, when, n, lines in rows:
        out.append(f"| {level} | [{name}](references/{name}) | {title} | {when} | {n} | {lines} |")
    out += ["", "## Tags", ""]
    for tg in sorted(tags_to_files):
        out.append(f"- **{tg}**: " + ", ".join(sorted(set(tags_to_files[tg]))))
    journal = sorted((HERE / "journal").glob("*.md"))
    out += ["", "## Learning journal", ""] + [f"- [{j.stem}](journal/{j.name})" for j in journal]
    (HERE / "INDEX.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"INDEX.md: {len(rows)} reference files, {len(tags_to_files)} tags, {len(journal)} journal entries")


if __name__ == "__main__":
    main()
