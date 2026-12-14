# m1-extract-b4-m1-margin-a2-margin-iff-bounded-diameter: mechanical micro-ledger

Read-only extraction. This file writes no proof program and edits no existing file. It splits the
exact remaining claim of child `b4-m1-margin-a2-margin-iff-bounded-diameter` under parent **M1**
into elementary obligations with one proof step each, and names every piece that is not eligible
and why. It claims no strict closure.

## Sources read

- [`b4-m1-margin-a2-margin-iff-bounded-diameter.md`](b4-m1-margin-a2-margin-iff-bounded-diameter.md)
  and [`b4-m1-margin-a2-margin-iff-bounded-diameter.chem.py`](b4-m1-margin-a2-margin-iff-bounded-diameter.chem.py),
  the whole child.
- [`c2-m1-a1-margin-iff-bounded-apocentres.md`](c2-m1-a1-margin-iff-bounded-apocentres.md), header
  and joins list only, to confirm the turn sandwich `(275/686) B <= u R <= (345/343) B` is a
  read-only join resting on three textbook-calculus `sorry`s.
- [`b4-m1-margin-local-05-uniform-dr.md`](b4-m1-margin-local-05-uniform-dr.md), header and named
  sorries only, to confirm DR is a cited `sorry` (`|Delta s| <= C_s S^-3/2`, 4 named sorries).
- The child's own quotations of `b4-m1-margin-local-06`, `b4-m1-margin-positive-09`,
  `r2-g4-ledger-K3` (F2 to F5) and `b4-m1-margin-a3`; I did not reopen those files beyond the
  child's text.

No other leaf was opened. The child states no float run is used; every program number is an exact
fraction, and I use only those exact fractions.

## The exact remaining claim of the child

Under `E < 0`, `NOHIT(d)`, `M1`, `START(S)`, `RET(S)` and `S >= S_0(j_*)`, let `(i)_S` be:
(i-a) `u >= u_* > 0` at every far turn; (i-b) `J >= j_* > 0` at every launch through `S`;
(i-c) every gap on every compact phase is `>= d + delta_c`, `delta_c > 0`. Let `(ii)` be
`sup_t diam < infinity` and `inf_t gap > d`. The claim is `(i)_S <=> (ii)`, split into:

1. **Theorem A (turn margin iff bounded diameter, DR-free, J-free).** `sup_t diam < infinity` iff
   there is `u_* > 0` with `u >= u_*` at every far turn. A diameter `D` gives
   `u_* = (275/686) B_min/D`; a margin `u_*` gives `diam <= S' + P/e`, `S' = max(S, R(0), P/e +
   B_max/u_*)`.
2. **Theorem B (launch margin).** If `(i-c)` holds and `inf gap > d`, then `(i-b)` holds with
   `j_* = kappa (delta/2)^2/a_hi`, `delta = inf gap - d`.
3. **Theorem C (the iff assembly).** `(i-a)`, `(i-b)` (with DR) and `(i-c)` give `(ii)`;
   conversely `(ii)` gives `(i-a)` by A, `(i-b)` by B, and `(i-c)` with `delta_c = delta`.
4. **MOD** (`m1-margin-r8`) is stated as a separate obligation and explicitly is *not* a step of
   the equivalence. **Failure table** and **countermodel** are checks, not proof steps.

Eligible below are the self-contained scalar, order, identity and division steps the current
prover can show. The turn sandwich, the pointwise distance facts F2 to F5, the drift lemma DR, the
one-period osculating proximity, the Kepler-periodicity join, the failure-fate classification and
the countermodel are DROPPED in the last section, unweakened.

## Eligible obligations

Every row is a self-contained implication over the reals (or an exact rational identity).
Hypotheses are exact scalar antecedents; no row assumes a margin, a bound, a floor or its own
conclusion. The route names a proposed chemlean theorem; each is the same claim the child's
program already states. `supplies` says which part of the claim the row feeds.

