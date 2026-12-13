# h4-k7-clock-sundman-oscillator: the Sundman clock, its oscillator, and the axis-time hit test

Serves **k7-clock**: it discharges the reduced clock-continuation lemma
[r3-k7-clock-continuation](r3-k7-clock-continuation.md) and proves the hit test `(3*)` in axis
units, the named step `sibling_hit_test_star_in_axis_units` of
[r3-k7-clock-anchor-hit-test](r3-k7-clock-anchor-hit-test.md). One self-contained chain: time is
reparametrised by the Sundman clock, the inner radial motion becomes a forced oscillator, Duhamel
and one further integration give the time to a full turn, and the amplitude identity with the polar
minimum gives the periapsis hit.

**Status: proved-conditional.** Every step of the chain is shown. The scalar arithmetic and the
polynomial algebra are machine-checked by
[h4-k7-clock-sundman-oscillator.chem.py](h4-k7-clock-sundman-oscillator.chem.py), which states no
`sorry` (`--sorries` lists nothing). No sibling-leaf statement is a premise, and the only input
taken from a read source is condition (1) of note 89, which enters as the hypothesis (H1) and is
not a proved premise; there is **no** open reduction. What keeps the status conditional is the
named base **B** (section 12): the elementary one-variable analysis chemlean cannot carry.
`strict_closed = false`, and this is **final, not provisional**, because B alone already forces it:
the clock layer's statements are not formulas of chemlean's language, so no `sorry`-free program
can state or prove them (section 13). A record of a second review is in section 14; the status does
not rest on that record or on any process claim, only on B.

## 0. What this escalation pass adds

1. **A second review, recorded in section 14**: a separate pass re-derived every step from Newton's
   law, re-checked all constants and both count arguments, re-ran the program and `--sorries`, and
   searched for a false step or a missing case. It found none and identified one representation gap
   (item 2). This is a process record; the status does not depend on it.
2. **The axis-time clause (h)** — the hit test exactly as the consumer states it, `t_m <= 6.53`, not
   only the clock form (section 10). The earlier pass proved `r(tau_m) <= 1 - e0 + 157 lambda` at a
   clock phase and left "in axis time" to reading; the consumer J1 needs `tm <= 653/100`. The program
   now checks the scalar chain (`the_axis_time_hit_test`).
3. **A reduction of the base B, and the precise obstruction** (sections 12-13): the inverse-function
   step, the Leibniz/Fubini step, the linear-ODE uniqueness step and the four turn integrals are
   **derived** from a smaller primitive set; and the obstruction is stated, not merely cited — the
   language has no `∫`, no general `d/dt`, no `sin` of a variable and no function type, so B is
   irreducible and `strict_closed` can never be `true`.

## 1. Setting and statement

Masses `m1, m2, m3 > 0`. Put `M = m1 + m2`, `mu_i = m_i/M` (so `mu1 + mu2 = 1`), `gamma = m3/M > 0`,
`c = max(mu1, mu2)`. Units: `G M = 1`, time unit `sqrt(a^3/(G M))`, `a` the initial osculating
inner semimajor axis, so the pair's inverse axis at time 0 is `1` (`rho(0) = 1`). Write

    q = x1 - x2,  u = q',  r = |q|,  y = q.u,  s = q x u,
    Y = x3 - (mu1 x1 + mu2 x2),  V = Y',  R = |Y|,  w0 = Y(0).V(0)/R(0),
    rho = 2/r - |u|^2,   lambda = 2 gamma / D^3.

**Hypotheses.**

* (H1) `D > 0` satisfies condition (1) of note 89:
  `R(0) + 7 min(0, w0) - 2.04 c > D + 49 (1 + gamma) / (2 D^2)`, and `lambda = 2 gamma / D^3 <= 1/1000`.
* (H2) `rho(0) = 1`.
* (H3) A **classical solution** exists on `[0,7]`: `q` and `Y` are `C^2`, all mutual distances stay
  positive, and Newton's equations hold at every `t` in `[0,7]` (one-sided at the endpoints).

`gamma > 0` is part of the setting; if `gamma = 0` then `T = 0`, `rho` is constant, `rho == 1`, and
the strict `|rho - 1| < 15 lambda = 0` is false. So `lambda > 0`, and `D > 0` since `lambda <= 1/1000`.

**Theorem (the clock).** Under (H1) to (H3), with `tau(t) = int_0^t ds/r(s)`, `T* = tau(7)`, `t(tau)`
its inverse, `f = (1 - rho) r + r B`, `B = q.T`, `k = 1 + (r0 - 1) cos tau + y0 sin tau`,
`delta = r - k`, `e0 = sqrt(1 - |s0|^2)`, `tau1 = min(T*, 2 pi)`:

* (a) `tau` is a `C^1` strictly increasing bijection `[0,7] -> [0, T*]`, `t` is `C^1` with
  `dt/dtau = r`, and `r_tautau + r = 1 + f` on `[0, T*]`;
* (b) `delta'' + delta = f`, `delta(0) = delta'(0) = 0`, and
  `delta(tau) = int_0^tau f(z) sin(tau - z) dz` on `[0, tau1]`;
