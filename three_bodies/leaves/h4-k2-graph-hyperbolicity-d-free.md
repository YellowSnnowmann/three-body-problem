# h4-k2-graph-hyperbolicity-d-free

Lemma `h4-k2-graph-hyperbolicity-d-free`, serves **H41 A3** (the rate half) of
[LEAF_B.md](../../LEAF_B.md) through k2-graph. Program:
[h4-k2-graph-hyperbolicity-d-free.chem.py](h4-k2-graph-hyperbolicity-d-free.chem.py).
Round 5: a rewrite of the round-4 escalation, fixing the four defects the round-4
check found. Round 6 is the second repair round. An independent check returned `gap`:
it found no algebraic error, and the obstruction is the open inputs and read joins.
This round fixed two stale citations and an overstated obstruction docstring, added
the fast-pair separation to the persistence lemma, and listed the J-Z join. It did
not prove J-EIG or J-REM, which remain open elsewhere in the tree, so the leaf stays
parked as proved-conditional.

**Status: proved-conditional. Strictly closed: no.** Conditional on two read joins
J-EIG (the model eigenvalue data of H24) and J-REM (the circuit-map remainder). The
hand proof of the implication given the joins is complete; the joins are not derived.

## 0. What round 4 got wrong, and the fix

The round-4 check returned `gap`. Its four findings and their resolution:

1. **Range (the main defect).** Round 4 stated the lemma for every `0 < d <= d0`. But
   for a fixed `B > 0` the bound (5.1) grows like `d^-B` as `d -> 0`, so it certifies
   the threshold `||E|| <= kappa p^5` only for
   `d >= d_route(p) ~ exp(-(b0/B)/p^3)`, a proper subrange of `(0, d0]` (section 5);
   the all-`d` claim did not follow. **Fix:** state the lemma on H41's own range
   `exp(-a/p^3) <= d <= d0` (section 1), which is what H41 consumes (section 2), and
   give the exact reach of the bound (section 5).
2. **`E`'s form (J-REM) was written two ways** — once as `K exp(-b0/p^3)` with `K`
   d-free, once as `C d^-B exp(-b0/p^3)` with `B > 0`. **Fix:** name the object `E`
   exactly (section 5): the linear part of the exact-minus-model remainder of the
   *circuit map in the divided rows*, a `C^1` object of the chart. Its d-power is a
   single parameter `B`; the value of `B` is not settled in the tree, and both readings
   are carried.
3. **The obstruction was overstated** as "iff / exactly as hard as CH-lambda / no
   cheaper". **Fix:** the honest statements (sections 5 and 6). The *all-`d`* statement is
   available through this route only with the d-free remainder; the *floor-range* lemma
   needs only the scalar margin `aB < b0`, of the same form as H41's own graph margin
   `a(B+J+10) < b0` of note 185 and implied by it when the two exponents are the same.
   So the obstruction is to the *all-`d`* statement, not to the floor-range lemma, and the
   floor-range lemma adds no independent analytic input beyond H2.
4. **A malformed chain** (`<= ... >=`). Removed (section 5).

The leading-rate half (section 3) and the persistence lemma (section 4) are kept from
round 4; both are correct. What is new beyond round 4 is the range, the named object
`E`, the exact margin `aB < b0` and its comparison with the graph margin, the exact
reach of the bound, and why the all-`d` statement needs `B = 0`.

## Sources, read or quoted

* [Note 183](../notes/183-b-polar-torque.md), sections 2 and 4: **read**.
  `Delta = 2 pi a0 p^3`; `Lambda = (15 - 35 nu + w^2)/32 > 0`. Not rederived.
* [Note 184](../notes/184-b-polar-band.md), sections 1 and 3: **read in full**. The band
  `2d <= t <= 5d`; `e(t)^2 = 1 - 2t/(rho K)`; the map `x+ = F(x,y)`, `y+ = D(T) y + r(x,y)`
  with `D` diagonal and stable/reciprocal-unstable entries `<= 1 - kappa p^5` written
  `O_d`; "the exact map differs by `O_d(p^N)` in `C^8` for any preassigned `N`"; `r` has
  `C^7` norm `O_d(p^12)` and `r(x,0)` has `C^7` norm `O_d(p^N)`. The source of J-EIG and
  J-REM.
