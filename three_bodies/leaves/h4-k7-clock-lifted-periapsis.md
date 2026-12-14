# h4-k7-clock-lifted-periapsis: a periapsis hit within 6.53 by the lifted-angle clock

Serves k7-clock (core k7's hit test `(3*)`), by a route independent of Duhamel
and of the integrated-twice argument. It is note 89 section 3, sharpened to
time `6.53` and to the periapsis bound `1 - e0 + 44 lambda`, in the large
eccentricity regime `|s0| <= 1/2`.

**Status: proved-conditional.** Every analytic step is shown by hand below. The
program [h4-k7-clock-lifted-periapsis.chem.py](h4-k7-clock-lifted-periapsis.chem.py)
checks the exact scalar arithmetic and several polynomial identities
(`uv run chemlean`: 23 theorems, no false claim). The three turn integrals are now strict
imports from independently reviewed K7-I06a/I07a/I08a. Only the continuous angle lift remains
a named calculus `sorry` (`--sorries` lists it). The one **join made only by reading** is J2: the safe-prefix scalar
estimates, proved in the sibling [h4-k7-clock-direct-first-exit](h4-k7-clock-direct-first-exit.md)
and re-derived in section 2 below. The one **quoted** fact is `pi < 3.1416`
(Archimedes). No outside paper was read.

## 0. What is new, and the risk

Note 89 section 3 gets the periapsis hit within `(2 pi + .116)/.94 < 7` using a
**uniform** denominator `0.94` and a numerator inflated by `29 lambda |cos t|`.
This leaf keeps the `t`-dependence of both the numerator `1 - e cos t` and the
remainder denominator, and integrates the pieces **jointly**. The result is
`t_m <= 6.53` (the value `6.53 = 2 pi (1 + 39.2 / 1000)` is the one already
recorded in [r3-k7-clock-turn-integrals](r3-k7-clock-turn-integrals.md) section 6).
The sharpening is real: a uniform denominator already gives `2 pi / .9628 = 6.5258 < 6.53`
here, but the previous `14 lambda` remainder (needed when `e` may be as small as
`0.49`) gives only `6.807`. The two levers are (i) `e >= sqrt(3)/2 - 29 lambda`, so
the remainder is `<= 8 lambda`, not `14 lambda`; (ii) the joint integration, which
saves the `116 lambda` of section 3.

The risk named in the task is that this route must retain `6.53` and cannot fall
back on note 89's weaker `7`. Section 6 shows `6.53` is reached with margin
`0.024`, so the fallback is not needed. If the margin had failed, the honest
outcome would be `t_m < 6.526`, not a widened `7`.

## 1. Setting, hypotheses, statement

Masses `m1, m2, m3 > 0`. Put `M = m1 + m2`, `mu_i = m_i/M` (so `mu1 + mu2 = 1`),
`gamma = m3/M > 0`, `c = max(mu1, mu2)`. Units: length `a` is the initial
osculating inner semimajor axis, time is `sqrt(a^3/(G M))`, so `G M = 1` and the
pair's initial inverse axis is `1`. Write `q = x1 - x2`, `u = q'`, `r = |q|`,
`Y = x3 - (mu1 x1 + mu2 x2)`, `V = Y'`, `R = |Y|`, `w0 = Y(0)·V(0)/R(0)`, and

    rho = 2/r - |u|^2,   l = sqrt(rho),   y = q.u,   s = q xu,
    b = u x s - q/r,     e = |b|,         B = q.T,   lambda = 2 gamma / D^3.

**Hypotheses.**

(H1) `D > 0` satisfies condition (1) of note 89:

    R(0) + 7 min(0, w0) - 2.04 c > D + 49 (1 + gamma) / (2 D^2),   lambda <= 1/1000.   (1)

(H2) `rho(0) = 1` and `|s(0)| <= 1/2`.

(H3) A **classical solution** exists on `[0, Tm]` with `Tm >= 6.53`, all mutual
distances positive there. (No quantitative gap is assumed.)

> **Lemma (lifted-angle periapsis hit).** Under (H1) to (H3) there is
> `t_m` in `[0, 6.53]` with `Z(t_m) = 0` and `X(t_m) = e(t_m) > 0`, where
> `X = 1 - rho r` and `Z = l y`; this is a periapsis of the inner pair
> (`y = q.u = 0`, `r` minimal). Moreover
>
>     r(t_m) <= 1 - e0 + 44 lambda <= 1 - e0 + 157 lambda,     e0 = e(0) >= sqrt(3)/2.
>
> The same holds on `[-6.53, 0]` under (1) with `min(0, w0)` replaced by `-|w0|`
> (section 8).

`gamma > 0` is part of the setting, as in note 89. Nothing below assumes `e` is
small; the hypothesis `|s(0)| <= 1/2` is what forces `e` **away** from zero.

## 2. The equations and the safe-prefix estimates (J1, J2)

**(J1) Newton, from the law.** With `G M = 1`, the masses in the equations are
the fractions `mu_i`. As in [h4-k7-clock-direct-first-exit](h4-k7-clock-direct-first-exit.md)
section 2 (read), differentiating the relative position and using
`x1 = mu2 q`, `x2 = -mu1 q`, the mutual terms collapse and

    q'' = -q/r^3 + T,   T = gamma (F(x1) - F(x2)),   F(z) = (Y - z)/|Y - z|^3,   (2)
    rho = 2/r - |u|^2,  so   rho' = -2 u.T,   and   r' = y/r.                        (3)

Here `r' = y/r` is `2 r r' = 2 q.u`; `rho' = -2 u.T` is
`d/dt(2/r) - d/dt|u|^2 = -2q.u/r^3 - 2u.(-q/r^3 + T)`.

**(J2) The safe-prefix estimates.** These are the derived bounds of note 89
section 2, and they are proved in the sibling leaf
[h4-k7-clock-direct-first-exit](h4-k7-clock-direct-first-exit.md) sections 3 to 5
(from (1) and existence alone, no gap `d`). **Read, not re-derived here** (this is
the one read join). On `[0, 6.53]`:

    |rho - 1| <= 14.112 lambda,     r < 2.04,     r |u| < 1.008,     rho >= 1 - 14.112 lambda,  (4)
    |T| <= lambda r,   |B| <= lambda r^2,   |rho'| <= 2.016 lambda,                            (5)
    |s - s0| <= 29 lambda,   |e - e0| <= 29 lambda.                                            (6)

The constants: `|rho'| = 2|u.T| <= 2 (1.008/r)(lambda r) = 2.016 lambda`, so over
`7` time units `|rho-1| <= 7 * 2.016 lambda = 14.112 lambda`, and
`r <= 2/rho < 2/0.9859 < 2.04`. For (6): `b' = T x s + u x (q x T)` has
`|b'| <= 2 r |u| (lambda r) = 2 lambda r^2 |u| <= 2.016 lambda r <= 4.1127 lambda`,
so `|e - e0| <= |b - b0| <= 7 * 4.1127 lambda = 28.789 lambda < 29 lambda`. The
arithmetic of these constants is checked in the program (`drift_constant_is_14_112`,
`remainder_coefficients`).

## 3. The eccentricity is bounded away from zero, and `e <= 1` (J3, J5)

**(J3)** `e0^2 = 1 - rho(0) |s0|^2 = 1 - |s0|^2 >= 1 - 1/4 = 3/4`, by (H2). Since
`e0 >= 0`, `e0 >= sqrt(3)/2`. Program: `s0_half_gives_e0`,
`sqrt3_half_exceeds_866_over_1000`.

With (6): `e >= e0 - 29 lambda >= sqrt(3)/2 - 29 lambda > 866/1000 - 29/1000 = 837/1000 > 0`.
So on `[0, 6.53]`,

    e >= 837/1000 > 0.                                                                          (7)

Program: `e_min_is_positive`. This is the lower bound that makes the lifted angle
globally defined (section 4); note 89 needed `e > 0.49` and here `e > 0.837`.

**(J5) The circle identity.** With `rho = 2/r - |u|^2`, `y = q.u`,
`|s|^2 = r^2|u|^2 - y^2`, expanding `X^2 + Z^2 = (1 - rho r)^2 + rho y^2` gives
exactly `1 - rho |s|^2`. Hence

    X^2 + Z^2 = 1 - rho |s|^2 = e^2.                                                           (8)

Program: `circle_identity` (a rational identity, checked exactly). Also,
because `rho > 0` and `|s|^2 >= 0`, (8) gives `e^2 <= 1`, i.e.

    e <= 1.                                                                                     (9)

Program: `e_squared_is_at_most_one`. This is the sharp `e`-upper bound used in
section 6 (note 89 used `e <= e0 + 29 lambda`, which for `e0 = 1` overshoots `1`).

## 4. The lifted angle and its exact rate (J4)

Define `theta` as the continuous lift of the angle of the vector `(X, Z)`:
`(X, Z) = e (cos theta, sin theta)`. By (7), `e >= 837/1000`, and `(X, Z)` is
continuous on `[0, 6.53]` (it is built from `q, u`, continuous by (H3)) and never
zero. So the unwrapped angle exists and is continuous: **the lift is globally
defined even when the angular momentum `s = q x u` vanishes** (radial
motion). Program: `sorry_lifted_angle_is_globally_defined` (the program has no
topology; the hand proof is this paragraph).

**Exact rate.** Write `theta = atan2(Z, X)`, so `theta' = (X Z' - Z X')/(X^2+Z^2) = (X Z' - Z X')/e^2`
by (8). Compute `X' = -(rho' r + rho r')`, `Z' = l' y + l y'`, with `r' = y/r`
(from (3)) and `y' = |u|^2 - 1/r + B` (from `y = q.u`, `u' = -q/r^3 + T`). Then

    X Z' - Z X' = X l' y + Z rho' r + X l y' + Z rho r'.                                        (10)

The last two terms give `l e^2 / r + X l B` exactly. Indeed, using `Z = l y`,
`X = 1 - rho r`, `rho = 2/r - |u|^2`, and `y^2 = r^2 |u|^2 - |s|^2`,
`rho |s|^2 = 1 - e^2`:

    X l y' + Z rho r' = l [ rho y^2/r + X (|u|^2 - 1/r) ] + X l B
                      = l [ |u|^2 - 1/r + rho - rho |s|^2 / r ] + X l B
                      = l [ 2/r - 1/r - rho|s|^2/r ] + X l B
                      = l (1 - rho|s|^2)/r + X l B = l e^2/r + X l B.

(The first bracket uses `rho + |u|^2 = 2/r`; the third uses it again.) Substituting
into (10) and dividing by `e^2`:

    theta' = l/r + [ X (l' y + l B) + Z rho' r ] / e^2,      l' = rho' / (2 l).                 (11)

