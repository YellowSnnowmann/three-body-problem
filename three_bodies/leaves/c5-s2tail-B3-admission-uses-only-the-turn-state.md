# c5-s2tail-B3: admission to the next launch uses only the turn state

Serves core problem c5-s2tail, strategy B. Kind: reduction, with one new theorem. Program:
`c5-s2tail-B3-admission-uses-only-the-turn-state.chem.py` (22 theorems; 19 on assumptions,
1 on `sorry`; `--sorries` lists one, the hand phase walk of section 6.4).

## Status

**proved-conditional, for a corrected statement.** (Checked adversarially: the exact state of
section 7 first used `S = 100`, which fails `R >= S1` (`S1` is about 1365 there); it now uses
`S = 2000`, and the program checks `S >= S1`. Section 7 also notes that the state is time-symmetric,
so its past collides too; see there.) The statement as posed is false: the spin
slack at a launch is not implied by the turn state, or the launch state, with B1 and B2
(section 7 gives an exact state that meets every other row and fails it). The corrected
statement is below, and its proof is complete up to the hand joins listed.

**Corrected statement (Theorem F, section 6).** Fix the exact data, `d > 0` and `theta` in
`(0, 1]`. There are explicit `T* = T*(data, d, theta)` and `S* = S*(data, d, theta)` such that
for a section `S >= S*`: if a launch state satisfies the launch-state rows (`R = S`, `R' >= 0`,
gaps `>= d` at that instant), and every gap stays `>= d` for a time `T*` after the launch, then
the state is **admitted** at `S` by the S1 launch test with clearance `d_adm = (1 - theta) d`.

So every condition of admission is one of:

* a condition on data or on the launch state (with B1); or
* the STAY margin at a turn, which B2 gives from the turn state alone; or
* **one history quantity, the gap floor `min gap >= d` on one bounded window**: the compact
  phase before the launch, and a fixed time `T*` after it.

What is new against the previous version of this file. That version left four history rows:
the spin slack, the Case I axis row, the boundary axis row, and the compact-phase floor. It
named the spin residue `H_{n+1} > 0`. Theorem F shows that the first three rows, and `H_{n+1}`,
are **consequences of the gap floor** on `[t_L, t_L + T*]`. So the four rows are one. No row asks
for a switch-time quantity, and the spin is not a separate residue. The previous named sorry
`nohit_gives_the_osculating_pericentre_...` is now proved by hand (section 6), with no Gronwall
step and no full-period assumption on the excursion.

Consequence for (Sw): claim (i) of `s2-switch-certificate-carry` is not a premise of admission
or of D along this route. The interface of S2 is: the compact-window floor (class C of the t1
ledger), and the dichotomy `sup R_n < infinity` or kind O (B2, section 4 there).

## Joins by reading, and sources

Joins no program checks:

* **J1. B1 and B2.** B1 is `c5-s2tail-B1-gap-bound-from-energy.md` (proved; its algebra is
  repeated in the program). B2 is `c5-s2tail-B2-turn-margin-for-any-innermost-pair.md`
  (proved-conditional on its J2, J5, J8). B2 is used for the STAY row only.
* **J2. Pair calculus** (J1 of the S1 launch leaf): `q'' = -kappa q/r^3 + T`, `s' = q x T`,
  `eps' = u . T`, and Lagrange's identity `|q x u|^2 + (q . u)^2 = r^2 |u|^2`.
* **J3. Tidal bound** (J2 of the S1 launch leaf): `|T| <= 2 m_k r / z^3`, `z` the least distance
  from body k to the segment of the pair.
* **J4. Speed bound** (J6 of the S1 launch leaf, from `fact_what_is_left`): while all gaps are
  `>= d`, `|u| <= vm`, `vm^2 = 4 (Sigma/d)(1/m_a + 1/m_b)`.