* [Note 185](../notes/185-b-shrinking-band.md), sections 1, 4 and 5: **read**. The floor
  `exp(-a/p^3) <= d <= d0`; the restoration `C eps^-B exp(-b0/p^3)` with fixed `B` and
  `eps = p d`; the cutoff `a(B + J + 10) < b0`.
* [h24-lambda-assembly-and-saddle](h24-lambda-assembly-and-saddle.md), sections 5 and 6:
  **read**. The eigenvalue corridor (J-EIG) and `|A|` near `e(t)` with `|A| >= 1/2`
  (J-A). Its own joins J1, J2, J4 are open there and are inherited here.
* [h41-graph-transform-gap](h41-graph-transform-gap.md), sections 1 and 7: **read**. The
  statement of A3 and its use, and the `O_d` in the hypotheses.
* [h4-k2-graph-uniformity-decision](h4-k2-graph-uniformity-decision.md), sections 1 to 6:
  **read**. The trichotomy (A)/(B)/(C); branch (B) empty; the range
  `exp(-a/p^3) <= d <= d0`; the graph margin `b0 > (B + 25/2) a`; the chi-clock
  degeneracy.
* [h4-k2-graph-j-chart-transform](h4-k2-graph-j-chart-transform.md): **read**. The
  literal `j = t/d` chart is **refuted** for A2 (the base map); the chart that works is
  the threshold chart `L = C0 p^12 d^(5/2)`. This is about the *base*, not the rate.
* [h4-k2-graph-centered-twist](h4-k2-graph-centered-twist.md), section 0 and 2.4:
  **read**. The circuit map changes in `C^8` by at most `C eps^-B exp(-b0/p^3)` with
  `eps = p d`; small on `log d >= -a/p^3` when `a(B - 3/2) < b0`.
* [r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md),
  sections 2, 5, 7: **read**. Theorem A: on the d-free lambda-clock tube the averaged
  *field* remainder is `O(p^3 exp(-b0/p^3))` with `b0` free of `d`; the range of `d`
  enters only in the relative chart `j = t/d` (Corollary C), where the drift carries
  `1/d`.
* [r2-g6c-h64-no-crossing-exclusion](r2-g6c-h64-no-crossing-exclusion.md), section 4(ii):
  **read**. `S4(EXCL)` is on `exp(-a/p^3) <= d <= d0`, and the graph constants are the
  one place the floor matters.
* [CORE-H-k2-graph](CORE-H-k2-graph.md), sections 1 and 3.4: **read**. The core's range
  is `exp(-a/p^3) <= d <= d0`; the graph half is conditional on ROWS and CH-lambda.
* No paper is used. Standard facts quoted, not looked up: the eigenvalues of `I + Delta J`
  are `1 + Delta l`; a similarity does not change eigenvalues; Bauer-Fike for a
  diagonalizable matrix; `exp` beats every power; Cauchy estimates.

## Joins that no program checks

* **J-EIG.** The eigenvalue corridor of H24 section 5: at `(1)`, and so at `z_*(t)` in
  the `eta`-ball, the eigenvalues of `J_p` are `+-sqrt6 + O(p + eta)` and
  `+-p^2 (sqrt(Lambda)|A| + O(p + eta))`, the `O(p + eta)` bounded by a mass constant.
  Read from H24, whose own J1, J2, J4 are open.
* **J-REM.** The exact one-circuit section map in the divided rows equals the model map
  plus a remainder whose *linear part* `E` obeys `||E|| <= C eps^-B exp(-b0/p^3)`, with
  `C, B, b0` free of `d`, `eps = p d`. This is the object of section 5. Read from note
  184 section 3 (`O_d(p^N)`) and note 185 section 4 (`eps^-B exp(-b0/p^3)`). See section
  5 for the two readings of `B`.
* **J-BAND.** `t` traverses `[2d, 5d]` (note 184 section 1) and the limiting
  eccentricity length is `e(t)^2 = 1 - 2t/(rho K)` (note 184 section 3).
* **J-DELTA, J-LAMBDA.** `Delta = 2 pi a0 p^3`, `a0 > 0`, and
  `Lambda = (15 - 35 nu + w^2)/32 > 0` for `nu <= 1/4` (note 183 sections 2, 4).
