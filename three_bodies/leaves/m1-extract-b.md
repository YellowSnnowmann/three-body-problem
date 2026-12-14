# m1-extract-b: mechanical micro-ledger for node B under Q

This is an extraction, not a proof and not a closure. It breaks the exact remaining
claim of node **B (Safe and bounded)** under parent **Q** into one-step elementary
obligations, records which of them current chemlean-style reasoning can check, and
names every excluded piece with the reason it is ineligible. **B stays OPEN.** No node
or leaf is closed here, no `sorry` is discharged, and no proof program is written.
This file is new; no other file is edited.

## Read basis

- [`LEAF_B.md`](../../LEAF_B.md): the tree, the B-to-encounter section, and the H subtree.
- [`r2-g4-ledger-K3-margin-from-diameter-bound.md`](r2-g4-ledger-K3-margin-from-diameter-bound.md):
  the directly linked dependency ledger. Read in full. It supplies (F1) to (F5), (K), the
  turn-margin arithmetic, the constant `104/441`, and the two directions of the
  diameter/margin equivalence.
- [`b4-m1-margin-a2-margin-iff-bounded-diameter.md`](b4-m1-margin-a2-margin-iff-bounded-diameter.md)
  and its program: read to confirm that the same arithmetic rows are already expressible as
  `unknown` + `given` + `show` (and were checked there, conditional on their givens).
- `CONTINUE.md`, `B-NONH-AUDIT.md` sections 2, 3, 4, 5, 6, 7: read for the case inventory.

Sources not read are marked in the dropped section. Nothing here rests on a paper.

## The exact remaining claim

Fix the exact rational data of `what_is_left_is_open`: three positive rational masses
`m_1, m_2, m_3`, rational positions and velocities, `G = 1`, and a rational hit distance
`d > 0`. Let `E` be the total energy. On the branch Q leaves to B, `E < 0`.

Write:

- `M = m_1 + m_2 + m_3`, `P = m_1 m_2 + m_1 m_3 + m_2 m_3`, `e = -E > 0`.
- For a far body `k` and nearest pair `{i,j}`: `B_k = m_k (M - m_k)`,
  `B_min = min_k B_k`, `B_max = max_k B_k`, `kappa = m_i + m_j`, `a_hi = m_i m_j / e`.
- `R = |Y|`, the far-body distance to the pair centre; `r` the nearest pair gap;
  `S1 = 8P/e`.
- `u = E_pair - E` at a far turn (the energy gap of `LEAF_B.md`).
- A *trip* is a maximal interval with `R > S1`; its *turn* is a maximum of `R` there,
  with `R' = 0`, `R'' <= 0`; a *launch* is an outward crossing `R = S1`.
- `diam = sup_t` of the largest pairwise distance; `safe` means every pair gap is `>= d`
  at every time.

Assume the child cases of the B table:

- **(A)** the initial state meets the certificate, in particular `R(0) <= S1` and every
  gap at `t = 0` is `>= d`.
- **(S)** every pair gap is `>= d` at every time.
- **(R)** every trip beyond `S1` ends in a turn: no final outward leg.
- **(M)** there is `u_* > 0` with `u_n >= u_*` at every far turn beyond `S1`.

> **Claim B.** Under (A), (S), (R), (M), the motion is safe and bounded, with
> `sup_t diam <= S' + P/e` and `S' = max(S1, R(0), P/e + B_max/u_*) < infinity`.

The load-bearing content is the identity **"R and M together are equivalent to bounded
diameter"**. The eligible rows below are that identity's scalar arithmetic, the launch
margin arithmetic that supports M1, and the final definitional assembly. Everything
dynamical, analytic, numerical or sourced is dropped.

## Conventions for the ledger

Every row is one elementary implication with exact scalar/geometric antecedents.
The geometric antecedents written `(F1)` to `(F5)` and `(K)` are themselves hand joins of
the dependency ledger, not proved here; they appear only as explicit hypotheses of a
self-contained order step, and the joins themselves are listed as dropped. "One step"
means one substitution, one order comparison, one addition of inequalities, one division
by a positive quantity, or one product of nonnegative factors. chemlean route is
`unknown(..., above=0)` with `with given(...): return show(...)` unless marked.

