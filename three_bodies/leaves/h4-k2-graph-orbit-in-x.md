# h4-k2-graph-orbit-in-x (round 4, third pass). ORBIT-IN-X: the criterion is the autonomous excursion

Round 4 leaf, kind reduction, third pass. It serves
[r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md),
section 6 (`ORBIT-IN-X`), and the two S4 consumers U1 and U2 of
[r3-k2-graph-hyperbolic-m-ends-d-range-check](r3-k2-graph-hyperbolic-m-ends-d-range-check.md),
section 2. Program: [h4-k2-graph-orbit-in-x.chem.py](h4-k2-graph-orbit-in-x.chem.py).

**Verdict: proved-conditional on one named object, CH-lie (the d-free full-polydisc symplectic
tube), together with the clock identification P-HAM and the exact zero action drift E2; strict
closure: no.** This pass repairs the second pass. It states the containment criterion exactly,
fixes the two claims the independent verdict found unsound, and corrects the raw-chart and E3
descriptions. The containment itself is not new: the sibling leaf
[h4-k2-graph-return-comparison](h4-k2-graph-return-comparison.md) section 4 proves the same
one-circuit containment from one hypothesis CH-H. What this leaf adds is a **two-sided** criterion
(a sandwich, not a biconditional), the counterexample that settles what the criterion is *not*, and
the corrected ledger.

**Three corrections to the second pass.**

1. **The sharp "if and only if" was false.** The second pass claimed ORBIT-IN-X holds *iff* the
   normal-form action row vanishes (`F^t = 0`, E2). The only-if half rests on "a nonzero `d`-free
   analytic `F^t` is `>= c p^k` at some point of the circuit", and that inference is invalid:
   `F^t` may depend on the band coordinate `t`, which on the band is only `O(d)`. With `F^t = c t`
   (`c` mass-only) the row is nonzero and `d`-free, yet the autonomous excursion over one circuit
   is `O(p^3 d) < d`, so the orbit is contained. The truth (section 2) is a two-sided statement, not
   a biconditional: an autonomous orbit staying strictly `eta`-inside the band *forces* containment,
   while containment forces the autonomous orbit only into the `eta`-**expanded** band,
   `t_F in [d - eta, 7 d + eta]`. E2 (excursion `0`) is
   the special case the canonical normal form supplies — sufficient, not necessary (section 3).
2. **The lemma was under-hypothesized.** As posed it asked only that `t_0` be interior. But the
   autonomous orbit moves the *other* coordinates by `O(p^3)`, so a start on a non-`t` band
   boundary need not be interior along the autonomous orbit and the first-exit step does not
   close. The corrected lemma requires `x_0` in the interior of `X` in **every** coordinate, at a
   distance to the boundary bounded below by a mass-only constant (or centering), which is what the
   consumers use (section 1).
3. **"The raw chart is refuted" is an overclaim.** h41 section 3 gives only the upper bound
   `|Delta t| <= C_B p^4`. An upper bound above the band width shows the crude raw estimate is too
   weak; it does not show containment is false. The corrected statement is "the raw crude estimate
   does not establish ORBIT-IN-X" (section 4).

Minor corrections kept from the verdict: the E3 description (the comparison carries a power of `d`,
and its `C^0` rate is `c0 - 3a/2`, not `c0`, in the `t` coordinate: section 5) and one citation.

## Sources, and what was read