| id | exact hypotheses | exact conclusion | one proof step | supplies | chemlean route |
|---|---|---|---|---|---|
| B4A2-01 | none | `1/2 - 32/343 - 2/343 = 275/686`, `1 + 2/343 = 345/343`, `275/686 > 0` | evaluate the three rational expressions over a common denominator and compare | Theorem A, sandwich constants read as numbers | `the_sandwich_constants_are_what_the_md_says` |
| B4A2-02 | `R>r`, `u*(R-r) <= B_k`, `u >= u_*`, `B_k <= B_max`, `u_* > 0` | `R - r <= B_max/u_*` | from `u >= u_*` and `R-r>0`, `u_*(R-r) <= u(R-r) <= B_k <= B_max`; divide by `u_* > 0` | Theorem A, (a): radius gap bounded by margin | `a_margin_bounds_the_turn_radius` |
| B4A2-03 | `R - r <= B_max/u_*`, `r <= P/e`, `u_* > 0` | `R <= P/e + B_max/u_*` | `R = (R-r) + r <= B_max/u_* + P/e` | Theorem A, (a): turn radius bounded | `a_margin_bounds_the_diameter` |
| B4A2-04 | `R <= P/e + B_max/u_*`, `r <= P/e` | `R + r <= 2 P/e + B_max/u_*` | add the two upper bounds | Theorem A, (a): every gap, hence the diameter, bounded | `a_common_margin_carries_the_diameter_bound` |
| B4A2-05 | `u >= c B_k/R`, `B_k >= B_min`, `R <= D`, `R > 0`, `c > 0`, `D > 0` | `u >= c B_min/D` | `u >= c B_k/R >= c B_min/R >= c B_min/D`, using `B_k>=B_min`, `1/R >= 1/D` | Theorem A, (b): diameter gives the margin | `a_bounded_orbit_gives_the_common_turn_margin` |
| B4A2-06 | `u_* = c B_min/D`, `c > 0`, `B_min > 0`, `D > 0`, `u_* > 0`, `B_max > 0` | `c B_min/u_* = D` and `B_max/u_* > 0` | substitute `u_*` and cancel `c B_min != 0`; a ratio of positives is positive | Theorem A, (c): the two directions are reciprocal | `the_two_sides_of_the_turn_margin_are_reciprocal` |
| B4A2-07 | `q = a(1-e)`, `Q = a(1+e)` | `kappa a(1-e^2) - 2 kappa d + kappa d^2/a = kappa (q-d)(Q-d)/a` | expand `(q-d)(Q-d)`, substitute `q,Q`, collect over `a` | Theorem B: factorisation of the launch margin `J` | `the_launch_margin_factorisation` |
| B4A2-08 | `q = a(1-e)`, `Q = a(1+e)` | `q + Q = 2a` and `q Q = a^2(1-e^2)` | add the two definitions; multiply and use a difference of squares | Theorem B: periapsis/apocentre identities | `the_periapsis_identities` |
| B4A2-09 | `-e r <= A.q <= e r`, `sigma = kappa (r + A.q)`, `e < 1`, `kappa > 0`, `r > 0` | `sigma/(kappa(1+e)) <= r` and `sigma/(kappa(1-e)) >= r` | bound `r(1-e) <= r + A.q <= r(1+e)`; divide by `kappa(1+e)`, `kappa(1-e) > 0` | Theorem B: true gap lies between osculating peri/apo | `the_true_gap_lies_between_osculating_periapsis_and_apocentre` |
| B4A2-10 | `a-a_0 <= Da`, `a_0-a <= Da`, `e-e_0 <= De`, `e_0-e <= De`, `a <= a_hi`, `0 <= e,e_0 <= 1` | `q_0 - q <= Da + a_hi De`, with `q = a(1-e)`, `q_0 = a_0(1-e_0)` | `q_0 - q = (a_0-a)(1-e_0) + a(e-e_0)`; bound each term by `Da` and `a_hi De` | Theorem B: element drift to pericentre floor | `from_element_drift_to_the_pericentre_floor` |
| B4A2-11 | `min r <= q_0 + eta`, `min r >= q_0 - eps`, `eta <= eps_0`, `eps <= eps_0`, `eps_0 > 0` | `min r - q_0 <= eps_0` and `q_0 - min r <= eps_0` | subtract `q_0` from each bound and use `eta,eps <= eps_0` | Theorem B: proximity localises the periapsis | `the_proximity_localises_the_periapsis` |
| B4A2-12 | `q_K(t*) = q_0`, `r(t*) <= q_K(t*) + eta`, `min r <= r(t*)`, `eta >= 0` | `min r <= q_0 + eta` | chain `min r <= r(t*) <= q_0 + eta` | Theorem B: passage chain given the pericentre time | `the_passage_is_not_an_independent_step` |
| B4A2-13 | `eps_0 <= K_eps/S^{3/2}`, `2 K_eps/delta <= S^{3/2}`, `K_eps > 0`, `delta > 0`, `S^{3/2} > 0` | `eps_0 <= delta/2` | `eps_0 <= K_eps/S^{3/2} <= K_eps/(2K_eps/delta) = delta/2` | Theorem B: the `S` threshold makes the drift below half `delta` | `the_S_threshold_makes_the_drift_below_half_delta` |
| B4A2-14 | `min r >= d + delta`, `min r <= q_0 + eps_0`, `eps_0 <= delta/2`, `delta > 0` | `q_0 >= d + delta/2` | `q_0 >= min r - eps_0 >= d + delta - delta/2` | Theorem B: floor becomes `q_0 >= d + delta/2` (non-circular) | `the_floor_becomes_a_fresh_launch_margin` |
| B4A2-15 | `q_0 >= d + delta/2`, `Q_0 = 2a_0 - q_0`, `a_0 >= q_0`, `a_0 <= a_hi`, `q_0 <= Q_0`, `a_0 > 0`, `a_hi > 0`, `delta > 0` | `kappa (q_0-d)(Q_0-d)/a_0 >= kappa (delta/2)^2/a_hi` | `q_0-d >= delta/2`, `Q_0-d >= q_0-d`, `1/a_0 >= 1/a_hi`; multiply | Theorem B: strict floor becomes the fresh launch margin `j_*` | `the_strict_floor_becomes_a_fresh_launch_margin` |
| B4A2-16 | `J <= 2 kappa (q_0-d)`, `J >= 3 j_*/4`, `j_* > 0`, `kappa > 0` | `q_0 - d >= 3 j_*/(8 kappa)` | `3j_*/4 <= J <= 2kappa(q_0-d)`; divide by `2kappa > 0` | Theorem B: `(i) => (ii)` excursion floor from DR input `J >= 3j_*/4` | `a_gap_above_d_gives_a_margin` |
| B4A2-17 | `u_* = c B_min/D`, `c > 0`, `B_min > 0`, `D > 0`, `u_* > 0` | `c B_min/u_* = D` | substitute `u_*` and cancel `c B_min != 0` | MOD: a certified margin and a size bound determine each other | `a_margin_and_a_size_bound_determine_each_other` |

