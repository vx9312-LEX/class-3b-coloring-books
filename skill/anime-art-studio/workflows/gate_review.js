export const meta = {
  name: 'gate-review',
  description: 'The scene gate with independent reviewers: two blind readers and a judge per image, mechanical verdict by scene_gate.py, then lesson cards for the batch',
  phases: [
    { title: 'Blind read', detail: 'two readers per image who never saw the request' },
    { title: 'Judge', detail: 'compare with the spec, fill the review file, run the gate tool' },
    { title: 'Learn', detail: 'four-part lesson cards and what to change next' },
  ],
}
// args: { root, book: "book1" | "book2" | "<folder>", names: ["scene_09", "scene_09_s2", "scene_03_kota", ...], model: "what drew them" }
// Files: <base>/pages/raw/<name>.png (image), <base>/pages/art300/<name>.png (cleaned), <base>/pages/reviews/<name>.json (review, written here)
// Specs: <base>/story/scenes_v2.json (v2 contract per scene; layers for composite pages); <base>/story/story.json (story lines, character looks)
const ROOT = args.root
const SK = ROOT + '/skill/anime-art-studio'
const BASE = args.book === 'book1' ? ROOT : ROOT + '/' + args.book
const PYB = args.book === 'book1' ? `cd "${ROOT}" && ./.venv/Scripts/python` : `cd "${ROOT}" && BOOK_DIR=${args.book} ./.venv/Scripts/python`
const info = name => {
  let rest = name, variant = 0
  const v = rest.match(/_s(\d+)$/)
  if (v) { variant = Number(v[1]); rest = rest.slice(0, -v[0].length) }
  const m = rest.match(/^scene_(\d+)(?:_(.+))?$/)
  const n = m ? Number(m[1]) : 0, layer = m && m[2] ? m[2] : null
  return { name, n, layer, variant, id: `${args.book}-${name}`, image: `${BASE}/pages/raw/${name}.png`, clean: `${BASE}/pages/art300/${name}.png`, review: `${BASE}/pages/reviews/${name}.json` }
}
const BLIND_RULES = `You are an independent reader of ONE drawing. You have NOT seen the request that produced it and you must not look for it: Read ONLY the image file given (you may also write zoomed crops of that same image with Python/PIL into "${ROOT}/.cache/zoom/" and Read those to look closer at hands, faces and small marks). Do not open any other project file. Describe what is really drawn, not what was probably intended. If unsure, say unsure - never guess in favour of the picture.`
const BLIND = { type: 'object', properties: {
  people_total: { type: 'integer' },
  people: { type: 'array', items: { type: 'object', properties: {
    position: { type: 'string' }, age_group: { type: 'string' }, hair: { type: 'string' }, headwear_accessories: { type: 'string' },
    clothing: { type: 'string' }, holding: { type: 'string' }, action: { type: 'string' }, expression: { type: 'string' },
    facing: { type: 'string' }, face_visible: { type: 'boolean' } }, required: ['position', 'hair', 'clothing', 'action', 'expression', 'facing'] } },
  lookalike_groups: { type: 'array', items: { type: 'string' } },
  objects: { type: 'array', items: { type: 'object', properties: { name: { type: 'string' }, count: { type: 'integer' } }, required: ['name', 'count'] } },
  setting: { type: 'string' },
  text_or_symbols: { type: 'array', items: { type: 'string' } },
  story_sentence: { type: 'string' },
  oddities: { type: 'array', items: { type: 'string' } },
  readback: { type: 'string' },
}, required: ['people_total', 'people', 'lookalike_groups', 'objects', 'setting', 'text_or_symbols', 'story_sentence', 'oddities', 'readback'] }
const REAL = { type: 'object', properties: {
  per_person: { type: 'array', items: { type: 'object', properties: {
    who: { type: 'string' }, heads_tall: { type: 'number' }, arms: { type: 'integer' }, legs: { type: 'integer' },
    hands_visible: { type: 'integer' }, hands_wrong: { type: 'integer' }, hand_notes: { type: 'string' },
    joints_ok: { type: 'boolean' }, balance_ok: { type: 'boolean' }, contact_ok: { type: 'boolean' }, notes: { type: 'string' } },
    required: ['who', 'arms', 'legs', 'hands_visible', 'hands_wrong'] } },
  checklist: { type: 'array', items: { type: 'object', properties: { id: { type: 'string' }, item: { type: 'string' }, result: { type: 'string', enum: ['pass', 'fail', 'na'] }, note: { type: 'string' } }, required: ['id', 'item', 'result'] } },
  limb_errors: { type: 'array', items: { type: 'string' } },
  scale_notes: { type: 'string' }, crowd_variety: { type: 'string' },
  worst_problems: { type: 'array', items: { type: 'string' } },
}, required: ['per_person', 'checklist', 'limb_errors', 'worst_problems'] }
const SUMMARY = { type: 'object', properties: {
  id: { type: 'string' }, name: { type: 'string' }, gate_verdict: { type: 'string', enum: ['PASS', 'FIX', 'REDO', 'INCOMPLETE'] },
  reasons: { type: 'array', items: { type: 'string' } },
  lesson: { type: 'object', properties: { learned: { type: 'string' }, apply: { type: 'string' }, detect: { type: 'string' }, when: { type: 'string' } }, required: ['learned', 'apply', 'detect', 'when'] },
  fix_plan: { type: 'string' },
  quality_score: { type: 'integer', description: '0-10: how good the picture is as a page a child would love, independent of the verdict' },
  blind_readers_missed: { type: 'array', items: { type: 'string' } },
  blind_readers_wrong: { type: 'array', items: { type: 'string' } },
}, required: ['id', 'name', 'gate_verdict', 'reasons', 'lesson', 'fix_plan', 'quality_score', 'blind_readers_missed', 'blind_readers_wrong'] }

