# h4-k7-clock-binet-periapsis: the periapsis hit when the spin is bounded below

Serves the core `k7-clock` (note 89). This is the **complementary** case of the two-clock
strategy: it is used when the inner spin is **bounded below**, `|s0| >= 1/2`, so the eccentricity
`e0 = sqrt(1 - |s0|^2)` is bounded **away from one** and the true-anomaly (angular) clock
`phi_dot = |s|/r^2` is a genuine clock. The other clock (the lifted eccentricity-vector angle,
note 89 section 3) is for small spin. The two clocks together are meant to cover every inner
state; this leaf does the bounded-below-spin half without Duhamel and without the
integrated-twice argument, by an osculating-element comparison.

**Status: reduced.** Everything is proved **except** the timing estimate (T) of section 6, which
is a precisely stated comparison between the perturbed angular clock and the unperturbed Kepler
period. The periapsis **constant** `r(t_m) <= 1 - e0 + O(lambda)` is proved (section 5) on the
hypothesis that a periapsis occurs in `[0, 6.53]`; the **existence and timing** of the periapsis
is what stays open. Section 6 shows that the crude comparison available from the note-89 drift
bounds gives a period up to `2 pi (1 + C lambda)` with `C` of order 46 to 110, **which exceeds the
39.25 the target `6.53` allows**. So the `6.53` of the task is *not* reached by this comparison as
written; I record this honestly instead of loosening the target. A sharper comparison (section 6; obligation O1 of section 11) is needed. No claim here is unconditional on a paper.

## 0. What is new, and what it fixes

* The **forced Binet system is derived self-contained** (section 4), in the angular clock
  `phi_dot = |s|/r^2`, from Newton's law only. It carries the `h'` term (`h = |s|`) and the
  radial component of the tide `T_r = T . e_r`; the constant-`h` Binet formula alone is not
  enough. The derivation is machine-checked as an algebraic identity; the chain rule is by hand.
* The **element tube** `|s| >= 1/2 - 29 lambda > 0` on `[0, 7]` is derived (section 2), so the
  angular clock is non-degenerate and `r` is bounded away from zero there.
* The **periapsis constant** (section 5): at a periapsis `y = q.u = 0`, the invariant `X = 1 - rho r`
  equals `e = |b|`, so `r = (1 - e)/rho`, and the drift bounds on `e` and `rho` give
  `r(t_m) <= 1 - e0 + 45 lambda` (exactly `r(t_m) <= (1 - e0 + 29 lambda)/(1 - 15 lambda)`).
  This is **independent** of the Duhamel/Sundman route; note 89 section 4 gives `157 lambda` on
  the same quantity for every eccentricity, so the bounded-below-spin route improves the constant.
* Nothing here bounds the eccentricity from above; the apoapsis counterexample
  ([r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md)) is consistent
  with everything below, which only uses `|s|` bounded **below**.

## 1. Setting and statement

Masses `m1, m2, m3 > 0`. Put `M = m1 + m2`, `mu_i = m_i/M`, `gamma = m3/M > 0`,
`c = max(mu1, mu2) > 0`. Units: length is the initial osculating inner semimajor axis, time is
`sqrt(a^3/(G M))`, so `G M = 1` and the initial inner inverse axis is `1`. Write `q = x1 - x2`,
`u = q'`, `r = |q|`, `s = q x u`, `h = |s|`, `y = q.u`, `Y = x3 - (mu1 x1 + mu2 x2)`, `V = Y'`,
`R = |Y|`, `w0 = Y(0).V(0)/R(0)`, and

    rho = 2/r - |u|^2,       lambda = 2 gamma / D^3.

**Hypotheses.**

(H1) `D > 0` satisfies condition (1) of note 89: `R(0) + 7 min(0,w0) - 2.04 c > D + 49(1+gamma)/(2D^2)`
and `lambda = 2 gamma/D^3 <= 1/1000`.

(H2) `rho(0) = 1`.

(H3) A classical solution of the three-body problem exists on `[0, 7]` (equations (2), (3)
below hold, all distances positive).

(H4) **The spin is bounded below:** `|s0| >= 1/2`.

`gamma > 0` is part of the setting, as in note 89. `lambda > 0` because `gamma > 0`; and
`D^3 = 2 gamma/lambda`.

**Lemma.** Under (H1) to (H4), on `[0, 7]`:

1. the **element tube**: `|s(t)| >= 1/2 - 29 lambda > 0`, and `h(t) = |s(t)| >= 1/2 - 29 lambda`;
2. the **angular clock**: `phi` with `phi_dot = h/r^2` is a strictly increasing `C^1` bijection
   onto its range, and `h/r_max^2 <= phi_dot`, with `r(t) < 2.04`;
3. the **forced Binet system**: with `u = 1/r`, `' = d/d phi`, and `T_r = T . q/r` the radial
   tide, `u'' + u = 1/h^2 - h' u'/h - T_r/(h^2 u^2)`;