B4A2-06 and B4A2-17 are the same cancellation in the two roles the child names (margin to bound and
bound to margin). No row states a uniform margin exists, that the diameter or the floor is bounded,
or any conclusion of Theorems A, B or C.

## Coverage of the claim

- **Theorem A, (a) (margin gives a diameter).** B4A2-02 bounds `R-r`; B4A2-03 bounds `R` by
  `P/e + B_max/u_*`; B4A2-04 bounds every gap and hence the diameter by `2P/e + B_max/u_*`. The
  uses of `RET` (every trip turns), `START` (`R(0) <= S`), the J-turn join (largest `R` on a trip
  is at its turn) and F5 (`u(R-r) <= B_k`) that feed B4A2-02 and put `S' = max(S, R(0), ...)` in
  place are D-JOIN, D-F5 and D-TURN below; the rows take their conclusions as hypotheses. The
  `S' < infinity` finiteness is the positive-finiteness of a max of three finite positive numbers,
  carried by B4A2-03 and B4A2-04's positivity givens.
- **Theorem A, (b) (diameter gives the margin).** B4A2-05 turns `u >= c B_k/R` with `B_k >= B_min`
  and `R <= D` into `u >= c B_min/D`. The sandwich `u >= c B_k/R` that supplies its first
  hypothesis is D-SANDWICH; the row is its exact conditional form.
- **Theorem A, (c) (reciprocal).** B4A2-06 is the closed-form equivalence.
- **Theorem B (launch margin).** B4A2-07 is `J`'s factorisation. B4A2-08 is the peri/apo
  identity. B4A2-09 is the true-gap bracket. B4A2-10 is the one-sided element drift to the
  pericentre floor, uniform in `e_0`. B4A2-11 localises the periapsis; B4A2-12 is the passage
  chain given the pericentre time. B4A2-13 is the `S` threshold. B4A2-14 is the non-circular
  `q_0 >= d + delta/2`. B4A2-15 is `q_0 >= d + delta/2` to `J >= j_*`. B4A2-16 is the excursion
  floor `(i) => (ii)` reads off DR. The two analytic inputs that make B4A2-11 and B4A2-16 bite on
  the true orbit are D-DR and D-PROX below; the rows are their exact algebra.
- **Theorem C (assembly).** The `(ii) => (i-a)` direction is B4A2-05; the `(i-b)` direction is
  B4A2-14 then B4A2-15 (with D-PROX), or B4A2-16 (with D-DR) for `(i) => (ii)`; `(i-c)` with
  `delta_c = delta` is the identity `delta = inf gap - d`. The logical assembly itself is a
  conjunction of these and is not a new scalar step; it is D-ASSEMBLY because it inherits D-DR and
  D-PROX.