* **J5. Outer acceleration**: `|Q''| <= M/(R - rho0)^2` (B2, Step 4). So
  `R'' = (|Q'|^2 - R'^2 + Q . Q'')/R >= -M/(R - rho0)^2`.
* **J6. The admission test** is the one of the S1 launch leaf, section 2. Its theorem (an
  admitted launch keeps all gaps `>= d` for the whole excursion) is used, not re-checked.
* **J7. The phase walk** of section 6.4: an argument on signs and first times. Written out in
  full below. It is the one named sorry, `the_phase_walk_reaches_the_floor_within_T_spin`.
* **J8.** `L = Lp + Lo`, `E = E_pair + K - Phi`: standard (J5 of B2).
* **J9.** The collinear subspace is invariant (section 7): textbook, by symmetry and uniqueness.

| Source | Status |
| --- | --- |
| `c5-s2tail-B1-gap-bound-from-energy.md` | read in full |
| `c5-s2tail-B2-turn-margin-for-any-innermost-pair.md` | read in full |
| `s1-compact-launch-set-interval-validation.md` | read: sections 0 to 3 (joins, test, Steps 1 and 2) |
| `the_end_state.chem.py` | read: the docstring (claim, reduction, tree, J) |
| `t1-hypothesis-ledger.md` | read: the row table, Lemma U, classes L and C (by search) |
| `r2-g4-ledger-L2-launch-admission-from-enclosure.md` | read: header, sources, section 1 |
| `r2-g4-ledger-L4-reentry-pair-identity-handoff.md` | read: header and joins only |
| `s1-spin-and-energy-drift-whole-excursion.md` | read: header and joins only; nothing new rests on it |
| `r2-g3-s2-caseII-restated-trichotomy.md`, `s2-switch-certificate-carry.md` | not re-read; read by the earlier version of this file; only as named |
| papers | none. No web search. No float run |

## 1. Reading of the task

**(a) Which turn.** Turn n is followed by an inward crossing, a compact phase, the next launch,
and turn n+1. A condition at the launch is a function of the turn n state only through the flow
of the compact phase. So "from the turn state" must mean: from the launch state itself, or from
turn n+1, plus B1 and B2. I use the launch state. Anything else is "history".

**(b) Promise and total readings.** Under NOHIT as a hypothesis, every floor row is DOM (Lemma U
of the t1 ledger) and admission is not needed for STAY. Admission matters in the total reading,
where a verifier certifies NOHIT. Theorem F is a statement about that reading: the only thing a
verifier must add to the launch state is the floor on a bounded window.

## 2. B1, B2, and the pair at a launch

Notation (G = 1): `Sigma = m1 m2 + m1 m3 + m2 m3`, `W = -E`, `rho0 = Sigma/W`,
`M = m1 + m2 + m3`. Near pair `{a,b}`, far body k, `kappa = m_a + m_b`. Per unit reduced mass:
`eps = |u|^2/2 - kappa/r`, `h = |q x u|`, `J = q . u = r r'`.

* **B1** (program `b1_...`): at every time the smallest gap is `<= rho0`.
* **B1'** (Step 1 of S1, hand): while `R >= 12 rho0`, the nearest pair does not change and
  `r <= rho0`.
* **Pair at a launch** (program `the_pair_at_a_launch_is_decided_with_no_tie`): at `S >= 16 rho0`
  the other gaps are `>= 15 rho0`. No tie can occur. L4's undecided tie is a re-entry effect at
  smaller `S`.
* **Binding** (program `at_a_launch_the_far_pull_...`): `E_pair <= -(14/15) W` at a launch.
  Write `eps_min = (13/15) W / mr` (mr the reduced mass of the pair). Then `eps <= -eps_min`
  on the window of section 6, once the drift is below `W/(15 mr)`.
* **B2**: at a turn with `R >= 6 rho0`, `(2/21) c/R <= u <= c/(R - rho0)`.

## 3. The admission test (S1 launch leaf, section 2)