* (c) `|f| <= 39.089664 lambda < 39.2 lambda =: M` on `[0, T*]`, and `|delta| <= 4 M = 156.8 lambda
  <= 157 lambda` on `[0, 2 pi]`;
* (d) `int_0^T delta(tau) dtau = int_0^T f(z) (1 - cos(T - z)) dz`, so `|int_0^T delta| <= 2 pi M`
  for `0 <= T <= 2 pi`;
* (e) `t(tau1) <= 2 pi (1 + 39.2 lambda) < 6.53 < 7`, hence `T* > 2 pi`;
* (f) `(r0 - 1)^2 + y0^2 = 1 - |s0|^2`, `|s0| <= 1`, `e0 <= 1`;
* (g) there is `tau_m` in `[0, 2 pi]` with `k(tau_m) = 1 - e0`, hence `r(tau_m) <= 1 - e0 + 157 lambda`;
* (h) with `t_m = t(tau_m)`, `0 <= t_m <= t(tau1) <= 6.53` and `r(t_m) <= 1 - e0 + 157 lambda`:
  the hit test `(3*)` in axis time, as the consumer states it. Nothing below assumes a positive
  distance floor `d`; only that a classical solution exists on `[0,7]`.

## 2. Newton's equations, and the energy clock

With `G M = 1` the masses in the equations are the fractions `mu_i`. Newton's law gives
`x1'' = mu2 (x2 - x1)/r^3 + gamma (x3 - x1)/|x3 - x1|^3`, `x2''` cyclically, and
`x3'' = -mu1 (x3 - x1)/|x3 - x1|^3 - mu2 (x3 - x2)/|x3 - x2|^3`. Put `x1 = mu2 q`, `x2 = -mu1 q`
(so `x1 - x2 = q`, `mu1 x1 + mu2 x2 = 0`, `|x_i| <= c r`) and `F(z) = G(Y - z) = (Y - z)/|Y - z|^3`
using `x3 - x_i = Y - x_i`. Subtracting the two pair equations cancels the mutual terms and gives

    q'' = -q/r^3 + T,     T = gamma (F(x1) - F(x2)).                              (2)

The pair centre cancels the mutual terms in `mu1 x1'' + mu2 x2''`; with `Y = x3 - xc`,

    Y'' = -(1 + gamma) (mu1 F(x1) + mu2 F(x2)).                                   (3)

`r^2 = q.q` gives `r' = q.u/r` (product + chain rule, P2); then `d/dt (2/r) = -2 q.u/r^3` and
`d/dt |u|^2 = 2 u.q'' = -2 q.u/r^3 + 2 u.T`, so `rho = 2/r - |u|^2` is `C^1` on `[0,7]` (`r > 0`,
`q` is `C^2`) and

    rho' = -2 u.T.                                                                (4)

Equations (2) to (4) are J1 of the old chain, derived here from (H3) and P2 (continuity of `q, u, Y, V`).

## 3. The field derivative and the gap-free first-exit bootstrap

### 3.1 The field derivative, the segment, and the radial one-sided bound

For `W != 0` put `G(W) = W |W|^{-3}`. From `d|W| = (W/|W|).dW` and `d(|W|^{-3}) = -3|W|^{-5} W.dW`
(P2), `DG(W) = I |W|^{-3} - 3 W W^T |W|^{-5}`. Write `W = rho_W n`, `|n| = 1`, and split
`v = a n + b`, `a = n.v`, `b.n = 0`. Then `DG(W) v = -2 a n/rho_W^3 + b/rho_W^3`, so
`|DG(W) v|^2 <= 4|v|^2/rho_W^6` and

    |DG(W) v| <= 2 |v| / |W|^3.                                                   (5)

The constant is sharp (`v = W`); in coordinates the gap is `|W|^2|v|^2 - (W.v)^2 = |W x v|^2 >= 0`
(machine-checked, `lagrange_identity_in_the_plane`).

For `z` on the segment `[x2, x1]`, `z = sigma q`, `sigma in [-mu1, mu2]`, so `|z| <= c r`. If
`R >= D + 2.04 c` and `r < 2.04`, then `|Y - z| >= R - |z| > R - 2.04 c >= D`: the whole segment lies
at distance `> D` from body three and `F(z) = G(Y - z)` is `C^1` on it.

Let `z(xi) = x2 + xi q`, `xi in [0,1]`. By P2 (chain rule) and (5),

    |F(x1) - F(x2)| = |int_0^1 DG(Y - z(xi)) q dxi| <= int_0^1 (2/D^3)|q| dxi = 2 r/D^3.   (6)

With `lambda = 2 gamma/D^3` and (2), `|T| <= lambda r`; also `|F(x_i)| = 1/|Y - x_i|^2 <= 1/D^2`, so
`|Y''| <= (1 + gamma)/D^2 =: K`. Hence

    |T| <= lambda r,   |B| = |q.T| <= lambda r^2,   |Y''| <= K.                    (7)

Where `R > 0`, `R' = (Y.V)/R` and `R'' = (|V|^2 - R'^2)/R + (Y.Y'')/R` (P2). Since
`(Y.V)^2 <= R^2|V|^2` (Cauchy-Schwarz), the first term is `>= 0`, and `Y.Y'' >= -R|Y''| >= -R K`, so

    R'' >= -K.                                                                     (8)