const contract = it => it.layer
  ? `This image is ONE LAYER ("${it.layer}") of composite page ${it.n}: read scene ${it.n} in "${BASE}/story/scenes_v2.json" and find that layer in "layers". A figure layer must contain exactly the characters in its "refs" (each exactly once, expected people_total = number of refs, or "people" if given), doing what the layer "prompt" says, with full bodies from hair to shoes on a completely blank white background (no ground, no scenery, no extra people or animals), with closed clean outlines so it can be cut out. A background layer must contain NO people and NO animals (expected people_total 0, "named": {}), match the setting, have believable perspective and leave open ground where figures will stand. For a layer: "expected.idea": "", variety.same_as_previous_page: false, creativity.survived: null; "expected.story_sentence" = what this layer should show.`
  : `The contract is the v2 spec if it exists: read scene ${it.n} in "${BASE}/story/scenes_v2.json" (story_sentence, named with action / emotion / props / where, extras, people_total, props, setting, camera, idea, reality, and prompt_scene = the exact request). Copy its expectations into "expected" (named as a map by id with signature look, action, emotion, outfit, props; people_total; props; setting; idea). For variety, read scene ${it.n - 1} in the same file: same_as_previous_page is true only if both shot and angle are identical AND the main pose is the same. If scene ${it.n} has no v2 spec there, build the expectations from scene ${it.n} of "${BASE}/story/story.json" instead ("text" story lines, "image" description, "chars"; people_total min = number of named characters, max = the same unless the description asks for a crowd, then null; "idea": "").`

