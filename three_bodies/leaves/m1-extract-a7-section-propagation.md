# m1-extract-a7-section-propagation: mechanical micro-ledger for child `a7-section-propagation` under parent `A`

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child
[`a7-section-propagation`](a7-section-propagation.md) of parent `A` in
[`LEAF_B.md`](../../LEAF_B.md). It is read-only: no existing leaf, program or ledger is
edited, and no proof program is written. It extracts only elementary obligations that current
totum could check as exact algebra, order, substitution or quotient/remainder steps.
Nothing here closes `a7`, `A` or `B`, and no row is a self-declared strict closure.

Sources read for this ledger: [`a7-section-propagation.md`](a7-section-propagation.md),
[`a7-section-propagation.totum.py`](a7-section-propagation.totum.py), the `A` row of
[`LEAF_B.md`](../../LEAF_B.md), and the header of [`a6-parametric-family-qe.md`](a6-parametric-family-qe.md)
(the directly linked dependency, read only to confirm that its decision procedure rests on the
cited Tarski-Seidenberg theorem). No other leaf file was opened. The leaf's own joins are taken
as read-only joins and are never used as a hypothesis of an eligible row.

## The exact remaining claim of child a7

The leaf states the setting in section 1 and then makes four distinct claims. Split exactly:

- **(C1) Theorem 1, integral saturation.** Let `Sigma` be a set of states, `I` a conserved
  quantity map, `Omega` a target set, and `Omega* = {c : for all y in Sigma, I(y)=c implies
  y in Omega}`. For a start `x0` with finite `tau(x0)` and `I(x0) in Omega*`, the section
  point `Phi(x0)` lies in `Omega`.
- **(C2) Common margin, section 3.** If `Omega` is expressed as a nested family `Omega_eps`
  with `Omega_eps` inside `Omega_{eps/2}`, the saturations `Omega*_eps` inherit the nesting.
- **(C3) Theorem 2 correctness, section 4.** If a rational box `B` contains `Phi(x0)` and `B`
  lies inside `Omega` (or inside its complement), then `Phi(x0)` lies in `Omega` (or not in
  `Omega`). The exact membership test of `B` in a half-space is the arithmetic part.
- **(C4) Exact integral boundaries, sections 2 and 6 / U1.** A boundary face given by an exact
  integral is decided at the start: `Phi(x0)` is on the face iff `I(x0)` is the face value.
  For a rational start the value is rational and the test is rational arithmetic.

Everything else the leaf asserts is a procedure, a convergence or halting statement, a
semialgebraicity statement over `Omega`, an existence claim about `Omega*` or the certificates,
a transcendental boundary statement, or an attribution to S2/M0. Those are listed in DROPPED
with the exact reason. Every case of C1 to C4 is covered below.

## Eligibility rule used

A piece is eligible only if it is one self-contained implication whose antecedents are
explicit scalar or geometric hypotheses and whose single step is finite algebra, order,
substitution, or quotient/remainder. No row imports `A06` (FTC2), `A15` (symbolic
trigonometry), wave-integral composition, a cited mathematical source, an unproved read-only
join, external analysis (integration, limits, implicit function theorem, ODE flow, interval
Newton, computability) or numerical evidence. A desired conclusion is never placed among the
hypotheses; where a conservation law or a flow fact is needed, it appears as an explicit
antecedent and its proof is dropped.

## Eligible ledger (A7E-01 to A7E-15, dependency order)

Notation: `Q` rational; `Sigma` the section set; `I` the conserved-quantity map; `Omega` the
target set; `Phi(x0)` the first section point; `B` a nonempty rational box. Rows A7E-01 to
A7E-06 are pure set and logic steps; A7E-07 to A7E-15 are exact rational-arithmetic steps. No
row uses a float or a numeric run.

