# The Peace Dove of Class 3-B — anime story coloring book (KDP paperback)

Original 30-scene story coloring book for ages 6-10: two classmates, Kenta and Aiko, help their class make peace after a misunderstanding.

| Folder | What's inside |
|---|---|
| `research/` | market report, KDP print specs |
| `story/` | character sheet, 30-scene story (`story.json` is the source of truth), book metadata |
| `pages/` | `raw/` AI images + manifest, `art600/` cleaned 1-bit print art, `final/` 300 DPI page PNGs, QC log |
| `print/` | `interior.pdf`, `cover.pdf`, fonts (SIL OFL) |
| `listing/` | KDP title, subtitle, description, keywords, categories, age range |
| `tools/` | prompt builder, image cleanup, PDF builders, pre-upload checks |

## Rebuild
```
python -m venv .venv && .venv/Scripts/pip install pillow numpy reportlab pymupdf pypdf opencv-python-headless
.venv/Scripts/python tools/build_interior.py --final
.venv/Scripts/python tools/build_cover.py
.venv/Scripts/python tools/verify.py
```
