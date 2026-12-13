# Round 3, K1: the outer relative chart of the nearly parabolic outer orbit

Lemma `r3-k1-data-outer-relative-chart`, kind new-math. Serves
`r2-g2-normal-form-domain-contains-arc` (the join N0).
Program: [r3-k1-data-outer-relative-chart.chem.py](r3-k1-data-outer-relative-chart.chem.py).
`uv run chemlean` on it passes. `--sorries` says "not finished (8 theorems; resting 1 on sorry)"
and lists five named gaps (section 8).

**Status: refuted.** The claim as written is false, in three separate ways. Each has an exact
counterexample (section 3). A corrected statement is in section 4. Its two directions are shown by
hand in sections 5 and 6, given the joins below. Nothing was weakened to get it: the corrected
statement has smaller tubes, and the sizes are shown to be sharp.

## Joins by reading, and sources

* J1. **The chart.** I define the outer chart myself in section 1, from the Kepler problem.
  Where it is the chart of h21 section 2 and h41 section 6 is a **hand join**. Those two files
  were **not re-read**. What I read: section 2 of
  [r2-g2-normal-form-domain-contains-arc](r2-g2-normal-form-domain-contains-arc.md) (**read**, lines
  25 to 125): the formulas `tau = rho (K/|Y'| - |V'|^2/2)`, `p H = |Y' x V'|`, the real set K
  (`|Y'| >= 1/16`, `tau in [d/4, 8d]`), the arc facts `pH >= sqrt(K)/2`, `e(t)^2 = 1 - 2t/(rho K)`.
  In this file `k0` is the mass constant that the other files call `K`, and `K` is the real set.
* J2. **The data tube.** The relative tube `|Y' - y| <= sigma |y|`, `|V' - v| <= sigma |v|`, with
  `sigma = 1/24`, is from [r3-k1-data-relative-cauchy](r3-k1-data-relative-cauchy.md) (**read**,
  sections 1 and 2; its outer part is in `(q, Y')` only, so `V'` enters only through the
  statement of this task). **Hand join:** that the data lemmas use this tube on `(Y', V')` as the
  task says.
* J3. **A band on Lambda.** The set K of section 2 above does not bound `Lambda = |Y' x V'|`
  (it bounds `|c| <= 3/4` with `c = k.m`, which needs `Lambda > 0`, nothing more). Only the arc
  has `Lambda >= sqrt(k0)/2`. The corrected statement assumes
  `0 < Lambda_- <= Lambda <= Lambda_+` on the real set. **Hand join:** that the family gives it.
  (`|L|` is "fixed by the family"; I did not open the file that fixes it.)
* J4. **Inner chart.** `(a, b)` come from the inner Kepler chart of
  [r3-k1-data-saturated-tube](r3-k1-data-saturated-tube.md) (**read**, sections 1 to 3, as
  background only). This file treats only the outer part and `c = k.m`.
* Textbook, **not looked up**: the Kepler elements of a nearly parabolic ellipse in the form used in
  section 1 (I derive what I use, and the program checks it in exact rationals); the identity
  theorem; the principal square root `(1+eta)^(-1/2)` on `|eta| < 1` and its mean-value bound.
* No source on complex Kepler orbits was read. None is used: the chart has an explicit inverse.
* No float run. Everything numeric is an exact rational.

## 1. The outer chart

Constants `rho > 0`, `k0 > 0`. For `(Y, V)` in `C^3 x C^3` with `Y.Y != 0` put `|Y| = (Y.Y)^(1/2)`
(principal root, bilinear dot, as in the saturated-tube lemma) and

    tau  = rho (k0/|Y| - V.V/2),         tau-hat = tau/d,
    Lam  = Y x V   (a vector),           Lambda^2 = Lam.Lam,    p = Lambda^2/k0,
    ev   = (V x Lam)/k0 - Y/|Y|          (the eccentricity vector),
    e^2  = ev.ev = 1 - 2 tau Lambda^2/(rho k0^2),
    m    = Lam/Lambda,   ehat = ev/e,    nhat = m x ehat,
    (cos th, sin th) = (Y.ehat, Y.nhat)/|Y|.