| Source | Status and use |
|---|---|
| [r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md), sections 1-7 | **read in full.** Source of CH-lambda, Theorem A, the named sorry `ORBIT-IN-X` in section 6, and of CMP-lambda-row and NF-ham. |
| [r3-k2-graph-hyperbolic-m-ends-d-range-check](r3-k2-graph-hyperbolic-m-ends-d-range-check.md), sections 1, 2, 4, 5, 6 | **read in full.** Source of `U = S^1 x I0`, `I0 = |j-7/2| <= 2/5`, `j = t/d`; of U1 (needs `e1` small in C^0 on `B`) and U2 (needs `r = 0` a graph and the circle in `3.3 < j < 3.7`). |
| [r3-k2-graph-exp-small-drift-in-nf-chart](r3-k2-graph-exp-small-drift-in-nf-chart.md), sections 1-8 | **read in full.** Source of E1, E2, E3, the loss `q = 17/2`, and of the constant-drift model (section 4) showing area preservation alone permits a constant drift, so E2 is load-bearing. |
| [h4-k2-graph-return-comparison](h4-k2-graph-return-comparison.md), sections 0-6 | **read in full.** The sibling proof of ORBIT-IN-X from one hypothesis CH-H: its (7) `|delta x| <= C eps p^-3 d^(-3/2)`, its (12) rate `c0-5a/2-o(1)` in `j`, its Lemma RC, and its section 4 containment. |
| [h4-k2-graph-symplectic-lie](h4-k2-graph-symplectic-lie.md), sections 1-9 | **read in full.** Theorem A (symplectic Lie normal form), Theorem B (exact zero action drift, `t' = -d_lambda K_nf = 0`), Theorem C (two-section comparison, `d^(-15/2)`, `d^(-7/2)` at C^1), section 5 (exact zero drift). Statements checked; its proofs not re-derived here. |
| [h4-k2-graph-nf-ham-zero-drift](h4-k2-graph-nf-ham-zero-drift.md), header, sections 0, 3-5 | **read.** The clock correction `K_raw = (G/R^2) K_P` (its section 3) and the structural part of E2: a lambda-free Hamiltonian has `t' = -d_lambda K_nf = 0`, so the `j`-row is exactly `j` (its section 7). This is the object E2 names. |
| [h4-k2-graph-lambda-tube](h4-k2-graph-lambda-tube.md), sections 0-8 | **read in full.** Proves the star-shaped d-free tube for `f` and `Ghat`, with `|Ghat| <= 11/9` (**its section 6, eq (6.1)**, correcting the second pass's "section 5"); reduces the full polydisc to the named sorries EXT and IC. |
| [h41-section-chart-uniform](h41-section-chart-uniform.md), sections 1, 3, 5 | **read in full.** The crude raw drift `rho |B-B_0| <= C_B p^6` (section 3) with `C_B = 4 pi * 221184 gamma`, and the remark "Note 185 claims a much smaller drift ... after normal form. I do not use it." |
| [CORE-H-k2-graph](CORE-H-k2-graph.md), sections 2-3 | **read.** Strategy 2 (the d-free normal form), with the input list CH-lambda, P-HAM, TW-data, H-graph, and "complete implication, inputs open". |
| [H-ROUND3](H-ROUND3.md), the k2 section | **read.** Obligations list: E1-E3, CH-lambda, and ORBIT-IN-X are open; strict closure: no. |
| [LEAF_B.md](../../LEAF_B.md) sections H, H6, H7; [H-README.md](H-README.md) | **read.** H6 statement; the status vocabulary (proved / proved-conditional / reduced) and the strict-closure rule ("no `sorry`, no hand join that is only read, no open reduction"). |
| [note 185](../notes/185-b-shrinking-band.md), sections 1-4 | **quoted through the leaves; not read directly this pass.** Its H6 statement, `t = (I-I_infty)/p^2`, and the claim "after normal form" of exponentially small drift are cited only as the leaves cite them. Nothing here rests on the note. |
| notes 184, 52, 89, 95, 100, 183; Neishtadt 1984; Arnold-Kozlov-Neishtadt; Herman | **not read.** Nothing here rests on them. |

No float run is used. The program checks scalar and exponent arithmetic. Every analytic and
dynamical statement is a hand argument or part of the one named object (CH-lie, with P-HAM and E2).

## 1. Setting, and the corrected statement

Fix the masses. Put `y = p^(-3)`, `0 < p < p1`, `exp(-a y) <= d <= d0 < 1`. A chart carries the
coordinates `x = (theta, t, z)`, `lambda` the inner mean longitude. In the **lambda clock**
(`lambda' = 1`) the field is

    x' = f(x) (F(x) + R(lambda, x)),

    |f| <= C_f p^3,   |F| <= g0,   |R| <= eps := C p^3 exp(-c0 y),

with `F` **lambda-free** (the normal form, the lambda-mean of the slow field) and `R` the
oscillating remainder. The autonomous (normal) field drops `R`: `x' = f(x) F(x)`.

The real band is

    X = { d <= t <= 7d,  a in [4/5,6/5],  |kappa|,|eta| <= 1/4,  |c| <= 1/2,  |v| <= v0, real angles },

of width `6d` in `t` and fixed (mass-only) width in every other coordinate. Its `j = t/d` image is
`[1,7]`; the graph band of the S4 consumers is `[2,5]` inside it. Let `Xtilde` be a `d`-free
complex polydisc neighbourhood on which `f`, `F`, `R` are holomorphic with the bounds above.

> **Lemma (ORBIT-IN-X).** Let `x_0 in X` have `t`-margin `M := min(t_0 - d, 7d - t_0) >= d`
> (for instance the chart is recentred so that the start is the centre of the `t`-band, giving
> `M = 3d`), and suppose every other coordinate of `X` takes at `x_0` a value at a distance from
> that coordinate's boundary that is bounded below by a mass-only positive constant (so, in
> particular, exceeding the `O(p^3)` autonomous excursion and `eta`, the autonomous orbit stays
> `eta`-interior in that coordinate). Then, given the named inputs of section 5 (CH-lie with P-HAM,
> hence E2 and the comparison E3), the **real** lambda-clock orbit from `x_0` stays in `X` for
> `lambda in [0, 2 pi]`.

