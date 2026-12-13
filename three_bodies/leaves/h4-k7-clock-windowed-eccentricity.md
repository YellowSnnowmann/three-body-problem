# h4-k7-clock-windowed-eccentricity: the window-conditioned eccentricity form and its cover

Serves core **k7-clock**. It states the eccentricity form that holds at a time with a window,
proves **inside the leaf** the periapsis floor it rests on, and proves the exact cover of the
times that have a window. It is what [h14](h14-inner-eccentricity-band.md) and
[h311](h311-floor-small-eccentricity.md) consume for their pointwise eccentricity bounds.

**Status: proved; `strict_closed = false`.** Every step of the argument is shown, in sections 2
to 11 below. The only inputs beyond the leaf's hypotheses (L1) to (L4) are the finite ambient
calculus base named in section 0, each item applied to a function exhibited as `C^1` or `C^2`,
and none read from a source. The anchor hit test `(3*)` of
[h4-k7-clock-direct-anchor-conversion](h4-k7-clock-direct-anchor-conversion.md) is **re-derived
in sections 2 to 6** (that sibling proves the same argument; it is written out here so this leaf
imports no proof, and it repairs the circular step that H-CLOSURE flags in that sibling's section
3d). The program [h4-k7-clock-windowed-eccentricity.chem.py](h4-k7-clock-windowed-eccentricity.chem.py)
checks every scalar and algebraic step in exact rationals (`uv run chemlean` reports
`ok (9 assertions, 30 theorems; resting 24 on assumptions)`; `--sorries` lists nothing).
`strict_closed = false` for two precise reasons, neither a missing mathematical step (section 12):
the rule of [H-README.md](H-README.md) also asks for a **genuine independent second agent** to read
the whole argument, which a single authoring pass cannot supply; and the analytic steps are **not
formulas of chemlean's language**, so no program can carry them.

**The window clause cannot be dropped.** The apoapsis counterexample
[r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md) (**read**) gives h12
data with `a = 1`, `e(0) = 1/2` exactly and a safe prefix `[0, 4]` shorter than one window `W = 7`.
No time of it has a window, so no unconditional bound `e <= C p^2` holds there. This leaf asserts
nothing there (section 11).

## 0. The ambient calculus base, named once

The proof is one-variable real analysis applied to functions the solution exhibits. The base it
uses is the finite list below; each item is a theorem of real analysis, is applied to a specific
`C^1` or `C^2` function shown in the text, and is **not** read from any source. The same base,
under the names B1 to B9 and corollaries D1 to D8, is stated and proved once in the sibling
[h4-k7-clock-calculus-base-one-place](h4-k7-clock-calculus-base-one-place.md) (**read**), and the
sibling [h4-k7-clock-no-integral-rule](h4-k7-clock-no-integral-rule.md) (**read**) proves by
induction over the prover's grammar that none of it is a formula of chemlean's language, so the
program cannot carry it. This leaf uses the sub-list:

* **C1.** The chain rule, the product rule, and the quotient rule for `C^1` functions (used in
  sections 2, 4, 8: `rho'`, `dr/dtau`, `d^2 r/dtau^2`, `R''`, the reversal chain rule).
* **C2.** The fundamental theorem of calculus, and that a `C^1` function with zero derivative on
  an interval is constant (used in sections 3, 4: the `rho` and `R` integrals, `t(tau) = int r`).
* **C3.** The mean value inequality `|F(b) - F(a)| <= sup|F'| (b-a)` along a segment (used in
  section 2 for `[TIDE]`).
* **C4.** Fubini for a continuous integrand on a triangle, and the interchange that gives
  `int_0^{tau1} delta = int_0^{tau1} f(z)(1 - cos(tau1 - z)) dz` (section 4).
* **C5.** The existence of the polar angle of a point of the unit circle, and `cos^2 + sin^2 = 1`
  (section 5, the minimum of `k`).
* **C6.** `pi < 3.1416` (used only through the exact number `6.53`, section 4); a proof by
  Machin's formula and the arctangent series is in the sibling anchor-conversion leaf section 9.
* **C7.** Continuity of a classical collision-free `C^2` solution and of the functions `r, R, rho`
  built from it, the intermediate value theorem, and that a nonempty closed subset of an interval
  has a maximum (used in section 3: the first-exit set is closed with a maximum; and for the
  regularity of `tau`, `t` in section 4).

