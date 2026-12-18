# f3-pair-tail-integrals: how far a loose pair's spin and energy can drift

Status: **proved-conditional**, with one correction. The energy bound is proved, up to the hand
joins below. For u > 0 the spin bound as stated is **vacuous, not false**: its integral diverges, so
it reads `c >= -infinity`. The claim "each integral converges" is what is false. Finite-horizon
statements are in section 4.

Checked by `f3-pair-tail-integrals.totum.py` (`uv run totum <file>`): the algebra of the
primitives, the closed form, the strict bootstrap inequality, the envelope comparison, the
divergence inequality, and an exact example; since 2026-12-17 also the two rates and the tidal
bound; since 2026-12-18 also the integration of the rate bounds and the bootstrap, by `lasts`
(section 7). No named sorry stays (section 6).

## Joins made by reading (no program checks them)

1. **Tidal bound** `|f| <= 2 m3 r / (R - r)^3`. Since 2026-12-17 checked in pieces (section 2,
   "Checked tidal bound"), with no mean value inequality. Read (J-tide): the scalar core
   `the_tide_bound_from_lemma_t_and_the_far_gaps` is used with `X = |F(e) - F(g)|^2`, `a = |e|`,
   `b = |g|`, `dd = R - r`, `cc = r^2`, `mm = m3`, and its givens are the checked claims of the
   vector pieces, with `dd > 0` from `r < R` and `X, cc >= 0` as squares of sizes;
   `|f| = m3 |F(e) - F(g)|` is `|k l| = k |l|` (checked for every vector) with `k = m3`,
   `l = F(g) - F(e)`; and `e = x1 - x3`, `g = x2 - x3` (the identities are checked;
   `|x3 - c| = |m1 e + m2 g| / M` by `|k l| = k |l|` at `k = 1/M` and `|-l| = |l|`).
2. **Rates.** For L = x cross x': `|L|' <= r |f|`, and `h' <= |x'| |f|`. Derived by hand in section 2.
   Since 2026-12-17 both are checked by program (section 2). Read: that the `f` of the checked
   theorems is the tide (they hold for every vector `f`), that `d|L|/dt` is taken where `L != 0`,
   and that through `L = 0` the integrated form uses `|L'| <= r |f|` and that the norm is
   1-Lipschitz (join 3). Since 2026-12-18 the smoothed size `sqrt(|L|^2 + eps^2)`, which has a
   rate where `L = 0` too, replaces that reading (section 7, join 5).
3. Calculus steps: mean value inequality for a vector field, the fundamental theorem of calculus
   for the primitives that the program checks as identities, and the open-closed (continuity)
   argument in section 5. Since 2026-12-18 these are checked by `lasts` (section 7), which is
   that integration and that open-closed step; the mean value inequality is not used (join 1).
4. Pair centre c is the mass centre of the pair, so each pair body is within r of c, and so is
   every point of the segment between them.
5. **J-drift** (2026-12-18). The `lasts` theorems of section 7 speak of plain numbers. Read:
   along the pair's motion from t0 (`t = tau`), `h` is the pair's energy and `hdot` its rate,
   `sp = |x'|`, `fn = |f|`, `rr = r`, `gap = R - r`; `c = sqrt(|L|^2 + eps^2)` for an `eps > 0`
   and `cdot` its rate. They move without a jump, and the rate of each along the motion is its
   `change` along the pair equation (the chain rule), which the checked rates bound by `sp fn`
   and by `-rr fn`. The tidal bound (checked; `r < R`, as `R - r >= D0 + d t > 0`) with H1, H2
   gives the envelope; the definition of `h` with H3 gives `sp^2 <= 2 (h + M/rmin)`
   (`Mr = M/rmin`). `K`, `Q` are the formulas of `the_budget_beats_the_bound`,
   `W = sqrt(2 (a + Q))`, and that theorem gives the given `K W < Q`; `tail(0) = K` and
   `Q > 0` are checked; `h = h0`, `c = c0` name the start; `B(0) = 0` is plain algebra. Then
   `|L| >= c - eps >= c0 - B(t) - eps
   >= |L0| - B(t) - eps` for every `eps > 0`, so `|L| >= |L0| - B(t)`. And `B(t1) <= B(T)` for
   `0 <= t1 <= T` is the spin theorem at the still motion from `t = t1` (`c = c0 - B(t1)`,
   `cdot = 0`, `rr = fn = 0`). Instantiation and logic only.

## Sources, and whether they were read