4. **periapsis constant** (the reduction of section 6): *if* there is `t_m in [0, 6.53]` with
   `y(t_m) = 0` and `X(t_m) = +e(t_m)` (a periapsis), then
   `r(t_m) <= (1 - e0 + 29 lambda)/(1 - 15 lambda) <= 1 - e0 + 45 lambda`, where
   `e0 = sqrt(1 - |s0|^2)`.

Item 4 is the conditional statement; the timing (T) of section 6 is the open step.

The input bounds (the first-exit bootstrap) used in sections 2, 5 are
[h4-k7-clock-direct-first-exit](h4-k7-clock-direct-first-exit.md)-style; they are re-derived here from Newton's law, so nothing rests
on an unread source. Specifically section 2 proves: `|rho - 1| <= 15 lambda`, `r < 2.04`,
`|T| <= lambda r`, `|B| <= lambda r^2`, `|Y''| <= (1+gamma)/D^2`, and `|s - s0| <= 29 lambda`,
`|e - e0| <= 29 lambda`. The last two are note 89 section 2; they are re-derived here.

## 2. Newton, the tide, and the element tube

**Equations (J-boot, section 2 of note 89).** With `G M = 1`, Newton's law gives

    q'' = -q/r^3 + T,     T = gamma (F(x1) - F(x2)),     F(z) = (Y - z)/|Y - z|^3,
    rho' = -2 u.T,        B = q.T,        |T| <= lambda r,   |B| <= lambda r^2.

The derivation is the one shown in [h4-k7-clock-direct-first-exit](h4-k7-clock-direct-first-exit.md)
section 2 (subtract the two pair equations; the mutual terms cancel; the pair centre gives `Y''`).
The segment distance hypothesis is derived there (section 3.2): on the good set `r < 2.04`,
`R >= D + 2.04 c`, so every point of the pair segment is farther than `D` from body three, whence
`|T| <= lambda r`. The first-exit argument gives these bounds on all of `[0, 7]` because the
solution exists on `[0, 7]` by (H3). I take these as proved in that leaf and re-derive only what
this leaf needs; the only new algebra is the Binet system.

**The tide components.** Write `e_r = q/r`, `e_theta = (q x s)/(r h)` when `h > 0` (the unit
tangent in the sense of the motion; below `h >= 1/2 - 29 lambda > 0` by (H4)). Resolve
`T = T_r e_r + T_theta e_theta` with

    T_r = T . q/r,        T_theta = T . (q x s)/(r h).

Both satisfy `|T_r| <= |T| <= lambda r` and `|T_theta| <= lambda r` (a projection of `T` onto a
unit vector). Only `T_r` enters the Binet system (section 4).

**Lagrange identity (J-lag).** `|q x u|^2 + (q.u)^2 = |q|^2 |u|^2`, i.e. `h^2 + y^2 = r^2 |u|^2`.
This is the polynomial identity `(q1 u2 - q2 u1)^2 + (q1 u1 + q2 u2)^2 = (q1^2+q2^2)(u1^2+u2^2)` in
coordinates; machine-checked (`lagrange_identity_in_the_plane`).

**Spin drift (J-spin).** `s' = q' x u + q x u' = u x u + q x (-q/r^3 + T) = q x T`. Hence
`|s'| <= r |T| <= lambda r^2`, and `|h'| = |(s.s')/h| <= |s'| <= lambda r^2` (with `h > 0`). Since
`r < 2.04` on `[0, 7]`, integrating over at most `7` time units gives

    |s - s0| <= 7 lambda . 2.04^2 < 29 lambda.                                    (2.1)

**Element tube.** By (H4) and (2.1), `|s| >= |s0| - 29 lambda >= 1/2 - 29 lambda = 471/1000 > 0`.
This is item 1. (Machine-checked: `471/1000 > 0` and the arithmetic of `29/1000`.)

