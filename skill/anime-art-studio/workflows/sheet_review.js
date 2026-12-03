export const meta = {
  name: 'sheet-gate-review',
  description: 'Gate review of character reference sheets: a blind reader and a judge per sheet, mechanical verdict by scene_gate.py',
  phases: [
    { title: 'Blind read', detail: 'describe the single character without knowing the request' },
    { title: 'Judge', detail: 'compare with the character description and the base design' },
  ],
}
// args: { root, sheets: [{ name: 'KENTA_J_S2', char: 'KENTA_J', file: 'book2/story/refs_pending/KENTA_J_S2.png', base: '<path of the base design>' }] }
// The character text in story.json is the authority: where the base picture differs (e.g. Kenta's removed bandage), the text wins.
const ROOT = args.root
const SK = ROOT + '/skill/anime-art-studio'
const PYB = `cd "${ROOT}" && BOOK_DIR=book2 ./.venv/Scripts/python`
const BLIND = { type: 'object', properties: {
  people_total: { type: 'integer' }, hair: { type: 'string' }, head_accessories: { type: 'string' }, face: { type: 'string' }, expression: { type: 'string' },
  clothing: { type: 'string' }, body_build_and_age: { type: 'string' }, pose: { type: 'string' }, holding: { type: 'string' },
  hands: { type: 'string', description: 'for each visible hand: digit count and anything wrong' }, limbs_ok: { type: 'boolean' },
  solid_black_areas: { type: 'array', items: { type: 'string' } }, text_or_symbols: { type: 'array', items: { type: 'string' } },
  background: { type: 'string' }, oddities: { type: 'array', items: { type: 'string' } }, readback: { type: 'string' },
}, required: ['people_total', 'hair', 'head_accessories', 'expression', 'clothing', 'pose', 'hands', 'solid_black_areas', 'text_or_symbols', 'background', 'oddities', 'readback'] }
const SUM = { type: 'object', properties: { name: { type: 'string' }, gate_verdict: { type: 'string', enum: ['PASS', 'FIX', 'REDO', 'INCOMPLETE'] }, reasons: { type: 'array', items: { type: 'string' } },
  same_child_as_base: { type: 'boolean' }, lesson: { type: 'object', properties: { learned: { type: 'string' }, apply: { type: 'string' }, detect: { type: 'string' }, when: { type: 'string' } }, required: ['learned', 'apply', 'detect', 'when'] } },
  required: ['name', 'gate_verdict', 'reasons', 'same_child_as_base', 'lesson'] }
const out = await pipeline(
  args.sheets,
  s => agent(`You are an independent reader of ONE drawing. You have NOT seen the request that produced it: Read ONLY the image "${ROOT}/${s.file}" (zoomed crops of that same image written with Python/PIL into "${ROOT}/.cache/zoom/" are allowed). Do not open any other project file. Describe exactly what is drawn: how many people; the hair shape; anything on the head or face (bands, clips, glasses, bandages, things behind the ear); the face and expression; every piece of clothing and any emblem; body build and apparent age; the pose; what the hands hold; each visible hand's digit count; whether arms, legs and joints look right; any solid black filled areas; any letters, numbers or logo-like marks; the background; anything odd.`,
    { label: `blind-read:${s.name}`, phase: 'Blind read', schema: BLIND }),
  (blind, s) => agent(`You are the judge at the approval gate for a CHARACTER REFERENCE SHEET of a children's anime coloring book. Standard: Read "${SK}/references/17-scene-self-reading-gate.md" (the laws) and rule 6 of "${SK}/references/09-lessons-from-our-drawings.md" (reference-sheet design). SHEET: "${ROOT}/${s.file}" for character ${s.char || s.name}. Where the base picture and the story.json text disagree (for example Kenta's bandage was REMOVED from the design on 2026-12-03 and his pencil now goes behind whichever ear is visible), the TEXT wins. Expected: the description of "${s.char || s.name}" under "characters" in "${ROOT}/book2/story/story.json" (same child as the base design, now in the team outfit), standing alone, full body, front view, the character's approved default expression from the base design (section 10 of the gate file: no forced neutral face), arms away from the body, relaxed simple hands, no props, blank white background, no solid black fills, no letters or numbers. The base design of the same child (school uniform) is ${s.base}. An independent reader who never saw the request reported: ${JSON.stringify(blind).slice(0, 6000)}
1. Look at the sheet and at the base design yourself; decide whether this is clearly the SAME child (hair silhouette, face, signature accessories) and whether the outfit is the team outfit described.
2. Write the review file "${ROOT}/book2/story/refs_reviews/${s.name}.json" in EXACTLY the format printed by \`${PYB} skill/anime-art-studio/scripts/scene_gate.py template\`: expected.named = {"${(s.char || s.name).split('_J')[0]}": {...}}, people_total {min 1, max 1}, props {}, setting "blank white background", story_sentence "one child standing alone as a design sheet", idea "". observed: people_total, named_counts, lookalike_pairs [], signature_misuse (signature features missing or belonging to another character), roles (outfit_ok = is it the team outfit; action_ok = neutral standing pose with nothing in the hands; emotion_ok = the base design's default expression; prop_ok = no props), props {}, hands, limb_errors, text_marks, setting_ok, story_match (true if it works as a reference sheet for this child). human_reality H1-H12 (na where not applicable). variety {camera: "full, eye-level", same_as_previous_page: false, distinct_silhouettes: true}. creativity {survived: null}. code_fixable. lesson with the four parts.
3. Run \`${PYB} skill/anime-art-studio/scripts/scene_gate.py judge "${ROOT}/book2/story/refs_reviews/${s.name}.json"\`; complete anything INCOMPLETE; never change an observed fact to get a better verdict.
4. Return the summary with the tool's verdict.`,
    { label: `judge:${s.name}`, phase: 'Judge', schema: SUM }),
)
return out.filter(Boolean)
