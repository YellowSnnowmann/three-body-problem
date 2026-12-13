# b4-s2-tail-b4-finite-window-admission

Serves core problem c5-s2tail, strategy B, and residual `s2-tail-r15`. Kind: reduction
with one theorem. Program: `b4-s2-tail-b4-finite-window-admission.chem.py`
(36 theorems; `--sorries` lists two, both hand arguments: the phase walk J7 and
collinear invariance J6).

## Status

**proved-conditional.** Theorem F of `c5-s2tail-B3` is restated with explicit rational
constants and its proof is completed: the four-phase sign walk J7 is written out in full
(section 8), and every join the task names (tidal, speed, outer-acceleration, L/E split,
axis, collinear invariance) is stated and used. The two program `sorry`s are hand proofs
in this file, not open steps. What remains open is not admission but the all-time core,
named in section 12.

The statement as posed to B3 ("admission uses only the turn state") is false there and is
not re-posed here. Theorem F is the corrected statement below. No step is weakened.

## 1. Reading of the task

The task asks for B3 Theorem F with explicit `T*, S*, theta, clearance`; the completed
four-phase walk J7; the tidal, speed, outer-acceleration, L/E-split, axis and
collinear-invariance joins; and the composition of Theorem F with the validated-window
lemma. It is a reduction: it turns "admitted at the section `S`" into "the gap floor
holds on one bounded window", and then hands the window to the S1 launch test.

## 2. Notation

`G = 1`. Near pair `{a,b}`, far body `k`, centre of mass at rest, total energy `E = -W < 0`.
With `q = x_b - x_a`, `u = q'`, `r = |q|`, `kappa = m_a + m_b`:

- `eps = |u|^2/2 - kappa/r` (pair energy per unit reduced mass), `h = |q x u|`,
  `J = q . u = r r'`, `P_t(x) = 2 eps_t x^2 + 2 kappa x - h_t^2`.
- `Sigma = m_a m_b + m_a m_k + m_b m_k`, `rho0 = Sigma/W`, `M = m_a + m_b + m_k`.
- `R = |Y|`, `Y` the far body from the pair centre. `B1`: at every time the smallest gap
  is `<= rho0`; so the near pair obeys `r <= rho0` whenever it is the nearest pair.
- `vm^2 = 4 (Sigma/d)(1/m_a + 1/m_b)` (speed bound, S1 J6), `h_max = rho0 vm`.

## 3. The explicit constants

Fix `d > 0` and `theta` in `(0, 1]`. Put

    d1    = (1 - theta/2) d,          d_adm = (1 - theta) d,       (clearances)
    eps_min = (13/15) W / m_r,        (the binding floor on eps on the window, section 6)
    G_theta = theta^2 d^2 eps_min,    gamma* = G_theta/2,
    j*    = theta d sqrt(eps_min)/2,  so j*^2 = gamma*/2 = G_theta/4,
    a_max = kappa/(2 eps_min),        sigma = min(1, theta d eps_min/(2 kappa)),
    beta  = eps_min sigma/2,          (b_t = (1 + sigma) a_t, a_t = kappa/(2|eps_t|))
    X = 2 rho0 vm,  Y = rho0 sqrt(c), c = eps_min theta/4,
    T_ax  = 2 (X + Y)/c,
    T_spin = 2 rho0^2/j* + h_max/beta + rho0 sqrt(2/beta),
    T*    = max(T_ax, T_spin).