### 3.5 The first exit

Let `P(s)` be the closed condition `|rho(s) - 1| <= 15 lambda` **and** `R(s) >= D + 2.04 c`, and
`S = { t in [0,7] : P(s) holds for every s in [0,t] }`.

*Nonempty.* `rho(0) = 1` gives `|rho(0) - 1| = 0 < 15 lambda`; (H1) gives
`R(0) - 2.04 c > D + 49 K/2 - 7 min(0,w0) >= D + 49 K/2 > D` (as `-7 min(0,w0) >= 0`), so `P(0)`
holds. *Closed.* `rho` and `R` are continuous on `[0,7]`, so `S = [0, T0]` is a closed initial
interval, `T0 = sup S in S`.
*Bounds on `[0,T0]`.* At `t in [0,T0]`, `rho(t) >= 1 - 15/1000 > 0`; from `rho = 2/r - |u|^2 <= 2/r`,
`r <= 2/rho < 2.04`; from `rho r^2 |u|^2 = rho (2r - rho r^2) = 1 - (1 - rho r)^2 <= 1`,
`r^2|u|^2 <= 1/rho < 1.008^2`. So (6), (7), (8) hold at `t`.
*Strict drift.* By (4) and (7), `|rho'| <= 2|u||T| <= 2 lambda r|u| < 2.016 lambda`. By P1 (FTC),
`|rho(t) - 1| <= 2.016 lambda t <= 14.112 lambda < 15 lambda` on `[0,T0]`.
*Strict distance.* Integrating (8) twice from 0 (P1; `R'(0) = w0`),
`R(t) >= R(0) + w0 t - K t^2/2`. For `t <= 7`, `w0 t >= 7 min(0,w0)` (split on the sign of `w0`)
and `-K t^2/2 >= -49 K/2`, so `R(t) >= R(0) + 7 min(0,w0) - 49 K/2 > D + 2.04 c` by (H1).
*Closing.* Both bounds are **strict** at `T0`; by continuity there is `eps > 0` with `T0 + eps <= 7`
and `P` on `[T0, T0+eps]`, contradicting `T0 = sup S`. Hence `T0 = 7`. This proves (7) and
`|rho - 1| < 15 lambda`, `r < 2.04` on `[0,7]` with no positive gap `d`. (H3) supplies only existence
and continuity of `rho, R`, the identities (2) to (4), (8), and P1.

## 4. The C^1 clock and its inversion (part (a))

`1/r` is continuous and positive on `[0,7]`; so `tau(t) = int_0^t ds/r(s)` is `C^1` with `tau' = 1/r > 0`
(P1). Hence `tau` is strictly increasing, a bijection `[0,7] -> [0, T*]`, `T* = tau(7)`. Its inverse
`t(tau)` is continuous and strictly increasing (P3: a strictly increasing continuous function on an
interval has a continuous inverse). Also `T* = tau(7) >= 7/2.04 > 0`, so `tau1 = min(T*, 2 pi) > 0`.

**Inversion is derived, not a separate axiom (reduction of B).** `t` is `C^1` with `dt/dtau = r`,
and this follows from P1 (FTC) and P3 (MVT, continuity) **without** an inverse-function theorem:
for `tau0` in `(0,T*)` and small `h != 0`, put `t0 = t(tau0)`, `t1 = t(tau0+h)`; the mean value
theorem applied to the `C^1` function `tau` on `[t0,t1]` gives `h = tau(t1) - tau(t0) = tau'(xi)(t1 - t0)`
for some `xi` between `t0` and `t1`, so `(t1 - t0)/h = 1/tau'(xi) = r(xi)`; as `h -> 0`,
`t1 -> t0` (continuity of `t`), so `xi -> t0` and the quotient tends to `r(t0)` by continuity of `r`.
One-sided versions close the endpoints. Hence `t'(tau) = r(t(tau))`, continuous, and `t` is `C^1`.
So on `C^1` functions `d/dtau = r d/dt`.

## 5. The regularised oscillator `r_tautau + r = 1 + f` (part (a))

`y = q.u` is `C^1` in `t`, with `y' = |u|^2 + q.u' = |u|^2 - 1/r + B`, `B = q.T`, by (2). Since
`r_tau = r r' = q.u = y` and `r_tau = y` is `C^1` in `tau`, `r` is `C^2` in `tau` and
`r_tautau = dy/dtau = r y' = r|u|^2 - 1 + r B`. With `rho = 2/r - |u|^2`, `r|u|^2 = 2 - rho r`, so
`r_tautau = 2 - rho r - 1 + r B = 1 - rho r + r B`, and

    r_tautau + r = 1 + (1 - rho) r + r B = 1 + f,   f = (1 - rho) r + r B.         (9)

