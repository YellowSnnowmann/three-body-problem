# b4-a-admission-s1-launch-set: the compact launch certificate and the grazing band

Serves node A residual **a-admission-r13** (compact launch / one S1 excursion) of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 2, and resolves the one program sorry
`launches_in_the_grazing_band` of [s1-compact](s1-compact-launch-set-interval-validation.md) by
**typing the band**, not by deciding its fate.
Program: [b4-a-admission-s1-launch-set.chem.py](b4-a-admission-s1-launch-set.chem.py).

## Status

**proved-conditional.** The sufficiency test, the `S^(-3/2)` floor, the exact (radical) test, the
not-necessity example and the band typing are all shown; the flow joins J1–J6, J-escape and J-scale
are **derived by hand in part 0** (they are not re-read from another file). One step is named
`sorry`: the radical sign test (a1/a2) that decides the drifted test boundary. `strict_closed =
false`, because the hand derivations have not had a second-agent check and one named step stands.

What this leaf establishes, and what changed from the first attempt:

1. **Sufficiency, with the energy sign dropped (Theorem A).** The three exact inequalities
   — energy `-2 eps_bar d <= kappa`, spin `|s0| > Delta_s`, margin `(|s0| - Delta_s)^2 > g(d)` —
   certify `r > d` for the whole excursion. The original test also demanded `eps_bar < 0`; that sign
   is **not used** by the gap argument (part 3). Floor uniform in time, of order `S^(-3/2)`; no
   interval integration.
2. **The spin condition and the osculating margin are rational; the drifted margin and the energy
   condition are exact sign tests on rationals and square roots.** The spin condition `|s0| > Delta_s`
   is rational (`s0^2 > Delta_s^2`). The *osculating* margin `s0^2 - g0(d)` and the *osculating* graze
   `|s0|^2 = g0(d)` are **rational** for rational launch data (no radicals). The *drifted* margin
   `(|s0| - Delta_s)^2 > g(d)` and the energy condition `-2 eps_bar d <= kappa` carry
   `Delta_eps = sqrt(Delta_eps^2)`, a square root of a rational, so they are **not** rational
   comparisons: chemlean's bounded sqrt settles every strict case, and the knife-edge equality is the
   one named `sorry` (a1/a2). The first attempt's claim that the *drifted* margin is "a rational sign
   question with no square root" is **wrong**; only the osculating part is rational.
3. **The test is sufficient, not necessary (Theorem B).** An exact rational launch is rejected by the
   test yet its whole (escaping) excursion is safe, because the far body escapes and the drift over
   an escaping leg is `O(S^-2)`.
4. **The band typing is corrected (Theorem C).** The first attempt said "no open test decides the
   band". Its proof only shows it **at a graze**. The precise statement: the exact test refuses the
   whole rejected set; by Theorem A a grazing launch is *never* admitted, so the fate boundary lies
   **inside** the rejected set; but the rejected set also holds launches whose fate is not in doubt
   (deep hits, and safe unbound/escaping launches). So "no open test is sound" holds at the grazes
   (c1-a4), not uniformly on the band.

The program has 22 theorems: 6 rest on nothing but their numbers (the five example checks and the
complementarity fact), 15 on `given` hypotheses (the scalar implications), and 1 on the named
`sorry`.

## 0. Joins and sources

Every join below is **derived here**, so it is a shown step, not a fact read from another file. J1–J4
and J-scale are pure calculus and algebra; J6 rests on the stated setup of `fact_what_is_left`. The
joins taken from another file are J6's `fact_what_is_left` bounds and a1/a2 (part 7).

* **J1 — inner-pair vector calculus (derived, part 2).** With `q = x2 - x1`, `u = q'`, `r = |q|`,
  `kappa = G(m1+m2)`: `q'' = -kappa q/r^3 + T`, so `s = q x u` has `s' = q x T` and
  `eps = |u|^2/2 - kappa/r` has `eps' = u.T`. Also `|s| <= r|u|` and `|u|^2 = 2eps + 2kappa/r`.
