export const meta = {
  name: 'leaf-b-h-round3',
  description: 'Round 3 on subtree H: break the ranked round-2 gaps into atomic lemmas, attack with Sonnet, escalate to Opus, verify',
  phases: [
    { title: 'Decompose', detail: 'one Sonnet agent per blocking gap' },
    { title: 'Attack', detail: 'Sonnet tries each lemma; Opus takes the stuck ones' },
    { title: 'Verify', detail: 'adversarial Sonnet check of every claimed result' },
    { title: 'Synthesize', detail: 'round 3 index' },
  ],
}

const W = '/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves'
const COMMON = `
You work in the git worktree ${W} (branch h-polar-leaves) of a three-body-problem research repo. cd there first.
Read ${W}/LEAF_B.md section H, ${W}/three_bodies/leaves/README.md (round 1 index) and three_bodies/leaves/ROUND2.md (round 2 results, refutations and the ranked list for the whole of H), and the leaf files and notes (three_bodies/notes/183-187, and others they cite) relevant to your task.
Rules: proofs are chemlean programs (*.chem.py) or careful hand proofs in markdown; read /home/ubuntu/work/three-body-problem/worktrees/chemlean/docs/specs/language.md before writing chemlean.
Never weaken a claim to make it pass; a float run is evidence, not proof; mark hand joins; name sources and say whether you actually read them (a theorem only quoted is marked so and nothing rests on it without saying so).
Do NOT touch /home/ubuntu/work/three-body-polar, the main checkout, or the chemlean checkout. Do not run the full test suite or ruff.`

const LEMMAS = {
  type: 'object',
  properties: {
    lemmas: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          id: { type: 'string', description: 'unique slug starting with r3-' },
          parent: { type: 'string' },
          statement: { type: 'string' },
          why: { type: 'string' },
          sources: { type: 'string' },
          kind: { type: 'string', enum: ['textbook', 'computation', 'reduction', 'new-math', 'impossibility'] },
          tractability: { type: 'integer', minimum: 1, maximum: 5 },
        },
        required: ['id', 'parent', 'statement', 'why', 'sources', 'kind', 'tractability'],
      },
    },
  },
  required: ['lemmas'],
}
const RESULT = {
  type: 'object',
  properties: {
    status: { type: 'string', enum: ['proved', 'proved-conditional', 'refuted', 'reduced', 'stuck'] },
    files: { type: 'array', items: { type: 'string' } },
    summary: { type: 'string' },
    hand_joins: { type: 'string' },
    sublemmas: { type: 'array', items: { type: 'string' } },
  },
  required: ['status', 'files', 'summary', 'hand_joins', 'sublemmas'],
}
const VERDICT = {
  type: 'object',
  properties: {
    verdict: { type: 'string', enum: ['sound', 'sound-with-fixes', 'gap', 'wrong'] },
    issues: { type: 'string' },
    fixed: { type: 'boolean' },
  },
  required: ['verdict', 'issues', 'fixed'],
}

const GAPS = [
  { key: 'k1-data', focus: 'Data D1 to D4 and the tube N0 with relative, d-free constants (round 2 G1, G2, G6c). Carries S4a, the whole normal-form chain, and S4. Close the four complex-analysis sorries of r2-g1-h21-data-exact-weights and the reality of generators.' },
  { key: 'k2-graph', focus: 'The d-uniform graph construction and shear chart (round 2 G2, G3, G6c): the shear chart fails for small d as posed; decide between d >= p^s and a relative drift hypothesis, and prove S4 down to d = exp(-a/p^3) or show where it fails.' },
  { key: 'k3-twist', focus: 'Settle I2: is the twist error O(p^4 + p^2 d) or O(p^4/d)? Three round-2 leaves disagree. Derive it once, exactly, and list which leaves must change.' },
  { key: 'k4-cnew', focus: 'Move H3 and H4 to C_new (round 2 G5 refuted the physical C claim). Restate each H3/H4 leaf that uses C in terms of C_new and check the monotonicity per circuit; also label covariance for all rows of the p^4 table.' },
  { key: 'k5-tie', focus: 'G6b: the tie sign in the sigma-symmetric set (two conventions for sigma give opposite results; settle with one consistent convention from scratch), the N1 = 0 and Wieferich cases of note 187, and the repair note 187 needs after the two refutations (ub-seventh-pole, cplus-minus A_a B1).' },
  { key: 'k6-herman', focus: 'Herman invariant curve theorem with the corrected constants (5.8, 0.081, threshold 29/80): apply it correctly to our map, and close whatever else G4 left open.' },
  { key: 'k7-clock', focus: 'G6a: the three calculus sorries in the clock lemma and the inner floor (b-prime), which was only reduced. Note the refutations: tau1 = 40 not needed, eccentricity form false at apoapsis starts.' },
  { key: 'k8-topology', focus: 'Hand joins in topology (G3, G4): Jordan curve and Schoenflies facts on the annulus/cylinder used by the barrier argument; find a source you can actually read and state exactly what is used, or prove the needed special case directly.' },
  { key: 'k9-uc', focus: 'G6b U_c (the all-time bound R <= S^c under NOHIT is probably false on part of U_c: decide it, compute P0) and U_b at order ten.' },
]

