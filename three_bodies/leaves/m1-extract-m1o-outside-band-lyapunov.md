# m1-extract-m1o-outside-band-lyapunov: mechanical micro-ledger for child m1o-outside-band-lyapunov under M1

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child
`m1o-outside-band-lyapunov` of parent `M1` in [`LEAF_B.md`](../LEAF_B.md). It is read-only:
this file is new, no existing leaf, program or ledger is edited, and no proof program is
written. It extracts only elementary obligations that current chemlean could check as exact
algebra, order, substitution or quotient/remainder. Nothing here closes `m1o`, `M1`, `M`, `B`,
`H` or `D`, and no row is a self-declared strict closure.

## Read basis

- [`m1o-outside-band-lyapunov.md`](m1o-outside-band-lyapunov.md): read in full. Section 0 is the
  lemma as stated; section 1 says it is ill-posed; section 2 is Theorem A; section 3 is
  Proposition B; sections 4 and 5 are OS1 and OS2; section 6 is the corrected statement.
- [`m1o-outside-band-lyapunov.chem.py`](m1o-outside-band-lyapunov.chem.py): read in full. Three
  named `sorry`s (`budget_is_exhausted_for_every_budget`,
  `invariant_circle_exists_in_the_trip_map`, `exact_start_lies_on_such_a_set`). The only proved
  theorems are the finite grid (`bounded_trips_exhaust_any_eta_budget`), the integer dimension
  arithmetic, and the integer separation fact.
- [`m1o-no-summable-shortcut.md`](m1o-no-summable-shortcut.md): the directly linked dependency,
  read in full (its statement and joins only). It supplies the unbounded-return counterexample
  and the sharp dichotomy, both of which are DROPPED below for their use of harmonic divergence
  and a realisability claim.
- [`b4-m1-margin-a8-compact-invariant-set-outside-band.md`](b4-m1-margin-a8-compact-invariant-set-outside-band.md):
  read at the header, the six facts T-A to T-F and the honest-residue paragraph, to identify the
  blocker `A6` named in the round rule. It is a sibling, not a dependency of an eligible row.

KAM for area-preserving twist maps, Nekhoroshev stability (Arnold; Poeschel 1993), Arnold
diffusion, Weierstrass' extreme-value theorem, Hurewicz-Wallman and Engelking are **quoted, not
read**; nothing below rests on them. No float is used; every number in the child's program is an
exact `Fraction` or `int`.

## The exact remaining claim of the child

The child is `reduced`: its section-0 lemma is not provable as stated. Two statements are proved
in the leaf, Theorem A and Proposition B. They are the mechanical residue a ledger can split.
Theorem A, exact form:

> Fix exact scalars `C > 0`, integer `p >= 3`, `B >= 1`, `m > 0`. On a trip with radius
> `R = R_max,n` satisfying `1 <= R <= B`, put `eta_n = C R^-p`. If an orbit has at least `N0`
> such bounded trips, where `N0` is the least `N` with `N C B^-p > m/2`, then
> `sum_{n<=N0} eta_n > m/2`; hence no orbit with infinitely many bounded trips has
> `sum_n eta_n <= m/2` for any budget `m`.

Proposition B, exact form:

> For a real sequence `a_n` and `m > 0`, `a_n >= a_0 - m` for all `n` is equivalent to
> `a_0 - a_N <= m` for all `N`; and `sum_{n=0}^{N-1} |a_n - a_{n+1}| <= m/2` is a sufficient
> condition for it.

The `K*` clause of section 0, the "equivalently" clause of section 1 item 3, OS1, OS2 and the
corrected statement of section 6 are all DROPPED; no eligible row supplies them. The reading
that `eta_n` is an absolute per-trip bound depending only on `R_max,n` (HAND JOIN 1) is the
antecedent under which Theorem A is stated, and is itself DROPPED as a read join; it enters only
as the explicit hypothesis of Group A.

## Eligibility rule used

A piece is eligible only if it is one self-contained implication whose antecedents are explicit
scalar hypotheses and whose single step is finite algebra, order, substitution or
quotient/remainder. It must not need `A06`, `A15`, wave-integral composition, a cited
mathematical source, an unproved read-only join, external analysis, or numerical evidence. An
explicit hypothesis is never the desired conclusion. Weakening a conclusion or widening a bound
is not done. Each row is one step: `show` means `unknown(...)` with `given(...): return show(...)`.