* **J2 — tidal bound (derived).** `T = G m3[F(Y - l2 q) - F(Y + l1 q)]`, `F(z) = z/|z|^3`,
  `l1 = m2/M`, `l2 = m1/M`, `Y = x3 - X12`. By the mean value theorem and `|DF(z)| = 2/|z|^3`:
  `|T| <= 2 G m3 r / z^3`, `z` the least distance from body 3 to the segment `x1x2`.
* **J3 — scalar drift (derived).** A vector moving at rate at most `b` moves in all at most `int b`.
* **J4 — pair stays nearest (derived).** Closed-and-open-in-time argument (part 3, Step 1).
* **J6 — the `fact_what_is_left` bounds (derived from its setup).** For `R >= S1`:
  `-3K/(2R^2) <= R'' <= -K/(2R^2)`; nearest gap `<= rho0`; `|v_i| + |v_j| <= vm`. The first two are
  re-derived in part 2 from the pull bound and the far-body spin bound, which `fact_what_is_left`
  proves with a `given`. `|v_i|+|v_j| <= vm` is the middle line of `a_distance_has_a_top_speed`,
  which states only `|r_ij'| <= vm`; read.
* **J-escape — far-body radial energy (derived).** `dE_R/dt = (R'/R)(|Y_tan'|^2 + Y.A_tide)`,
  `E_R = R'^2/2 - K/R`, `Y.A_tide = -R(g - K/R^2)`. During an escape `R' > 0`, the tangential term
  only raises `E_R`, and `|g - K/R^2| <= 6 K rho/R^3` gives a drop of at most
  `int_0^inf |R'| |g - K/R^2| dt = int_S^inf 6 K rho/R^3 dR = 3 K rho/S^2` (part 7). This
  **corrects** the first attempt's claim that `E_R` is "conserved up to the quadrupole".
* **J-scale — flow scaling (derived).** `y(t) = lam x(t / lam^(3/2))` solves Newton (chain rule plus
  the `-2` homogeneity of the Newtonian field); gaps scale by `lam`. The consequence "no open test is
  sound at a graze" is [c1-a4](c1-a4-tangency-class-has-no-open-certificate.md) Theorem 1, re-derived
  here from the scaling.
* **J-a1a2 — the drifted test boundary (read).** `(|s0| - Delta_s)^2 - g(d)` is a rational
  combination of square-free radicals (`sqrt(s0^2)`, `sqrt(Delta_s^2)`, `sqrt(Delta_eps^2)`), decided
  by [a1](a1-sqrt-independence.md), [a2](a2-radical-sign-sound.md). Named `sorry`. The *osculating*
  boundary `s0^2 = g0(d)` is rational and needs no a1/a2.

Sources and read status.

| Source | Status |
| --- | --- |
| `LEAF_B.md` (A, S1 rows), `B-NONH-AUDIT.md` section 2, `leaves/README.md`, `ROUND2.md`, `CONTINUE.md` | read |
| `s1-compact-launch-set-interval-validation.md` and `.chem.py` | read in full |
| `s1-degenerate-torque-and-high-eccentricity.md` | read in full |
| `CORE-c1-drift.md` (incl. sections 4.1–4.5) | read in full |
| `b4-a-admission-launch-chain-grazing.md` and `.chem.py` | read |
| `c1-a4-tangency-class-has-no-open-certificate.md` | read (the scaling law and its Theorem 1) |
| `a1-sqrt-independence.md`, `a2-radical-sign-sound.md` | read (headers; the equality test) |
| `fact_what_is_left.chem.py` | read (sections 0–2: the pull and spin bounds) |
| GMPS, Herman, KAM, McGehee, note 87 | quoted through the sources, **not read**; nothing rests on them |

No float run is used as proof; the printed numbers are exact fractions or chemlean roots with bounds.

## 1. The statement

Fix `G = 1`, rational masses, a rational start, `E < 0`, hit distance `d > 0`. The near pair is
`(1,2)`, the far body `3`. Put `M = m1+m2`, `kappa = G M`, `K = G(m1+m2+m3)`,
`Sigma = G(m1m2+m1m3+m2m3)`, `rho0 = Sigma/|E|`, `rho = 2 rho0`, `Tbar = Sigma/d`,
`vm^2 = 4 Tbar(1/m1 + 1/m2)`, and `S1 = max(8 rho, 2C/K)`, `C = 6 K rho + jm^2`, as in
`fact_what_is_left`. A **launch** is an outward crossing (`R' >= 0`) of a section `R = S`.

