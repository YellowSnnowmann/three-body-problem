# m1-extract-m2: mechanical micro-ledger for child M2 under parent M

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child `M2`
of parent `M` in [`LEAF_B.md`](../LEAF_B.md). It is read-only: this file is new, no existing
leaf, program or ledger is edited, and no proof program is written. It extracts only elementary
obligations that current chemlean could check as exact algebra, order, substitution or
quotient/remainder steps. Nothing here closes `M2`, `M`, `B` or `D`, and no row is a
self-declared strict closure.

## The exact remaining claim of child M2

`LEAF_B.md` row `M2` (read): **"Changes of the inner pair: carry the same margin across every
change, or rule the changes out."** With the setting of [`m1-extract-m.md`](m1-extract-m.md) and
the B-to-encounter paragraph, the exact claim is:

> Let `G = 1`, masses `m_1, m_2, m_3 > 0`, hit distance `d > 0`, `E < 0`, `e = -E > 0`,
> `P = m_1m_2 + m_1m_3 + m_2m_3`, `S1 = 8P/e`, `b0 = P/e`, `delta = min m_a/(m_a+m_b)` over
> ordered pairs, `S = max(S1, 6b0, 2b0/delta)`. For a far turn `t_n` beyond `S` let `{i,j}` be
> the nearest pair, `k` the far body, `R_n` the turn radius and `u_n = E_pair(i,j) - E` the
> margin. **M2:** either (i) the nearest pair does not change between far turns, or (ii) if it
> does, one common `u_* > 0` bounds `u_n` at every far turn, the pair-change transfer included.

`LEAF_B.md` and the M2 leaves split the claim into: a frozen / gate case (changes ruled out), a
finite-change case (induction over changes), and an infinite-change case (switch counts and the
diameter equivalence). The eligible rows below are the scalar algebra of those three cases: the
crossing identity and its one-sided transfer, the margin/diameter conversion, the gate and
frozen-order arithmetic, the switch count and transit inequalities, and the finite carry
induction. Every dynamical, analytic, sourced, numerical or orbit-level piece is in DROPPED.

## Read basis

- [`LEAF_B.md`](../LEAF_B.md): the tree, row `M2`, the B-to-encounter paragraph.
- [`m1-extract-m.md`](m1-extract-m.md): the directly linked parent extraction; reused for
  notation, the turn margin, and the M2 row inventory (`M2-01` to `M2-12`).
- The M2 leaves, read in full: [`m2-turn-margin-formula.md`](m2-turn-margin-formula.md),
  [`m2-gate-exact-decision.md`](m2-gate-exact-decision.md),
  [`m2-frozen-reduces-to-M1.md`](m2-frozen-reduces-to-M1.md),
  [`m2-infinite-switches-time.md`](m2-infinite-switches-time.md),
  [`m2-band-transfer.md`](m2-band-transfer.md), and the heads of
  [`b4-m2-transfers-b1-carry-iff-diameter.md`](b4-m2-transfers-b1-carry-iff-diameter.md) and
  [`b4-m2-transfers-b10-parent-assembly.md`](b4-m2-transfers-b10-parent-assembly.md).
- Note 107, notes 183/184, GMPS and every other paper: **quoted through the leaves, not read
  here**. Nothing below rests on any of them.

## Eligibility rule used

