# Shared exact-join audit

Date: 2026-12-14. This records closures of individual read-join obligations, not closure of their
consumer leaves or any H parent.

## Independently strict

Each row has an independent Sonnet verdict `sound`, `strict_closed=true`, no remaining joins or
sorries, and a fresh coordinator run of chemlean, `chemlean --sorries`, ruff and ruff format.

| Join | Exact scope | Fresh program result |
|---|---|---|
| `0-h-jacobi-canonical-two-form` | Linear inverse-transpose canonicity and Jacobi cross brackets | 7 theorems; no sorry |
| `17-h-physical-energy-lower-bound` | Physical outer energy lower bound and weighted chart form | 8 theorems; no sorry |
| `20-h-monotonicity-g` | Exact monotonicity and quarter bound on the square | 10 theorems; no sorry |
| `21-h-xi4-le-xi3-correction` | Corrected `xi^4` row, including the literal-constant threshold | 9 theorems; no sorry |
| `24-h-start-energy-band` | Initial fixed band to weighted energy bounds | 8 theorems; no sorry |
| `38-h-j-telescope` | General finite telescoping induction under H-SECT | 6 theorems; no sorry |
| `39-h-j-coeff` | Sigma, coefficient and difference-quotient identities | 5 theorems; no sorry |
| `40-h-j-lambda-bounds` | Exact Lambda bounds for positive mass ratios | 16 theorems; no sorry |

The first is a self-contained finite-algebra hand proof with exact scalar checks. The other seven
are mechanical micro-obligations. Explicit `given(...)` antecedents are part of these implications;
they do not prove the consumers' other source or dynamical inputs.

These eight raise the registry from 17 to **25 strict leaves**. The strict H-node count remains
**zero**. No consumer has been reclassified as strict merely because one join closed.

## Not promoted

Author `strict_closed=true` claims were not counted without the independent result. Reviews that
return `sound`, `sound-with-fixes`, or `strict_closed=false` remain non-strict. In particular the
Banach, Cauchy, Weierstrass, ODE, global Kepler, chart-smoothness, and analytic-flow arguments still
have explicit analysis bases, source joins, or open reductions. The final tide scalar assembly is
also not strict for the original consumer join: it proves a pointwise bound, while H-mean is still
needed for the longitude mean, and its geometric premises remain open.

The completed workflow's final tally independently confirms exactly the eight rows above among 42
attackable clusters. It returned no other strict shared join.

The scaled round produced three further author `strict_closed=true` claims, none accepted. The two
H-J-SIGN-ORIENT attempts have a canonical independent `sound-with-fixes`, `strict_closed=false`
verdict: a recorded orientation convention does not close the consumer's source join. The
H-I-close-to-one attempt also has an independent `sound-with-fixes`, `strict_closed=false` verdict:
it conflates physical and changed outer variables, assumes the geometric tide condition without its
small-`p` threshold, and misidentifies the consumer's quantitative `E-identity`. Its H8 repair fixed
those three defects but remains `sound-with-fixes`, `strict_closed=false`: it uses note 183 rather
than the consumer's note 185 action, and still has vector, mean-contraction, uniform-fibre and scalar
composition hand joins. Its bottom-up pointwise vector-tide piece `h9-i-vector-tide` then passed an
independent `sound`, `strict_closed=true` review and fresh coordinator checks. This closes only the
3D pointwise estimate, not averaging or consumer composition. The bounded mechanical shard then
independently closed `m2-g2911`, the exact exponent identity `p^41 / p^6 / p^27 = p^8` for
`0 < p <= 1`, and fresh coordinator checks passed. Four further H41 exponent rows, `m2-g3036`,
`m2-g3037`, `m2-g3528`, and `m2-g3979`, also passed independent review and fresh coordinator checks.
A later shard-3 batch added 30 independently strict H micro-lemmas and 28 outside H, all
fresh-checked by the coordinator. A frozen coordinator manifest then verified 331 unique independently strict mechanical obligations
(156 H and 175 non-H). With the older 26 H leaves and scalar package, the audited counts are **183
strict H leaves, 358 strict leaves overall, and 0 strict nodes**. The child
`h41-averaged-closeness-c8` remains conditional.

`wf_ace68f3a-8eb` is now complete: all 75 agents returned and no agent errored. Its final independent
checks are H-J-EXPONENT `sound`, H-J-AVG `sound`, H-J-SIGN-ORIENT `sound-with-fixes`,
H-G-series-legendre `sound-with-fixes`, H-J-IVT `sound-with-fixes`, H-I-close-to-one
`sound-with-fixes`, and H-J-BAND and H-J-SADDLE `gap`. **Every one has `strict_closed=false`.**
`strict_leaves=[]`; no new strict leaf, child, or parent is awarded.

## Consumer retest

The eight closed joins belong to three direct consumers among the 34 exact-sound non-strict leaves;
none belongs to a non-H consumer. Fresh chemlean/`--sorries` runs on all three still report open
inputs: mixed-rate Gronwall retains its collected join theorem, traverse-end tests retains four
sorries, and physical-per-circuit retains three. The full 34-consumer propagation round promotes
**0 of 34**. Closing a shared obligation removes a named scalar or algebraic read step; it does not
erase the consumer's other source, ODE, topology, or dynamical joins. Do not repeat this fan-out
without a new strict join or a changed consumer dependency.

## Recomputed parent graph

The rebuilt graph has `strict_parents=[]` and `ready=[]`. Five K7 micro-parents are in the pending
A06/A15 rule cluster: `K7-I01a`, `K7-I06a`, `K7-I07a`, `K7-I08a`, and `K7-I11a`. These are
micro-parents, not tree-level D or H parents. The two current drafts do **not** complete that
cluster: A06 rejects changing wave names in an antiderivative, while A15 has no integral-composition
rule. A further sound composition certificate is needed after those branches merge, followed by
fresh program checks and independent review.

## Run accounting

The shared-join run is retired. Its journal has 44 phase-less `started` records: 18 have results
matched by key, while 26 have no result. The 26 are stopped-run metadata, not completed proofs or
reviews. No verdict is inferred from a `started` record or from an author's claim alone.

## Parent check

`uv run chemlean --sorries three_bodies/general_theorem.chem.py` still lists only
`what_is_left_is_open` at line 328. The general theorem does not import these leaves; the check
shows that this round adds no parent sorry, not that the open problem is reduced.
