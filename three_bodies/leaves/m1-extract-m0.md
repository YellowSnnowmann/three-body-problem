# m1-extract-m0: mechanical micro-ledger for child M0 under parent M

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child `M0`
of parent `M` in [`LEAF_B.md`](../LEAF_B.md). It is read-only: this file is new, no existing
leaf, program or ledger is edited, and no proof program is written. It extracts only elementary
obligations that current totum could check as exact algebra, order, substitution or finite
counting. Nothing here closes `M0`, `M`, `M1`, `M2`, `B`, `H` or `D`, and no row is a
self-declared strict closure.

## Read basis

- [`LEAF_B.md`](../LEAF_B.md): the tree, row `M0`, and the B-to-encounter paragraph. Row M0
  (read): **"No subsequent passage beyond S1. Prove confinement for all later times and still
  prove S2. Silence from an event search does not prove this case."**
- [`m1-extract-m.md`](m1-extract-m.md): the directly linked parent extraction. Read in full.
  Its rows M-01 to M-12 and M0-01 to M0-04 are the coarse version; this file splits them finer.
- [`m1-extract-b.md`](m1-extract-b.md): the directly linked B extraction; used for notation and
  the B-to-encounter reading. Read only for that.
- [`r2-g4-ledger-K3-margin-from-diameter-bound.md`](r2-g4-ledger-K3-margin-from-diameter-bound.md):
  the directly linked dependency ledger (F1 to F5, K, and the two directions). Read in full; only
  its geometric statements appear here, as explicit antecedents, never as proved facts.
- The five M0 children: [`m0-confinement-bound.md`](m0-confinement-bound.md),
  [`m0-pair-floor-from-spin.md`](m0-pair-floor-from-spin.md),
  [`m0-dichotomy-last-trip.md`](m0-dichotomy-last-trip.md),
  [`m0-recurrence-excludes-nothing.md`](m0-recurrence-excludes-nothing.md),
  [`m0-tail-spin-floor.md`](m0-tail-spin-floor.md). Read in full to fix the case split and the
  blockers. Their programs were read at the statement level, not re-run.

Sources not read are marked in DROPPED. Nothing here rests on a paper.

## The exact remaining claim of M0

`G = 1`, masses `m_1,m_2,m_3 > 0`, `E < 0`, `e = -E > 0`, hit distance `d > 0`,
`P = m_1m_2 + m_1m_3 + m_2m_3`. Fix `S1 > 0`. For a far body `k` and its nearest pair `{i,j}`
put `B_k = m_k(m_i+m_j)`, `B = min_k B_k`, `R` the far-body distance to the pair centre,
`r` the nearest gap, and `diam` the largest of the three pairwise distances.

> **M0 case hypothesis (H0).** There is `t0` such that, for the nearest pair at each time,
> `R(t) <= S1` for all `t >= t0` (no passage beyond `S1` after `t0`).
>
> **M0, conclusion 1 (confinement).** For every `a > P/e`: `diam(t) < S1 + a` for all `t >= t0`.
>
> **M0, conclusion 2 (S2 on the tail).** All three gaps are `>= d` for all `t >= t0`
> (the infinite compact tail, since there is no next launch).
>
> **M0, conclusion 3 (the turn margin of M).** If the turns occur at only finitely many times,
> at radii `R_1,...,R_N` with pair factors `B_n`, then `u_* = B/(4S)`, `S = max_n R_n`, satisfies
> `u_* > 0` and `u_n = E_pair(n) - E >= u_*` at every turn.

Conclusion 1 is the scalar content. Conclusion 2 is open: only the arithmetic from a spin lower
bound is eligible. Conclusion 3 needs one read join, `at_a_turn_the_pair_keeps_back`, which is
DROPPED; only the max/min and division algebra is eligible. The case hypothesis H0 is the M0
assumption and is not derived here; its derivation (the last-trip dichotomy) is DROPPED.

## Eligibility rule used