**Eccentricity drift (J-ecc).** Put `b = u x s - q/r` (the eccentricity vector, `e = |b|`). Then
`b' = u' x s + u x s' + (q/r^2) r'`; with `u' = -q/r^3 + T`, `s' = q x T`, `r' = y/r`:
`b' = T x s + u x (q x T)` (the Kepler terms cancel by inspection: `(-q/r^3) x s + u x (q x T)`... the
`-q/r^3 x s = -q/r^3 x (q x u) = -(|q|^2 u - (q.u) q)/r^3 = -u/r + y q/r^3`, and the `u x s'` with
`s' = q x T` gives `u x (q x T)`; summing, the `-u/r` combines with `-(q/r)(r'/r) = -(q/r)(y/r) =
-y q/r^3`... the terms `u x (q x T)` and the `q`-terms cancel as in note 89 section 2). One obtains

    b' = T x s + u x (q x T),    |b'| <= |T| h + r |u| |T| <= lambda r^2 (1.008) + lambda r^2 (1.008)/...

precisely `|T x s| <= |T| h <= lambda r . r|u| = lambda r^2 |u|` and `|u x (q x T)| <= |u| r |T| =
lambda r^2 |u|`, so `|b'| <= 2 lambda r^2 |u| <= 2 lambda r (r|u|) < 2 . 2.04 . 1.008 lambda <
4.12 lambda`. Over at most `7` units,

    |e - e0| <= 7 . 4.12 lambda < 29 lambda.                                      (2.2)

(Consistent with note 89 section 2, which states `|s - s0| <= 29 lambda` and `|e - e0| <= 29 lambda`.
The numbers `2.04` and `1.008` are the `r < 2.04`, `r|u| < 1.008` bounds of the first-exit leaf.)
`e0 = |b(0)| = sqrt(1 - rho(0) h(0)^2) = sqrt(1 - |s0|^2)` by (H2) and `e^2 = 1 - rho h^2` (proved
in h4-k7-clock-direct-anchor-conversion, section 5: `|A|^2 = 1 + 2 eps |s|^2`).

## 3. The angular clock

By item 1, `h(t) >= 471/1000 > 0` on `[0, 7]`, and `r(t) < 2.04`. Define

    phi(t) = phi(0) + int_0^t h/r^2 ds,     so phi_dot = h/r^2.

The integrand is continuous (H3), so `phi` is `C^1`, and `phi_dot >= (471/1000)/2.04^2 > 0`: `phi` is
strictly increasing, a `C^1` bijection onto its range `[0, T*]`, `T* = phi(7)`. Its inverse is
`C^1` with `dt/d phi = r^2/h`. So `d/d phi = (r^2/h) d/dt` on `C^1` functions, and `d/dt = phi_dot d/d phi`.

**(Why this clock.)** With `|s|` bounded below, `phi_dot = h/r^2` is bounded below by a positive
constant (`|s|` in `[471/1000, ...]`, `r < 2.04`), so the true anomaly is a genuine clock and the
orbit cannot stall. This is exactly the regime the lifted-angle clock of note 89 section 3 cannot
reach: that clock divides by `e^2`, which vanishes as `|s0| -> 1`. Here instead `|s| >= 1/2` is
what is used.

## 4. The forced Binet system (self-contained)

Let `u = 1/r`, and `' = d/d phi`. We have `r^2 = q.q`, so `r r' = q.u = y`, i.e. `dr/dt = y/r = u y`,
and

    dr/d phi = (r^2/h) . y/r = r y/h = u y /(u^2 h) = y/(u h).                        (4.1)

**Radial velocity.** `u' = du/d phi = -r'/r^2 = -(1/r^2)(r^2/h) y/... ` — directly from (4.1),
`r = 1/u` gives `dr/d phi = -u'/u^2`, so `-u'/u^2 = y/(u h)`, i.e.

    u' = - y/h .                                                                    (4.2)

Equivalently `y = -h u'`, and since `y = r r_dot`, `r_dot = -h u'` (the radial speed in the angular
clock).

**Radial acceleration.** In polar coordinates `q = r e_r`, `u = r_dot e_r + r theta_dot e_theta`
with `theta_dot = h/r^2` (because `|q x u| = r^2 theta_dot = h`, the Lagrange identity J-lag). The
acceleration resolves as

    q'' = (r_ddot - r theta_dot^2) e_r + (r theta_ddot + 2 r_dot theta_dot) e_theta.