### C1. Theorem 1, integral saturation (section 2)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| A7E-01 | `Sigma` a set; `I: Sigma -> R^k`; `Omega` a subset of `R^k`; `Omega* = {c in R^k : for all y in Sigma, I(y)=c implies y in Omega}`; `Phi(x0) in Sigma`; `I(Phi(x0)) = I(x0)`; `I(x0) in Omega*` | `Phi(x0) in Omega` | instantiate the universal in `Omega*` at `y = Phi(x0)` and `c = I(x0)`; the antecedent `I(Phi(x0)) = I(x0)` satisfies its guard, so the membership follows |
| A7E-02 | `Omega_1` and `Omega_2` subsets of `R^k` with `Omega_1` inside `Omega_2`; `Omega*_i = {c : for all y in Sigma, I(y)=c implies y in Omega_i}` for `i = 1, 2` | `Omega*_1` inside `Omega*_2` | `y in Omega_1` implies `y in Omega_2`; a universal implication weakens when its matrix weakens |
| A7E-03 | for every `eps > 0`, `Omega_eps` inside `Omega_{eps/2}`; `Omega*_eps = {c : for all y in Sigma, I(y)=c implies y in Omega_eps}` | `Omega*_eps` inside `Omega*_{eps/2}` for every `eps > 0` | apply A7E-02 with `Omega_1 = Omega_eps` and `Omega_2 = Omega_{eps/2}` |

### C2. Common margin (section 3)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| A7E-04 | `Phi(x0) in Sigma`; `I(Phi(x0)) = I(x0)`; `I0` a point of `R^k`; `Omega_face = {y in Sigma : I(y) = I0}` | `Phi(x0) in Omega_face` if and only if `I(x0) = I0` | substitute `I(Phi(x0)) = I(x0)` in the defining equality; membership in `Sigma` already holds |

Note: A7E-03 is the only mechanical step in section 3. The leaf's sentence "a common margin
passes from `Omega` to `Omega*`" needs `Omega*` to be the union of the `Omega*_eps` with each
`Omega*_eps` closed. Nesting alone gives only `Omega*_eps` inside `Omega*_{eps/2}`; the union
of saturations is contained in the saturation of a union, not equal to it in general, and
closedness is not addressed. That full transfer is recorded as G1 (open), not as an eligible
row and not asserted.

### C3. Theorem 2 correctness and the box margin (sections 4 and 6)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| A7E-05 | `Phi(x0) in B`; `B` inside the interior of `Omega` | `Phi(x0) in Omega` | the interior of `Omega` is inside `Omega`; membership transfers along a subset |
| A7E-06 | `Phi(x0) in B`; `B` inside the complement of `Omega` | `Phi(x0) not in Omega` | membership transfers along a subset; `B` and `Omega` are disjoint |
| A7E-07 | `B` nonempty and bounded below with `lo = min(B)`; `c` rational | `B` inside `{x : x > c}` if and only if `lo > c` | `min(B) = lo`, so "every `x` in `B` has `x > c`" holds exactly when `lo > c` |
| A7E-08 | `B` nonempty with `min(B) = c` | `B` is not inside `{x : x > c}` | the element attaining the minimum `c` lies in `B` and is not `> c` |
| A7E-09 | `B` nonempty; `min(B) = lo`; `lo > c`; the boundary of `H = {x : x > c}` is the point `c` | `dist(B, {c}) >= lo - c > 0` | every `x` in `B` has `x >= lo`, so `x - c >= lo - c > 0` |
| A7E-10 | `J` finite; for each `j` in `J`, rationals `c_j` and a nonempty box `B_j = [lo_j, hi_j]`; `H_j = {z : z_j > c_j}`; `B = product of the B_j` | `B` is inside the intersection of the `H_j` if and only if `lo_j > c_j` for every `j` in `J` | a point is in the intersection iff each coordinate test holds; each test reduces to `lo_j > c_j` by A7E-07; a finite conjunction of true statements is true |
| A7E-11 | rational interval `[a, b]`; rationals `r` and `s` with `s != 0` | `a+r`, `b+r`, `a*r`, `b*r`, `a/s`, `b/s` are rational and any order comparison between them is decided | `Q` is a field closed under `+`, `-`, `*` and division by a nonzero element, and is totally ordered |

### C4. Rational exactness at the start (sections 2, 4 and 6 / U1)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| A7E-12 | `p` in `Q[z_1, ..., z_n]`; `x0` in `Q^n`; `I(z) = p(z)` | `I(x0)` is rational; for any rational `c` the sign of `I(x0) - c` is decided by exact rational arithmetic | `Q` is closed under `+` and `*` and is ordered, so substituting rational coordinates and comparing with `c` stays in `Q` |
| A7E-13 | rational `x, y, u, w, c`; `L = x*w - y*u` | `L^2 < c` is a rational comparison and is decided | substitute the rationals, compute `L` in `Q`, square it and compare with `c` in `Q` |
| A7E-14 | rational `x, y, u, w` with `x^2 + y^2 > 0`; `r = sqrt(x^2 + y^2)`; `k = (u^2 + w^2)/2`; `E = k - 1/r` | `E < 0` if and only if `k^2*(x^2 + y^2) < 1` | `E < 0` iff `k < 1/r` iff `k*r < 1` (multiply by `r > 0`); `k >= 0` so `k*r >= 0`; square the nonnegative inequality and use `r^2 = x^2 + y^2` |
| A7E-15 | rational `x, y, u, w` with `x^2 + y^2 > 0`; `r = sqrt(x^2 + y^2)`; `k = (u^2 + w^2)/2`; `E = k - 1/r` | `E = 0` if and only if `k^2*(x^2 + y^2) = 1` | `E = 0` iff `k*r = 1`; `k*r >= 0`; squaring is injective on `[0, infinity)`, so `k*r = 1` iff `k^2*r^2 = 1`, and `r^2 = x^2 + y^2` |