A piece is eligible only if it is one self-contained implication whose antecedents are explicit
scalar or geometric hypotheses and whose single step is finite algebra, order, substitution,
quotient/remainder or finite counting. It must not need `A06`, `A15`, wave-integral composition,
a cited mathematical source, an unproved read-only join, external analysis, or numerical
evidence. An explicit hypothesis is never the desired conclusion. A join's conclusion may appear
only as an antecedent of a one-step implication, and the join itself is listed in DROPPED.
Weakening a conclusion or widening a bound is not done.

Conventions. `c` is the pair centre, on the segment `x_i x_j`; `d_a = |x_a - c|` for `a = i,j`;
`d_ab = |x_a - x_b|`; `R = |x_k - c|`. `a` is a chosen scalar with `a > P/e` (for instance
`a = 2P/e`). `u_*` is the turn margin, distinct from `|u|^2` in Group F, written `w = |u|^2`
there, and from `s = q x u`. `S = max_{1<=n<=N} R_n`. Every row is one step: `show` means
`unknown(...)` with `given(...): return show(...)`.

## Eligible ledger

### Group P: positivity of the named quantities

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M0-P1 | `m_1,m_2,m_3 > 0`, `P = m_1m_2+m_1m_3+m_2m_3` | `P > 0` | three positive products, then their sum |
| M0-P2 | `E < 0`, `e = -E` | `e > 0` | negating a negative is positive |
| M0-P3 | `P > 0`, `e > 0` | `P/e > 0` | quotient of positives |
| M0-P4 | `a > P/e`, `P/e > 0` | `a > 0` | `0 < P/e < a` |
| M0-P5 | `S1 > 0`, `a > 0` | `S1 + a > 0` | sum of positives |
| M0-P6 | `m_a > 0`, `m_b > 0` | `m_a m_b > 0` | product of positives |

### Group E: the smallest gap lies below `a` (energy bound)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M0-E1 | `r_ab >= g > 0` | `1/r_ab <= 1/g` | reciprocal reverses on positives |
| M0-E2 | `p_ab = m_a m_b > 0`, `1/r_ab <= 1/g` | `p_ab/r_ab <= p_ab/g` | multiply by the positive `p_ab` |
| M0-E3 | `U = p_12/r_12+p_13/r_13+p_23/r_23`, `p_ab/r_ab <= p_ab/g` for all pairs, `P = p_12+p_13+p_23` | `U <= P/g` | add the three term bounds and collect `P` |
| M0-E4 | `E = T - U`, `T >= 0`, `E = -e` | `U >= e` | substitute `U = T + e` and drop `T >= 0` upward |
| M0-E5 | `e <= U`, `U <= P/g` | `e <= P/g` | transitivity of `<=` |
| M0-E6 | `e <= P/g`, `g > 0` | `g e <= P` | multiply by `g > 0` |
| M0-E7 | `g e <= P`, `a e > P`, `e > 0` | `g < a` | `g e <= P < a e`, divide by `e > 0` |
| M0-E8 | `e <= P/g`, `e > 0`, `g > 0` | `g <= P/e` | multiply by `g` and divide by `e` (sharp form) |

### Group D: the tail diameter from `R <= S1`

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M0-D1 | `d_ik <= d_i + d_k`, `d_i <= g`, `d_k = R`, `R <= S1` | `d_ik <= S1 + g` | chain the two inequalities |
| M0-D2 | `d_jk <= d_j + d_k`, `d_j <= g`, `d_k = R`, `R <= S1` | `d_jk <= S1 + g` | chain the two inequalities |
| M0-D3 | `d_ik <= S1 + g`, `g < a`, `S1 > 0`, `a > 0` | `d_ik < S1 + a` | `g < a` gives `S1+g < S1+a` |
| M0-D4 | `d_jk <= S1 + g`, `g < a`, `S1 > 0`, `a > 0` | `d_jk < S1 + a` | `g < a` gives `S1+g < S1+a` |
| M0-D5 | `d_ij = g`, `g < a`, `S1 > 0`, `a > 0` | `d_ij < S1 + a` | `g < a < S1 + a` |
| M0-D6 | `d_ij < S1+a`, `d_ik < S1+a`, `d_jk < S1+a`, `diam = max(d_ij,d_ik,d_jk)` | `diam < S1 + a` | the max of three numbers below a bound is below it |
| M0-D7 | `diam(t) <= S1+a` for all `t >= t0` | `sup_{t>=t0} diam(t) <= S1+a` | an upper bound bounds the supremum |

