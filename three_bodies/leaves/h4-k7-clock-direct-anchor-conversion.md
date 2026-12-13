# h4-k7-clock-direct-anchor-conversion (serves k7-clock, kind computation)

Status: **proved** as a hand proof. The proof body below is complete: it derives the Newtonian
inputs, proves the first-exit bootstrap, the Sundman clock and its inverse, Duhamel, the two
integrations over a turn, the polar-angle minimum, the reverse-time step, the d-based
contrapositive, the note-95 anchor conversion, and the physical periapsis and spin inequalities
with every case. Program: [h4-k7-clock-direct-anchor-conversion.chem.py](h4-k7-clock-direct-anchor-conversion.chem.py);
`uv run chemlean` reports it clean and `--sorries` is empty (chemlean has no integrals or
derivatives, so the program carries only the scalar glue).

This leaf discharges the sole named anchor sorry of
[r3-k7-clock-anchor-hit-test](r3-k7-clock-anchor-hit-test.md) (`sibling_hit_test_star_in_axis_units`)
by proving its content `(3*)` here, and it re-does the conversion of
[r2-g6a-hit-test-contrapositive](r2-g6a-hit-test-contrapositive.md) directly. It does **not** claim
strict closure yet: the required second-agent check of the whole argument has not been made, so
`strict_closed = false` (see section 11).

The task says the hypothesis `d <= 1/2` of note 89 (2) is not needed here, and nothing rests on a
`sorry`: every named step of the old leaf is now a proved step of this file.

## Joins by reading, and sources

Sources, and whether I read them:

* Note 89 (`three_bodies/notes/89-b-binary-clock.md`): **read in full**. Sections 2 to 5 are the
  content proved here.
* Note 95 (`three_bodies/notes/95-b-forced-pair.md`): **read in part** (section 1 only) for the
  unit convention (length unit = the floor `d`, the pair-relative energy `eps = |u|^2/2 - 1/r`,
  the floor "all gaps at least one"). Nothing rests on the rest of the note.
* Note 41 (`three_bodies/notes/41-b-matched-limits.md`): **read in part** (section 1) for the
  segment force estimate. Note 89 proves the same estimate directly; this leaf proves it directly
  too, so nothing rests on note 41.
* Note 87 (`three_bodies/notes/87-b-grazing.md`): **read in part** (section 1) for the spin
  factorization slack. The identity used here (`|s|^2 = p(2-p)` at `rho = 1`) is derived from
  scratch in section 7, so nothing rests on note 87.
* [r2-g6a-hit-test-contrapositive](r2-g6a-hit-test-contrapositive.md) and
  [r3-k7-clock-anchor-hit-test](r3-k7-clock-anchor-hit-test.md): **read in full**. Their statements
  and joins are the inputs this leaf replaces.
* h12 and its consumers h14, h311: **not read here**; h12 (i), (ii) enter as the *hypotheses* of the
  anchor lemma (section 6), and their consequences are derived in this file, not quoted.

Joins that no program checks, and that this file does **not** prove (foundational analysis, used
nowhere else):

* **F1. Classical ODE fact.** A classical (collision-free) solution of the Newtonian system is
  continuous and differentiable on its interval of existence. This is part of the meaning of
  "classical solution" (hypothesis H2, section 1). Used only to let `tau`, `R`, `rho` have the
  regularity the estimates need, and for the first-exit argument (an intermediate-value step).
* **F2. Elementary calculus.** FTC, the product and chain rules, the mean value theorem, Fubini for
  a continuous integrand on a rectangle, and the existence of the polar angle of a point of the unit
  circle. Each is used once, in the step that cites it.