phase('Decompose')
const dec = await parallel(GAPS.map(g => () => agent(`${COMMON}

Your gap: ${g.key}. ${g.focus}
Break it into the smallest independent lemmas whose conjunction (plus stated hand joins) closes the gap, recursively, until each leaf is one self-contained statement attackable in one sitting (aim 5-10). Make each statement precise with all hypotheses and quantifiers. Mark textbook vs computation vs new mathematics honestly. Omit leaves already fully proved in the repo. Ids must start with r3-${g.key}-. Do not write files.`,
  { label: `decompose:${g.key}`, phase: 'Decompose', schema: LEMMAS, model: 'sonnet' })))

const seen = new Set()
const work = dec.filter(Boolean).flatMap(d => d.lemmas)
  .filter(l => { const k = l.id.toLowerCase(); if (seen.has(k)) return false; seen.add(k); return true })
  .sort((a, b) => b.tractability - a.tractability)
log(`${work.length} round-2 lemmas to attack`)

const attackPrompt = (l, prior) => `${COMMON}

Lemma ${l.id} (serves ${l.parent}, kind ${l.kind}):
${l.statement}
Why: ${l.why}
Sources: ${l.sources}
${prior ? `\nA previous attempt reported:\n${prior}\nGo further: find the missing idea, a counterexample, or a sharper reduction.` : ''}

Prove it, refute it, or reduce it to strictly smaller precise statements. Write ONLY new files three_bodies/leaves/${l.id}.md (plain words, at most 500 lines; the top lists joins made by reading and sources with read/quoted status) and, where feasible, three_bodies/leaves/${l.id}.chem.py (run uv run chemlean <file> and --sorries). Unshown steps are named sorries. Edit no other file. If the statement is false or ill-posed, say so and give the corrected one. 'proved' only if every step is shown.`

phase('Attack')
const results = await pipeline(work,
  l => agent(attackPrompt(l), { label: `sonnet:${l.id}`, phase: 'Attack', schema: RESULT, model: 'sonnet' }),
  async (r, l) => {
    if (r && (r.status === 'stuck' || (r.status === 'reduced' && l.tractability >= 3))) {
      const o = await agent(attackPrompt(l, `${r.status}: ${r.summary}\nRemaining: ${r.sublemmas.join(' | ')}`),
        { label: `opus:${l.id}`, phase: 'Attack', schema: RESULT, model: 'opus' })
      return { first: r, final: o || r, escalated: true }
    }
    return { first: r, final: r, escalated: false }
  },
  async (x, l) => {
    const f = x.final
    if (!f || !['proved', 'proved-conditional', 'refuted'].includes(f.status)) return { lemma: l, ...x, verdict: null }
    const v = await agent(`${COMMON}

Adversarially check a claimed result. Lemma ${l.id}: ${l.statement}
Claimed: ${f.status}. Summary: ${f.summary}. Hand joins: ${f.hand_joins}. Files: ${f.files.join(', ')}.
Read the files; hunt for a false step, hidden assumption, float used as proof, weakened statement, missed case, or misquoted source. Run any .chem.py with uv run chemlean and --sorries. Fix fixable issues in those files only (fixed=true); if wrong, correct the status line at the top of the .md. Default to 'gap' if you cannot confirm a step.`,
      { label: `verify:${l.id}`, phase: 'Verify', schema: VERDICT, model: 'sonnet' })
    return { lemma: l, ...x, verdict: v }
  })

const rows = results.filter(Boolean).map(r => ({
  id: r.lemma.id, parent: r.lemma.parent, kind: r.lemma.kind, tractability: r.lemma.tractability,
  statement: r.lemma.statement, status: r.final ? r.final.status : 'failed', escalated: r.escalated,
  verdict: r.verdict ? r.verdict.verdict : null, issues: r.verdict ? r.verdict.issues : null,
  summary: r.final ? r.final.summary : null, sublemmas: r.final ? r.final.sublemmas : [],
}))

phase('Synthesize')
const index = await agent(`${COMMON}

Write ${W}/three_bodies/leaves/ROUND3.md (at most 500 lines, plain words): for each of the nine gaps (k1 to k9), the round-3 leaves with status and file links, whether the gap is now closed (strict: all leaves verified sound, no sorry, no unread join), what changed in round-1 and round-2 leaves' standing as a result, and a ranked list of what remains. Edit no other file.
Results JSON:
${JSON.stringify(rows)}`, { label: 'synthesize', phase: 'Synthesize', model: 'sonnet' })

return { rows, index }