`S* = S*(data, d, theta)` is the least `S >= max(S1, 32 rho0)` with all of

    S^3 >= 5 M T*^2,                     (R >= S/2 on [0, T*], section 6)
    tau <= min(eps_min theta/8, beta),   (tide below the axis rate and the beyond-b rate)
    tau T* < gamma*/4,  tau_e T* < theta d/8,  tau_e T* < min margins of (A),(S),
    2 eps_min^2 j* > (1 + sigma) kappa tau_e rho0,   (j*/rho0 > |b_t'|)
    (1 + sigma) a_max <= rho0,                       (b_t <= rho0)

where `tau = 20 m_k rho0^2 / S^3` and `tau_e = 20 m_k rho0 vm / S^3` are the spin and
energy drifts over the window (section 6). Each clause is a power bound in `S` (the last
is a pure mass condition, independent of `S`; where it fails, take the window `T*` and the
bound `r <= rho0` from B1 directly, as in section 8). Every constant is rational except
the two square roots `j*` and `rho0 sqrt(2/beta)` in `T_spin` and `T_ax`.

## 4. Sources and joins

| Source | Status |
| --- | --- |
| `c5-s2tail-B1-gap-bound-from-energy.md` | read in full (B1). |
| `c5-s2tail-B2-turn-margin-for-any-innermost-pair.md` | read in full (turn margin, outer accel). |
| `c5-s2tail-B3-admission-uses-only-the-turn-state.md` | read in full. This file completes its Theorem F. |
| `c5-s2tail-B5-what-is-left-of-the-margin-core.md` | read in full. |
| `s1-compact-launch-set-interval-validation.md` | read in full (launch test, excursion theorem). |
| `CORE-c5-s2tail.md`, `CONTINUE.md`, `leaves/README.md` | read. |
| `the_end_state.chem.py`, `t1-hypothesis-ledger.md` | read by B3 only; not re-read here. |
| Papers (GMPS, Zhao, Fejoz, Meyer, Herman) | **not read here**; none used. |
| Rows of the t1 ledger | class C is used only as a name. |
| Float runs | none. |

Joins no program checks (each written out below):

- **J1.** B1 and B2, as stated there. B1 is used for `r <= rho0`; B2 for the STAY margin
  only, not for admission.
- **J2.** Pair calculus: `q'' = -kappa q/r^3 + T`, Lagrange `h^2 + J^2 = r^2 |u|^2`, and
  the tidal bound `|T| <= 2 m_k r / z^3` (`z` the least distance from `k` to the pair
  segment). Text, S1 leaf J1, J2.
- **J3.** Speed bound `|u| <= vm` while every gap `>= d` (S1 leaf J6).
- **J4.** Outer acceleration `R R'' >= |Q'|^2 - R'^2 + Q.Q'' >= -M R/(R - rho0)^2` (B2
  Step 4), so `R'' >= -M/(R - rho0)^2`.
- **J5.** `L = Lp + Lo`, `E = E_pair + K - Phi` (section 10).
- **J6.** Collinear invariance (section 11).
- **J7.** The four-phase walk (section 8).
- **J8.** The flow and its enclosures; and `the_end_state`'s reading of `S1` large.

## 5. Theorem F

Fix the exact data, `d > 0`, `theta` in `(0,1]`, and the constants of section 3. Let
`S >= S*`. Suppose a launch state at `R = S` meets the local rows: `R' >= 0`; every gap
`>= d`; the pair is the nearest (`r <= 2 rho0`); and `eps_bar < 0`, with `eps_bar =
eps_0 + Delta_eps` the tried-pair energy after the excursion drift and `Delta_eps,
Delta_s` the S1 drifts. Suppose **(NH)**: every gap stays `>= d` on `[0, T*]` after the
launch.

Then the state is **admitted at `S`** by the S1 launch test (S1 leaf section 2) with
clearance `d_adm = (1 - theta) d`.

Equivalently (section 9), read through the S1 test: the launch state is admitted at `S`
exactly when the gap floor `>= d` holds on one bounded window, the compact phase before
the launch together with `[t_L, t_L + T*]` after it. No switch-time quantity appears.

The proof is sections 6 to 9.

## 6. The window is far, and the elements drift little

**R stays far.** By J4, while `R >= S/2 >= 16 rho0`, `R'' >= -M/(S/2 - rho0)^2 >= -5M/S^2`
(since `(32/15)^2 < 5`; program `the_outer_acceleration_is_bounded_below`). With
`R'(0) >= 0\), `R(t) >= S - 5 M t^2/(2 S^2) >= S/2` on `[0, T*]` once `S^3 >= 5 M T*^2`.

**Tide.** `z >= R - rho0 >= (15/32) S`, so by J2, `|T| <= 2 m_k r / z^3 <= 20 m_k rho0/S^3`.
Put `tau = 20 m_k rho0^2/S^3`; then `|q . T| <= r |T| <= tau`
(`the_tidal_bound_is_twenty_mk_rho0_over_S_cubed`,
`the_tidal_virial_term_is_at_most_tau`).

**Speed.** `|h| <= r |u| <= rho0 vm = h_max` and `|J| <= h_max`
(`the_spin_is_at_most_rho0_vm`, J3).

**Drift.** By J2 and (NH), `|h'| <= r |T| <= tau` and `|eps'| <= |u| |T| <= tau_e`, with
`tau_e = 20 m_k rho0 vm/S^3`. Over `[0, T*]`, `|h - h_0| <= tau T*` and
`|eps - eps_0| <= tau_e T*`; the axis `a_t = kappa/(2|eps_t|)` drifts by at most
`kappa tau_e T*/(2 eps_min^2)` (`below_the_axis_the_virial_rate_is_negative` and
`the_drifts_over_the_window_are_bounded`).

**Binding.** `E_pair <= -(14/15) W` at a launch (B3 section 2), so
`eps_0 <= -(14/15) W/m_r`; after a drift `<= W/(15 m_r)`, `eps_t <= -(13/15) W/m_r =
-eps_min` on `[0,T*]` (`the_pair_binding_gives_the_far_pull_under_a_fifteenth_of_W`).
Hence `eps_t < 0`, `a_t` is defined, and `a_t <= a_max`.

## 7. Part (A): the axis

**Claim.** Under (NH) on `[0, T_ax]`, `a_0 >= (1 - theta/4) d`.

Suppose not: `a_0 < (1 - theta/4) d`. By drift, `a_t <= (1 - theta/8) d` on `[0, T_ax]`
(choose `S` so the axis drift `<= theta d/8`). Put `w = r^2`. Then `w' = 2 r r' = 2 J`
and `w'' = 2 J'`. By J2 and the identity `J' = 2 eps_t + kappa/r + q . T`
(`the_virial_rate_of_the_pair`):

    kappa = 2|eps_t| a_t <= 2|eps_t| (1 - theta/8) d,   and   r >= d by (NH), so
    2 eps_t + kappa/r <= -2|eps_t| + 2|eps_t| (1 - theta/8) = -|eps_t| theta/4 <= -eps_min theta/4.

With `q . T <= tau <= eps_min theta/8`, this gives `J' <= -eps_min theta/8 =: -c/2`, i.e.
`w'' <= -c` (`the_axis_step_gives_two_kappa_below_eps_d_theta_minus_four`,
`the_radius_ratio_gives_kr_d_below_kappa`, `below_the_axis_the_virial_rate_is_negative`).
By the differential inequality (`a_concave_square_stays_under_its_parabola`),

    w(t) <= w(0) + w'(0) t - c t^2/2.

Now `|w'(0)| = 2 r |r'| <= 2 rho0 vm = X`, and `w(0) = r(0)^2 <= rho0^2`, so
`Y^2 = rho0^2 c >= w(0) c` (`the_axis_constants_are_explicit`). With `T_ax = 2(X+Y)/c`,

    w(T_ax) <= rho0^2 + X T_ax - (X+Y) T_ax = rho0^2 - Y T_ax <= rho0^2 - 2 rho0^2 < 0,

using `Y T_ax = 2Y(X+Y)/c >= 2 Y^2/c >= 2 rho0^2`. So `w(T_ax) < 0`, impossible
(`the_parabola_is_negative_by_T_ax`). Hence `a_0 >= (1 - theta/4) d`; by drift,
`a_t >= (1 - theta/2) d = d1 > d_adm` on `[0, T*]` for `S` large.

**Test 2 at `d_adm`.** `eps_bar = eps_0 + Delta_eps`, and `|eps_bar| <= |eps_0| <= kappa/(2 a_0)
<= kappa/(2(1 - theta/4) d) < kappa/(2 d_adm)`, so `2|eps_bar| d_adm <= kappa`. Test 2 holds.

## 8. Part (S): the spin, and the four-phase walk J7

**Claim.** Under (NH) on `[0, T_spin]`, `P_0(d1) < gamma*`.

Suppose `P_0(d1) >= gamma*`. By the drift of `P` (section 6), `P_t(d1) >= 3 gamma*/4` on
`[0, T_spin]` for `S` large.

**Choice of `b_t`.** Let `sigma` in `(0,1]` with `kappa a_max sigma^2 <= gamma*/4`; put
`b_t = (1 + sigma) a_t`. Two facts, both from the program:

- **Fact (i).** On `[d1, b_t]`, `P_t >= gamma*/2 > 0`. Proof: `P_t` is concave
  (`eps_t < 0`), so on `[d1, b_t]` it is at least its chord
  (`on_d_to_b_the_parabola_is_above_its_chord`), hence `>= min(P_t(d1), P_t(b_t))`.
  `P_t(d1) >= 3 gamma*/4`, and `P_t(b_t) = P_t(a_t) - kappa a_t sigma^2`
  (`a_little_past_the_axis_the_parabola_is_still_high`), with `P_t(a_t) >= P_t(d1)`
  (`the_top_is_the_highest_point`, and `d1 < a_t` by part (A)). So
  `P_t(b_t) >= 3 gamma*/4 - gamma*/4 = gamma*/2`. Hence on `[d1, b_t]`
  `|J| = sqrt(P_t) >= j* := sqrt(gamma*/2)`, and with `r <= rho0`,
  `|r'| = |J|/r >= j*/rho0` (`on_d1_to_b_the_spin_is_at_least_js`).
- **Fact (ii).** For `r >= b_t`, `J' = 2 eps_t + kappa/r + q . T <= eps_t sigma + tau <=
  -eps_min sigma + tau <= -beta` once `tau <= beta` (`beyond_b_the_virial_rate_falls`).
  [For `r >= (1+sigma) a_t`, `kappa/r <= 2|eps_t|/(1+sigma)`, so `2 eps_t + kappa/r <=
  -2|eps_t| sigma/(1+sigma) <= eps_t sigma` since `sigma <= 1`.]
- **Fact (iii).** At `r = b_t`, `|r'| = |J|/r >= j*/rho0 > (1+sigma) |a_t'| = |b_t'|`
  (last `S*` clause). So `d/dt (r - b_t)` has the sign of `J` at each crossing of
  `r = b_t`.

**The walk.** Let `r' = J/r`, so `r` rises while `J > 0` and falls while `J < 0`. Read the
sign of `J` and the side of `r` against `b_t`. Start at `t = 0` with `r(0) >= d1` (by NH).

*Case A, `r(0) > b_0`.* Then `J(0)` is `+`, `-`, or `0`.
  (A+) `J(0) > 0`: `r` rises, so `r > b_t` for `t >= 0`; by fact (ii) `J` falls at rate
  `>= beta` from `|J(0)| <= h_max`, so `J` reaches `0` within time `<= h_max/beta` (phase
  P2). Just after, `J < 0` and `r` falls (phase P3).
  (A-) `J(0) < 0`: `r` falls at once (phase P3).
  (A0) `J(0) = 0`: by fact (ii) `J' <= -beta < 0`, so `J < 0` just after; phase P3.
  In P3, `J <= -beta (t - t_0)` where `t_0` is the last zero of `J`, so `r' <=
  -beta (t - t_0)/rho0`; `r` drops by at most `rho0` (from `<= rho0` down to `b_t >= d1`),
  so P3 lasts at most `rho0 sqrt(2/beta)`. At its end `r = b_t`, `J < 0`, and it enters P4.

*Case B, `r(0) <= b_0`.* Then `r(0) in [d1, b_0]`, so `J(0) != 0` by fact (i).
  (B+) `J(0) > 0`: `r` rises (phase P1) at rate `>= j*/rho0`; by fact (iii) `r - b_t` is
  increasing at every crossing, so `r` crosses `b_t` upward and stays above it. P1 lasts at
  most `(b_0 - r(0))/(j*/rho0) <= rho0^2/j*`. Then P2, then P3, then P4 as in case A.
  (B-) `J(0) < 0`: phase P4 at once.

In P4, `r in [d1, b_t]` and `J < 0`, so by fact (i) `r' <= -j*/rho0 < 0`; `r` falls to
`d1` in time `<= (b_t - d1)/(j*/rho0) <= rho0^2/j*`. At that instant `r = d1` and
`r' < 0`, and continuing, `r < d1 < d`: a gap below `d`, contradicting (NH).

**No phase repeats.** In P1 `r` rises through `b_t` and, while `J > 0`, `r' > 0`, so it
cannot return below `b_t`. In P2 `r > b_t` and `J` falls strictly (`J' <= -beta`), so it
crosses zero at most once. In P3 `r` falls through `b_t`, and while `J < 0`, `r' < 0`, so
it stays below. Hence the phase order is P1→P2→P3→P4, each visited at most once, and the
walk reaches P4 within

    T_spin = (P1) rho0^2/j* + (P2) h_max/beta + (P3) rho0 sqrt(2/beta) + (P4) rho0^2/j*,

so within `T_spin` the walk ends at `r = d1` with `r' < 0`, contradicting (NH)
(`the_phase_length_bounds_sum_to_T_spin`). **QED for the claim.** This proves fact J7 in
full; the program records it as the named `sorry` `the_four_phase_walk_reaches_d1_within_T_spin`
because no chemlean construct models a piecewise sign walk.

**Nearly circular case.** If the eccentricity is small, `P_t(a_t) = kappa a_t e^2` is
small, and `P_0(d1) >= gamma*` forces `e^2 >= gamma*/(kappa a_max)`; a nearly circular pair
with `d1` inside its band is impossible. No separate case is needed.

## 9. Closing test 3, and the composition with the validated window

**Test 3 at `d_adm`.** `P_0(d1) < gamma*` says `h_0^2 > g_0(d1) - gamma*`, with
`g_0(x) = 2 kappa x + 2 eps_0 x^2`. By part (A), `g_0(d1) - g_0(d_adm) >= theta^2 d^2 |eps_0|
>= G_theta` (`the_test_curve_rises_by_a_fixed_step_from_d_adm_to_d1`, exact and tight). The
S1 curve is `g(x) = g_0(x) + 2 Delta_eps x^2`. Then `h_0^2 - 2 h_0 Delta_s > g(d_adm)` as
soon as `2 Delta_eps d^2 + 2 h_max Delta_s < G_theta/2`
(`a_small_deficit_at_d1_passes_the_spin_test_at_d_adm`), so `(h_0 - Delta_s)^2 > g(d_adm)`.
Also `h_0^2 > G_theta/2 > Delta_s^2`, so `|s_0| > Delta_s`. Both `Delta_s, Delta_eps` fall
like `S^{-3/2}` (S1 leaf). Test 1 at `d_adm` is local, `eps_bar < 0` is section 6. So the
state is admitted at `S` with clearance `d_adm`. **QED (Theorem F).**

**Composition.** The S1 excursion theorem (S1 leaf section 3, join J3 of B3) is the
converse: a state admitted at `S` keeps every gap `>= d_adm` for its whole excursion, with
no bound on the apogee and no integration. Combining:

- Theorem F: launch-state rows + gap floor `>= d` on `[t_L, t_L + T*]` ⟹ admitted at `S`
  (clearance `d_adm`) ⟹ (S1) every gap `>= d_adm` for the whole excursion.
- Conversely, admitted at `S` gives the gap floor `>= d_adm` on the window.

So the two differ only by the fixed factor `(1 - theta)`, and both are read from the launch
state and one bounded window (`the_window_floor_gives_the_clearance`,
`admission_and_the_window_floor_differ_by_the_clearance`). This is the finite certificate
the task asks for: an enclosure that certifies `min gap >= d` on the compact phase plus
`[t_L, t_L + T*]` certifies the admission and the whole excursion, with no margin vector
carried across switches.

## 10. The L/E split and the outer spin (join J5)

At a turn `R' = 0`, and `E = E_pair + K - Phi` gives `K = Phi - u`, `u = E_pair - E`; by
Lagrange, `|Lo|^2 = 2 nu R^2 K = 2 nu R^2(Phi - u)`
(`the_energy_split_at_a_turn_gives_K_equals_Phi_minus_u`). Used only for the STAY row; it
is not a premise of admission, and it carries no switch time.

## 11. Collinear invariance (join J6)

The set of states with the three bodies collinear and their velocities along the line is
forward invariant. On it the Newton force on each body is along the line, so the vector
field is tangent to the set; the field is locally Lipschitz off collisions, so by
uniqueness the solution through a collinear state stays collinear
(`the_collinear_subspace_is_invariant`). This is used in the regression state (section 12).

## 12. The regression state, and what stays open

**Regression (B3 section 7).** Masses `1`, `G = 1`, the pair at `q = (1,0)` at rest
relative to each other, the far body at distance `S = 2000` on the line, all at rest. Then
`E = -U < 0`, `rho0 = 3/U < 3`, `S = 2000 >= 16 rho0`, `S >= S1` (`S1` is about `1365`),
`R' = 0 >= 0`, all gaps `>= d = 1/4`, and the axis `a = 1/2 >= d`. So every row of tests 1
and 2 holds (the drift `Delta_eps` is about `0.008` at `S = 2000`, against `a - d = 1/4`).
But `h_0 = 0 < g(d) = 3/4`: test 3 fails. The line is invariant (section 11), so `h` stays
`0` and the pair collides. By Theorem F this state fails the gap floor on `[0, T*]`; the
state is time-symmetric, so its past collides too. This shows admission is not a function
of the launch state alone, and is the regression test of the leaf (`a_radial_pair_meets_every_launch_row_but_the_spin_slack`).

**What is open (not admission).**

1. **NB(d, S1).** The all-time gap floor on the compact tail. Theorem F adds only the
   bounded time `T*` to each window; it does not decide the infinite tail. Named
   `NB_the_floor_on_the_compact_tail`.
2. **The dichotomy** `sup R_n < infinity` or kind O (B5). Unchanged.
3. **ID.** The nearest pair at the next launch (B5, L4). Unchanged.
4. **The S1 drink feed.** Whether the S1 drift leaves can be fed by the turn margin `u*`
   instead of a carried launch margin (B5 section 7). Unchecked here.

## 13. Checks

```sh
uv run chemlean three_bodies/leaves/b4-s2-tail-b4-finite-window-admission.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-b4-finite-window-admission.chem.py
```

Both report: not finished, 36 theorems; resting 2 on sorry, 31 on assumptions, 3 on
nothing. `--sorries` lists `the_four_phase_walk_reaches_d1_within_T_spin` (J7, proved by
hand in section 8) and `the_collinear_subspace_is_invariant` (J6, section 11). No false
claim. No float run. `--sorries` on `general_theorem.chem.py` was not run: no file there
changed.