### Group T: a common margin on finitely many turns

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M0-T1 | `B_1,B_2,B_3 > 0`, `B = min(B_1,B_2,B_3)` | `B > 0` | minimum of three positives |
| M0-T2 | `N >= 1` finite, `S = max_{1<=n<=N} R_n` | `R_n <= S` for each `n` | finite maximum dominates each entry |
| M0-T3 | `N >= 1` finite, `S = max_{1<=n<=N} R_n`, `R_n > 0` for each `n` | `S > 0` | a finite maximum of positives is positive |
| M0-T4 | `B_n >= B > 0`, `R_n <= S`, `R_n > 0`, `S > 0` | `B_n/(4R_n) >= B/(4S)` | `1/R_n >= 1/S`, multiply by positives |
| M0-T5 | `E_pair(n) >= E + B_n/(4R_n)`, `B_n/(4R_n) >= B/(4S)` | `E_pair(n) >= E + B/(4S)` | transitivity |
| M0-T6 | `E_pair(n) - E >= B/(4S)`, `B > 0`, `S > 0` | `u_n := E_pair(n)-E > 0` | quotient of positives |

### Group C: case bookkeeping for the no-more-excursions reading

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M0-C1 | each non-opening trip contains at least one turn; each trip contains at most one turn; at most one opening trip; `N` turns | number of trips `<= N+1` | inject non-opening trips into turns, add the one opening trip |
| M0-C2 | every trip has right end `<= T0`; `R(t) <= S1` at every `t` in no trip; `t >= T0` | `R(t) <= S1` | `t >= T0` is past every trip, so `t` is in no trip |
| M0-C3 | `diam(t) <= D0` on `[0,T0]`; `diam(t) <= S1+a` for `t >= T0` | `sup_{t>=0} diam(t) <= max(D0, S1+a)` | finite two-piece split, the maximum dominates each piece |

### Group F: S2 floor arithmetic from a spin lower bound

`q` is the pair separation, `u` its velocity, `w = |u|^2`, `r = |q|`, `s = q x u`,
`kappa = m_i + m_j > 0`, `eps = w/2 - kappa/r` the pair two-body energy. The Lagrange identity
`s^2 <= r^2 w` is a DROPPED join and appears only as an antecedent.

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M0-F1 | `eps = w/2 - kappa/r`, `eps <= 0`, `r > 0` | `w r <= 2 kappa` | multiply `eps <= 0` by `2r > 0` |
| M0-F2 | `s^2 <= r^2 w`, `w r <= 2 kappa`, `r > 0` | `s^2 <= 2 kappa r` | `s^2 <= r(w r) <= r(2kappa)` |
| M0-F3 | `s^2 <= 2 kappa r`, `kappa > 0` | `r >= s^2/(2 kappa)` | divide by `2kappa > 0` |
| M0-F4 | `eps < 0`, `r > 0` | `w r < 2 kappa` | strict multiply by `2r > 0` |
| M0-F5 | `s^2 <= r^2 w`, `w r < 2 kappa`, `r > 0` | `s^2 < 2 kappa r` | strict chain |
| M0-F6 | `s^2 < 2 kappa r`, `kappa > 0` | `r > s^2/(2 kappa)` | divide by `2kappa > 0` |
| M0-F7 | `abs(s) >= sigma > 0` | `s^2 >= sigma^2` | `(s-sigma)(s+sigma) >= 0` |
| M0-F8 | `r >= s^2/(2 kappa)`, `s^2 >= sigma^2`, `kappa > 0` | `r >= sigma^2/(2 kappa)` | divide `s^2 >= sigma^2` by `2kappa > 0` |
| M0-F9 | `sigma > 0`, `kappa > 0` | `sigma^2/(2 kappa) > 0` | quotient of positives |
| M0-F10 | `d < sigma^2/(2 kappa)`, `r >= sigma^2/(2 kappa)` | `r > d` | `r >= sigma^2/(2kappa) > d` |