For `S >= S1` put `v*^2 = 3K/S`, `Delta_s = 12 G m3 rho^2 v*/(K S)`,
`Delta_eps = 12 G m3 rho vm v*/(K S)`, `eps_bar = eps0 + Delta_eps`, `g(x) = 2 kappa x + 2 eps_bar x^2`.

**The three-condition exact test.** A state is *admitted at `S`* if

1. (energy) `-2 eps_bar d <= kappa`;
2. (spin) `|s0| > Delta_s`;
3. (margin) `(|s0| - Delta_s)^2 > g(d)`.

plus membership in the launch set: `E < 0`, every gap `>= d`, `r12 <= 2 rho0`, `R = S >= S1`,
`R' >= 0`.

**Theorem A (sufficiency).** Let a state be admitted at `S`. Follow it until `R` first returns to
`S`, or for ever if it does not. Then `r12(t) > d` at every such time, `r13, r23 >= 15 rho0 > d`, and
`(1,2)` stays nearest. The drift loss over the excursion is `O(S^(-3/2))`, uniformly in `t`.

## 2. The flow joins, derived

**J1.** With `q = x2 - x1` and `u = q'`: `x2'' = -G m1 q/r^3 - G m3 (x2-x3)/r23^3` and
`x1'' = +G m2 q/r^3 - G m3 (x1-x3)/r13^3`, so `q'' = -kappa q/r^3 + T` with
`T = G m3[(x3-x2)/r23^3 - (x3-x1)/r13^3] = G m3[F(Y - l2 q) - F(Y + l1 q)]` (using
`x2 = X12 + l1 q`, `x1 = X12 - l2 q`, `l1 = m2/M`, `l2 = m1/M`, `Y = x3 - X12`). Then
`s' = q' x u + q x u' = q x (q'' + kappa q/r^3) = q x T`, and
`eps' = u.u' + kappa (q.u)/r^3 = u.(-kappa q/r^3 + T) + kappa(q.u)/r^3 = u.T`. Finally
`|s| = |q x u| <= r|u|` and `|u|^2 = 2eps + 2kappa/r` by the energy. ∎

**J2.** `l1 + l2 = 1`, so `F(Y + l1 q) - F(Y - l2 q)` is the difference of `F` at the two endpoints of
a segment of length `(l1+l2)r = r`. The mean value theorem gives
`|F(Y+l1 q) - F(Y-l2 q)| <= sup |DF| * r`, and `DF(z) = (|z|^2 I - 3 z z^T)/|z|^5` has operator norm
`2/|z|^3` (one eigenvalue `-2/|z|^3`, two of `1/|z|^3`). So `|T| <= 2 G m3 r/z^3`, `z` the least
distance from `Y` to the segment. ∎

**J3.** `|s'| = |q x T| <= r|T|` and `|eps'| = |u.T| <= |u||T|`, so with J2 and `r <= rho`,
`|u| <= vm`: `|s'| <= 3 G m3 rho^2/R^3`, `|eps'| <= 3 G m3 rho vm/R^3` (the `3` from `2(8/7)^3 <= 3`,
Step 4 below). Integrating a vector whose speed is at most `b(t)`: `|s(t)-s0| <= int b`,
`|eps(t)-eps0| <= int b`. ∎

**J4.** While `R >= 8 rho` and `r12 <= 2 rho0`: `r13 >= |Y| - |x1 - X12| = R - l2 r12 >= R - r12 >=
14 rho0 > rho0 >=` (nearest gap, J6), and the same for `r23`. So `(1,2)` is the nearest pair, hence
`r12 <= rho0 < 2 rho0`; the set `{r12 <= 2 rho0}` is closed (continuity) and its complement is open
in `[0,t_f]`, so it is all of `[0,t_f]`. ∎

