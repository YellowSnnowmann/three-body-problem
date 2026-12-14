# m1-extract-s1-averaging-remainder-many-revolutions: mechanical micro-ledger for child s1-averaging-remainder-many-revolutions under parent S1

Date: 2026-12-14. Read-only extraction. This file adds no proof program and edits no existing
file. It does not close the child and claims no strict closure.

Scope. Child **s1-averaging-remainder-many-revolutions** of parent **S1** in
[`LEAF_B.md`](../../LEAF_B.md) ("Inner passages during an excursion"; leaf index
[`README.md`](README.md) under "S1. Exterior launch"). Carrying leaf
[`s1-averaging-remainder-many-revolutions.md`](s1-averaging-remainder-many-revolutions.md) and
program
[`s1-averaging-remainder-many-revolutions.chem.py`](s1-averaging-remainder-many-revolutions.chem.py).
Read also, and only for the constants and the force bounds that the leaf quotes, the directly
linked dependency
[`s1-tidal-force-and-potential-bounds-general.md`](s1-tidal-force-and-potential-bounds-general.md)
(sections 1 and 3-4, the bounds `|T| <= C1 r/R^3`, `|T - T0| <= C2 r^2/R^4`, the Kepler
acceleration). No other leaf was opened. No paper was read.

Program facts used, confirmed by running it: `uv run chemlean --sorries` prints
`not finished (8 theorems; resting 2 on sorry, 2 on assumptions)`. `--sorries` names exactly
`analysis_steps` and `outer_arc_perturbation_join`. Neither is discharged here. The six other
theorems are scalar algebra and pass with no `sorry`.

## The child's exact remaining claim

The leaf states one theorem and one corollary (sections 3, 6, 7).

> **(T)** Under (K) the inner pair stays in `K` (`a_lo <= a <= a_hi`, `0 <= e <= 1-delta`),
> (R) `R(t) >= S >= S0 = 4 a_hi`, (V) `|V|^2 <= K_V/R`, (I) `I_4 := int_0^T dt/R^4 <= K_I
> S^(-5/2)`, there is `C`, depending only on the masses, `a_lo, a_hi, delta, K_V, K_I`, with
> `|Delta s - A| <= C S^(-5/2)`.

The proof writes `Delta s - A = int B[g] dt + int q x F1 dt` and bounds the octupole term, the
boundary term, the weight-variation term and the perturbed-flow term. It needs the analytic
`W`-primitive (section 5) and one integration by parts (the two named `sorry`s). The corollary
gives (I) in two cases: (i) a capped duration `T <= 2 pi C' S^(3/2)/n_lo`; (ii) one exact Kepler
excursion with `S m_tot >= 2 h^2`.

The eligible rows below are the finite scalar and order fragments: the admitted-set arithmetic,
the eccentric-anomaly moment algebra, the cap arithmetic, the Kepler-clock scalar chain, and the
order chain that turns the four term bounds and `I_4 <= K_I S^(-5/2)` into `C S^(-5/2)`. They do
**not** prove (T). The `W` primitive, the integration by parts, the passage from a pointwise
bound to an integral, the true-outer-arc joins and the drift that keeps `K` are all dropped, with
reasons.

## Rule used

Eligible: one self-contained implication over real scalars or rational functions, with exact
antecedents and **one** proof step: a substitution, a rearrangement, a sign division, an
addition of two inequalities, a power/order monotonicity, or a quotient/remainder identity. A
scalar or geometric fact enters only as an exact antecedent, never as a conclusion. Dropped:
anything needing A06, A15, wave-integral composition, a cited mathematical source, an unproved
read-only join, external analysis (smoothness, compactness, integration, integration by parts,
limits, nonvanishing), or numerical evidence. No desired conclusion is placed among a row's
hypotheses.

Half-integer powers. To keep every row polynomial, let `u` be a positive unknown standing for
`S^(-1/2)`. Then `S^(-2) = u^4`, `S^(-3) = u^6`, `S^(-4) = u^8`, `S^(-5/2) = u^5`,
`S^(-9/2) = u^9`, and `S >= 1` is `0 < u <= 1`. A row written in `u` is the same inequality as
the leaf's, with the substitution made explicit. `sqrt(S) = 1/u`.

Legend. **CHECKED** = the carrying program already proves the row in this exact form.
**CHECKED(dep)** = the linked dependency program proves it. **CHECKABLE** = follows by the named
one step from the stated antecedents, using a current chemlean construct (`show`, `exact`,
`given`, `sqrt`). Every row has exact fields; no row uses a float.