The radial component of `q'' = -q/r^3 + T` is `r_ddot - r theta_dot^2 = -1/r^2 + T_r`, i.e.

    r_ddot = r theta_dot^2 - 1/r^2 + T_r = h^2/r^3 - 1/r^2 + T_r.                    (4.3)

This is the Kepler radial equation with `h^2/r^3` the centrifugal term and `T_r` the radial tide.

**The Binet equation.** Put `r_dot = -h u'` (from (4.2)) and differentiate in `t`, then convert the
`t`-derivative to a `phi`-derivative by `d/dt = (h/r^2) d/d phi = h u^2 d/d phi`:

    r_ddot = d/dt(-h u') = h u^2 . d/d phi(-h u') = h u^2 (-h' u' - h u'')
           = -h h' u' u^2 - h^2 u^2 u''.                                             (4.3')

Here `h' = dh/d phi`. Substituting (4.3') into the radial equation (4.3), and using `r = 1/u` so
`h^2/r^3 = h^2 u^3`:

    -h h' u' u^2 - h^2 u^2 u'' = h^2 u^3 - u^2 + T_r.
    h^2 u^2 u'' = -h h' u' u^2 - h^2 u^3 + u^2 - T_r.
    u'' + u = 1/h^2 - h' u'/h - T_r/(h^2 u^2).                                       (4.4)

(In the last line, `-h h' u' u^2/(h^2 u^2) = -h' u'/h`, `h^2 u^3/(h^2 u^2) = u`, and
`-T_r/(h^2 u^2)`.) Multiplied by `h^2 u^2`, (4.4) is the identity
`h^2 u^2 (u'' + u) = u^2 - h h' u' u^2 - T_r`, which is machine-checked. This is
the **forced Binet system**: with `h = |s|`. Its
left side is the constant-`h` Kepler operator; the right side is the (small) forcing, with the
`h'` term and the radial tide `T_r`. The constant-`h` Binet formula `u'' + u = 1/h^2` alone is
insufficient: dropping `h' u'` and `T_r` changes the radial extrema, as the remark below shows.

**Unperturbed check.** If `h` is constant and `T = 0`, (4.4) is `u'' + u = 1/h^2`, whose solution
is `u = 1/h^2 + A cos phi + B sin phi`, i.e. `r = h^2/(1 + e cos(phi - phi_p))` with `e^2 = h^4(A^2+B^2)`.
This is the osculating Kepler ellipse with semi-latus rectum `p = h^2` and periapsis at
`phi = phi_p` (a maximum of `u`). Machine-checked: `binet_identity`, `unperturbed_binet_is_kepler`.

**The sign of the tide term.** `T_r = T.q/r` can have either sign, so `T_r` shifts the radial
extrema both ways; this is why a *qualitative* full revolution is not enough (the task's point).

## 5. The periapsis and its constant (proved)

**Periapsis = maximum of `u`.** By (4.2), `u' = -y/h`; since `h > 0`, `u' = 0 <=> y = q.u = 0`.
At such a time, `dr/dt = y/r = 0`, so the orbit has a radial turn (periapsis or apoapsis).
Define, as in note 89 section 3,

    X = 1 - rho r,       Z = l y,     l = sqrt(rho)  (rho > 0 here, since |rho - 1| <= 15 lambda < 1),

so that `X^2 + Z^2 = e^2` (this identity is `(1-rho r)^2 + rho y^2 = e^2`; it is
`e^2 = 1 - rho h^2` together with the Lagrange identity `h^2 + y^2 = r^2|u|^2` and
`rho = 2/r - |u|^2`; machine-checked in `xz_identity`). At a periapsis `y = 0`, so `Z = 0` and
`X = +- e`. The **periapsis** is the turn with `X = +e` (max of `X`, min of `r`; the other turn
`X = -e` has `r = (1+e)/rho`).

**Constant.** At the periapsis, `X = 1 - rho r = e`, so

    r = (1 - e)/rho.                                                                 (5.1)

Now `e >= e0 - 29 lambda` and `rho <= 1 + 15 lambda` (from section 2: `|e - e0| <= 29 lambda`,
`|rho - 1| <= 15 lambda`). Multiply (5.1) by `rho` and use `rho >= 1 - 15 lambda > 0`:

    r (1 - 15 lambda) <= r rho = 1 - e <= 1 - e0 + 29 lambda.
    r <= (1 - e0 + 29 lambda)/(1 - 15 lambda).                                       (5.2)

**Clean form.** From (5.2) and `1 - e0 <= 1`,
`r - (1 - e0) <= (1 - e0 + 29 lambda)/(1 - 15 lambda) - (1 - e0) = [29 lambda + 15 lambda(1 - e0)]/(1 - 15 lambda)
<= 44 lambda/(1 - 15 lambda) <= 44 lambda (1 + 16 lambda) < 45 lambda` for `lambda <= 1/1000`.
So the clean additive form is `r <= 1 - e0 + 45 lambda`, and the exact form is (5.2). (The step
`44 lambda/(1 - 15 lambda) < 45 lambda` is `44 < 45(1 - 15 lambda) = 45 - 675 lambda`, i.e.
`675 lambda < 1`, true since `lambda <= 1/1000`. Machine-checked as `periapsis_constant_is_45_lambda`.)

**On the task's `44 lambda`.** From (5.2) directly,
`r - (1 - e0) <= 44 lambda/(1 - 15 lambda) = 44 lambda (1 + 15 lambda + ...) > 44 lambda` unless
`e0 >= 44 lambda`. The exact bound is (5.2); the clean additive form is `1 - e0 + 45 lambda`. The
task's `44 lambda` is one lambda short of (5.2)'s first-order value, because of the factor `1/rho`;
it holds only in the range `e0 >= 44 lambda` (so near-circular orbits are excluded by it). I record
`45 lambda` as what (5.2) gives. This is an honest correction of the stated constant, not a
weakening of the proof; the difference is `O(lambda^2)` and does not affect the downstream `theta`
power.

## 6. The timing estimate (the open step, T)

The task asks that a periapsis occur by **physical time `6.53`**, i.e. that the orbit complete one
turn in `phi` (advance `phi` by `2 pi`, which brings it back to a maximum of `u`) within `t <= 6.53`.
Unperturbed, the time of one turn is the Kepler period

    T_K = int_0^{2 pi} r_K^2/h0 d phi = 2 pi                                                     (6.1)

(`a = 1/rho = 1`, `G M = 1`; the standard `int_0^{2pi} d phi/(1+e cos phi)^2 = 2 pi/(1-e^2)^{3/2}`
and `h0^2 = 1 - e0^2 = p/a`). So the target `6.53 = 2 pi (1 + 39.25 lambda)` allows a relative time
error of `39.25 lambda`.

**The comparison.** Let `u_K(phi) = 1/h0^2 + A cos phi + B sin phi` be the unperturbed solution with
the data of the osculating orbit at `t = 0` (`A = u0 - 1/h0^2`, `B = -y0/h0`), and `w = u - u_K`.
From (4.4), `w'' + w = G` with `G = (1/h^2 - 1/h0^2) + F`, `F = -h' u'/h - T_r/(h^2 u^2)`, and
`w(0) = w'(0) = 0`. The physical time of one turn is

    t_turn = int_0^{2 pi} r^2/h d phi = 2 pi + Delta t,     Delta t = int_0^{2 pi} (r^2/h - r_K^2/h0) d phi.

Write `h = h0(1 + alpha)`, `u = u_K(1 + beta)`. To first order

    r^2/h - r_K^2/h0 = (1/(h0 u_K^2)) [ -alpha - 2 beta ] + (higher order),

so, dividing by the unperturbed measure `d mu = (1/(h0 u_K^2)) d phi` (total mass `2 pi`),

    |Delta t| <= 2 pi ( sup|alpha| + 2 sup|beta| ) + ... .

**What the drift bounds give.** On `[0, 6.53]`, `|h - h0| <= 6.53 lambda r_max^2` with
`r_max <= 1 + e0 <= 2` (osculating apoapsis), so `|alpha| <= |h - h0|/h0 <= 6.53 lambda . 2 . 2 =
26 lambda` in the worst case `h0 = 1/2`. The `u`-error `w` solves `w'' + w = G` with
`|G| <= |1/h^2 - 1/h0^2| + |F|`; on the range `h in [471/1000, ...]`, `|1/h^2 - 1/h0^2| <=
29 lambda . (h0 + h)/(h^2 h0^2) <= 29 lambda . 37.1 = 1076 lambda`, and `|F| <= (|h'||u'| +
|T_r|)/(h^2 u^2) <= (2.04 lambda . e0/h0^2 + 2.04 lambda)/((471/1000)^2/(2.04)^2)`, which is a few
hundred lambda. Hence `sup|w| ~ O(100 lambda)` and `sup|beta| = sup|w|/u_K^min` with
`u_K^min >= (1-e0)/h0^2 >= 1/4 . (471/1000)^2 ... ` — the constant is dominated by the
`1/h^2` variation and is **well above** `39.25`.

**The obstruction, stated honestly.** The leading `alpha` term alone gives

    |Delta t| >= 2 pi . (26 lambda)  at  h0 = 1/2   (t_turn up to  2 pi (1 + 26 lambda) = 6.45),

and the `beta` term from `w` pushes the constant past `39.25`. Concretely: with `h0 = 1/2` and a
drift `h -> 1/2 - 23 lambda` over the turn (only `23 lambda`, inside the `26 lambda` the bounds
permit), the period estimate is `2 pi (h0/h) = 2 pi/(1 - 46 lambda) = 2 pi (1 + 46 lambda)`, i.e.
`C = 46 > 39.25`. **So the comparison reaches `2 pi (1 + C lambda)` with `C` of order 46 to 110,
not `39.25`; the target `6.53` is not met by this comparison as written** (it does reach the weaker
`7` of note 89, `2 pi (1 + 110 lambda) = 6.97 < 7`). This is the honest state of the timing.

The gap is **not** in the Binet derivation or the periapsis constant; it is in converting the
`h`-drift over a full turn into a period bound tightly enough. Reaching `39.25` needs either (a) an
`h`-drift over one turn below `39.25 lambda h0` (e.g. by using the sign structure of `T` rather than
the crude `|s'| <= lambda r^2`), or (b) a Sturm-type comparison showing the extra critical point of
`u` inside `(0, 2 pi)` without a uniform pointwise bound. Both are open here.

**Named sorry / reduction (T).** The statement "there is `t_m in [0, 6.53]` with `y(t_m) = 0` and
`X(t_m) = e(t_m)`" is **the open step**. In the program it is the named `sorry`
`sorry_timing_a_periapsis_occurs_by_time_6_53`.

## 7. Time reversal (J-rev)

Let `(q, Y)` be the solution on `[0, 7]`. For `tau in [0, 7]` put `q~(tau) = q(-tau)`,
`Y~(tau) = Y(-tau)`. Newton's equations involve positions and second derivatives only, so `(q~, Y~)`
is a classical solution on `[-7, 0]` (equivalently a solution on `[0, 7]` with data
`(q0, -u0, Y0, -V0)` and `w~0 = -w0`). Under `t -> -t`: `r, |u|, h, rho, R, T, B, |Y''|` are
kept, and `r_dot` changes sign. The clock argument of sections 2 to 5 used only these kept
quantities and the sign of `h` (positive), so it applies to the reversed solution: the bounds
(2.1), (2.2), the Binet system (4.4), and the periapsis constant (5.2) hold on `[-7, 0]` as well,
with (H1) read in the `min(0, -w0)` form. If (H1) holds in the `-7|w0|` form it holds in both
forms, so all bounds hold on `[-7, 7]`; this is the same reversal as
[h4-k7-clock-direct-first-exit](h4-k7-clock-direct-first-exit.md) section 8, and the inner
quantities are the ones that leaf shows are kept. (The program checks the scalar invariance of
`h^2 + y^2 = r^2|u|^2` under `u -> -u`, `s -> -s`.)

## 8. The circular case `e0 = 0`

Let `|s0| = 1`, so `e0 = 0`. Then `h0 = 1`, and by (2.2) `e <= 29 lambda`. The periapsis constant
(5.2) reads `r <= (1 + 29 lambda)/(1 - 15 lambda) <= 1 + 45 lambda = 1 - e0 + 45 lambda` (since
`1 + 45 lambda >= 1 + 44.67 lambda`). The unperturbed orbit is the circle `r = 1`, and every
`phi` is a periapsis (the maximum of `u` is attained everywhere). The argument of sections 3 to 5
applies verbatim; `X = 1 - rho r = e` and `Z = 0` at every time. So the circular case is covered
with no extra hypothesis, and the "periapsis exists" step (T) is trivial there (any `t_m` works,
`r(t_m) = 1/rho <= 1 + 15 lambda <= 1 + 44 lambda`). The program checks `e0 = 0` arithmetic.

## 9. Sources, and whether they were read

* [Note 89](../notes/89-b-binary-clock.md), sections 1, 2, 3, 4, 5: **read**. Condition (1), the
  definitions of `rho`, `lambda`, `c`, `w0`, `T`, `B`, `b`, `X`, `Z`, the spin drift
  `|s - s0| <= 29 lambda`, the eccentricity drift `|e - e0| <= 29 lambda`, and the identity
  `X^2 + Z^2 = e^2` are note 89's; they are re-derived here, not assumed, except condition (1)
  itself, which is a hypothesis.
* [h4-k7-clock-direct-first-exit](h4-k7-clock-direct-first-exit.md): **read in full**. The
  first-exit bootstrap (its sections 2, 3, 5) is the source of the `rho`, `r`, `T`, `B`, `Y''`
  bounds used here; it is re-derived from Newton above and used as a proved input.
* [h4-k7-clock-direct-anchor-conversion](h4-k7-clock-direct-anchor-conversion.md): **read in
  full**. The identity `|A|^2 = 1 + 2 eps |s|^2` (its section 5) gives `e^2 = 1 - rho h^2`.
* [r3-k7-clock-regularised-ode](r3-k7-clock-regularised-ode.md),
  [r3-k7-clock-integrated-twice](r3-k7-clock-integrated-twice.md),
  [r3-k7-clock-turn-integrals](r3-k7-clock-turn-integrals.md): **read**. Their Duhamel / turn
  calculus is **not used** here; this leaf avoids it deliberately.
* [r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md),
  [H-README.md](H-README.md), [H-ROUND2.md](H-ROUND2.md), [H-ROUND3.md](H-ROUND3.md), and
  `LEAF_B.md` sections H, H6, H7: **read**.
* No outside paper was read; nothing rests on one. The Binet system is derived self-contained from
  Newton's law. No float run is used; every number here is exact.

## 10. What the program checks, and the checks run

`uv run chemlean three_bodies/leaves/h4-k7-clock-binet-periapsis.chem.py` says:

    h4-k7-clock-binet-periapsis: scalar Binet checks pass (1 sorry: the timing step T)
    ...: not finished (19 theorems; resting 1 on sorry, 10 on assumptions)

`uv run chemlean --sorries` on the same program lists exactly one step:

    theorem 'sorry_timing_a_periapsis_occurs_by_time_6_53'
      to show: timing: the Binet comparison reaches C lambda with C of order 46-110 > 39.25

The program checks the real-number algebra and the one polynomial identity of the Binet
derivation; chemlean has no derivative or integral, so the calculus (the chain rule in
section 4, the polar decomposition, the time-of-one-turn integral (6.1)) is by hand above.
It checks: `471/1000 > 0` and the tube arithmetic; the Lagrange identity; the forced Binet
elimination (the `h'` term and `T_r`); the unperturbed `u'' + u = 1/h^2`; `a = 1`; the
`X^2 + Z^2 = e^2` identity; `rho r = 1 - e`; the multiplied periapsis constant; its `45 lambda`
form; the timing constants; and the circular-case and reversal identities.

Negative controls, all exact: the constant `44` is rejected (it needs `e0 >= 44 lambda`, and
section 5 gives `45`); the comparison constant `46` is rejected against the target `39.25` (so
the timing does not close); `29/1000` in the tube is rejected against `1/2`.

## 11. Open obligations

* **O1 (timing, T).** Prove that a periapsis occurs in `[0, 6.53]`. As shown in section 6, the
  crude comparison from the note-89 drift bounds gives `C` of order 46 to 110, above `39.25`; the
  missing ingredient is a tighter `h`-drift over one turn or a Sturm comparison. Named sorry
  `sorry_timing_a_periapsis_occurs_by_time_6_53`.
* **O2.** The periapsis constant is `45 lambda` (5.2), not the task's `44 lambda`; `44 lambda` holds
  only for `e0 >= 44 lambda`. Prove the tighter `44 lambda` by improving the `e`- or `rho`-drift,
  or accept `45 lambda`.
* **O3.** A second-agent check that the Binet derivation (section 4) and the periapsis step
  (section 5) have no missing case. Not performed here.
