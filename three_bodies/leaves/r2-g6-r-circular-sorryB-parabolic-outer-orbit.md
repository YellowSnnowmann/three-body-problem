# R2-G6-R. Sorry B of r6: the outer orbit is parabolic, with explicit errors

Serves `g6-r`. Kind: textbook estimate, proved by hand on top of
[r1](r1-parabolic-asymptotics.md). Status: **proved**, with the hand joins
listed below (no step is a sorry). The exact algebra is checked in
[the program](r2-g6-r-circular-sorryB-parabolic-outer-orbit.chem.py)
(8 theorems, `--sorries` lists none). The analysis is by hand.
The result is **stronger** than sorry B as written in r6 (section 5 below).

## Joins made by reading, and sources

- [r1-parabolic-asymptotics.md](r1-parabolic-asymptotics.md), sections 1 to 6:
  **read in full.** I use its bounds (1.1), (2.1), (2.3), (2.4), (3.1), (3.2),
  (4.1), (5.1), (6.1), (6.2). They rest on its hand joins J1 (the constant 6 in
  `||D^2 F||`), J2 (the integrations), J3 (concavity, not used here), J4
  (space). I re-checked J1 alone: for a unit vector `a` with `n.a = x` the
  symmetric form is `-15 x^3 + 9 x`, whose largest absolute value on
  `[-1,1]` is 6, at `x = 1` (the other critical value is `6/sqrt5`). For a symmetric
  trilinear form the norm is the largest value on the diagonal, so 6 stands.
- [r6-forced-eccentricity.md](r6-forced-eccentricity.md), sections 5 to 7:
  **read.** It is where sorry B is stated and used.
- Kepler parabola relation `pi - f = sqrt(2p/R)`: **textbook, quoted only,
  not read in any book.** Nothing rests on it. Section 3 re-derives its leading
  term from the equations, as a check.
- Chazy, Alekseev, Marchal-Saari: **not read.** Nothing rests on them.
- Hand joins in this file (no program checks them):
  (N1) the inequalities and integrations of sections 1 to 4 (this is the whole
  analytic content);
  (N2) the angle: planar `theta` is a continuous lift of `arg Y`; in space the
  direction `e = Y/R` lives on a sphere and `|theta(t)-theta_inf|` means the
  angle between `e(t)` and `e_inf` (arc length bound, same integral);
  (N3) all of r1's joins J1, J2, J4 as inherited.
- The program checks only the identities named in section 6.
- No float run was made. Every number is exact or a bound.

## 0. Setting, and the statement

Same setting as r1. `G = 1`, masses `m1, m2, m3 > 0`, `m = m1 + m2`,
`K = m + m3`, `n = m1 m2/m`, `f = m m3/K`, `P = m1 m2 + m1 m3 + m2 m3`.
Energy `E < 0`, angular momentum `L`. All distances are at least `d > 0` for
`t >= 0`. For `t >= t0` the pair {1,2} is nearest. Outer variable
`Y = x3 - (m1 x1 + m2 x2)/m`, `V = Y'`, `R = |Y|`. **Zero-speed departure** means
`R -> infinity` and `R' -> 0`. Inner variables `q = x2 - x1`, `u = q'`, `r = |q|`.

To avoid a clash with r1: its energy bound `P/|E|` is written `a_P` here (it is
called `a` in r1). The inner osculating semi-major axis is `a_in(t)`, with
`E_in = n|u|^2/2 - m1 m2/r = -m1 m2/(2 a_in)`, and `a_inf = m1 m2/(2|E|)`.

Constants from r1, all depending only on `m1, m2, m3, E, L, d`:
`a_P = P/|E|`, `V0`, `H = (|L| + n a_P V0)/f` (bound on `|h|`, `h = Y x V`),
`C_W = 48 K a_P^2`, `c2 = H^2 + C_W`, `S = max(1, 2 a_P, 2 c2/K)`,
`c_h` with `|h(t) - h_inf| <= c_h R^(-3/2)` (r1 (6.2): `c_h = (n/f) 16 m3 a_P^2 c_J`,
`c_J = (2/3) sqrt(2/(3K))`).
Also `t1` is a time after which `R >= S` (the only orbit-dependent datum).

**Theorem (sorry B).** Under the setting, for all `t >= t1` (so `R >= S` at `t` and at
every later time; this is needed, since the first integral in `R` runs over all later
times, and a time with `R(t) >= S` before the last dip below `S` is not covered), uniformly in the
inner phase, with the full inner multipole content (the quadrupole, the octupole and
all higher terms are inside the remainder `W` of (2.1), no truncation):

- **(B1)** `R' > 0`, and `|R R'^2 - 2K| <= c2/R`. So
  `R'^2 = (2K/R)(1 + delta)`, `|delta| <= c2/(2K R) <= 1/4`.
