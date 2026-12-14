# m1-extract-o1: mechanical micro-ledger for child O1 under parent O

Date: 2026-12-14. Read-only extraction. This file adds no proof program and edits no existing
file. It does not close O1 and claims no strict closure.

Scope. Child **O1** of parent **O** in [`LEAF_B.md`](../../../LEAF_B.md): "An exact start and a
proposed infinite itinerary. Prove every chosen excursion returns safely and the intervening
times tend to infinity." The carrying leaf is
[`b4-o-oscillatory-a1-rational-start.md`](b4-o-oscillatory-a1-rational-start.md) and its program
[`b4-o-oscillatory-a1-rational-start.chem.py`](b4-o-oscillatory-a1-rational-start.chem.py). Read
also, and only for the blockers and the level arithmetic, the directly linked dependency
[`b4-o-oscillatory-cycle-rational-entry.md`](b4-o-oscillatory-cycle-rational-entry.md) and its
program: its Lemma L items 3-4 (the rational/multiquadratic level) and J-entry (the entry test).
No other leaf was opened. No paper was read.

Program facts used, confirmed by running it: `uv run chemlean` prints
`not finished (12 theorems; resting 5 on sorry, 9 on assumptions)`. `--sorries` names exactly
`nonzero_integer_is_at_least_one`, `no_integers_solve_P2_plus_R2_eq_3W2`,
`the_gauss_map_lowers_the_denominator`. None is discharged here. The linked program prints
`ok (7 theorems; resting 7 on assumptions)` and has no `sorry`.

## O1's exact remaining claim

The leaf makes the claim precise in section 2 and section 8. It is the single statement

> **(S)** There is a rule set `N`, defined by finitely many rational polynomial inequalities in
> the section `{R = S1, R' > 0}`, with `N cap Q^n != empty` at `t* = 0`, and with (N1)-(N5),
> `lambda > 1`, `T0 >= 3/2`.

The wider entry form is

> **(S')** There are rational `x0`, a rule set `N`, and a certified rational `t* >= 0` with
> `phi_{t*}(x0) in N`.

The leaf assembles O1's returns and times from (E) = (a rule with (N1)-(N5), `lambda > 1`,
`T0 >= 3/2`, entry `x0 in N`) by Theorem A of the linked ledger; the only missing inputs are
`x0` and `N`. So O1's remaining claim decomposes into:

1. an exact rational start `x0`, with its level arithmetic (Lemma L);
2. a first-return rule set `N` containing `x0` (the open core r44);
3. every chosen excursion returns safely (infinitely many returns, all gaps `>= d`);
4. the intervening times tend to infinity (no Zeno).

Pieces 1-2 are the rational-start core; piece 3 is dynamics; piece 4 has an exact arithmetic
fragment. The eligible rows below are only the mechanical fragments of 1 and 4 and the
pointwise peak arithmetic that the shared assembly carries. They do not prove 3 or the
existence in 1-2.

## Rule used

Eligible: one self-contained implication over rational (or real) scalars, with exact
antecedents and **one** proof step: a substitution, a rearrangement, a sign division, an
addition of two inequalities, or a quotient/remainder identity. A geometric or scalar fact is
admitted only as an exact antecedent, never as a conclusion. Dropped: anything needing A06,
A15, wave-integral composition, a cited mathematical source, an unproved read-only join,
external analysis, or numerical evidence. No desired conclusion is placed among a row's
hypotheses.

Legend. **CHECKED** = the target program proves the row in this exact form. **CHECKED(dep)** =
the linked dependency program proves it. **CHECKABLE** = follows from the named row by the
stated one step. Every row has exact fields; no row uses a float.

## Coverage of O1's claim

