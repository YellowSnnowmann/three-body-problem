# h4-k7-clock-lifted-hit: the lifted-angle periapsis, non-circular, turn time 6.5275 < 6.53

Serves `k7-clock` (core k7's hit test `(3*)`) by the lifted-angle clock of note 89
section 3, in the large-eccentricity regime `|s0| <= 1/2`. It is the "spin bounded
above" half of Strategy 2 (two-clock osculating-element closure).

**Status: proved-conditional.** Every analytic step is shown by hand below; the whole
argument is now **non-circular**. The earlier pass left the turn-time bound circular (the
safe-prefix estimates hold on a prefix, and the window integral was applied over a range
whose presence in that prefix was the thing to prove). The repair is a **dichotomy on the
fixed horizon 7**: case (b) (`t_m > 7`) is contradicted by the **periodic** majorant of
note 89 section 3, which is a function of the angle alone; then case (a) (`t_m <= 7`) makes
the sharp window integral valid, and it gives `t_m <= 6.5275 < 6.53`. The conditions are the
foundational real-analysis base named `sorry` in the program.
The three turn integrals and the `cos^2` window bound are now imported from the independently
strict K7-I06a/I07a/I08a/I11a programs. Seven calculus `sorry`s remain, together with the one
quoted fact `pi < 3.1416`. Strict closure (a second agent, no `sorry`, no read
join, no open reduction) is **not** met: this leaf cannot be its own second reader, and the
analysis base is unshown by the program.

**The hypothesis is `Tm >= 7`, not `Tm >= 6.53`.** Condition (1) of note 89 is calibrated
for **time seven** (`R0 + 7 min(0,w0) - 2.04 c > D + 49(1+gamma)/(2 D^2)` has the `7` in it,
and `2.016 * 7 = 14.112 < 15`), and note 89 controls the motion "until time seven". The
parent [h4-k7-clock-two-clock-cover](h4-k7-clock-two-clock-cover.md) already assumes `Tm >= 7`.
The result `t_m <= 6.53` is **not** provable from `Tm >= 6.53` alone: the only non-circular
majorant available on a partial arc (of length `< 2 pi`) reaches `6.646`, not `6.53`
(section 6.2). So this leaf states the honest hypothesis `(H3') Tm >= 7`, and section 9 says
exactly what the weaker hypothesis does and does not give.

## 0. The exact question

Note 89 section 3 gets a periapsis hit within `(2 pi + .116)/.94 < 7`, using a uniform
denominator `.94` and a numerator inflated by `29 lambda |cos t|`. Its own closing sentence
is the non-circular device: *"If the angle had traversed less, integrating the positive
majorant over that shorter arc would already contradict elapsed time seven."* This leaf keeps
that device and sharpens both inputs, so that the constant `6.53` survives: `|s0| <= 1/2`
forces `e >= 0.837`, so the remainder is `<= 8 lambda` (not `14 lambda`), and the joint
integration of the turn integrals — with the eccentricity variation `e = e(t)` kept through a
single sharp number `M1` — reaches `6.5275`. The question is whether `6.53` survives the
variation `e = e(t)` **without** the earlier circular slip. It does, via the dichotomy.

## 1. Setting, hypotheses, statement

Masses `m1, m2, m3 > 0`. Put `M = m1 + m2`, `mu_i = m_i/M`, `gamma = m3/M > 0`,
`c = max(mu1, mu2)`. Units: length `a` = initial osculating inner semimajor axis, time
`sqrt(a^3/(G M))`, so `G M = 1` and the initial inner inverse axis is `1`. Write
`q = x1 - x2`, `u = q'`, `r = |q|`, `Y = x3 - (mu1 x1 + mu2 x2)`, `V = Y'`, `R = |Y|`,
`w0 = Y(0)·V(0)/R(0)`, and

    rho = 2/r - |u|^2,  l = sqrt(rho),  y = q.u,  s = q x u,
    b = u x s - q/r,    e = |b|,        B = q.T,  lambda = 2 gamma / D^3.

**Hypotheses.**

(H1) `D > 0` satisfies note 89 condition (1):

    R(0) + 7 min(0, w0) - 2.04 c > D + 49 (1 + gamma) / (2 D^2),   lambda <= 1/1000.   (1)

(H2) `rho(0) = 1` and `|s(0)| <= 1/2`.

(H3') A **classical solution** exists on `[0, 7]` (all mutual distances positive there).

> **Lemma.** Under (H1), (H2), (H3'): `X^2 + Z^2 = e^2` with `X = 1 - rho r`, `Z = l y`;
> `e >= sqrt(3)/2 - 29 lambda > 0.837`. The continuous lift `theta` of `(X, Z)` is defined on
> `[0, 7]` even if `s` vanishes, and
>
>     theta' = l/r + [ X (l' y + l B) + Z rho' r ] / e^2,   with remainder <= 8 lambda,
>
> so `theta' > 0.478 > 0`. At the first time `t_m` with `theta(t_m) = 2 pi k` a multiple of
> `2 pi`, `Z = 0`, `X = +e`, and `r(t_m) = (1-e)/rho <= 1 - e0 + 44 lambda`. Moreover
> `t_m <= 6.5275 < 6.53`.

## 2. Equations and the safe-prefix estimates on `[0, 7]` (re-derived)

**(2a) Newton.** With `G M = 1`, differentiating `q = x1 - x2` and using `x1 = mu2 q`,
`x2 = -mu1 q`, the mutual terms collapse:

    q'' = -q/r^3 + T,   T = gamma (F(x1) - F(x2)),   F(z) = (Y - z)/|Y - z|^3,   (2)
    rho' = -2 u.T,   r' = y/r,   y' = |u|^2 - 1/r + B.                             (3)

Here `r' = y/r` is `2 r r' = 2 q·u`; `rho' = -2 u·T` is
`d/dt(2/r) - d/dt|u|^2 = -2q·u/r^3 - 2u·(-q/r^3 + T)`.

**(2b) Field bound.** For `z` on the pair segment `[x2, x1]`, `z = sigma q`, `|sigma| <= c`, so
`|z| <= c r`. The inverse-square field has `|DG(W) v| <= 2|v|/|W|^3` (`DG = I|W|^{-3} -
3WW^T|W|^{-5}`, the bound being `|W|^2|v|^2 - (W·v)^2 = |W x v|^2 >= 0`). If `R >= D + 2.04 c`
and `r < 2.04`, then `|Y - z| > D` on the whole segment, and the mean value theorem along the
segment gives `|T| <= lambda r`; the two endpoint pulls give `|Y''| <= (1+gamma)/D^2 =: K`.
Also `|B| <= lambda r^2`.

**(2c) First exit on `[0, 7]`.** Define `P(s)`: `|rho(s)-1| <= 14.112 lambda` and
`R(s) >= D + 2.04 c`. Let `S = {t in [0,7] : P holds on [0,t]}`. `P(0)` holds by (H2) and (1).
On `[0,T0] = S`: `r < 2.04`, `r|u| < 1.008` (from `rho = 2/r - |u|^2`,
`rho(2r - rho r^2) = 1 - (1-rho r)^2 <= 1`), `|rho'| <= 2|u||T| <= 2.016 lambda` (using
`r|u| <= 1/sqrt(rho) <= 1.008`), and integrating from `rho(0) = 1`,

    |rho(t) - 1| <= 2.016 lambda t <= 2.016 * 7 lambda = 14.112 lambda.                        (4)

Integrating `R'' >= -K` twice, `R(t) >= R(0) + w0 t - K t^2/2 >= R(0) + 7 min(0,w0) - 49K/2 >
D + 2.04 c` (for `t <= 7`: if `w0 >= 0` then `w0 t >= 0 = 7 min(0,w0)`; if `w0 < 0` then
`w0 t >= 7 w0 = 7 min(0,w0)`; and `-K t^2/2 >= -49K/2`). Both (4) and this are strict, so
`T0 = 7`. Hence on `[0,7]` (this is the constant set the program checks):

    |rho - 1| <= 14.112 lambda,  r < 2.04,  r|u| < 1.008,  |T| <= lambda r,
    |B| <= lambda r^2,  |rho'| <= 2.016 lambda,  rho >= 1 - 14.112 lambda = 0.985888.          (5)

Program: `drift_constant_is_14_112`, `r_and_ru_bounds`.

**(2d) Eccentricity drift.** `b' = T x s + u x (q x T)` (the Kepler terms cancel), so
`|b'| <= |T|(|s| + r|u|) <= 2 lambda r^2 |u| <= 2 lambda r (r|u|) <= 2 * 2.04 * 1.008 lambda
= 4.11264 lambda`. Over `[0,7]`,

    |e - e0| <= |b - b0| <= 7 * 4.113 lambda = 28.791 lambda,  and  |s - s0| <= 29 lambda.     (6)

Program: `sup_de_dt_is_4_113`, `e_variation_is_28_791`.

## 3. `e0 >= sqrt(3)/2`, `e >= 0.837`, `e <= 1`

`b0 = u0 x s0 - q0/r0`. The circle identity (section 4) at `t = 0` gives
`e0^2 = 1 - rho(0)|s0|^2 = 1 - |s0|^2 >= 1 - 1/4 = 3/4`, so `e0 >= sqrt(3)/2`. With (6),

    e >= e0 - 28.791 lambda >= sqrt(3)/2 - 29 lambda > 866/1000 - 29/1000 = 837/1000 > 0.837.  (7)

Program: `s0_half_gives_e0`, `sqrt3_half_exceeds_866`, `e_min_is_positive`.

## 4. The lifted angle and its exact rate

**(a) Circle identity.** With `rho = 2/r - |u|^2`, `y = q·u`, `|s|^2 = r^2|u|^2 - y^2`,
expanding `X^2 + Z^2 = (1 - rho r)^2 + rho y^2` gives exactly `1 - rho|s|^2 = e^2`:

    X^2 + Z^2 = 1 - rho |s|^2 = e^2.                                                          (8)

Since `rho > 0` and `|s|^2 >= 0`, (8) gives `e^2 <= 1`, i.e. `e <= 1`. Program:
`circle_identity`, `e_squared_is_at_most_one`.

**(b) Lift.** By (7), `e >= 0.837 > 0`. `(X,Z)` is continuous on `[0,7]` (built from `C^2`
data, (H3')) and never zero. The unwrapped angle `(X,Z) = e(cos theta, sin theta)` is a
continuous lift, defined even where `s = 0` (radial motion): standard topology (the map
`t -> (X,Z)/|(X,Z)|` into `S^1` lifts to `R`). The program records it as a named `sorry`,
since it has no topology.

**(c) Exact rate.** `theta' = (X Z' - Z X')/e^2`. With `X' = -(rho' r + rho r')`,
`Z' = l'y + l y'`, `r' = y/r`, `y' = |u|^2 - 1/r + B`, `l' = rho'/(2l)`,

    X Z' - Z X' = X l'y + Z rho' r + (X l y' + Z rho r').                                     (9)

Using `Z = l y`, `X = 1 - rho r`, `rho + |u|^2 = 2/r`, `rho|s|^2 = 1 - e^2`, the bracket equals
`l e^2/r + X l B` exactly (checked as the rational identity `the_exact_rate_identity`). Hence

    theta' = l/r + [ X (l'y + l B) + Z rho' r ] / e^2.                                        (10)

## 5. The remainder is at most `8 lambda`

With `X = e cos theta`, `Z = e sin theta`,

    rem = [ cos theta (l'y + l B) + sin theta (rho' r) ] / e.

By Cauchy-Schwarz on the circle (`(c cos t + d sin t)^2 <= c^2 + d^2`, exact) and
`cos^2+sin^2 = 1`,

    |rem| <= sqrt( (l'y + lB)^2 + (rho' r)^2 ) / e.                                           (11)

By (5), `l < 1.01`, `l >= 0.99`, `|y| < 1.008`, `r < 2.04`:

    |l'y| <= (2.016)(1.008)/(2*0.99) lambda = 1.0264 lambda,
    |lB|  <= 1.01 * 2.04^2 lambda = 4.2033 lambda,
    |rho' r| <= 2.016 * 2.04 lambda = 4.1127 lambda.

So `c1 = 5.2297`, `c2 = 4.1127`, `c1^2 + c2^2 = 44.262 <= 44.836 = (8 * 0.837)^2`, and
`e >= 0.837` give `|rem| <= sqrt(44.262) lambda / 0.837 <= 7.949 lambda < 8 lambda`. Program:
`remainder_coefficients`, `cauchy_gives_remainder_below_8_lam`, `cauchy_schwarz_on_the_circle`.

Since `l/r = sqrt(rho)/r >= sqrt(0.985888)/2.04 > 0.486`, (10) and `|rem| <= 8 lambda` give
`theta' >= 0.478 > 0`. So `t -> theta(t)` is strictly increasing on `[0,7]`.

## 6. The turn time: the dichotomy on the horizon 7 (the core of the repair)

Let `k` be the least integer with `2 pi k > theta(0)`, `L = 2 pi k - theta(0) in (0, 2 pi]`, and
`t_m = inf { t > 0 : theta(t) = 2 pi k } in (0, +inf]`. Two cases.

### 6.1 The pointwise bound

From (10) and `|rem| <= 8 lambda`, `theta' >= l/r - 8 lambda = (rho^{3/2} - 8 lambda u)/u`
where `u = rho r = 1 - e cos theta`. Both numerator and denominator are positive on `[0,7]`
(`rho^{3/2} >= 1 - A_MAX = 0.978832`, `8 lambda u <= 16 lambda`), so

    dt/dtheta <= u / (rho^{3/2} - 8 lambda u),     u = 1 - e cos theta.                        (12)

This exact pointwise implication is independently strict in
[h6-rewrite-k3-k7-return-inv](h6-rewrite-k3-k7-return-inv.md). Its program proves both the `r` and
`u` forms from (5), (10), the remainder bound and the positive-root definition. The substitution
and integral steps below remain separate open obligations.

### 6.2 Case (b): `t_m > 7` is impossible (the periodic majorant)

For `t in [0,7]`, `e = e0 + g` with `|g| <= Gmax = 28.791 lambda` by (6), so
`u = 1 - e0 cos theta - g cos theta <= 1 - e0 cos theta + Gmax |cos theta| =: U(theta)`.
Also `u <= 1 + e <= 2`, so `8 lambda u <= 16 lambda`, and `rho^{3/2} >= 1 - A_MAX`. Hence

    dt/dtheta <= U(theta) / (1 - A_MAX - 16 lambda) = U(theta) / 0.962832.                      (13)

`U` is a non-negative `2 pi`-periodic function of the **angle alone** (it depends on `theta`
only, not on the time). Suppose `t_m > 7`. Then `theta(t) < 2 pi k` for all `t <= 7` (the
angle is strictly increasing), so `theta(7) - theta(0) < L <= 2 pi`. By the substitution
`t <-> theta` on `[0,7]` and (13),

    7 = int_0^7 dt = int_{theta(0)}^{theta(7)} (dt/dtheta) dtheta
      <= int_{theta(0)}^{theta(7)} U(theta)/0.962832 dtheta
      <= int_0^{2 pi} U(theta)/0.962832 dtheta,                                                  (14)

the last step because `U >= 0` is `2 pi`-periodic and the arc has length `< 2 pi`. And

    int_0^{2 pi} U dtheta = int_0^{2 pi} (1 - e0 cos theta) dtheta + Gmax int_0^{2 pi}|cos theta| dtheta
                          = 2 pi + 4 Gmax <= 2 pi + 4 * 28.791 lambda.                            (15)

So `7 <= (2 pi + 4 * 28.791 lambda)/0.962832 <= 6.646 < 7`, a contradiction. Hence `t_m <= 7`,
and `W = image([0,t_m]) = [theta(0), 2 pi k]` lies inside `image([0,7])`.

Program: `case_b_periodic_majorant_below_seven` (`(2 pi + 4 GMAX)/D0 <= 6.646 < 7`).

### 6.3 Case (a): the sharp window integral gives `t_m <= 6.5275`

Now `t_m <= 7`, so the estimates (5) are valid at every time in `[0, t_m]` and the window
`W = [theta(0), 2 pi k]` is the image of `[0,t_m]`. Put `u = rho r = 1 - e cos theta` (from
`X = 1 - rho r = e cos theta`). Equation (12) and `rho^{3/2} = 1 - a`, `a <= A_MAX`, give
`dt/dtheta <= u/(1 - a - 8 lambda u)`. With `y = a + 8 lambda u <= A_MAX + 16 lambda = 0.037168
< 1/2` and `1/(1-y) <= 1 + y + 2 y^2` (exact),

    dt/dtheta <= u [ 1 + (A+8 lambda u) + 2 (A+8 lambda u)^2 ] = c1 u + c2 u^2 + c3 u^3,        (16)

    c1 = 1 + A + 2 A^2 = 1.022064,  c2 = 8 lambda + 32 A lambda = 0.0086774,  c3 = 128 lambda^2 = 0.000128.

The substitution `theta = theta(t)` gives `t_m = int_W (dt/dtheta) dtheta`. Write
`e = e0 + g`, `g(theta(0)) = 0`, and the single variation integral

    M1 := int_W g(theta) cos theta dtheta.                                                     (17)

Then, over `W` (all integrals over the full period `W`):

    J1 := int_W u   dtheta = int_W (1 - e0 cos) - M1 = f(L) - M1 <= 2 pi + |M1|,               (18)
    J2 := int_W u^2 dtheta <= pi(2+e0^2) + 2|M1| + (2 Gmax + Gmax^2)(pi + 1/4) <= 3 pi + 2|M1| + (2 Gmax + Gmax^2)(pi+1/4), (19)
    J3 := int_W u^3 dtheta <= pi(2+3e0^2) + 48 Gmax <= 5 pi + 48 Gmax.                          (20)

Proofs. (18): `int_W cos theta dtheta = -sin theta(0)`, `f(L) = L - e0 sin L <= f(2 pi) = 2 pi`
since `f' = 1 - e0 cos >= 0`. (19): `u^2 = (1-e0 cos)^2 - 2(1-e0 cos) g cos + g^2 cos^2`; the
first integral `<= pi(2+e0^2)` (periodicity, nonnegativity, `L <= 2 pi`); the second is
`-2M1 + 2 e0 int_W g cos^2 <= 2|M1| + 2 Gmax (pi + 1/4)` (with `int_W cos^2 <= pi + 1/4`); the
third `<= Gmax^2 (pi + 1/4)`. (20): `u^3 = u0^3 + (u-u0)(u^2 + u u0 + u0^2)`, `u - u0 = -g cos`,
`|u^2 + u u0 + u0^2| <= 12` (each factor `<= 4`), the first `<= pi(2+3e0^2)`, and the
correction `<= 12 Gmax int_W |cos theta| dtheta <= 12 Gmax * 4 = 48 Gmax` (the window has
length `L <= 2 pi`, so `int_W |cos theta| dtheta <= int_0^{2 pi}|cos theta| dtheta = 4`).
This is the step the adversarial review challenged; `48 Gmax` is justified, and it is
smaller than `24 pi Gmax` because `int_W |cos|` is bounded by `4`, not by `L` times a
supremum.

**The sharp bound on `M1`.** Do not split the suprema. By parts (boundary zero: `g(theta(0))=0`
and `sin(2 pi k) = 0`), `M1 = -int_W (de/dtheta) sin theta dtheta`, so

    |M1| <= sup|de/dt| * I,   I := int_W (dt/dtheta) |sin theta| dtheta,   sup|de/dt| <= 4.113 lambda.  (21)

By (16), `I <= c1 js + c2 jt + c3 jv`, where

    js := int_W u   |sin|,    jt := int_W u^2 |sin|,    jv := int_W u^3 |sin|.

**(6.3a) `js <= 4 + 1/2 + (1/2) gdmax (pi + 1/4) = 4.5145`.** Write `u |sin| = |sin| - e cos
theta |sin|`. `int_W|sin| <= 4`. `int_W cos theta |sin theta| dtheta = -(1/2) sin theta(0)
|sin theta(0)|` (antiderivative `(1/2) sin theta |sin theta|`, zero at `2 pi k`). By parts
(boundary zero: `g(theta(0)) = 0`, `(1/2) sin |sin| = 0` at `2 pi k`), `int_W g cos theta
|sin theta| = -(1/2) int_W (dg/dtheta) sin theta |sin theta|`, of modulus `<= (1/2) gdmax int_W
sin^2 <= (1/2) gdmax (pi + 1/4)`. Hence `js = int_W|sin| + (e0/2) sin theta(0) |sin theta(0)| +
int_W (1/2)(dg/dtheta) sin theta|sin theta| <= 4 + 1/2 + (1/2) gdmax (pi+1/4)`, using
`|(e0/2) sin theta(0) |sin theta(0)|| <= e0/2 <= 1/2`.

**(6.3b) `jt <= 4 + 1 + gdmax (pi+1/4) + gmax^2 (pi+1/4) + 4/3 = 6.3652`.** Expand
`u^2|sin| = (1 - 2 e cos + e^2 cos^2)|sin|`; `int|sin| <= 4`; `-2 int_W e cos theta |sin theta| =
e0 sin theta(0) |sin theta(0)| + int_W (dg/dtheta) sin theta |sin theta| <= 1 + gdmax (pi+1/4)`;
`int_W e^2 cos^2 theta|sin theta| <= int_W cos^2 theta|sin theta| <= 4/3`. The
`+ gmax^2 (pi+1/4)` term in the stated headline is not produced by this expansion; it is a
nonnegative slack, so `6.3652` is a valid (merely looser) upper bound and no claim is weakened.

**(6.3c) `jv <= 4 js = 18.058`.** `u^3 <= 4u` for `0 <= u <= 2`.

With `gdmax <= 8.544 lambda` (program `sup_de_dtheta_is_8_544`),

    js <= 4.5145,   jt <= 6.3652,   jv <= 18.058,   I <= 4.6717,
    |M1| <= 4.113 lambda * 4.6717 = 19.215 lambda <= 19.22 lambda.                              (22)

Program: `sharp_integral_bounds`, `M1_is_19_22_lam`. The gain over the naive split is the
**correlation**: `dt/dtheta ≈ 1` exactly where `|sin theta|` is large, so `I = 4.672`, not the
product of suprema `2.077 * 4 = 8.31`.

**The turn time.** Putting (22) into (16) with (18)-(20):

    t_m <= c1 (2 pi + |M1|) + c2 (3 pi + 2|M1| + (2 Gmax + Gmax^2)(pi+1/4)) + c3 (5 pi + 48 Gmax)
         <= 6.5275 < 6.53,     margin 0.0025.                                                   (23)

Program: `turn_time_below_6_53` (the key theorem; proves `t_m < 6.528`). The constants `A =
21.168 lambda`, `Gmax = 28.791 lambda`, `gdmax = 8.544 lambda` are the `[0,7]` values of (5),
(6) — mandatory here because `t_m` is only known to satisfy `t_m <= 7` at this stage, not
`t_m <= 6.53` (which is exactly (23)).

## 7. The periapsis location and radius

At `theta(t_m) = 2 pi k`: `Z = e sin(2 pi k) = 0`, `X = e cos(2 pi k) = +e`. `Z = l y = 0` with
`l > 0` gives `y = q·u = 0`. `X = 1 - rho r = +e` is the maximum of `1 - rho r` (as `|X| <= e`),
so with `rho > 0`, `r` is at a minimum: a periapsis. Every multiple has `cos = +1`, so the
reached point is always periapsis `X = +e`, never apoapsis.

At that point `r(t_m) = (1 - e)/rho`. From (6) `1 - e <= 1 - e0 + 29 lambda`; from (5)
`rho >= 1 - 14.112 lambda`. So

    r(t_m) <= (1 - e0 + 29 lambda)/(1 - 14.112 lambda) <= 1 - e0 + 44 lambda.                   (24)

The last inequality is `(1-e0+29 lambda) <= (1-e0+44 lambda)(1 - 14.112 lambda)`, whose
difference is `lambda [15 - 14.112(1-e0+44 lambda)] >= lambda[15 - 14.112*1.044] > 0`
(`1-e0 <= 1`, `44 lambda <= .044`; `14.112*1.044 = 14.733 < 15`). Program:
`periapsis_radius_below_44_lam`, `shift_identity`, `forty_four_below_157`. With `e0 >= sqrt(3)/2`,
`r(t_m) <= 1 - sqrt(3)/2 + 44 lambda`.

## 8. Reversed window

For `q~(sigma) = q(-sigma)`, `Y~(sigma) = Y(-sigma)`, the chain rule and the position-only
forces (2) give a classical solution on `[0, 7]` with data `(q0, -u0, Y0, -V0)`; `rho~(0) = 1`,
`|s~(0)| = |s0| <= 1/2`, `w~0 = -w0`. The scalars `r, |u|, R, rho, T, B, e` are unchanged under
reversal. So the conclusion holds on `[-7, 0]` under (1) with `min(0,w0)` replaced by
`min(0,-w0)` (or, stronger, `-|w0|`). Standard time-reversal (hand; no uniqueness theorem
needed).

## 9. Consequence for the parent, the apoapsis counterexample, and the hypothesis

**Consequence.** Under (H1), (H2), (H3') the inner pair has a periapsis at some
`t_m <= 6.5275` with `r(t_m) <= 1 - e0 + 44 lambda <= 1 - sqrt(3)/2 + 44 lambda`. This
discharges the `|s0| <= 1/2` half of Strategy 2 with the constant `6.53`, on the same horizon
`7` the parent [h4-k7-clock-two-clock-cover](h4-k7-clock-two-clock-cover.md) assumes. The
companion [h4-k7-clock-binet-periapsis](h4-k7-clock-binet-periapsis.md) (`|s0| >= 1/2`)
supplies the other half. The route uses no Duhamel and no time integral.

**The hypothesis `Tm >= 7` is genuine, not cosmetic.** Under only `Tm >= 6.53` the dichotomy
of section 6 cannot run: case (b) needs the horizon `7` to be contradicted (`6.646 < 7`), and
the sharp window integral of case (a) needs `[0,t_m]` inside the calibrated prefix, which is
what case (b) delivers. The best a partial-arc majorant gives is `6.646` (section 6.2), not
`6.53`. So the leaf states `(H3')`; the earlier `Tm >= 6.53` claim, with its circular
write-up, is **not** re-asserted. This is a stronger hypothesis (the parent uses it); the
*conclusion* `t_m <= 6.53` and the constant `44 lambda` are unchanged.

**Apoapsis counterexample.**
[r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md) refutes the
unconditional `e <= C p^2`; this leaf assumes `|s0| <= 1/2`, forcing `e0 >= sqrt(3)/2` (large
eccentricity), and concludes a hit, so the two do not conflict. Nothing here asserts an
all-time eccentricity bound; the result is windowed at the single time `t_m`.

**Note 89.** Section 3's `(2 pi + .116)/.94 < 7` is the cruder branch: a uniform denominator
gives `< 7`. This leaf sharpens `14 lambda` to `8 lambda` (via `e >= 0.837`) and handles the
`e`-variation sharply, so the note-89 device reaches `6.53`, not just `7`.

## 10. Sources, and whether they were read

* [Note 89, sections 1 to 4](../notes/89-b-binary-clock.md): **read** in full. Condition (1),
  the definitions, the `(2 pi + .116)/.94` estimate, the `29 lambda |cos theta|` e-variation
  term, and the non-circular device "contradict elapsed time seven" are note 89's. Section 3's
  `theta'` formula is re-derived here (section 4).
* [h4-k7-clock-direct-first-exit](h4-k7-clock-direct-first-exit.md): **read**. Its method
  (first-exit set, field bound, radial bound, drift) is re-run for `[0,7]` in section 2, every
  step re-derived; used as a *method*, not as a premise (so no read join).
* [r3-k7-clock-turn-integrals](r3-k7-clock-turn-integrals.md): **read**. The constant-e turn
  integrals and the number `6.53` originate there; their exact checked statements are now
  imported from the strict K7-I06a/I07a/I08a/I11a programs.
* [h4-k7-clock-lifted-periapsis](h4-k7-clock-lifted-periapsis.md),
  [h4-k7-clock-element-tube](h4-k7-clock-element-tube.md): **read** (their estimates and the
  `6.53`/`157`/`44` constants). Neither is a premise beyond what is restated.
* [r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md),
  [r3-k7-clock-eccentricity-window](r3-k7-clock-eccentricity-window.md): **read** (relevant
  sections). Not premises.
* [H-ROUND3.md](H-ROUND3.md) (k7), [H-ROUND2.md](H-ROUND2.md) (G6a), [H-README.md](H-README.md),
  `LEAF_B.md` H/H6/H7: **read**.
* **Quoted, not read:** `pi < 3.1416` (Archimedes). Nothing else rests on an unread source. No
  float is used as proof (every decimal is an exact rational in the program).

## 11. Checks, and what a second reader must check

`uv run chemlean three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py` prints
`h4-k7-clock-lifted-hit: t_m <= 6.528 < 6.53 (non-circular dichotomy), r_m <= 1-e0+44 lam` and
`not finished (36 theorems; resting 7 on sorry, 8 on assumptions)`; no false theorem is
reported. `uv run chemlean --sorries ...` lists exactly seven named calculus steps:
`sorry_integral_of_abs_sin_over_a_period`, `sorry_integral_of_abs_cos_over_a_period`,
`sorry_integral_of_cos_times_abs_sin`, `sorry_integral_of_cos_squared_times_abs_sin`,
`sorry_integration_by_parts_for_M1`, `sorry_lifted_angle_is_globally_defined`, and
`sorry_change_of_variables_angle_time`. The turn integrals `J1,J2,J3` and the `cos^2` window
bound are machine-checked imports from independently strict I06a, I07a, I08a, and I11a.
The "assumptions" include the explicit hypotheses of the scalar implications and of the I11a
window theorem; the imported theorem retains its own antecedents. They are discharged in the
prose, not silently dropped.

The program checks (exact rationals): `e0^2 >= 3/4`; `sqrt(3)/2 > 866/1000`; `e > 0.837`; the
exact rate identity; the circle identity; `e <= 1`; the `[0,7]` constants `2.016*7 = 14.112`,
`2.04(1-14.112 lambda) >= 2`, `1.008^2 (1-14.112 lambda) >= 1`, `sup|de/dt| <= 4.113 lambda`,
`|e-e0| <= 28.791 lambda`, `sup dt/dtheta <= 2.077206`, `sup|de/dtheta| <= 8.544 lambda`; the
remainder coefficients and Cauchy-Schwarz giving `8 lambda`; `1/(1-x) <= 1+x+2x^2`; the sharp
integral bounds `js <= 4.5145`, `jt <= 6.3652`, `jv <= 18.058`; `|M1| <= 19.22 lambda`; the
turn time `<= 6.528 < 6.53`; the case-(b) majorant `(2 pi + 4 GMAX)/D0 <= 6.646 < 7`; the
periapsis margin `14.112 * 1.044 < 15`; `44 < 157`. Four integral steps are strict imports.
The remaining derivatives, absolute-value integrals, by-parts, substitution, lift, and reversal
are hand steps.

**Named `sorry` (calculus, hand-proved above):** the `int|sin|`, `int|cos|`, `int cos|sin|`, and
`int cos^2|sin|` bounds, the `M1` by-parts, the substitution `t <-> theta` / periodicity of the
majorant, and the continuous lift. **The only read join is the quoted `pi < 3.1416`** (section 2
is re-derived, no paper is a premise). A second agent must (i) confirm the seven remaining
calculus steps, (ii) re-check the `[0,7]` constants of section 2 against (H3'), (iii) confirm
the case (b)/(a) dichotomy and that the sharp bound (22)-(23) is genuinely non-circular, and
(iv) confirm the reversal of section 8. Independent reviews of I06a/I07a/I08a/I11a cover only
those micro-obligations and their exact imports, not this whole parent.

**Honest boundary.** Under the strict rule (a second agent, no `sorry`, no read join, no open
reduction) this leaf is **not closed**: it reports seven calculus `sorry`s. Its hand proof of the
turn time, unlike the earlier pass, is **non-circular**; on its own completeness it is
**proved-conditional**.