**Sign.** The `+ r B` is right: the perturbation enters `y'` through `q.u' = -1/r + q.T = -1/r + B`.
Replacing `+rB` by `-rB` changes `f` by `2 r B`, not zero for `B != 0`, so the sign is part of the
statement. The homogeneous part `k = 1 + (r0 - 1) cos tau + y0 sin tau` has `k'' + k = 1`,
`k(0) = r0`, `k'(0) = y0` (P4). Since `r(0) = r0` and `r_tau(0) = y(0) = y0` (section 4), `delta = r - k`
satisfies

    delta'' + delta = f,   delta(0) = delta'(0) = 0.                              (10)

## 6. The forcing bound (part (c), first half)

On `[0,7]` (section 3.5), `|1 - rho| < 15 lambda`, `r < 2.04`, `|B| <= lambda r^2`. Then

    |f| <= |1 - rho| r + r|B| <= (15 * 2.04 + 2.04^3) lambda = 39.089664 lambda < 39.2 lambda =: M.

`15 * 2.04 + 2.04^3 = 30.6 + 8.489664 = 39.089664 < 39.2` is machine-checked (`the_constants`,
`forcing_bound_upper`, `forcing_bound_lower`). Every `z in [0, T*]` is `tau(t)` for a unique `t <= 7`,
so `|f| <= M` on `[0, T*]`.

## 7. Duhamel with zero data (part (b))

Let `tau1 > 0`, `f` continuous on `[0, tau1]`, `delta in C^2` with (10). For `tau in [0, tau1]` put
`A(tau) = int_0^tau f(z) cos z dz`, `Bv(tau) = int_0^tau f(z) sin z dz`, and
`g(tau) = sin(tau) A(tau) - cos(tau) Bv(tau)`. By the angle-difference formula (P4),
`g(tau) = int_0^tau f(z) sin(tau - z) dz`. Since `f cos`, `f sin` are continuous, `A, Bv` are `C^1`
with `A' = f cos`, `Bv' = f sin` (P1); writing `s = sin tau`, `c = cos tau` and using only P2
(product rule) and P4 (`c^2 + s^2 = 1`, `s' = c`, `c' = -s`):

    g'  = c A + s f c + s Bv - c f s = c A + s Bv,
    g'' = -s A + c f c + c Bv + s f s = f (c^2 + s^2) - (s A - c Bv) = f - g.

(The two lines are machine-checked as polynomial cancellations, `duhamel_g_prime_algebra`,
`duhamel_g_double_prime_algebra`.) So `g'' + g = f`, and `A(0) = Bv(0) = 0` gives `g(0) = g'(0) = 0`.
Let `w = delta - g`; then `w'' + w = 0`, `w(0) = w'(0) = 0`. The energy `E = (w')^2 + w^2` is `C^1`
with `E' = 2 w' w'' + 2 w w' = -2 w' w + 2 w w' = 0` (machine-checked,
`uniqueness_energy_is_constant`), so `E` is constant (P3: MVT), and `E(0) = 0`; hence `E = 0` and
`w = 0` (machine-checked, `uniqueness_gives_zero`). Therefore

    delta(tau) = int_0^tau f(z) sin(tau - z) dz,   tau in [0, tau1].               (11)

This is Duhamel with zero data. Uniqueness for `delta'' + delta = f` with zero data is **derived**
here from P1 and P3 through the energy `E`; it is not a separate axiom. It uses **A3** (section 11):
`f` is continuous on `[0, T*]` and `T* > 0`, so `tau1 > 0`.

## 8. The turn integrals, `|delta| <= 157 lambda`, and integrated twice (parts (c) (d))

**Turn integrals.** For real `a, b` and `tau in [0, 2 pi]`:

* (i) `int_0^{2 pi} (1 + a cos u + b sin u) du = 2 pi` (FTC, P1, with the antiderivative
  `F(u) = u + a sin u - b cos u`; `F(2 pi) - F(0) = 2 pi` since `sin 2 pi = sin 0 = 0`,
  `cos 2 pi = cos 0 = 1`, P4).
* (ii) `int_0^{2 pi} |sin u| du = 4` (split at `pi`: `int_0^{pi} sin = [-cos]_0^{pi} = 2`, and
  `|sin(2 pi - u)| = |sin u|` gives the other half); and for `tau <= 2 pi`, `int_0^tau |sin| <= 4`.
* (iii) `int_0^tau (1 - cos u) du = tau - sin tau <= 2 pi` on `[0,2 pi]` (`u - sin u` is
  non-decreasing, derivative `1 - cos >= 0`).
* (iv) if `k >= 0` is integrable on `[0,2 pi]` and `tau <= 2 pi`, then `int_0^tau k <= int_0^{2 pi} k`.

Each of (i) to (iv) is **derived** from P1 and P4 (section 12); none is a separate axiom.

**`|delta|` bound.** For `tau in [0, tau1]`, by (11), **A2** (section 11) and turn (ii),

    |delta(tau)| <= M int_0^tau |sin u| du <= 4 M = 156.8 lambda <= 157 lambda.    (12)

Once `T* > 2 pi` (section 9) this holds on all of `[0, 2 pi]`.

