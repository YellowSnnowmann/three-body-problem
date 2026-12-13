# h4-k1-data-cart-clock-cancel: the chi-clock's d-power cancels at one point

Lemma `h4-k1-data-cart-clock-cancel`, kind computation. It supplies the clock factor of the
Cartesian S4a ([h4-k1-data-cart-s4a](h4-k1-data-cart-s4a.md)) and the clock step of
[r3-k1-data-s4a-chart-transfer](r3-k1-data-s4a-chart-transfer.md). Program:
[h4-k1-data-cart-clock-cancel.chem.py](h4-k1-data-cart-clock-cancel.chem.py).

**Status: proved-conditional; the d-freeness is proved, and the number 16 is exactly
characterised (it is not a universal constant).** Four statements, which have different truth
values, are separated.

* **(a) The identity.** `c = R^2/H = |Y'|^2/(p^3 Lambda)`, exactly, from `R = |Y'|/p^2` and
  `H = Lambda/p`. Proved, no hypothesis, no `sorry`.
* **(b) The d-free pointwise bound.** At a point `z` of the relative Cartesian tube about a real
  centre, with `|y| >= r0 > 0` and a band `0 < Lambda_- <= Lambda`,

      |c(z)| |y|^{-3} <= L(z)^2 / (Lambda_- r0) |p|^{-3},     L(z) = |Y'(z)|/|y| <= 1+sigma
                                                                        (Hermitian)
                                                                      <= 1+sqrt(3) sigma
                                                                        (polydisc).

  The right side has **no power of d**. Proved by hand and by exact rational arithmetic. The only
  inputs read (not derived here) are the tube convention and floor, and the band: J1 and J2 below.
  **No chart variable and no use of the refuted outer Kepler chart is made.** `Lambda = |Y' x V'|`
  is Cartesian, and the band is a bound on that Cartesian quantity.
* **(c) The number 16.** The constant in (b) is `16` exactly when `Lambda_- r0 >= L(z)^2/16`. This
  is a **condition**, not a theorem: it holds at a real point of the arc (`L = 1`, arc floor
  `r0 = 1/8`) for every `K >= 1`, and over the complex tube (`L = 1+sigma`) only when
  `K >= 4(1+sigma)^4 = 4.7095` (floor `1/16`) or `K >= (1+sigma)^4 = 1.1774` (floor `1/8`). At
  `K = 1` the tube constant is `625/36 = 17.36 > 16`.
* **(d) The band is necessary.** Without any lower bound on `Lambda`, no constant independent of
  `Lambda` bounds `|c| |y|^{-3}`; the exact counterexample is section 5. This holds at real points
  (`V'` parallel to `y`) and in the complex tube.

So the substantive content of the lemma — *the clock is not a source of d once it is paired with
the weight at one point* — is proved. The displayed number 16 is a value of the constant under an
explicit condition. Nothing was weakened to make the proof pass: the correction is in the
constant only, never in the exponent or the domain.

## 0. Sources, and which were read

Read in full for this revision:

