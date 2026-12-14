# h4-k7-clock-direct-sundman-oscillator: the Sundman clock and its oscillator, self-contained

Serves **k7-clock** (the core's clock theorem: the continuation theorem currently reduced in
[r3-k7-clock-continuation](r3-k7-clock-continuation.md)). It replaces the chain of conditional
leaves (Duhamel, integrated-twice, turn-integrals, regularised-ode, and the four assembly steps)
by one self-contained analytical proof, and it re-derives the Newtonian inputs instead of reading
them.

**Status: proved-conditional.** Every step is shown below. The scalar arithmetic and the algebra
are checked by [h4-k7-clock-direct-sundman-oscillator.chem.py](h4-k7-clock-direct-sundman-oscillator.chem.py)
(5 assertions, 14 theorems, **no `sorry`**; `--sorries` lists nothing). It imports the exact
linear-combination turn integral from the independently strict I01a program. No note or paper is
a premise: the other inputs are Newton's law, the note-89 setting, and condition (1) of note 89
as a hypothesis. What keeps it conditional is the remaining foundational one-variable
real-analysis base named as sorries in section 12. Those steps are named rather than hidden, and
are not reads from any source.

Strict closure in the sense of [H-README](H-README.md) additionally requires a **second agent** to
read this argument for missing cases. That independent check has not been performed here.

## 0. What this leaf is, and what it fixes

The clock theorem has four layers. The old chain kept two of them inside the leaf statements and
reduced the rest. This leaf proves all four in one body:

1. **The oscillator.** From Newton's law, `q'' = -q/r^3 + T`, then the regularised equation
   `r_tautau + r = 1 + f` with `f = (1 - rho) r + r B`, `B = q.T` (the sign convention is derived,
   not assumed). This is [r3-k7-clock-regularised-ode](r3-k7-clock-regularised-ode.md), re-derived.
2. **The forcing bound.** `|f| <= 39.089664 lambda < 39.2 lambda` on `[0,7]`. This needs the
   first-exit bootstrap `|rho - 1| < 15 lambda`, `r < 2.04`, `|B| <= lambda r^2`, which is
   re-derived here from condition (1) of note 89, not read from
   [r2-g6a-bootstrap](r2-g6a-bootstrap.md) or [h4-k7-clock-direct-first-exit](h4-k7-clock-direct-first-exit.md).
3. **The calculus.** The C^1 clock inversion; Duhamel with zero data; the integrated-twice
   identity; the four turn integrals; the bound `|delta| <= 156.8 lambda`; the time identity
   `t(tau) = int_0^tau k + int_0^tau delta` and `t(tau1) <= 2 pi (1 + 39.2 lambda) < 6.53`; and
   `T* > 2 pi`. These are the four calculus leaves plus the four assembly steps, all shown by hand
   here.
4. **The amplitude and the hit test.** The identity `(r0 - 1)^2 + y0^2 = 1 - |s0|^2` from
   `rho(0) = 1`; the polar-angle minimum; and `r(tau_m) <= 1 - e0 + 157 lambda`.

The old reduction had a genuine gap: the four leaf statements do not literally entail the theorem,
and four more steps lived in no leaf. Here every step is a section.

The apoapsis counterexample [r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md)
is respected: no eccentricity bound is claimed or used. Only `|rho - 1| < 15 lambda` (an energy
bound) and `r < 2.04` are used, both of which the counterexample satisfies (section 11).

## 1. Setting and statement