The `t`-margin is the binding one, and it must be a *positive* one: Theorem D(i) needs the
autonomous `t` strictly `eta`-inside the band, i.e. `M > eta`, not merely `M > 0`. A start merely
*interior* in `t` with `0 < M < eta` is **not** covered and need not be contained, since the
comparison then only bounds the real orbit to within `eta` of the autonomous one and the boundary
is reachable. Section 5 supplies `eta < d`, so the hypothesis `M >= d` is exactly what the proof
consumes, and the second pass's "interior" is still too weak. The requirement in the other
coordinates is the correction to the second pass (correction 2): the autonomous orbit moves each
other coordinate by `O(p^3)`, so a boundary start there need not stay interior, and the first-exit
step of Theorem D would not close. The distance must therefore be bounded below by a mass-only
constant, not merely be positive: a start that approaches a boundary like `exp(-b y)` (`b > 0`,
`y = p^(-3)`) has distance below the `O(p^3)` excursion for large `y`, and the lemma is not
claimed there. The consumers only use starts in `B = S^1 x [2,5]`, whose
`t`-margin is at least `d` and whose other coordinates are interior, so the corrected hypothesis is
met downstream.

The statement is the parent's section-6 sorry, read as a statement about the **real orbit in the
normal-form chart** (section 4: the same physical orbit in the raw chart does not satisfy it
[out of reach of the crude estimate]). It is not supplied by Theorem A, which is a statement about
the field on the tube.

## 2. Theorem D: the exact dichotomy (proved by hand, arithmetic checked)

Let `x_F(lambda)` be the autonomous orbit of `x' = f F` from `x_0`, `gamma(lambda)` the real orbit
from the same `x_0`. The comparison of the two flows (Gronwall on the difference; return-comparison
section 3, exp-small-drift leaf) gives a constant `eta` with

    |gamma(lambda) - x_F(lambda)|_inf <= eta

for every `lambda` in the (closed) interval on which both orbits lie in `Xtilde`. Write
`t_F`, `t_gamma` for the `t`-coordinates, and

    L := t_0 - d > 0,   U := 7 d - t_0 > 0      (the two t-margins of the start).