- Brouwer and Clemence, *Methods of Celestial Mechanics*: **not read, only named in the task text.**
  Nothing here rests on it.
- `three_bodies/for_ever_parting.totum.py`, `tree_escapes_sooner.totum.py`: **not read** for this
  leaf. The task names them as the place the rates are used and not shown.
- `LEAF_B.md`: read (the F3 entry only).

## 1. Setting

G = 1, so m3 stands for G m3. Pair bodies 1, 2, relative vector x = x1 - x2, r = |x|, M = m1 + m2.
Leaver 3, R = distance from x3 to the pair centre. For tau = t - t0 >= 0:

- H1: `r(t) <= A + u tau`, with A > 0, u >= 0.
- H2: `R(t) >= R0 + w tau`, with `u < w` and `R0 > A`.
- H3: `r(t) >= rmin > 0` for all t >= t0. **Added hypothesis.** The task uses it for the speed
  bound (`g / r_min`) but does not state it. It is not implied by H1 and H2.

Put D0 = R0 - A > 0 and d = w - u > 0. Then `R - r >= D0 + d tau > 0`.

The pair equation is `x'' = -M x / r^3 + f`, with
`f = -m3 [ F(x1 - x3) - F(x2 - x3) ]`, F(z) = z/|z|^3.

## 2. The two rate bounds (hand proofs)

**Tidal bound.** Points z on the segment from x1 - x3 to x2 - x3 are x3-to-point vectors of
points of the segment x1x2. Each such point is within r of c (join 4), so `|z| >= R - r`. The
derivative of F is `(I - 3 n n^T)/|z|^3`, with eigenvalues 1 and -2 over |z|^3, so its norm is
`2/|z|^3 <= 2/(R - r)^3`. The mean value inequality and `|x1 - x2| = r` give

    |f| <= 2 m3 r / (R - r)^3.

**Spin.** The central term is parallel to x, so `L' = x cross f` and `|L'| <= r |f|`.
Then `c = |L|` satisfies `c(t) >= c0 - integral r |f|`, since the norm is 1-Lipschitz.
Combined: `c(t) >= c0 - 2 m3 integral r^2/(R - r)^3`.

**Energy.** For `h = |x'|^2/2 - M/r`, the central terms cancel and `h' = x' . f <= |x'| |f|`.
Also `|x'|^2 = 2 (h + M/r)`.

**Checked since 2026-12-17.** The spin rate and the energy rate are checked by program, for every
place, velocity and positive mass in space and every vector `f`, along the pair equation written
as rates for `change` (as the site piece `02-pair-tail-tide-and-rates` states them):
`the_spin_turns_only_by_the_tide` (`L' = x cross f`, each axis),
`the_spin_grows_no_faster_than_r_times_the_tide` (where `L != 0`, `d|L|/dt <= r |f|`, from
`|L| d|L|/dt = L . L'`, Cauchy and Schwarz, and `|x cross f| <= r |f|`), and
`the_energy_changes_at_the_speed_times_the_tide` (`h' = x' . f <= |x'| |f|`).

**Checked tidal bound (2026-12-17).** No mean value inequality is needed. Write `e = x1 - x3`,
`g = x2 - x3`, `A = |e|`, `B = |g|`. Then `x1 - x2 = e - g`, `c - x3 = (m1 e + m2 g)/M`, and
`f = -m3 [F(e) - F(g)]` (`the_places_enter_the_tide_only_through_the_two_gaps_from_the_far_body`).
`e = (m1 e + m2 g)/M + (m2/M)(e - g)`, so `A >= R - (m2/M) r >= R - r`, and the same for `B`
(the triangle inequality, as in p3-strict-limit-clearance); so `r < R` puts the far body apart
from both. `A^4 B^4 |F(e) - F(g)|^2 = A^4 + B^4 - A B (A^2 + B^2 - r^2)`, which Lemma T of
s2-compact-spin-bootstrap (`lemma_t_squared`, used, not edited) bounds by `r^2 (A + B)^2`, as
`r^2 >= (A - B)^2`. For `A, B >= D = R - r > 0`, `(A + B) D^3 <= 2 A^2 B^2`, so
`(A + B)^2 D^6 <= 4 A^4 B^4`, `|F(e) - F(g)|^2 D^6 <= 4 r^2`, and `|f| <= 2 m3 r/(R - r)^3`.
Each step is checked for every pair of vectors and all masses above 0; the scalar steps are
stated on plain numbers and joined to the vector ones by reading (J-tide, join 1). Fitting the
scalar core to the vector formulas in one `show` ran for more than 5 minutes in totum 0.6.0, so
that join is read.