Nothing else is used beyond the hypotheses. The two elementary vector identities that the circle
identity and `e = e0` of section 6 rest on (the Lagrange identity `|q x u|^2 + (q.u)^2 =
|q|^2 |u|^2`, and `|u x s - q/r|^2 = 1 + 2 eps |s|^2`, `s = q x u`) are scalar algebra, so they
are **checked in the program** (`lagrange_identity_in_coordinates`,
`eccentricity_vector_identity_in_coordinates`), not carried by the ambient base and not read from
any source. In particular no `sorry` stands for a mathematical step; `--sorries` is empty.

## 1. Setting, hypotheses and statement

Masses `m1, m2, m3 > 0`. Put `M = m1 + m2`, `gamma = m3/M > 0`, `c = max(m1, m2)/M in (0, 1)`.
Note-95 units: length is the pair floor `d = 1`, time is `sqrt(d^3/(G M))`, so `G M = 1`. Write
`q = x1 - x2`, `u = q'`, `r = |q|`, `Y = x3 - (m1 x1 + m2 x2)/M`, `V = Y'`, `R = |Y|`, and

    s = q x u,  b = u x s - q/r,  e = |b|,  eps = |u|^2/2 - 1/r,  w = -eps,  a = 1/(2w),
    w_y = Y.V/R.

Here `e` is the osculating eccentricity, `a > 0` the osculating inner axis, `w_y` the outer radial
velocity. A **safe prefix** `[0,T]` is a classical solution with all three gaps `>= 1` at every
time of `[0,T]`. Put `W(t) = 7 a(t)^{3/2}` and, at a chosen anchor time, `R' = R/a`, `D = R'/2`,
`lambda = 2 gamma/D^3`, `theta = 157 a lambda`; then (section 6) `theta = 2512 gamma a^4/R^3`.

**Hypotheses.** Fix `p0` so that for `0 < p < p0`: `p <= 1`, `p <= c1/(4 C1)`, `C p^2 <= 1/4`,
`C0 p^3 <= 1/3` with `C0 = 321536 gamma/c1^3`; and for the short coverage threshold also
`C p^2 <= 13/200`. Let

    (L1) [0,T] is a safe prefix (T >= 0);
    (L2) t in [0,T] satisfies [t, t+W(t)] inside [0,T] or [t-W(t), t] inside [0,T];
    (L3) at each t in [0,T]: eps(t) < 0; and a(t) <= 1 + 4 C p^2; and R(t) >= c1/p - 2 C1 >=
         c1/(2p) (using p <= c1/(4 C1)), so 2 p R(t) >= c1;
    (L4) at each t in [0,T]: note 89's condition (1) holds at D = R(t)/(2 a(t)) in the `-7|w_y'|`
         form R' - 7|w_y'| - 2.04 c > D + 49(1+gamma)/(2 D^2), with lambda = 2 gamma/D^3 <= 1/1000,
         where `w_y' = w_y sqrt(a)` is the outer radial velocity in the axis units of section 6
         (lengths divide by `a`, velocities multiply by `sqrt(a)`).

> **Lemma (eccentricity form with the window condition).** Under (L1) to (L4), at `t`
>
>     a(1-e) >= 1 - theta,   a >= 1 - theta >= 2/3,   theta <= C0 p^3,
>     e(t) <= (3/2)(4 C p^2 + theta) <= (3/2)(4 C + C0) p^2.
>
> **Coverage.** Every `t` in `[0,T]` has a window if `T >= 39.8`, or if `T >= 20` once
> `C p^2 <= 13/200`. The times with no window are exactly `{ t : T - W(t) < t < W(t) }`, the open
> interval `(T - W, W)` for fixed `W`, empty iff `T >= 2W`. If `T < W` then no `t` has a window.

The forward window is used at `t` itself (sections 2 to 7); the past window is the forward window
of the reversed solution (sections 8 and 9). The eccentricity form is at the one time `t`, and uses
(L3) and (L4) **at `t`**; the coverage in section 10 is uniform over `[0,T]` and uses the
`a(t') <= 1 + 4 C p^2 <= 2` half of (L3) at every `t'` (this is what makes `W < 19.9` uniform, and
it is the reason (L3) and (L4) above are stated at **each** `t` in `[0,T]`). (L3) and (L4) are
supplied at each `t` by the runner from the *proved*
sibling [h4-k7-clock-direct-input-packet](h4-k7-clock-direct-input-packet.md) (**read**, sections
4 to 6 and 8); this leaf uses them only as hypotheses, and section 12 records that they are
consistent (so the lemma is not vacuous).