## Coverage of every case of M0

| Case of M0 | Eligible rows | What is still dropped |
|---|---|---|
| H0 assumed: `R(t) <= S1` for `t >= t0` | none; H0 is the case hypothesis | derivation of H0 (D-M0-01, D-M0-03, D-M0-04) |
| Conclusion 1: tail diameter bound | M0-P1..P6, M0-E1..E8, M0-D1..D7 | the segment, triangle, diameter-definition and energy-split joins (D-M0-02) |
| All-time diameter (dichotomy route) | M0-C1..C3, M0-D7 | trip concavity, Rolle, analyticity, the finite initial-segment bound (D-M0-05, D-M0-07) |
| Conclusion 2: S2 tail floor | M0-F1..F10 (arithmetic only) | the all-time spin floor and `eps <= 0` on every encounter (D-M0-06, D-M0-08), the transfer map (D-M0-09) |
| Conclusion 3: common margin on finitely many turns | M0-P1, M0-T1..T6 | `at_a_turn_the_pair_keeps_back` and finiteness of the turn times (D-M0-10, D-M0-11) |
| Case (i) infinitely many turns, case (ii) a final unbounded trip | none | both are outside M0: (i) is M1/M2, (ii) is P (D-M0-05) |
| Compactness and forward-invariance of `X0` | none | closed-and-bounded gives compact; the invariant set is open (D-M0-01, D-M0-07) |

No case of M0's claim is omitted: each has either an eligible mechanical part or a DROPPED
entry, and several have both.

## DROPPED (ineligible), with the exact reason

- **D-M0-01. The case hypothesis itself and a forward-invariant tail set.** "There is `t0` with
  `R <= S1` for all `t >= t0`", and the m0-dichotomy item 1 request for a forward-invariant `Y`
  inside `X0` containing the state at `T0`, with NOHIT on `Y`. Open; an invariant set or an
  all-time confinement argument. Ineligible: external analysis.
- **D-M0-02. The geometric and energy joins.** `c` on the segment gives `d_i, d_j <= g`; the
  triangle inequality `d_ik <= d_i + d_k`; `diam = max(d_ij,d_ik,d_jk)`;
  `E = T - U`, `T >= 0`; and the diameter-from-turn reading. Hand or vector proofs, not checked
  by a program. Ineligible as facts: unproved read-only joins. They appear only as explicit
  antecedents of the eligible rows.
- **D-M0-03. The trip facts beyond `S1`.** `R'' < 0` (J1), `R` continuous across `S1` and the
  nearest pair unique (J2), Rolle and the mean value theorem (J3), the turn count (J4),
  `a_far_body_that_has_turned_back_comes_below_S1` (J6), and `S1` fixed by the start (J7).
  Ineligible: unproved read-only joins and cited textbook analysis.
- **D-M0-04. The last-trip dichotomy and its analyticity remark.** "Infinite turns cannot
  accumulate" is analyticity of a collision-free motion; the sorting of orbits into (i)/(ii)/(iii)
  is a dynamical claim. Ineligible: unproved read-only join and external analysis. Only the
  counting rows M0-C1..C3 are eligible, with the per-trip facts as explicit antecedents.
- **D-M0-05. Recurrence and the virial as tools.** Poincare recurrence on a finite-measure
  invariant set (a cited theorem, and the energy level is not compact), the Lagrange-Jacobi
  identity `I'' = 4E + 2U` and every upper bound on `I`, the Euler confined starts, and the open
  instability claim. Ineligible: cited theorem and external analysis. No eligible row uses them.
- **D-M0-06. The all-time pair spin floor on the tail.** `abs(s) >= sigma_0 > 0` and `eps <= 0`
  at every near-encounter on `[t0,infinity)`, for an explicit rational `sigma_0`. Named sorry
  `the_open_core`; the tide only controls `s` over a stretch when `abs(s)` is already large, and
  summability over an infinite tail is not proved. Ineligible: external analysis, open.