## Coverage of the child's claim

| Case of the child | Eligible rows | Dropped pieces |
| --- | --- | --- |
| (K) admitted-set scalar arithmetic, incl. `e=0` and `e=1-delta` | S1AR-01, S1AR-02, S1AR-03, S1AR-04 | S1AR-D16 (Kepler `r <= a(1+e)`, `s != 0`) |
| Averaged tensor `Mbar` and its `e -> 0` smoothness (section 2) | S1AR-05, S1AR-06, S1AR-07, S1AR-08 | S1AR-D01, S1AR-D02, S1AR-D14 |
| (T) term 1, the octupole remainder | S1AR-09, S1AR-10, S1AR-11 | S1AR-D15 (pointwise-to-integral) |
| (T) term 2, boundary | S1AR-12, S1AR-13 | S1AR-D06, S1AR-D15 |
| (T) term 2, weight variation | S1AR-14, S1AR-15 | S1AR-D06, S1AR-D15 |
| (T) term 2, perturbed flow | S1AR-16, S1AR-17 | S1AR-D06, S1AR-D15 |
| (T) final addition of the four terms | S1AR-18 | S1AR-D06, S1AR-D07 |
| Corollary (i), capped duration | S1AR-19 | S1AR-D15 |
| Corollary (ii), Kepler excursion clock | S1AR-20, S1AR-21, S1AR-22, S1AR-23, S1AR-24 | S1AR-D07, S1AR-D13, S1AR-D15, S1AR-D17 |
| Frozen-element variant, case (i) and (ii) | none | S1AR-D09 |
| Resonance / no small denominator (section 4) | none | S1AR-D12, S1AR-D18 |
| Hyperbolic escape `v_inf > 0` | none | S1AR-D13 |
| `W` bounded / explicit `C_W, C_W'` (section 5, sub-lemma 1) | none | S1AR-D06, S1AR-D10 |
| `outer_clock_general_masses` (sub-lemma 2) | none | S1AR-D07, S1AR-D11 |
| `keep_in_K` drift (sub-lemma 3, H3) | none | S1AR-D08 |
| Float evidence (section 8) | none | S1AR-D05 |

## Eligible micro-obligations

### (A) admitted-set scalar arithmetic

| id | deps | exact hypotheses | exact conclusion | one proof step | status |
| --- | --- | --- | --- | --- | --- |
| S1AR-01 | none | `a >= a_lo > 0`, `e <= 1 - delta`, `delta > 0` | `a (1 - e) >= delta * a_lo > 0` | `1 - e >= delta > 0`; multiply `a >= a_lo > 0` by `delta > 0` | CHECKABLE (`given`, `show`) |
| S1AR-02 | none | `0 <= a <= a_hi`, `e <= 1` | `a (1 + e) <= 2 * a_hi` | `1 + e <= 2`; multiply by `a >= 0` and `a <= a_hi` | CHECKABLE (`show`) |
| S1AR-03 | none | `R >= 4 * a_hi`, `r <= 2 * a_hi` | `r <= R / 2` | `2 a_hi <= R/2` iff `4 a_hi <= R`; chain | CHECKABLE (`show`) |
| S1AR-04 | none | `0 < delta < 1` | `0 < 1 - delta < 1` | subtract from `0 < delta < 1`; this puts both `e = 0` and `e = 1 - delta` inside `K` | CHECKABLE (`show`) |

The settings of section 1 give `p_lo = delta a_lo` (S1AR-01) and `r <= 2 a_hi` (S1AR-02 with the
read join dropped, S1AR-D16), and `S0 = 4 a_hi` gives `r <= R/2` (S1AR-03). S1AR-04 states that
the boundary eccentricities are not excluded.

### (B) eccentric-anomaly moments and the `e -> 0` identity (section 2)