## 2. Newton, the pair equation and the tide bound

With `G M = 1` the masses in Newton's law are the fractions `mu_i`. Standard: subtracting the two
pair equations and adding `mu1 x1'' + mu2 x2''` (the mutual terms cancel in each case) gives, with
`f(z) = z/|z|^3` and `F(z) = f(x3 - z)`,

    q'' = -q/r^3 + T,   T = gamma (F(x1) - F(x2)),           (2.1)
    Y'' = -(1 + gamma)(mu1 F(x1) + mu2 F(x2)).               (2.2)

Both right sides depend on **positions only**. Since `|DF(z)| <= 2/|x3 - z|^3` (the differential of
`f` along a sphere `|x3 - z| = rho` is `(I - 3 n n^T)/rho^3`, operator norm `2/rho^3`), the mean
value inequality (C3) along the pair segment gives, whenever the whole segment stays at distance at
least `D` from `x3`,

    |T| <= lambda r,   lambda = 2 gamma / D^3,               [TIDE]

and `|Y''| <= (1+gamma)/D^2` as soon as both gaps are at least `D`. The segment hypothesis holds
when `R >= D + c r`, because a segment point is within `r` of `x1` or `x2` and `|x_i - x3| >= R - c r`.
Finally `d(2/r)/dt = -2 q.u/r^3` and `d|u|^2/dt = -2 q.u/r^3 + 2 u.T`, so

    rho' = -2 u.T.                                           (2.3)

## 3. The bootstrap on one window `[BOOT]`

Take a window `[0,7]` (in the axis units of the anchor, section 6) on which the solution is
classical and on which (1) of note 89 holds at `D` with `lambda <= 1/1000`. We prove, with no
hypothesis on the floor value,

    on [0,7]:  |rho - 1| < 15 lambda,   r < 2.04,   R > D + 2.04 c.   [BOOT]

*Step (a), `rho` drift.* From (2.3), `|rho'| <= 2 |u| |T| <= 2 lambda (r|u|)` by [TIDE]. While
`rho >= .985`, `(r|u|)^2 = 2r - rho r^2 <= 1/rho <= 1/.985` (the maximum of `2r - rho r^2` over
`r > 0`), so `r|u| < 1.008` and `|rho'| < 2.016 lambda`; hence `|rho(t) - 1| <= 2.016 lambda t <=
14.112 lambda < 15 lambda` for `t <= 7` (C2). This gives `r <= 2/rho < 2.04` and `|B| <= lambda r^2`
for `B = q.T` (by [TIDE]).

*Step (b), the `R` bound.* `R'' = Y.Y''/R + (|V|^2 - w_y^2)/R >= Y.Y''/R >= -(1+gamma)/D^2` (the
transverse term is a square). Projecting on `Y0/R0` and using `Y''.Y0 >= -R0 (1+gamma)/D^2`,
`Y(t).Y0 >= R0^2 + t R0 w_y0 - (t^2/2) R0 (1+gamma)/D^2`, so `R(t) >= R0 + 7 min(0,w_y0) -
49(1+gamma)/(2D^2) > D + 2.04 c` for `t <= 7`, by (1). The floor `R(t) >= D + 2.04 c` with
`r <= 2.04` gives the segment hypothesis, hence [TIDE] and the `|Y''|` bound used here.

*First exit.* Let `t*` be the first time in `[0,7]` where one strict inequality of [BOOT] fails.
At `t = 0`, `rho(0) = 1` (H0, section 6), `r(0) <= 2 < 2.04`, and (1) gives `R(0) > D + 2.04 c`, so
the closed set of good times is nonempty. By steps (a), (b) and continuity (C7) all the estimates
hold on `[0,t*]` with strict room, so they hold on a neighbourhood of `t*` too; hence no such
`t* < 7` exists and [BOOT] holds on all of `[0,7]`. The floor value only gives the classical
window; it is not used in (a) or (b). QED.

Consequence: `|f| <= 15 lambda (2.04) + lambda (2.04)^3 < 39.2 lambda`, where `f` is defined in
section 4 (exact: `15(2.04) + 2.04^3 = 39.089664 < 39.2`).

## 4. The Sundman clock, Duhamel and one turn

