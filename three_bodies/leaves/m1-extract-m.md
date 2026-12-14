# m1-extract-m: mechanical micro-ledger for child M under parent B

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child `M`
of parent `B` in [`LEAF_B.md`](../LEAF_B.md). It is read-only: this file is new, no existing
leaf, program or ledger is edited, and no proof program is written. It extracts only elementary
obligations that current chemlean could check as exact algebra, order, substitution or
quotient/remainder steps. Nothing here closes `M`, `M0`, `M1`, `M2`, `B`, `H` or `D`, and no row
is a self-declared strict closure.

## The exact remaining claim of child M

`LEAF_B.md` row `M` (read): **"Keep a common positive margin on all turns."** With the B setting
of [`m1-extract-b.md`](m1-extract-b.md) and the B-to-encounter paragraph, the claim is:

> Let `G = 1`, masses `m_1, m_2, m_3 > 0`, hit distance `d > 0`, `E < 0`, `e = -E > 0`,
> `P = m_1m_2 + m_1m_3 + m_2m_3`, `S1 = 8P/e`. For a far body `k` and nearest pair `{i,j}` put
> `B_k = m_k(m_i + m_j)`, `B_min = min_k B_k`, `B_max = max_k B_k`, `R = |Y|`, `r` the pair gap,
> and at a far turn `u_n = I(t_n) - E`, where `I` is the Kepler energy of the nearest pair.
> **M:** there is `u_* > 0` with `u_n >= u_*` at every far turn beyond `S1`.

`LEAF_B.md` gives three cases, and they are the child split used below:

- **M0. No more distant excursions.** No passage beyond `S1` after some time: prove confinement
  for all later times and still prove S2.
- **M1. Same inner pair on consecutive trips.** Propagate membership through re-entry and the
  next launch, preserving one common margin. Its named subcase is **H**, high angular momentum
  with an unequal pair.
- **M2. Changes of the inner pair.** Carry the same margin across every change, or rule the
  changes out.

The load-bearing content is the B-to-encounter equivalence: under NOHIT and no final outward
leg, a common turn margin is equivalent to bounded diameter. The eligible rows below are that
equivalence's scalar order algebra, the M0 conditional confinement arithmetic, the M1 launch and
potential arithmetic, and the M2 gate, speed, crossing and switch-time arithmetic. Every
dynamical, analytic, sourced or numerical piece is named in DROPPED.

## Read basis

- [`LEAF_B.md`](../LEAF_B.md): the tree, row M, the B-to-encounter paragraph, the H subtree.
- [`m1-extract-b.md`](m1-extract-b.md): the directly linked parent extraction; it treats (M) as
  a hypothesis and records the same scalar core. Reused for notation and the turn-margin rows.
- [`r2-g4-ledger-K3-margin-from-diameter-bound.md`](r2-g4-ledger-K3-margin-from-diameter-bound.md):
  the directly linked dependency ledger for the margin/diameter arithmetic (F1 to F5, K).
- [`CORE-c2-m1.md`](CORE-c2-m1.md): the M1 verdict; used only to identify the blockers.
- [`b4-m1-margin-a2-margin-iff-bounded-diameter.md`](b4-m1-margin-a2-margin-iff-bounded-diameter.md)
  and [`b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes.md`](b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes.md):
  read to pin the M1 residual and to confirm the scalar rows are expressible as `given` + `show`.
- The M0 and M2 leaves named in [`m1-micro-inventory.md`](m1-micro-inventory.md) were read at
  their headers and stated numbers; no note or outside paper was read.

Sources not read are marked in DROPPED. Nothing here rests on a paper.

## Eligibility rule used

