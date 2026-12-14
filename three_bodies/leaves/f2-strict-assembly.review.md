# Review of f2-strict-assembly

Independent adversarial review of [f2-strict-assembly.md](f2-strict-assembly.md) for parent **F**,
child **F2**. Reviewed against the exact child sources
[b4-f-foundations-three-kinds-and-search-joins.md](b4-f-foundations-three-kinds-and-search-joins.md),
[b6-focus-f-f2.md](b6-focus-f-f2.md), the claimed dependencies, and
[M2-STRICT-REGISTRY.md](M2-STRICT-REGISTRY.md) / [CHEMLEAN-GAP-MAP.md](CHEMLEAN-GAP-MAP.md).

**Verdict: `strict_closed = false`, classification `missing-chemlean-feature`.** The author's
classification and result are correct. No consumer program is written because none can be: the
obstruction is a missing rule of proof (model-to-code adequacy), not open mathematics.

## 1. Fresh checks (run this review, exact)

```sh
uv run chemlean --sorries three_bodies/leaves/b4-f-foundations-three-kinds-and-search-joins.chem.py
uv run chemlean --sorries three_bodies/leaves/b6-focus-f-f2.chem.py
uv run ruff check  <b4> <b6>
uv run ruff format --check <b4> <b6>
```

- b4: `ok (22 theorems; resting 19 on assumptions)`, no `to show:` — matches the report.
- b6: `ok (36 theorems; resting 18 on assumptions)`, no `to show:` — matches the report.
- ruff check: All checks passed. format: 2 files already formatted.
- `three_bodies/leaves/f2-strict-assembly.chem.py` does **not** exist, as the report states. Grep
  finds no `sorry` and no `to show:` in either program.

## 2. Registry scan (verified independently)

`grep -c '^|'` gives 439 table lines (437 data rows after the two header lines the report cites).
No row carries an `F`, `F1`, `F2` or `F3` branch tag: the only `\bF\b` hits are formula variables
(`A F - C G`). No row mentions `b4-f`, `b6-focus`, `foundations`, `any_start` or `what_happens`.
The only kinds-partition row `g0005` is tagged `T, T2`. So no strict micro-leaf composes into F2 —
the report's central composition claim is correct.

## 3. Whole-statement coverage

Theorem W (b6 section 3) has three clauses: HIT, ESC from a bound pair, and the kind-3 scope
exclusion. Each clause's *algebra* is checked in b6:

- HIT: report margin `257/255 < 101/100` and `255/256 > 100/101`, endpoint narrowing, the halving
  budget `40 + bits//16`, the `bits*3//2` restart (theorems A1-A5 in b4, section A in b6).
- ESC: positive-speed persistence, loner naming from the least square, the `E <= 0` bound-pair
  energy sign (b4 B1-B4, b6 section B).
- Scope: the six-label flow, the four-step ask, the `first` table, and both refuted readings
  (universal, exact-HIT) — b6 sections C, F, G.

No b6 theorem states the *executed* method's return, however. The nearest is
`the_search_returns_only_the_six_answers` (label flow). The child is therefore not a checked
statement, only reduced to algebra plus reads. This is exactly the author's position.

## 4. Adversarial checks of the "no math gap" claim

- **Continuity / first-event step (b6 B3).** The endpoint-reaches-`t*` argument is real analysis
  shown in words: pick `eps` with `(257/255)(d+eps) < (101/100)d`, possible since
  `257/255 < 101/100`. This is a genuine expression gap (no checked continuity theorem for the
  gap), not a missing lemma. It matches `events-happen`/`ode-flow` in CHEMLEAN-GAP-MAP. I found no
  hole in the displayed epsilon argument. Not `math-open`.
- **Floor / integer predicate.** b7 independently found that b6's
  `the_restart_by_three_halves_never_shrinks` models real division, which fails at odd counts
  (`3*1215/2 = 1822.5 > 1822 = 1215*3//2`). b7 supplies the floor-restart arithmetic for every
  `b >= 2`, leaving only the naming "`bits` holds an integer". The report correctly notes b7 is not
  a registry leaf and does not close E1. This is a *dependency caveat*, not a math gap, and it does
  not change the classification.
- **Model-to-code (twelve joins).** b6 section 7 lists exactly S1-S4, C1-C2, N1-N3, V1, E1-E2.
  Each is "which Python object is passed / what a body computes", which chemlean has no sentence
  for. V1's identity, radial rate and four rational samples are checked; the naming `Y''.N = -g`
  is a read and the physics is a modelling `given`. Consistent.
- **Inherited read joins.** The report names them (each in `fact_the_motion_goes_on`, the loner
  code join, `tree_pair_alone`, `fact_what_is_left` J17.5 and the `E=0` split). I confirmed b4
  section 6 lists these and that b4's program states them as comments, not `sorry`s. Correct: a
  read join is not an unshown mathematical step.
- **Stronger leaves that might compose.** b4 (proved-conditional), b6 (reduced), b7 (arithmetic
  only), and the r15/r16 sibling [b4-f-foundations-leaver-pair-return-joins](b4-f-foundations-leaver-pair-return-joins.md)
  (proved-conditional, `strict_closed = false`) all stop at the same model-to-code boundary. None
  states the child; importing them would carry the code joins as `given`s, which the theorem rule
  forbids.

## 5. Findings

1. **Classification correct.** The blocker is a missing chemlean rule of proof
   (`program-formula`, plus `events-happen` and `integers`), exactly as CHEMLEAN-GAP-MAP tags F2.
   Not `strict`, not `math-open`.
2. **No false step found.** Every numeric claim I re-derived is exact: `257/255 ≈ 1.00784 < 1.01`
   and `255/256 > 100/101`; the floor restart grows for `b >= 2`; the bound-pair sign at `E <= 0`
   is checked in b4.
3. **Minor caveat, already acknowledged.** The b6 restart theorem is a real-division model; the
   floor version lives in b7 and is not integrated. The report records this and does not lean on
   the b6 name. No correction needed to the verdict, but a consumer should cite b7, not b6, for the
   floor step.
4. **Honest result.** `strict_closed = false`; no node closed; no statement weakened (Theorem W is
   the unchanged target). The absence of `f2-strict-assembly.chem.py` is the right call, not an
   omission.

**Conclusion: confirm the author's result.** Parent F, child F2:
`strict_closed = false`, `classification = missing-chemlean-feature`.