> **Theorem D.** With `x_0` interior and the comparison above:
> **(i) [containment]** If for every `lambda in [0,2 pi]` the autonomous `t`-value satisfies
> `t_F(lambda) - d > eta` and `7 d - t_F(lambda) > eta`, and every other coordinate of `x_F(lambda)`
> lies at distance `> eta` from its boundary, then `gamma(lambda) in X` for every `lambda in [0,2 pi]`.
> **(ii) [exit]** If for some `lambda* in [0,2 pi]` one has `t_F(lambda*) - t_0 > U + eta`, then
> `t_gamma(lambda*) > 7 d` (and symmetrically for the lower margin).

**Proof.** *(i)* `gamma(0) = x_0 in X°` and `X` is closed, so if `gamma` ever leaves `X` there is a
first contact `lambda*` with `gamma(lambda*) in ∂X` and `gamma(lambda) in X` for `lambda < lambda*`.
On `[0, lambda*]` both orbits lie in `Xtilde` (`gamma` in `X` by definition of first contact; `x_F`
in `X°` by hypothesis), so the comparison holds at `lambda*`. In the `t`-coordinate,
`d < t_F(lambda*) - eta <= t_gamma(lambda*) <= t_F(lambda*) + eta < 7 d`; the same strict inequality
holds in every other coordinate. So `gamma(lambda*) in X°`, contradicting `gamma(lambda*) in ∂X`.
Hence no contact. *(ii)* `t_F(lambda*) > t_0 + U + eta = 7 d + eta`, so
`t_gamma(lambda*) >= t_F(lambda*) - eta > 7 d`. ∎

The theorem is exact: it is the triangle inequality plus one first-exit step. The program checks
the arithmetic (`containment_from_an_eta_interior_autonomous_orbit`,
`exit_from_an_autonomous_overshoot`). Note it uses the **pointwise** comparison, not an endpoint
value; this is the fix to the second pass's loose citation of an endpoint-only statement.

**The criterion is a two-sided sandwich, not a biconditional.** Theorem D(i) and the triangle
inequality give two directions on `t_F = t_F(lambda)`:

    (sufficient)  t_F in (d + eta, 7 d - eta) for all lambda   =>   ORBIT-IN-X holds;
    (necessary)   ORBIT-IN-X holds   =>   t_F in [d - eta, 7 d + eta] for all lambda.

The two sets differ by `2 eta`: sufficiency needs the autonomous orbit **`eta`-inside** the band,
while containment only forces it into the **`eta`-expanded** band (the band widened by `eta`). So
the biconditional "ORBIT-IN-X iff the autonomous orbit is strictly `eta`-inside" would be **false**:
a value `t_F = d - eta/2` (outside the band) is consistent with `t_gamma = d + eta/4 in [d, 7d]` and
hence with containment. (The program checks the sufficient half
`containment_from_an_eta_interior_autonomous_orbit` and the necessary half
`containment_forces_the_autonomous_orbit_into_the_eta_neighbourhood_of_the_band`, whose output is
`t_F in [d - eta, 7 d + eta]`. The second pass called this last set "the `eta`-depleted band", which
it is not: it is the `eta`-*expanded* band; the depleted band `[d + eta, 7 d - eta]` is the
hypothesis of the sufficient half, not the conclusion of the necessary half.) What both directions
do establish, and all this leaf needs, is that the load-bearing object is the autonomous
**excursion** `t_F(lambda) - t_0`, controlled against the band margins by `eta`; it is **not** the
vanishing of the action row `F^t`.

**Caveat on the necessary half.** It uses the pointwise comparison at every `lambda`, which is
available only on the interval where both orbits lie in the tube `Xtilde`. If the autonomous orbit
left the tube the bound would not force it back into the expanded band. The sufficient half (the
direction the parent uses) carries no such caveat: it assumes `x_F` stays `eta`-interior, hence in
the tube. The exit direction (ii) likewise needs the comparison at `lambda*`; taken with `x_F` still
in the tube it is immediate, and it is used only as the qualitative counterpart of the sandwich.

## 3. E2 is sufficient, and not necessary