The case `k = 0` of A7E-14 and A7E-15 is included, not assumed away: `k = 0` gives `E = -1/r < 0`
and `k^2*r^2 = 0 < 1`, so both equivalences hold. This replaces the chem file's separate
`k == 0` branch without weakening it.

## Coverage of every case of child a7

| Case of `a7` | Covered by | Status of the case |
| --- | --- | --- |
| §1 setting, section `Sigma`, `tau`, `Phi`, rational start | A7E-12 for the rational start | definitions; no claim beyond rational exactness |
| §2 Theorem 1 (saturation implication) | A7E-01 | mechanical logic; conservation `I(Phi(x0))=I(x0)` is D1 |
| §2 "`Omega*` is semialgebraic by a6" | none | D2, D3 |
| §2 "the test `I(x0) in Omega*` is exact" | A7E-12 only for the rationality of `I(x0)` | membership in `Omega*` is D3 |
| §2 limit: `Omega*` empty or far smaller for LEAF_B certificates | none | D4, D5, D18 |
| §3 common margin and its passage to `Omega*` | A7E-03 (nesting only) | full transfer G1 (open) |
| §4 Theorem 2 correctness, positive box | A7E-05 | eligible |
| §4 Theorem 2 correctness, complement box | A7E-06 | eligible |
| §4 halting: width tends to 0, IFT continuity | none | D6, D7 |
| §4 procedure `P`: N-loop, certified sign change, dovetailing | none | D8 |
| §5 Kepler equation and regularisation not needed | none | D14 |
| §6 certificate parts 1 and 2 (rational step data, box containment replay) | A7E-11, A7E-05, A7E-06 | eligible arithmetic and set steps |
| §6 certificate part 3 (interval Newton bracket, sign facts) | none | D7 |
| §6 certificate part 4 (final box, a6 proof of interior/complement) | A7E-07 to A7E-10 for axis-aligned half-space atoms | general semialgebraic atoms D2 |
| §6 margin, single start | A7E-09 | eligible |
| §6 no uniform margin over starts, dovetail coverage | none | D15 |
| U1 integral boundary faces (`{E=E0}`, `{L^2=c}`) | A7E-04, A7E-13, A7E-14, A7E-15 | eligible for the rational toy model; the three-body identification is D17 |
| U2 boundary not given by integrals (H-bd, a7.2) | none | D9, D10 |
| U3 `tau` infinite or tangential (S2, M0) | none | D11 |
| a7.1 existence/emptiness of `Omega*` | none | D4, D5 |
| a7.3 (H1),(H2) from S1,S2 | none | D12 |
| a7.4 J2 as a theorem | none | D13 |
| chem toy theorem instances | A7E-13 to A7E-10 general forms | instances themselves D16 |

No case of `a7` is omitted. The eligible rows are the mechanical part of each case that
survives the rule; every other part is in DROPPED with its reason.

## Open gap found while extracting (G1)