Let `tau(t) = int_0^t dz/r(z)`. On `[0,7]`, `r > 0`, so `tau` is a `C^1` increasing bijection
`[0,7] -> [0,T*]` with inverse `t(tau) = int_0^tau r dz` (C1, C2). With `y = q.u` and
`d/dtau = r d/dt`,

    dr/dtau = y,   d^2 r/dtau^2 + r = 1 + f,   f = (1 - rho) r + r B.   [REG]

Indeed `d^2 r/dtau^2 = r^2 r'' + r(r')^2`, and `r'' = |u|^2/r - 1/r^2 + B/r - y^2/r^3` from (2.1),
give `d^2 r/dtau^2 = r|u|^2 - 1 + rB`; adding `r` and using `r|u|^2 = 2 - rho r` gives [REG]. The
comparison `k(tau) = 1 + (r_0 - 1) cos tau + (q.u)_0 sin tau` solves `k'' + k = 1` with `k(0) = r_0`,
`k'(0) = (q.u)_0`. By [BOOT] `|f| < 39.2 lambda`. Duhamel (C1, C2): `delta := r - k` solves
`delta'' + delta = f`, `delta(0) = delta'(0) = 0`, so

    delta(tau) = int_0^tau f(z) sin(tau - z) dz,   |delta(tau)| <= 39.2 lambda * 4 = 156.8 lambda
    <= 157 lambda,   for 0 <= tau <= min(T*, 2 pi).                     [DELTA]

The range `min(T*, 2 pi)` is deliberate. `f` is bounded by `39.2 lambda` on `[0, T*]` (every `z`
in `[0, T*]` is `tau(t)` for a unique `t` in `[0,7]`, section 3), and `int_0^tau |sin| <= 4` needs
only `tau <= 2 pi`. So `[DELTA]` is available at every `tau <= min(T*, 2 pi)` **before** anything
is known about `T*`; the strict conclusion `T* > 2 pi` is drawn from `tau1 = min(T*, 2 pi)` below,
not assumed here. (This is the repair of the circular step of
[h4-k7-clock-direct-anchor-conversion](h4-k7-clock-direct-anchor-conversion.md) section 3d, which
integrates to `2 pi` and concludes `T* > 2 pi` from an estimate that needs it.)

*The time of one turn.* Put `tau1 = min(T*, 2 pi)`; `[0, tau1]` lies in `[0, T*]`, so all of the
above holds on it and `t(tau1) = int_0^{tau1} (k + delta) d tau` (C2). `int_0^{2 pi} k d tau = 2 pi`
and `k >= 1 - e0 >= 0` (the amplitude of `k - 1` is `e0 <= 1`, section 5), so monotonicity of the
integral gives `int_0^{tau1} k d tau <= 2 pi`. By Fubini (C4), with `1 - cos(tau1 - z) >= 0`,

    int_0^{tau1} delta d tau = int_0^{tau1} f(z) (1 - cos(tau1 - z)) dz,
    |int_0^{tau1} delta d tau| <= 39.2 lambda (tau1 - sin tau1) <= 39.2 lambda * 2 pi,

since `tau1 - sin tau1` is increasing on `[0, 2 pi]` and equals `2 pi` at `tau1 = 2 pi`. Hence
`t(tau1) <= 2 pi (1 + 39.2 lambda) < 6.53 < 7 = t(T*)` (C6). Since `t` is increasing, `tau1 < T*`;
with `tau1 = min(T*, 2 pi)` this forces `tau1 = 2 pi`, so `T* > 2 pi`. Since `min(T*, 2 pi) = 2 pi`,
`[DELTA]` and the forcing bound `|f| < 39.2 lambda` now hold on all of `[0, 2 pi]`, and sections 5
to 7 apply there.

## 5. The periapsis floor at the anchor

The amplitude of `k - 1` is `sqrt((r_0 - 1)^2 + (q.u)_0^2) = e0` where `e0 = sqrt(1 - |s_0|^2) >= 0`
(the circle identity, section 6). So `k` attains its minimum `1 - e0` at some `tau_m in [0, 2 pi]`
(if `e0 = 0` then `k = 1`); the phase exists by C5. With [DELTA],

    r(tau_m) = k(tau_m) + delta(tau_m) <= 1 - e0 + 157 lambda.   (3*)

Since `t_m := t(tau_m) <= t(2 pi) < 6.53 < 7` and the physical radius is `a r(t_m) >= 1` (the floor
(L1)), multiplying (3\*) by `a` and using `theta = 157 a lambda` (section 6),

    a (1 - e0) >= 1 - theta.   [PERI]