| Case of O1 | Eligible rows | Dropped pieces |
| --- | --- | --- |
| Exact rational start `x0`: rational level `L(x0)` and the root form of the potential | O1-01, O1-02, O1-03 | O1-D01 (the witness), O1-D03 (entry sign test), O1-D04 (field membership), O1-D05 (`(S')`) |
| First-return rule set `N` with (N1)-(N5) and `x0 in N` | none | O1-D02, O1-D03, O1-D16 |
| Every chosen excursion returns safely (returns to the section, gaps `>= d`) | none | O1-D06, O1-D16 |
| Intervening times tend to infinity (no Zeno) | O1-04, O1-05, O1-06, O1-07, O1-08 | O1-D07, O1-D08 |
| Peak lower bounds carried by the shared assembly (O2-facing) | O1-09, O1-10, O1-11 | O1-D09 |
| Arithmetic levers and rejected-route probes | O1-12, O1-13, O1-14 | O1-D10, O1-D11, O1-D12, O1-D13 |
| Soft/structural no-gos and read joins | none | O1-D14, O1-D15, O1-D16, O1-D17 |
| Numerical evidence (none used) | none | O1-D18 |

## Eligible micro-obligations

### (A) level arithmetic of a rational start (Lemma L)

| id | deps | exact hypotheses | exact conclusion | one proof step | status / source |
| --- | --- | --- | --- | --- | --- |
| O1-01 | none | `q > 0`, `s > 0`, `x = p1/q`, `y = p2/q`, `vx = r1/s`, `vy = r2/s` | `x vy - y vx = (p1 r2 - p2 r1)/(q s)` | substitute and combine over `q s`: `(p1/q)(r2/s) - (p2/q)(r1/s) = (p1 r2 - p2 r1)/(q s)` | CHECKED(dep) `angular_momentum_of_a_rational_state_is_rational` |
| O1-02 | none | `r > 0`, `r^2 = q` | `1/r = r/q` | multiply numerator and denominator by `r`: `1/r = r/r^2 = r/q` | CHECKED(dep) `the_potential_term_is_a_rational_multiple_of_a_root` |
| O1-03 | none | `r > 0`, `r^2 = q` | `(1/r)^2 = 1/q` | square O1-02: `(r/q)^2 = r^2/q^2 = q/q^2 = 1/q` | CHECKED(dep) `the_squared_potential_form_is_rational` |

The conclusion of O1-01 is "the planar one-body angular-momentum contribution is rational". The
sum over bodies with rational masses is rational; that finite sum is not a separate row. O1-02
and O1-03 give the shape `G m_i m_j / r_ij = (G m_i m_j / q_ij) root(q_ij)`; the conclusion that
`E(x0)` lies in the multiquadratic field is dropped (O1-D04), because it needs the independence
of distinct square roots (leaf a1, read but not re-proved).

### (B) no-Zeno arithmetic (the positive O1 fragment)

| id | deps | exact hypotheses | exact conclusion | one proof step | status / source |
| --- | --- | --- | --- | --- | --- |
| O1-04 | none | `mu > 4/3`, `lam = 3 mu / 4` | `lam > 1` | multiply `mu > 4/3` by `3/4 > 0`: `lam = 3 mu/4 > 3(4/3)/4 = 1` | CHECKABLE (`exact`; leaf section 2 and 6) |
| O1-05 | O1-04 | `S1 > 0`, `lam > 1`, `s = (3/2) S1 (lam - 1)` | `s > 0` | `lam - 1 > 0`; a product of positives times `3/2 > 0` is positive | CHECKABLE (`exact`) |
| O1-06 | none | `S1` real, `c = 5 S1^2` | `c >= 0` | `S1^2 >= 0`; multiply by `5 > 0` | CHECKABLE (`exact`) |
| O1-07 | none | `s > 0`, `c >= 0`, `k >= 1`, `s (k - 1) >= 2 (c + 1)` | `(s/2)(k^2 - k) - c k >= k` | factor `k[(s/2)(k-1) - c]`; divide the side condition by `2` to get `(s/2)(k-1) >= c+1`, so the bracket is `>= 1`, and `k >= 1 > 0` | CHECKED (`return_times_exceed_any_bound`) |
| O1-08 | O1-07 | `s > 0`, `c >= 0`, `k >= 1`, `s (k - 1) >= 2 (c + 1)`, `t_k = t* + (s/2)(k^2 - k) - c k`, `t* >= 0` | `t_k >= k` | O1-07 bounds the subtracted expression below by `k`; add `t* >= 0` and substitute the definition of `t_k` | CHECKABLE from O1-07 |