Conventions. `R` is a positive exact scalar (a trip radius), `B >= 1`, `p` a positive integer,
`C > 0`, `m > 0`. `x = m/(2e)` and `N0 = floor(x) + 1` are the only floors. `eta_n` is the
per-trip scalar `C R^-p`. `a_n` is the abstract margin `V~(x_n)`; `d_n = a_n - a_{n+1}`.

## Eligible ledger

### Group P: positivity of the floor and the budget

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M1O-P1 | `C > 0`, `B >= 1`, `p >= 1` integer | `B^p >= 1` | `B >= 1` gives `B^p >= 1^p = 1` by monotonicity of a positive integer power |
| M1O-P2 | `C > 0`, `B^p > 0`, `e := C/B^p` | `e > 0` | quotient of two positives |
| M1O-P3 | `e > 0`, `m > 0` | `x := m/(2e) > 0` | numerator and denominator positive |

### Group A: Theorem A, the absolute per-trip floor and the budget

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M1O-A1 | `1 <= R <= B`, `p >= 1` integer | `R^p <= B^p` | `R <= B` under a monotone positive power |
| M1O-A2 | `0 < R^p <= B^p`, `C > 0` | `C/R^p >= C/B^p` | reciprocal reverses on positives, then multiply by `C > 0` |
| M1O-A3 | `eta = C/R^p`, `C/R^p >= C/B^p`, `e := C/B^p` | `eta >= e` | substitute `e` in the inequality |
| M1O-A4 | `x = m/(2e)`, `N0 = floor(x) + 1`, `e > 0` | `(N0-1) e <= m/2` | `floor(x) <= x`, multiply by `e > 0`, and `x e = m/2` |
| M1O-A5 | `x = m/(2e)`, `N0 = floor(x) + 1`, `e > 0` | `N0 e > m/2` | `x < floor(x) + 1 = N0`, multiply by `e > 0`, and `x e = m/2` |
| M1O-A6 | `m > 0`, `e > 0`, `x = m/(2e)`, `N0 = floor(x)+1` | `N0 >= 1` | `x > 0` gives `floor(x) >= 0` |
| M1O-A7 | `eta_1,...,eta_N >= e`, `e > 0`, `N >= N0` | `sum_{n=1}^{N} eta_n >= N0 e` | the first `N0` terms each contribute at least `e`, the rest are positive |
| M1O-A8 | `sum_{n=1}^{N} eta_n >= N0 e`, `N0 e > m/2` | `sum_{n=1}^{N} eta_n > m/2` | transitivity of `>=` through a strict `>` |
| M1O-A9 | `K` bounded trips, each `eta_n >= e > 0`, `e > 0`, `m > 0`, `N0 = floor(m/(2e))+1`, `K >= N0` | `sum_{n=1}^{K} eta_n > m/2` | apply A7 with `N=K` then A8 |
| M1O-A10 | count `K` of bounded trips, `eta_n >= e > 0`, `e > 0`, `m > 0`, `sum_{n<=K} eta_n <= m/2` | `K <= floor(m/(2e))` | if `K >= floor(m/(2e))+1`, A9 gives `sum > m/2`, contradiction |
| M1O-A11 | infinitely many bounded trips, each `eta_n >= e > 0`, `e > 0`, any `m > 0` | some `N` has `sum_{n<=N} eta_n > m/2` | take `N = floor(m/(2e))+1` bounded trips and apply A9 |

### Group B: Proposition B, telescoping and the sufficient condition

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M1O-B1 | reals `a_0,...,a_N` | `sum_{n=0}^{N-1} (a_n - a_{n+1}) = a_0 - a_N` | the telescoping sum cancels all inner terms |
| M1O-B2 | `a_0 - a_N <= m` | `a_N >= a_0 - m` | add `a_N - m` to both sides |
| M1O-B3 | `a_n >= a_0 - m` for all `n` | `a_0 - a_N <= m` for all `N` | substitute `n = N` and rearrange |
| M1O-B4 | `d_n = a_n - a_{n+1}`, `sum_{n=0}^{N-1} abs(d_n) <= m/2`, `m >= 0` | `a_0 - a_N <= m/2` | B1 then each term `<= abs(d_n)`, sum the bound |
| M1O-B5 | `a_0 - a_N <= m/2`, `0 <= m/2 <= m` | `a_0 - a_N <= m` | transitivity of `<=` |

## Coverage of every case of the child's claim