## 6. The anchor conversion

At the anchor `t` rescale to **axis units**: lengths divide by `a`, velocities multiply by
`sqrt(a)` (length over the time `a^{3/2}`), times divide by `a^{3/2}`; the window `[t, t + W(t)]`
becomes `[0,7]`. Then `r_ax = r/a`, `R_ax = R/a`, `|u_ax|^2 = a |u|^2`, and

    rho_ax = 2/r_ax - |u_ax|^2 = a (2/r - |u|^2) = a rho.

* **(H0) `rho_ax = 1`.** `rho = -2 eps = 2w`, and `2 a w = 1`, so `rho_ax = a * 2w = 1`. So the
  rescaled state has `rho = 1`, and the clock analysis of sections 3 to 5 applies to it.
* **(H2) window.** The rescaled solution is classical on `[0,7]` (from the safe prefix), and (L4)
  holds at its anchor with `D = R_ax/2 = R/(2a)`, `lambda = 2 gamma/D^3 = 16 gamma a^3/R^3`. Hence
  `theta = 157 a lambda = 2512 gamma a^4/R^3`.   [THETA]
* **Circle identity.** At `rho_ax = 1`, the Lagrange identity `|s_ax|^2 + (q_ax.u_ax)^2 = r_ax^2
  |u_ax|^2` and `r_ax^2 |u_ax|^2 = 2 r_ax - r_ax^2` give `(r_ax - 1)^2 + (q_ax.u_ax)^2 = 1 - |s_ax|^2
  = e0^2`. This is the amplitude used in section 5. The Lagrange identity is checked in the
  program (`lagrange_identity_in_coordinates`).
* **`e = e0`.** In note-95 units `e^2 = 1 + 2 eps |s|^2 = 1 - 2 w |s|^2` (the Kepler identity); with
  `|s|^2 = a |s_ax|^2` and `2 a w = 1`, `e^2 = 1 - |s_ax|^2 = e0^2`, and `e, e0 >= 0`, so `e = e0`.
  (Dimensionless; the same number in both units.) The Kepler identity is the eccentricity-vector
  identity, checked in the program (`eccentricity_vector_identity_in_coordinates`): it follows
  from the Lagrange identity and `u.s = 0`.
* **`a in [1/2, 2]`.** `w = 1/r - |u|^2/2 <= 1/r <= 1` (floor, `eps < 0`) gives `a >= 1/2`. And
  (L3) `eps <= -1/2 + C p^2` gives `w >= 1/2 - C p^2 >= 1/4`, so `a <= 2`.
* **`theta <= C0 p^3`.** `theta R^3 = 2512 gamma a^4 > 0`. From (L3), `p R >= c1 - 2 C1 p >= c1/2`,
  so `c1^3 <= (2 p R)^3 = 8 p^3 R^3`. With `a <= 2` (`a^4 <= 16`),

    theta c1^3 <= 8 p^3 R^3 * 2512 gamma a^4/R^3 = 8*2512*a^4 gamma p^3 <= 321536 gamma p^3.

  Hence `theta <= C0 p^3`, `C0 = 321536 gamma / c1^3` (`8 * 2512 * 16 = 321536`).

So [PERI] reads `a (1-e) >= 1 - theta`, with `theta = 2512 gamma a^4/R^3 <= C0 p^3`.

## 7. The eccentricity form (arithmetic)

All of the following is exact real arithmetic (program):

* `e = |b| >= 0` and `a(1-e) >= 1 - theta` give `a >= 1 - theta`.
* `theta <= C0 p^3 <= 1/3`: `a >= 1 - theta >= 2/3`.
* `a(1-e) >= 1 - theta` is `a e <= a - 1 + theta`. With `a - 1 <= 4 C p^2` (L3) and `a >= 2/3`,
  `e >= 0`: `(2/3) e <= a e <= 4 C p^2 + theta`, so `e <= (3/2)(4 C p^2 + theta)`.
* `p <= 1` gives `theta <= C0 p^3 <= C0 p^2`, so `e <= (3/2)(4 C + C0) p^2`.

No drift analysis of `e` is used.

## 8. Time reversal from Newton (hand proof)

Reversal sends `(q, u, Y, V)(s) -> (q, -u, Y, -V)(t-s)`.