The identity for `e^2` is the standard one. The chart variables are `tau-hat`, `Lambda`, `m`
(two numbers), the direction of `ehat` in the plane `m^perp` (one number, `omega`), and `theta`. That
is six, with `c = k.m` coming from `m`. "Outer angle" is `theta` (the true anomaly), as in note 184 and
h41 (the clock `theta` with `dtheta/dchi = 1 - Omega`; **read** only in the quotes of
`r2-g2-normal-form-domain-contains-arc` and `h41-section-chart-uniform`, grep only). "Outer
eccentricity" is `e`, with `e^2 = 1 - 2 tau Lambda^2/(rho k0^2)`. It is a function of the other
variables, not an extra one.

**The inverse is explicit.** Given `(tau, Lambda, theta, frame (ehat, nhat, m))` put `p = Lambda^2/k0`,
`e^2 = 1 - 2 tau Lambda^2/(rho k0^2)`, `r = p/(1 + e cos th)` and

    Y = r (cos th ehat + sin th nhat),      V = (k0/Lambda) ( -sin th ehat + (e + cos th) nhat ).    (Psi)

Check, in the frame `(ehat, nhat, m)`: `Y x V = r (k0/Lambda)(cos th (e + cos th) + sin^2 th) m
= (p k0/Lambda)(1 + e cos th)/(1 + e cos th) m = Lambda m`. Then `V x Lam/k0 = (e + cos th) ehat +
sin th nhat`, and subtracting `Y/|Y| = cos th ehat + sin th nhat` leaves `e ehat`. The energy:
`V.V/2 - k0/r = (k0^2/(2 Lambda^2))(1 + 2e cos th + e^2) - k0^2 (1 + e cos th)/Lambda^2 =
(k0^2/(2 Lambda^2))(e^2 - 1) = -tau/rho`. So `Psi` is a right inverse of the chart. The program checks
all four identities at 675 rational points (`the_explicit_inverse_is_a_right_inverse_of_the_chart`).
These are polynomial identities in the entries. So they hold wherever both sides are defined, by the
identity theorem on each connected component, and the chart is injective modulo `theta -> theta +
2 pi` there. This is the whole of "holomorphic, injective, holomorphic inverse". It needs no inverse
function theorem. What remains is only the size of the domains. That is where the claim fails.

Singular set of the chart: `Y.Y = 0`, `Lambda^2 = 0` (`m` undefined, and `c`), `e^2 = 0`, `1 + e cos th = 0`.

## 2. The claim

For `sigma in (0, sigma_2]`, `d <= d0`, `sigma_2, d0` depending on masses and `k0` only: the
Cartesian relative tube `R_sigma` of the real set K maps holomorphically and injectively into the
complex chart. The inverse is holomorphic on the complex `sigma'`-tube of the chart (width `sigma' d`
in `tau`, `sigma'` in the rest), `sigma' = sigma'(sigma, masses)`. Both Jacobians are bounded by
`d`-free constants in the relative norms. Consequently N0's tube has `s = 1` for `tau` and `s = 0` for
all else.

## 3. The claim is false: three counterexamples

Real set `K`: `|Y'| >= 1/16`, `tau in [d/4, 8d]`, with `Lambda` in a band (J3). Exact checks are in
the program.

**A. `tau-hat` has Jacobian of order `1/d`.** Take `Lambda_0^2 >= k0/16` and the real centre
`y` with `|y| = Lambda_0^2/k0 >= 1/16`, `tau(y, v) = d`, and `v` real with `Lambda = Lambda_0`
(`|v|^2 = 2(k0/|y| - d/rho) >= Lambda_0^2/|y|^2` holds for `d` small, so `v` exists). Move
`Y' = y(1 + z)` with `V' = v` fixed. Then

    tau(z) = d + rho k0 ( 1/(|y|(1+z)) - 1/|y| ),     d tau/dz at 0 = -rho k0/|y|.

In the relative norm (`|dY'| = |y||dz|`, so `z` is the relative displacement) the derivative of
`tau-hat = tau/d` is `rho k0/(|y| d)` per unit relative displacement. It is of order `d^(-1)`, not `d`-free. At the data lemma's own
width `sigma = 1/24`: for `|y| = 1` and `d <= rho k0/48`,
`tau(1/24) = d - rho k0/25 < 0` (`counterexample_a_negative_tau_inside_the_data_tube`). So `R_{1/24}`
contains real points with `tau < 0` (hyperbolic orbits), a distance `~ rho k0 sigma` from the
band `[d/4, 8d]`, many band-widths away. They are not in any `sigma'`-tube of the chart with
`sigma'` fixed, and the energy, the outer eccentricity `e^2 = 1 - 2 tau Lambda^2/(rho k0^2)` and
`1 - e^2 > 0` are lost. The reason is plain: near the periapsis scale `|y| = O(1)`, `tau` is a
difference of two `O(1)` numbers, `k0/|Y'|` and `|V'|^2/2`, of size `d`. A relative error `sigma`
in either is `sigma/d` in `tau-hat`.