| Case of the child's claim | Eligible rows | What is still dropped |
|---|---|---|
| Section 0: compact forward-invariant `K*` in `K` minus `Z_delta`, margin `V~ >= u_min - m` | none | existence of `K*` (D-M1O-01), Weierstrass minimum (D-M1O-02), forward-invariance (D-M1O-01) |
| Section 1 item 1: "the eta clause adds nothing once `K*` exists" | none | compactness/continuity and the invariant orbit (D-M1O-02) |
| Section 1 item 2: eta cannot be the per-trip bound, bounded-return case | M1O-P1..P3, M1O-A1..A11 | the reading of `eta_n` as an absolute bound (D-M1O-04), the grid (D-M1O-05) |
| Section 2, `p = 3` grid (C in {1,2,1/3}, B 1..12, m in {1/10,1,7}) | none; the grid is a finite instance of A7/A9 | numerical evidence only (D-M1O-05) |
| Section 2, general `p >= 3` and all `C,B,m` | M1O-P1..P3, M1O-A1..A11 | the Archimedean step over arbitrary reals (D-M1O-06) is finite over rationals in A4/A5 |
| Section 2, "normal form does not rescue it" | none | normal-form remainders (D-M1O-07) |
| Section 3, telescoping `(i) <=> (ii)` | M1O-B1..B3 | none; this is the whole algebraic content |
| Section 3, sufficient condition `sum abs(losses) <= m/2` | M1O-B4, M1O-B5 | the loss/gain sign reading is DROPPED but the finite bound is B4 |
| Section 3, gains cancel losses / alternating blocks | none | block recursion and harmonic divergence (D-M1O-08) |
| Section 4, OS1: invariant circle or torus, KAM/twist | none | cited KAM/Nekhoroshev, `A06` barrier, external analysis (D-M1O-10) |
| Section 4, dimension count and non-separation | none | HAND JOIN 2 read join and cited dimension theory (D-M1O-12) |
| Section 5, OS2: rational start on `K*`, exact test | none | no known argument, external analysis (D-M1O-11) |
| Section 6, corrected statement (a)/(b) | none | (a) is OS1+OS2; (b) is convergence to an invariant set (D-M1O-13) |
| `m1o-no-summable-shortcut` counterexample and dichotomy | none | harmonic divergence and the realisability claim (D-M1O-09) |

No case of the child's claim is omitted: each has either an eligible row or a DROPPED entry, and
the two proved statements are fully decomposed.

## DROPPED (ineligible), with the exact reason

- **D-M1O-01. The `K*` clause and forward-invariance.** Section 0 asks for a compact
  `T`-forward-invariant `K*` in `K` minus `Z_delta` with `V~ >= u_min - m` on it. Existence is
  OS1; forward-invariance is the dynamical statement that `T(K*)` lies in `K*`. Ineligible:
  external analysis and an unproved read-only join. No eligible row derives it.
- **D-M1O-02. Weierstrass minimum and the "eta adds nothing" step.** "`V~` continuous and
  positive on compact `K*` has a positive minimum `m*`" is the extreme-value theorem, quoted not
  read; and the follow-on "the margin holds for all `n` with no eta" needs the orbit to stay in
  `K*`. Ineligible: cited source and external analysis.
- **D-M1O-03. Section 1 item 3, the "equivalently" clause.** "`V` is the margin and the minimum
  gap, `Z_delta` is the polar band, so a margin bound and distance from `Z_delta` are different
  conditions" is HAND JOIN 3, upgraded in `b4-m1-margin-a8` T-A by exact rational witnesses of all
  four sign pairs. Ineligible: unproved read-only join plus geometric witnesses. It is not an
  antecedent of any eligible row.
- **D-M1O-04. HAND JOIN 1: the reading of `eta_n`.** That `eta_n` is an absolute per-trip
  remainder bound depending on the trip only through `R_max,n <= B` is the task's own reading,
  asserted, not derived. Ineligible: unproved read-only join. It appears only as the explicit
  hypothesis "`eta_n = C R^-p` with `1 <= R <= B`" of Group A, never as a proved fact.
- **D-M1O-05. The finite grid and every float.** `bounded_trips_exhaust_any_eta_budget` loops
  over `C` in {1, 2, 1/3}, `B` in 1..12, `m` in {1/10, 1, 7}, and any `Decimal` or random run.
  Ineligible: numerical evidence; a finite grid decides nothing about all `C,B,m`.
