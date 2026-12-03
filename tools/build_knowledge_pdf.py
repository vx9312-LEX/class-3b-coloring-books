"""Build one PDF with everything learned and every piece of code in the project.

  python tools/build_knowledge_pdf.py   -> knowledge/1-Lessons-Learned.pdf, 2-All-Code.pdf, 3-Stories.pdf, 4-Stories-Only.pdf
  python tools/build_knowledge_pdf.py Stories-Only   -> only the PDFs whose name contains the word

Parts: Arabic summary + laws, the anime-art-studio skill (guide, curriculum, gate, lessons, all references),
the learning journal, all code (tools, skill scripts, workflows, GitHub Actions) and the data of both books.
Markdown -> HTML (python-markdown + pygments) -> PDF with headless Microsoft Edge (good Arabic shaping).
"""
import datetime
import html
import pathlib
import subprocess
import sys

import markdown
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_for_filename, TextLexer

REPO = pathlib.Path(__file__).resolve().parent.parent
SK = REPO / "skill" / "anime-art-studio"
OUTDIR = REPO / "knowledge"
EDGE = [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"]


def books():
    """Three separate PDFs: what was learned, all code, the stories."""
    refs = sorted((SK / "references").glob("[0-9]*.md"))
    code = (sorted((REPO / "tools").glob("*.py")) + sorted((SK / "scripts").glob("*.py"))
            + sorted((SK / "workflows").glob("*.js")) + [REPO / ".github" / "workflows" / "draw.yml"])
    p = lambda *xs: [REPO / x for x in xs]
    return {
        "1-Lessons-Learned.pdf": ("كل اللي تعلمته", "Everything learned: laws, lessons, references, journal", [
            ("الجزء الأول: الملخص والقواعد (عربي)", [REPO / "knowledge" / "summary-ar.md", SK / "LAWS-ar.md"]),
            ("Part 2: The skill - guide, curriculum, gate, lessons",
             [SK / "SKILL.md", SK / "CURRICULUM.md", SK / "references" / "17-scene-self-reading-gate.md",
              SK / "references" / "09-lessons-from-our-drawings.md", SK / "references" / "_FORMAT.md"]),
            ("Part 3: The references", [r for r in refs if not r.name.startswith(("09-", "17-"))]),
            ("Part 4: Learning journal (every lesson card)", sorted((SK / "journal").glob("*.md"))),
            ("Part 5: Research (market and KDP)", p("research/market_report.md", "research/kdp_specs.md")),
            ("Appendix: skill index", [SK / "INDEX.md"]),
        ]),
        "2-All-Code.pdf": ("كل الأكواد", "All code: tools, skill scripts, review workflows, GitHub Actions", [
            ("Part 1: Project tools (tools/)", sorted((REPO / "tools").glob("*.py"))),
            ("Part 2: Skill scripts", sorted((SK / "scripts").glob("*.py"))),
            ("Part 3: Review workflows (the strict gate)", sorted((SK / "workflows").glob("*.js"))),
            ("Part 4: GitHub Actions drawing pipeline", p(".github/workflows/draw.yml", "README.md")),
        ]),
        "3-Stories.pdf": ("القصص", "The stories: Book 1 (Class 3B) and Book 2 (the little basketball player)", [
            ("Book 1: Class 3B - peace and friendship", p("story/story.md", "story/characters.md", "story/story.json",
                                                         "story/refs.json", "listing/listing.md", "pages/approved.json")),
            ("Book 2: The little basketball player", p("book2/story/story.md", "book2/story/characters.md",
                                                     "book2/story/story.json", "book2/story/refs.json",
                                                     "book2/story/scenes_v2.json", "book2/listing/listing.md",
                                                     "book2/pages/approved.json")),
        ]),
        "4-Stories-Only.pdf": ("القصص فقط", "The two stories to read: scene text, picture notes and the characters", [
            ("Book 1: The Peace Dove of Class 3-B", p("story/story.md", "story/characters.md")),
            ("Book 2: Kota, the Super Little Hoop Star", p("book2/story/story.md", "book2/story/characters.md")),
        ]),
    }


def is_ar(text):
    return sum("\u0600" <= c <= "\u06ff" for c in text[:400]) > 40


def render(path, anchor, first=False):
    rel = path.relative_to(REPO).as_posix()
    text = path.read_text(encoding="utf-8", errors="replace")
    head = f'<h2 class="file{" first" if first else ""}" id="{anchor}">{html.escape(rel)}</h2>'
    if path.suffix == ".md":
        body = markdown.markdown(text, extensions=["tables", "fenced_code", "codehilite", "sane_lists"],
                                 extension_configs={"codehilite": {"guess_lang": False}})
        return head + (f'<div dir="rtl" class="ar">{body}</div>' if is_ar(text) else f"<div>{body}</div>")
    try:
        lexer = get_lexer_for_filename(path.name)
    except Exception:
        lexer = TextLexer()
    n = text.count("\n") + 1
    note = f'<p class="meta">{n} lines</p>'
    return head + note + highlight(text, lexer, HtmlFormatter(linenos="inline", cssclass="codehilite"))


def build_html(cover_ar, cover_en, parts):
    css = HtmlFormatter(style="friendly").get_style_defs(".codehilite")
    toc, body, k = [], [], 0
    for title, files in parts:
        pid = f"p{len(toc)}"
        items = []
        body.append(f'<h1 class="part" id="{pid}">{html.escape(title)}</h1>')
        for f in files:
            if not f.exists():
                continue
            k += 1
            a = f"f{k}"
            items.append(f'<li><a href="#{a}">{html.escape(f.relative_to(REPO).as_posix())}</a></li>')
            body.append(render(f, a, first=not items[:-1]))
        toc.append(f'<li><a href="#{pid}">{html.escape(title)}</a><ul>{"".join(items)}</ul></li>')
    today = datetime.date.today().isoformat()
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>{html.escape(cover_en)}</title>
<style>
@page {{ size: A4; margin: 16mm 14mm; }}
body {{ font-family: "Segoe UI", Arial, sans-serif; font-size: 10.5pt; line-height: 1.45; color: #111; }}
.ar {{ font-family: "Segoe UI", Tahoma, Arial, sans-serif; font-size: 12pt; line-height: 1.8; }}
h1.part {{ page-break-before: always; font-size: 22pt; border-bottom: 3px solid #333; padding-bottom: 6px; }}
h2.file {{ page-break-before: always; font-size: 14pt; background: #eee; padding: 6px 8px; font-family: Consolas, monospace; }}
h2.file.first {{ page-break-before: auto; }}
h1 {{ font-size: 17pt; }} h2 {{ font-size: 14pt; }} h3 {{ font-size: 12pt; }}
table {{ border-collapse: collapse; font-size: 9pt; margin: 6px 0; }}
td, th {{ border: 1px solid #999; padding: 3px 5px; vertical-align: top; }}
pre, code {{ font-family: Consolas, "Courier New", monospace; font-size: 8.2pt; }}
pre {{ white-space: pre-wrap; word-break: break-all; background: #f7f7f7; padding: 6px; border: 1px solid #ddd; }}
.codehilite {{ background: #f7f7f7; }}
.codehilite .linenos {{ color: #999; padding-right: 6px; }}
.meta {{ color: #666; font-size: 9pt; }}
.cover {{ text-align: center; padding-top: 70mm; }}
.cover h1 {{ font-size: 28pt; border: none; }}
.toc li {{ margin: 2px 0; }} .toc ul {{ font-size: 9pt; columns: 2; }}
a {{ color: #124; text-decoration: none; }}
{css}
</style></head><body>
<div class="cover" dir="rtl"><h1>{cover_ar}</h1>
<p style="font-size:16pt">مشروع كتب التلوين: كتاب الفصل 3B وكتاب لاعب السلة الصغير</p>
<p dir="ltr">{html.escape(cover_en)}</p>
<p>{today}</p></div>
<h1 class="part">Contents / المحتويات</h1><ul class="toc">{"".join(toc)}</ul>
{"".join(body)}
</body></html>"""


def main():
    OUTDIR.mkdir(exist_ok=True)
    edge = next((e for e in EDGE if pathlib.Path(e).exists()), None)
    only = sys.argv[1:]
    for name, (cover_ar, cover_en, parts) in books().items():
        if only and not any(o in name for o in only):
            continue
        out = OUTDIR / name
        tmp = out.with_suffix(".html")
        tmp.write_text(build_html(cover_ar, cover_en, parts), encoding="utf-8")
        if not edge:
            sys.exit("Microsoft Edge not found; open " + str(tmp) + " and print to PDF")
        subprocess.run([edge, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        "--generate-pdf-document-outline", f"--print-to-pdf={out}", tmp.as_uri()],
                       check=True, timeout=600)
        print("saved", out.name, out.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