- **D-M0-07. `m0-tail-spin-floor` Theorems A, B, B', E, Lemma S and the measure theory.**
  Liouville invariance, Painleve's collision continuation, regularisation continuity, compactness,
  null sets, and the moment-of-inertia floor `I >= iota`. Ineligible: cited sources (Liouville,
  Painleve, Sundman, Bruns) and external analysis. The row `M0-C3` uses only a supplied `D0`.
- **D-M0-08. The tide step and the spin-from-tide integral.** `abs(s') <= 16 a^2/R^3` from note 41
  sections 1 and 2, and `abs(s(t)) >= abs(s0) - M T` from an integral of `s'`. Ineligible: cited
  source (note 41) and `A06` (the integral). Only the algebraic floor from a supplied `sigma` is
  eligible (Group F).
- **D-M0-09. S2 compact encounters and transfers.** The carry through an infinite compact tail
  and any transfer through a new Jacobi change map (`s2-jacobi-change-map` etc.). Ineligible:
  external analysis and open reduction.
- **D-M0-10. The turn-margin join.** `at_a_turn_the_pair_keeps_back`:
  `E_pair(n) >= E + B_n/(4R_n)` at a turn, read from `what_staying_rests_on.totum.py`. Ineligible:
  unproved read-only join. It appears only as the antecedent of M0-T5.
- **D-M0-11. Finiteness of the turn times and the maximum `S`.** "The turns are `N` many" needs
  the dichotomy (D-M0-04) or analyticity; the max is taken only conditionally in M0-T2/M0-T3.
  Ineligible: external analysis.
- **D-M0-12. The `X0` compactness and the match to `J`.** `X0 = {gaps >= d, diam < S1+a}` is
  closed and bounded hence compact, and its correspondence to `J` of `the_end_state.totum.py` is
  read. Ineligible: topology and an unproved read-only join.
- **D-M0-13. The choice and construction of `S1`.** `S1 = max(8 rho, 2C/K)` from
  `fact_what_is_left.totum.py`, and whether `rho`, `C` are fixed in advance or depend on the later
  history. Ineligible: unproved read-only join. The ledger treats `S1 > 0` as a fixed given.
- **D-M0-14. The finite initial segment `[0,t0]`.** Continuity on a compact interval gives a
  bounded diameter `D0`. Ineligible: external analysis (compactness and continuity). It appears
  only as the antecedent of M0-C3.
- **D-M0-15. Numerical and float evidence.** The 37 random planar starts, the 200 exact
  Lagrange-Jacobi samples, the grid and float runs, and every `Decimal` or seeded-random
  computation. Ineligible: numerical evidence only; decides nothing.
- **D-M0-16. Cited sources.** Note 41 (matched limits), note 89 (binary clock), note 7, note 107,
  notes 183 to 187, Sundman, Bruns, Liouville, Painleve, Goldstein, Whittaker, and Chazy and
  Alekseev. Cited mathematical sources; not read or not derived here.
- **D-M0-17. `A06`, `A15`, wave-integral composition, and any integral or trigonometric atom.**
  Explicitly excluded by the round rule. No eligible row uses one; the tide integral of D-M0-08
  is the nearest miss.
- **D-M0-18. Case (i) and case (ii) of the dichotomy as M0 content.** Infinitely many turns is
  M1/M2; a final unbounded trip refutes STAY and is P. Ineligible for M0 because they contradict
  the case hypothesis `R <= S1` after `t0`.

## Boundary

This ledger is a mechanical decomposition, not a proof of `M0`. It proves no dynamical fact: no
forward-invariant set, no confinement from the orbit, no S2 floor, no finiteness of the turns.
It decides no rational start and closes no node. Every eligible row is a single exact
implication, conditional on the dropped joins and child conclusions named above. `--sorries` on
`general_theorem.totum.py` is unchanged: the sole parent `sorry` remains `what_is_left_is_open`.
No strict closure is claimed.