A piece is eligible only if it is one self-contained implication whose antecedents are explicit
scalar or geometric hypotheses and whose single step is finite algebra, order, substitution, or
quotient/remainder. It must not need `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral
composition, a cited mathematical source, an unproved read-only join, external analysis or
numerical evidence. An explicit hypothesis is never the desired conclusion: a join's
*conclusion* may appear only as an antecedent of a one-step implication, and the join itself is
listed in DROPPED. No bound is widened and no case is dropped.

Conventions. `u` and `u_n` are the turn margins `E_pair - E`; `A, B, K, F_h` are the note-107 gate
symbols `A = m_jm_k`, `B = m_i(m_j+m_k)`, `K = 2WM L^2`, `F_h(y) = (A/y+B)^2(Ay^2+Bh^2)`;
`T_j` is the far kinetic term of the margin formula `(F)`; `104/441 = 8/9 - 32/49`. Every row is
one step; `show` means `unknown(...)` with `given(...): return show(...)`.

## Eligible ledger

### Group P: positivity of the named quantities

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M2-01 | `m_1,m_2,m_3 > 0`, `M = m_1+m_2+m_3` | `M - m_k > 0` for each `k` | `M - m_k` is the sum of the other two positive masses |
| M2-02 | `m_k > 0`, `M - m_k > 0` each `k`, `B_k = m_k(M-m_k)`, `B_min = min B_k`, `B_max = max B_k` | `B_k > 0`, `B_min > 0`, `B_max > 0` | products, then min and max of three positives |
| M2-03 | `P > 0`, `e > 0`, `b0 = P/e`, `S1 = 8P/e`, `delta > 0` | `b0 > 0`, `S1 > 0`, `2b0/delta > 0`, `S = max(S1,6b0,2b0/delta) > 0` | positive quotients; max of three positives |
| M2-04 | no hypotheses (exact rationals) | `104/441 = 8/9 - 32/49 > 0`, `2/21 > 0`, `37/50 = 1 - 1/4 - 1/100`, `101/100 = 1 + 1/100`, `2/343 < 1/100` | exact rational arithmetic (`exact`) |

### Group X: the pair-change (crossing) algebra

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M2-05 | `u_ij = m_k(m_i/r_ij + m_j/r_jk) - T_k`, `u_ik = m_j(m_i/r_ik + m_k/r_jk) - T_j`, `r_ij = r_ik = p`, `p > 0` | `u_ij - u_ik = (m_k-m_j)m_i/p - (T_k-T_j)` | subtract the two formulas; the common `m_jm_k/r_jk` term cancels |
| M2-06 | `u_ij = 22489313/20800000`, `u_ik = -286713/12350000` | `u_ij > 0`, `u_ik < 0`, `u_ij - u_ik > 0` | exact rational comparison |
| M2-07 | `u_ik = u_ij - A + B`, `A = (m_k-m_j)m_i/p`, `B = T_k-T_j`, `u_ij >= e`, `B - A >= 0` | `u_ik >= e` | `u_ik = u_ij + (B-A) >= e + 0` |
| M2-08 | `u_ik = u_ij - A + B`, `u_ij <= e`, `B - A <= 0` | `u_ik <= e` | `u_ik = u_ij + (B-A) <= e + 0` |
| M2-09 | `u_ik = u_ij - A + B`, `u_ij > 0`, `A > B`, `u_ij < A - B` | `u_ik < 0` | `u_ik = u_ij - (A-B) < 0`; a positive old margin does not force a positive new one |

### Group R: margin, turn radius and diameter are inter-convertible

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M2-10 | `u_n >= c B_k/R_n`, `B_k >= B_min`, `0 < R_n <= D`, `c > 0`, `B_min > 0` | `u_n >= c B_min/D` | `1/R_n >= 1/D`; multiply the positive chain |
| M2-11 | `u >= e`, `u <= B_k/(R-b)`, `B_k <= B_max`, `R > b`, `b >= 0`, `e > 0` | `R <= b + B_max/e` | `e <= u <= B_max/(R-b)`, so `e(R-b) <= B_max`; divide by `e > 0` |
| M2-12 | `u >= psi`, `u <= 101 B_k/(100 R)`, `B_k <= B_max`, `psi > 0`, `R > 0` | `R <= 101 B_max/(100 psi)` | `psi <= 101 B_k/(100R) <= 101 B_max/(100R)`; multiply by `R/psi` |
| M2-13 | `R <= D`, `u >= 37 B_k/(50 R)`, `B_k >= B_min`, `D > 0`, `R > 0` | `u >= 37 B_min/(50 D)` | `B_k/R >= B_min/D`; multiply by `37/50 > 0` |
| M2-14 | `R_n <= Sigma`, `u_n >= 104 B_k/(441 R_n)`, `B_k >= B_min`, `Sigma > 0`, `R_n > 0` | `u_n >= 104 B_min/(441 Sigma)` | `B_k/R_n >= B_min/Sigma`; multiply by `104/441 > 0` |
| M2-15 | turn set empty, `m > 0`, `u(t)` the margin at a turn `t` | `for all t in T: u(t) >= m` (vacuously) | empty universal quantification |

### Group G: gate and frozen-order arithmetic (ruling changes out)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M2-16 | `f(y) = (A+By)^2(Ay^2+Bh^2)`, `F_h = f/y^2`, `A,B > 0`, `y > 0` | `y^3 F_h'(y) = 2AB(A+By)(y^3-h^2)` | exact derivative via `change`, then expand |
| M2-17 | `A,B > 0`, `y > 0`, `h >= 1`, `y^3 < h^2` | `F_h'(y) < 0` | in M2-16 every factor is positive except `y^3-h^2 < 0` |
| M2-18 | `A,B > 0`, `0 < t < 1`, `h >= 1` | `(A+Bt)^2(At^2+Bh^2) - (A+B)^2(A+Bh^2)t^2 > 0` | factor as `AB(1-t)[(h^2-1)(A(1+t)+2Bt)+(1-t)(A(1+2t)+Bt(2+t))]`; all factors nonnegative, the bracket positive |
| M2-19 | `K > F_h(t)`, `0 < t < 1`, `h >= 1`, `F_h(t) > F_h(1)` | `K > F_h(1)` | transitivity of `<` |
| M2-20 | `F_1(y) = (A/y+B)^2(Ay^2+B)` | `F_1(1) = (A+B)^3` and `F_1(2) = (A/2+B)^2(4A+B)` | substitute `h = 1`, `y = 1`, `y = 2` |
| M2-21 | `(A/t+B)^2 > B^2`, `D > 0`, `K > (A/t+B)^2 D`, `K > 0` | `1 - B^2 D/K > 0` | `B^2 D < (A/t+B)^2 D < K`; divide by `K > 0` |
| M2-22 | `W > 0`, `A > 0`, `0 < 1 - B^2D/K < 1`, `G0 = A/(W(1-B^2D/K))` | `G0 > A/W` | `1/(1-B^2D/K) > 1`; multiply by `A/W > 0` |
| M2-23 | `dW > A`, `A = m_j m_k`, `2Wd <= m_i m_j`, `m_j > 0` | `m_i > 2 m_k` | `2m_jm_k < 2Wd <= m_i m_j`; divide by `m_j > 0` |
| M2-24 | `r_ij <= b`, `R > 2b`, `b >= 0` | `r_ik >= R-b > b >= r_ij` and `r_jk >= R-b > b` | triangle inequality in each case; the pair `{i,j}` is strictly nearest |
| M2-25 | `max gap > 3b`, `r_ij <= b`, `R >= maxgap - r_ij` | `R > 2b` | `R >= maxgap - r_ij > 3b - b = 2b` |
| M2-26 | `r_jk < r_ij <= b` | `R <= r_jk + r_ij < 2b` | triangle inequality and addition |
| M2-27 | `D_2 > D_1 > 0`, `D = B+At^2` form, `A,B > 0`, `W > 0`, `K > B^2D_2` | `G0(D_2) > G0(D_1) > 0` | larger `D` lowers the positive denominator `W(1-B^2D/K)`; larger quotient |