const reviews = await pipeline(
  args.names.map(info),
  it => parallel([
    () => agent(`${BLIND_RULES}\n\nIMAGE: "${it.image}"\nTask: count and describe. For every person, left to right and front to back: apparent age group, hair shape, headwear / accessories, clothing, what they hold, what they do, expression, which way they face, whether the face is visible. Then: which people look like copies of each other; every object with its count; the place; any letters, numbers or logo-like marks; the one-sentence story the picture tells; anything odd (extra or merged limbs, floating things, strange shapes).`,
      { label: `blind-read:${it.name}`, phase: 'Blind read', schema: BLIND }),
    () => agent(`${BLIND_RULES}\n\nIMAGE: "${it.image}"\nYou are a human-reality inspector (anatomy, scale, physics, behaviour). First Read section 4 of "${SK}/references/17-scene-self-reading-gate.md" for the checklist H1-H12 (that file is the standard and is allowed). For every person: estimate height in head units, count arms and legs, count clearly drawn hands and how many have a wrong digit count (zoom in), check joints, balance and contact (grip, feet on ground, sitting). Then fill H1-H12 (pass / fail / na with a short note). List limb errors and the worst problems. Be strict: a real person looking closely is the standard.`,
      { label: `reality:${it.name}`, phase: 'Blind read', schema: REAL }),
  ]),
  (reports, it) => agent(`You are the judge at the approval gate for one image of a children's anime coloring book. Standard: Read "${SK}/references/17-scene-self-reading-gate.md" fully and follow it strictly.
IMAGE: "${it.image}"   CLEANED VERSION: "${it.clean}"   NAME: ${it.name}
${contract(it)}
Character looks: "characters" in "${BASE}/story/story.json"; reference pictures: "${ROOT}/story/character_lineup_raw.png" (left to right Kenta, Aiko, Daichi with OLD hair, Yumi, Sho, Nana), files in "${ROOT}/story/refs/" and "${ROOT}/book2/story/refs/" (KOTA, MINA, PIP, DAICHI, and *_J = the same child in the team jersey).
Two independent readers who never saw the request reported:\nBLIND READER: ${JSON.stringify(reports && reports[0]).slice(0, 9000)}\nREALITY INSPECTOR: ${JSON.stringify(reports && reports[1]).slice(0, 9000)}
Your job:
1. Look at the image yourself (zoomed crops with Python/PIL into "${ROOT}/.cache/zoom/" are allowed) and settle every disagreement between the readers by looking again. Note what both missed and what they got wrong.
2. Write the review file "${it.review}" in EXACTLY the format printed by \`${PYB} skill/anime-art-studio/scripts/scene_gate.py template\`. Fill "blind_readback" with the blind reader's readback. Fill "observed" with what is REALLY in the image: people_total; named_counts (how many times each expected character really appears: a child who only resembles one does not count; a second child with the same signature features is a duplicate); lookalike_pairs; signature_misuse; roles (action_ok, emotion_ok, outfit_ok, prop_ok with a note); props; hands (visible, wrong); limb_errors; text_marks; setting_ok; story_match (could a stranger retell the expected story sentence from the picture?). Fill "human_reality" with H1-H12, also checking the spec's "reality" facts. Fill "variety" (camera; same_as_previous_page; distinct_silhouettes) and "creativity" (survived: is the spec's idea line visibly there? note). "code_fixable": only what code can fix without redrawing (solid black fills, a small stray mark, a small unwanted object on empty background). Add "model": "${args.model || 'unknown'}". Fill "lesson" with the four parts (learned / apply / detect / when), each a full causal sentence that helps draw the NEXT image better - also when the image passes (what made it work).
3. Run \`${PYB} skill/anime-art-studio/scripts/scene_gate.py judge "${it.review}" --lineart "${it.clean}"\`. If it says INCOMPLETE, complete the missing parts and run again. Never change an observed fact to get a better verdict; the tool decides. Do not use --approve-file.
4. Return the summary (gate_verdict exactly as the tool printed; quality_score = how good the picture is for a child, 0-10).`,
    { label: `judge:${it.name}`, phase: 'Judge', schema: SUMMARY }),
)
const done = reviews.filter(Boolean)
log(`${done.length}/${args.names.length} images judged: ` + ['PASS', 'FIX', 'REDO', 'INCOMPLETE'].map(v => `${v} ${done.filter(r => r.gate_verdict === v).length}`).join(', '))

phase('Learn')
const LEARN = { type: 'object', properties: {
  cards: { type: 'array', items: { type: 'object', properties: { learned: { type: 'string' }, apply: { type: 'string' }, detect: { type: 'string' }, when: { type: 'string' }, evidence: { type: 'string' } }, required: ['learned', 'apply', 'detect', 'when', 'evidence'] } },
  method_findings: { type: 'array', items: { type: 'string' }, description: 'what this batch proves about prompts, references, routes and models' },
  next_changes: { type: 'array', items: { type: 'string' }, description: 'concrete changes to specs / prompt builder / method before the next batch' },
}, required: ['cards', 'method_findings', 'next_changes'] }
const learn = await agent(`You keep the learning journal of the "anime-art-studio" skill. A batch of ${done.length} images (${args.model || 'unknown model'}) was just judged at the gate:\n${JSON.stringify(done).slice(0, 80000)}\nReview files: "${BASE}/pages/reviews/". Specs: "${BASE}/story/scenes_v2.json". Current tested lessons: "${SK}/references/09-lessons-from-our-drawings.md".
1. Compare candidates of the same scene (names ending _s2 are another seed of the same request) and different scenes to find what the batch PROVES (not guesses) about: one reference image per character, bound character sentences, head-count sentences, extras described by distinct looks, composite layers, three named faces in one generation, solid black and lettering. Say which earlier lessons are confirmed and which are contradicted.
2. Log up to 8 four-part lesson cards with \`${PYB} skill/anime-art-studio/scripts/log_lesson.py --image "<names>" --model "${args.model || 'unknown'}" --verdict pass|fix|redo --learned "..." --apply "..." --detect "..." --when "..."\`.
3. Return the cards, the method findings and the concrete next changes.`,
  { label: 'batch-lessons', phase: 'Learn', schema: LEARN })
return { verdicts: done.map(r => ({ name: r.name, verdict: r.gate_verdict, score: r.quality_score, reasons: r.reasons, fix_plan: r.fix_plan })), learn }
