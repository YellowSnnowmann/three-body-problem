export const meta = {
  name: 'leaf-b-hard-core',
  description: 'Hard core of Leaf B outside H: Opus plans several strategies per core lemma, Sonnet attacks the pieces, Opus escalates, Sonnet verifies, Opus judges',
  phases: [
    { title: 'Plan', detail: 'one Opus planner per core lemma: exact statement, refuted routes, 2-3 strategies' },
    { title: 'Attack', detail: 'Sonnet per sub-lemma, Opus on stuck ones' },
    { title: 'Verify', detail: 'adversarial Sonnet check' },
    { title: 'Judge', detail: 'Opus per core lemma: what advanced, what next' },
  ],
}

const W = '/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves'
const COMMON = `
You work in the git worktree ${W} (branch leaf-b-leaves) of a three-body-problem research repo. cd there first.
Context files: LEAF_B.md; three_bodies/leaves/README.md (round 1) and three_bodies/leaves/ROUND2.md (round 2: results, 12 refutations, ranked hard core). Read the leaf files and notes your task names.
Rules: proofs are chemlean programs (*.chem.py) or careful hand proofs in markdown; read /home/ubuntu/work/three-body-problem/worktrees/chemlean/docs/specs/language.md before writing chemlean.
Never weaken a claim to make it pass; a float run is evidence, not proof; mark hand joins; name sources and say whether you actually read them. You may search the web (WebSearch or exa tools) for the literature; a paper you only saw quoted is marked so and nothing rests on it.
Subtree H (polar band) is handled elsewhere. Do NOT touch /home/ubuntu/work/three-body-polar, the main checkout, other worktrees, or the chemlean checkout. Do not run the full test suite or ruff. Do not commit.`

const CORES = [
  { key: 'c1-drift', focus: 'Drift and a common margin over all trips (S1, M1, ledger K). Round 2: per-trip loss is a constant times S^-3/2, so summing losses diverges; the averaging remainder H3 is proved for one excursion. Need a margin uniform in the trip index by a mechanism other than summing losses (cancellation over trips, a conserved or monotone quantity, a renormalised margin, a recurrence argument), or a proof that no uniform margin exists for some rational start.' },
  { key: 'c2-m1', focus: 'Structural argument for M1 (same inner pair on consecutive trips) outside the polar band, including equal inner masses. Refuted in round 2: planar slow reduction, adiabatic energy defect, leg as secular flow, Moser trapping, the J4 order audit; m1o-no-summable-shortcut shows error control cannot close it. Find an invariant, Lyapunov function, KAM/twist barrier, or prove that M1 fails (an explicit unbounded-margin-loss orbit).' },
  { key: 'c3-p2', focus: 'Exact equality in P2: recognise a final zero-speed (parabolic) escape. No interval test certifies equality and Sigma has empty interior. Decide: does a parabolic final escape occur from any rational start (arithmetic/transcendence obstruction vs. existence), and if it can, what structural certificate (stable manifold of the parabolic infinity, McGehee coordinates, analytic continuation) proves it in finitely many steps.' },
  { key: 'c4-t3', focus: 'T3: coverage of every rational input and existence of finite certificates (L5-prime for kind P; thin sets; r2-g9-t3-* leaves). Either show every rational start has a certificate of one of the kinds, or reduce D to a known undecidable / open problem, or prove a precise obstruction (e.g. a semidecision cannot exist for one of B, P, O).' },
  { key: 'c5-s2tail', focus: 'S2 compact tail: a spin floor for all time on an infinite compact tail, Case II of m2-frozen-reduces-to-M1, and a margin on the 183 ungated levels that is not a function of the state alone.' },
]

const PLAN = {
  type: 'object',
  properties: {
    statement: { type: 'string', description: 'the exact core statement as you now understand it' },
    literature: { type: 'string', description: 'what is known, with sources and read/quoted status' },
    strategies: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          name: { type: 'string' },
          idea: { type: 'string' },
          lemmas: {
            type: 'array',
            items: {
              type: 'object',
              properties: {
                id: { type: 'string', description: 'unique slug, starting with the core key, e.g. c2-m1-s1-twist-coefficient' },
                statement: { type: 'string' },
                why: { type: 'string' },
                sources: { type: 'string' },
                tractability: { type: 'integer', minimum: 1, maximum: 5 },
              },
              required: ['id', 'statement', 'why', 'sources', 'tractability'],
            },
          },
        },
        required: ['name', 'idea', 'lemmas'],
      },
    },
  },
  required: ['statement', 'literature', 'strategies'],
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