### Group S: switch count, transit and density arithmetic

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M2-28 | `T = U - W`, `U <= P/d`, `mu v^2/2 <= T`, `mu,d > 0` | `mu v^2 d <= 2P` | `mu v^2/2 <= T < U <= P/d`; multiply by `2d > 0` |
| M2-29 | `abs(r_ij') <= abs(v_ij) <= V`, `abs(r_ik') <= abs(v_ik) <= V` | `abs(D') <= 2V`, `D = r_ij - r_ik` | triangle inequality on the difference |
| M2-30 | `abs(D') <= 2V`, `D(s) = 0`, `p(t) >= d`, `abs(t-s) < (h-1)d/(2V)`, `h > 1`, `V > 0` | `abs(D(t)) < (h-1)d <= (h-1)p(t)` | `abs(D(t)) <= 2V abs(t-s) < (h-1)d` |
| M2-31 | `2V L >= (h-1)(p_a+p_b)`, `p_a,p_b >= d`, `V > 0`, `h > 1` | `L >= (h-1)d/V` | `(h-1)(p_a+p_b) >= 2(h-1)d`; divide by `2V > 0` |
| M2-32 | `abs(B(T)) >= N c`, `abs(B(T)) <= T`, `c > 0` | `N <= T/c` | `N c <= T`; divide by `c > 0` |
| M2-33 | `abs(B(T)) >= c N(T)`, `T > 0`, `c > 0` | `abs(B(T))/T >= c N(T)/T` | divide the inequality by `T > 0` |