| id | deps | exact hypotheses | exact conclusion | one proof step | status |
| --- | --- | --- | --- | --- | --- |
| S1AR-05 | none | `c2 = 1/2` (the mean `<cos^2 E>`) | `<(cos E - e)^2 (1 - e cos E)> = 1/2 + 2 e^2` | expand; keep `c2 + e^2 + 2 e^2 c2`; `<cos E> = <cos^3 E> = 0`; set `c2 = 1/2` | CHECKED `moment_along_periapsis_axis` |
| S1AR-06 | none | `<sin^2 E> = 1/2`, `<sin^2 E cos E> = 0` | `<(1 - e^2) sin^2 E (1 - e cos E)> = (1 - e^2)/2` | substitute the two means | CHECKED `moment_along_perpendicular_axis` |
| S1AR-07 | none | `<sin E cos E> = 0`, `<sin E cos^2 E> = 0` | the mixed moment is `0` | `0 - e * 0 = 0` | CHECKED `mixed_moment_is_zero` |
| S1AR-08 | none | `e` real | `(1/2 + 2 e^2) - (1 - e^2)/2 = (5/2) e^2` | expand and collect in `e^2`; no division by `e`, so `e = 0` is included | CHECKED `tensor_form_has_no_singularity_at_zero_eccentricity` |

S1AR-05 to S1AR-08 are the exact scalar content of `Mbar = (a^2/2)[(1-e^2)P + 5 b b^T]`. The
assembly of the tensor from these diagonal moments, and that they are time means of the Kepler
orbit, are read joins (S1AR-D02).

### (C) octupole remainder: pointwise factor chain

| id | deps | exact hypotheses | exact conclusion | one proof step | status |
| --- | --- | --- | --- | --- | --- |
| S1AR-09 | none | `0 <= r <= 2 * a_hi`, `a_hi >= 0` | `r^3 <= 8 * a_hi^3` | cube the nonnegative bound `r <= 2 a_hi` | CHECKABLE (`show`) |
| S1AR-10 | none | `|q x F1| <= r |F1|`, `|F1| <= C2 r^2 / R^4`, `r >= 0`, `R > 0` | `|q x F1| <= C2 r^3 / R^4` | substitute: `r |F1| <= r * C2 r^2 / R^4 = C2 r^3 / R^4` | CHECKABLE (`show`) |
| S1AR-11 | S1AR-09, S1AR-10 | `0 <= I_4 <= K_I u^5`, `a_hi >= 0`, `C2 >= 0` | `8 a_hi^3 C2 I_4 <= 8 a_hi^3 C2 K_I u^5` | multiply `I_4 <= K_I u^5` by the nonnegative factor `8 a_hi^3 C2` | CHECKABLE (`show`) |

S1AR-09 and S1AR-10 give `|q x F1| <= 8 a_hi^3 C2 / R^4` pointwise; S1AR-11 is the scalar tail
once the pointwise bound is integrated against `I_4`. The integration is dropped (S1AR-D15).

### (D) boundary, weight-variation and perturbed-flow scalar chains (section 7)

| id | deps | exact hypotheses | exact conclusion | one proof step | status |
| --- | --- | --- | --- | --- | --- |
| S1AR-12 | none | `R >= S > 0` (`S^(-3) = u^6`) | `R^(-3) <= u^6` | `R^(-3) <= S^(-3)` from `R >= S`; substitute `S^(-3) = u^6` | CHECKED `weight_exponents_are_dominated_by_the_fourth_power` (part) |
| S1AR-13 | none | `0 < u <= 1` | `u^6 <= u^5` | `u^6 / u^5 = u <= 1`; multiply by `u^5 > 0` | CHECKED `weight_exponents_are_dominated_by_the_fourth_power` (part) |
| S1AR-14 | none | `R >= S > 0` (`S^(-1/2) = u`) | `R^(-9/2) <= u * R^(-4)` | `R^(-9/2) = R^(-1/2) R^(-4) <= S^(-1/2) R^(-4) = u R^(-4)` | CHECKABLE (`show`) |
| S1AR-15 | S1AR-13 | `0 <= I_4 <= K_I u^5`, `0 < u <= 1` | `u I_4 <= K_I u^5` | `u I_4 <= u K_I u^5 = K_I u^6 <= K_I u^5` | CHECKABLE (`show`) |
| S1AR-16 | none | `R >= S > 0` (`S^(-2) = u^4`) | `R^(-6) <= u^4 R^(-4)` | `R^(-6) = R^(-2) R^(-4) <= S^(-2) R^(-4) = u^4 R^(-4)` | CHECKED `weight_exponents_are_dominated_by_the_fourth_power` (part) |
| S1AR-17 | S1AR-13 | `0 <= I_4 <= K_I u^5`, `0 < u <= 1` | `u^4 I_4 <= K_I u^5` | `u^4 I_4 <= u^4 K_I u^5 = K_I u^9 <= K_I u^5` | CHECKABLE (`show`) |
| S1AR-18 | S1AR-13 | `0 < u <= 1`, `0 <= I_4 <= K_I u^5`, `A, B, C >= 0` | `A u^6 + B u^9 + I_4 <= (A + B + K_I) u^5` | `u^6 <= u^5` and `u^9 <= u^5`; add `I_4 <= K_I u^5` and the nonnegative multiples | CHECKABLE (`show`) |