const attackPrompt = (c, s, l, prior) => `${COMMON}

Core problem ${c.key}: ${c.focus}
Strategy "${s.name}": ${s.idea}
Your lemma ${l.id}:
${l.statement}
Why: ${l.why}
Sources: ${l.sources}
${prior ? `\nA previous attempt reported:\n${prior}\nGo further: find the missing idea, a counterexample, or a sharper reduction.` : ''}

Prove it, refute it, or reduce it to strictly smaller precise statements. Write ONLY new files three_bodies/leaves/${l.id}.md (plain words, at most 500 lines; the top lists joins made by reading and sources with read/quoted status) and, where feasible, three_bodies/leaves/${l.id}.chem.py (run uv run chemlean <file> and --sorries). Unshown steps are named sorries. Edit no other file. If the statement is false or ill-posed, say so and give the corrected one. 'proved' only if every step is shown.`

const results = await pipeline(CORES,
  c => agent(`${COMMON}

Core problem ${c.key}. ${c.focus}

You are the planner. Read the round-1 and round-2 leaves for this problem, including every refutation. Search the literature for what is known (e.g. Chazy, Alekseev, Moeckel, McGehee, Marchal, Guardia-Martin-Seara, Saari, undecidability results for dynamical systems, as relevant). Then:
1. State the core problem exactly.
2. Say which routes are now ruled out and why.
3. Propose 2 or 3 genuinely different strategies, not variants of refuted ones. At least one may aim at a counterexample or impossibility if that is plausible.
4. Break each strategy into 3-6 precise lemmas, each attackable in one sitting.
Do not write files.`,
    { label: `plan:${c.key}`, phase: 'Plan', schema: PLAN, model: 'opus' }),
  async (plan, c) => {
    if (!plan) return null
    const items = plan.strategies.flatMap(s => s.lemmas.map(l => ({ s, l })))
    const done = await pipeline(items,
      ({ s, l }) => agent(attackPrompt(c, s, l), { label: `sonnet:${l.id}`, phase: 'Attack', schema: RESULT, model: 'sonnet' }),
      async (r, { s, l }) => {
        if (r && (r.status === 'stuck' || r.status === 'reduced')) {
          const o = await agent(attackPrompt(c, s, l, `${r.status}: ${r.summary}\nRemaining: ${r.sublemmas.join(' | ')}`),
            { label: `opus:${l.id}`, phase: 'Attack', schema: RESULT, model: 'opus' })
          return { first: r, final: o || r, escalated: true }
        }
        return { first: r, final: r, escalated: false }
      },
      async (x, { s, l }) => {
        const f = x.final
        if (!f || !['proved', 'proved-conditional', 'refuted'].includes(f.status)) return { strategy: s.name, lemma: l, ...x, verdict: null }
        const v = await agent(`${COMMON}

Adversarially check a claimed result. Lemma ${l.id}: ${l.statement}
Claimed: ${f.status}. Summary: ${f.summary}. Hand joins: ${f.hand_joins}. Files: ${f.files.join(', ')}.
Read the files; hunt for a false step, hidden assumption, float used as proof, weakened statement, missed case, or misquoted source. Run any .chem.py with uv run chemlean and --sorries. Fix fixable issues in those files only (fixed=true); if wrong, correct the status line at the top of the .md. Default to 'gap' if you cannot confirm a step.`,
          { label: `verify:${l.id}`, phase: 'Verify', schema: VERDICT, model: 'sonnet' })
        return { strategy: s.name, lemma: l, ...x, verdict: v }
      })
    const rows = done.filter(Boolean).map(r => ({
      strategy: r.strategy, id: r.lemma.id, statement: r.lemma.statement.slice(0, 500),
      status: r.final ? r.final.status : 'failed', escalated: r.escalated,
      verdict: r.verdict ? r.verdict.verdict : null, issues: r.verdict ? (r.verdict.issues || '').slice(0, 600) : null,
      summary: r.final ? (r.final.summary || '').slice(0, 1200) : null, sublemmas: r.final ? r.final.sublemmas : [],
    }))
    const judge = await agent(`${COMMON}

You judge core problem ${c.key}. Plan: ${JSON.stringify({ statement: plan.statement, literature: plan.literature, strategies: plan.strategies.map(s => ({ name: s.name, idea: s.idea })) })}
Results: ${JSON.stringify(rows)}
Read the key leaf files. Write three_bodies/leaves/CORE-${c.key}.md (at most 300 lines, plain words): the exact core statement; the strategies tried and how far each got; refutations; whether the core problem moved (be strict and honest); the single most promising next step with a precise statement. Edit no other file. Return a 6-line summary.`,
      { label: `judge:${c.key}`, phase: 'Judge', model: 'opus' })
    return { key: c.key, rows, judge }
  })

return results.filter(Boolean).map(r => ({ key: r.key, judge: r.judge, counts: r.rows.reduce((a, x) => (a[x.status] = (a[x.status] || 0) + 1, a), {}) }))