### Group I: finite carry of one margin across changes

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M2-34 | `u_{n+1} >= u_n` for every `n`, `u_0 >= m` | `for all n >= 0: u_n >= m` | induction on `n` (`repeats`; base and monotone step) |
| M2-35 | `eps_n >= 0`, `u_n = u_{n-1} - eps_n`, `s_n = s_{n-1} + eps_n`, `s_0 = 0`, `s_{n-1} + eps_n <= S` | `for every n >= 0: u_n >= u_0 - s_n` and `s_n <= S` | induction on `n` (`repeats`; one step uses `eps_n >= 0` and the partial-sum bound) |
| M2-36 | `u >= u_0 - s`, `s <= S`, `u_0 > S` | `u > 0` | `u >= u_0 - s >= u_0 - S > 0` |

## Coverage of every case of M2

| Case of M2 | Eligible rows | Status of the case |
|---|---|---|
| Zero changes / empty far-turn set | M2-15, M2-34 | eligible (vacuous margin; a `u_0 >= m` base) |
| Frozen order: gate plus floor freezes the nearest pair beyond `2b` | M2-24, M2-25, M2-26 | eligible conditional on the frozen hypotheses; note-107 mechanics DROPPED (D-M2-01) |
| Compact `jk`-nearest moments below the section | M2-26 | eligible; the assignment to S2/M1 is DROPPED (D-M2-20) |
| Finitely many pair changes (carry the margin) | M2-07, M2-08, M2-34, M2-35, M2-36 | eligible conditional on the per-change transfer and loss bounds, which are DROPPED (D-M2-13, D-M2-14) |
| Infinite pair changes (switch count, transit, density) | M2-28 to M2-33 | eligible arithmetic; DENS and the orbit-level carry are DROPPED (D-M2-13, D-M2-15, D-M2-16) |
| Margin `<->` bounded turn radius `<->` bounded diameter | M2-10, M2-11, M2-12, M2-13, M2-14 | eligible conditional on the sharp sandwich, DROPPED (D-M2-03) |
| Gate arithmetic (Case I / Case II split) | M2-16 to M2-23, M2-27 | eligible algebra; the gate mechanics, IVT and table are DROPPED (D-M2-01, D-M2-04, D-M2-08) |
| State-level margin across one change (sign not forced) | M2-05, M2-06, M2-07, M2-08, M2-09 | eligible algebra/witness; `J-jacobi` and `J-orbit` are DROPPED (D-M2-02, D-M2-06) |
| Ruling out changes for every exact input | none | DROPPED in full: the gate freezes none of the 195 at `d = 1/1000`; `Q_II` is open (D-M2-08, D-M2-11, D-M2-12) |