*Claim.* Let `(q, Y)` be a `C^2` solution of (2.1), (2.2) on `[t - W, t]`; put `q~(tau) = q(t - tau)`,
`Y~(tau) = Y(t - tau)` for `tau in [0, W]`. Then `(q~, Y~)` is a `C^2` solution on `[0, W]`, with data
at `tau = 0`: `(q(t), -u(t), Y(t), -V(t))`.

*Proof.* The chain rule (C1) gives `q~'(tau) = -q'(t - tau)` and `q~''(tau) = q''(t - tau) =
F1(q~(tau), Y~(tau))`, where `F1` is the right side of (2.1), which depends on positions only; the
same for `Y~`. So the reversed curve is a `C^2` solution. QED. No uniqueness theorem is used: the
anchor theorem of sections 2 to 6 is a statement about **every** solution on the forward window
with the stated data, so it applies to `q~` directly, using only the data at its anchor and the
window (it never asks for (L3) at the original time `0`).

*The scalars.* Reversal sends `(q, u, Y, V) -> (q, -u, Y, -V)`. With `s = q x u`, the vector
`b = u x s - q/r` is kept because `(-u) x (-s) = u x s`, so `e = |b|` is kept and `|s|^2` is kept;
`|u|^2` is kept, so `eps`, `w`, `a`, `rho` are kept; `r, R`, the gaps, `gamma, c` are kept; and
`w_y = Y.V/R` flips sign. Hence `W`, `R'`, `D`, `lambda`, `theta` and `e0` (with `e0^2 = 1 - |s_ax|^2`)
are the same; only `w_y` changes sign. This is all the reversal is used for.

## 9. The backward case and the `-7|w_y|` form

Condition (1) in axis units at `D = R'/2` is `R' + 7 min(0, w_y') - 2.04 c > D + 49(1+gamma)/(2D^2)`.
We use the stronger `-7|w_y'|` form (L4). It covers both signs, because `7 min(0, +-w_y') >= -7|w_y'|`:
(L4) implies (1) with `w_y'` **and** with `-w_y'`. (The `min(0, w_y')` form alone does **not**: the
exact witness `gamma = 1, c = 1/2, D = 20, R' = 22, w_y' = 1` gives (1) as `22 - 1.02 = 20.98 >
20.1225` (true), while the reversed (1) reads `22 - 7 - 1.02 = 13.98`, not `> 20.1225`; checked in
the program.)

*The past case.* Let `[t - W(t), t]` lie in `[0,T]`. Run the reversed solution of section 8. Its
forward window `[0, W]` is the past window reversed, lies in the safe prefix, hence is safe; (L1)
holds for it. Its anchor datum at `tau = 0` is `(q(t), -u(t), Y(t), -V(t))`, whose `w_y`-value is
`-w_y(t)`; by (L4) in the `-7|w_y|` form, condition (1) holds for it. Its inner energy is `eps(t) < 0`
(L3), and its `a, R` equal those of the original at `t`. By section 8 the rescaled state has
`rho_ax = 1` and the same `a, e, R, theta` as the original at `t`. Sections 2 to 6 give
`a(1-e) >= 1 - theta` for the reversed solution at `tau = 0`, i.e. at `t`; section 7 finishes.
Either side of a window is covered, with no extra hypothesis and no case on the sign of `w_y`.

## 10. Coverage: which times have a window

A time `t` has a **forward** window iff `t + W(t) <= T`, and a **past** window iff
`t - W(t) >= 0`. So the **no-window set** is `{ t : t + W(t) > T and t - W(t) < 0 } =
{ t : T - W(t) < t < W(t) }`, the open interval `(T - W, W)` for fixed `W`. It is empty iff
`T >= 2W`: if `T >= 2W` and `t > T - W` then `t > W`.

**The thresholds.** `a <= 2` gives `W^2 = 49 a^3 <= 392 < 396.01 = (199/10)^2`, so `W < 19.9` and
`2W < 39.8`. Hence every `t` has a window if `T >= 39.8`. And `C p^2 <= 13/200` gives
`a <= 1 + 4(13/200) = 126/100 = 1.26`, so `W^2 = 49 a^3 <= 49(126/100)^3 = 98.018424 < 100`, i.e.
`W < 10` and `2W < 20`; hence every `t` has a window if `T >= 20`. Conversely if `T < W` then
`T - W < 0 < W`, and `0 <= t <= T` gives `t > T - W` and `t < W`, so no `t` has a window. The
arithmetic `49*8 = 392 < 396.01` and `49*(126/100)^3 = 98.018424 < 100` is exact.