**B. `Lambda`, `m` and `c` have Jacobian of order `d^(-1/2)`, and the tube meets `Lambda = 0`.**
Take the far real centre `R = |y| = rho k0/(2d)`, `|v|^2 = 2d/rho` (so `tau = d`, in the band; the
program checks `R <= 4 rho k0/d`), `v2 = Lambda_0/R`, `v1^2 = |v|^2 - v2^2 > 0`. The real point
`Y' = y`, `V' = (v1, 0, 0)` has `Y' x V' = 0` and `|V' - v|/|v| = v2/|v|`, with

    (v2/|v|)^2 = 2 d Lambda_0^2/(rho k0^2).

So it lies in `R_sigma` as soon as `d <= sigma^2 rho k0^2/(2 Lambda_0^2)`. For every fixed
`sigma` and all small `d`, `R_sigma` contains a real radial orbit. There `m` is not defined. So `c = k.m`,
and with it the whole chart, is not defined on `R_sigma`. The Jacobian is the same size: `d Lam =
y x dV` has size `|y||v| |dV|/|v|`, and `|y||v| = k0 sqrt(rho/(2d))`, against `Lambda_0 = O(1)`.
The cause: far out, `v` is almost parallel to `y`, `sin(angle) = Lambda/(|y||v|) ~ sqrt(d)`.

**C. The outer angle `theta` has inverse Jacobian of order `1/d`.** At apoapsis `theta = pi`,
`V = (k0/Lambda)(0, e-1)` and `dV/dtheta = (k0/Lambda)(1, 0)`. So

    |dV/dtheta| / |V| = 1/(1 - e) >= 1/(1 - e^2) = rho k0^2/(2 tau Lambda^2).

(`counterexample_c_...`.) With `tau <= 8d` this is `>= rho k0^2/(16 d Lambda_+^2)`. The point is in K:
`r_apo = p/(1-e) <= rho k0/tau <= 4 rho k0/d`. So a step of `d` in `theta` already moves `V` by its
own size. The position alone gives a weaker, but still divergent, loss: `d ln r/d theta = e sin th/
(1 + e cos th)`, which at `cos th = (1-2e)/e` equals `sqrt((3e-1)/(1-e))/2 >= 1/(2 sqrt(2(1-e)))`
for `e >= 1/2`. That is `d^(-1/2)`.

So the exponents `s` are, for the three families of variables:
`tau`: 1 (as claimed), `Lambda`, `m`, `c`: `1/2` in the direction Cartesian to chart, and `theta`: `1`.
The claim "`s = 0` for all the others" is false for `theta` (and in the forward direction for `m`).

## 4. The corrected statement

Assume J3 and `d <= d0`, where `16 d0 Lambda_+^2 <= rho k0^2/2` (so `e^2 >= 1/2` on the real set; then
`e` is real, `e <= 1`, `1 - e >= (1 - e^2)/2 = tau Lambda^2/(rho k0^2) >= d Lambda_-^2/(4 rho k0^2)
=: c_1 d`).

Let `T_sigma'` be the chart tube: all complex chart points within `sigma' d` of a real one in `tau`,
within `sigma'` in `Lambda`, in the frame `(ehat, nhat, m)` (as an element of `SO(3, C)`, Hilbert-Schmidt
norm), and within `sigma' (1 - e_0)` in `theta`, where `e_0` is the eccentricity of the real centre.
(Uniform version: `sigma' c_1 d`.)

* **(F) Forward.** There are `sigma_F > 0`, `C_F`, depending on masses, `k0`, `Lambda_pm`, such
  that for `sigma <= sigma_F d` the map `Phi` is holomorphic and injective on `R_sigma`, and
  `Phi(R_sigma) subset T_{C_F sigma/d}`. The exponent is sharp, by A (`tau`) and B (`m`, `c`).
* **(I) Inverse.** There are `sigma_I > 0`, `C_I`, such that for `sigma' <= sigma_I`, `Psi` is
  holomorphic on `T_sigma'`, injective modulo `2 pi` in `theta`, `Psi(T_sigma') subset R_{C_I sigma'}`,
  and the inverse Jacobian is at most `C_I` in relative norms. The widths in `tau` (`sigma' d`) and in
  `theta` (`sigma' (1 - e_0)`) are sharp, by A and C.