## Eligible ledger

### Group P: positivity and the named quantities

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| B-01 | `m_1, m_2, m_3 > 0`, `M = m_1 + m_2 + m_3` | `M - m_k > 0` for each `k` | substitute: `M - m_k` is the sum of the other two positive masses |
| B-02 | `m_k > 0`, `M - m_k > 0` | `B_k = m_k (M - m_k) > 0` | product of two positives |
| B-03 | `B_k > 0` for `k = 1,2,3` | `B_min > 0` and `B_max > 0` | minimum and maximum of three positives |
| B-04 | `E < 0`, `e = -E` | `e > 0` | negating a negative is positive |
| B-05 | `m_1, m_2, m_3 > 0`, `P = m_1m_2 + m_1m_3 + m_2m_3` | `P > 0` | sum of three positive products |
| B-06 | `m_i, m_j > 0`, `e > 0`, `kappa = m_i + m_j`, `a_hi = m_i m_j / e` | `kappa > 0`, `a_hi > 0` | sum and quotient of positives |
| B-07 | `P > 0`, `e > 0`, `S1 = 8P/e` | `S1 > 0` | positive numerator over positive denominator |
| B-08 | `104 > 0`, `441 > 0` | `104/441 > 0` and `441/104 > 0` | exact rational comparison (`assert exact(...) > exact(...)`) |

### Group M: the turn margin bounds the diameter (the sufficiency direction)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| B-09 | at a turn: `R > r`, `u (R - r) <= B_k`, `u >= u_*`, `B_k <= B_max`, `u_* > 0` | `R - r <= B_max / u_*` | `0 < u_*(R - r) <= u(R - r) <= B_k <= B_max`, then divide by `u_* > 0` |
| B-10 | `R <= r`, `u_* > 0`, `B_max >= 0` | `R - r <= B_max / u_*` | left side `<= 0` and right side `>= 0` |
| B-11 | `R - r <= B_max/u_*`, `r <= P/e`, `R, r >= 0` | `R <= P/e + B_max/u_*` | add `r <= P/e` and rearrange |
| B-12 | `R <= P/e + B_max/u_*`, `r <= P/e`, `R, r >= 0` | `R + r <= 2P/e + B_max/u_*` | add the two bounds |
| B-13 | three exclusive cases: `t = 0` and `R <= R(0)`; `R <= S1` off every trip; on a trip `R <= R_n <= P/e + B_max/u_*`; `S' = max(S1, R(0), P/e + B_max/u_*)` | `R <= S'` at every time | finite case split, then `max` dominations each case |
| B-14 | every far gap `<= R + r`, nearest gap `r <= P/e`, `R <= S'`, `S' >= 0` | every pair gap `<= S' + P/e` | triangle for the far gaps; `r <= P/e <= S' + P/e` for the nearest pair |
| B-15 | `R <= S'` at every time, `S'` as in B-13, `u_* > 0`, `B_max > 0` | `sup_t diam <= S' + P/e < infinity` | `diam` is the sup of the three gaps, each bounded by B-14 |