S1AR-12 and S1AR-13 are the two halves of `|B[W]| <= 3 m3 C_W R^(-3) <= C u^5`. S1AR-14 and
S1AR-15 give `int |B'| |W| dt <= C C_W u I_4 <= C u^5`. S1AR-16 and S1AR-17 give
`int |B[D_u W . F]| dt <= C u^4 I_4 <= C u^5`. S1AR-18 is the final addition of the four term
bounds, with `I_4` the fourth. In every case the integral monotonicity and the bounds
`|W| <= C_W`, `|B'| <= C R^(-9/2)`, `|B[D_u W . F]| <= C R^(-6)` are taken as antecedents and
their derivation is dropped (S1AR-D06, S1AR-D15).

### (E) corollary (i), capped duration

| id | deps | exact hypotheses | exact conclusion | one proof step | status |
| --- | --- | --- | --- | --- | --- |
| S1AR-19 | none | `C' > 0`, `n_lo > 0`, `T >= 0`, `T <= 2 pi C' / (n_lo u^3)` (`S^(3/2) = u^(-3)`), `I_4 <= T u^8` (`S^(-4) = u^8`) | `I_4 <= (2 pi C' / n_lo) u^5` | substitute the `T` bound into `I_4 <= T u^8`: `u^(-3) * u^8 = u^5` | CHECKABLE (`show`) |

S1AR-19 is the leaf's `I_4 <= T S^(-4) <= 2 pi C' n_lo^(-1) S^(-5/2)`. The comparison
`I_4 <= T S^(-4)` from `R >= S` is an integral monotonicity, dropped (S1AR-D15); it enters as an
antecedent.

### (F) corollary (ii), the Kepler-excursion clock

| id | deps | exact hypotheses | exact conclusion | one proof step | status |
| --- | --- | --- | --- | --- | --- |
| S1AR-20 | none | `m > 0`, `h2 >= 0`, `R >= S`, `S > 0`, `S m >= 2 h2` | `2 h2 <= m R` (so `h^2/R^3 <= m/(2 R^2)` and `w' = -R'' >= m/(2 R^2) > 0`) | `m R >= m S >= 2 h2` | CHECKED `outer_radial_acceleration_is_positive` |
| S1AR-21 | none | `|w(T)| <= |V(T)| <= sqrt(K_V/S)`, `|w(0)| <= |V(0)| <= sqrt(K_V/S)`, `K_V >= 0` | `w(T) - w(0) <= 2 sqrt(K_V/S)` | `w(T) - w(0) <= |w(T)| + |w(0)| <= 2 sqrt(K_V/S)` | CHECKABLE (`show`, `sqrt`) |
| S1AR-22 | S1AR-21 | `m > 0`, `A <= 2 sqrt(K_V/S)` | `(2/m) A <= (4/m) sqrt(K_V/S)` | multiply by `2/m > 0` | CHECKABLE (`show`) |
| S1AR-23 | none | `R >= S > 0` | `R^(-4) <= S^(-2) R^(-2)` | multiply `R^(-2) > 0` out: equivalent to `R^(-2) <= S^(-2)`, i.e. `S^2 <= R^2` | CHECKABLE (`show`) |
| S1AR-24 | S1AR-23 | `I_4 <= S^(-2) I_2`, `I_2 <= (4 sqrt(K_V)/m) S^(-1/2)`, `S > 0` (`u = S^(-1/2)`) | `I_4 <= (4 sqrt(K_V)/m) u^5` | substitute `I_2` into `I_4 <= S^(-2) I_2`; `S^(-2) S^(-1/2) = S^(-5/2) = u^5` | CHECKABLE (`show`) |

S1AR-20 is the chemlean theorem for the radial acceleration. S1AR-21 and S1AR-22 give the clock
bound `int dt/R^2 <= (2/m)(w(T)-w(0)) <= (4/m) sqrt(K_V/S)`. S1AR-23 is the pointwise order
`R^(-4) <= S^(-2) R^(-2)`. S1AR-24 is `I_4 <= S^(-2) int dt/R^2 <= (4 sqrt(K_V)/m) S^(-5/2)`.
The Kepler equation `R'' = -m/R^2 + h^2/R^3` identification and both integral monotonicity
passages are dropped (S1AR-D17, S1AR-D15).