**On the task's form.** The task writes `r/(R - r)^2` for the spin integrand. That is a valid
but cruder bound (from `|f| <= 2 m3/(R - r)^2`). It has the same log divergence for u > 0. The
sharp tidal integrand is `r^2/(R - r)^3`. The energy integrand `r/(R - r)^3` is as the task has it.

## 3. The envelope

If `0 < r <= rho` and `R - r >= dd > 0` then `r/(R - r)^3 <= rho/dd^3` (checked in the program).
So with rho = A + u tau and dd = D0 + d tau, the integrands are at most

    energy:  2 m3 (A + u tau) / (D0 + d tau)^3
    spin:    2 m3 (A + u tau)^2 / (D0 + d tau)^3

Substitute s = D0 + d tau. Then `A + u tau = al + be s` with be = u/d and al = A - u D0/d
(checked in the program).

## 4. The integrals

**Energy (converges, closed form).** With `P(tau) = -(al/(2 s^2) + be/s)/d`, the program checks
`P' = (A + u tau)/s^3` as an identity of fractions. So

    K := 2 m3 integral_0^inf (A + u tau)/(D0 + d tau)^3 dtau
       = m3 ( A/(d D0^2) + u/(d^2 D0) )  = m3/(d D0) * ( A/D0 + u/d ).

Example (exact): m3 = 1, A = 1, u = 1/10, R0 = 5, w = 1/2 gives D0 = 4, d = 2/5, K = 5/16.
K has the unit of a speed. The tail from a later time t1 is the same formula with A replaced
by A + u (t1 - t0) and R0 by R0 + w (t1 - t0) (so D0 grows by d (t1 - t0)).

**Spin, u = 0 (converges).** `integral_0^inf A^2/(D0 + d tau)^3 = A^2/(2 d D0^2)`, so

    c(t) >= c0 - m3 A^2 / (d D0^2)     for all t >= t0.

**Spin, u > 0 (the claim as stated is false).** For tau >= D0/d the envelope is at least
`2 m3 u^2/(8 d^3 tau)` (checked in the program), a harmonic tail. So **the bound integral
diverges** and gives no control of the total spin drift. This is only a fact about the bound.
It is likely sharp in order: a pair whose size grows like t has a tidal torque of order 1/t,
and I have not shown that the true drift is bounded, nor that it is not.
**Corrected statement (finite horizon; checked since 2026-12-18, section 7).** For T >= 0, with
S = D0 + d T, al, be as above,

    c(t) >= c0 - (2 m3/d) [ al^2 (1/(2 D0^2) - 1/(2 S^2)) + 2 al be (1/D0 - 1/S) + be^2 ln(S/D0) ]

for t0 <= t <= t0 + T. (Primitive of `(al + be s)^2/s^3` is `-al^2/(2 s^2) - 2 al be/s + be^2 ln s`; the
derivative step is a hand join, not run in totum.) Use `ln y <= y - 1` for a rational bound.
The growth is `~ (2 m3 u^2/d^3) ln T`: logarithmic.

## 5. The energy bound including the speed

Let a = h0 + M/rmin (so `a >= v0^2/2 > 0` if r0 >= rmin), and let sv > 0 be any number with
`sv^2 >= 2a` (sv > 0 is needed for strictness when a = 0), e.g. an upper bound for sqrt(2a). Put

    Q = K sv + 2 K^2.

**Claim.** `h(t) <= h0 + Q` and `|x'(t)|^2 <= 2 (a + Q)` for all t >= t0.

**Proof.** The program checks `Q^2 - 2 K^2 (a + Q) = 2 K^3 sv + K^2 (sv^2 - 2a) > 0`, so
`K sqrt(2(a + Q)) < Q`. Let J be the set of t where `h <= h0 + Q` on [t0, t]. It holds at t0
(Q > 0). On J, `|x'|^2 = 2(h + M/r) <= 2(a + Q)` (H3). Then
`h(t) - h0 <= integral |x'||f| <= sqrt(2(a + Q)) K < Q`. The strict inequality shows J is open
and closed (continuity of h), so J is everything. QED up to join 3.

So **p-style number: `h_inf - h0 <= q := K sv + 2K^2`**, and the speed is at most `sqrt(2(a + q))`.
If H3 is replaced by the bound r >= rmin only after a finite time, shift t0.

## 6. What is and is not shown

