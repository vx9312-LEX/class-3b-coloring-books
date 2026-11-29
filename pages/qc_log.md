# Visual QC log (every page opened and checked by eye)

Checks: broken lines, hands/limbs, text inside art, grey patches, character matches sheet, same style, no resemblance to known characters, duplicates.
Automatic checks (tools/process.py -> pages/qc_auto.json): solid-black area, grey shading in raw, ink density, specks.

| Scene | Attempt | Result | Notes |
|---|---|---|---|
| 01 | v0 | PASS | clock face has no numbers |
| 02 | v0 | PASS | Aiko in long sleeves (uniform detail varies slightly, faces/hair match sheet) |
| 03 | v0 | PASS | |
| 04 | v0 | FAIL | Daichi drawn twice |
| 04 | v1 | FAIL | Japanese sound-effect lettering top right; Nana drawn twice |
| 05 | v0 | PASS | |
| 06 | v0 | PASS | dove + olive branch in the book |
| 07 | v0 | PASS | small black seaweed on rice ball (small, acceptable) |

Figma AI credits ran out after 10 images on 2026-11-29 (reset 2026-11-30 00:00 UTC).
Prompt rule added after scene 4: "Each named character appears only once... No sound-effect lettering".