- **(B2)** `R(t) = (9K/2)^(1/3) t^(2/3) (1 + O(1/R))`, precisely
  `|R^(3/2) - A0 t| <= c_g t^(1/3)` for `t >= 1`, `A0 = (3/2) sqrt(2K)`.
  `c_g` also depends on `t1` and `R(t1)` (shifting time shifts a constant).
- **(B3)** The direction converges: `theta_inf` exists, and
  `|theta(t) - theta_inf| <= 2 H sqrt(2/(3K)) R^(-1/2)`. More exactly
  `theta_inf - theta(t) = h_inf sqrt(2/K) R^(-1/2) + rho`, `|rho| <= c_theta R^(-3/2)`,
  with `c_theta = c_h sqrt(2/(3K))/2 + H c2/(3 K sqrt(2K))`.
- **(B4)** `|a_in(t) - a_inf|/a_inf <= (2 c5/|E|) R^(-3)`, for `R` with
  `c5 R^(-3) <= |E|/2`, where `c5 = f sqrt2 C_W/3 + 8 m m3 a_P^2`. This is **R^(-3)**,
  better than the asked `R^(-3/2)` (which follows for `R >= 1`).

None of this was false. One thing is ill-posed if read loosely: if the departure has
positive final speed (`R' -> v_inf > 0`), (B1) fails. The hypothesis `R' -> 0` is
used and cannot be dropped. And (B3) is an `O(R^(-1/2))` statement that is sharp
whenever `h_inf != 0`; if `h_inf = 0` the true order is `R^(-3/2)`.

## 1. (B1): the speed law

This is r1 section 3, re-read. In outline: write `Y = R e`. Then
`R'' = -K/R^2 + h^2/R^3 + e.W` with `|W| <= C_W/R^4` (r1 (2.1): the dipole
cancels, the Taylor remainder of `F(x) = x/|x|^3` is bounded by `||D^2 F|| <= 6/|x|^4`
on points of length at least `R/2`, valid for every inner phase because
`|z| <= r <= a_P`). With `|h| <= H`:
`|R'' + K/R^2| <= H^2/R^3 + C_W/R^4 <= K/(2R^2)` for `R >= S`.
So `R'' < 0`, and `R' > 0` eventually (else `R'` has a negative limit, but `R' -> 0`).
Using `R` as clock and `v(R)^2 = -2 int_R^inf R'' d rho`:
`v^2 = 2K/R + vartheta`, `|vartheta| <= H^2/R^2 + 2 C_W/(3 R^3) <= c2/R^2`.
Multiply by `R`: `|R v^2 - 2K| <= c2/R`. For `R >= S`, `c2/R <= K/2`, so
`|delta| <= 1/4` and `3K/(2R) <= v^2 <= 5K/(2R)`. That is (B1).