* [r3-k1-data-d-free-induction-constants.md](r3-k1-data-d-free-induction-constants.md). Its tube
  `T_tau(c)` (widths `|y|` in `Y'`, `c_m |y|^{-1/2}` in `V'`), its weight `|y|^{-3}`, and the floor
  `|y| >= r0 = 1/16`. (Its own hypotheses R, N, S, J, O, D1 are open there; that is its status, not
  this leaf's.)
* [r3-k1-data-real-set-constants.md](r3-k1-data-real-set-constants.md). The box clause
  `|Y'| >= 1/16` (i) and the arc upper bound `|Y'| <= 4 rho K/d` (ii).
* [r3-k1-data-s4a-chart-transfer.md](r3-k1-data-s4a-chart-transfer.md). Sections 0, 1, 2, 7: the
  clock `c = R^2/H`, the weight `|y|^{-3}`, the pointwise-vs-sup distinction, and the claim "the
  weight cancels the clock". This leaf proves that claim and corrects its constant.
* [h4-k1-data-cart-s4a.md](h4-k1-data-cart-s4a.md). Section 4 proves the arc band
  `sqrt(K)/2 <= Lambda <= 2 sqrt(K)` (the *value* half of J1). The parent's factor-`8` clock bound
  `|c| <= 8|y|^2/(Lambda_-|p|^3)` (with `|Y'(z)| <= 2|y|`) is **not** here; it is in
  [r3-k1-data-s4a-chart-transfer](r3-k1-data-s4a-chart-transfer.md) section 1, listed above.
* [h4-k1-data-cart-real-geometry.md](h4-k1-data-cart-real-geometry.md). Section 5 proves the arc
  band `sqrt(K)/2 <= Lambda <= 3 sqrt(K)/2` from `rho H = |L-s|`, `|L| = rho sqrt(K)/p`,
  `|s| <= 11/10`; section 1 defines the Cartesian tube `T^C_sigma`; (A) gives the arc floor
  `|Y'| >= 1/8` and `|V'| <= 4 sqrt(K)`. This is the *proof* of J1 and the sharper floor of J2.
* [h4-k1-data-cart-data-complete.md](h4-k1-data-cart-data-complete.md). Section 2: the real set `K`
  and `|Y'| >= 1/16`, `|Y'| <= 4 rho K/d`.
* [r3-k1-data-outer-relative-chart.md](r3-k1-data-outer-relative-chart.md). Its counterexample B is
  the geometric content of section 5 here: a relative tube with no `Lambda` lower bound contains
  radial points, `Lambda -> 0`.

Read in part:

* [h4-k1-data-cart-c9-cauchy.md](h4-k1-data-cart-c9-cauchy.md), header and sections 2, 4, 5. Its
  **current** version (**status: reduced**) overturns the earlier refutation: it claims the plain
  Cartesian `C^9` norm **is** `d`-free (`beta0 = 0`), because the `V'`-dependence is graded and the
  crude `V'`-derivative count is unattained; its closure is open (its own S2). An earlier version of
  that leaf reached the opposite verdict (`beta0 = 3/2` or `7/2`). That is a different lemma (the
  norm of derivatives), not this one (the pointwise product), and this leaf does not rest on either
  verdict.

Quoted, **not read here**:

* `r2-g2-arc-field-bounds-chi-clock` is reached only through the S4a leaf's quote of its clock
  `dchi/dt = H/R^2`. The identity used in section 1 is re-derived from the definitions.
* Note 183, and `r2-g2-normal-form-domain-contains-arc`, are read inside the two referenced leaves;
  they are not opened for this one. Nothing rests on them beyond the joins named below.

No paper is used. No float run is used; every number in the program is an exact rational.

## 1. The identity, exactly

Work in the scaled Cartesian variables `(q, u, Y', V')` with the parameter `p`, all in `C^3`, as in
the d-free induction leaf. Put

    R = |Y'|/p^2,       H = Lambda/p,       Lambda = |Y' x V'| = (Y'.Y')^(1/2) on real points,

where `|Y'|` is the Hermitian norm and `Y' x V'` the bilinear cross product. By definition

    c := R^2/H = (|Y'|^2/p^4)/(Lambda/p) = |Y'|^2 / (p^3 Lambda).                    (1.1)

This is an identity: multiply `H c = R^2` by `p^4` and use `|Y'|^2 = Y'.Y'` at real points. The
program checks (1.1) at exact rationals, including `p != 1`
(`the_chi_clock_is_the_scaled_radius_squared_over_the_angular_rate`). No approximation, no `d`, no
chart variable enters (1.1).

In physical variables `R = |Y'|/p^2 = |Y|` is the outer radius and `H = Lambda/p = |Y x V|` the
outer angular momentum, so `c = |Y|^2/|Y x V| = 1/(dchi/dt)`: the clock is the inverse of the
`chi`-time rate (join J3). That reading is a cross-check; the bound below uses only (1.1).

## 2. The pointwise bound, in Cartesian variables

Let `c0 = (q_r, u_r, y, v)` be a real centre of the relative Cartesian tube, with `|y| >= r0 > 0`.
Write `L(z) = |Y'(z)|/|y|` for a point `z` of the tube.

* At a **real** point (e.g. the centre itself, where the remainder is measured), `Y'(z) = y`, so
  `L = 1` **exactly**.
* Over the **complex** tube the outer part is `|Y' - y| <= sigma|y|` (Hermitian), so
  `L <= 1 + sigma =: L_H`. In the per-coordinate polydisc convention `|Y'_i - y_i| <= sigma|y|`
  (the form of `N` in the d-free induction leaf), `|Y' - y| <= sqrt(3) sigma|y|`, so
  `L <= 1 + sqrt(3) sigma <= 1 + (7/4) sigma =: L_P` (`sqrt(3) <= 7/4`, as `(7/4)^2 > 3`).

Assume `Lambda` at the point lies in a band

    0 < Lambda_- <= Lambda.                                                          (J1)

This is a bound on the Cartesian quantity `Lambda = |Y' x V'|`; it is not a chart coordinate.

For a point `z` of the tube, with `L = L(z) <= 1` (real) or `<= L_H`, `L_P` (complex):

    |c(z)| |y|^{-3} = L^2 |y|^2 / (|p|^3 Lambda |y|^3) = L^2 / (|p|^3 Lambda |y|)
                    <= L^2 / (|p|^3 Lambda_- r0).                                    (2.2)

The first equality is the program's
`two_powers_of_the_outer_scale_cancel_the_three_of_the_weight`; the two inequalities are
`the_clocked_weight_is_bounded_by_a_constant_free_of_d`. The right side of (2.2) is built from
`sigma`, `r0`, `Lambda_-` and `p` only: it has **no power of d** and no chart variable.

Read (2.2) as: the clock carries two powers of the outer scale `|y|` (through `|Y'|^2`), the weight
carries three powers of `|y|^{-1}`, and at one point the product carries `|y|^{-1}`, bounded by
`1/r0`. The two remaining factors, `(|Y'(z)|/|y|)^2 = L(z)^2` and `1/Lambda`, are absorbed into the
mass constant. They are `d`-free.

## 3. The exact constant, the real/tube distinction, and the number 16

Put

    C(L, Lambda_-, r0) = L^2 / (Lambda_- r0).                                        (3.1)

The program checks (3.1), that it is sharp (section 6), and that

    C <= 16  <=>  Lambda_- r0 >= L^2/16.                                             (3.2)

Instantiate on the arc, `Lambda_- = sqrt(K)/2` (J1), with `sigma = 1/24`,
`(1+sigma)^2 = 625/576`. Two floors occur: the box floor `r0 = 1/16` (of `K`, real-set-constants
(i)), and the arc's own floor `|Y'| >= 1/8` (real-geometry (A)). Four rows, per point:

| evaluation | floor `r0` | arc constant `C` | `16` needs |
|---|---|---|---|
| real point, `L = 1`   | `1/8`  | `16/sqrt K` | `K >= 1` |
| real point, `L = 1`   | `1/16` | `32/sqrt K` | `K >= 4` |
| complex tube, `L = 1+sigma` | `1/8`  | `16 (1+sigma)^2/sqrt K = 625/(36 sqrt K) = 17.36/sqrt K` | `K >= (1+sigma)^4 = 1.1774` |
| complex tube, `L = 1+sigma` | `1/16` | `32 (1+sigma)^2/sqrt K = 625/(18 sqrt K) = 34.72/sqrt K` | `K >= 4 (1+sigma)^4 = 4.7095` |

(`at_a_real_point_the_constant_is_one_over_band_times_floor`,
`the_arc_constant_is_625_over_18_root_k_with_the_standard_floor`,
`the_arc_floor_one_eighth_halves_the_constant`.) Every entry is `d`-free.

**What the number 16 is.** The displayed `16` is `1/r0` with the parent's floor `r0 = 1/16`, i.e.
the factor `|y|^{-1} <= 1/r0` at one point. The bound is `<= 16 |p|^{-3}` exactly when the *other*
factor `L^2/Lambda_-` is `<= 1`, i.e. `Lambda_- >= L^2` (3.2). On the arc this is
`K >= 4(1+sigma)^4 = 4.7095` for the tube bound with `L = 1+sigma`. So the literal `16` is a value
of the constant under a condition, not a universal. Where the condition fails the constant is larger
but still `d`-free.

**The real/tube distinction matters.** At the real arc point the value is `L = 1`, so the constant
is `16/sqrt K` (arc floor `1/8`) and is `<= 16` for every `K >= 1`. The extra factor `(1+sigma)^2`
appears only in the sup over the *complex* tube, which is what a Cauchy estimate consumes (the
polydisc contour has `|Y'|` up to `(1+sigma)|y|`). The parent's own clock bound
`|c| <= 8|y|^2/(Lambda_-|p|^3)` (chart-transfer section 1) already carries such a factor (`8 = 2^2 *
2`, from `|Y'| <= 2|y|` and `Lambda >= Lambda_-/2`), so the parent never used a literal `16` either;
it used `16` only as the isolated `|y|^{-1}` factor. This leaf makes the two readings explicit, so that no consumer reads
`16` as a bound on the tube sup.

**The polydisc convention** gives, on the arc, `16 (1+sqrt3 sigma)^2/sqrt K = 18.42/sqrt K` (floor
`1/8`) or `32 (1+sqrt3 sigma)^2/sqrt K = 36.84/sqrt K` (floor `1/16`), using the exact rational
bound `sqrt(3) <= 7/4` (`the_polydisc_convention_changes_only_the_constant`). The exponent of `d` is
`0` in every convention; only the constant changes.

**At the marginal mass.** At `K = 1` the tube constants are exactly `625/36 = 17.36` (floor `1/8`)
and `625/18 = 34.72` (floor `1/16`), both `> 16`
(`the_literal_sixteen_fails_at_the_marginal_mass`). With the arc's own floor `1/8` and the real
point, the constant is exactly `16` at `K = 1`. So "16" is right at the real point and wrong for the
tube sup, at the marginal mass.

## 4. The sup of the clock is `d^{-2}`, but the pointwise product is not

On the real set `|Y'| <= 4 rho K/d` (real-set-constants (ii)). Hence the supremum of the clock,
taken separately,

    sup |c| <= (4 rho K/d)^2/(p^3 Lambda_-) = 16 rho^2 K^2/(d^2 p^3 Lambda_-),        (4.1)

grows like `d^{-2}` (`the_sup_of_the_clock_is_quadratic_in_one_over_d`). Separately,
`sup |y|^{-3} = r0^{-3}`. The product of the two sups is

    sup|c| * sup|y|^{-3} = 16 rho^2 K^2 r0^{-3}/(d^2 p^3 Lambda_-),                   (4.2)

also `d^{-2}`, and diverges as `d -> 0`
(`the_product_of_sups_grows_but_the_pointwise_product_does_not`). This is the product the first
attack of S4a used, and why that attack lost `d^{-2}`.

The pointwise product (2.2), by contrast, is `<= L^2/(Lambda_- r0) |p|^{-3}`, independent of `d`.
The two sups in (4.1) and `sup |y|^{-3}` are attained at opposite ends of the orbit (apocentre
`|Y'| ~ 4 rho K/d` against pericentre `|y| = r0`); they cannot be multiplied. This is the whole
reason the outer chart can be dropped from the clock estimate.

## 5. The band is necessary: exact counterexample

The bound (2.2) used only `Lambda >= Lambda_-`. The bare relative tube imposes no lower bound on
`Lambda` at a point. On that bare tube no constant independent of `Lambda` bounds `|c||y|^{-3}`,
and the literal bound with 16 fails.

Take a real centre with `|y| = r0`, and at the point `z` of its tube put

    Y' = (1 + sigma) y   (|Y' - y| = sigma|y|, so z is in the tube),
    V' = v,              v = (5, eta, 0) in a frame with y along the first axis.

Then `Lambda(z) = |Y' x v| = |Y'| eta = (1 + sigma) r0 eta`, because `Y'` is parallel to `y`.
`|v|^2/2 = (25 + eta^2)/2 <= 16` for `eta <= sqrt(7)`, so the centre obeys the speed bound
`|v|^2/2 <= K/|y| = 16 K` with `K = 1`; and `|V' - v| = 0`, so the `V'` width is met. All tube
hypotheses hold, with no bound on `Lambda`. For this point, with `p = 1`,

    |c| |y|^{-3} = |Y'|^2/(Lambda |y|^3)
                 = (1+sigma)^2 r0^2/((1+sigma) r0 eta * r0^3)
                 = (1+sigma)/(eta r0^2)
                 = 256 (1+sigma)/eta = (800/3)/eta.                                  (5.1)

At `eta = 1/100` this is `80000/3 = 26666.7`, far above 16; at any `eta < 50/3` it exceeds 16. The
program checks (5.1) and `product > 16` at `eta in {1/1000, 1/100, 1/10, 1/2}`
(`the_literal_sixteen_fails_for_small_angular_momentum`).

The same happens at a real point: take a real centre with `V' = v` nearly parallel to `y`, so
`Lambda = |y x v|` is small while `|y|`, `|v|` are fixed; then `|c||y|^{-3} = 1/(Lambda|y|)` is
large. Geometrically this is the radial configuration of
[r3-k1-data-outer-relative-chart](r3-k1-data-outer-relative-chart.md) counterexample B: far out,
`V'` is nearly parallel to `Y'`, so `Lambda` becomes small and `c = |Y'|^2/(p^3 Lambda)` becomes
large. The clock is large exactly where `Lambda` is small, and the weight does not control
`1/Lambda`. Therefore the band `Lambda >= Lambda_- > 0` is not a nicety: it is necessary for any
bound on `c`, and the constant depends on `Lambda_-`.

## 6. Sharpness of the constant

The constant `C = L^2/(Lambda_- r0)` is attained in the complex tube, so it cannot be lowered within
these hypotheses. Take a complex tube point with `|Y'| = L_H |y| = (1+sigma)|y|` (the Hermitian tube
boundary), the smallest floor value `|y| = r0`, and `V'` chosen so that `Lambda(z) = Lambda_-`
(possible because the `V'`-tube is an open set on which `Lambda` varies continuously, and
`Lambda(centre) >= Lambda_-`). Then (2.2) is an equality. The program checks this extremal point and
a grid (`the_constant_is_the_square_of_the_scale_over_the_band_times_the_floor`).

On the **arc proper** the two real extreme values `|Y'| = 1/8` and `Lambda = sqrt(K)/2` are not
jointly attained: `Lambda <= |Y'||V'| <= (1/8) 4 sqrt(K) = sqrt(K)/2` would force `|V'| = 4 sqrt(K)`
and `V'` perpendicular to `Y'`, whence `tau = rho(K/|Y'| - |V'|^2/2) = 0`, outside the arc's
`tau >= d/4`. The joint extremum is approached as `tau -> 0^+`, so the arc constant is a strict
upper bound, attained only in the closure. It is the best bound the stated inputs give.

## 7. What this gives the parent

1. **The clock is not a `d`-source.** In S4a every chart row is multiplied by `c = R^2/H`. The
   pointwise bound (2.2) shows the clocked weight `|c| |y|^{-3}` is bounded by a constant in
   `(sigma, r0, Lambda_-)` times `|p|^{-3}`, with **no** power of `d`. The remaining `d^{-9}` of S4a
   therefore comes entirely from the Cauchy radii of the `tau` and `theta` directions, not from the
   clock. This confirms the S4a leaf's section 2 and its `beta0 = 0` for the clock component.
2. **Constant only.** The parent's display should read `C_n p^{n-3}` with `C_n` absorbing
   `L^2/(Lambda_- r0)`, not a literal 16. On the arc (complex tube, floor `1/8`) `C_n` carries
   `625/(36 sqrt(K))` from the clock. Since `K` is a fixed mass constant this is `d`-free and the
   ledger `beta0 = 9`, `beta1 = 0`, `b0 = 36` is untouched. No consumer needs the number 16 itself;
   each needs only that the constant is free of `d`, which (2.2) gives. **No downstream file should
   read "16" literally as a bound on the tube sup.**
3. **No outer chart.** The proof of (2.2) uses `R`, `H`, `Lambda = |Y' x V'|`, `|y|`, `sigma`, `r0`,
   `p` only. None is a Kepler element (`tau`, `e`, `theta`, frame). The band J1 is a bound on the
   Cartesian `Lambda`.
4. **The refutation carried through.** The only false part of the lemma as posed is the numeric 16,
   and on a bare tube the whole bound (any constant). Its consequence is bounded: S4a's conclusion is
   a `d`-free statement with an unspecified constant, and replacing 16 by `C(L, Lambda_-, r0)`
   changes no exponent. G1, G2 and H6 may use the clock estimate, provided they quote the constant
   as `C(L, Lambda_-, r0)` and carry the band J1. The refutation is not an obstruction to the
   exponent.
5. **What it does *not* give.** The pointwise d-freeness of the clocked weight is not the same as
   `d`-freeness of the Cartesian `C^9` norm, which is the separate question of
   [h4-k1-data-cart-c9-cauchy](h4-k1-data-cart-c9-cauchy.md). That leaf's **current** version
   (**status: reduced**) claims the plain Cartesian `C^9` is `d`-free (`beta0 = 0`), overturning its
   own earlier refutation (`beta0 = 3/2` or `7/2`), with an open reduction (its S2). This leaf
   removes the clock from the list of `d`-sources; the derivative-norm question is left to that leaf,
   and is not settled here.

## 8. Joins made by reading

These are not checked by the program, and are the only rests of the proof.

* **J1 (band).** On the arc (and at the centre of the d-free tube) `Lambda = |Y' x V'|` satisfies
  `sqrt(K)/2 <= Lambda <= 3 sqrt(K)/2`, for `p <= 5 rho sqrt(K)/11`. From
  [h4-k1-data-cart-real-geometry](h4-k1-data-cart-real-geometry.md) section 5, **read**, which
  derives it from `rho H = |L-s|`, `|L| = rho sqrt(K)/p` and `|s| <= 11/10`; the same lower bound
  appears as `sqrt(K)/2 <= Lambda <= 2 sqrt(K)` in
  [h4-k1-data-cart-s4a](h4-k1-data-cart-s4a.md) section 4, **read**. I did not re-derive it. It is a
  bound on a Cartesian quantity. **`Lambda_- = sqrt(K)/2` is inherited, not proved here.**
* **J2 (tube and floor).** The relative Cartesian tube is `|Y'-y| <= sigma|y|` (Hermitian) or the
  per-coordinate polydisc `|Y'_i - y_i| <= sigma|y|` (`N` of the d-free induction leaf), giving
  `|Y'| <= (1+sigma)|y|` or `(1+sqrt3 sigma)|y|`; the real point has `L = 1` exactly. The floor
  `|y| >= r0 = 1/16` is the box clause of `K` ([r3-k1-data-real-set-constants](r3-k1-data-real-set-constants.md) (i));
  on the arc `|Y'| >= 1/8` ([h4-k1-data-cart-real-geometry](h4-k1-data-cart-real-geometry.md) (A)).
  Read from those leaves.
* **J3 (clock).** `dchi/dt = H/R^2`, so the `chi`-time field is `c = R^2/H` times the Cartesian
  field. Read from [r3-k1-data-s4a-chart-transfer](r3-k1-data-s4a-chart-transfer.md) section 1 and
  [h4-k1-data-cart-real-geometry](h4-k1-data-cart-real-geometry.md) section 3;
  `r2-g2-arc-field-bounds-chi-clock` is quoted there and **not read** here. The identity (1.1) does
  not need J3; J3 only names the factor as a time change.

## 9. What is not shown, and the status

* The identity (1.1) and the d-free bound (2.2) are fully shown by hand and exact arithmetic, given
  J1 and J2 only for the value and positivity of `Lambda_-` and the tube factor. No `sorry` is used
  other than the three reads J1 to J3.
* The constant `16` holds exactly under (3.2); on the arc at the complex tube it needs
  `K >= (625/576)^2 = 1.1774` (floor `1/8`) or `K >= (625/288)^2 = 4.7095` (floor `1/16`); at a
  real arc point (floor `1/8`) it holds for all `K >= 1`. It is therefore a value of the constant
  under a condition, **not** a universal bound.
* **Strict closure is not claimed.** The reads J1 to J3 are not re-derived here against their
  sources, and those sources are themselves proved-conditional. `Lambda_- = sqrt(K)/2` is inherited.
  And the number 16 needs the condition (3.2). No second agent has checked this chain.

**Status: proved-conditional.** The d-free clock cancellation — the substantive step that removes
the outer chart as a source of `d` — is proved. The exact constant is `L^2/(Lambda_- r0)`; on the
arc it is `16/sqrt K` at a real point (floor `1/8`), `625/(36 sqrt K)` for the complex-tube sup
(floor `1/8`), or `625/(18 sqrt K)` (floor `1/16`).

## 10. Checks

    uv run ruff check three_bodies/leaves/h4-k1-data-cart-clock-cancel.chem.py
    uv run ruff format --check three_bodies/leaves/h4-k1-data-cart-clock-cancel.chem.py
    uv run chemlean three_bodies/leaves/h4-k1-data-cart-clock-cancel.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k1-data-cart-clock-cancel.chem.py

Results (exact):

* `ruff check` and `ruff format --check` both pass.
* `chemlean` prints the six lines recorded above `@main` and then
  `not finished (15 theorems; resting 1 on sorry)`. Fourteen theorems pass on exact rationals: the
  clock identity, the two-scale cancellation, the d-free constant, the general sharp constant, the
  16-versus-band equivalence, the real-point constant, the two arc constants, the polydisc
  comparison, the failure at the marginal mass, the `d^{-2}` sup, the product-of-sups divergence,
  the small-`Lambda` counterexample, and the `d`-independence. The fifteenth
  (`the_read_or_inherited_steps`) rests on J1 to J3.
* `chemlean --sorries` lists exactly the three named reads J1, J2, J3.

No other file was edited, no commit was made, and no full-repo check was run.