A piece is eligible only if it is one self-contained implication whose antecedents are explicit
scalar or geometric hypotheses and whose single step is finite algebra, order, substitution, or
quotient/remainder. It must not need `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral
composition, a cited mathematical source, an unproved read-only join, external analysis or
numerical evidence. An explicit hypothesis is never the desired conclusion; a join's *conclusion*
may appear only as an antecedent of a one-step implication, and the join itself is listed in
DROPPED. Weakening a conclusion or widening a bound is not done.

Conventions. `c_s` is an explicit positive lower sandwich constant; the two exact choices on
record are `104/441` (K3 route) and `275/686` (a1 route). `ecc` is an eccentricity, distinct from
the energy magnitude `e = -E`. `a` is a semimajor axis; `a_*` is a chosen scalar `> P/e`.
`F_h(y) = (A/y + B)^2 (A y^2 + B h^2)`. Every row is one step; `show` means `unknown(...)` with
`given(...): return show(...)`.

## Eligible ledger

### Group Z: positivity of the named quantities

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M-01 | `m_1, m_2, m_3 > 0`, `M = m_1 + m_2 + m_3` | `M - m_k > 0` for each `k` | `M - m_k` is the sum of the other two positive masses |
| M-02 | `m_k > 0`, `M - m_k > 0` for each `k`, `B_k = m_k(M-m_k)`, `B_min = min B_k`, `B_max = max B_k` | `B_k > 0`, `B_min > 0`, `B_max > 0` | products, then min and max of three positives |
| M-03 | `m_i, m_j > 0`, `P = m_1m_2 + m_1m_3 + m_2m_3`, `e > 0`, `S1 = 8P/e` | `P > 0` and `S1 > 0` | sum of positive products; positive numerator over positive denominator |
| M-04 | no hypotheses (exact rationals) | `104/441 > 0`, `275/686 > 0`, `275/686 < 345/343`, `1/2 - 32/343 - 2/343 = 275/686`, `1 + 2/343 = 345/343` | exact rational arithmetic (`exact`) |

### Group C: the margin / diameter scalar core (all cases of M)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M-05 | `R > r`, `u(R-r) <= B_k`, `u >= u_*`, `B_k <= B_max`, `u_* > 0` | `R - r <= B_max/u_*` | `u_*(R-r) <= u(R-r) <= B_k <= B_max`, divide by `u_* > 0` |
| M-06 | `R <= r`, `u_* > 0`, `B_max >= 0` | `R - r <= B_max/u_*` | left side `<= 0`, right side `>= 0` |
| M-07 | `R - r <= B_max/u_*`, `r <= P/e`, `R >= 0`, `r >= 0` | `R <= P/e + B_max/u_*` | `R = r + (R-r) <= P/e + B_max/u_*` |
| M-08 | `R <= P/e + B_max/u_*`, `r <= P/e`, `R >= 0`, `r >= 0` | `R + r <= 2P/e + B_max/u_*` | add the two bounds |
| M-09 | `u >= c_s B_k/R`, `B_k >= B_min`, `0 < R <= D`, `c_s > 0`, `B_min > 0`, `D > 0` | `u >= c_s B_min/D` | `1/R >= 1/D`, so `c_s B_k/R >= c_s B_min/D` |
| M-10 | `u_* = c_s B_min/D`, `c_s > 0`, `B_min > 0`, `D > 0`, `u_* > 0`, `B_max > 0` | `D = c_s B_min/u_*` and `B_max/u_* > 0` | multiply the equality by `D/u_*`; positive quotient |
| M-11 | `u_0 > S >= 0`, `eps_n >= 0`, `u_n = u_{n-1} - eps_n`, `s_n = s_{n-1} + eps_n`, `s_0 = 0`, `s_{n-1} + eps_n <= S` | for every `n >= 0`: `u_n >= u_0 - s_n` and `s_n <= S` | induction on `n` (`repeats`; base `n = 0` and one step use `eps_n >= 0` and the partial-sum bound) |
| M-12 | `u >= u_0 - s`, `s <= S`, `u_0 > S` | `u > 0` | `u >= u_0 - s >= u_0 - S > 0` |

### Group 0: M0 conditional confinement (the case assumption is `R <= S1` for all later time)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M0-01 | `m_1,m_2,m_3 > 0`, `r_12,r_13,r_23 >= g > 0`, `U = m_1m_2/r_12 + m_1m_3/r_13 + m_2m_3/r_23`, `P = m_1m_2 + m_1m_3 + m_2m_3` | `U <= P/g` | each `1/r_ab <= 1/g`; multiply by the positive `m_a m_b` and add |
| M0-02 | `e > 0`, `P > 0`, `g > 0`, `T >= 0`, `U = T + e`, `U <= P/g` | `g <= P/e` | `e <= U <= P/g`; multiply by `g/e > 0` |
| M0-03 | `c` on the segment `x_i x_j`, `abs(x_i-c) <= g`, `abs(x_j-c) <= g`, `g >= 0`, `abs(x_k-c) = R <= S1` | `d_ik <= g + S1` and `d_jk <= g + S1` | triangle inequality in each case |
| M0-04 | `d_ij = g < a_*`, `d_ik <= S1 + g`, `d_jk <= S1 + g`, `S1 > 0`, `a_* > 0` | `max(d_ij,d_ik,d_jk) < S1 + a_*` | `g < a_* < S1 + a_*` and `S1 + g < S1 + a_*` |

### Group 1: M1 launch / excursion / potential arithmetic

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M1-01 | `q = a(1-ecc)`, `Q = a(1+ecc)`, `kappa > 0`, `a > 0`, `ecc >= 0`, `d >= 0` | `kappa a(1-ecc^2) - 2kappa d + kappa d^2/a = kappa(q-d)(Q-d)/a` | substitute `q,Q` and expand (`show` of a polynomial identity) |
| M1-02 | `q0 >= d + delta/2`, `Q0 = 2a0 - q0`, `a0 >= q0`, `a0 <= a_hi`, `q0 <= Q0`, `a0,a_hi,delta,kappa > 0` | `kappa(q0-d)(Q0-d)/a0 >= kappa(delta/2)^2/a_hi` | `Q0-d >= q0-d >= delta/2`, then replace `a0` by the larger `a_hi` in the denominator |
| M1-03 | `J <= 2kappa(q0-d)`, `J >= 3j_*/4`, `j_* > 0`, `kappa > 0` | `q0 - d >= 3j_*/(8kappa)` | `3j_*/4 <= 2kappa(q0-d)`; divide by `2kappa > 0` |
| M1-04 | `m_i,m_j > 0`, `R-r > 0`, `d_i >= R-r`, `d_j >= R-r` | `m_i/d_i + m_j/d_j <= (m_i+m_j)/(R-r)` | `1/d_i,1/d_j <= 1/(R-r)`; multiply and add |
| M1-05 | `m_i,m_j > 0`, `d_i,d_j > 0`, `R+r > 0`, `d_i <= R+r`, `d_j <= R+r` | `m_i/d_i + m_j/d_j >= (m_i+m_j)/(R+r)` | `1/d_i,1/d_j >= 1/(R+r)`; multiply and add |
| M1-06 | `u = W - (f/2)abs(Y')^2`, `f > 0`, `abs(Y')^2 >= 0` | `u <= W` | subtract the nonnegative kinetic term |
| M1-07 | `W = m_k(m_i/d_i + m_j/d_j)`, `B_k = m_k(m_i+m_j)`, `m_k > 0`, `m_i/d_i + m_j/d_j <= (m_i+m_j)/(R-r)` | `W <= B_k/(R-r)` | multiply the sum bound by `m_k > 0` |
| M1-08 | `u <= W`, `W <= B_k/(R-r)`, `R > r` | `u(R-r) <= B_k` | multiply the chain by `R-r > 0` |

### Group 2: M2 gate / speed / crossing / switch arithmetic

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M2-01 | `mu > 0`, `d > 0`, `W > 0`, `mu v^2/2 <= T`, `T = U - W`, `U d <= S` | `mu v^2 d <= 2S` | `mu v^2/2 <= T <= U <= S/d`; multiply by `2d > 0` |
| M2-02 | `A > 0`, `W > 0`, `0 < c < 1`, `d > 0`, `dW(1-c) > A` | `dW > A` | `1-c < 1`, so `A < dW(1-c) < dW` |
| M2-03 | `m_i,m_j,m_k > 0`, `d,W > 0`, `dW > m_jm_k`, `2Wd <= m_i m_j` | `m_i m_j > 2m_jm_k` and `m_i > 2m_k` | `2m_jm_k < 2Wd <= m_i m_j`; divide by `m_j > 0` |
| M2-04 | `A > 0`, `B > 0`, `t > 0` | `(A+Bt)^2 - (Bt)^2 > 0` | difference equals `A^2 + 2ABt > 0` |
| M2-05 | `F_h(y) = (A/y+B)^2(Ay^2+Bh^2)`, `A,B > 0` | `F_1(1) = (A+B)^3` and `F_1(2) = (A/2+B)^2(4A+B)` | substitute `h = 1`, `y = 1` and `y = 2` |
| M2-06 | `f(y) = (A+By)^2(Ay^2+Bh^2)`, `F = f/y^2`, `A,B > 0`, `y > 0` | `y*change(f,[(y,1)]) - 2f = 2AB(A+By)(y^3-h^2)` | exact derivative via `change`, then expand |
| M2-07 | `A > 0`, `B > 0`, `0 < t < 1`, `h >= 1` | `(A+Bt)^2(At^2+Bh^2) - (A+B)^2(A+Bh^2)t^2 > 0` | factor as `AB(1-t)[(h^2-1)(A(1+t)+2Bt) + (1-t)(A(1+2t)+Bt(2+t))]`; every factor is nonnegative and the last is positive |
| M2-08 | `K > F_h(t)`, `F_h(t) > F_h(1)` | `K > F_h(1)` | transitivity of `<` |
| M2-09 | `u_ij = m_k(m_i/r_ij + m_j/r_jk) - T_k`, `u_ik = m_j(m_i/r_ik + m_k/r_jk) - T_j`, `r_ij = r_ik = p` | `u_ij - u_ik = (m_k-m_j)m_i/p - (T_k-T_j)` | subtract the two formulas; the common `m_jm_k/r_jk` term cancels |
| M2-10 | `u > 0`, `d > 0`, `pa >= d`, `pb >= d`, `2w >= u*pa + u*pb` | `w >= u*d` | `u*pa,u*pb >= u*d`; add and divide by `2` |
| M2-11 | `V > 0`, `d > 0`, `h > 1`, `p >= d`, `tau >= 0`, `2V*tau >= (h-1)p` | `2V*tau >= (h-1)d` | multiply `p >= d` by `h-1 > 0`; chain |
| M2-12 | `c > 0`, `N >= 0`, `m >= N*c`, `T >= m` | `N*c <= T` | transitivity |

## Coverage of every case of M

| Case of M | Eligible rows | Status of the case |
|---|---|---|
| Common margin `<->` bounded diameter (scalar core) | M-01 to M-10 | eligible conditional on the sandwich, F5 and the turn conversion, which are DROPPED (D-M-01, D-M-03, D-M-04, D-M-05) |
| Carrying a margin across an arbitrary finite number of changes | M-11, M-12 | eligible; the per-trip loss bounds that instantiate `eps_n` are DROPPED (D-M-14, D-M-19) |
| M0 no more distant excursions | M0-01 to M0-04 | eligible conditional on the M0 hypothesis `R <= S1`; the derivation of that hypothesis and S2 are DROPPED (D-M-06) |
| M0 sub-leaves (spin floor, last-trip dichotomy, recurrence, tail spin, compactness) | none | DROPPED in full (D-M-07 to D-M-11) |
| M1 same inner pair: launch margin, excursion floor, turn potential | M1-01 to M1-08 | eligible conditional on the named scalar antecedents; the one-period proximity and the turn joins are DROPPED (D-M-17, D-M-18, D-M-03) |
| M1 subcase H (high angular momentum, unequal pair) and H6/H7 | none | DROPPED in full (D-M-12, D-M-13) |
| M1 outside the band, equal masses, per-trip loss, re-entry | none | DROPPED in full (D-M-14 to D-M-16) |
| M2 changes of pair: gate arithmetic, speed, frozen mass, crossing identity, switch time | M2-01 to M2-12 | eligible except the source mechanics, continuity/IVT and the orbit-level carry, which are DROPPED (D-M-19 to D-M-26) |
| M2 sub-leaves (frozen escape, band transfer, infinite switches' density) | none beyond M2-01 to M2-12 | DROPPED in full (D-M-22 to D-M-26) |

No case of `M` is omitted: each case has either an eligible mechanical part or a DROPPED entry,
and most have both.

## DROPPED (ineligible), with the exact reason

- **D-M-01. The turn sandwich `c_s B_k <= u R <= C B_k` at every far apocentre.** Its proof rests
  on the three textbook calculus facts of a1 and K6 Theorem S (or the K3 F-route), which are cited
  or unproved. The constants `104/441` and `275/686` enter only as the explicit positive antecedent
  `c_s` of M-09; the derivation is not claimed. Ineligible: cited source and unproved join.
- **D-M-02. The Jacobi energy split `E = E_pair + (f/2)abs(Y')^2 - W`.** A coordinate identity read
  from the leaves, not derived. It appears only as the explicit antecedent in M1-06. Ineligible:
  unproved read-only join.
- **D-M-03. The geometric joins F2 to F5 and K.** The unsquared distance bounds, `r <= P/e` from
  the physical energy, `R <= diam`, `u <= B_k/(R-r)`, and the radial-turn kinetic inequality.
  Their scalar consequences are explicit antecedents of M-05, M-07, M-09 and M1-04/M1-05.
  Ineligible as facts: unproved read-only joins.
- **D-M-04. The turn convention and "R is largest on a trip at its turn".** `R' = 0`,
  `R'' <= 0`, and the exclusion of a pair-switch maximum. Ineligible: unproved read-only join.
  No eligible row converts a pointwise bound into an all-time maximum.
- **D-M-05. The global assembly "M and R are equivalent to bounded diameter".** Needs D-M-01,
  D-M-03, D-M-04 and the separate dynamical hypothesis R (no final outward leg). Only the scalar
  directions M-05 to M-10 are eligible.
- **D-M-06. M0's dynamical confinement and S2.** "Prove `R <= S1` for all later times" and the
  compact-encounter/transfer floor. Ineligible: external analysis and open S2. M0-01 to M0-04
  use `R <= S1` only as the M0 case hypothesis.
- **D-M-07. `m0-pair-floor-from-spin`.** Needs a dynamical/analytic pair-floor estimate from the
  spin. Ineligible: external analysis.
- **D-M-08. `m0-dichotomy-last-trip`.** Needs the last-trip dichotomy and the turn convention.
  Ineligible: unproved read-only joins and external analysis.
- **D-M-09. `m0-recurrence-excludes-nothing`.** Uses recurrence (Poincare). Ineligible: cited
  external theorem.
- **D-M-10. `m0-tail-spin-floor`.** An all-time analytic spin floor. Ineligible: external analysis.
- **D-M-11. Compactness of `X0` and its matching to `J` of `the_end_state`.** Closed-and-bounded
  gives compact, and the set correspondence is read. Ineligible: topology and a read-only join.
- **D-M-12. The H subtree H1 to H5 (`h11` to `h44`) and H6/H7 including H61 to H66, H71 to H77
  and H771 to H774.** These need note 183/184/185/186/187 (cited), invariant-circle Herman/KAM
  theory, normal forms, two- and three-time-scale matching, and the polar torque. H2/H3 explicitly
  need averaging, integration by parts and symbolic angles. Ineligible: cited sources, external
  analysis, unproved joins, `A06`, `A15` and wave-integral composition.
- **D-M-13. GMPS `U`/`LS`/`Theta*`, the a2 to a5 dictionary, and the equal-mass second-order
  splitting (b4 H6b/H6c, b5 T2).** Reads Guardia-Martin-Paradela-Seara arXiv:2207.14351 and
  unread proofs; the equal-mass case is open new mathematics. Ineligible: cited source, unproved
  joins and external analysis.
- **D-M-14. `b4-m1-margin-c2`: the excursion bootstrap, per-trip energy loss, exponent-three
  barrier, compact-phase pair identity and non-plunge threshold.** Hand real analysis, ODE/IFT
  and averaging joins (including an integral remainder). Ineligible: external analysis and `A06`.
- **D-M-15. The `m1o` leaves: re-entry gap floor, outside-band Lyapunov, equal-mass octupole and
  circular launch, quadrupole secular classification, trip-map normal form, trip-net signed
  invariant.** Cited notes, analytic estimates, external KAM/Nekhoroshev, named sorries and open
  reductions. Ineligible: external analysis and cited sources.
- **D-M-16. `m1o-no-summable-shortcut`.** Its divergence proof is a universal-`N` harmonic-series
  analysis over an abstract class whose membership is read from notes 108/109. Ineligible:
  cited source, external analysis and read hypotheses. The eligible induction is M-11/M-12.
- **D-M-17. Theorem B's dynamical input: one-period osculating proximity and Kepler pericentre
  attainment.** A named sorry plus a textbook periodicity fact. Ineligible: external analysis and
  a cited source. Only the floor-to-margin algebra M1-01 to M1-03 is eligible.
- **D-M-18. Propagation of the strict floor `(i-c)` and the S2 carry.** Compact-phase dynamics and
  an infinite-tail floor. Ineligible: external analysis, open.
- **D-M-19. `m2-turn-margin-formula`: the Jacobi split, the exact formula (F), the Taylor/Hessian
  tide bound and the `0.74`/`1.01` sandwich.** The Hessian operator norm and Taylor remainder are
  calculus; the split is a read join. Only the two explicit formulas (F) are used, as antecedents
  of M2-09. Ineligible: unproved join and external analysis (`A06`/MVT).
- **D-M-20. `m2-gate-exact-decision`: the note-107 mechanics, `G0` monotonicity by continuity/IVT,
  the 195-start table and the `2^-118` intervals.** Ineligible: cited note 107, continuity/IVT
  (external analysis) and numerical/table evidence. Only the polynomial rows M2-04 to M2-07 are
  eligible.
- **D-M-21. The reverse direction of the gate equivalence `(b) => (a)` and "`K > F_h` on all of
  `[t,1+h]`".** Needs the intermediate-value theorem, continuity and a maximum/monotonicity
  argument. Ineligible: external analysis. The forward algebraic direction is M2-07/M2-08.
- **D-M-22. `m2-frozen-reduces-to-M1`: the note-107 gate and concavity, the escaping bootstrap,
  the section-3 trip identification and the Case II escaping example.** Ineligible: cited note
  107, hand ODE bootstrap, read join and external dynamics. Only the L1 mass algebra M2-02/M2-03
  is eligible.
- **D-M-23. `m2-infinite-switches-time`: GATE, the a.e. chain rule, the disjoint-interval
  selection and the Jacobi split.** Ineligible: cited note 107 and real analysis. The "positive
  upper density" ending is not proved. Only the arithmetic M2-10 to M2-12 is eligible.
- **D-M-24. `m2-band-transfer`: the state-level counterexample, the orbit-level carry `psi(e)`,
  the reduction to nodes O/B, and the exact state found by a random/float search.** The state is
  exact but is not shown to lie on an orbit (J-orbit), and the search is numerical evidence.
  Ineligible: unproved join, numerical evidence and an open reduction. Only M2-09 is eligible.
- **D-M-25. `m2-frozen`'s Kepler radial identity and tide antiderivatives.** Calculus identities.
  Ineligible: `A06`.
- **D-M-26. Any invariant or Lyapunov function carrying the margin across all pair changes.** The
  orbit-level carry is node M2 itself and remains open. Ineligible: external analysis.
- **D-M-27. `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral composition, and any
  integral or trigonometric atom.** Explicitly excluded by the round rule. No eligible row uses
  one. `CORE-c2-m1`'s equal-mass route and H2/H3 need them; they stay dropped.
- **D-M-28. Every float, `Decimal`, seeded-random, grid, CSV or finite-integration computation**
  (the 195 starts, 400 random states, 200000 draws, H's numerical order tests, finite integration).
  Numerical evidence only; decides nothing.
- **D-M-29. Cited sources:** GMPS (arXiv:2207.14351), Herman, KAM, Nekhoroshev, Arnold diffusion,
  notes 16/41/89/105/107/108/109/143/180/182/183 to 187, Marchal-Bozis, Murray-Dermott, and the
  textbook Kepler facts. Cited mathematical sources; not read or not derived here.
- **D-M-30. The unproved read-only joins of the M0/M1/M2 leaves:** J-eq, J-osc, J-force, J-A,
  J-AV, J-NP, J-pinch, J-orbit, J-gate, J-sand, J-jacobi, J1/J2/J3 of the M2 leaves, DR, J-peri,
  MOD, and the `m1o` hand joins. Ineligible: unproved read-only joins. They appear only as
  explicit antecedents where an eligible row states them.

## Boundary

This ledger is a mechanical decomposition, not a proof of `M`. It proves no dynamical fact: no
invariant set, no confinement, no re-entry, no polar band, no gate mechanics, no orbit-level pair
change. It decides no rational start and closes no node. Every eligible row is a single exact
implication, conditional on the dropped joins and child conclusions named above. `--sorries` on
`general_theorem.chem.py` is unchanged: the sole parent `sorry` remains `what_is_left_is_open`.
No strict closure is claimed.