1. `E < 0`; every gap `>= d`; `r12 <= 2 rho0`; `R = S >= S1`; `R' >= 0`.
2. `eps_bar < 0` and `2 |eps_bar| d <= kappa`, with `eps_bar = eps0 + Delta_eps`.
3. `|s0| > Delta_s` and `(|s0| - Delta_s)^2 > g(d)`, `g(x) = 2 kappa x + 2 eps_bar x^2`.

Other rows: STAY of `the_end_state` (each trip ends in a turn, `E_pair(n) >= E + e`); the L2
slots `j_0, j_ij, j_ik, j_jk, j_R` and `tau > 0`; L3's "no outward crossing between"; the t1
rows S2.NEXT_LAUNCH, M1.REENTRY_LAUNCH, P1.LAUNCH (class L) and S2.FLOOR_TAIL (class C).

## 4. Each condition, classified

Kinds: **DATA**, **LOCAL** (the launch state and a choice of S), **B1**, **B2**,
**FLOOR** (the gap floor on the window `[compact phase] + [t_L, t_L + T*]`), **DROPPED**.

| Condition | Kind | Why |
| --- | --- | --- |
| `E < 0` | DATA | exact start |
| all gaps `>= d` at the launch | LOCAL | the launch state |
| `r12 <= 2 rho0`, pair identity | B1 | section 2 |
| `R = S >= S1`, `R' > 0` | LOCAL | the state and the choice of S |
| `eps_bar < 0` | B1 | binding, and `S` large |
| axis `d <= a`, strict Case II | LOCAL | data slack `m_a m_b/(2d) - W > 0`, and `S` large |
| axis `d <= a`, Case I | FLOOR | Theorem F, part (A); at `d_adm` |
| axis `d <= a`, boundary `2Wd = m_a m_b` | FLOOR | Theorem F, part (A); at `d_adm` |
| spin slack, test 3 | FLOOR | Theorem F, part (S); not LOCAL (section 7) |
| STAY: a turn exists | LOCAL | `v0^2 < K/S` gives one (section 5); grey band is node R |
| STAY: `u_n >= e` at turn n | B2 | pointwise; a common `e` is `sup R_n < infinity` |
| L2 slot `j_0` | DROPPED | S1 asks no lower bound on `u` at a launch |
| L2 slots `j_ik`, `j_jk` | DROPPED | far gaps `>= 15 rho0` (B1) |
| L2 slot `j_R`, `tau > 0` | LOCAL | the section |
| L3 (c) | enclosure | a property of the validated flow, not of a state |
| floor on the compact phase | FLOOR | the definition of the window |

The program checks that the table has one kind per row, and that the four rows that need more
than the state all need the same thing (`every_condition_has_one_kind_and_the_only_history_...`).
The table is a reading; the proofs are sections 5 to 7.

The axis row: test 2 is exactly `u >= W - m_a m_b/(2d) - n Delta_eps`, with `u` the launch
margin (program `the_axis_condition_is_a_lower_bound_on_u`). In strict Case II the right side is
`-(data slack) - n Delta_eps < 0`, so it is a launch-state inequality that holds whenever `u` is
above minus the slack; it is LOCAL. In Case I and on the boundary the right side is `>= 0`,
and the earlier version found a shortfall `m_r err_n` against B2, falling with `R_n`, not with
`S`. Theorem F (A) removes it: it is paid by the step from `d` to `d_adm`. In every case the
floor of Theorem F implies the row at `d_adm`.

## 5. STAY

**Margin.** At every turn, `u_n >= (2/21) c/R_n > 0` by B2, from the turn state, for whichever
pair is innermost. No gate, no switch history. A common `e` exists exactly when
`sup R_n < infinity`. That is the dichotomy of strategy B, not an admission condition.