Shown by program (exact, on unknowns): affine rewrite, both primitives' derivative identities
(as fractions), the energy closed form, the strict bootstrap inequality, the envelope comparison,
the harmonic lower bound, the example K = 5/16, (since 2026-12-17) the spin and energy rates
of section 2, and (since 2026-12-18) the drift of section 7.

Named sorries (`--sorries`): none since 2026-12-18. Until then
`the_integral_of_the_bound_bounds_the_drift` was one ("integration of differential inequalities
and the open-closed bootstrap step"); it now calls the checked theorems of section 7.

Closed on 2026-12-17: `the_tidal_bound` (section 2, "Checked tidal bound"). Before that day the
sorry was `the_tidal_bound_and_the_spin_and_energy_rates`, for the tidal bound and both rates;
the rates were checked first, and that theorem calls the four pieces.

Not shown: any lower bound for the true drift. Whether a loose pair's true spin drift is bounded
is not settled here. (The spin primitive with `ln` for u > 0 is checked since 2026-12-18: `lasts`
works out its rate, section 7.)

## Verdict

- Energy: checked on H1, H2, H3, with the joins J-tide (1) and J-drift (5). Explicit:
  `q = K sv + 2K^2`, `K = m3 (A/D0^2 + u/(d D0))/d`.
- Spin: checked on H1, H2, with the same joins: `|L| >= |L0| - B(t)` for every t and every
  `u >= 0`; for u = 0 `c >= c0 - m3 A^2/(d D0^2)` for all time; for u > 0 the log bound on a
  finite horizon. "Each integral converges" is **false** for the spin when u > 0. A limit for
  the spin of a growing pair needs a different argument (e.g. averaging of the torque).

## 7. The drift along the motion, checked (2026-12-18)

`lasts` checks the integration of section 4 and the bootstrap of section 5: a claim whose rate is
never below 0 never falls, and no first moment at which an `always` claim fails exists (its
docstring). Plain numbers, G = 1, `t = tau`, `s = D0 + d t`.

- **Energy** (`the_energy_stays_below_its_start_plus_q`). At every moment `h' = hdot <= sp fn`,
  `fn s^3 <= 2 m3 (A + u t)` and `sp^2 <= 2 (h + Mr)`; and `K W < Q`, `W^2 = 2 (h0 + Mr + Q)`.
  Then `h <= h0 + W (K - tail(t)) < h0 + Q` and `sp^2 <= 2 (a + Q)` at every later time, with
  `tail(t) = m3 (A + u D0/d + 2 u t)/(d s^2)`, the energy tail from t on: `tail(0) = K`, and its
  rate is `-2 m3 (A + u t)/s^3`.
- **Spin** (`the_spin_size_drifts_by_at_most_its_budget`). For every `eps > 0`,
  `c = sqrt(|L|^2 + eps^2)` has `c' >= -r |f|` (`the_smoothed_spin_size_falls_no_faster_than_r_times_the_tide`,
  checked along the pair equation). With `r <= A + u t` and the envelope, `c >= c0 - B(t)`,
  `B(t) = (2 m3/d) [al^2 (1/(2 D0^2) - 1/(2 s^2)) + 2 al be (1/D0 - 1/s) + be^2 (ln s - ln D0)]`,
  for every `u >= 0`. As `|L| >= c - eps` and `c0 >= |L0|`, `|L| >= |L0| - B(t)`.
- **u = 0:** `B(t) <= m3 A^2/(d D0^2)`, section 4's bound for all time. **u > 0:** B grows with
  t, so on `[0, T]`, `|L| >= |L0| - B(T)`: section 4's finite-horizon bound. That B grows is the
  spin theorem itself, at the still motion that starts at `t = t1` with `c = c0 - B(t1)`,
  `cdot = 0`, `rr = fn = 0`: it gives `B(T) >= B(t1)` (join 5). (`increases` passes the prover
  here but `--proofs` refuses it, as it finds no value of the logs at the ends; so it is not used.)
- **Pieces:** `the_tide_envelope_at_each_moment` (tidal bound, H1, H2),
  `the_speed_is_bounded_by_the_energy_and_the_floor` (H3), `the_budget_beats_the_bound`
  (`K W < Q`), `the_energy_bootstrap_holds_at_the_start` (`tail(0) = K`, `Q > 0`, `a >= 0` at a
  start with `r0 >= rmin`), `the_smoothed_size_is_within_eps_of_the_size`,
  `a_bound_with_every_slack_holds_with_none`. The reading is join 5 (J-drift).