## What the rows cover, and what they do not

- **No row proves (T).** The identity `Delta s - A = int B[g] dt + int q x F1 dt`, the primitive
  `W` with `L W = g`, and the integration by parts are the two named `sorry`s. They are dropped
  (S1AR-D06, S1AR-D07). No row supplies `C`.
- **The rows are the finite algebra inside (T) and its corollary.** S1AR-01 to S1AR-04 are the
  admitted-set arithmetic; S1AR-05 to S1AR-08 the moment algebra; S1AR-09 to S1AR-18 the order
  chain from the four terms to `C S^(-5/2)`; S1AR-19 the cap; S1AR-20 to S1AR-24 the Kepler
  clock.
- **No row proves a physical inequality about the orbit.** Every orbit-level fact
  (`r <= a(1+e)`, `R'' = -m/R^2 + h^2/R^3`, `|V|^2 <= K_V/R` on the true arc, `|W| <= C_W`,
  `|B'| <= C R^(-9/2)`) enters only as an explicit antecedent or is dropped.
- **No row is a closure.** S1 remains open; no strict closure is claimed.

## Dropped pieces, and why each is ineligible

- **S1AR-D01 — J1 / J2, the eccentric-anomaly parametrisation and its means.** The parametrisation
  `q = a(cos E - e) i + a sqrt(1-e^2) sin E j` with time weight `(1 - e cos E) dE/P`, and the
  means `<cos^2 E> = 1/2`, `<cos E> = <cos^3 E> = <sin E cos E> = 0`, are read from note 87
  section 3. A cited source and a read-only join. Only the scalar consequences S1AR-05 to
  S1AR-08 are admitted, with the means as explicit antecedents.
- **S1AR-D02 — J3, the tensor assembly of `Mbar`.** That the diagonal moments reassemble to
  `(a^2/2)[(1-e^2)P + 5 b b^T]` with `P = Id - s s^T/|s|^2` and `b` the eccentricity vector, and
  that `Mbar` is the exact time mean over a Kepler period, are read joins. Only the scalar
  coefficient identity S1AR-08 is admitted.
- **S1AR-D03 — J4, smoothness of the Kepler flow and compactness of `K`.** No collision
  (`s != 0`), smooth dependence on `(x, tau)`, periodicity, and compactness of the admitted set
  are textbook facts, quoted and not checked by any program. External analysis.
- **S1AR-D04 — J5, Arnold-Kozlov-Neishtadt averaging.** Not read and not used; the argument is a
  direct integration by parts. Nothing rests on it, so no row.
- **S1AR-D05 — J6 / section 8, the float run.** Full three-body integration at `rtol 1e-12`,
  with a table of `err S^(5/2)` below `0.3`. Numerical evidence, not proof; the script is not in
  the repo. Ineligible by rule.
- **S1AR-D06 — `analysis_steps` (the named `sorry`).** `W` is `C^1` on a compact set of Kepler
  phase points as the zero-mean primitive of `q q^T`; `L W = g`; `d/dt W(x(t)) = g + D_u W . F`;
  the integration by parts of section 7; the term bounds `|W| <= C_W`, `|D_u W| <= C_W'`,
  `|B'| <= C R^(-9/2)`. External analysis (compactness, integration by parts, regularity). The
  order chain after these bounds is S1AR-12 to S1AR-18; the bounds themselves are dropped.
- **S1AR-D07 — `outer_arc_perturbation_join` (the named `sorry`).** That the true (non-Kepler)
  outer arc satisfies (V) `|V|^2 <= K_V/R` and (I) `I_4 <= K_I S^(-5/2)` for general masses,
  from the `C3` force bound of the sibling leaf and note 87 section 2. A cited source, a
  read-only join and external analysis. The corollary (i) case does not need it; the scalar
  consequence S1AR-19 is admitted.
- **S1AR-D08 — H3 / `keep_in_K`.** That the inner elements stay in `K` for the whole trip.
  The drift `|b'| <= C/R^3` integrating to `<= C S^(-1/2) I_2`, and `|eps - eps_0| <= C/S^3`, are
  not shown. External analysis; `K` stays a hypothesis.