**J6.** Write the far body's polar acceleration as `R'' = |Y_tan'|^2/R - g`, with `g = -Y''.(Y/R)` the
inward radial pull (`|Y'|^2 - R'^2 = |Y_tan'|^2 = j^2/R^2`). Expanding `Y''` (as in J1) about `Y`
kills the dipole and leaves `g = (K/(m1+m2)) sum_i m_i (R + d_i)/D_i^3` with `|d_i| <= rho` and `D_i`
within `rho` of `R`. The mean value theorem then gives `|g - K/R^2| <= 6 K rho/R^3` for `R >= 8 rho`
(the ratio `(R+rho)/(R-rho)^3 - 1/R^2 <= 6 rho/R^3`, and the reverse bound), and the far-body spin
`satisfies 0 <= j^2 <= jm^2` (its spin `L - L_p` is bounded by `L` and the pair's spin). Hence
`R'' in [-K/R^2 - C/R^3, -K/R^2 + C/R^3]` with `C = 6 K rho + jm^2`, and `R >= S1 = max(8rho, 2C/K)`
gives `C/R^3 <= K/(2R^2)`, i.e. `-3K/(2R^2) <= R'' <= -K/(2R^2)`. The nearest-gap and `|v_i|+|v_j|`
bounds are the ones `fact_what_is_left` states (from `U <= Sigma/r_nearest` and `T <= Tbar`). ∎

## 3. Sufficiency (Theorem A)

Work on `[0, t_f]`, `t_f` the supremum of times with every gap `>= d` and the excursion still on; by
continuity every gap is `>= d` there, so J6 holds on it.

**Step 1 (pair nearest).** J4: `r12 <= rho0 <= rho` throughout, so `r13, r23 >= R - rho >= 15 rho0 >
d` (using `d <= r12(0) <= rho0`).

**Step 2 (radial speeds).** `R >= S >= S1`, so `-3K/(2R^2) <= R'' <= -K/(2R^2)` (J6). Put
`Phi = R'^2/2 - 3K/(2R)`. Going out (`R' >= 0`), `Phi' = R'(R'' + 3K/(2R^2)) >= 0`, so `Phi` never
falls; at a turn this gives `v0^2 <= 3K(1/S - 1/Rmax) <= 3K/S = v*^2`. Coming in, `Phi` never rises
from the turn value `-3K/(2Rmax) <= 0`, so `R'^2 <= 3K/R <= v*^2`. Hence `R'^2 <= v*^2` at every time
of the excursion (and without a turn `v0^2 - R'(t)^2 <= v*^2`).

**Step 3 (integrals; the missing idea).** `v0 - R' - (K/2) int dt/R^2` has rate
`-R'' - K/(2R^2) >= 0`, so it never falls: `int dt/R^2 <= 2W/K`, `W = R'(0) - R'(t)`. With a turn
`W <= v0 + |R'| <= 2 v*`; without a turn `W^2 = v0^2 - R'^2 <= v*^2`. Both give
`int_0^t dt/R^2 <= 4 v*/K`, and while `R >= S`,
`int_0^t dt/R^3 <= (1/S) int dt/R^2 <= 4 v*/(K S)` for **every** `t` of the excursion. Neither the
apogee nor the duration appears.

**Step 4 (tidal pull).** `R >= 8 rho`, `r12 <= rho`, so `z >= R - rho >= 7R/8`; with J2,
`|T| <= 2(8/7)^3 G m3 r/R^3 <= 3 G m3 r/R^3` (`2(8/7)^3 = 1024/343 <= 3`).

**Step 5 (drifts).** J3 with Step 3: `|s(t) - s0| <= Delta_s`, `|eps(t) - eps0| <= Delta_eps`. Then
`eps(t) <= eps_bar`, and (by the spin condition `|s0| > Delta_s`) `|s(t)| >= |s0| - Delta_s > 0`, so
`|s(t)|^2 >= (|s0| - Delta_s)^2 > g(d)`. The comparison is made on the squares, so no sign of `g(d)`
is needed.

**Step 6 (the gap).** By J1, `|s(t)|^2 <= 2 eps(t) r^2 + 2 kappa r <= g(r)`. If `r <= d` then, since
`g'(x) = 2 kappa + 4 eps_bar x >= 2 kappa + 4 eps_bar d >= 0` on `[0,d]` (condition 1), `g(r) <= g(d)
< |s(t)|^2 <= g(r)`, a contradiction. So `r(t) > d`.

**Step 7 (closing).** On `[0,t_f]` every gap is strictly above `d`. If the excursion were still on
after `t_f`, continuity would keep the gaps `>= d` a little longer, contradicting the choice of
`t_f`. So `t_f` ends the excursion or is infinity. ∎

Condition 1 (`-2 eps_bar d <= kappa`) is exactly `g'(d) >= 0`; it replaces the original
`eps_bar < 0 AND 2|eps_bar|d <= kappa`, which is strictly stronger. No theorem is weakened: the floor
conclusion is unchanged and the sign is dropped only after the gap argument is shown not to use it.

## 4. The uniform `S^(-3/2)` floor

`Delta_s^2 S^3 K = 432 (G m3)^2 rho^4` and `Delta_eps^2 S^3 K = 432 (G m3)^2 rho^2 vm^2`, so both
drifts are `O(S^(-3/2))`; and `int dt/R^3 <= 4 sqrt(3)/(sqrt(K) S^(3/2))` (from `v*^2 S = 3K`).

## 5. The margin: rational osculating part, radical drifted part

With `A = |s0|^2 + Delta_s^2 - g(d)`: `(|s0|-Delta_s)^2 - g(d) = A - 2|s0|Delta_s`, so the margin is
positive iff `A > 2|s0|Delta_s`, and squaring (both sides nonnegative) iff `A > 0` and
`A^2 > 4|s0|^2 Delta_s^2` (program: `a_positive_A_dominating_twice_the_root_square_is_above_it`,
`the_margin_difference_factors_through_A`). `|s0|^2` and `Delta_s^2` are rationals, but
`g(d) = g0(d) + 2 Delta_eps d^2` carries `sqrt(Delta_eps^2)`, a square root of a rational, so `A` is
**not** rational and the drifted margin is **not** a rational comparison. The spin condition
`|s0| > Delta_s` is rational (`s0^2 > Delta_s^2`); the energy condition `-2 eps_bar d <= kappa` also
carries `sqrt(Delta_eps^2)`. All three are exact sign tests on rationals and these square roots:
chemlean's bounded sqrt settles every **strict** case (as the example's energy and margin checks
show), and the knife-edge equality `A = 2|s0|Delta_s` is the one named `sorry` (a1/a2, part 6).