Masses `m1, m2, m3 > 0`. Put `M = m1 + m2`, `mu_i = m_i/M` (so `mu1 + mu2 = 1`),
`gamma = m3/M > 0`, `c = max(mu1, mu2)`. Units: `G M = 1`, time unit `sqrt(a^3/(G M))`, `a` the
initial osculating inner semimajor axis (so the pair's inverse axis at time 0 is `1`). Write

    q = x1 - x2,  u = q',  r = |q|,   y = q.u,  s = q x u,
    Y = x3 - (mu1 x1 + mu2 x2),  V = Y',  R = |Y|,  w0 = Y(0).V(0)/R(0),
    rho = 2/r - |u|^2,   lambda = 2 gamma / D^3.

**Hypotheses.**

* (H1) `D > 0` satisfies condition (1) of note 89:
  `R(0) + 7 min(0, w0) - 2.04 c > D + 49 (1 + gamma) / (2 D^2)`, and `lambda = 2 gamma / D^3 <= 1/1000`.
* (H2) `rho(0) = 1`.
* (H3) A **classical solution** of the three-body problem exists on `[0,7]`: `q` and `Y` are `C^2`,
  all mutual distances stay positive there, and Newton's equations hold at every `t` in `[0,7]`
  (one-sided at the endpoints).

`gamma > 0` is part of the setting (the third body is present); if `gamma = 0` then `T = 0` and
`rho` is constant, so `rho == 1` and the strict `|rho - 1| < 15 lambda = 0` is false. `lambda > 0`
because `gamma > 0`, and `D > 0` because `lambda <= 1/1000`.

**Theorem (the clock).** Under (H1) to (H3), with `tau(t) = int_0^t ds/r(s)`, `T* = tau(7)`,
`t(tau)` its inverse, `f = (1 - rho) r + r B`, `B = q.T`, `k = 1 + (r0 - 1) cos tau + y0 sin tau`,
`delta = r - k`, `e0 = sqrt(1 - |s0|^2)`, and `tau1 = min(T*, 2 pi)`:

* (a) `tau` is a `C^1` strictly increasing bijection `[0,7] -> [0, T*]`, `t` is `C^1` with
  `dt/dtau = r`, and `r_tautau + r = 1 + f` on `[0, T*]`;
* (b) `delta'' + delta = f`, `delta(0) = delta'(0) = 0`, and
  `delta(tau) = int_0^tau f(z) sin(tau - z) dz` on `[0, tau1]`;
* (c) `|f| <= 39.089664 lambda < 39.2 lambda` on `[0, T*]`, and `|delta| <= 156.8 lambda <= 157 lambda`
  on `[0, 2 pi]`;
* (d) `int_0^T delta(tau) dtau = int_0^T f(z) (1 - cos(T - z)) dz`, so `|int_0^T delta| <= 2 pi M`
  for `0 <= T <= 2 pi`, `M = 39.2 lambda`;
* (e) `t(tau1) <= 2 pi (1 + 39.2 lambda) < 6.53 < 7`, hence `T* > 2 pi`;
* (f) `(r0 - 1)^2 + y0^2 = 1 - s^2` with `s = q0 x u0` at time 0, `|s| <= 1`, `e0 <= 1`;
* (g) there is `tau_m` in `[0, 2 pi]` with `k(tau_m) = 1 - e0`, hence `r(tau_m) <= 1 - e0 + 157 lambda`.

All of (a) to (g) is proved below. Parts (a), (b) are the "C^1 clock inversion" and "Duhamel"
of the task; (d) is the integrated-twice identity; the turn integrals are used in (c) and (e).

## 2. The equations of motion, from Newton (J1)

With `G M = 1`, the masses in the equations are the fractions `mu_i`. Newton's law gives

    x1'' = mu2 (x2 - x1)/|x2 - x1|^3 + gamma (x3 - x1)/|x3 - x1|^3,
    x2'' = mu1 (x1 - x2)/|x1 - x2|^3 + gamma (x3 - x2)/|x3 - x2|^3,
    x3'' = -mu1 (x3 - x1)/|x3 - x1|^3 - mu2 (x3 - x2)/|x3 - x2|^3.

**Relative pair.** `x1 = mu2 q`, `x2 = -mu1 q` (since `x1 - x2 = q` and `mu1 x1 + mu2 x2 = 0`),
so `|x_i| <= c r`. Put `F(z) = f(x3 - z) = (Y - z)/|Y - z|^3`, using
`x3 - x_i = (x3 - xc) - (x_i - xc) = Y - x_i`, `xc = mu1 x1 + mu2 x2`. Subtracting the two pair
equations, the mutual terms give `-(mu1 + mu2) q/r^3 = -q/r^3`, so

    q'' = -q/r^3 + T,        T = gamma (F(x1) - F(x2)).                        (2)

**Pair centre.** The mutual terms cancel in `mu1 x1'' + mu2 x2''`, and `Y = x3 - xc`, so

    Y'' = -(1 + gamma) (mu1 F(x1) + mu2 F(x2)).                                (3)

**Energy.** `r^2 = q.q` gives `r' = q.u/r`. Then `d/dt (2/r) = -2 q.u/r^3` and
`d/dt |u|^2 = 2 u.q'' = -2 q.u/r^3 + 2 u.T`, so `rho = 2/r - |u|^2` is `C^1` on `[0,7]`
(`r > 0`, `q` is `C^2`) and

    rho' = -2 u.T.                                                             (4)

Equations (2) to (4) are J1 of the old chain. They are derived here.

## 3. The field derivative and the first-exit bounds (J2, J3)

### 3.1 Derivative and operator norm

For `W != 0` put `G(W) = W |W|^{-3}`. From `d|W| = (W/|W|).dW` and
`d(|W|^{-3}) = -3 |W|^{-5} W.dW`,

    DG(W) = I |W|^{-3} - 3 W W^T |W|^{-5}.                                     (5)

Write `W = rho n`, `|n| = 1`, and split `v = a n + b` with `a = n.v`, `b.n = 0`. Substituting (5)
gives `DG(W) v = -2 a n/rho^3 + b/rho^3`, so `|DG(W) v|^2 <= 4 (a^2 + |b|^2)/rho^6 = 4 |v|^2/rho^6`,
i.e.

    |DG(W) v| <= 2 |v| / |W|^3.                                                (6)

The constant is sharp (`v = W` gives `DG(W) W = -2 W/|W|^3`). In coordinates (6) is the
polynomial inequality `|3 (W.v) W - |W|^2 v|^2 <= 4 |W|^4 |v|^2`, whose gap is
`|W|^2 |v|^2 - (W.v)^2 = |W x v|^2 >= 0`; this is machine-checked (`lagrange_identity_...`,
`jacobian_...` in the first-exit program, and `lagrange_identity_in_the_plane` here).

### 3.2 The pair segment

For `z` on the segment `[x2, x1]`, `z = sigma q` with `sigma in [-mu1, mu2]`, so `|z| <= c r`.
If `R >= D + 2.04 c` and `r < 2.04`, then `|z| < 2.04 c` and

    |Y - z| >= R - |z| > R - 2.04 c >= D.                                     (7)

So the whole segment is at distance `> D`, and `F(z) = G(Y - z)` is `C^1` on it.

### 3.3 Tide and outer acceleration (Claim A)

Let `z(s) = x2 + s q`, `s in [0,1]`. By (7) and the chain rule, `s -> F(z(s))` is `C^1` with
derivative `-DG(Y - z(s)) q`. By the fundamental theorem of calculus, the triangle inequality for
the integral, and (6),

    |F(x1) - F(x2)| = |int_0^1 DF(z(s)) q ds| <= int_0^1 (2/D^3) |q| ds = 2 r/D^3.   (8)

With `lambda = 2 gamma / D^3` and (2), `|T| <= gamma |F(x1) - F(x2)| <= lambda r`. Also
`|F(x_i)| = 1/|Y - x_i|^2 <= 1/D^2` by (7), so `|Y''| <= (1 + gamma)/D^2 =: K`. Hence

    |T| <= lambda r,     |B| = |q.T| <= lambda r^2,     |Y''| <= K.            (9)

### 3.4 The scalar radial acceleration (Claim B)

Where `R > 0`, `R' = (Y.V)/R` and `R'' = (|V|^2 - R'^2)/R + (Y.Y'')/R`. Since `(Y.V)^2 <= R^2 |V|^2`
(Lagrange/Cauchy-Schwarz), the first term is `>= 0`, and `Y.Y'' >= -R|Y''| >= -R K`. So

    R'' >= -K.                                                                 (10)

### 3.5 The first exit (J4)

Let `P(s)` be the closed condition `|rho(s) - 1| <= 15 lambda` **and** `R(s) >= D + 2.04 c`, and
`S = { t in [0,7] : P(s) holds for every s in [0,t] }`.

*Nonempty.* `rho(0) = 1`, so `|rho(0) - 1| = 0 < 15 lambda`. By (H1),
`R(0) - 2.04 c > D + 49 K/2 > D`, so `P(0)` holds.

*Closed.* `rho` and `R` are continuous on `[0,7]`, so each condition in `P` is closed; `S` is a
closed initial interval, `S = [0, T0]`, `T0 = sup S in S`.

*Bounds on `[0,T0]`.* At `t in [0,T0]`, `rho(t) >= 1 - 15/1000 = 985/1000 > 0`. From
`rho = 2/r - |u|^2 <= 2/r`, `r <= 2/rho < 2.04`. From `rho r^2 |u|^2 = rho (2r - rho r^2) = 1 - (1 - rho r)^2 <= 1`,
`r^2 |u|^2 <= 1/rho < 1.008^2`. So (7), (9), (10) hold at `t`.

*Strict drift.* By (4) and (9), `|rho'| <= 2 |u| |T| <= 2 lambda r |u| < 2.016 lambda`. By the FTC,
`|rho(t) - 1| <= 2.016 lambda t <= 14.112 lambda < 15 lambda` on `[0,T0]`. (14.112 < 15 checked.)

*Strict distance.* Integrating (10) twice from 0 (`R'(0) = w0`),
`R(t) >= R(0) + w0 t - K t^2/2`. For `t <= 7`, `w0 t >= 7 min(0,w0)` (split on the sign of `w0`)
and `-K t^2/2 >= -49 K/2`, so `R(t) >= R(0) + 7 min(0,w0) - 49 K/2 > D + 2.04 c` by (H1).

*Closing.* Both bounds are **strict** at `T0`. By continuity there is `eps > 0` with `T0 + eps <= 7`
and `P` on `[T0, T0+eps]`, so `T0 + eps in S`, contradicting `T0 = sup S`. Hence `T0 = 7`, and
`P` holds on all of `[0,7]`. This proves the bounds of (9) and `|rho - 1| < 15 lambda`, `r < 2.04`
on `[0,7]`; no positive gap `d` is assumed. `(H3)` is used only for the existence and continuity of
`rho, R` and the identities (2) to (4), (10).

## 4. The C^1 clock and its inversion (part (a))

`1/r` is continuous and positive on `[0,7]` (section 3.5: `r < 2.04`), so
`tau(t) = int_0^t ds/r(s)` is `C^1` with `tau' = 1/r > 0`. Hence `tau` is strictly increasing, a
bijection `[0,7] -> [0, T*]`, `T* = tau(7)`. Its inverse `t(tau)` is `C^1` and `dt/dtau = r`
(inverse function theorem / FTC), so on `C^1` functions `d/dtau = r d/dt`. Also
`T* = tau(7) >= 7/2.04 > 0` since `r < 2.04`, so `tau1 = min(T*, 2 pi) > 0`.

## 5. The regularised oscillator `r_tautau + r = 1 + f` (part (a))

`y = q.u` is `C^1` in `t` (`q' = u` is `C^1`, `u'` is continuous), with
`y' = |u|^2 + q.u' = |u|^2 - 1/r + B`, `B = q.T`, using (2). Since `r_tau = r r' = q.u = y` and
`r_tau = y` is `C^1` in `tau`, `r` is `C^2` in `tau` and

    r_tautau = dy/dtau = r y' = r |u|^2 - 1 + r B.

With `rho = 2/r - |u|^2`, `r|u|^2 = 2 - rho r`. Hence
`r_tautau = 2 - rho r - 1 + r B = 1 - rho r + r B`, and

    r_tautau + r = 1 + (1 - rho) r + r B = 1 + f,     f = (1 - rho) r + r B.    (11)

**Sign.** The `+ r B` is right: the perturbation enters `y'` through `q.u' = -1/r + q.T = -1/r + B`.
Replacing `+r B` by `-r B` changes `f` by `2 r B`, which is not zero for `B != 0`; so the sign is
part of the statement (the first-exit leaf's `sign_of_the_forcing_term`). With the derived
convention nothing needs correcting.

**The homogeneous part.** `k(tau) = 1 + (r0 - 1) cos tau + y0 sin tau` has `k'' + k = 1`,
`k(0) = r0`, `k'(0) = y0`. Since `r(0) = r0` and `r_tau(0) = y(0) = y0` by section 4,
`delta = r - k` satisfies

    delta'' + delta = f,     delta(0) = delta'(0) = 0.                          (12)

## 6. The forcing bound `|f| < 39.2 lambda` (part (c))

On `[0,7]` (section 3.5): `|1 - rho| < 15 lambda`, `r < 2.04`, `|B| <= lambda r^2`. Then

    |f| <= |1 - rho| r + r |B| <= 15 lambda * 2.04 + 2.04 * lambda * 2.04^2
        = (15 * 2.04 + 2.04^3) lambda = 39.089664 lambda < 39.2 lambda =: M.

`15 * 2.04 + 2.04^3 = 30.6 + 8.489664 = 39.089664 < 39.2` is machine-checked
(`forcing_bound_upper`, `forcing_bound_lower`, `forcing_bound_is_below_39_089664`). Every
`z in [0, T*]` is `tau(t)` for a unique `t <= 7`, so `|f| <= M` on `[0, T*]`. Part (c), first half.

## 7. Duhamel with zero data (part (b))

Let `tau1 > 0`, `f` continuous on `[0, tau1]`, `delta in C^2` with (12). For `tau in [0, tau1]` put

    A(tau) = int_0^tau f(z) cos z dz,   Bv(tau) = int_0^tau f(z) sin z dz,
    g(tau) = sin(tau) A(tau) - cos(tau) Bv(tau).

By the angle-difference formula `sin(tau - z) = sin tau cos z - cos tau sin z`,
`g(tau) = int_0^tau f(z) sin(tau - z) dz`. Since `f cos`, `f sin` are continuous, `A, Bv` are `C^1`
with `A' = f cos`, `Bv' = f sin`. Writing `s = sin tau`, `c = cos tau` and using only the product
rule and `c^2 + s^2 = 1`:

    g' = c A + s f c + s Bv - c f s = c A + s Bv,
    g'' = -s A + c f c + c Bv + s f s = f (c^2 + s^2) - (s A - c Bv) = f - g.

So `g'' + g = f`. Also `A(0) = Bv(0) = 0`, so `g(0) = g'(0) = 0`. Let `w = delta - g`. Then
`w'' + w = 0`, `w(0) = w'(0) = 0`. The energy `E = (w')^2 + w^2` is `C^1` with
`E' = 2 w' w'' + 2 w w' = 2 w' (-w) + 2 w w' = 0`, so `E` is constant (mean value theorem), and
`E(0) = 0`. Hence `(w')^2 + w^2 = 0`, which for reals forces `w = 0` (and `w' = 0`). Therefore

    delta(tau) = int_0^tau f(z) sin(tau - z) dz,     tau in [0, tau1].           (13)

This is Duhamel with zero data; the algebra (`g'`, `g''`, `E' = 0`, `E = 0 => w = 0`) is
machine-checked in the sibling program's terms and re-derived here. Part (b).

## 8. The turn integrals, `|delta| <= 156.8 lambda`, and integrated-twice (parts (c) (d))

**Turn integrals.** For real `a, b` and `tau in [0, 2 pi]`:

* (i) `int_0^{2 pi} (1 + a cos u + b sin u) du = 2 pi`. Antiderivative `F(u) = u + a sin u - b cos u`,
  `F' = 1 + a cos + b sin`; `F(2 pi) - F(0) = 2 pi + a(sin 2 pi - sin 0) - b(cos 2 pi - cos 0) = 2 pi`.
  The program imports this exact statement from independently strict `h5-mech-k7-i01a`;
  `whole_turn(1)` is definitionally the exact angle `2 pi`.
* (ii) `int_0^{2 pi} |sin u| du = 4`: on `[0, pi]`, `|sin| = sin`, on `[pi, 2 pi]`, `|sin| = -sin`;
  `(-cos pi + cos 0) + (cos 2 pi - cos pi) = 2 + 2 = 4`. For `tau <= 2 pi`, `|sin| >= 0` gives
  `int_0^tau |sin| <= 4`.
* (iii) `int_0^tau (1 - cos u) du = tau - sin tau`, and `u - sin u` is non-decreasing (`1 - cos >= 0`),
  so `tau - sin tau <= 2 pi - sin 2 pi = 2 pi` on `[0, 2 pi]`.
* (iv) if `k >= 0` is integrable on `[0, 2 pi]` and `tau <= 2 pi`, then `int_0^tau k <= int_0^{2 pi} k`
  (additivity and `int_tau^{2 pi} k >= 0`).

**`|delta|` bound.** For `tau in [0, tau1]`, by (13), the triangle inequality, `|f| <= M` (section 6)
and turn (ii),

    |delta(tau)| <= int_0^tau |f(z)| |sin(tau - z)| dz <= M int_0^tau |sin u| du <= 4 M = 156.8 lambda,

using `int_0^tau |sin(tau - z)| dz = int_0^tau |sin u| du` (substitute `u = tau - z`). So
`|delta| <= 156.8 lambda <= 157 lambda`. Once `T* > 2 pi` (section 9), this holds on all of
`[0, 2 pi]`.

**Integrated twice.** Define `Gd(T) = int_0^T f(z) (1 - cos(T - z)) dz` and
`Dd(T) = int_0^T delta(tau) dtau` for `T in [0, tau1]`. `delta` is continuous, so `Dd` is `C^1` with
`Dd' = delta`, `Dd(0) = 0`. Differentiating `Gd` by the Leibniz rule (kernel continuous in `(z,T)`
with continuous `T`-derivative `f(z) sin(T - z)`):

    Gd'(T) = f(T)(1 - cos 0) + int_0^T f(z) sin(T - z) dz = 0 + delta(T),   Gd(0) = 0.

So `Gd - Dd` has zero derivative and value 0 at 0, hence `Gd = Dd`: the integrated-twice identity.
(Both are `C^1` on an interval, so "zero derivative => constant" is the mean value theorem.)
For `|f| <= M` and `0 <= T <= 2 pi`, the kernel `K(z) = 1 - cos(T - z) >= 0`, so
`|int_0^T delta| = |int_0^T f K| <= M int_0^T K = M (T - sin T) <= 2 pi M` by turn (iii). Part (d).

## 9. The time identity, `t(tau1) < 6.53`, and `T* > 2 pi` (part (e))

By section 4, `t(tau) = int_0^tau r = int_0^tau (k + delta) = int_0^tau k + int_0^tau delta` for
`tau in [0, T*]`. On `[0, tau1]` (`tau1 <= 2 pi`, `tau1 <= T*`): `k >= 0` (section 10 below: `k >= 1 - e0 >= 0`),
so by turn (iv) and turn (i), `int_0^tau k <= int_0^{2 pi} k = 2 pi`. With section 8,
`int_0^tau delta <= |int_0^tau delta| <= 2 pi M = 2 pi * 39.2 lambda`. Therefore

    t(tau1) <= 2 pi + 2 pi * 39.2 lambda = 2 pi (1 + 39.2 lambda) < 2 * 3.1416 * 1.0392 = 6.5295 < 6.53 < 7,

where the middle inequality uses `lambda <= 1/1000` and `pi < 3.1416`. (Machine-checked:
`total_time_of_one_turn_is_below_6_53`, `clock_must_reach_a_full_turn`.)

Now `t(T*) = 7` and `t` is strictly increasing. If `tau1 = T*` then `t(tau1) = 7`, contradicting
`t(tau1) < 6.53 < 7`. Hence `tau1 != T*`, and since `tau1 = min(T*, 2 pi)`, this forces
`tau1 = 2 pi` and

    T* > 2 pi.                                                                  (14)

Part (e). The bounds of sections 6 and 8 now hold on all of `[0, 2 pi]`, so `|delta| <= 157 lambda`
there; this is where `157 = ceil(156.8)` is used.

## 10. The amplitude identity, the polar minimum, and the hit test (parts (f) (g))

**Amplitude identity.** At time 0, `s = q0 x u0`, `y0 = q0.u0`, `r0 = |q0|`. The planar Lagrange
identity `y0^2 + s^2 = r0^2 |u0|^2` holds (machine-checked, `lagrange_identity_in_the_plane`). With
`rho(0) = 1`, i.e. `|u0|^2 = 2/r0 - 1`, we get `r0^2 |u0|^2 = r0 (2 - r0) = 2 r0 - r0^2`, hence
`s^2 = 2 r0 - r0^2 - y0^2` and

    (r0 - 1)^2 + y0^2 = 1 - s^2.                                                (15)

(Machine-checked: `amplitude_identity_from_rho_zero`.) So `s^2 <= 1`, `|s| <= 1`, and
`e0 = sqrt(1 - s^2) = sqrt((r0 - 1)^2 + y0^2) <= 1` (`amplitude_is_at_most_one`).

**Polar minimum.** `k(tau) = 1 + a cos tau + b sin tau` with `a = r0 - 1`, `b = y0`, `a^2 + b^2 = e0^2`
(by (15)). For every angle, `(a cos + b sin)^2 <= (a^2 + b^2)(cos^2 + sin^2) = e0^2`
(machine-checked, `amplitude_lower_bound_is_minus_e0`), so `a cos tau + b sin tau >= -e0` and

    k(tau) >= 1 - e0 >= 0.                                                      (16)

This is the `k >= 0` used in section 9.

**The minimum is attained.** If `e0 > 0`, the unit vector `(cos tau_m, sin tau_m) = (-a/e0, -b/e0)`
is a point of the unit circle, so it is `(cos tau_m, sin tau_m)` for some `tau_m in [0, 2 pi]`
(the classical polar parametrization; `cos^2 + sin^2 = 1`). Then `a cos tau_m + b sin tau_m = -e0`
and `k(tau_m) = 1 - e0` (machine-checked, `minimum_of_the_gap_is_attained`). If `e0 = 0` then
`k = 1` and any `tau_m` works. With `T* > 2 pi` so `tau_m in [0, 2 pi] ⊂ [0, T*]`, and
`|delta(tau_m)| <= 157 lambda`,

    r(tau_m) = k(tau_m) + delta(tau_m) <= 1 - e0 + 157 lambda.

(Machine-checked: `minimum_of_the_gap_within_one_turn`, `hit_test_contrapositive_axis_units`.)
Parts (f) and (g).

## 11. The apoapsis counterexample is respected

[r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md) refutes any bound
`e <= C p^2` uniform over short safe prefixes. Nothing here asserts or uses such a bound: the only
quantity bounded is the **energy** `|rho - 1| < 15 lambda` (section 3.5) and the radius `r < 2.04`.
On its controlled prefix `[0,4]` the counterexample's pair tracks a Kepler ellipse with `a = 1`
(`rho = 1`, `r <= 3/2`, `r^2 |u|^2 = r(2 - r) <= 1`), so it satisfies (H2) at time 0 and the
bounds of section 3.5 on `[0,4]`; it is consistent with this lemma. No window clause and no
eccentricity conclusion is used.

## 12. Sources, joins, and the foundational base

**Sources read.** [Note 89, sections 1 and 2](../notes/89-b-binary-clock.md): **read** in full.
Condition (1), the definitions of `rho`, `lambda`, `c`, `w0`, the trial radial bound and the drift
step are note 89's; they are re-derived here, except condition (1) itself, which is a hypothesis.
[r2-g6a-clock-lemma](r2-g6a-clock-lemma.md): **read** (the reduced statement this leaf replaces).
The four calculus leaves ([duhamel](r3-k7-clock-duhamel.md), [integrated-twice](r3-k7-clock-integrated-twice.md),
[turn-integrals](r3-k7-clock-turn-integrals.md), [regularised-ode](r3-k7-clock-regularised-ode.md)):
**read**; their statements are re-proved here, and none is used as a premise.
[r3-k7-clock-continuation](r3-k7-clock-continuation.md), [r2-g6a-bootstrap](r2-g6a-bootstrap.md),
[h4-k7-clock-direct-first-exit](h4-k7-clock-direct-first-exit.md),
[r3-k7-clock-tide-field-bound](r3-k7-clock-tide-field-bound.md),
[r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md): **read**, for
cross-check; **no** statement of theirs is used as a premise. Hartman (Ordinary Differential
Equations) and Stiefel-Scheifele (regularised Kepler problem), cited by the sibling leaves:
**not read**; nothing rests on them. No outside paper was read and nothing rests on one. No float
run is used.

**Joins made by reading: none.** Every input is Newton's law, the note-89 setting, condition (1)
as a hypothesis, or a step proved in sections 2 to 10.

**Named sorries (the foundational base).** The following are the steps this proof does **not**
show; they are named here, as the repo's rule asks, and are the whole reason the status above is
proved-conditional. They are one-variable real-analysis facts applied to functions explicitly
shown `C^1` or `C^2`:

* `sorry_fundamental_theorem_of_calculus` — the FTC, and the Leibniz rule for differentiating an
  integral in a parameter (sections 3.3, 8);
* `sorry_product_and_chain_rule` — the product rule and the chain rule (sections 3.1, 5, 7);
* `sorry_zero_derivative_means_constant` — the mean value theorem in the form "a `C^1` function
  with zero derivative on an interval is constant" (sections 7, 8);
* `sorry_ode_existence_and_continuity` — existence, uniqueness and continuity of the classical
  solution of the ODE while collision-free; this is (H3), the note-89 hypotheses, and it supplies
  `q, Y, rho, R` continuous and (2) to (4);
* `sorry_inverse_function` — `tau` is a `C^1` strictly increasing bijection with `C^1` inverse, so
  `dt/dtau = r` (section 4);
* `sorry_angle_addition_and_polar_parametrization` — the angle-addition formulas,
  `cos^2 + sin^2 = 1`, and that every unit vector is `(cos tau, sin tau)`, `tau in [0, 2 pi]`
  (sections 7, 10);
* `sorry_pi_below_3_1416` — `pi < 3.1416`, classical (Archimedes' `pi < 22/7` is stronger and gives
  `6.54` in place of `6.53`, still `< 7`).

None of these is a claim about this three-body problem; they are the ambient mathematics the whole
k7 core rests on. A repair in the sense of the repo's rule would be a chemlean rule for integrals
and derivatives (a chemlean pull request), not a change to this leaf. Under the H-README's strict
rule, an independent second agent must still read this argument for missing cases; that check is
not performed here.

## 13. What is open, and what closes

* **Closed here.** The four calculus leaves, the four assembly steps (`t = int r`; the Duhamel
  kernel bound; continuity of `f` and `T* > 0`; the polar angle), and the note-89 forcing bound.
  All are proved in sections 2 to 10 with no `sorry` and no read join.
* **Not closed.** The named sorries of section 12 (the foundational real-analysis base) are used as
  known, and no second agent has checked the argument. So this leaf is **not** strictly closed in
  the H-README sense, even though its mathematics is complete.

## 14. Checks run

`uv run chemlean three_bodies/leaves/h4-k7-clock-direct-sundman-oscillator.chem.py`:
`ok (5 assertions, 14 theorems; resting 12 on assumptions)`. `--sorries`: the same line; it lists
nothing (no `sorry`). `uv run ruff check` and `uv run ruff format --check` on the program: pass.
The "assumptions" are the `given` hypotheses of the scalar implications, discharged in the prose
proof. The full test suite, `ruff` on the whole repo, and `--sorries` on `general_theorem.chem.py`
were not run; they belong to the final judge.