- **S1AR-D09 — H4, the frozen-element variant.** That `A` with `Mbar(x(t))` and `A_0` with
  `Mbar(x(0))` differ by `O(S^(-3))` in case (ii), and the case (i) frozen variant. Uses the
  Lipschitz bound on `Mbar` and `|Mbar(x(t)) - Mbar(x(0))| <= C int R^(-3) dt`, i.e. external
  analysis. No row.
- **S1AR-D10 — `W_bounded` (sub-lemma 1) and explicit `C_W, C_W'`.** An explicit closed-form
  trig polynomial and its `u`-derivative bound are not derived; only the existence of the compact
  bound is argued by hand. External analysis; the constants stay unnamed.
- **S1AR-D11 — `outer_clock_general_masses` (sub-lemma 2).** (V) and (I) for the true outer arc
  from the sibling leaf's `C3` bound, any masses. Same content as S1AR-D07; a read join plus
  external analysis.
- **S1AR-D12 — the resonance discussion (section 4).** "No small denominator", the Fourier picture,
  and the inner harmonics `k n` are a heuristic about frequencies. External analysis; no finite
  implication.
- **S1AR-D13 — the hyperbolic escape `v_inf > 0`.** Not covered: (V) fails, and the estimate
  `I_4 ~ S^(-3)/v_inf` is a Kepler heuristic not derived. External analysis and an unproved
  asymptotic. No row.
- **S1AR-D14 — the nonzero size of the octupole torque.** "For unequal masses the octupole torque
  averages to a non-zero multiple of `e |delta_m|`, of size `S^(-5/2)`." This is a nonvanishing and
  scaling claim about `A`, not a term bound of (T); it needs the moment form and the asymmetry
  factor, both read joins, and is not a finite step. No row.
- **S1AR-D15 — pointwise-to-integral passages.** Every step `int f <= C int g` from a pointwise
  `f <= C g`, and the integration of `|B'|`, `|B[D_u W . F]|`, `|q x F1|` against `dt`, is an
  integral monotonicity. It is elementary but is external analysis under the rule. The scalar
  chain that remains, with `I_4` and `I_2` as named quantities, is S1AR-11, S1AR-15, S1AR-17,
  S1AR-19, S1AR-24.
- **S1AR-D16 — the Kepler inequality `r <= a(1+e)` and `s != 0`.** That the instantaneous radius
  is `r <= a(1+e)` (sibling leaf J4b) and that `s != 0` because `p = a(1-e) >= p_lo > 0`, are
  read joins. S1AR-02 gives only the scalar factor `(1+e) <= 2`; the identification with `r` is
  dropped.
- **S1AR-D17 — the Kepler equation for the outer arc.** That `R'' = -m_tot/R^2 + h^2/R^3` holds
  for an exact Kepler outer arc, and that `w = -R'` with `|R'| <= |V|`, are a read join and a
  standard identity. S1AR-20 and S1AR-21 take the resulting scalars as antecedents; the
  identification is dropped.
- **S1AR-D18 — section 4's refutation prose.** "Error per revolution `O(R^-3)` times `N` is
  `O(S^(-3/2))`", the cancellation argument, and the claim that the weight rate is `S^(-3/2)`
  times smaller than `n`. A prose comparison of rates. External analysis; no finite implication.
- **S1AR-D19 — the theorem assembly beyond the term chain.** The definition `A := int (3 m3/R^3)
  (Mbar N) x N dt`, the decomposition `F = F0 + F1`, and `s' = B[q q^T] + q x F1` are the
  physical setup, not derived here; the bounds `|F1| <= C2 r^2/R^4`, `|F| <= C1 r/R^3` are the
  sibling leaf's, a read join. Only the scalar consequence S1AR-10 is admitted.
- **S1AR-D20 — numerical evidence in any form.** No row uses a float. Any bracketing of `err`,
  `C`, or `C_W` by a run is a guess, not a proof, and is inadmissible.

## What remains

The child stays open. Its unproved core is the two named `sorry`s: the compact primitive `W` and
the integration by parts (`analysis_steps`, S1AR-D06), and the true-outer-arc clock
(`outer_arc_perturbation_join`, S1AR-D07). The eligible rows are the admitted-set arithmetic
S1AR-01 to S1AR-04, the moment algebra S1AR-05 to S1AR-08, the octupole factor chain S1AR-09 to
S1AR-11, the boundary/weight/flow order chain S1AR-12 to S1AR-18, the cap S1AR-19, and the Kepler
clock S1AR-20 to S1AR-24. None is a closure, and no strict closure is claimed. No proof program
is written and no existing file is edited.