No case of `M2` is omitted: each case has either an eligible mechanical part or a DROPPED entry,
and most have both.

## DROPPED (ineligible), with the exact reason

- **D-M2-01. Note-107 gate mechanics (`J-gate`):** that inequality (1) excludes the band and that
  `l <= G0` there, from `L^2 <= 2TI`, `K <= MIU^2` and Cauchy. Cited note, read through leaves
  only, named `sorry`. Ineligible: cited source and unproved join.
- **D-M2-02. The Jacobi split of the energy and of the margin `(F)` (`J-jacobi`).** A coordinate
  identity read from the leaves, not derived; it also carries the `T_j` far kinetic term. Used
  only as an explicit antecedent in M2-05 and M2-07/M2-08/M2-09. Ineligible: unproved read-only join.
- **D-M2-03. The turn sandwich `0.74 w <= u <= 1.01 w`, `w = B_k/R` (`J-sand`), and the sharp
  pinch `104/441`.** Rests on a Taylor integral remainder and a mean-value inequality (`A06`), on
  `R >= 8r` and `R >= 2h^2/(GM)` quoted from `fact_what_is_left`. Used only as explicit
  antecedents of M2-10 to M2-14. Ineligible: `A06`, cited source and unproved join.
- **D-M2-04. The reverse gate direction `(b) => (a)` and "`K > F_h` on all of `[t,1+h]`".** Needs
  continuity and the intermediate-value theorem; the monotone-inference from the derivative sign
  is elementary calculus but unproved here. Ineligible: external analysis. The forward algebraic
  direction is M2-19/M2-18.
- **D-M2-05. `F_h` monotonicity and max-over-interval arguments.** "`F_h` decreases on `(0,1]`,
  then increases" and "at most `max(F_h(t), F_h(1+h))` on the interval". Ineligible: external
  analysis (monotonicity from a sign, maximum on a compact interval).
- **D-M2-06. `J-orbit`: the exact state of `m2-band-transfer` lies on a hit-free orbit with an
  earlier turn of the old pair and margin `>= e`.** Not integrated backward. Ineligible: unproved
  read-only join. M2-06 keeps only the final rational comparison.
- **D-M2-07. The 400 exact random states and the 200000-draw seed-3 search.** Ineligible:
  numerical evidence. The exact witness values of M2-06 are stated as data, not derived by search.
- **D-M2-08. The 195-start table, the `2^-118` interval width, the bisection to `2^-100` and the
  26/183 census.** Table and numerical evidence; the 183 "neither" starts are open, not a proof
  that changes occur. Ineligible: numerical/table evidence and an open question.
- **D-M2-09. The frozen Case-II escaping bootstrap** (`the_bootstrap_for_the_escaping_start`): the
  ODE continuation, the tide antiderivatives and `m1_fixed_pair_diameter`. Ineligible: external
  analysis, a `sorry`, and `A06` for the antiderivatives.
- **D-M2-10. The derivation of the Case-II start constants `e0`, `c0`, `tau`, `DE`, `DC` from the
  orbit and the claim `R(t) >= 1+3t/2`.** The rational arithmetic is exact but the bootstrap is
  the analysis of D-M2-09; no row here asserts the escape. Ineligible: external analysis.
- **D-M2-11. `Q_II` (`is_kind_O_empty_in_case_II`) and the frozen Case-II exclusion.** Whether a
  frozen Case-II orbit is `B` or `O` is open. Ineligible: open problem / external analysis.
- **D-M2-12. Existence of any non-frozen `O` orbit, and "`O` is empty".** Open and named; neither
  asserted nor refuted. Ineligible: open problem.
- **D-M2-13. The orbit-level carry `C-orbit` / a map `e -> psi(e)` across changes.** "Carrying the
  margin through the compact stretch" is the B step of `the_end_state` and remains open. Ineligible:
  open external analysis. Only the conditional implication rows M2-07/M2-34/M2-35 are eligible.