### Group C: a bounded diameter gives the turn margin (the converse direction)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| B-16 | `R >= S1`, `S1 = 8P/e`, `r <= P/e` | `R >= 8r` | substitute `8r <= 8P/e = S1 <= R` |
| B-17 | `R >= 8r` | `R - r >= 7R/8` | `r <= R/8`, so `R - r >= R - R/8` |
| B-18 | `R >= 8r` | `R + r <= 9R/8` | `r <= R/8`, so `R + r <= R + R/8` |
| B-19 | `d_i <= R + r`, `d_j <= R + r`, `R + r <= 9R/8`, `d_i, d_j, R > 0`, `Ppot = m_k(m_i/d_i + m_j/d_j)` | `Ppot >= 8 B_k/(9R)` | `1/d_i, 1/d_j >= 8/(9R)`; weighted sum; `B_k = m_k(m_i+m_j)` |
| B-20 | `Tkin = (f/2)|Y'|^2 <= B_k R / (2(R-r)^2)`, `R - r >= 7R/8`, `R, B_k >= 0` | `Tkin <= 32 B_k/(49R)` | `R/(2(R-r)^2) <= R/(2(7R/8)^2) = 32/(49R)` |
| B-21 | `u = Ppot - Tkin`, `Ppot >= 8B_k/(9R)`, `Tkin <= 32B_k/(49R)` | `u >= (8/9 - 32/49) B_k/R = 104B_k/(441R)` | subtract the kinetic upper bound; `8/9 - 32/49 = 104/441` |
| B-22 | `u >= 104B_k/(441R)`, `B_k >= B_min > 0`, `R > 0` | `u >= 104B_min/(441R)` | multiply the positive factor `104/(441R)` into the order |
| B-23 | `u >= 104B_min/(441R)`, `R <= D`, `R, D, B_min > 0` | `u >= 104B_min/(441D)` | `1/R >= 1/D` and multiply |
| B-24 | `u_* = 104B_min/(441D)`, `B_min > 0`, `D > 0` | `u_* > 0` | quotient of positives |
| B-25 | `u_* = 104B_min/(441D)`, `u_* > 0`, `B_min > 0`, `B_max > 0` | `D = 104B_min/(441u_*)` and `B_max/u_* > 0` | multiply the given equality by `D/u_*`; quotient of positives |

### Group L: M1 launch-margin arithmetic (supports the M1 case; all analytic inputs dropped)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| B-26 | `q = a(1-ecc)`, `Q = a(1+ecc)` | `kappa(q-d)(Q-d)/a = kappa a(1-ecc^2) - 2kappa d + kappa d^2/a` | substitute and expand (`show` of a polynomial identity) |
| B-27 | `min r >= d + delta`, `min r <= q0 + eps0`, `eps0 <= delta/2`, `delta > 0` | `q0 >= d + delta/2` | `q0 >= min r - eps0 >= d + delta - delta/2` |
| B-28 | `q0 >= d + delta/2`, `Q0 = 2a0 - q0`, `a0 >= q0`, `a0 <= a_hi`, `q0 <= Q0`, `a0, a_hi, delta > 0` | `kappa(q0-d)(Q0-d)/a0 >= kappa(delta/2)^2/a_hi` | `Q0 - d >= q0 - d >= delta/2`; replace `a0` by the larger `a_hi` in the denominator |
| B-29 | `J <= 2kappa(q-d)`, `J >= 3j_*/4`, `j_* > 0`, `kappa > 0` | `q - d >= 3j_*/(8kappa)` | `3j_*/4 <= 2kappa(q-d)` and divide by `2kappa` |
| B-30 | `q - d >= 3j_*/(8kappa)`, `r >= q`, `j_* > 0`, `kappa > 0`, `d >= 0` | `r >= d + j_*/(4kappa)` | `q >= d + 3j_*/(8kappa) >= d + j_*/(4kappa)` and `r >= q` |

### Group A: definitional assembly of the claim's two words

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| B-31 | every pair gap is `>= d` at every time | `safe` | unfold the definition of `safe` |
| B-32 | `safe`; `sup_t diam <= S' + P/e` with `S'` a real number | `safe and bounded` | conjunction introduction; unfold `bounded` |

## Coverage of every case of B's claim

| Case of B | Where it enters the ledger | Status of that case |
|---|---|---|
| (A) initial certificate | not consumed by any eligible row; `R(0) <= S'` holds by the `max` alone | **dropped**: membership decision and invariant-set existence, D-01 |
| (S) distance floor; S1 | `safe` is taken as the hypothesis of B-31 only | **dropped**: excursion floor, D-02 |
| (S) distance floor; S2 | same | **dropped**: compact tail and transfers, D-03 |
| (R) no last outward leg | B-13 uses "every trip turns" as an explicit hypothesis | **dropped**: proof of R, D-04 |
| (M) M0 no further excursion | none | **dropped**: confinement, D-05 |
| (M) M1 same inner pair | B-09 to B-30 give the turn-margin and launch-margin arithmetic | **partly eligible**; the polar band core and the outside-band/equal-mass case are **dropped**, D-06, D-07 |
| (M) M2 pair change | none; also the pair-switch maximum is excluded from the turn convention | **dropped**, D-08 |
| the assembly | B-13 to B-15, B-31, B-32 | **eligible**, conditional on (S), (R), (M) and the scalar joins |
| the converse "diameter gives margin" | B-16 to B-25 | **eligible**, conditional on (F2) to (F5) and (K) |
| negative-energy branch bookkeeping (`E < 0`, `e = -E`) | B-04 to B-07 | **eligible** |
| safety itself | never derived; only used | **dropped**: this ledger proves boundedness, not the floor |