Useful form (B1'): since `|(1+x)^(-1/2) - 1| <= |x|` for `|x| <= 1/4`
(the derivative is at most `(1/2)(3/4)^(-3/2) < 1`),

    | 1/v - sqrt(R/(2K)) | <= sqrt(R/(2K)) c2/(2K R) = c2/(2K sqrt(2K)) R^(-1/2).     (1.1)

Also the crude `1/v <= sqrt(2R/(3K))`. Only `h^2/R^2`
(the centrifugal term, relative `1/R`) and `W` enter. The
inner back-reaction is in `W`, of order `R^-4` against Kepler `R^-2`: relative `R^-2`.
That is why the correction is `O(1/R)` and not `O(R^(-1/2))` as r6 wrote.

## 2. (B2): the time law

This is r1 section 4. With `g = R^(3/2)`: `g' = (3/2) sqrt(R v^2) = (3/2) sqrt(2K + eta)`
where `R v^2 = 2K + eta`, `|eta| <= c2/R`. Since `|sqrt(x+y) - sqrt x| <= |y|/sqrt x`,

    | g' - A0 | <= (3/2) c2 /(R sqrt(2K)) =: b/R,    A0 = (3/2) sqrt(2K) , A0^2 = 9K/2.

(The program checks `A0^2 = 9K/2` in r1, and that `b/R <= A0/4`.) So `g' >= (3/4) A0` and
`R(s) >= ((3/4) A0 (s - t1))^(2/3)`. Hence for `t >= 1`

    int_{t1}^t ds/R <= (t* - t1)/S + 3 ((3/4)A0)^(-2/3) (t - t1)^(1/3),

where `t*` is the time at which that lower bound reaches `S`. Integrating `g'`:
`g(t) = A0 t + O(t^(1/3))`, so `g/(A0 t) = 1 + O(t^(-2/3))`. Raising to the power
`2/3` (`|(1+x)^(2/3) - 1| <= |x|` for `x >= -1/2`) gives
`R = (A0 t)^(2/3)(1 + O(t^(-2/3)))`, and `(A0)^(2/3) = (9K/2)^(1/3)`.
Since also `g <= g(t1) + (5/4) A0 t`, one has `R <= C t^(2/3)`, so
`t^(-2/3) <= C'/R`: the relative error is `O(1/R)`. That is (B2).

## 3. (B3): the direction of the outer vector

By program theorem 2, `|e'|^2 = h^2/R^4`, and by theorem 3, `theta' = h/R^2` in the
plane. So the direction turns at speed at most `H/R^2`. Using `R` as clock and the
crude `1/v`:

    int_t^inf |h|/R^2 ds = int_R^inf |h| d rho/(rho^2 v) <= H sqrt(2/(3K)) int_R^inf rho^(-3/2) d rho
                         = 2 H sqrt(2/(3K)) R^(-1/2).

(`int rho^(-3/2) = 2 R^(-1/2)`, program theorem 7.) The integral over `[t, inf)`
converges, so `theta(t)` is Cauchy and `theta_inf` exists; the bound is the first part
of (B3). This is a bound uniform in the inner phase: `h` enters only through `|h| <= H`.

**Leading term.** By r1 (6.2) `|h - h_inf| <= c_h R^(-3/2)`. Write

    h/(rho^2 v) = h_inf rho^(-3/2)/sqrt(2K) + err,
    |err| <= c_h sqrt(2/(3K)) rho^(-3) + H c2/(2K sqrt(2K)) rho^(-5/2),

the first from `|h - h_inf|` with the crude `1/v`, the second from `|h_inf| <= H`
and (1.1). Integrating from `R` to infinity (`int rho^(-3) = R^(-2)/2`,
`int rho^(-5/2) = (2/3) R^(-3/2)`, and `R^(-2) <= R^(-3/2)` as `R >= 1`):

    theta_inf - theta(t) = 2 h_inf R^(-1/2)/sqrt(2K) + rho,   |rho| <= c_theta R^(-3/2).

And `2/sqrt(2K) = sqrt(2/K)` (program theorem 6, on squares). This is (B3).

**Check against the textbook.** For the exact parabola with spin `h` the semi-latus
rectum is `p = h^2/K`, so `pi - f = sqrt(2p/R) = |h| sqrt(2/K) R^(-1/2)`. This is
the leading term above with `h_inf` in place of `h`. The inner back-reaction
changes the angle only inside `rho` (order `R^(-3/2)`) and through `h -> h_inf`.
So the textbook relation holds with relative error `O(1/R)` when `h_inf != 0`.

In space `e(t)` is on the unit sphere; the angle between `e(t)` and `e_inf` is at most
the arc length `int |e'| ds`, and the same bound holds (join N2). The leading-term
refinement in space needs the plane of the outer orbit to converge, which holds since
`Y x V -> h_inf` as a vector (r1 (6.2) is vectorial, join J4); I only claim
the first, crude bound in space.

## 4. (B4): the inner semi-major axis

The outer Kepler energy `eps = |V|^2/2 - K/R` obeys `eps' = V.W` exactly (program
theorem 1: the Kepler part cancels, `W` is the tidal remainder). By r1 (5.1)
`eps -> 0`. For `R >= S` we have `R K >= 2 H^2` (since `S >= 2c2/K >= 2H^2/K`), so
`H^2/R^2 <= K/(2R)` (program theorem 4) and `|V|^2 = v^2 + h^2/R^2 <= 3K/R`. So

    |eps(t)| <= int_t^inf |V||W| ds <= sqrt(3K) C_W int_R^inf rho^(-9/2) d rho/v
             <= sqrt(3K) C_W sqrt(2/(3K)) int_R^inf rho^(-4) d rho = (sqrt2/3) C_W R^(-3).

(The product of the two square roots has square 2, program theorem 5.) r1 had only
`R^(-2)` here, because it did not use `eps' = V.W`. Now the exact split (2.4),
`E = E_in + f eps - Phi`, with `|Phi| <= 8 m m3 a_P^2/R^3` (r1 (2.3)), gives

    |E_in - E| <= f |eps| + |Phi| <= c5 R^(-3).

For `c5 R^(-3) <= |E|/2` we have `|E_in| >= |E|/2`, `E_in < 0`, and
`a_in = m1 m2/(2|E_in|)`, `a_inf = m1 m2/(2|E|)`, so
`|a_in - a_inf|/a_inf = ||E| - |E_in||/|E_in| <= 2|E - E_in|/|E| <= (2 c5/|E|) R^(-3)`
(program theorem 8). That is (B4). Only large `R` is claimed.

The order `R^(-3)` is that of the quadrupole energy `Phi`. I do not prove it is sharp,
but no better power can come from this energy argument since `Phi` itself is `R^-3`.
The claim in r6 (table) "relative `R^(-3/2)` crude, sorry A" is therefore **true, and can be sharpened to `R^(-3)`**: it follows from the energy split alone and needs no averaging.
r6's sorry A is not needed for the semi-major axis.

## 5. What this gives r6, and what it does not

Sorry B in r6 section 7 reads: "`theta = theta_inf + O(R^(-1/2))`, `R(t)` as given, and
the inner back-reaction on `Y` only changes the main term by relative `O(R^(-1/2))`."
All three parts are proved, the third in the stronger form `O(1/R)` (B1, B2).

**The tail integral of r6 section 5.** Let
`F(t) = int_t^inf R(s)^(-4) e^(i theta(s)) ds`. Then
`F = e^(i theta_inf) (sqrt2/(5 sqrtK)) R^(-5/2) (1 + O(R^(-1/2)))`, with an
explicit constant. Proof by hand (join N1): change the clock to `R`. First
`int_R^inf rho^(-4)/v d rho`: by (1.1) it equals
`(2K)^(-1/2) int rho^(-7/2) + err` with `|err| <= c2/(2K sqrt(2K)) int rho^(-9/2)
= c2/(7K sqrt(2K)) R^(-7/2)`, and `int_R^inf rho^(-7/2) = (2/5) R^(-5/2)` (program theorem 7).
So it is `(2/5)(2K)^(-1/2) R^(-5/2)(1 + O(1/R))`, and `(2/5)/sqrt(2K) = sqrt2/(5 sqrtK)`.
Second, `|e^(i theta) - e^(i theta_inf)| <= |theta - theta_inf| <= c R^(-1/2)` by (B3), so the
phase changes the integral by at most
`c sqrt(2/(3K)) int_R^inf rho^(-4) d rho = (c/3) sqrt(2/(3K)) R^(-3)`: relative `R^(-1/2)`.
The two together give the claim. By (B3) the phase error is of order `h_inf sqrt(2/K) R^(-1/2)`, so the relative
`R^(-1/2)` is genuinely there when `h_inf != 0`; its exact coefficient is not computed. So the constant
`C^2 = (9/128)(m1 - m2)^2 m3^2/(m^3 (m + m3))` of (5.1) is not formal on the outer side: its
inputs `R'^2 = 2K/R` and the limit direction `e^(i theta_inf)` are now shown.

**What is not shown here (stays in r6).**
- Sorry A: the averaging remainder of the inner variables (the Gronwall closure,
  oscillating terms, second-order quadrupole). B supplies the clock and direction
  that A's integrals use; it does not close A.
- Sorry C and the spatial sharpness of r6 section 6.
- The nonvanishing of the secular source `E_inf != 0` case; r1 gives the limit
  vector `E_inf` exists and `|E - E_inf| = O(R^(-3/2))`, nothing more.
- Existence of any orbit with these properties (the departure set); r1 and this file
  are conditional on the departure existing.
- In space, only the crude (B3) is claimed (section 3).

## 6. What the program checks

`uv run chemlean three_bodies/leaves/r2-g6-r-circular-sorryB-parabolic-outer-orbit.chem.py`
passes 8 theorems, all "resting on assumptions" (they use their `given` conditions):

1. `eps' = V.W` (the outer energy rate);
2. `|e'|^2 = h^2/R^4` (direction speed);
3. `d/dt atan(y2/y1) = (y1 v2 - y2 v1)/(y1^2 + y2^2)`;
4. `R K >= 2H^2` gives `H^2/R^2 <= K/(2R)`;
5. `(3K)(2/(3K)) = 2` (product of the squares in section 4);
6. `4/(2K) = 2/K` (the angle constant, section 3);
7. the antiderivatives `2R^(-1/2)` and `(2/5)R^(-5/2)` (by `x = sqrt R`, `d/dR = (1/(2x)) d/dx`);
8. `(a - a_inf)/a_inf = (E - E_in)/E_in` and `1/E_in <= 2/E` when `2E_in >= E`.

`--sorries` lists none. Square roots are checked only through their squares because
`sqrt` is not exact in chemlean. Not checked by program: all inequalities and
integrals (N1), the angle lift (N2), r1's joins.

## 7. Summary of corrections

1. The back-reaction on the speed is relative `O(1/R)`, not `O(R^(-1/2))`.
2. `a_in` converges at `R^(-3)` relative, not only `R^(-3/2)`, and without averaging.
3. `theta` has a computable leading term `h_inf sqrt(2/K) R^(-1/2)`; the textbook
   Kepler relation is right to relative `O(1/R)`, when `h_inf != 0`.
4. The hypothesis `R' -> 0` cannot be dropped; the time-law constant depends on the orbit
   through `t1`, as in r1.