**E2 is sufficient.** If the action row vanishes identically, `F^t = 0`, then `t_F(lambda) = t_0`
for every `lambda`; the autonomous `t`-excursion is `0`. With `eta < L` and `eta < U` (which the
margin gives, section 5), Theorem D(i) applies and the real orbit is contained. This is the
direction the parent uses. The program checks it (`a_vanishing_action_row_keeps_the_band`). E2 is
exact for a `lambda`-free canonical normal form: in canonical coordinates conjugate to `(lambda,t)`,
`t' = -d K_nf / d lambda = 0` identically (symplectic-lie Theorem B; nf-ham-zero-drift section 7).
No area-preservation or flux argument is involved.

**E2 is not necessary: a counterexample.** The second pass inferred the converse from "a nonzero
`d`-free analytic `F^t` is `>= c p^k` at some point of the circuit". That is false, because `F^t`
may depend on `t`, which on the band is only `O(d)`. Take the autonomous field with

    F^t(x) = c t,     c > 0 mass-only.

Then `F^t != 0` on `X` (indeed `F^t >= c d > 0`), so E2 fails, yet `t' = f c t` integrates to
`t_F(lambda) = t_0 exp( c int_0^lambda f d lambda' )`. Since `0 < f <= C_f p^3`, the exponent lies in
`[0, 2 pi C_f p^3] =: [0, M_1]`; for `c M_1 <= 1`, `e^z <= 1 + 2 z` on `[0,1]` and
`e^{-z} >= 1 - z`, so both `t_F - t_0` and `t_0 - t_F` are at most `2 c M_1 t_0`, whence

    |t_F(lambda) - t_0| <= 2 c M_1 t_0 <= C p^3 t_0 <= C p^3 * 6 d < d / 2

for small `p`. The autonomous orbit stays in `[1.5 d, 6.5 d]`, strictly inside the band, and
Theorem D(i) gives containment, with `F^t` not identically zero. So containment does **not** force
`F^t = 0`; the second pass's "if and only if" is corrected to "implies". The program checks the
final scalar step (`a_nonzero_linear_action_row_need_not_leave_the_band`), using the hypothesis
`12 A c p^3 <= 1` with `A` a mass-only constant.

Two remarks bound the damage. First, the counterexample concerns **one circuit**: the excursion is
`O(p^3 d)` per circuit, so after `~ p^(-3)` returns a nonzero row would move the orbit out — E2 is
still what keeps the orbit in the band at **every** return, which is what U2 iterates. Second, for
the **actual** object the row does vanish (E2 from the canonical normal form), so the corrected
weaker statement is enough: the parent's route needs only "E2 implies containment", and that stands.

**Why E3 alone does not give containment.** The comparison `eta` bounds `|t_gamma - t_F|`; it says
nothing about how far `t_F` wanders. Without E2 the autonomous excursion can exceed the margin
(the constant-drift model of the exp-small-drift leaf section 4: area preservation permits a
constant `j`-drift, which is `>> d`). So containment is E2, given the comparison.

## 4. The raw chart: the crude estimate is at the band scale (corrected)

With no normal-form change of coordinates, h41 section 3 gives the drift of `t = -rho B / p^2` over
one arc:

    rho |B - B_0| <= C_B p^6,   i.e.   |Delta t| <= C_B p^4,   C_B = 4 pi * 221184 gamma.

This is an **upper** bound. Containment needs `2 C_B p^4 <= d`, i.e. `p^4 <= d / (2 C_B)`
(`twice_the_raw_drift_needs_the_fourth_root`), which is `p <= c_B d^(1/4)`. At the floor
`d = exp(-a/p^3)` one has `d < p^4` for large `y` (`the_floor_is_below_every_power_of_p`, a named
textbook sorry), so `2 C_B p^4 <= d` would force `2 C_B < 1`
(`the_crude_raw_estimate_does_not_prove_containment`). The actual `C_B` is of size `2.8e6 gamma`,
so the condition fails by many orders of magnitude.