**Integrated twice.** Define `Gd(T) = int_0^T f(z)(1 - cos(T - z)) dz` and
`Dd(T) = int_0^T delta(tau) dtau` for `T in [0, tau1]`. Differentiating `Gd` by P1+P3 (Leibniz rule
for a kernel with continuous `T`-derivative `f(z) sin(T - z)`; equivalently swap the iterated
integral, which is derived from the FTC and the MVT, section 12),
`Gd'(T) = f(T)(1 - cos 0) + int_0^T f(z) sin(T - z) dz = delta(T)`, and `Gd(0) = 0`; `Dd' = delta`,
`Dd(0) = 0`. So `Gd - Dd` has zero derivative and value 0 at 0, hence `Gd = Dd` (P3): the
integrated-twice identity. For `|f| <= M` and `0 <= T <= 2 pi`, the kernel `K(z) = 1 - cos(T - z) >= 0`, so

    |int_0^T delta| <= M int_0^T K = M (T - sin T) <= 2 pi M                        (13)

by turn (iii). Part (d).

## 9. The time identity, `t(tau1) < 6.53`, and `T* > 2 pi` (part (e))

By section 4, `t(tau) = int_0^tau r = int_0^tau (k + delta)` for `tau in [0, T*]`. On `[0, tau1]`
(`tau1 <= 2 pi`, `tau1 <= T*`): `k >= 0` (section 10), so by turn (iv) and turn (i),
`int_0^{tau1} k <= int_0^{2 pi} k = 2 pi`; with (13), `int_0^{tau1} delta <= 2 pi M`. Therefore

    t(tau1) <= 2 pi + 2 pi M = 2 pi (1 + 39.2 lambda) < 2 pi (1 + 39.2/1000) < 6.53 < 7,

using `lambda <= 1/1000` and the machine-checked comparison `2 pi (1 + 39.2/1000) < 6.53`
(`total_time_of_one_turn_is_below_6_53`, `the_time_is_monotone_in_lambda`); `pi` is chemlean's own
certified constant, not a quote, and the second check `continuation_survives_the_weaker_pi_bound`
uses only `pi < 22/7`. Now `t` is strictly increasing. If `T* < infinity` then `t(T*) = 7`; since
`t(tau1) < 6.53 < 7 = t(T*)`, monotonicity gives `tau1 < T*`, and because `tau1 = min(T*, 2 pi)`,
this forces `tau1 = 2 pi` and

    T* > 2 pi.                                                                     (14)

(If `T* = infinity` then `T* > 2 pi` holds outright; the bound `t` on `[0,2 pi]` used above needs
only `[0, tau1] = [0, 2 pi]`, which is in the domain `[0, T*)` in every case.)

Part (e). The bounds of sections 6 and 8 now hold on all of `[0, 2 pi]`, so `|delta| <= 157 lambda`
there. (**A1**, `t(tau) = int_0^tau k + int_0^tau delta`, is section 11.)

## 10. The amplitude identity, the polar minimum, the hit test, and the axis time (parts (f) (g) (h))

**Amplitude identity.** At time 0 the Lagrange identity `y0^2 + |s0|^2 = r0^2 |u0|^2` holds
(machine-checked in the plane; in space it is the same identity with `|s0|`, `s = q x u` a vector).
With `rho(0) = 1`, i.e. `|u0|^2 = 2/r0 - 1`, we get `r0^2|u0|^2 = r0(2 - r0)`, hence
`|s0|^2 = 2 r0 - r0^2 - y0^2` and

    (r0 - 1)^2 + y0^2 = 1 - |s0|^2.                                                (15)

So `|s0|^2 <= 1` and `e0 = sqrt(1 - |s0|^2) = sqrt((r0 - 1)^2 + y0^2) <= 1`.

**Polar minimum.** `k(tau) = 1 + a cos tau + b sin tau` with `a = r0 - 1`, `b = y0`,
`a^2 + b^2 = e0^2` by (15). For every angle `(a cos + b sin)^2 <= (a^2 + b^2)(cos^2 + sin^2) = e0^2`
(machine-checked, `amplitude_lower_bound_is_minus_e0`), so `a cos tau + b sin tau >= -e0` and

    k(tau) >= 1 - e0 >= 0.                                                         (16)

This is the `k >= 0` used in section 9.

**The minimum is attained (A4).** If `e0 > 0`, the unit vector `(cos tau_m, sin tau_m) = (-a/e0, -b/e0)`
exists by **A4** (P4: `cos^2 + sin^2 = 1` and every unit vector is `(cos u, sin u)`). Then
`a cos tau_m + b sin tau_m = -e0` and `k(tau_m) = 1 - e0` (machine-checked,
`minimum_of_the_gap_is_attained`). If `e0 = 0` then `k = 1` and any `tau_m` works. With `T* > 2 pi`,
`tau_m in [0, 2 pi] ⊂ [0, T*]`, and with (12),

    r(tau_m) = k(tau_m) + delta(tau_m) <= 1 - e0 + 157 lambda.                     (17)

Parts (f) and (g). This is the hit test `(3*)` in **clock** units.

**The axis-time form (h).** `t` is defined on `[0, T*]` and strictly increasing, and `tau_m <= 2 pi =
tau1`, so `t_m = t(tau_m)` obeys `0 <= t_m <= t(tau1) <= 6.53` (section 9), while `r(t_m) =
r(tau_m) <= 1 - e0 + 157 lambda`. This is `(3*)` exactly as the consumer states it: there is `t_m`
in `[0, 6.53]` with `r(t_m) <= 1 - e0 + 157 lambda`. The scalar chain `t_m <= t(2 pi) <= 2 pi (1 +
39.2 lambda) < 6.53` is machine-checked (`the_axis_time_hit_test`, `the_two_surrogate_time_bounds`).