**A turn exists** (programs `going_out_the_half_energy_never_rises`,
`a_slow_launch_cannot_go_beyond_the_escape_radius`). With `R'' <= -K/(2R^2)` (S1, J6 there),
`R'^2/2 - K/(2R)` never rises going out. So `v0^2 < K/S` bounds `R` by
`R_esc = 1/(1/S - v0^2/K)`, and then `R'' <= -K/(2 R_esc^2)` makes `R'` reach 0. The band
`K/S <= v0^2 <= 3K/S` is node R.

## 6. Theorem F: the floor on a short window gives admission

Throughout, `t = 0` is the launch, and **(NH)** is the hypothesis: every gap `>= d` on
`[0, T*]`. Put `d1 = (1 - theta/2) d` and `d_adm = (1 - theta) d`.

### 6.1 The window is far, and the elements drift little

* **R stays far.** By J5, while `R >= S/2 >= 16 rho0`, `R'' >= -M/(S/2 - rho0)^2 >= -5M/S^2`
  (as `(32/15)^2 < 5`). With `R'(0) >= 0`, `R(t) >= S - 5 M t^2/(2 S^2)`. So `R >= S/2` on
  `[0, T*]` once `S^3 >= 5 M T*^2`. Then B1' holds: the pair is fixed and `r <= rho0`.
* **Tide.** `z >= R - rho0 >= (15/32) S`, so by J3, `|T| <= 20 m_k rho0 / S^3`. Put
  `tau = 20 m_k rho0^2 / S^3`, so `|q . T| <= tau`.
* **Drift** (J2, J4, by (NH)): `|h'| <= r |T| <= tau` and `|eps'| <= |u| |T| <= tau_e`, with
  `tau_e = 20 m_k rho0 vm / S^3`. Over `[0, T*]` the spin moves by at most `tau T*` and the energy
  by at most `tau_e T*`. Both are `O(S^-3)` for fixed `T*`. So is the axis
  `a_t = kappa/(2|eps_t|)`: `|a_t'| <= kappa tau_e / (2 eps_min^2)`.

### 6.2 Two exact identities

* `J^2 = P_t(r) := 2 eps_t r^2 + 2 kappa r - h_t^2` (program
  `the_radial_square_is_a_parabola_in_r`). So `r' = 0` only where `P_t(r) = 0`.
* `J' = 2 eps_t + kappa/r + q . T` (program `the_virial_rate_of_the_pair`).

`P_t` is a downward parabola with top at the axis `a_t` and `P_t(a_t) = kappa a_t - h_t^2`
(`the_parabola_has_its_top_at_the_axis`). Its roots are the osculating pericentre and
apocentre. Test 3 at level `x` says that `P_0(x) < 0` by a drift margin.

### 6.3 Part (A): the axis

**Claim.** Under (NH) on `[0, T_ax]`, `a_0 >= (1 - theta/4) d`.

Suppose not. Then `kappa < 2|eps_0| (1 - theta/4) d`, and by drift the same holds for `eps_t`
with `theta/4` replaced by `theta/8`, once `tau_e T_ax` is small. With `r >= d` and
`q . T <= tau`, `J' <= eps_t theta/4 + tau` (program
`below_the_axis_the_virial_rate_is_negative`, with `theta/2` in place of its `theta`), so
`J' <= -eps_min theta / 8 =: -c/2` once `tau <= eps_min theta/8`. With `w = r^2`, `w'' = 2 J'
<= -c`. By `a_concave_square_stays_under_its_parabola`,
`w(t) <= w(0) + w'(0) t - c t^2/2`. Take `X = 2 rho0 vm >= |w'(0)|`, `Y = rho0 sqrt(c)` and
`T_ax = 2 (X + Y)/c`. Then `w(T_ax) < 0` (`the_parabola_is_negative_by_T_ax`), which is absurd.
So the claim holds. By drift, `a_t >= (1 - theta/2) d = d1` on `[0, T*]` for `S` large.

Test 2 then holds at `d_adm`: `|eps_bar| <= |eps_0|`, so `a_bar >= a_0 >= (1 - theta/4) d > d_adm`.