* **(N0, consequences).** Compose: `R_{sigma_F d} subset Phi^(-1)(T_{sigma'}) subset R_{C_I sigma'}`
  with `sigma' = C_F sigma_F`. So a normal form on the chart tube `T_sigma'` gives the data bounds of D1
  on the whole chart tube (no `d`-power: relative width `C_I sigma'` is `d`-free), and is
  defined on the Cartesian relative tube of width `sigma_F d`. In the absolute Cartesian tube of N0
  (`|y| >= 1/16`) that is `sigma >= sigma_0 d` with `sigma_0 = sigma_F/16`: **`s = 1` for all variables**,
  not `s = 1` for `tau` only. In the chart, N0's widths are `s = 1` for `tau` and `theta`, `s = 0`
  for `Lambda`, the frame and the inner `a, b, c`.

## 5. Proof of (F)

Let `(y, v)` be a real centre in K, `(Y, V)` complex with `|Y - y| <= sigma|y|`, `|V - v| <= sigma|v|`,
`sigma <= 1/10`. Hermitian norms.

*Facts on the centre.* `|y| >= 1/16`. From `tau >= d/4`: `k0/|y| >= tau/rho >= d/(4 rho)`, so
`|y| <= 4 rho k0/d`. From `|v|^2/2 = k0/|y| - tau/rho <= k0/|y|`: `|v|^2 <= 2 k0/|y|`.
So `|y||v| <= sqrt(2 k0 |y|) <= sqrt(8 rho) k0 d^(-1/2)` (`the_forward_constants`).

*Y.Y.* `Y.Y = y.y (1 + eta)` with `|eta| <= 2 sigma + sigma^2 <= 21/100`. So `|Y|_bil = |y|
(1+eta)^(1/2)` is holomorphic, `Y.Y != 0`. By the mean-value bound `|(1+eta)^(-1/2) - 1| <= |eta|
/(2 (1 - |eta|)^(3/2)) <= (5/7)|eta|`, because `(79/100)^3 >= (7/10)^2`. So
`|1/|Y| - 1/|y|| <= (3/2) sigma/|y|`.

*tau.* `|V.V - v.v| <= (2 sigma + sigma^2)|v|^2 <= (21/10) sigma |v|^2`. So
`|tau - tau_0| <= rho sigma ( (3/2) k0/|y| + (21/20)|v|^2 ) <= rho k0 sigma (3/2 + 21/10)/|y|
<= 58 rho k0 sigma`, using `|y| >= 1/16` (`16 * 18/5 = 288/5 <= 58`). So `|tau-hat - tau-hat_0| <= 58
rho k0 sigma/d`.

*Lambda vector.* `Y x V - y x v = dY x v + y x dV + dY x dV`, and `|a x b| <= |a||b|`, so
`|dLam| <= (2 sigma + sigma^2)|y||v| <= (21/10) sqrt(8 rho) k0 sigma d^(-1/2)`. With `sigma <= sigma_F d` this
is `<= Lambda_-/2` when `sigma_F <= Lambda_- /(4.2 sqrt(8 rho) k0)` and `d <= 1`. Then `|Lambda^2 - Lambda_0^2| <= 2 Lambda_0 |dLam| + |dLam|^2`, which is below `Lambda_0^2/2` when
`|dLam| <= Lambda_-/6` (since `2/6 + 1/36 < 1/2`). Take `sigma_F` so that this holds. Then `Lambda^2 != 0`
and `Lambda`, `m`, `p` are holomorphic, with `|dm| <= 3|dLam|/Lambda_-` (constant not collected).

*e.* `e^2 = 1 - 2 tau Lambda^2/(rho k0^2)`: on the tube (with `sigma_F` also taken so that `58 rho k0 sigma_F <= 1`, so `|tau - tau_0| <= d`) `|tau| <= 9 d`, `|Lambda^2| <= 2 Lambda_+^2`,
so `|1 - e^2| <= 36 d Lambda_+^2/(rho k0^2) <= 1/2` for `d <= d0` (re-chosen by a factor 2 from the
real condition). So `e` is holomorphic with `|e^2| >= 1/2`.