* **F3. `pi < 3.1416`.** Proved in section 9 by the arctangent series (Machin's formula). It is a
  join only in that the proof is in this file, not in the program; the program takes `3.1416` as an
  exact rational upper bound.

No float is used anywhere. Every number is an exact rational.

## 1. Setting and the Newtonian inputs

Bodies with masses `m1, m2, m3` at positions `x1, x2, x3`. Put `kappa = G(m1+m2)`,
`gamma = m3/(m1+m2)`. Use **note-89 units**: lengths in the initial osculating inner semimajor
axis `a`, times in `sqrt(a^3/kappa)`. Then `kappa = 1` and the initial specific inner energy is
`eps0 = |u0|^2/2 - 1/r0 = -1/2`. Write `q = x2 - x1`, `u = q'`, `r = |q|`, `Y = x3 - X` with
`X = (m1 x1 + m2 x2)/(m1+m2)` the pair centre, `V = Y'`, `R = |Y|`, `s = q x u`,
`w = Y.V/R`, `c = max(m1,m2)/(m1+m2)`.

**(1a) The pair equation.** Newton gives `x_i'' = -sum_{j != i} G m_j (x_i - x_j)/|x_i - x_j|^3`.
Subtracting,

    q'' = -q/r^3 + T,     T = G m3 [ (x1 - x3)/|x1 - x3|^3 - (x2 - x3)/|x2 - x3|^3 ].

**(1b) The outer equation.** With `X'' = -(G m3/(m1+m2))[ m1 (x1-x3)/|x1-x3|^3 + m2 (x2-x3)/|x2-x3|^3 ]`
and `x3'' = G m1 (x1-x3)/|x1-x3|^3 + G m2 (x2-x3)/|x2-x3|^3`,

    Y'' = G(1+gamma) [ (m1/(m1+m2)) (x1-x3)/|x1-x3|^3 + (m2/(m1+m2)) (x2-x3)/|x2-x3|^3 ],

so `|Y''| <= (1+gamma)/D^2` as soon as both gaps `|x1-x3|, |x2-x3|` are at least `D`.

**(1c) The segment hypothesis.** The two gaps equal `R + (m2/(m1+m2))`-weighted `q` components:
`|x1-x3| >= R - c r` and `|x2-x3| >= R - c r`. If `R >= D + c r` then **every point of the pair
segment is farther than `D` from `x3`**, because a point of the segment is within `r` of `x1` or
`x2`.

**(1d) The tide bound (proved).** Let `f(x) = (x-x3)/|x-x3|^3`. Its differential at `x`, on the
hypersurface `|x-x3| = rho`, is `(I - 3 n n^T)/rho^3` with `n` the unit vector `(x-x3)/rho`,
whose operator norm is `2/rho^3`. By the mean value theorem along the segment, if the whole segment
stays at distance `>= D` from `x3` then `|T| = G m3 |f(x1) - f(x2)| <= G m3 (2/D^3) r`. In note-89
units `G m3 = gamma`, so

    |T| <= lambda r,     lambda = 2 gamma / D^3.                                     [TIDE]

This is the estimate note 89 attributes to note 41; it is proved here, so it is not a join.

**(1e) Energy.** `eps = |u|^2/2 - 1/r`, and `rho := 2/r - |u|^2 = -2 eps`; the unit choice is
`rho(0) = 1`. Also `B := q.T`, so `|B| <= lambda r^2`. Two elementary consequences of `rho > 0`:
from `(r|u|)^2 = r(2 - rho r) <= 1/rho` (maximum of `2r - rho r^2` at `r = 1/rho`),
`r <= 2/rho` and `r|u| <= 1/sqrt(rho)`.

## 2. The bootstrap on one window

Take a window `[0,7]` on which the solution is classical (hypothesis **H2**) and on which the pair
gaps keep a floor. We prove, with no hypothesis on the floor value:

    on [0,7]:  |rho - 1| < 15 lambda,   r < 2.04,   |B| <= lambda r^2,   R > D + 2.04 c.  [BOOT]

Suppose (1) of note 89 at `D` and `lambda <= 1/1000`: `R0 + 7 min(0,w0) - 2.04 c > D + 49(1+gamma)/(2D^2)`.

*Step (a), `rho` drift.* `rho' = -2 u.T` (differentiate `2/r - |u|^2` and use `u' = -q/r^3 + T`),
so `|rho'| <= 2 |u| |T| <= 2 lambda (r|u|)`. While `rho >= .985`, `r|u| <= 1/sqrt(.985) < 1.008`,
so `|rho'| < 2.016 lambda` and `|rho(t)-1| <= 2.016 lambda t <= 14.112 lambda < 15 lambda` for
`t <= 7` (FTC). This makes `r <= 2/rho < 2/.985 < 2.04` and `|B| <= lambda r^2 < lambda (2.04)^2`.

*Step (b), the `R` bound.* `R'' >= Y.Y''/R >= -|Y''| >= -(1+gamma)/D^2` (the transverse term in
`R''` is a square, hence `>= 0`). Projecting on `Y0/R0`: `Y(t).Y0 >= R0^2 + t R0 w0 - (t^2/2) R0 (1+gamma)/D^2`,
so `R(t) >= R0 + 7 min(0,w0) - 49(1+gamma)/(2D^2) > D + 2.04 c` for `t <= 7`, using (1). This
gives the segment hypothesis with `r <= 2.04`, hence [TIDE] and the `|Y''|` bound used above.

*First exit.* Let `t*` be the first time in `[0,7]` where one of the strict inequalities of [BOOT]
fails; by steps (a), (b) and continuity (F1) the estimates hold on `[0,t*]` with strict room, so
they also hold on a neighbourhood of `t*`; hence no such `t* < 7` exists and [BOOT] holds on all of
`[0,7]`. (This is the "excluding any first exit" step of note 89 section 2.) The floor value is
used only to give H2, not in (a) or (b). QED [BOOT].

Consequences used below: `|f| <= 15 lambda (2.04) + lambda (2.04)^3 < 39.2 lambda`, where
`f = (1-rho) r + r B`. Exact: `15(2.04) + (2.04)^3 = 39.089664 < 39.2`.

## 3. The Sundman clock and Duhamel

Let `tau(t) = int_0^t dz/r(z)`. Since `r > 0` on the classical window, `tau` is a `C^1` increasing
bijection `[0,7] -> [0,T*]` with inverse `t(tau) = int_0^tau r dz` (FTC, F1).

**(3a) The regularised ODE.** With `y = q.u` and `d/dtau = r d/dt`,

    dr/dtau = y,     d^2 r/dtau^2 + r = 1 + f,     f = (1-rho) r + r B.               [REG]

Proof: `dr/dtau = r (dr/dt) = r (y/r) = y`; and `d^2 r/dtau^2 = r^2 r'' + r (r')^2` with
`r'' = |u|^2/r - y^2/r^3 - 1/r^2 + B/r` (from (1a)) gives `d^2 r/dtau^2 = r|u|^2 - 1 + rB`, so
`d^2 r/dtau^2 + r = r(|u|^2 + B + 1) - 1 = 1 + f` by `(1-rho)r = r - 2 + r|u|^2`.

**(3b) The comparison solution.** `k(tau) = 1 + (r0-1) cos tau + y0 sin tau` solves `k''+k = 1`,
`k(0) = r0`, `k'(0) = y0`.

**(3c) Duhamel (proved).** `delta := r - k` solves `delta'' + delta = f`, `delta(0) = delta'(0) = 0`,
whose unique solution on `[0,T*]` is

    delta(tau) = int_0^tau f(z) sin(tau - z) dz.                                        [DUH]

Proof: the integral is `C^1` (F1, F2), and differentiating twice gives `delta'' = f - delta`; the
initial values are zero. By [BOOT], `|f| < 39.2 lambda` on `[0,7]` (hence on `[0,2 pi]` once we
know `2 pi` is reached), so

    |delta(tau)| <= 39.2 lambda int_0^tau |sin| <= 39.2 lambda * 4 = 156.8 lambda <= 157 lambda,
    for tau <= 2 pi.                                                              [DELTA]

**(3d) The time integral (proved).** `int_0^{2 pi} k d tau = 2 pi`. By Fubini (F2), with
`1 - cos(2 pi - z) >= 0`,

    int_0^{2 pi} delta d tau = int_0^{2 pi} f(z) (1 - cos(2 pi - z)) dz,   |.| <= 39.2 lambda * 2 pi.

Hence `t(2 pi) = 2 pi + int_0^{2 pi} delta d tau <= 2 pi (1 + 39.2 lambda) < 6.53 < 7` (section 9).
Therefore `T* > 2 pi`: if `T* <= 2 pi` then `7 = t(T*) <= 6.53 < 7`, a contradiction. So all
estimates above hold on `[0, 2 pi]`. QED.

## 4. The turn integral and the minimum: (3*)

**(4a) Circle identity.** At `rho0 = 1`, the Kepler identity `|s|^2 + y^2 = r^2|u|^2` (Lagrange)
and `e^2 = 1 - rho |s|^2` give, at `t = 0`,

    (r0 - 1)^2 + y0^2 = e0^2,     e0 = sqrt(1 - |s0|^2) >= 0.                        [CIRC]

Indeed `e^2 = 1 + 2 eps |s|^2 = 1 - rho|s|^2`, and at `rho0 = 1` the vector `(X,Z) = (1 - rho r, ell y)`
has `X^2 + Z^2 = e^2` with `X0 = 1 - r0`, `Z0 = y0`, `ell0 = 1`; its squared modulus is `e0^2`, which
is [CIRC]. (This is the note-89 section 3/4 circle identity, derived not quoted.)

**(4b) Minimum.** The amplitude of `k - 1` is `sqrt((r0-1)^2 + y0^2) = e0`, so on `[0, 2 pi]`,
`k >= 1 - e0`. The point `(cos tau, sin tau) = -(r0-1, y0)/e0` (if `e0 > 0`; if `e0 = 0` then `k = 1`)
exists by F2 and gives `k(tau_m) = 1 - e0`.

**(4c) (3\*).** Set `t_m := t(tau_m)`. Since `tau_m in [0, 2 pi]` and `t` is increasing,
`t_m <= t(2 pi) < 6.53`. And

    r(t_m) = k(tau_m) + delta(tau_m) <= 1 - e0 + 157 lambda  by [DELTA].

So, under H0 (`rho0 = 1`), H1+ (inequality (1) of note 89 at `D`), H2 on `[0,7]`:

    (3*)   there is t_m in [0, 6.53] with  r(t_m) <= 1 - e0 + 157 lambda,  e0 = sqrt(1 - |s0|^2).

**(4d) The d-based contrapositive (3').** Let `d > 0`. If moreover all three gaps stay `>= d` on the
window, then the pair gap `r(t_m) >= d`; with (3*) this gives

    (3')   d <= 1 - sqrt(1 - |s0|^2) + 157 lambda.

No hypothesis on `d` beyond `d > 0` is used: `d` enters only through `r(t_m) >= d`, and `d <= 1/2`
(needed by note 89 (2)) is never used. QED.

## 5. The reverse window

Apply the whole of sections 2 to 4 to the reversed solution `q~(t) = q(-t)`, `Y~(t) = Y(-t)`. It
solves the same Newtonian system (the equations are time-reversible) with data `(q0, -u0, Y0, -V0)`.
It has the same `rho0 = 1` and `|s~0| = |q0 x (-u0)| = |s0|`, so the same `e0`; and `w~0 = -w0`, so
H1+ for the reversed solution is H1- for the original. Hence on `[-7,0]` there is
`t_m in [-6.53, 0]` with `r(t_m) <= 1 - e0 + 157 lambda`. QED.

## 6. The note-95 anchor conversion

**Setting.** A safe prefix `[0,T]` in note-95 units: the pair floor is `1`, `mu = 1`, so
`eps = |u|^2/2 - 1/r`, `w = -eps > 0`, `a = a(t0) = 1/(2w)` the osculating inner axis, `R = |Y|`,
`gamma = m3/(m1+m2)`. Let `t0 in [0,T]` with `[t0, t0 + 7 a^{3/2}]` inside `[0,T]`. Assume at `t0`:

* (h12) (i) `R >= c1/p - 2 C1`; (ii) `eps <= -1/2 + C p^2`; and `p <= c1/(4C1)`, `C p^2 <= 1/4`;
* (floor) all three gaps `>= 1` on `[0,T]`;
* (1) hypothesis (1) of note 89 at `D = R/(2a)` in axis units, with `lambda <= 1/1000`.

**Rescaling to axis units.** Divide lengths by `a`, multiply velocities by `sqrt(a)`, multiply times
by `a^{-3/2}` (mark axis values `ax`). Then `r = a rax`, `R = a Rax`, `|uax|^2 = a |u|^2`,
`|s|^2 = a |sax|^2`, and `gamma` does not change.

**(6a) H0.** `rho_ax = 2/rax - |uax|^2 = (2a/r) - a|u|^2 = a(2/r - |u|^2) = a rho`. Since
`rho = -2 eps = 2w` (definition of `eps`) and `2 a w = 1`, `rho_ax = a * 2w = 1`. So the rescaled
state has `rho = 1`: hypothesis H0 of section 4 holds.

**(6b) Window.** `[t0, t0 + 7 a^{3/2}]` lies in `[0,T]`, so the rescaled solution is classical on
`[0,7]` (H2), with the floor `r >= 1/a` in axis units but, as `(3*)` is d-free, only H2 is needed.

**(6c) D and lambda.** `D = Rax/2 = R/(2a)`, so `lambda = 2 gamma/D^3 = 16 gamma a^3/R^3`. Define

    theta = 157 a lambda = 157 * 16 gamma a^4/R^3 = 2512 gamma a^4/R^3.                 [THETA]

**(6d) Axis in [1/2, 2].** `w = 1/r - |u|^2/2 <= 1/r <= 1` by the floor and `eps < 0`, so
`a = 1/(2w) >= 1/2`. And `w >= 1/2 - C p^2 >= 1/4`, so `a <= 2`.

**(6e) Periapsis floor.** By (3\*) at the rescaled state, `rmax := r_ax(t_m) <= 1 - e0 + 157 lambda`.
The floor gives `rm := a rmax >= 1`. Multiplying (3\*) by `a` and using `[THETA]`:

    a (1 - e0) >= 1 - theta.                                                          [PERI]

**(6f) e = e0 (proved).** In axis units (`mu = 1`) let `A = uax x sax - qax/rax`. In coordinates,
using `u.s = 0` and `(u x s).q = |s|^2`, `|A|^2 = 1 + 2 eps_ax |sax|^2` (checked in the program).
Since `eps_ax = a eps = -a w = -1/2`, this is `|A|^2 = 1 - |sax|^2 = e0^2`. With `e = |A| >= 0` and
`e0 >= 0`, `e = e0`. (Dimensionless, the same number in both units.)

**(6g) Axis and energy floor.** `a e0 >= 0` and [PERI] give `a >= 1 - theta`. Then

    1/2 + theta - w = w (a - 1 + theta) + theta w (2a - 1) >= 0

(all the factors `w, a-1+theta, theta, 2a-1` are `>= 0`), i.e. `eps = -w >= -1/2 - theta`, for
**every** `theta >= 0`; no case split and no smallness of `theta`. (Here `2aw = 1`; the identity is
verified by substitution.)

**(6h) theta <= C0 p^3.** `theta >= 0` since `theta R^3 = 2512 gamma a^4 > 0`. From (i) and
`4 C1 p <= c1`: `p R >= c1 - 2C1 p >= c1 - c1/2 = c1/2`, so `c1^3 <= (2pR)^3 = 8 p^3 R^3`. With
`a <= 2` (`a^4 <= 16`):

    theta c1^3 <= 8 p^3 R^3 * 2512 gamma a^4/R^3 = 8*2512*a^4 gamma p^3 <= 321536 gamma p^3,

with `8*2512*16 = 321536`. Hence `theta <= C0 p^3`, `C0 = 321536 gamma / c1^3`, and also
`eps >= -1/2 - C0 p^3`. QED the anchor conversion.

## 7. Physical periapsis and spin

Restore physical units: `kappa = G(m1+m2)`, current inner axis `a`, periapsis `p = a(1-e)`, current
specific spin `s = q x u`, hit distance `d`, and `d_phys = a d` (the axis unit `d = d_phys/a`).

**(7a) Periapsis.** Multiply (3') by `a` and use `[THETA]`: `a d <= a(1-e0) + 157 a lambda`, i.e.

    p = a(1 - e0) >= d_phys - 2512 gamma a^4/R^3,     157*16 = 2512.                  [PHYS-P]

**(7b) Spin identity at rho = 1.** At `rho = 1`, `e0 = 1 - p/a` (from `a(1-e0) = p`), and
`|s_ax|^2 = 1 - e0^2 = (p/a)(2 - p/a)`. Write `p_ax = p/a`, so `|s_ax|^2 = p_ax(2 - p_ax)`. In
physical units `|s|^2 = kappa a |s_ax|^2` (the factor `kappa a` is the unit conversion of note 89
section 5, proved in the program).

**(7c) Spin inequality, all cases.** Put `c = 157 lambda`, so (3') reads `d <= p_ax + c`. For
`0 <= p_ax <= 1`, `d > 0`, `c >= 0`:

    p_ax(2 - p_ax) - d(2 - d) >= -2 c.

Three cases. (i) `p_ax >= d`: then `d <= p_ax <= 1` gives `2 - p_ax - d >= 2 - 2 p_ax >= 0`, so
the left side is `(p_ax - d)(2 - p_ax - d) >= 0 >= -2c`.
(ii) `p_ax < d` and `2 - p_ax - d >= 0`: left `= (p_ax - d)(2 - p_ax - d) >= (p_ax - d)*2 >= -2c`
since `p_ax - d >= -c` (from `d <= p_ax + c`). (iii) `p_ax < d` and `2 - p_ax - d < 0`: both factors
are `< 0`, so the product is `> 0 >= -2c`. Multiplying by `kappa a` and using
`2c kappa a = 2*157 a kappa lambda = 5024 kappa gamma a^4/R^3`:

    |s|^2 - kappa d_phys (2 - d_phys/a) >= -5024 kappa gamma a^4/R^3.               [PHYS-S]

(Note 89 section 5 writes `d` for `d_phys`; the formula is identical. The factor `2 - (p+d)/a` is
`<= 2` when `p_ax < d` and `>= 0` when `p_ax >= d`, matching the three cases.) QED.

## 8. The window clause and the apoapsis counterexample

It is **false** that `e <= C_e p^2` at every time of a short safe prefix: the apoapsis
counterexample (r3-k7-clock-apoapsis-counterexample) gives `p_n -> 0` with h12 data and `e(0) = 1/2`
exactly at an apoapsis start. This leaf never makes that claim. `(3*)` and `[PERI]` are **windowed**:
the bound is at the single time `t_m` of the minimum of `k` within one turn of the clock, and the
energy floor `(6g)` uses only `e0 >= 0` (not any pointwise eccentricity bound). So the counterexample
is respected: nothing here asserts an all-time eccentricity bound.

## 9. pi < 3.1416 (proved)

`pi = 16 arctan(1/5) - 4 arctan(1/239)` (Machin; proved by the tangent addition formula and
`tan(pi/4) = 1`). For `0 < x < 1`, `arctan x = sum_{n>=0} (-1)^n x^{2n+1}/(2n+1)` is alternating with
decreasing terms, so a partial sum ending on a `+` term is an upper bound and the next-term remainder
bounds the tail. Hence

    arctan(1/5) < 1/5 - 1/(3*5^3) + 1/(5*5^5) - 1/(7*5^7) + 1/(9*5^9),
    arctan(1/239) > 1/239 - 1/(3*239^3).

Numerically (exact rationals in the program): `16 arctan(1/5) - 4 arctan(1/239) < 3.141593` and
`3.141593 < 3.1416`. So `2 pi (1 + 39.2 lambda) < 2 * 3.1416 * (1 + 39.2/1000) = 6.529... < 6.53`.
The program checks `2 * (31416/10000) * (1 + 392/10000) < 653/100` exactly.

## 10. What is not claimed

* Not that 157 or 2512 or 6.53 is sharp; `4 * 39.089664 = 156.358656` also works.
* Not the lower bound on the minimum of note 89 section 4; it is not needed.
* Not that hypothesis (1) holds in any application; that is the consumer's job (h14, h311 supply it).
* Not note 89 (2), its section 3 lifted-angle clock, or its section 5 general `a`-bound. "Close note
  89" is read here as delivering the periapsis floor, the energy floor and the physical periapsis and
  spin inequalities (sections 6, 7), which is exactly the anchor conversion.

## 11. Checks and verdict

`uv run chemlean three_bodies/leaves/h4-k7-clock-direct-anchor-conversion.chem.py`: clean (no
`sorry`, no failing theorem), `--sorries` empty (run in sections 3 and 6 of this leaf's creation;
transcript in the parent handoff). The program checks every scalar step named in the proof above:
the forcing arithmetic, the time bound, the minimum, (3'), `theta = 157 a lam`, the axis floor
`a in [1/2,2]`, the energy floor for every `theta >= 0`, `theta c1^3 <= 321536 gamma p^3`, `e = e0`,
the physical periapsis `2512`, and the spin inequality `5024` with all three cases. Negative
controls: `2511`, `5023`, `D = R/a` (factor 8), and the note-95-unit `D` are rejected.

**Verdict: proved** (complete hand proof; the Newtonian inputs and every calculus and assembly step
are shown in this file; the only joins are the foundational analysis facts F1, F2 and the in-file
`pi` bound F3). **`strict_closed = false`**: the definition of strict closure requires a
second-agent check of the whole argument, which has not been made. All the older named steps
(`sibling_hit_test_star_in_axis_units`, `clock_and_duhamel`, the continuation assembly) are replaced
by proved steps here.

Reproduce: `uv run chemlean three_bodies/leaves/h4-k7-clock-direct-anchor-conversion.chem.py` and the
same with `--sorries`. `uv run ruff check` and `ruff format --check` pass on the program (run on
this file only, as instructed). Not run: the full-repo test suite and the full-repo checks, which
belong to the final judge.