**The osculating graze is rational.** The *osculating* graze `|s0|^2 = g0(d)` is a **rational**
equality: for rational launch data `s0^2 = |q x u|^2`, `eps0 = |u|^2/2 - kappa/r12`, so
`g0(d) = 2 kappa d + 2 eps0 d^2` is rational. On the example, `s0^2 - g0(d) = 923139/10^10` exactly
(program: `the_osculating_margin_of_the_example_is_a_rational_number`). Only the *drifted* margin and
boundary carry `sqrt(Delta_eps^2)`, and the drifted boundary is what needs a1/a2 (part 6).

## 6. The band, and its corrected typing (Theorem C)

**The band is the closed complement.** Exactly one of admission (conditions 1–3) and its negation
holds, so the band is the whole complement of the admitted set; the test leaves no launch
unclassified. Admission implies exact osculating clearance (`eps_bar >= eps0`, `(|s0|-Delta_s)^2 <=
|s0|^2`, so `|s0|^2 > g0(d)`); the inclusion is strict (Theorem B).

**What the first attempt got wrong.** It titled section 5 "no open test decides the band" and proved
only that no open test is sound **at a graze**. The band (rejected set) is far larger, and its
elements generally have a decided fate. The corrected statement:

* **The grazes lie inside the rejected set.** By Theorem A an admitted launch keeps **every** gap
  strictly above `d`. So a launch whose excursion reaches a gap `= d` (a graze) is never admitted. At
  the grazing time the spin obeys `|s|^2 <= g(d)` (program:
  `at_a_gap_equal_to_d_the_spin_is_at_most_g_of_d`), so the margin condition fails there too. Hence
  the fate boundary `T_d` is a subset of the rejected set.