* **J-A.** `|A|` is `C^1` in `(t, z)`, near `e(t)`, with `|A| >= 1/2` on the band, and the
  corridor error `O(p + eta)` is at most `sqrt(Lambda)/4` (H24 section 6).
* **J-BASIS.** The change to the weighted eigenbasis is a fixed linear map `P` with
  `||P|| ||P^-1||` bounded by a mass constant, uniformly in `d`; eigenvalues at a fixed
  point do not depend on the basis (note 184 section 3, H41 J4).
* **J-CONST.** `a0, Lambda, rho, K` depend on the masses only, hence not on `d` or `p`.
* **J-Z.** `z_*(t)` is the regular zero of the divided return map near `(1)` for
  `0 <= t <= 5 d0`, and it stays in one `eta`-ball whose `eta` and `d0` are free of
  `d` (note 184 section 3: implicit function theorem; "it tends to `(1)` with bounded
  derivatives"). The uniform `eta`-ball is a prose join and is not bounded here.

Named `sorry`s in the program: J-EIG, J-REM, J-BAND, J-DELTA/J-LAMBDA, J-A, J-BASIS,
the honest obstruction of section 6, and the chi-clock degeneracy (nf-chart section 7,
uniformity-decision sections 1 and 6). J-CONST and J-Z are hand joins stated in prose.

## 1. The statement

Fix the masses with inner mass ratio `nu <= 1/4`, and let `a0, rho, K > 0` be the mass
constants of note 183. Let `Lambda = (15 - 35 nu + w^2)/32`, `Delta = 2 pi a0 p^3`,
`eps = p d`, and let `E` be the linear part of the exact-minus-model remainder of the
one-circuit section map in the divided rows (section 5). There is a number `kappa > 0`,
free of `d` and `p`, such that **if**

* **(H1)** the model slow rate is `Delta p^2 (sqrt(Lambda) |A| + err)` with
  `|A| >= 1/2`, `|err| <= sqrt(Lambda)/4` (J-EIG, J-A);
* **(H2)** `||E|| <= C eps^-B exp(-b0/p^3)` with `C, B, b0` free of `d` and `p`
  (J-REM);
* **(H3)** `a B < b0` (the margin, section 5),

then for every `0 < p <= p0`, every `d` in `[exp(-a/p^3), d0]`, and every `t` in
`[2d, 5d]`, the diagonal normal block `D(T)` of the exact return map at the angle-free
fixed point `z_*(t)`, in the exact eigenbasis, satisfies

    |D_s,i| <= 1 - kappa p^5,      |1/D_u,i| <= 1 - kappa p^5     (i = 1, 2),

and hence `D_s,i <= 1 - kappa p^5`, `D_u,i >= 1/(1 - kappa p^5)`. One may take

    kappa = pi a0 sqrt(Lambda) / 8.

**The range `[exp(-a/p^3), d0]` is H41's range, and the claim is stated on it.**
The rate itself needs only H2's bound to be at most `kappa p^5`, which holds on
`d >= d_route(p) ~ exp(-(b0/B)/p^3)` up to log corrections (section 5); since `aB < b0`
this threshold lies *below* the floor, so H2 certifies the rate on the floor range and
a little below it. The floor enters through the graph transform, which needs it for A5
and the `C^5` conversion (section 2), not through the rate. Section 6 shows that the
all-`d` statement is available through this route exactly when the remainder is d-free.

This is A3's rate half. A3's other half, the derivative bound `C p^12`, is separate and
is not used here.

## 2. The range is H41's own range

The rate `D` is a block of the return map's derivative, so its entries are the
multipliers. Multipliers are eigenvalues of the linearisation at a fixed point, hence
**chart-independent**: changing the base chart `T` is a diffeomorphism of the base
coordinate, a conjugacy of the return map, and eigenvalues are conjugacy invariants
(J-BASIS). So the *statement* of section 1 does not depend on the base chart. Program:
`a_j_derivative_costs_at_most_a_t_derivative`, `higher_j_derivatives_lose_no_power_of_p`.

The *chart* does matter for the remainder `E` (section 5), and it matters for H41's
other hypothesis A2 (the base map). The literal `j = t/d` chart is refuted for A2
([h4-k2-graph-j-chart-transform](h4-k2-graph-j-chart-transform.md)): its A2 constant is
`p^-12 d^(-3/2)`, not a fixed number. The admissible chart is the threshold chart
`L = C0 p^12 d^(5/2)`. A3's rate half is usable in any of them, because it is chart-free;
the surrounding graph transform uses the threshold chart.

**Why `[exp(-a/p^3), d0]`.** This is the range on which the graph transform itself
produces a result. Its forcing `r(x,0) = O(p^N)` (A5) needs the exponentially small
remainder, available on `exp(-a/p^3) <= d <= d0` under CH-lambda, and its `C^5`
conversion costs `L^-5 = p^-60 d^(-25/2)`, whose floor value is a `p`-power exactly under
the margin `a(B + 25/2) < b0`
([h4-k2-graph-uniformity-decision](h4-k2-graph-uniformity-decision.md) section 4;
CORE-H-k2-graph section 1; note 185 section 1). Below the floor the graph transform
produces nothing, so A3 is not needed there. So the range of section 1 is exactly what
H41 consumes.

## 3. The leading rate is d-free

Let `J_p` be the derivative of the divided slow map at `z_*(t)`, in the divided rows of
note 183 (`u1, u2` divided once, `phi, v` divided by `p^2`). By J-EIG, for `z` in the
`eta`-ball of `(1)` the four eigenvalues of `J_p` are real and simple:

    l_fast,+- = +-sqrt6 + O(p + eta),      l_slow,+- = +-p^2 (sqrt(Lambda)|A| + O(p + eta)),

with `Lambda > 0` (J-LAMBDA; `nu <= 1/4` gives `Lambda >= 25/128`; program
`lambda_is_positive_on_the_mass_range`). The derivative over one circuit is `I + Delta J_p`
with `Delta = 2 pi a0 p^3` (J-DELTA), so its multipliers are `1 + Delta l`. The model
slow rate is

    r_slow = Delta p^2 (L|A| + err) = k0 p^5 (L|A| + err),   k0 = 2 pi a0, L = sqrt(Lambda),  |err| <= L/4.

By J-BAND, `t <= 5d` and `12 d <= rho K`, so with `d0 <= rho K/20`,

    2t/(rho K) <= 10 d0/(rho K) <= 1/2,   hence   e(t)^2 >= 1/2 and e(t) >= 1/2.

Program: `e_squared_is_at_least_one_half_on_the_band`, `e_is_at_least_one_half_when_its_square_is`.
The direction matters: **`e(t) -> 1`, not `e(t) -> 0`, as `d -> 0`**, so the bound `1/2`
is d-free. By J-A, `|A| >= 1/2`. Therefore

    r_slow >= k0 p^5 (L/2 - L/4) = k0 L p^5 / 4 = 4 kappa p^5,   kappa = k0 L / 16 = pi a0 sqrt(Lambda) / 8.

Program: `the_slow_rate_is_at_least_four_kappa_p_fifth`. The leading coefficient `k0 L/4`
contains **no `d` and no `p`**. The fast rate is `r_fast = k0 p^3 (sqrt6 + O(p + eta)) >= c6 p^3`
with `c6 = k0 sqrt6/2 > 0`, so `r_fast >= 4 kappa p^5` once `4 kappa p0^2 <= c6`
(`the_fast_rate_dominates_the_slow_rate_for_small_p`). From `r >= 4 kappa p^5` and
`4 kappa p0^5 <= 1/2`:

    stable multiplier:     1 - r <= 1 - 4 kappa p^5 <= 1 - kappa p^5,
    unstable reciprocal:   1/(1 + r) <= 1/(1 + 4 kappa p^5) <= 1 - kappa p^5.

Program: `the_stable_slow_multiplier_is_at_most_one_minus_kappa_p_fifth`,
`the_unstable_slow_reciprocal_is_at_most_one_minus_kappa_p_fifth`,
`the_fast_stable_entry_is_below_the_bound`. This is the whole d-uniformity of the leading
rate.

## 4. The persistence lemma

The exact block is the model block plus `E` (H2). The exact entries obey the bounds of
section 3 as soon as `||E|| <= kappa p^5`. That threshold is enough, exactly.

* **Stable entry.** A stable model multiplier `m <= 1 - 4 kappa p^5`, perturbed by
  `E <= kappa p^5`, is `m + E <= 1 - 3 kappa p^5 <= 1 - kappa p^5`. Program:
  `a_perturbed_stable_entry_stays_below_the_bound`.
* **Unstable entry.** An unstable model multiplier `m >= 1 + 4 kappa p^5`, perturbed
  down by at most `kappa p^5`, is `m + E >= 1 + 3 kappa p^5 > 1`, so its reciprocal is
  defined and `1/D <= 1 - kappa p^5` when `kappa p^5 <= 2/3`, since
  `(1 + 3a)(1 - a) = 1 + 2a - 3a^2 >= 1` for `a <= 2/3`. Program:
  `a_perturbed_unstable_multiplier_stays_above_the_threshold`,
  `the_reciprocal_of_the_perturbed_threshold_is_below_the_bound`.
* **The pairing survives.** The two slow model multipliers differ by
  `2 Delta p^2 (L|A| + err) >= 8 kappa p^5` (`|A| >= 1/2` and `err >= -L/4` give
  `L|A| + err >= L/4`, so the gap is at least `2 Delta p^2 L/4 = k0 L p^5/2 = 8 kappa p^5`),
  while twice the linear part is at most `2 kappa p^5`. Program:
  `the_slow_pair_gap_exceeds_twice_the_perturbation`. The two fast model multipliers
  differ by `2 r_fast`, and `r_fast >= 4 kappa p^5` (section 3), so the fast gap is at
  least `8 kappa p^5 > 2 kappa p^5` (program:
  `the_fast_pair_gap_exceeds_twice_the_perturbation`). The slow and fast pairs are
  separated by more than `2 kappa p^5` too: h24 section 5 puts the slow eigenvalues
  within `O(p^5)` of `1` (their rate is `Delta p^2 |A| sqrt(Lambda)`) and the fast ones
  a distance `~ sqrt6 Delta = O(p^3)` away, and `p^3 >> p^5` for small `p`. So all four
  disks of radius `||E||` about the model eigenvalues are disjoint, and each exact
  eigenvalue lies within `||E||` of its own model eigenvalue (Bauer-Fike with a
  diagonal model, condition number one).

So the entire `d`-condition of A3's rate half is `||E|| <= kappa p^5`.

## 5. The remainder `E`, its d-power, and the corrected range

**The object.** `E` is the linear part of the *exact-minus-model remainder of the
one-circuit section map in the divided rows* — the deviation of the exact normal block
from the model normal block. It is a `C^1` object of the chart, of the same type as note
184's `r`: it is bounded by the `C^7` norm of `r`, and note 184 writes that norm `O_d(p^12)`
and the `C^7` norm of `r(x,0)` as `O_d(p^N)`. The `O_d` is the whole question. Refining
note 184's `O_d(p^N)` with the exponential of the averaging (note 185 section 4; the
centered-twist leaf) gives H2:

    ||E|| <= C eps^-B exp(-b0/p^3),   eps = p d.                                    (5.1)