`W(t)` depends on `t` through `a(t)`. The two thresholds use the *uniform* bound `W(t) < 19.9`
(resp. `< 10`) valid at every `t` (from `a <= 2`, which (L3) gives at every `t`), so "every `t` has
a window" is uniform. The complement is stated pointwise; the interval form `(T-W, W)` is the
fixed-`W` shadow of it, and for `W(t)` varying it reads `{ t : T - W(t) < t < W(t) }` exactly.

## 11. The no-window region: no claim is made there

On `{ t : T - W(t) < t < W(t) }` this leaf asserts **nothing** about `e`. This is forced: the
unconditional bound `e <= C_e p^2` at every time of a short safe prefix is **false**, by
[r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md) (**read**). That leaf
gives a sequence `p_n -> 0` with h12 data, `R = kappa theta^2/p_n^2`, `theta -> 1`, `a = 1`,
`e(0) = 1/2` exactly, and a safe prefix `[0, 4]`. Here `W = 7 a^{3/2} = 7 > 4 = T`, so **no** time
of the prefix has a window and this leaf says nothing there. The counterexample is consistent with
the lemma and is the reason the window clause is present. Nothing here rests on that leaf's own
perturbation steps; we only record that the no-window region is where the unconditional claim
fails. The corrected statement is exactly this lemma, and it is true as written.

## 12. Why `strict_closed = false`: the precise obstruction

Two things are missing, and neither is a mathematical step of the proof above.

1. **No independent second agent.** The rule of [H-README.md](H-README.md) and the whole-run verdict
   [H-CLOSURE.md](H-CLOSURE.md) (**read**) require a *genuine* second agent, a pass separate from the
   author, to read the argument for missing cases. This task is one authoring pass; a re-read by the
   same pass is not a second-agent check, and H-CLOSURE section 4 says exactly that of the two
   `strict_closed = true` claims in the tree (k7 `element-tube`, k8 `graph-separation-elementary`):
   they are "self-reads". So the missing second agent is what keeps `strict_closed = false` here, on
   top of item 2.
2. **The analytic steps are not formulas of the language.** The Sundman clock integral, Duhamel, the
   twice-integration, the polar angle and `pi < 3.1416` quantify over functions and integrals;
   chemlean's language has only `unknown`, `root` and `inverse` atoms and polynomial claims. The
   sibling [h4-k7-clock-no-integral-rule](h4-k7-clock-no-integral-rule.md) (**read**) proves this by
   induction over the grammar (its Lemmas A and B, with the step and rule sets machine-checked at
   commit `4146822`). Hence no `sorry`-free program can even *state* this leaf's analytic steps, so
   **machine closure is impossible** regardless of effort; the program can only check the scalar
   shadow (which it does). This is a tool boundary, not a gap in the argument, and it is the same
   boundary the sibling [h4-k7-clock-calculus-base-one-place](h4-k7-clock-calculus-base-one-place.md)
   records.

The honest maximum is therefore: the hand proof is complete modulo the finite ambient base of
section 0 (C1 to C7, each applied, none read); a genuine independent second agent must still read
it. That is what a later review pass, not this one, supplies.

## 13. Independent re-derivation of the previous version (this pass)

The previous version of this leaf reported the same lemma. As a separate re-reading, this pass
re-derived each step from Newton's law and checked the scalar program; it is an author's
re-derivation and, by section 12 item 1, **does not** count as the second-agent check. What was
re-checked and found sound: (a) the pair and centre equations (2.1), (2.2) and `rho' = -2 u.T` from
Newton; (b) the differential of `f` and the segment bound [TIDE] (C3); (c) the joint first-exit
bootstrap [BOOT], including that (1) gives `R(0) > D + 2.04 c` and that the tide bound and the
`|Y''|` bound are available on `[0,t*]` (no circularity: the segment condition uses only the two
closed bounds); (d) the clock [REG], Duhamel [DELTA], the non-circular `T* > 2 pi` via
`tau1 = min(T*, 2 pi)`, and `t(tau1) <= 2 pi(1+39.2 lambda) < 6.53 < 7`; (e) the periapsis floor
`(3*)` and [PERI]; (f) the conversion `rho_ax = 1`, the circle identity, `e = e0`, `a in [1/2, 2]`
and `theta <= C0 p^3`; (g) the time-reversal claim of section 8 and the two-sided `-7|w_y'|` form;
(h) the coverage complement and the two thresholds. Two precision points were checked against the
previous text and stand: the range of [DELTA] is `min(T*, 2 pi)` (not `2 pi`), so the proof of
`T* > 2 pi` is non-circular, repairing the defect H-CLOSURE finds in
[h4-k7-clock-direct-anchor-conversion](h4-k7-clock-direct-anchor-conversion.md) section 3d; and the
smallness condition `p <= c1/(4 C1)` is stated in (L3), which uses it. No missing case was found.