Equation (11) is exact, with no approximation. It is the same displayed form as
note 89 section 3; here `rho'`, `l'` and `B` are kept explicitly, and the identity
`X l y' + Z rho r' = l e^2/r + X l B` is checked as a rational identity in the
program (`the_exact_rate_identity`).

**The angle increases.** By (5), `|rho'| <= 2.016 lambda` and `|B| <= lambda r^2`, and
`l/r = sqrt(rho)/r >= sqrt(0.9859)/2.04 > 0.486`. The bracket divided by `e^2` is
bounded below by `-8 lambda` (section 5), so `theta' > 0.478 > 0`. Thus `t -> theta(t)`
is strictly increasing and reaches every value, in particular a multiple of `2 pi`.

## 5. The remainder is at most `8 lambda` (J6)

The remainder in (11) is, since `X = e cos theta`, `Z = e sin theta`,
`e^2 = X^2 + Z^2`,

    rem = [ X (l' y + l B) + Z rho' r ] / e^2 = [ cos theta (l' y + l B) + sin theta (rho' r) ] / e.

By Cauchy-Schwarz on the circle (`(c cos t + d sin t)^2 <= c^2 + d^2`, exact: the
difference is `(c sin t - d cos t)^2 >= 0`), and `cos^2 + sin^2 = 1`,

    |rem| <= sqrt( (l' y + l B)^2 + (rho' r)^2 ) / e.                                            (12)

Bound the two entries, using (4), (5), `l < 1.01`, `l >= 0.99`:

    |l' y| = |rho'| |y| / (2 l) <= (2.016 lambda)(1.008) / (2 * 0.99) = 1.02635 lambda,
    |l B|  <= l * lambda r^2 <= 1.01 * 2.04^2 lambda = 4.20322 lambda,
    |rho' r| <= 2.016 * 2.04 lambda = 4.11264 lambda.

So with `c1 = 5.22957`, `c2 = 4.11264`, `sqrt(c1^2 + c2^2) <= 6.653`, and (7)
`e >= 0.837`:

    |rem| <= 6.653 lambda / 0.837 <= 7.949 lambda < 8 lambda.                                   (13)

Program: `remainder_coefficients` (`c1, c2`), `cauchy_schwarz_on_the_circle` (the
exact inequality), `cauchy_gives_remainder_below_8_lam` (`c1^2 + c2^2 <= (8 * 837/1000)^2`,
margin `44.262 < 44.836`). The bound `8 lambda` — not `14 lambda` — is exactly the
gain from (7).

## 6. The turn integral: `t_m <= 6.53` (J7, JF)

Let `t_m` be the first time `theta` reaches a multiple of `2 pi` after `0`; then
`t_m <= int_0^{2 pi} (dt/dtheta) dtheta`, because `theta` increases by at most `2 pi`
(from `theta(0)` to the next multiple) and the integrand is `2 pi`-periodic in
`theta`. From (11), (13),

    theta' >= l/r - 8 lambda = rho^{3/2}/u - 8 lambda,     u = 1 - e cos theta = rho r > 0,

since `l/r = sqrt(rho)/r = rho^{3/2} / (rho r) = rho^{3/2}/u`. Hence

    dt/dtheta <= u / ( rho^{3/2} - 8 lambda u ) = u / ( 1 - a - 8 lambda u ),     a = 1 - rho^{3/2}.   (14)

By (4), `rho >= 1 - 14.112 lambda`, so `rho^{3/2} >= 1 - (3/2)(14.112 lambda) = 1 - 21.168 lambda`
(convexity: `(1-x)^{3/2} >= 1 - 3x/2` on `[0,1]`). Thus `a <= 21.168 lambda`, and with
(9) `e <= 1` the integrand in (14) is increasing in `u`. Put `d = 8 lambda`. For
`0 <= x <= 1/2`, `1/(1-x) <= 1 + x + 2 x^2` (exact: `1/(1-x) - (1+x+2x^2) = x^2(2x-1)/(1-x) <= 0`).
With `x = a + d u <= 21.168 lambda + 8 lambda * 2 = 0.03717 < 1/2`:

    dt/dtheta <= u (1 + x + 2 x^2) = u + u(a + d u) + 2 u (a + d u)^2.

Integrate over a turn, using the three **turn integrals** (JF; calculus, named
sorries in the program):

    int_0^{2 pi} u dtheta = 2 pi,   int u^2 = pi (2 + e^2),   int u^3 = pi (2 + 3 e^2).

So, with `e <= 1` (so `2 + e^2 <= 3`, `2 + 3 e^2 <= 5`), `a <= A = 0.021168`, `d = 0.008`,

    t_m <= pi [ 2 + 2A + 3 d + 4 A^2 + 12 A d + 10 d^2 ] =: pi * C_UB.                          (15)

Numerically `C_UB = 2022266079/976562500 = 2.070800465...`, and with `pi < 3.1416`
(the one quoted fact),

    t_m <= 3.1416 * 2.070800465 = 6.505627 < 6.53.                                              (16)

Program: `one_over_one_minus_y_below_quadratic`, `turn_time_upper_constant`,
`turn_time_below_6_53`. The three turn integrals are imported from strict I06a/I07a/I08a;
the sole remaining named sorry is `sorry_lifted_angle_is_globally_defined`.
(In fact (15) is already below `6.53` even with the cruder uniform denominator
`rho^{3/2} - 8 lambda u >= 0.9628`: `2 pi/0.9628 = 6.5258 < 6.53`; the joint
integration of (15) is what leaves the `0.024` margin.)

This proves the first claim: a time `t_m <= 6.53` with `theta(t_m)` a multiple of
`2 pi`. At such a time `theta = 2 pi k` for some integer `k`, so `Z = e sin theta = 0`
and `X = e cos theta = +e`. This is a periapsis: `Z = l y = 0` gives `y = q.u = 0`,
and `X = 1 - rho r = e` is the maximum of `1 - rho r` (since `|X| <= e`), so `r` is
minimal (rho > 0). No sign ambiguity arises: every multiple of `2 pi` has `cos = +1`,
so the reached point is always the periapsis `X = +e`, never the apoapsis `X = -e`
(which sits at `theta ≡ pi`).

## 7. The periapsis radius (J8)

At `t_m`, `X = 1 - rho r = e`, so `r(t_m) = (1 - e)/rho`. From (6), `1 - e <= 1 - e0 + 29 lambda`;
from (4), `rho >= 1 - 14.112 lambda`. Hence

    r(t_m) <= (1 - e0 + 29 lambda) / (1 - 14.112 lambda).                                        (17)

The right side is at most `1 - e0 + 44 lambda` because
`(1 - e0 + 29 lambda) <= (1 - e0 + 44 lambda)(1 - 14.112 lambda)`, whose difference is
`lambda [15 - 14.112 (1 - e0 + 44 lambda)] >= lambda [15 - 14.112 * 1.044] > 0`
(using `1 - e0 <= 1` and `44 lambda <= 0.044`; `14.112 * 1.044 = 14.733 < 15`).
Therefore

    r(t_m) <= 1 - e0 + 44 lambda < 1 - e0 + 157 lambda,                                          (18)

the second inequality being `44 < 157`. Program: `periapsis_radius_below_44_lam`
(`15 > 14.112 * 1.044`), `shift_identity` (the cross-multiplied inequality),
`forty_four_below_157`. With (J3) `e0 >= sqrt(3)/2`, (18) gives `r(t_m) <= 1 - sqrt(3)/2 + 44 lambda`.

## 8. The reversed window (J9)

Let `q~(sigma) = q(-sigma)`, `Y~(sigma) = Y(-sigma)` for `sigma in [0, 6.53]`. By the
chain rule and the fact that the forces (2) depend on positions only, `(q~, Y~)` is
a classical solution on `[0, 6.53]`, with data at `sigma = 0` equal to
`(q0, -u0, Y0, -V0)`; in particular `rho~(0) = rho(0) = 1` and `|s~(0)| = |q0 x (-u0)| = |s0| <= 1/2`.
The scalars `r, |u|, R, rho, T, B, e` are unchanged under reversal (positions and
squared velocities only), while `w~0 = -w0`. Assume (1) with `min(0, w0)` replaced
by `min(0, -w0)`, or, stronger, by `-|w0|` (which implies both forms, since
`min(0, +-w0) >= -|w0|`). Then the lemma applies to `(q~, Y~)` on `[0, 6.53]`: there is
`sigma_m <= 6.53` with a periapsis of the reversed pair, hence a periapsis of the
original pair at `t = -sigma_m in [-6.53, 0]`, with the same `r(sigma_m) = r(t) <= 1 - e0 + 44 lambda`.
For the middle term this is the standard time-reversal argument (hand, no
uniqueness theorem needed; identical to
[h4-k7-clock-direct-first-exit](h4-k7-clock-direct-first-exit.md) section 8 and
[r3-k7-clock-eccentricity-window](r3-k7-clock-eccentricity-window.md) section 3,
both read).

## 9. Relation to the apoapsis counterexample, and to note 89

[r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md)
(refuted the unconditional `e <= C p^2`) is untouched: this lemma assumes
`|s0| <= 1/2` (so `e0 >= sqrt(3)/2`, **large** eccentricity) and concludes a hit,
not a small `e`. The two statements are about different regimes and do not
conflict. The large-`e` hypothesis is exactly the complementary clock: the
"spin bounded below" case (`|s| >= 1/2`, small `e`) is a different lemma and is not
claimed here.

Note 89 section 3's displayed estimate is recovered as the cruder branch: a
uniform denominator `rho^{3/2} - 14 lambda u` (valid for `e >= 0.49`) gives
`(2 pi + 116 lambda)/0.94 < 7`. This leaf replaces `14 lambda` by `8 lambda` (via
`e >= 0.837`) and integrates the pieces jointly, reaching `6.53`.

## 10. Sources, and whether they were read

* [Note 89, sections 1 to 4](../notes/89-b-binary-clock.md): **read** in full.
  Condition (1), the definitions of `rho, lambda, c, w0`, the estimates (4) to (6),
  and the lifted-angle rate (11) are note 89's. Section 3's `theta'` formula is
  re-derived here (section 4) rather than quoted.
* [h4-k7-clock-direct-first-exit](h4-k7-clock-direct-first-exit.md): **read** in
  full. Source of the safe-prefix estimates (J2) and of the reversal argument
  (section 8). It is a **proved** sibling; using its estimates is the one read
  join.
* [r3-k7-clock-turn-integrals](r3-k7-clock-turn-integrals.md): **read** in full.
  The turn integrals (JF) and the number `6.53 = 2 pi (1 + 39.2/1000)` originate there;
  their exact machine-checked statements are now imported from I06a/I07a/I08a.
* [r3-k7-clock-eccentricity-window](r3-k7-clock-eccentricity-window.md),
  [r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md),
  [r3-k7-clock-regularised-ode](r3-k7-clock-regularised-ode.md): **read** (their
  first sections and the parts cited above). None is used as a premise beyond what
  is restated.
* [H-ROUND3.md](H-ROUND3.md) (k7), [H-ROUND2.md](H-ROUND2.md) (G6a),
  [H-README.md](H-README.md), and `LEAF_B.md` sections H, H6, H7: **read**.
* **Quoted, not read:** `pi < 3.1416` (Archimedes). Nothing else rests on an
  unread source. No outside paper was read; no float run is used.

## 11. Checks, and what a second reader must check

`uv run chemlean three_bodies/leaves/h4-k7-clock-lifted-periapsis.chem.py`:
`not finished (23 theorems; resting 1 on sorry, 7 on assumptions)`.
`uv run chemlean --sorries ...`: lists only the continuous lift of the angle. The
"assumptions" are the `given` hypotheses of the scalar implications (for example
`rho > 0`, `ss >= 0`), discharged in the prose.

The program checks: `e0^2 >= 3/4` from `|s0| <= 1/2`; `sqrt(3)/2 > 866/1000`;
`e_min > 0`; the drift constant `14.112 = 7 * 2.016`; the `a` bound `21.168 = 1.5 * 14.112`;
the identity `X^2 + Z^2 = e^2`; `e <= 1` from `e^2 = 1 - rho |s|^2`;
`c1, c2` and `c1^2 + c2^2 <= (8 * 0.837)^2`; Cauchy-Schwarz on the circle;
`1/(1-x) <= 1 + x + 2x^2` on `[0, 1/2]`; the turn-time constant
`C_UB = 2.070800...` with `3.1416 * C_UB = 6.5056 < 6.53`; the periapsis margin
`15 > 14.112 * 1.044`; and `44 < 157`. The turn integrals are strict imports; the derivatives,
angle lift, and reversal remain hand steps.

**Open steps (named):** the continuous lift (J4 upper paragraph's existence part).
**Read join:** J2 (safe-prefix estimates
from the proved sibling). A **second agent** must read sections 4 to 6 for
missing cases (in particular the passage from "reaches a multiple of `2 pi`" to
"`X = +e`"), re-check the constants against the sibling's J2, and confirm the
reversal of section 8; that independent check has not been performed here. Under
the strict rule (a second agent, no `sorry`, no read join, no open reduction) this
leaf is **not closed**; on its own completeness it reports one calculus sorry and the one read
join, which is the honest status **proved-conditional**. The independent I06a/I07a/I08a reviews
cover only the imported micro-obligations, not the whole parent.