Section 3 says "a common margin passes from `Omega` to `Omega*` ... by monotonicity of 'for
all y'". The one-line check that monotonicity supplies is A7E-03: `Omega*_eps` inside
`Omega*_{eps/2}`. The definition of a common margin also needs `Omega*` to be the union of the
`Omega*_eps`, and each `Omega*_eps` closed. The union of saturations is inside the saturation
of a union; equality is not a truth-table or order step, and closedness is a topology claim
about the eliminated sets. So the full transfer is not established by the stated step. It is
left open here. This is recorded rather than repaired: a repair would need a new argument,
not a weaker statement.

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| D1 | Conservation: `I(Phi(x0)) = I(x0)` for `I = E`, the vector `L`, and the centre-of-mass data | dynamical read-only join; it is only an antecedent of A7E-01 and A7E-04, never proved here |
| D2 | `Omega*` is semialgebraic and given by a "for all y" formula over `Q`; effective quantifier elimination | requires a6 and the cited Tarski-Seidenberg theorem; `A06`-class quantifier elimination |
| D3 | The exact decision of `I(x0) in Omega*` by the a6 procedure | requires a6 and its cited decision method; not a finite algebra step |
| D4 | a7.1: does the integral saturation `Omega*` of a real LEAF_B certificate have a point | open; needs J4 and the fact that the inner pair energy is not an exact integral; unproved read-only join plus an open question |
| D5 | J4: the real B certificates are sets `Omega` of the prescribed semialgebraic shape | unproved read-only join; stated as a hypothesis in the leaf, not shown |
| D6 | Validated Taylor-model integration: the enclosure contains the true flow and its width tends to 0 (J2) | cited numerical-analysis sources (Lohner, Makino-Berz, Tucker); named sorry `validated_enclosure_converges`; external analysis |
| D7 | Implicit-function-theorem continuity of `tau` and `Phi`; interval Newton bracket; uniqueness of the first transversal crossing | external analysis and a hand argument; named sorry `transversal_first_crossing_enclosure` |
| D8 | Procedure `P`: the N-loop, certified sign change of `g`, rational-rounding replay, dovetailing by code length and running time, halting theorem | computability and algorithm claim resting on D6 and D7; no finite algebra step |
| D9 | H-bd / a7.2: `Phi(x0)` on a boundary of `Omega` not given by integrals; equality for a transcendental image | open; external analysis; a1 to a4 do not apply; named sorry `boundary_equality_for_transcendental_images` |
| D10 | Non-semialgebraicity of the pullback `Phi^{-1}(Omega)`; boundary a level set of an analytic Poincare return coordinate | unproved hand argument; external analysis |
| D11 | `tau(x0)` infinite, or a tangential first crossing (U3) | S2 and M0 territory, open; not node A |
| D12 | a7.3: (H1) and (H2) follow from the S1 and S2 hypotheses | open; external analysis |
| D13 | a7.4: J2 proved for the three-body vector field with the rational rounding rules of the checker | open; cited numerical analysis |
| D14 | "the Kepler equation and arctan are not needed"; "no regularisation is needed on the finite interval" | design and ODE argument; not an implication and not finite algebra |
| D15 | "dovetailing covers every start with `delta(x0) > 0`"; "no uniform margin is needed" | computability and coverage claim over infinitely many starts; external |
| D16 | The chem toy instances: `L^2 < 2` at `(1,0,0,1)`; `E < 0` at `(1,0,0,1)` and at `(2,0,0,1/2)`; `3/5 > 1/2`; `1/2` not `> 1/2` | illustrative instances; the general algebra is A7E-12 to A7E-15; an instance decides no case of the claim |
| D17 | "the planar-Kepler toy stands for the exact conserved quantities `E` and `L` of the three-body flow" | read-only join (chem header J4); the toy is not the three-body flow |
| D18 | "`Omega*` contains only certificates that depend on the section point through `E` and `L`"; "expected empty or far smaller" | meta-statement resting on D4 and D5; not an implication |
| D19 | `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral composition, and any integral or trigonometric atom | explicitly ineligible by the round rule; `a7` has no integral or trigonometric atom, so no route may import them |
| D20 | Cited sources: Lohner; Makino-Berz; Tucker; Tarski-Seidenberg and Collins; the Poincare return coordinate; a6 | cited mathematical sources, not read or not derived here |
| D21 | Any float, `Decimal`, grid, seeded-random or CSV computation | numerical evidence; decides nothing |
| D22 | The full passage of a common margin from `Omega` to `Omega*` (G1) | not obtained from the stated monotonicity step; needs a union identity and closedness that the leaf does not show |

## Boundary

This ledger is a mechanical decomposition, not a proof of `a7`. It does not decide any
rational start, does not prove `Omega*` nonempty, does not prove the enclosure procedure
halts, and does not close `a7`, `A` or `B`. Every eligible row is one exact implication; every
piece that needs `A06`, `A15`, wave-integral composition, a cited source, a read-only join,
external analysis or numerical evidence is named in DROPPED. The open gap G1 in section 3 is
recorded, not hidden. `--sorries` on `general_theorem.totum.py` is unchanged: the sole parent
sorry remains `what_is_left_is_open`.