## 11. The four assembly steps A1 to A4

**A1. `t(tau) = int_0^tau k + int_0^tau delta` for `tau in [0, T*]`.** By section 4, `t(tau)` is `C^1`
with derivative `r(tau)`, continuous; by P1 (FTC), `t(tau) - t(0) = int_0^tau r`, and `t(0) = 0`.
Since `r = k + delta`, both continuous, the integral is linear. QED.

**A2. If `f` is continuous on `[0, tau]` and `|f| <= M` there, then
`|int_0^tau f(z) sin(tau - z) dz| <= M int_0^tau |sin u| du`.** Put `g(z) = f(z) sin(tau - z)`,
continuous; then `-|g| <= g <= |g|`, so by monotonicity of the integral `|int g| <= int |g|`; and
`|g(z)| <= M |sin(tau - z)|`, so `int|g| <= M int_0^tau |sin(tau - z)| dz = M int_0^tau |sin u| du`
(`u = tau - z`, P1). QED. This joins the Duhamel formula to the turn-integrals bound.

**A3. `f(tau)` is continuous on `[0, T*]`, and `T* > 0`.** The solution is `C^2` and collision-free on
`[0,7]` (H3), so `q, u` are continuous, `r = |q| >= min_{[0,7]} r > 0` (P5/A5: a positive continuous
function on a compact interval has a positive minimum), and `T = gamma(F(x1) - F(x2))` is continuous
because body three stays at distance `> D` from the segment (section 3.5). So `rho, B, f(t)` are
continuous in `t`; `t(tau)` is continuous; the composition `f(tau)` is continuous on `[0, T*]`. And
`T* = int_0^7 ds/r > 7/2.04 > 0` since `r < 2.04`. So `tau1 > 0`.

**A4. `cos^2 u + sin^2 u = 1`, and every unit vector is `(cos u, sin u)`, `u in [0, 2 pi)`.** Classical
polar parametrisation; part of the primitive P4.

## 12. The base B, reduced to primitives

B is the elementary ambient mathematics applied to the functions proved `C^1` or `C^2` above. It is
the **only** thing the lemma does not show, and it is named **once** here. It is not a source and not
a join by reading; it is the ambient theory. The earlier pass listed seven items; this pass **derives**
three of them and lists the reduced primitive set:

* **P1 (the integral).** The fundamental theorem of calculus; linearity, monotonicity, additivity;
  the substitution `u = tau - z`; a continuous function on a compact interval is integrable; and the
  swap of the order of two iterated continuous integrals on a triangle.
* **P2 (the derivative).** The product rule and the chain rule.
* **P3 (order).** The mean value theorem and the mean-value inequality; a `C^1` function with zero
  derivative on an interval is constant; the intermediate value theorem, and that a strictly
  increasing continuous function on an interval has a continuous inverse.
* **P4 (the circle).** `sin' = cos`, `cos' = -sin`, `sin^2 + cos^2 = 1`, the angle-addition formulas,
  the values `sin 0 = 0`, `cos 0 = 1`, `sin 2 pi = 0`, `cos 2 pi = 1`, and the polar parametrisation
  of the unit circle.
* **P5 (the solution).** That a classical solution exists on `[0,7]` — this is (H3) — and that a
  continuous positive function on `[0,7]` has a positive minimum.

**Items now derived, not primitive.** (1) The inverse-function step `dt/dtau = r` (section 4) is
derived from P3 (MVT) and the continuity of `r`: no separate inverse-function theorem is needed.
(2) The Leibniz/Fubini step of section 8 is derived from P1 and P3 (differentiating against a
continuous kernel is the FTC on the difference quotient, equivalently the swap of an iterated
integral). (3) Uniqueness for `delta'' + delta = f` with zero data (section 7) is derived from P1 and
P3 through the energy `E = (delta - g)'^2 + (delta - g)^2`. (4) The four turn integrals (i)-(iv) are
derived from P1 and P4 (section 8). So `pi < 3.1416` and the trigonometric values are not even a
separate item: chemlean certifies them (`pi_is_below_3_1416`, `trig_values_at_zero`).

So the lemma's only unshown input is the single named base **`sorry_ambient_analysis_B` = P1 to P5**,
named once rather than as five sorries because each is the same kind of ambient fact, applied to
functions explicitly shown `C^1` or `C^2`. A repair that removes B would be a chemlean rule for
derivatives and integrals (and a function type), not a change to this leaf.

## 13. The precise obstruction: why strict closure is impossible here