* **No open test is sound at a graze (J-scale).** If `x(t)` solves Newton with the fixed masses and
  `G`, then `y(t) = lam x(t/lam^(3/2))` does: writing `tau = lam^(-3/2) t`, `y''(t) = lam^(-2)
  q''(tau)` and the Newtonian field is homogeneous of degree `-2`, so `y''(t) =` the field at `y(t)`.
  Gaps scale by `lam`: `mu(s_lam x) = lam mu(x)`. At a graze (min gap `d`), `lam < 1` hits and
  `lam > 1` stays strictly above `d`, both arbitrarily close to the graze. So no continuous (open)
  test is sound there, and `T_d` has empty interior (this is c1-a4 Theorem 1).
* **The rejected set has no uniform fate.** It contains the grazes, where the fate is undecided by
  any open test (c1-a4); and by Theorem B it contains launches the test rejects yet which are **safe**
  (a decided fate). So "genuinely outside the exact test" is true of the band as a whole only in the
  sense that the test **refuses** it; the *fate* is undecided **at** the grazes, a thin subset, not
  uniformly on the band.

**Why the test is conservative.** The margin threshold is `s0^2 > g(d) + 2|s0|Delta_s - Delta_s^2`
roughly `g(d) + O(S^(-3/2))`. The true safety threshold is `g(d) + (true drift term)`, and the true
drift is at most `Delta_s` (Step 5) but can be an order smaller (Theorem B). The shell between the
two thresholds of width `O(S^(-3/2))` is where safe launches are rejected.

## 7. Non-necessity: an exact launch the test rejects that is safe (Theorem B)

`m1 = m2 = m3 = 1`, `G = 1`, `d = 1/10`, `S = 13000`, pair `q = (1,0)`, `u = (0, 6031/10000)`,
centre at rest; body 3 at `Y = (13000,0)` with outward speed `Vx = 1/20`. Collinear, so every gap and
the energy are rational. The program checks, exactly:

* `E = -0.908388... < 0`; `S1 = 4006.00... <= 13000`; `r12 = 1 <= 2 rho0`; outward; `r13, r23 > 1`
  (`the_example_launch_is_physically_admissible`, rests on its numbers).
* Energy condition holds (`-2 eps_bar d = 0.3635 <= 2`), but `(|s0| - Delta_s)^2 = 0.363304 <=
  g(d) = 0.363654`: rejected on the spin margin alone
  (`..._passes_the_energy_condition_and_fails_the_spin_margin`).
* Osculating pericentre beyond `d`: `s0^2 = 0.363730 > g0(d) = 0.363637`, margin `9.231e-5`, a
  rational number (`..._clears_the_osculating_pericentre`, `..._is_a_rational_number`).
* **The escape (J-escape).** The far body's radial energy `E_R = R'^2/2 - K/R` obeys
  `dE_R/dt = (R'/R)(|Y_tan'|^2 + Y.A_tide)` with `Y.A_tide = -R(g - K/R^2)`. The first term is a
  square (>= 0, only raises `E_R`); the second is the tidal work. While `R' > 0` the escape is
  monotone, so `E_R(t) - E_R(0) >= -int_0^t |R'| |g - K/R^2| dt = -int_S^inf 6 K rho/R^3 dR =
  -3 K rho/S^2 = -3.52e-7`, far below `E_R(0) = Vmin^2/2 = 1.019e-3`. So `E_R > 0` while `R' > 0`,
  and `R'` can never reach `0`: at the first such time `R'^2 = 2(E_R + K/R) > 0`. Hence
  `E_R > 0` for ever. The one-sided drop gives `R'^2 = 2 E_R + 2K/R >= Vmin^2 - 6 K rho/S^2 =
  Vmin'^2`, so `R' >= Vmin' = sqrt(Vmin^2 - 6 K rho/S^2) > 0` (the drop `6 K rho/S^2 = 7.0e-7` is
  far below `Vmin^2 = 2.04e-3`), and `int_0^infinity dt/R^3 <= 1/(2 Vmin' S^2)`. With
  `Vmin'^2 = 0.002037...` the spin drift is at most `3 G m3 rho^2/(2 Vmin' S^2) = 8.578e-6`, below
  the margin `9.231e-5`, and `(|s0| - drift)^2 > g(d)`
  (`..._is_safe_over_its_escaping_excursion`). So the excursion never returns and the pair keeps
  `r > d`. The tangential term only helps, so the first attempt's "conserved up to the quadrupole" is
  replaced by this one-sided bound.