**Two readings of `B`, both carried.** The tree contains two forms, and they are about
different objects:

* The *value* of the averaged field on the d-free lambda-clock tube is
  `O(p^3 exp(-b0/p^3))` with `b0` free of `d`, for **every** `d` in `(0, d0]` — the
  nf-chart leaf's Theorem A. This is a `C^0` statement on the tube, and there `B = 0`.
* The *`C^k` norm of the circuit map in the relative chart `j = t/d`* carries `eps^-B`
  with a fixed `B > 0` (the centered-twist leaf; note 185 section 4). The `1/d` is the
  change of base coordinate `j = t/d` and the lift's derivative cost `p^-3 d^(-3/2)`.
  This is a `C^k` statement in the chart, and there `B > 0`.

`E` is somewhere between: it is a `C^1` object, so it is not the `C^0` value and it is not
the full `C^8` circuit norm either. Whether the derivative costs that make `B > 0` in the
relative chart survive into `E` in the *threshold* chart is **not settled in the tree**
([h4-k2-graph-j-chart-transform](h4-k2-graph-j-chart-transform.md) join J5: "the exact
`d`-power of the `y`-scaling is not settled"). So H2 carries `B` as a parameter and both
readings are legitimate. This is the correction to round 4, which wrote H2 both as
`B = 0` and as `B > 0` without noticing the conflict.

**The margin and the range, from H2.** By (5.1), at `d = exp(-a/p^3)`,

    ||E|| <= C p^-B exp(aB/p^3) exp(-b0/p^3) = C p^-B exp((aB - b0)/p^3).           (5.2)

The threshold `||E|| <= kappa p^5` needs `exp((aB - b0)/p^3) <= (kappa/C) p^(5+B)`, which
holds for all small `p` **iff**

    a B < b0.                                                                       (H3)

This is the margin. Program: `at_the_floor_the_exponent_is_aB_minus_b0`,
`the_rate_margin_is_aB_below_b0`, `the_graph_margin_implies_the_rate_margin`. On the
range `d >= exp(-a/p^3)` the bound (5.1) is at most its floor value (5.2), which is at
most `C p^-B exp(-(b0 - aB)/p^3) <= kappa p^5` for `p <= p0`; so sections 3 and 4 close A3's
rate half. *This is the whole content of the lemma, and it is conditional on H2 with H3.*

**Where the bound stops, exactly.** Solving (5.1) for `d`, the threshold
`||E|| <= kappa p^5` holds iff

    d >= d_route(p) := (C/kappa)^(1/B) p^(-(5+B)/B) exp(-b0/(B p^3)),

i.e. iff `d = exp(-a'/p^3)` with `a' <= b0/B + o(1)` (the `p`-powers are lower order
than `1/p^3`). So a `B > 0` bound certifies the threshold only down to roughly
`exp(-(b0/B)/p^3)`, a proper subrange of `(0, d0]`; it never reaches `d -> 0` because
`d^-B` grows there. When `aB < b0` this stopping point is below the H41 floor
`exp(-a/p^3)`, so the route covers the floor range (and a little below it); when
`aB >= b0` it fails already at the floor. (The chain in round 4, written `<= ... >=`,
is replaced by this statement: it is the *bound* `C eps^-B exp(-b0/p^3)` that stops,
not a lower bound on `||E||`.)

**`B = 0` reading.** If the derivative costs do not survive into `E` in the threshold
chart (the nf-chart's d-free-tube reading), then `B = 0`, (5.2) is `C exp(-b0/p^3)`, and
the threshold holds for **every** `0 < d <= d0`. Then the range of section 1 extends to
all `d`.

## 6. The precise obstruction to the all-`d` statement

The honest statement of round 4's "iff" is the following, and it is *not* an
overstatement.

**Proposition (the d-free remainder gives the all-`d` statement, and a `B > 0` bound does
not).**

* (Sufficiency, proved.) If `E` is d-free small, i.e. H2 holds with `B = 0`, then for all
  small `p` and **every** `0 < d <= d0` the exact block obeys A3's rate half (section 5,
  `B = 0` reading). So the d-free remainder gives the all-`d` statement.
* (Route obstruction, proved.) If the only bound available on `E` is (5.1) with `B > 0`,
  then the model-comparison route reaches only `d >= d_route(p) ~ exp(-(b0/B)/p^3)`
  (section 5), a proper subrange of `(0, d0]`; it gives nothing as `d -> 0`, and if
  `aB >= b0` it fails already at the H41 floor. So the all-`d` statement is not reachable
  through the model-comparison route from a `B > 0` bound.

**What this does and does not show.**

* It shows: the *all-`d` statement* is available through this route exactly when the
  remainder `E` is d-free small, i.e. when CH-lambda holds. In that precise sense the
  all-`d` lemma is "as hard as CH-lambda". This is the honest replacement for round 4's
  "iff": the implication d-free `=>` all-`d` is proved, while the converse is not proved
  (a direct eigenvalue bound, if it existed, would give the all-`d` statement without a
  d-free remainder), so it is not an equivalence.
* It does **not** show the floor-range lemma (section 1) is as hard as CH-lambda. The
  floor-range lemma needs only H2 with **any** fixed `B` and the scalar margin H3
  (`aB < b0`). H3 is a single scalar inequality of exactly the same form as H41's own graph
  margin, note 185's `a(B + J + 10) < b0`: one condition in the fixed parameters `(a, b0, B)`.
  When the exponent of `E` is the same fixed `B` as the graph remainder's — the natural
  reading, since `E` and `r(x,0)` are the same remainder `r` — the graph margin implies H3,
  because `B <= B + J + 10` for `J >= 0`. Program:
  `the_graph_margin_implies_the_rate_margin`,
  `the_uniformity_decision_margin_implies_the_rate_margin`. So on H41's range the rate
  lemma's condition is, at least when those exponents coincide, weaker than the graph
  construction's own, and it adds no independent analytic input beyond H2.
* It does **not** refute the lemma. No direct bound on the exact eigenvalues bypassing
  the remainder was found; any such bound needs control of the exact map's coefficients,
  uniformly in `d`, which is the same remainder. This is an obstruction to the
  model-comparison *route*, not a proof that the exact rate fails.

**No growing d-loss.** A witness for the S4 restatement the task anticipates needs the
`d`-exponent of the bound to grow like `N(d) -> infinity`. It does not: every bound has
the fixed form `C p^alpha eps^-B exp(-b0/p^3)` with fixed `alpha, B`, and the only
mechanism for a growing exponent — a step count `~ 1/d` — does not occur
([h4-k2-graph-uniformity-decision](h4-k2-graph-uniformity-decision.md) Theorem 3, branch
(B) empty). So this lemma gives **no** witness that S4 must be restated with growing
powers of `1/eps`. The `d`-dependence sits in the fixed power `eps^-B`, beaten by
`exp(-b0/p^3)` under the fixed condition H3, which is the place
[r2-g6c-h64-no-crossing-exclusion](r2-g6c-h64-no-crossing-exclusion.md) section 4(ii)
already flags.

## 7. The decided statement, and what is not shown

**Decided.** Let `kappa = pi a0 sqrt(Lambda)/8`. Take `d0 <= rho K/20`, `p0` small enough
that

    O(p0 + eta) <= L/4 and <= sqrt6/2,    4 kappa p0^5 <= 1/2,    4 kappa p0^2 <= c6,
    kappa p0^5 <= 2/3,    C exp(-(b0 - aB)/p0^3) <= kappa p0^(5+B).

The first four are d-free; the fifth is the floor threshold, satisfiable for small `p0`
exactly when H3 holds. Then for every `p <= p0`, `d` in
`[exp(-a/p^3), d0]`, `t` in `[2d, 5d]`, the two stable entries and the two unstable
reciprocals obey the bounds of section 1. This is H41 A3's rate half on H41's range,
conditional on J-EIG and J-REM.

**Not shown.**

* **J-EIG.** The corridor is read from H24, itself conditional on its J1, J2, J4. Not
  redone here.
* **J-REM.** The d-power `B` of `E` is not settled in the tree (the nf-chart gives the
  d-free value on the tube; the centered-twist gives `eps^-B` in the relative chart). If
  `B = 0`, the range is all `d`; if `B > 0`, it is the floor range under H3. This is the
  one genuine open input, and it is the "one place the floor matters".
* **J-BASIS, J-CONST, J-Z.** Hand joins in prose (the eigenbasis is uniformly
  conditioned; the constants are masses-only; `z_*(t)` stays in one `eta`-ball with a
  d-free `d0`). `J-Z` is not bounded here.
* **Not claimed:** the derivative bound `C p^12` of A3 (a separate statement); any
  closure of H41, EXCL or S4; any refutation of the lemma (section 6 refutes only the
  all-`d` *route*). Whether `B = 0` (CH-lambda) is open.

## 8. Run

    uv run chemlean three_bodies/leaves/h4-k2-graph-hyperbolicity-d-free.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-hyperbolicity-d-free.chem.py

The first prints

    not finished (31 theorems; resting 9 on sorry, 22 on assumptions)

and exits 0. The second lists the eight named `sorry`s — J-EIG, J-REM, J-BAND,
J-DELTA/J-LAMBDA, J-A, J-BASIS, `a_d_power_without_a_d_free_bound_does_not_certify_the_threshold`,
and `the_chi_clock_degenerates_when_the_width_is_d_dependent` — each "waiting for it:
theorem `the_rate_is_d_free_on_the_h6_range_and_the_lemma_follows`". The nine theorems
resting on `sorry` are those eight plus the assembly. `ruff check` reports "All checks
passed!" and `ruff format --check` reports the file already formatted. No float is used;
every constant is an integer fraction.