- **MOD.** B4A2-17 is the only elementary arithmetic MOD needs; the computable bound `D_max` is
  D-MOD. B4A2-17 is explicitly not a step of `(i) <=> (ii)`.

Every clause of the claim is either an eligible row or a named dropped piece below. Nothing is
left unaccounted for.

## DROPPED (ineligible, with reason)

**D-SANDWICH the turn sandwich `(275/686) B <= u R <= (345/343) B`.** Reason: a read-only join of
`c2-m1-a1`, whose proof rests on three textbook-calculus `sorry`s (spectral theorem, Taylor
remainder, mean value inequality). Nothing here may use it. B4A2-05 and B4A2-06 take its
consequence as an explicit hypothesis; they do not produce it.

**D-F5 and D-F2-F4 the pointwise distance facts.** F5 `u <= B_k/(R-r)` and F2 to F4
(`R <= max(d_ik,d_jk) <= diam`, `r <= P/e`, triangle bounds) are read-only joins of
`r2-g4-ledger-K3`, not checked by a program. B4A2-02 to B4A2-04 take them as hypotheses.

**D-TURN the J-turn join (largest `R` on a trip is at its turn).** Reason: hand join; it also
excludes the kink/pair-switch maximum flagged in `r2-g4-K3` join 3, and no program checks it. It
supplies the `max(S, R(0), ...)` placement in Theorem A (a).

**D-JOIN the `J-def`, `J-osc`, `J-split`, `S_0` assembly joins, and the instantiation of generic
chemlean theorems at the child's named quantities.** Reason: chemlean does not link unknowns
across theorems; the assembly joins them by hand. Every step the child's `and`-combinator makes is
of this kind and has no scalar content.

**D-DR the drift lemma `DR_uniform_in_B`.** `|Delta s| <= C_s S^-3/2`, `|Delta I| <= C_I S^-3`,
uniform in `B`, is a named `sorry` of `b4-m1-margin-local-05` (itself 4 named sorries, cited from
`r2-g1-drift-uniform-S-star`). Reason: cited analytic input, external analysis. B4A2-16 is only the
algebra that consumes its conclusion `J >= 3j_*/4`.

**D-PROX the one-period osculating proximity.** `min r <= q_0 + eta` and `q(t) >= q_0 - eps` with
`eta, eps = O(S^-3/2)` is the child's single named `sorry` (`one_period_osculating_proximity`),
unifying m1o Lemma PC and m1o Theorem A. Reason: cited analytic input, external analysis. B4A2-11,
B4A2-12, B4A2-13 and B4A2-14 are the algebra conditional on its two halves.

**D-KEPLER `kepler_ellipse_attains_its_pericentre_within_one_period`.** Reason: an unproved
read-only join (existence of the pericentre time `t*`). B4A2-12 takes `q_K(t*) = q_0` as a
hypothesis and checks only the final chain.

**D-CLASS the failure table `the_equivalence_holds_on_the_failure_table`.** Reason: the four fates
`B_strict`, `T_d`, `O`, `P` and their bounded/floor labels come from `c1-a3`, `c1-a4` and
`c2-m1-a1` (read-only joins); the program's four rows are an asserted table, not derived. The
Boolean identity `margin == (bounded and floor_strict)` on those rows is table data, not a proof
step of the claim.

**D-CM the countermodel `the_countermodel_defeats_a_computable_size_bound`.** Reason: it cites
halting undecidability (a cited source) and checks a numerical table (`k = 1..24`), i.e. numerical
evidence. It is a statement about computability, not part of `(i) <=> (ii)`.

**D-MOD the computable bound `D_max(x)`.** Reason: MOD is conditional on an exact invariant
certificate (Tarski-Seidenberg / periodic orbit) and is open for the Newtonian flow; it is external
analysis and is not a step of the equivalence. Only B4A2-17's arithmetic is eligible.

**D-ASSEMBLY the iff assembly `the_margin_iff_bounded_diameter_lemma`.** Reason: it is an
`and`-combination of the rows above that inherits D-SANDWICH, D-DR and D-PROX, so it cannot close.
It is not a single scalar proof step.

**D-FLOAT any numerical evidence.** The child uses none (every number is an exact fraction); none
is eligible in any case.

## What this ledger does not do

No row closes a node, and no row is a strict closure. The child's own `strict_closed = false`
stands: DR (D-DR), the one-period proximity (D-PROX), the sandwich's three calculus facts
(D-SANDWICH), and the Kepler-periodicity hand join (D-KEPLER) remain open, and the compact-phase
floor `(i-c)` and MOD are named obligations, not proved here.