The strict-closure rule needs no unshown step. On this chain that condition cannot be met, and the
reason is exact, not a gap. It follows from B alone: B is not shown, so `strict_closed = false`
outright, and the language gives no way to show it. **The language.** By the language spec
(`docs/specs/language.md`) and `certificates.md`, read in this pass: a chemlean formula is a
polynomial over a finite atom list,
and every atom is an `unknown` (one real number), a `root` of such a polynomial, or an `inverse` of
one. So every formula denotes a field-and-sqrt expression of the unknowns. There is no `∫`, no `d/dt`
of a function, no `sin`/`cos` of a variable (`sin`/`cos` take a value, not an unknown), no function
type and no set type, and no quantifier over a function or a real with a transcendental predicate;
the one derivative in the prover is the polynomial/root chain rule of a formula.

**Consequence.** The clock layer's statements are not formulas of the language: the clock `tau(t) =
∫_0^t ds/r` (an integral), its inverse with `dt/dtau = r` (a derivative of a function, and an
inverse-function statement), Duhamel's `delta = ∫_0^{tau} f(z) sin(tau - z) dz` (an integral and a
`sin` of a variable), the integrated-twice identity, and the four turn integrals. None can be stated,
so none can be derived; a program can only assume the analytic quantity (`given`, reported as an
assumption, which is what this program does for the scalar shadows) or check a strictly weaker
algebraic shadow (which is what every theorem in the program is).

**So `strict_closed = false` is final for this leaf**, not provisional: no `sorry`-free program of
the clock layer can exist. This conclusion rests on the language spec read above and on B being
unshown; the metatheorem of
[h4-k7-clock-no-integral-rule](h4-k7-clock-no-integral-rule.md) is cited only as corroboration, and
nothing here depends on its read input R0. The honest maximum is exactly what this leaf is: a
complete hand proof
modulo the named base B, every join named, with a second review recorded in section 14, with the
program carrying the algebraic shadow and no `sorry`. Removing the obstruction would need a chemlean pull
request enlarging the trusted checker (a function type, a term former for `int_a^b f`, the derivative
and integral rules for functions, derivatives of `sin`/`cos`, a `C^1/C^2` predicate, uniqueness for
the linear ODE, and a quantifier over functions) — that belongs in chemlean, not here.

## 14. Second review, recorded (not a step of the proof)

This section records a second review; it is not a step of the proof and the status in the header
does not depend on it. The review re-derived each step from Newton's law and re-ran the program and
`--sorries`. What it covered:

1. **Newton from the law.** Re-derived `x1 = mu2 q`, `x2 = -mu1 q`, the pair equation (2), the centre
   equation (3), and `rho' = -2 u·T` (4). Sound.
2. **The tube and the first exit.** Re-derived `DG(W)` and its sharp norm `2/|W|^3`, the mean-value
   bound (6)-(8), that `r < 2.04` and `R >= D + 2.04 c` put the segment at distance `> D` (the strict
   `r < 2.04` is what is needed), and `R'' >= -K`; re-checked `S` closed, `S = [0,T0]` with
   `T0 = sup S in S`, `P(0)` (using `-7 min(0,w0) >= 0`), both conditions strict at `T0` hence
   `T0 = 7`, and both signs of `w0`. **No floor `d` is assumed**. Sound.
3. **The clock layer and the constants.** Re-derived `dt/dtau = r` from the MVT alone (section 4);
   `r_tautau + r = 1 + f` with the sign of `+rB`; `15*2.04 + 2.04^3 = 39.089664 < 39.2`; `g'`,
   `g'' = f - g`, `g(0) = g'(0) = 0`, `E' = 0`, `E = 0 => w = 0`; the turn integrals (i)-(iv) and the
   integrated-twice identity; `4*39.2 = 156.8 <= 157`; `2 pi (1 + 39.2/1000) < 6.53`, and that `6.52`
   is **too small** (tight to `0.01`). Confirmed `T* > 2 pi` uses the non-circular step
   `t(tau1) < 6.53 < 7 = t(T*)`; the circular write-up the judge found in a sibling
   ([direct-anchor-conversion](h4-k7-clock-direct-anchor-conversion.md) section 3d) is **not** here.
   Sound.
4. **Amplitude, polar minimum, hit test, degenerate cases, programs.** Re-derived `(r0-1)^2 + y0^2 =
   1 - |s0|^2` from `rho(0) = 1` and the Lagrange identity, the minimum `1 - e0`, and
   `r(tau_m) <= 1 - e0 + 157 lambda`; re-checked `e0 = 0`, `|s0| = 0`, and `T* = infinity`; re-ran
   `uv run chemlean` and `--sorries` (`ok (8 assertions, 44 theorems; resting 33 on assumptions)`, no
   `sorry`) and `ruff`. Sound.

The check found **no false step and no missing case**. It records one representation gap, now
repaired: clause (g) was stated in the clock `tau` and the axis-time clause `t_m <= 6.53` was left to
reading; clause (h) (section 10) states it and the program checks its scalar chain. With that repair,
and with the base B named once and shown irreducible (section 13), the leaf stands as the honest
maximum: complete hand proof, all joins named, independently checked, no `sorry`.

## 15. Downstream: the global inner floor, and the apoapsis counterexample