### 6.4 Part (S): the spin

Put `G_theta = theta^2 d^2 eps_min` and `gamma* = G_theta/2`.

**Claim.** Under (NH) on `[0, T_spin]`, `P_0(d1) < gamma*`.

Suppose `P_0(d1) >= gamma*`. By drift, `P_t(d1) >= 3 gamma*/4` on the window for `S` large
(the change is at most `2 d^2 tau_e T + (2 h_max + tau T) tau T`, `h_max = rho0 vm`).

*Choice of b_t.* Let `sigma` in `(0, 1]` with `kappa a_max sigma^2 <= gamma*/4`,
`a_max = kappa/(2 eps_min)`. Put `b_t = (1 + sigma) a_t`. Then:

* On `[d1, b_t]`, `P_t >= gamma*/2`. Proof: `P_t` is above its chord on `[d1, b_t]`
  (`on_d_to_b_the_parabola_is_above_its_chord`), so `P_t >= min(P_t(d1), P_t(b_t))`. And
  `P_t(b_t) = P_t(a_t) - kappa a_t sigma^2 >= P_t(d1) - gamma*/4`
  (`a_little_past_the_axis_...`, `the_top_is_the_highest_point`; `d1 <= a_t` by part A).
  So on `[d1, b_t]`, `|J| >= j* := sqrt(gamma*/2)` and `|r'| >= j*/rho0`.
* For `r >= b_t`: `J' <= eps_t sigma + tau <= -beta`, `beta = eps_min sigma/2`, once
  `tau <= beta` (`beyond_b_the_virial_rate_falls`).

**The phase walk (J7, hand).** Assume `S` so large that `j*/rho0 > (1 + sigma) |a_t'|`, that
is, `r` outruns `b_t` wherever `r = b_t` and `J != 0`. Facts:

1. `J` vanishes only where `r > b_t`. (On `[d1, b_t]`, `|J| >= j*`; and `r >= d >= d1` by (NH).)
2. At a zero of `J`, `J' <= -beta < 0`. So `J` crosses zero only from `+` to `-`, at most once.
3. While `J > 0`, `r - b_t` crosses zero only upward: at `r = b_t`, `r' >= j*/rho0 > b_t'`.
   While `J < 0`, it crosses only downward, by the same bound.

So the walk visits at most these phases, in this order, and each has a length bound:

* (P1) `J > 0`, `r <= b_t`: `r' >= j*/rho0` and `r` rises within `[d, rho0]`: length
  `<= rho0^2/j*`.
* (P2) `J > 0`, `r > b_t`: `J` falls at rate `>= beta` from at most `h_max`: length
  `<= h_max/beta`.
* (P3) `J < 0`, `r > b_t`: `J <= -beta (t - t1)`, so `r' <= -beta (t - t1)/rho0`, and `r` falls
  by at most `rho0`: length `<= sqrt(2 rho0^2/beta)`.
* (P4) `J < 0`, `d1 <= r <= b_t`: `r' <= -j*/rho0`: length `<= rho0^2/j*`; it ends at `r = d1`
  with `r' < 0`, so `r < d1 < d` just after.

With `T_spin = 2 rho0^2/j* + h_max/beta + rho0 sqrt(2/beta)` (plus one, for room), (P4) ends
inside `[0, T_spin]`, and (NH) fails. This is the contradiction. The walk can start in any
phase; the order is forced by facts 2 and 3. Phases can not repeat: P2 to P1 is excluded by 3,
P3 to P2 by 2, P4 to P3 by 3. QED for the claim.

Note the case of a small eccentricity: then `P_t(a_t) = kappa a_t e^2` is small, and
`P_0(d1) >= gamma*` forces `e^2 >= gamma*/(kappa a_max)`. So a nearly circular pair with `d1`
in its band is not possible. No separate case is needed.

### 6.5 Closing test 3

