export const meta = {
  name: 'layer-pick',
  description: 'Hard per-layer gate (lesson 23): one inspector per composite layer checks every seed (digits, wrists, verb, gaze, signatures, plain back, solid black) and picks the best passing seed or none',
  phases: [{ title: 'Inspect', detail: 'one strict inspector per layer, all seeds side by side' }],
}
// args: { root, book: "book2", layers: [{ n: 5, layer: "kota", seeds: [6, 7, 8, 9] }, ...] }
// Files: <base>/pages/raw/scene_NN_<layer>_sV.png; spec: <base>/story/specs_v2/scene_NN.json; sheets: <base>/story/refs/
const ROOT = args.root
const SK = ROOT + '/skill/anime-art-studio'
const BASE = args.book === 'book1' ? ROOT : ROOT + '/' + args.book
const pad = n => String(n).padStart(2, '0')
const PICK = { type: 'object', properties: {
  layer: { type: 'string' },
  seeds: { type: 'array', items: { type: 'object', properties: {
    file: { type: 'string' }, pass: { type: 'boolean' },
    hands: { type: 'array', items: { type: 'object', properties: { which: { type: 'string' }, digits: { type: 'integer' }, own_wrist: { type: 'boolean' } }, required: ['which', 'digits', 'own_wrist'] } },
    verb_ok: { type: 'boolean' }, gaze_ok: { type: 'boolean' }, signatures_missing: { type: 'array', items: { type: 'string' } },
    defects: { type: 'array', items: { type: 'string' } } }, required: ['file', 'pass', 'hands', 'verb_ok', 'gaze_ok', 'signatures_missing', 'defects'] } },
  best: { type: 'string', description: 'file stem of the best PASSING seed, or "" when none passes' },
  best_if_none: { type: 'string', description: 'when none passes: the least bad seed and what code could fix in it' },
  compose_notes: { type: 'string', description: 'measurements for compose: where the hands are (fractions of the layer box), head width / layer height, which way the gaze points' },
}, required: ['layer', 'seeds', 'best', 'best_if_none', 'compose_notes'] }

phase('Inspect')
const results = await parallel(args.layers.map(L => () => {
  const stems = L.seeds.map(v => `scene_${pad(L.n)}_${L.layer}_s${v}`)
  return agent(`You are the hard per-layer gate of a children's anime coloring book (strict: a real person looking closely is the standard; never round in favour of the picture).
Layer "${L.layer}" of scene ${L.n}. Read the spec "${BASE}/story/specs_v2/scene_${pad(L.n)}.json": the layer's prompt, the named character's where/action/emotion and the reality lines. Read the character's sheet in "${BASE}/story/refs/" (the file named in the layer's refs, e.g. KOTA_J.png) and the character line in "${BASE}/story/characters.md". Rules: "${SK}/references/09-lessons-from-our-drawings.md" rules 23-33.
Candidates (Read each): ${stems.map(s => `"${BASE}/pages/raw/${s}.png"`).join(', ')}.
For EVERY candidate: write 2x crops of every visible hand with Python/PIL into "${ROOT}/.cache/zoom/" and Read them; count the digits of each hand (thumb + fingers; exactly 5 needed unless a fist or a hidden hand clearly hides them) and check each hand has its own wrist and forearm. For every standing, walking, jumping or sitting figure crop waist-to-feet and count legs and shoes: two legs each traced from hip to its own shoe (a leg ending in a stump or two shins sharing one shoe fails). Hair and ponytails must hang with gravity or move with the action, never float. Check the verb reads as the spec action to a stranger, the gaze direction, every signature item of the sheet/character line (sweatband, wristbands, bow, glasses, towel, knee bandage, wave lines...), a plain T-shirt back for back views, no solid black areas bigger than a fingertip (pupils are fine), no letters, exactly one child.
ACTION TICK (the page gate failed layers that this pick passed, gate wf_b77de181-38c): split the named character's spec "action" and the layer prompt's pose into its parts (each limb's place, each hand's shape, the body turn, the face direction, the gaze target, the lean, the emotion, feet on or off the floor) and tick each part seen / not seen on a crop. A part not seen sets verb_ok or gaze_ok false: a face square to the viewer when a three-quarter turn was asked, arms behind the back when pockets were asked, eyes on the viewer when eyes to one side were asked, one arm on a two-arm action, a leg stump, or a standing figure with no sole on the floor all fail. List every part not seen in defects.
pass = all hands right AND verb_ok AND gaze_ok (or gaze not visible by design) AND no missing signature AND no serious defect. Pick "best" only among passing seeds. Give compose_notes with measured hand positions as fractions of the image (x, y) and the head width as a fraction of the figure height.`,
    { label: `pick:${L.n}/${L.layer}`, phase: 'Inspect', schema: PICK })
}))
return { picks: results.map((r, i) => ({ n: args.layers[i].n, layer: args.layers[i].layer, best: r.best, best_if_none: r.best_if_none, compose_notes: r.compose_notes, seeds: r.seeds.map(s => ({ file: s.file, pass: s.pass, hands: s.hands.map(h => h.digits).join('/'), defects: s.defects.slice(0, 3) })) })) }