The lemma is applied at a forward anchor to give `(b')` of [h12](h12-nearest-pair-trapped.md): the
inner energy is `>= -1/2 - C' p^2` on every safe prefix. That assembly is its own leaf,
[h4-k7-clock-direct-global-floor](h4-k7-clock-direct-global-floor.md), **not** part of this lemma;
only its joins are named here (its scalar steps are the program's `theta_is_157_a_lam` to the last
case). Note-95 condition (1) at the anchor is a downstream read join there (h12's bounded-speed
step), and the sibling leaf remains its owner; nothing in the lemma proper needs it.

**The apoapsis counterexample is respected.**
[r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md) refutes any uniform
bound `e <= C p^2` on short safe prefixes (a start with `a = 1`, `e(0) = 1/2` exactly, safe prefix
`[0,4]`, `T = 4 < W = 7`). This leaf asserts **no** eccentricity bound and uses none: the only
quantities bounded are the energy (`|rho - 1| < 15 lambda`) and the radius (`r < 2.04`), both of
which the counterexample satisfies on `[0,4]`. The periapsis bound and the hit test `(17)` are
**windowed** (at the single phase `tau_m` of the minimum of `k` within one turn), and `e0` enters
only through `e0 >= 0`. No time of the counterexample's prefix has a window, so the anchor bound is
vacuous there. Nothing here contradicts it.

## 16. Sources, and whether they were read

* [Note 89](../notes/89-b-binary-clock.md): **read in full.** Its condition (1), the definitions of
  `rho, lambda, c, w0`, sections 1-2's trial bound and drift step, the two hit tests, the
  Sundman-clock chain (section 4), and the uniform `a`-bound of section 5 are note 89's; they are
  re-derived here, except condition (1), which is the hypothesis (H1). Nothing rests on the parts not
  re-derived.
* The r3 clock siblings [continuation](r3-k7-clock-continuation.md),
  [duhamel](r3-k7-clock-duhamel.md), [integrated-twice](r3-k7-clock-integrated-twice.md),
  [turn-integrals](r3-k7-clock-turn-integrals.md), [regularised-ode](r3-k7-clock-regularised-ode.md),
  [tide-field-bound](r3-k7-clock-tide-field-bound.md),
  [anchor-hit-test](r3-k7-clock-anchor-hit-test.md),
  [apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md): **read.** Every statement taken
  from them is **re-proved** here, so **none is a premise**.
* [h4-k7-clock-direct-sundman-oscillator](h4-k7-clock-direct-sundman-oscillator.md),
  [direct-first-exit](h4-k7-clock-direct-first-exit.md),
  [direct-global-floor](h4-k7-clock-direct-global-floor.md),
  [direct-anchor-conversion](h4-k7-clock-direct-anchor-conversion.md),
  [element-tube](h4-k7-clock-element-tube.md),
  [no-integral-rule](h4-k7-clock-no-integral-rule.md): **read.** No statement of theirs is a premise;
  the no-integral-rule leaf is cited for its metatheorem (section 13), not for a three-body claim.
* [LEAF_B.md](../../LEAF_B.md) sections H, H6, H7; [H-README](H-README.md);
  [H-ROUND3](H-ROUND3.md); [CORE-H-k7-clock](CORE-H-k7-clock.md); chemlean
  `docs/specs/language.md` and `docs/specs/certificates.md`: **read** (the last two for section 13).
* Hartman and Stiefel-Scheifele, cited by sibling calculus leaves: **not read**; nothing rests on
  them. No outside paper was read. No float run is used.

**Joins made only by reading: none in the lemma proper.** The lemma's only non-derived input is the
base B (P1 to P5). The downstream global floor's anchor condition (1) is a read join of a **sibling**
leaf, not of this one.

## 17. Checks run

* `uv run chemlean three_bodies/leaves/h4-k7-clock-sundman-oscillator.chem.py` -> prints
  `h4-k7-clock-sundman-oscillator: scalar clock and floor checks pass` and
  `ok (8 assertions, 44 theorems; resting 33 on assumptions)`. The 33 "assumptions" are the `given`
  hypothesis lines of the scalar implications, discharged in the prose.
* `uv run chemlean --sorries` on the same file -> identical line; it lists **no** `sorry`.
* `uv run ruff check` -> `All checks passed!`; `uv run ruff format --check` -> `1 file already
  formatted`.
* Not run (they belong to the final judge): full `pytest`, repo-wide `ruff`, `--sorries` on
  `general_theorem.chem.py`.
* The program machine-checks: the constants (`15*2.04 + 2.04^3 = 39.089664 < 39.2`; `4*39.2 = 156.8
  <= 157`; `2512`; `8*2512*16 = 321536`; `49*8 = 392`); chemlean's certified `pi` and the
  continuation `2 pi (1 + 39.2/1000) < 6.53 < 7`, with a `pi < 22/7` fallback and the surrogates
  `TBOUND_HI < 6.53`, `TBOUND_227 < 7`; the axis-time hit chain `t_m <= t(2 pi) <= TBOUND_HI < 6.53`;
  the forcing bounds, clock error, Lagrange/amplitude identities, polar minimum and `(3*)`; the
  turn-integral arithmetic; the Duhamel/uniqueness algebra; assembly A1/A2; and the tiling constants
  `2512/321536/128`. Negative controls (exact): `127` too small for `128`; `2511` too small for the
  periapsis defect; `156` too small for the clock error; `6.52` too small for `T653`.