*ehat and theta.* `ev = V x Lam/k0 - Y/|Y|`. `|d(V x Lam)| <= |V||dLam| + |Lam||dV|`, with `|V||dLam|
<= (1+sigma)(21/10) sigma |y||v|^2 <= (231/50) k0 sigma` (as `|y||v|^2 <= 2 k0`, `|V| <= (1+sigma)|v|`) and `|Lam||dV| <= Lambda_+ sigma|v|`.
`|d(Y/|Y|)| <= 3 sigma`. So `|d ev| <= C sigma`, `d`-free, and `ehat = ev/e` and `nhat` are holomorphic
with `|d frame| <= C sigma`. Then `(cos th, sin th) = (Y.ehat, Y.nhat)/|Y|` has `|d (cos, sin)| <= C sigma`
and `th` (a branch of `-i log (cos th + i sin th)`) has `|d th| <= C sigma`. No `1/sin th` appears,
because `th` is taken from the pair, not from `arccos`.

*Result.* `|d tau-hat| <= 58 rho k0 sigma/d`; every other chart variable moves by `<= C sigma d^(-1/2)`
at worst (`Lambda`, `m`) and `C sigma` (frame, `theta`). For `sigma <= sigma_F d` these are
`<= C' sigma_F` for `tau-hat`, `C' sigma_F d^(1/2)` for `Lambda, m`, `C' sigma_F d` for `theta`. The last
is `<= sigma' (1 - e_0)` as `1 - e_0 >= c_1 d`. So `Phi(R_sigma) subset T_{sigma'}` when
`C' sigma_F <= sigma' min(1, c_1)`. Holomorphy is clear (composition of holomorphic maps on the
open sets where the denominators were shown non-zero). Injectivity: `Psi o Phi = id` on the domain
(section 1), modulo `2 pi` in the branch of `theta`, and on `R_sigma` the branch is single-valued for
`sigma` small (the image of each connected centre-ball lies in a `theta`-disc of radius `< pi`). `[]`

The constants are named, not collected (`sorry` in section 8). Sharpness of `sigma <= sigma_F d`:
counterexample A: `tau-hat` moves by `rho k0 sigma/(|y|(1+sigma) d)`, so staying in a `sigma'`-tube
needs `sigma <= sigma' |y| d/(rho k0)` (at `|y| = Lambda_0^2/k0`). Counterexample B needs `sigma^2 >= 2 d Lambda_0^2/(rho k0^2)`.
Counterexample B alone would allow `sigma ~ sqrt(d)`; A, from `tau-hat`, is the binding one.

## 6. Proof of (I)

Let `x_0` be a real chart point (with `(Y_0, V_0)` in K), and `x` a complex one with
`|tau - tau_0| <= sigma' d`, `|Lambda - Lambda_0| <= sigma'`, frame within `sigma'`, `|th - th_0| <=
sigma'(1 - e_0)`. Write `w_0 = 1 + e_0 cos th_0 >= 1 - e_0`.

*e.* `d(e^2) = -2 d(tau Lambda^2)/(rho k0^2)`, with `|d(tau Lambda^2)| <= sigma' d Lambda^2 + 2
tau Lambda sigma' + ... <= C sigma' d`. So `|e - e_0| <= C sigma' d` (as `e_0 >= 1/sqrt(2)`).

*Position.* `w = 1 + e cos th`. `w - w_0 = (e - e_0) cos th + e_0 (cos th - cos th_0)`. The first term
is `<= C sigma' d <= C sigma' w_0/c_1`. For the second, put `delta = th - th_0`,
`|delta| <= sigma' (1 - e_0) <= sigma' w_0`. Then `cos(th_0 + delta) - cos th_0 = cos th_0 (cos delta
- 1) - sin th_0 sin delta`, and `|sin th_0| |sin delta|` is the delicate term: here is the point of the weight. From the
identity `(1 + e cos)^2 - (1 - cos^2)(1 - e^2) = (e + cos)^2 >= 0` (checked in the program) one gets
`|sin th_0| <= w_0/sqrt(1 - e_0^2)`. With `|delta| <= sigma'(1 - e_0)` and `|sin delta| <= 2|delta|`
(for `|delta| <= 1`), `|sin th_0||sin delta| <= 2 sigma' w_0 (1 - e_0)/sqrt(1 - e_0^2) = 2 sigma' w_0
sqrt((1 - e_0)/(1 + e_0)) <= 2 sigma' w_0`.
And `|cos delta - 1| <= |delta|^2 <= sigma'^2 w_0^2`. So `|w - w_0| <= C sigma' w_0`, `|w/w_0 - 1|
<= C sigma' < 1/2`, and `r = p/w` has `|r/r_0 - 1| <= C sigma'` (`p` moves relatively by `2 sigma'/Lambda_-`).
The direction `cos th ehat + sin th nhat` moves by `C sigma'` (frame `sigma'`, `|delta| <= sigma'`).
So `|Y - Y_0| <= C sigma' |Y_0|`.