- **D-M1O-06. The Archimedean step over arbitrary reals.** `budget_is_exhausted_for_every_budget`
  is a named `sorry` whose content is the Archimedean property of the reals. Over exact rationals
  this is the finite floor arithmetic of M1O-A4 to A6; the real-valued universal is external
  analysis and is not claimed.
- **D-M1O-07. Normal-form remainders.** Section 2's "replace delta by `C_k R^-(k+1)`, or
  `exp(-c R^a)`, still a positive constant on `R <= B`" is reasoning about normal forms to order
  `k`, quoted not derived. Ineligible: external analysis.
- **D-M1O-08. Gains cancel losses and the oscillating variant.** The block recursion of
  `m1o-no-summable-shortcut` section 4 (choose `N_j` with `b_j >= 2|S_{j-1}| + C`) and the
  non-necessity of `sum |losses| <= m/2` rest on divergence of the harmonic series and a
  hand-built block construction. Ineligible: external analysis. Only the finite triangle bound
  B4 is eligible.
- **D-M1O-09. `m1o-no-summable-shortcut` counterexample and dichotomy.** `R_n^3 = n + n0` with
  `d_n = -C/x_n`, `sum |d_n| = infinity`, the sharp dichotomy, and the named sorries
  `divergence_for_every_unbounded_growth_rate`, `sign_pattern_with_unbounded_oscillation`,
  `a_real_orbit_realises_a_divergent_member`. Ineligible: divergence of the harmonic series,
  external analysis, and an open realisability claim. None of it is needed by Group A.
- **D-M1O-10. OS1: an invariant compact set; KAM and twist.** The invariant circle of `T0` that
  persists for `T`, the twist-map theorem for the annulus, Nekhoroshev stability, Arnold
  diffusion, and the codimension-one crossing barrier the sibling calls `A6`. Ineligible: cited
  mathematical sources (Arnold; Poeschel 1993) quoted not read, `A06`, and external analysis.
  Program sorry `invariant_circle_exists_in_the_trip_map`.
- **D-M1O-11. OS2: the rational start on `K*`.** That a positive-measure KAM set can miss every
  rational point, and that an exact membership test exists, is stated with no argument and no
  repo file. Ineligible: external analysis; program sorry `exact_start_lies_on_such_a_set`.
- **D-M1O-12. HAND JOIN 2, the dimension count and non-separation.** `8 - 2 - 1 - 1 = 4`, the
  2-torus codimension `4 - 2 = 2`, and `separation_needs_codimension_one`. The bare integers are
  trivial; the assertion that the planar trip map has relative dimension 4 is a read join, and
  the separation conclusion also cites dimension theory (Hurewicz-Wallman, Engelking) quoted not
  read. Ineligible: unproved read-only join and cited sources. It supplies nothing to a proved
  row.
- **D-M1O-13. The corrected statement, options (a) and (b).** Option (a) is exactly OS1 and OS2.
  Option (b), a state-dependent loss `eta(x)` summable along `T^n x_0`, needs convergence of the
  orbit to an invariant set and a growth-rate statement for `R_n`. Ineligible: external analysis.
- **D-M1O-14. Real-orbit existence and the equal-mass remark.** Section 7's "a real orbit has
  trips with `R_max,n <= B` infinitely often" is not proved, and the equal-mass octupole remark
  belongs to a sibling leaf. Ineligible: external analysis and out of scope for this child.
- **D-M1O-15. `A06`, `A15`, wave-integral composition, and any integral or trigonometric atom.**
  Explicitly ineligible by the round rule. The child uses no definite integral, no symbolic
  trigonometry, and no wave averaging; no eligible row imports one. The nearest miss is the
  `A06` crossing barrier named in D-M1O-10.
- **D-M1O-16. Cited sources.** The KAM theorem, Nekhoroshev (Arnold; Poeschel 1993), Arnold
  diffusion, and the dimension-theory texts. Quoted, not read; nothing below rests on them.

## Boundary

This ledger is a mechanical decomposition, not a proof of the child. It proves no dynamical
fact: no invariant `K*`, no confinement, no margin transfer through an infinite orbit, no
membership of the rational start. Its eligible rows are exactly the finite algebra and order of
Theorem A (a per-trip positive floor and an Archimedean budget over exact rationals) and of
Proposition B (telescoping and the triangle bound). These two statements are the leaf's own
proved residue; the ledger does not add to them and does not close anything. `--sorries` on
`general_theorem.chem.py` is unchanged. No strict closure is claimed. No float and no source
enters.