`P_0(d1) < gamma*` says `h0^2 > g0(d1) - gamma*`, with `g0(x) = 2 kappa x + 2 eps0 x^2`. By
part A, `g0(d1) - g0(d_adm) >= theta^2 d^2 |eps0| >= G_theta`
(`the_test_curve_rises_by_a_fixed_step_from_d_adm_to_d1`; exact, and tight). The S1 curve is
`g(x) = g0(x) + 2 Delta_eps x^2`. Then `h0^2 - 2 h0 Delta_s > g(d_adm)` as soon as
`2 Delta_eps d^2 + 2 h_max Delta_s < G_theta/2` (`a_small_deficit_at_d1_passes_...`), and so
`(h0 - Delta_s)^2 > g(d_adm)`. Also `h0^2 > G_theta/2 > Delta_s^2`, so `|s0| > Delta_s`.
Both `Delta_s`, `Delta_eps` fall like `S^(-3/2)` (S1 leaf). Test 1 at `d_adm` is LOCAL,
`eps_bar < 0` is B1. So the state is admitted at `S` with clearance `d_adm`. **QED (Theorem F).**

### 6.6 The constants

`T* = max(T_ax, T_spin)`, both explicit in `rho0, vm, eps_min, kappa, theta, d`, and so in the
data, `d` and `theta`. `S*` is the least `S >= max(S1, 32 rho0)` with: `S^3 >= 5 M T*^2`;
`tau <= min(eps_min theta/8, beta)`; the drifts `tau T*`, `tau_e T*` below the margins named in
6.3 and 6.4; `j*/rho0 > (1 + sigma) kappa tau_e/(2 eps_min^2)`; and the S1 drifts below
`G_theta/2` as in 6.5. Each is a power bound in `S`. None asks for history.

### 6.7 The converse, and what Theorem F says

S1 itself is the converse: a state admitted at clearance `d_adm` keeps all gaps `>= d_adm` for
its whole excursion (J6). So, up to the factor `1 - theta`,

    admitted at S   <=>   the gap floor holds for a time T* after the launch.

The spin slack is therefore not a separate quantity. It is the floor on one fixed window, read
through the pericentre. The `H_{n+1} > 0` of the earlier version is implied by the floor on
`[t_L, t_L + T*]` (because `|L - Lo_{n+1}|` is the pair spin at turn n+1, within `Delta_s` of
`h0`). It is not needed as a hypothesis.

## 7. The spin slack is not a function of the launch state with B1 and B2

Program `a_radial_pair_meets_every_launch_row_but_the_spin_slack`. Masses 1, G = 1. The pair at
distance 1, at rest relative to each other; the far body at distance `S = 2000` on the same line;
all at rest. Then `E = -U < 0`, `rho0 = 3/U < 3`, `S = 2000 >= 16 rho0`, `S >= S1` (`S1` is about
1365: `Tbar = 12`, `jm^2 = 1940`, `C = 2048`; `S = 100` would not do), `R' = 0 >= 0`, all gaps
`>= d = 1/4`, `eps0 = -2`, and the axis `a = 1/2 >= d`. So every row of test 1 and test 2 holds
(up to the drift constants, `Delta_eps` about 0.008 at `S = 2000`, against `a - d = 1/4`). But
`h0 = 0 < g(d) = 3/4`: test 3 fails. The line is invariant (J9), so `h` stays 0. On the line,
`r'' = -2/r^2 + (tidal stretch <= 2 r/R^3)`, which is negative for `r <= 1` and `R >= 1000`. So
`r` falls to 0: the pair collides (at time `pi/4` for the pure pair; the stretch delays it by a
relative amount of order `10^-9`, an estimate, not used). Giving the far body a small outward speed along the line
keeps all of this, with `R' > 0`.