O1-08 carries `t_k = t* + (s/2)(k^2 - k) - c k` as a definitional antecedent. That identity is
the assembly's lower bound, not the claimed conclusion. The actual recursion
`t_k = t* + sum_{i<k} tau_i` and the limit `t_k -> infinity` are dropped (O1-D07). O1-04 uses
the leaf's own value `lam = 3 mu/4`; the leaf derives it from the window and `mu > 4/3`.

### (C) peak-window arithmetic (shared assembly, O2-facing)

| id | deps | exact hypotheses | exact conclusion | one proof step | status / source |
| --- | --- | --- | --- | --- | --- |
| O1-09 | none | `beta > 0`, `beta M >= 3/4` | `M >= 3/(4 beta)` | divide both sides by `beta > 0` | CHECKED (`the_peak_is_at_least_three_quarters_over_the_binding`) |
| O1-10 | none | `M > 0`, `mu > 1`, `M' >= mu M` | `M' > M` | `mu > 1` and `M > 0` give `mu M > M`; transitivity with `M' >= mu M` | CHECKED (`a_growing_ratio_forces_the_peaks_up`) |
| O1-11 | none | `S1 >= 1`, `lam > 1`, `a >= 0`, `S1 (lam - 1) j >= B + a` | `S1 (1 + (lam - 1) j) - a > B` | expand and lower-bound: `S1 + S1(lam-1)j - a >= S1 + B + a - a = S1 + B >= 1 + B > B` | CHECKED (`the_peak_bound_passes_any_target`) |

These rows are the exact pointwise content of the assembly's peak bound
`L_j = S1 (1 + j(lam - 1)) - a`. They are listed here because the leaf's Theorem A is stated
jointly for O1-O3; the limit "a subsequence of peaks diverges" belongs to O2's leaf
(`b4-o-oscillatory-a5-peak-divergence`) and is dropped as O1-D09.

### (D) auxiliary arithmetic carried by the same program

| id | deps | exact hypotheses | exact conclusion | one proof step | status / source |
| --- | --- | --- | --- | --- | --- |
| O1-12 | none | `b > 0`, `q > 0`, `(a q - b p)^2 >= 1` | `((a/b - p/q)(b q))^2 >= 1` | clear denominators: `(a/b - p/q)(b q) = a q - b p`; substitute | CHECKED (`distinct_fractions_are_far_apart`) |
| O1-13 | none | `Bq > 1`, `xx Bq = xx + mm` | `xx = mm/(Bq - 1)` | `xx(Bq - 1) = mm`; `Bq - 1 > 0`; divide | CHECKED (`a_periodic_point_of_an_expanding_map_is_rational`) |
| O1-14 | none | `x = p/q`, `y = r/s`, `q > 0`, `s > 0` | `(p s)^2 + (r q)^2 = (x^2 + y^2)(q s)^2` | substitute and expand: `(p/q)^2 (q s)^2 = (p s)^2` and `(r/s)^2 (q s)^2 = (r q)^2` | CHECKED (`a_rational_solution_of_x2_plus_y2_eq_3_clears_to_integers`) |

These three rows are the exact algebra of the leaf's rejected-route probes (Prop. 3.1 and Prop.
4.1). They are not cases of O1's positive claim and prove no dynamics; they are listed because
they are self-contained and the leaf's program checks them. The probes' conclusions beyond
these identities are dropped (O1-D11 to O1-D13).