**Non-vacuity.** The hypotheses (L1) to (L4) are consistent: the *proved* sibling
[h4-k7-clock-direct-input-packet](h4-k7-clock-direct-input-packet.md) section 8 exhibits an explicit
`p0` (the least of five rational conditions) for which (L3) and (L4) hold at every `t` of any safe
prefix, and the apoapsis counterexample supplies a concrete safe prefix. So the lemma is not
vacuous. This is a reading of that leaf's section 8, not of its argument.

## 14. Sources, and whether they were read

* [note 89](../notes/89-b-binary-clock.md): **read in full**. Sections 2, 4 give condition (1), the
  tide bound, the clock `[REG]`, Duhamel, `T* > 2 pi` and statement (3); all are re-derived here.
* [h4-k7-clock-direct-anchor-conversion](h4-k7-clock-direct-anchor-conversion.md): **read in full**;
  sections 3 to 6 above were compared step by step with its sections 2 to 6, and its section-3d
  circularity is repaired here. Nothing is imported.
* [h4-k7-clock-direct-input-packet](h4-k7-clock-direct-input-packet.md): **read** (sections 4 to 6
  and 8 supply (L3), (L4) and the explicit `p0`; its argument is not used here).
* [h4-k7-clock-direct-first-exit](h4-k7-clock-direct-first-exit.md): **read**; its gap-free
  first-exit argument is the model of section 3, re-proved here.
* [h4-k7-clock-calculus-base-one-place](h4-k7-clock-calculus-base-one-place.md),
  [h4-k7-clock-no-integral-rule](h4-k7-clock-no-integral-rule.md): **read**; the first proves the
  base B1 to B9 once, the second proves the language obstruction. Both are cited, not premises.
* [r3-k7-clock-eccentricity-window](r3-k7-clock-eccentricity-window.md): **read in full**; this leaf
  is the direct, theorem-side version of its statement.
* [r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md): **read in full**;
  section 11 records only that the no-window region is where the unconditional claim fails.
* [H-README.md](H-README.md), [H-ROUND2.md](H-ROUND2.md), [H-ROUND3.md](H-ROUND3.md),
  [H-CLOSURE.md](H-CLOSURE.md), [LEAF_B.md](../../LEAF_B.md) sections H, H6, H7: **read**.
* note 95: **quoted** (through the leaves above). No outside paper was read. No float run is used;
  every number is an exact rational.

## 15. Joins, sorries, and checks

**Joins made only by reading: none.** The former single read join (the anchor hit test) is
re-derived in sections 3 to 6. The ambient base C1 to C7 of section 0 is *applied*, not read from a
source.

**Named `sorry`: none.** `--sorries` lists nothing.

**Open reductions: none.** Every step of the form, the reversal, the backward case and the cover is
shown in sections 2 to 10.

**Checks run.** `uv run chemlean three_bodies/leaves/h4-k7-clock-windowed-eccentricity.chem.py`:
`ok (9 assertions, 30 theorems; resting 24 on assumptions)`, plus the `@main` line
`h4-k7-clock-windowed-eccentricity: scalar windowed-eccentricity checks pass`. `--sorries` on the
same file: the same line, no `sorry` listed. The "resting 24 on assumptions" are the `given`
hypotheses of the scalar implications (for example `1 - rho <= 15 lam`, `a*(1-e) >= 1 - th`,
`th <= C0*p^3`), discharged in the prose above; the two added theorems
`lagrange_identity_in_coordinates` and `eccentricity_vector_identity_in_coordinates` rest on no
hypothesis. `uv run ruff check` and `ruff format --check` pass
on the program. Not run here (the final judge's job): the full test suite, repo-wide ruff, and
`--sorries` on `three_bodies/general_theorem.chem.py`.