Caveat found in review. All velocities are zero, so the state is symmetric under time reversal
and its past also collides at `-pi/4`. The example therefore shows that the spin slack is not a
function of the launch state alone. It does not by itself show that the future window is needed
once the compact-phase floor holds. For that, release the same pair at rest at `r = 1` a short
time before the launch, with the launch at `r = 0.9`, say: the past floor holds, the state
still has `h0 = 0`, `r' < 0`, and the same fall to collision. Not checked in the program.

So test 3 is not implied by the other rows, and not by B1 or B2, which every state meets. Any
function of the launch state that decides admission must read the pair's pericentre, and that
is the floor of section 6. This answers the task: the spin slack **needs history** in the
sense of 1(a); the exact history quantity is the floor on `[t_L, t_L + T*]`.

At a turn the same holds: `|Lo|^2 = 2 nu R^2 (Phi - u)`
(`at_a_turn_the_outer_spin_is_fixed_by_u_and_the_pull`) and the pair spin is `L - Lo`. B2 gives
`u` only to `O(1/R)`, and the two signs of `Lo` in the plane share one `u`. So B2 cannot bound
the pair spin at a turn either.

## 8. What this does to (Sw) and the 183 levels

The 183 ungated levels obstruct a margin on the new pair's energy at a switch time (claim (i)
of `s2-switch-certificate-carry`). No row of admission asks for that. The STAY margin is B2 at
turns. The rows that need more than the state need only the gap floor on a bounded window,
which is class C (S2.FLOOR_TAIL of the t1 ledger), whatever the switch history. So along
strategy B, (Sw) is not a premise of D, and its residue is not a spin floor at switches but the
compact-window floor itself, which S2 must provide anyway.

## 9. L2 and L3

* **L2.** With B1 and B2: `j_0`, `j_ik`, `j_jk` dropped; `j_R`, `tau` local; the pair slot
  `j_ij` is test 3, which by Theorem F follows from the floor on `[t_L, t_L + T*]`. A validated
  enclosure that certifies that floor certifies admission, with no margin vector carried.
* **L3.** Its L1(c) is a property of the enclosure. Not touched.

## 10. Verdict

* The statement "every condition is a turn-state condition" is **false** for the spin slack,
  and for the Case I and boundary axis rows (section 7, and the earlier shortfall).
* **Corrected and proved (conditional on J1 to J9):** each of these rows follows from the gap
  floor on a window of fixed length `T*` after the launch (Theorem F). With the compact-phase
  floor, the history needed by admission is **one** quantity: the gap floor on
  `[compact phase] + [t_L, t_L + T*]`. No switch-time quantity enters.
* **Consequence:** claim (i) of `s2-switch-certificate-carry` is not a premise of D. The spin
  residue `H_{n+1}` of the earlier version is implied by that floor and is not sharper than it.

## 11. Smaller statements left

1. **The compact-window floor (class C).** For an infinite compact tail, certify
   `min gap >= d` on every window `[compact phase] + [t_L, t_L + T*]`. This is S2.FLOOR_TAIL,
   unchanged, and it is the S2 core. Theorem F adds only a bounded time `T*` to each window.
2. **The dichotomy.** `sup R_n < infinity` or kind O (B2, section 4; a plan there).
3. **The grey band** `K/S <= v0^2 <= 3K/S` for the turn: node R.
4. **J7 in the program.** The phase walk is by hand. A `lasts` form would need the side of
   `r` against `b_t` as a state; not attempted.

## 12. Checks

```sh
uv run chemlean three_bodies/leaves/c5-s2tail-B3-admission-uses-only-the-turn-state.chem.py
uv run chemlean --sorries three_bodies/leaves/c5-s2tail-B3-admission-uses-only-the-turn-state.chem.py
```

The first reports "not finished (22 theorems; resting 1 on sorry, 19 on assumptions)" and no
false claim. `--sorries` lists one: `the_phase_walk_reaches_the_floor_within_T_spin` (J7).
`--sorries` on `general_theorem.chem.py` was not run: no file there changed. No float run.