- **D-M2-14. Per-change nondecrease `u_{n+1} >= u_n` and the bounded total loss `sum eps_n <= S`.**
  The one-period osculating proximity and the energy-loss bound are unproved joins for real
  trajectories. Ineligible: external analysis and unproved reads.
- **D-M2-15. The density statement `DENS` (`limsup N(T)/T > 0`) and "infinitely many switches give
  positive upper density".** The document itself shows the argument gives only `abs(B) = infinity`
  without DENS. Ineligible: unproved analysis.
- **D-M2-16. Real analysis of switches:** the chain rule `abs(d r/dt) <= abs(v)`, the
  disjoint-interval selection, analyticity of the flow, isolated zeros of `D`, and the
  transit-time and interval-count arguments. Ineligible: external real analysis. Only the
  arithmetic M2-29 to M2-33 is eligible.
- **D-M2-17. The H subtree, the polar band, notes 183/184/185/186/187, and whether Case II lies
  inside H.** Needs averaging, invariant circles and symbolic angles. Ineligible: cited sources,
  `A06`, `A15`, wave-integral composition and external analysis.
- **D-M2-18. GMPS (arXiv:2207.14351), Herman, KAM/Nekhoroshev, Zhao, Fejoz, Chazy, Sitnikov,
  Marchal-Bozis and the textbook Kepler facts.** Cited mathematical sources; not read or derived
  here.
- **D-M2-19. "A larger section is allowed" and the reading of `the_end_state` trips (`J-turn`,
  `J-def`).** A read-only join used to pass from `maxgap > 3b` to "every trip has inner pair
  `{i,j}`". Ineligible: unproved read-only join.
- **D-M2-20. `compact-pair-change`: the assignment of compact `jk`-nearest moments to S2 and the
  M1 re-entry step.** Open and read from the tree. Ineligible: unproved read-only join and open S2.
- **D-M2-21. Any invariant or Lyapunov function `J` carrying `J(next turn) >= J(this turn)` across
  a change, or with summable decrease.** The wanted object is node B itself; `m1o-no-summable-shortcut`
  rules out error-control alone. Ineligible: open external analysis.
- **D-M2-22. `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral composition, and any
  integral or trigonometric atom.** Explicitly excluded by the round rule; no eligible row uses one.
- **D-M2-23. Every float, `Decimal`, seeded-random, grid, CSV or finite-integration computation**
  (the 400 random states, the 200000 draws, the 195-start table, any finite integration). Numerical
  evidence only; decides nothing.
- **D-M2-24. The unproved read-only model joins of the M2 leaves:** `J-acc`, `J-split`, `J-rad`,
  `J-farset`, `J-NFD`, `J-seq`, `J-turn`, `J1` to `J7`, `J-obj`, `J-margin`, `J-cont`, `J-Herman`,
  `J-H`, and the `m2` `J-sand` of D-M2-03. They appear only as explicit antecedents where an
  eligible row states them. Ineligible: unproved read-only joins.
- **D-M2-25. The universal "rule the changes out" claim for every exact input.** The gate freezes
  none of the 195 at `d = 1/1000`, Case II is not absorbed, and `Q_II` is open. Ineligible:
  numerical/table evidence, an open problem and external analysis. Only the conditional frozen
  geometry M2-24/M2-25 and the Case-II mass algebra M2-23 are eligible.

## Boundary

This ledger is a mechanical decomposition, not a proof of `M2`. It proves no dynamical fact: no
frozen order, no confinement, no orbit-level pair change, no switch density, no gate mechanics. It
decides no rational start and closes no node. Every eligible row is a single exact implication,
conditional on the dropped joins and child conclusions named above. `--sorries` on
`general_theorem.chem.py` is unchanged: the sole parent `sorry` remains `what_is_left_is_open`.
No strict closure is claimed.