## What the rows cover, and what they do not

- **No row produces `x0` or `N`.** The open core r44 is O1-D01 plus O1-D02. O1 remains open.
- **No row proves a return or a gap floor.** "Every chosen excursion returns safely" is
  O1-D06, an assembly from the rule set; no elementary row supplies it.
- **The only positive O1 fragment is no-Zeno.** O1-04 to O1-08 turn the side condition
  `s(k-1) >= 2(c+1)` into the per-index floor `t_k >= k`. The step from that floor to
  "the times tend to infinity" is a limit statement, dropped (O1-D07), and the existence of
  `k` satisfying the side condition with the actual `S1, lam` is dropped (O1-D08).
- **O1-01 to O1-03 are the level arithmetic only.** They show a rational state has rational
  angular momentum and that `1/r_ij` is a rational multiple of `root(q_ij)`. They do not show
  `E(x0)` lies in a multiquadratic field, and they do not decide `x0 in N`.
- **O1-09 to O1-11 are pointwise peak bounds**, not a divergence statement.

## Dropped pieces, and why each is ineligible

- **O1-D01 — the rational witness `x0`.** No rational start is decided anywhere in the repo
  (the leaf's section 8; o7; `B-NONH-AUDIT.md` section 9). An existence witness is not a
  conditional implication; finding one is external analysis or the open decision itself.
- **O1-D02 — the first-return rule set `N` with (N1)-(N5), `lambda > 1`, `T0 >= 3/2`, and
  `x0 in N`.** Requires the QE oracle a6, the validated enclosure a7, the checker soundness
  `CS` (J-CS), the ODE substrate Q1-Q4, and J-assembly. Unproved read-only joins plus external
  analysis.
- **O1-D03 — the entry test `x0 in N` as a finite sign test** at the multiquadratic level
  (J-entry). Requires the independence of distinct square roots (a1, read) and the a2-a4 sign
  tower (named, not opened). An unproved read-only join; the sign decision over radical towers
  is not a finite rational-algebra step. Only the clearing identities O1-01 to O1-03 are
  eligible.
- **O1-D04 — `E(x0)` lies in `Q(root(s_1), ..., root(s_k))`, `k <= 3`.** Field membership plus
  the linear independence of distinct squarefree radicals. Read-only algebraic dependency and
  external field theory. Only the two finite identities O1-02 and O1-03 are admitted.
- **O1-D05 — the wider entry `(S')`:** `phi_{t*}(x0) in N` at a certified rational `t* > 0`,
  and the initial-segment safety `[0, t*]` (every gap `>= d`, the flow defined). No leaf
  supplies the segment; whole-segment dynamics and external analysis. It is not O1's clean case
  `(S)`.
- **O1-D06 — O1's safe-return conclusion:** infinitely many returns to `{R = S1}` with every
  gap `>= d` for all `t >= 0` (assembly Theorem A item 1). Requires
  `r2-g8-o-finite-cycle-rule` Theorem 1 items 1-5 (J-assembly), the clearance (N2), the flow
  group law, and `CS`. Unproved read-only joins and external dynamics.
- **O1-D07 — the time recursion and the limit.** The identity `t_k = t* + sum_{i<k} tau_i`
  built from the actual flow, and the conclusion "for every bound some `t_k` exceeds it"
  (`t_k -> infinity`). The recursion is a join; the limit/quantifier upgrade is external
  analysis. Only the pointwise inequalities O1-07 and O1-08 are eligible.
- **O1-D08 — eventual satisfaction of the no-Zeno side condition.** The existence of `k` with
  `s(k-1) >= 2(c+1)` from `s > 0`, `c >= 0`, and the actual `S1, lam` of the rule set. Needs an
  Archimedean/ceiling selection (no current chemlean construct) and depends on O1-D02. Only the
  positivity of `s, c` (O1-05, O1-06) and the conditional inequality (O1-07) are eligible.
- **O1-D09 — peak divergence as a limit statement.** "For every bound some return peak exceeds
  it" requires selecting the trip index `j`, identifying the peak with the rule-set lower bound,
  and the assembly. External analysis; also O2's claim, not O1's. The pointwise window, ratio,
  and target rows O1-09 to O1-11 are eligible.
- **O1-D10 — integrality `nonzero_integer_is_at_least_one`:** a nonzero whole number has square
  at least `1`, used to turn `a q != b p` into `(a q - b p)^2 >= 1`. chemlean has no
  integer/discreteness term former; the leaf itself carries it as a named `sorry` (program line
  117). Not a rational-algebra identity.
- **O1-D11 — `no_integers_solve_P2_plus_R2_eq_3W2`:** no nonzero integers with
  `P^2 + R^2 = 3 W^2`. Requires an infinite descent (equivalently Fermat for the prime `3 mod
  4`), a cited mathematical source in the leaf; not one finite step. Named `sorry`, program
  line 182.
- **O1-D12 — Proposition 3.1's no-go conclusion.** The circle `x^2 + y^2 = 3` has no rational
  point, so a `Q`-defined semialgebraic set need not contain a rational point. Depends on
  O1-D11; a meta-result about a rejected route, not an obligation of O1's claim. Only the
  clearing identity O1-14 is eligible.
- **O1-D13 — Proposition 4.1's model conclusions beyond one step.** "An eventually periodic
  itinerary gives a rational point, so an infinite/non-periodic itinerary gives an irrational
  point" (base expansion and its uniqueness) and the Gauss branch
  `the_gauss_map_lowers_the_denominator` (floor map, denominator descent; cites Lagrange).
  External analysis and a cited source; named `sorry`, program line 213. Only O1-13's one-step
  algebra is eligible.
- **O1-D14 — Proposition 4.2 (the transfer fails).** The coding is only a continuous
  semiconjugacy; the one-sided conjugacy is impossible; distortion is unbounded at the
  parabolic boundary. A structural no-go that uses the real-shift joins J-loop, J-N, J-dur,
  J-cov, J-hyp. No elementary implication.
- **O1-D15 — Proposition 5.1 (measure, dimension, category are blind).** Cited sources o7
  Lemma 1 and `r2-g9-t3-rational-points-on-thin-sets` Theorem C; external measure and category
  theory. No finite step.
- **O1-D16 — every read-only join named by the leaf.** J-entry, J-CS, J-loop, J-N, J-dur,
  J-cov, J-hyp, J-143, J-force, and (from the linked ledger) J-assembly, J-null, J-level. Any
  conclusion that needs one of these is ineligible here.
- **O1-D17 — the correction C2 and J-null.** The counting step
  `boxes_cannot_be_full_dimensional` (`mu <= q v`, `n >= q + 1`, `v > 0` give `n v > mu`) is
  elementary, but its use needs the flux-measure nullness of a growth rule set (FIN, MEAS, INJ;
  `r2-g8-o-rational-start-in-N` Theorem 1). An unproved read-only join plus measure theory, and
  a correction about `N`'s dimension rather than an obligation of O1's claim.
- **O1-D18 — numerical evidence.** The leaf uses no float. Any numerical bracket of returns,
  peaks, or entry would be a guess, not a proof.

## What remains

O1 stays open. The unproved core is r44 (O1-D01 plus O1-D02): one rational `x0` in a first-return
null semialgebraic invariant set carrying a binding contraction `mu > 4/3`. The eligible rows
are the level arithmetic O1-01 to O1-03, the no-Zeno floor O1-04 to O1-08, the pointwise peak
bounds O1-09 to O1-11, and the probe algebra O1-12 to O1-14. None is a closure, and no strict
closure is claimed. The three named `sorry`s of the carrying program remain open.