*Velocity.* `V = (k0/Lambda)(-sin th ehat + (e + cos th) nhat)`. Its size at the centre is
`|V_0| = (k0/Lambda_0) sqrt((e_0 + c)^2 + s^2) >= (k0/Lambda_0)(1 - e_0)` (identity `(e+c)^2 + s^2 =
(1-e)^2 + 2e(1+c)` in the program). Changes: `dLambda`: relative `sigma'/Lambda_-`, times `|V_0|`, fine.
`d e`: `|e - e_0| <= C sigma' d <= C sigma' (1 - e_0)/c_1`: fine against `|V_0|`. `d theta`: moves
`(-sin, e + cos)` by `<= |delta| (1 + e) <= 2 sigma' (1 - e_0)`: fine against `(k0/Lambda_0)(1 - e_0)`
(this is exactly where the weight `(1 - e_0)` is used, and counterexample C shows it cannot be larger).
Frame: relative `sigma'` times `|V_0|`. So `|V - V_0| <= C sigma' |V_0|`. `[]`

(Zero-freeness: `w` stays at `>= w_0/2` in modulus, `Lambda^2 != 0`, `e^2 != 0`, so `Psi` is
holomorphic on `T_sigma'`. The relative-norm Jacobian is bounded by the same estimates after Cauchy
on the polydisc of the stated widths, losing a factor 2 on a tube of half width.)

## 7. What this means for N0 and the ledger

1. The task's wording is wrong as written, in two places. (a) "Fixed `sigma <= sigma_2` with a
   `d`-free Jacobian" holds in neither direction: `tau-hat` needs `sigma <= sigma_F d` (A). (b) "`s = 0`
   for all others" fails for `theta` (C) and, in the forward direction, for `Lambda, m, c` (B).
2. **Which direction N0 needs.** N0 says the normal form `Phi_n` is analytic on a Cartesian tube of K.
   That is the direction (F), so the tube is `R_{sigma_F d}`, relative width of order `d`. The data
   D1 direction (the bound `M|y|^-3` on `R_{1/24}`) needs only (I): it is free of `d`-powers. The two
   statements together say: **the hidden `d`-power is exactly one power, in the Cartesian tube of
   N0.** If the downstream proof (G2: `r2-g2-family-constants-s6c`, the Cauchy factors for the
   normal-form constants) paid `1/sigma` per derivative in Cartesian variables, it now pays
   `1/(sigma_F d)`. I did not read those files for this. Their statement "relative d-free" must be
   checked against it: that is the open item.
3. `theta` is the clock. If H21 differentiates in `theta` with Cauchy estimates on `sigma' (1 - e_0)`
   it loses `d^(-1)` per derivative. I do not know whether it does: the `chi` clock lemmas
   (`r2-g2-arc-field-bounds-chi-clock`) were not read for this.
4. Counterexample B only needs `Lambda`, `c = k.m` to be among the chart variables. If H21 used `Lam`
   (the vector) instead of `(Lambda, m)` then B disappears and the forward width would be
   `sigma <= sigma_F d^(1/2)` from `Lambda^2 != 0`, still limited by A to `d`.
5. The hypothesis J3 (band on `Lambda`) is needed. Without it `Lambda -> 0` makes `m`, `c` and `1/Lambda`
   in `Psi` blow up, in both directions.

## 8. What is not shown (named `sorry` in the program)

1. The chart of this file is the chart of h21 and h41 (J1). Not re-read.
2. The band `Lambda_- <= Lambda <= Lambda_+` on the real set K (J3).
3. The inner part `(a, b)` and the Jacobian of `c = k.m` beyond `dm` (J4).
4. The constants `C_F, C_I, sigma_F, sigma_I`: shown as inequalities with named dependence, not collected.
   The text has some `C` in sections 5 and 6 whose dependence on `(rho, k0, Lambda_pm)` only is by
   inspection. A reader should expand them before relying on a number.
5. Textbook: identity theorem, principal root, Cauchy estimates on a polydisc.

Not claimed: that `sigma_F d` is the best Cartesian tube for the whole of K (A is sharp at points with
`|y| = O(1)`; far points allow more); only that no `d`-free tube exists, which A and B show.