So the exact test rejects a launch whose excursion is certified safe. **The test is sufficient, not
necessary**; the reason is exactly the crude drift `Delta_s`, the worst-case bound for a *returning*
excursion, which an escaping far body does not pay.

## 8. Scope and the H interface

* **One excursion.** Theorems A and B cover a single excursion: until `R` first returns to `S`, or
  the whole final leg. Nothing about the next launch or a chain of trips; that is S2 (re-entry) and M1
  (same pair consecutively).
* **The 195 starts.** They are initial data, not launch states; the test is about a state at a section
  `R = S`, `R' >= 0`. Reaching one needs integrating each orbit to its next outward crossing. So "the
  195 satisfy the test" is **not shown**, nor ruled out.
* **All trips.** A uniform margin across trips is the c1-drift problem, not this leaf. The interface:
  an outside-H theorem needing this certificate supplies a launch state satisfying conditions 1–3 (a
  finite exact check). Nothing here depends on H. If the launch is on the polar band the whole
  excursion is H's `H3/H4` problem; `CORE-c1-drift.md` section 4.3 places the isosceles positives
  inside `Z_delta` (H's domain), and that dependency is left to the H fleet.
* **The band's fate.** Whether a given band launch hits is the c1/DR question; the escaping example is
  true-safe, so the band is not uniformly a hit set. The one named `sorry` is the a1/a2 sign test that
  decides the drifted test boundary (part 5); it is not used by Theorem A or Theorem B.

## 9. Checks

```sh
uv run chemlean three_bodies/leaves/b4-a-admission-s1-launch-set.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-a-admission-s1-launch-set.chem.py
```

Result, recorded exactly:

* `uv run chemlean`: `not finished (22 theorems; resting 1 on sorry, 15 on assumptions)`, no false
  claim.
* `--sorries` lists exactly one: `the_exact_test_boundary_needs_the_multiquadratic_sign_test` (a1/a2).
  The flow joins J1–J6, J-escape and J-scale are now derived in part 0, not listed as sorries.
* `--evidence`: the five example theorems and the complementarity fact rest on nothing but their own
  numbers (6 in all); the scalar implications rest on their `given` assumptions (15); the one named
  step rests on `sorry`.
* Printed example output (exact or chemlean roots with bounds):
  `E = -0.9083881103...`, `S1 = 4006.0026...`, `rho = 6.6051...`, `s0^2 = 0.36372961`,
  `g0(d) = 0.3636372961`, margin `9.23139e-05`, test spin margin `-0.00035016...`, escape
  `Vmin' = 0.0451415...`, escape drift `8.5780e-06`.

`ruff check` and `ruff format --check` pass on this program. The general-theorem `--sorries` was not
run: no file there changed.

## 10. Verdict

- **Theorem A (sufficiency, energy sign dropped): proved-conditional**, on the hand-derived joins
  J1–J6 (part 0/2). The three exact inequalities (energy, spin, margin) certify `r > d` over the
  whole excursion, with a uniform `O(S^(-3/2))` drift and no interval integration. The spin condition
  and the osculating margin are rational; the energy and drifted-margin tests carry
  `sqrt(Delta_eps^2)` and are decided by the radical sign machinery (strict cases by chemlean's
  bounded sqrt, the knife-edge by a1/a2).
- **Theorem B (not necessary): proved for the exact example**, on J-escape. A rejected launch is safe
  over its escaping excursion.
- **Theorem C (the band typing): proved**, on J-scale and J-a1a2: the band is the closed complement;
  the grazes lie inside it (by Theorem A); no open test is sound at a graze; the rest of the band is
  not uniformly undecided.
- **The 195 starts are not shown to satisfy the test; only one excursion is covered.**

No theorem was weakened, no bound widened, no case dropped. The one named `sorry` is a genuine
cross-leaf read (a1/a2). **`strict_closed = false`**: the hand derivations and the named step have not
had a second-agent sound check.