## Dropped pieces and why each is ineligible

- **D-01. (A) admission: membership in the certificate family.** Deciding membership of
  the actual rational start needs the effective semialgebraic quantifier elimination
  (Tarski-Seidenberg, a cited mathematical source) or an explicit invariant set that is
  not proved to exist. The B table itself says A "does not prove a suitable set exists".
  Ineligible: cited source and external analysis. Nothing in the ledger decides A.
- **D-02. (S1) inner passages during an excursion.** Needs the one-excursion drift
  `|Delta s| <= C_s S^{-3/2}` uniform in the launch radius, plus the grazing band; the
  endpoint spin does not suffice. Ineligible: external analysis (named `sorry`
  `DR_uniform_in_B`). Note 89, cited for the opposite-direction test, is a source, and
  its eccentricity bound is recorded as failing at apoapsis starts; nothing rests on it.
- **D-03. (S2) compact encounters and transfers.** Needs an all-time spin floor on the
  infinite compact tail (`NB(d,S1)`, `Q_II`, case II of `m2-frozen-reduces-to-M1`) and a
  carry through an infinite compact tail. Ineligible: open external analysis. This is also
  the strict-floor `(i-c)` obligation, which B never derives.
- **D-04. (R) exclude a last outward leg.** Needs Note 180's one-leg control, whose extra
  height and eccentricity hypotheses are missing at later crossings, and a departure
  approximant. Ineligible: cited source (note 180) and external analysis; note 108 for the
  tail is likewise a source. The ledger only uses "every trip turns" as a hypothesis.
- **D-05. (M0) no more distant excursions.** Needs confinement for all later times plus
  S2; silence of an event search is explicitly not a proof. Ineligible: external analysis.
- **D-06. (M1) the polar H subtree: H1 to H5, H21 to H24, H31 to H33, H41 to H44.** Needs
  removal of the inner phase to arbitrary order and averaged torques (H21 to H23),
  expanding/contracting directions (H24, a Floquet/spectral argument), asymptotic matching
  on two and three time scales (H3), and Herman's invariant-circle theorem (H4), which is
  one `sorry` resting on a cited source. Ineligible: external analysis, cited sources
  (notes 183, 184), wave-integral composition, and A15 (the symbolic-angle/trig rule).
  The physical torque coefficient `C` is also recorded as failing at order `p^4`; `C_new`
  is not proved here.
- **D-07. (M1) outside the polar band and for equal inner masses.** Needs the GMPS uniform
  control and symbol-size estimates (CORE-c2-M1); the source closure is sound but not
  strict, with J-source, J-ODE and J-coordinates as hand or source joins, and equal inner
  masses are excluded. Ineligible: cited mathematical source and external analysis.
- **D-08. (M2) changes of the inner pair.** Needs the handover gate of Note 107, which
  allows further transitions, and an orbit-level carry of the margin across every change
  (`Q_II`). The turn convention also excludes a maximum of `R` at a pair switch. Ineligible:
  cited source and external analysis.
- **D-09. H6, H7, H71 to H77 and the apsidal reflection.** Hand proposals needing
  polynomial height bounds, nonvanishing scaled speeds, tilt and projection bounds, common
  time charts and pole comparisons; two claims are recorded as refuted. Ineligible:
  external analysis and cited sources (notes 185, 186, 187). No row uses them.
- **D-10. `DR_uniform_in_B`.** A named `sorry`: one-excursion element drift with exponent
  `3/2`, uniform in the turn radius and the number of inner revolutions. Ineligible:
  external analysis.