**What this shows, and what it does not.** It shows the **crude** raw estimate is too weak at the
floor: an upper bound above the band width cannot establish containment. It does **not** show that
the raw orbit leaves the band — a smaller true raw drift is not excluded by an upper bound (this is
the correction to the second pass's "the lemma is false in the raw chart"). The honest conclusion is
that **CH-lambda and Theorem A do not by themselves imply ORBIT-IN-X**: Theorem A constrains the
*field* on the tube, whereas containment is a statement about an *orbit*, and it is the normal-form
change of coordinates (which gives E2, a zero autonomous excursion) that delivers it. h41 states
the same conclusion in words: "Note 185 claims a much smaller drift ... after normal form. I do not
use it."

## 5. E1, E2, E3 from one object: CH-lie and the clock

E2 and E3 are consequences of a single analytic object, the full-polydisc strengthening of CH-lambda
that the sibling leaves carry.

> **CH-lie (the one named analytic object).** There are mass-only `rho, c_*, c^*, C_T` and a `d`-free
> positive `sigma0` such that for every `0 < d <= d0` the following hold on the polydisc `Xtilde` of
> radius `sigma0` about every point of the real band. The Poisson Hamiltonian `K` is holomorphic,
> real on the real set, `2 pi`-periodic in `lambda`. With `K_0 = <K>_lambda` and `P = K - K_0`, one
> has `|P| <= mu := C_T p^3`, `c_* <= |d_t K_0| <= c^*`, the slow derivatives of `K_0` are `<= C_T mu`,
> and `f` is `lambda`-free with `|f| <= C_f p^3`. The full polydisc is needed because the Lie
> generator and every Cauchy estimate sit on it.

Given CH-lie and the clock identification, the sibling leaves prove:

* **E1 (exponential remainder).** The lambda-clock remainder after `n ~ p^-3` steps is
  `|R| <= C p^3 exp(-c0 y)` with `c0` free of `d` (symplectic-lie Theorem A, Corollary D).
* **E2 (no action drift).** The normal-form `t`-row is identically zero (symplectic-lie Theorem B;
  nf-ham-zero-drift section 7). So `D_F equiv 0`.
* **E3 (comparison, power loss only).** The real and normal return maps differ in `C^5` by
  `C p^{-m} d^{-q} exp(-c0 y)` with `q = 15/2` (symplectic-lie Theorem C) or `17/2` conservative
  (return-comparison, exp-small-drift).

**The corrected E3 description.** The second pass said "its `C^0` consequence is
`eta = O(exp(-c0 y))`, before any power of `d`". That misstates the source. Return-comparison (7) is

    |delta x| <= C eps p^{-3} d^{-3/2},      eps = ||R_n||_{C^9},

which carries a power of `d`, and (12) gives the rate `c0 - 5 a / 2 - o(1)` in `j`, not `c0`. In the
`t`-coordinate (dividing `delta x` by nothing; `t` is a slow coordinate of `x`),

    eta <= C p^{-3} d^{-3/2} eps <= C exp(-(c0 - 3 a / 2) y)      at d >= exp(-a y),

absorbing the fixed `p`-power into `C` and using `d^{-3/2} <= exp(3 a y / 2)`. Compare with the
margin `M >= d = exp(-a y)`:

    eta < M   for small p   iff   c0 - 3 a / 2 > a   iff   c0 > 5 a / 2

(`the_t_row_rate_beats_the_margin`, `the_t_row_rate_condition_is_the_five_halves_bound`). With the
H6 cutoff `a = c0 / N_H`, `N_H = B + J + 11 >= 18`, one has `5 a / 2 <= 5 c0 / 36 < c0`
(`the_h6_cutoff_meets_the_five_halves_bound`). So on the whole H6 range the comparison beats the
margin, and Theorem D(i) gives containment. The downstream C4 threshold `beta = c0 - 17 a / 2 > 6 a`
is `c0 > 29 a / 2` (`beta_above_six_a_gives_c0_above_twenty_nine_halves_a` and its converse); it is a
consequence for the graph transform and is not used by this leaf.

**One caveat.** E2 is not a consequence of CH-lie by itself. The sibling leaves derive it only after
identifying the lambda clock with the Poincare Hamiltonian `K_P` on the energy shell (P-HAM in
symplectic-lie section 2, nf-ham-zero-drift sections 3-4). So the honest input list is CH-lie plus
P-HAM, not CH-lie alone.

**EXT and IC, the residual of CH-lie.** The lambda-tube leaf proves the star-shaped tube (`Re u > 0`)
with mass-only bounds on `f` and `Ghat` (`|Ghat| <= 11/9`, its section 6 eq (6.1)), reaching
`Re t = 7 d + sigma0`, and reduces the full polydisc to EXT (single-valued continuation of the
averaged field around the apse direction) and IC (the coordinate-authority interface between the
dependent section coordinates and the six chart coordinates of note 184). On the star the objects are
`f = K^2 u^2/(H^3 n(a))` and `Ghat = X_x/(1 + f g1)`, whose `theta`-dependence enters through
`u = 1 + A.N` and `w = q K u / H^2` to **nonnegative** powers (`u^2` in `f`, `u^1` in `w`), and the
tide `calF, Theta` vanish at `u = 0` (arc-field section 2). So the numerators `f, X_x, calF, Theta`
have no inverse power of `u` or `R`; the Kepler data is polynomial in `u`, and EXT is a continuation
question (nonvanishing of `1 + f g1` and single-valuedness of the chart coordinates around the apse),
not a pole. The program records the `u`-polynomiality (`f_and_w_are_polynomial_in_u`). I do **not**
prove EXT or IC.

## 6. Consequence for the S4 consumers U1 and U2

* **U1 (degree and lift).** U1 needs `e1 = mu - lambda - omega0` small in C^0 on `B = S^1 x [2,5]`,
  and needs the return map to exist on `B`. ORBIT-IN-X (for each `t_0 in [2d, 6d]`, then the band
  `[2,5]` by interior trim) is what makes the return map exist; E3 then makes `e1` small. U1 uses
  ORBIT-IN-X only through the existence of the return map.
* **U2 (location and graph form).** U2 needs `r = 0` to be a graph `j = c(lambda)` and the invariant
  circle inside `3.3 < j < 3.7`. The barrier/graph argument iterates the return map on `U`, so the
  real orbit must stay in `U` at **every** return: the one-circuit statement applied at each return.
  Given E2 the returns satisfy it, and the exponential smallness keeps the `j`-error below the `0.4`
  margin of `I0`. This is why E2 — not merely the one-circuit counterexample — is what U2 needs.

Neither consumer needs more than ORBIT-IN-X with a `d` margin; neither is proved here.

## 7. What is shown, what is not, and the joins

**Shown (hand, complete).**

* Theorem D, the exact dichotomy: the first-exit step for containment and the triangle-inequality
  exit, with the pointwise comparison and the `t`-margins `L, U` (section 2). Arithmetic checked.
* The criterion as a two-sided sandwich: an `eta`-interior autonomous orbit forces containment
  (sufficient), and containment forces the autonomous orbit into the `eta`-expanded band
  (necessary); the two sets differ by `2 eta`, so this is a sandwich, not a biconditional
  (section 2). Each half checked.
* E2 is sufficient; E2 is not necessary. The counterexample `F^t = c t` (section 3) refutes the
  second pass's "iff". Arithmetic checked.
* The raw-chart correction: the crude estimate is at the band scale, so it does not establish
  ORBIT-IN-X; it does not refute it either (section 4). Checked.
* The E3 rate in the `t` coordinate and the margin comparison `c0 > 5 a / 2`, met by the H6 cutoff
  (section 5). Checked.
* The observation narrowing EXT to a continuation (`u` appears only to nonnegative powers;
  `calF, Theta` vanish at `u = 0`) (section 5). Checked.

**Named inputs, not shown.**

* **CH-lie** (the d-free full-polydisc symplectic tube), with named sub-steps **EXT** and **IC**.
* **P-HAM** (the Poincare clock identification) and the exact zero drift **E2**, both read from the
  sibling leaves and not re-derived. They supply E1, E2, E3.
* Two textbook steps (an exponential decays faster than any power), named sorries in the program.

Program sorries: `exp_beats_any_power_generic`, `the_floor_is_below_every_power_of_p`,
`open_input_d_free_full_polydisc_symplectic_tube`, `open_input_poincare_clock_and_exact_zero_action_drift`.

**Joins made only by reading** (no program checks them).

* J-units: `j = t/d`, so the S4-consumer band `[2,5]` of `I0` sits inside the `[1,7]` image of `X`.
* The parent's ORBIT-IN-X (section 6) is read as the **real-orbit** containment statement in the
  normal-form chart, not as a statement about the field on the tube.
* The crude drift `rho|B-B_0| <= C_B p^6` of h41 section 3 is read as `|Delta t| <= C_B p^4` because
  `t = -rho B/p^2`.
* The sibling leaves symplectic-lie (Theorems A/B/C) and return-comparison (Lemma RC, (7), (12)) are
  read as supplying E1/E2/E3 from CH-lie / CH-H; I checked their statements, not their proofs.
* The clock identification P-HAM (symplectic-lie section 2, nf-ham-zero-drift sections 3-4) is read,
  not re-derived.

**Corrections recorded here (to the second pass, and to the third pass's own overstatements).**
(1) the second pass's "iff `F^t = 0`" is now "`F^t = 0` implies containment", and the third pass's
replacement "iff the autonomous orbit is `eta`-inside" is corrected to the sandwich (section 2);
(2) the lemma now requires the `t`-margin `M >= d` and, in every other coordinate, a distance to
the boundary bounded below by a mass-only constant, not mere interiority and not a merely positive
distance that can fall below the `O(p^3)` autonomous excursion (section 1); (3) the
raw-chart claim is now "does not establish", not "refutes" (section 4); (4) the E3 description is
corrected (section 5); (5) the `|Ghat| <= 11/9` bound is cited to lambda-tube section 6, eq (6.1).

**Consequence for the parent.** The parent's Corollary C lists "the staying of the orbit in the
chart" as a named sorry. This leaf shows it is E2 (the exact zero action drift of the canonical
normal form) together with the comparison E3, both supplied by CH-lie and the clock identification.
The residual is EXT and IC. No mathematical claim is bent to make progress: the two hypotheses
tightened — the `t`-margin `M >= d`, and a mass-only lower bound on the distance to the boundary in
every other coordinate (section 1) — are exactly what the proof consumes (an `eta`-interior margin
in `t`, and room for the `O(p^3)` autonomous excursion in the other coordinates), and the one claim
weakened, the false biconditional (section 2), was false as stated. No case is dropped, and no
float is used as proof.

## 8. Checks

```
uv run chemlean three_bodies/leaves/h4-k2-graph-orbit-in-x.chem.py
uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-orbit-in-x.chem.py
uv run ruff check three_bodies/leaves/h4-k2-graph-orbit-in-x.chem.py
uv run ruff format --check three_bodies/leaves/h4-k2-graph-orbit-in-x.chem.py
```

Exact results: `chemlean` prints

    the containment criterion is the autonomous excursion; a nonzero d-free action row
    can still be contained; the raw crude estimate is at the band scale; CH-lie, P-HAM and E2
    named open

and `not finished (20 theorems; resting 4 on sorry, 16 on assumptions)`. `--sorries` lists four:
`exp_beats_any_power_generic`, `the_floor_is_below_every_power_of_p`,
`open_input_d_free_full_polydisc_symplectic_tube`,
`open_input_poincare_clock_and_exact_zero_action_drift`. `ruff check` reports "All checks passed";
`ruff format --check` reports "already formatted". No float run. The full-repo pytest, ruff and
`general_theorem --sorries` belong to the final judge.