- **D-11. `one_period_osculating_proximity`.** A named `sorry`: `min r <= q0 + eta` and
  `q(t) >= q0 - eps` with `eta, eps = O(S^{-3/2})`. Ineligible: external analysis. The
  rows B-27 and B-28 take only its scalar consequences as explicit hypotheses.
- **D-12. Kepler ellipse attains its pericentre within one period.** A hand join resting
  on textbook periodicity and attainment. Ineligible: cited mathematical source and an
  unproved read-only join.
- **D-13. The geometric joins (F1) to (F5) and (K).** The Jacobi split (F1), the distance
  bounds `R - r <= d_i, d_j <= R + r` (F2), `r <= P/e` (F3), `R <= diam` (F4),
  `u <= B_k/(R - r)` (F5), and the radial-turn inequality
  `(f/2)|Y'|^2 <= B_k R/(2(R-r)^2)` (K) are hand or vector proofs not checked by a
  program. Ineligible as facts: unproved read-only joins. They appear in the eligible
  rows only as explicit scalar antecedents of one-step implications, which is allowed;
  the joins themselves are not claimed.
- **D-14. "R is largest on a trip at its turn".** Quoted from `the_end_state.chem.py`, not
  re-derived. Ineligible: unproved read-only join. B-13 takes it as the hypothesis
  "on a trip `R <= R_n`".
- **D-15. The smooth-turn convention.** `R' = 0`, `R'' <= 0` at a turn, and the exclusion
  of a pair-switch maximum, are conventions/joins, not proved. The excluded switch case is
  M2 (D-08). Ineligible: unproved read-only join.
- **D-16. The `0.498` tightness evidence.** 200000 random draws are float evidence for
  the constant only; the proved constant is `104/441 = 0.2358...`. Ineligible: numerical
  evidence. B-08, B-21 and B-22 use only exact fractions.
- **D-17. MOD, the computable diameter bound.** Needs an exact forward-invariant
  semialgebraic or periodic set and Tarski-Seidenberg, and its model-C counterargument
  cites halting undecidability. Ineligible: cited source and external analysis. Not needed
  for the equivalence, which is about real numbers, and not claimed here.
- **D-18. The A06 definite-integral/FTC2 draft and the A15 wave-placement draft.** Both
  are unapproved chemlean drafts, with no pull request, no leaf dependency, and a recorded
  placement-contract gap in A15. Ineligible by rule: A06 and A15. No row uses an integral
  or a symbolic angle.
- **D-19. K7 wave-integral composition and the correlation constant.** The integral table,
  by-parts, substitution, Duhamel and the `t_m <= 6.5275` correlation need an integral term
  former and a wave-composition certificate. Ineligible: wave-integral composition (and
  A06). The arithmetic itself is checked elsewhere but is not a step of B.
- **D-20. Numerical order tests, finite integration, and the example identities.** Finite
  runs, H's numerical order tests, and the "example in section 7" are evidence only.
  Ineligible: numerical evidence.
- **D-21. The safe-prefix definition and the H interface.** "H supplies `D_max`" is a
  read-only join from H's band to the diameter input of B-23, and H is not proved; outside
  the band the bound is a separate open obligation. Ineligible: unproved read-only join.
- **D-22. Notes 16, 41, 143, 182 and the H threshold constants.** Cited sources for the
  radial graph, matched limits, infinite matches and small-spin transitions, and the
  ineffective thresholds. Ineligible: cited source and external analysis.

## What this ledger does and does not do

- It isolates the **only** mechanical part of B: the scalar order algebra of
  "turn margin `<->` bounded diameter", the launch-margin arithmetic, and the
  definitional assembly, conditional on (S), (R), (M) and the explicit scalar joins.
- It does **not** prove B, S, R or M. It does not derive safety at all; (S) is used as a
  hypothesis. It does not prove the joins (F1) to (F5), (K), the turn convention, or the
  Kepler attainment. It proves no dynamical fact.
- It writes no proof program and edits no existing file. Every `sorry`, open reduction and
  hand join of the source leaves remains open.
- **No strict closure is claimed.** The eligible rows are one-step implications whose
  antecedents include the dropped joins and the dropped child conclusions; the tree node
  B remains **OPEN**.
