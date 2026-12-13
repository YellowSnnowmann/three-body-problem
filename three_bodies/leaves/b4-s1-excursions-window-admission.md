# b4-s1-excursions-window-admission: Theorem F with explicit T*, S*

Serves residual `s1-excursions-r31` of `B-NONH-AUDIT.md` section 3 (B3 admission history),
and the sole `sorry` of `c5-s2tail-B3-admission-uses-only-the-turn-state`. Program:
`b4-s1-excursions-window-admission.chem.py` (19 theorems; 15 on assumptions, 1 on `sorry`;
`--sorries` lists one, the hand order lemma of section 4).

## Status

**reduced, with a complete hand proof.** The B3 `sorry` (`the_phase_walk_...`) is replaced
by two pieces:

* the three **phase duration bounds** and their sum to `T_spin`, all mechanised in the program
  (`lasts` and real arithmetic); and
* one **order lemma** — that the pair radius visits its four phases in a forced order, once
  each — proved by hand in section 4 and held as the single named `sorry`.

The order lemma is not modelled by `lasts`: it uses the sign of `J = r r'` and the side of
`r` against the moving `b_t` at the same time, and `lasts` follows one smooth ODE. A chemlean
rule for it would be a separate pull request (CLAUDE.md); none is added here. So the strict
closure rule is not met: one step is shown by hand, not by the checker.

The corrected statement (Theorem F) and the exact radial counterexample to state-only
admission are kept, and the bounded-window floor is kept as an S2 input, not a theorem from
B1 and B2. `d_adm = (1 - theta) d`.

## 0. Joins by reading, and sources

Joins no program checks. The `.chem.py` lists the same ones:

* **J1. Pair calculus** (J1 of the S1 launch leaf): `q'' = -kappa q/r^3 + T`, `s' = q x T`,
  `eps' = u . T`, and Lagrange's identity `|q x u|^2 + (q . u)^2 = r^2 |u|^2`.
* **J2. Tidal bound** (J2 of the S1 launch leaf): `|T| <= 2 m_k r / z^3`, `z` the least
  distance from body k to the segment of the pair.
* **J3. Speed bound** (J6 of the S1 launch leaf): while all gaps are `>= d`,
  `|u| <= vm`, `vm^2 = 4 (Sigma/d)(1/m_a + 1/m_b)`.
* **J4. Outer acceleration**: `|Q''| <= M/(R - rho0)^2` (B2, step 4).
* **J5. The admission test** is the one of `s1-compact-launch-set-interval-validation.md`,
  section 2. Its theorem (an admitted launch keeps all gaps `>= d_adm`) is used, not re-checked.
* **J6. B1**: the smallest gap is at most `rho0 = Sigma/W` at every time (B1 leaf).
* **J7. Drift** (B3 section 6.1): `|s'| <= tau`, `|eps'| <= tau_e`, `|a_t'| <= kappa tau_e/(2 eps_min^2)`,
  all `O(S^-3)`, used only as names in the bounds of section 3.

| Source | Status |
| --- | --- |
| `c5-s2tail-B3-admission-uses-only-the-turn-state.md` | read in full (this file supersedes its J7) |
| `c5-s2tail-B3-admission-uses-only-the-turn-state.chem.py` | read in full |
| `s1-compact-launch-set-interval-validation.md` | read in full |
| `s1-far-gaps-and-pair-identity.md` | read: header and statement |
| `CORE-c5-s2tail.md` | read in full |
| `B-NONH-AUDIT.md` (section 3, s1-excursions) | read: the row for r31 |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md` | read in full |
| papers | none. No web search. No float run |

## 1. Theorem F

Fix the exact data, `d > 0` and `theta` in `(0, 1]`. There are explicit `T* = T*(data, d, theta)`
and `S* = S*(data, d, theta)` such that for a section `S >= S*`: if a launch state satisfies the
launch-state rows (`R = S`, `R' >= 0`, gaps `>= d` at that instant), and every gap stays `>= d`
on the compact phase before the launch and for a time `T*` after it, then the state is
**admitted** at `S` by the S1 launch test with clearance `d_adm = (1 - theta) d`.

The only history quantity is the gap floor on the bounded window `[compact phase] + [t_L, t_L + T*]`.
This is class C of the t1 ledger (S2.FLOOR_TAIL). It is an S2 input, not a consequence of B1/B2.

`T* = max(T_ax, T_spin)`, both explicit in `rho0, vm, eps_min, kappa, theta, d` (section 5). Part
(A), the axis, is fully mechanised in B3 section 6.3. This file supplies part (S), the spin.

## 2. The window is far and the elements drift little

As in B3 section 6.1. Put `M = m_1 + m_2 + m_3`, `mr = m_a m_b/(m_a + m_b)`,
`eps_min = (13/15) W/mr`. By J4, while `R >= S/2 >= 16 rho0`, `R'' >= -5 M/S^2`, so with
`R'(0) >= 0`, `R(t) >= S - 5 M t^2/(2 S^2)`. So `R >= S/2` on `[0, T*]` once `S^3 >= 5 M T*^2`,
and then B1' holds: the pair is fixed and `r <= rho0`. The tidal and drift bounds J2, J3, J7
give, over `[0, T*]`, `tau T*` and `tau_e T*` small, all `O(S^-3)` for fixed `T*`.

## 3. The three phase duration bounds (mechanised)

Throughout, `t = 0` is the launch, **(NH)** is "every gap `>= d` on `[0, T_spin]`", and
`d1 = (1 - theta/2) d < d`. Assume **(NH)** and suppose `P_0(d1) >= gamma*` for the contradiction.

Let `a_t = kappa/(2|eps_t|)`, `b_t = (1 + sigma) a_t`, and put
`G_theta = theta^2 d^2 eps_min`, `gamma* = G_theta/2`, `j* = sqrt(gamma*/2) = (theta d/2) sqrt(eps_min)`.
Choose `sigma` in `(0, 1]` with `kappa a_max sigma^2 <= gamma*/4`, `a_max = kappa/(2 eps_min)`, and put
`beta = eps_min sigma/2`. Define the two radius scales

    Rad = max(rho0, 2 a_max),   v_min = j*/Rad,   h_max = rho0 vm.

By drift (J7) `P_t(d1) >= 3 gamma*/4` on `[0, T_spin]` for `S` large. Then:

* **(F1)** For `r` in `[d1, b_t]`, `P_t(r) >= min(P_t(d1), P_t(b_t)) >= gamma*/2`. The first is the
  chord bound (`the_parabola_is_above_its_chord`); the second uses `d1 <= a_t` (part A) and
  `P_t(b_t) >= P_t(d1) - kappa a_t sigma^2 >= 3 gamma*/4 - gamma*/4`
  (`just_past_the_axis_the_parabola_is_little_lower`). Hence `|J(t)| = sqrt(P_t(r(t))) >= j*`
  whenever `r(t)` in `[d1, b_t]` (`lagrange_gives_the_radial_square`).
* **(F2)** For `r >= b_t`, `J' <= -beta` (`beyond_b_the_virial_rate_falls`, with `tau <= beta`).
* **(F3)** `|b_t'| <= (1 + sigma)|a_t'| < v_min` by the choice of `S` (`j*/Rad > (1 + sigma)|a_t'|`).
* **(F4)** `|J| <= h_max` since `|q x u| <= r|u| <= rho0 vm`.

The three arcs of the walk, and their length bounds. Each bound is the program's `lasts` theorem:

| Arc | Definition | Rate bound | Length | Theorem |
| --- | --- | --- | --- | --- |
| I1 | `J > 0`, `r <= b_t` | `r' = J/r >= j*/Rad = v_min` | `<= Rad/v_min` | `a_rising_inner_arc_costs_at_most_Rad_over_v_min` |
| O  | `r > b_t` | `J' <= -beta` | `<= 2 h_max/beta` | `an_outer_arc_loses_J_at_rate_at_least_beta` |
| I2 | `J < 0`, `r <= b_t` | `r' = J/r <= -v_min` | `<= Rad/v_min` | `a_falling_inner_arc_costs_at_most_Rad_over_v_min` |

`I1` and `I2` use `|J| >= j*` and `r <= Rad`; `O` uses `J' <= -beta`. The sums are pure real
arithmetic: `the_three_arcs_add_to_at_most_T_spin` gives `I1 + O + I2 <= 2 Rad/v_min + 2 h_max/beta`,
which is `T_spin`. The arc `O` covers both J-sign regimes at once: `J` is monotone on the whole
of `{r > b_t}`, so no separate `J>0` / `J<0` split is needed.

    T_spin = 2 Rad/v_min + 2 h_max/beta.

## 4. The order lemma (hand; the one sorry)

**Lemma O.** Under (NH) and (F1)–(F4), the trajectory passes through the arcs `I1, O, I2` in this
order, each at most once, starting from whatever phase it begins in.

**Proof.** Two regional facts.

* **(a) J has at most one zero, and `J' < 0` there.** If `J(t0) = 0` then `r(t0) >= d > d1`. If
  `r(t0) <= b_t(t0)` then `|J(t0)| = 0 < j*`, against (F1); so `r(t0) > b_t(t0)`, and (F2) gives
  `J'(t0) <= -beta < 0`. Let `t0 < t1` be two consecutive zeros. `J'(t0) < 0` puts `J < 0` just
  after `t0`; with `t1` the next zero, `J < 0` on `(t0, t1)`. Then `J(t1) = 0` is approached from
  below, so `J'(t1) >= 0`. But `r(t1) > b_t(t1)` by (F1), so `J'(t1) <= -beta < 0`. Contradiction.
  So there is at most one zero, and `J' < 0` there: `J` crosses zero at most once, from `+` to `-`.
* **(b) `r - b_t` crosses zero once per J-regime.** While `J > 0` and `r <= b_t`, (F1) gives
  `r' = J/r >= v_min > 0`, so `r - b_t` rises toward `0`. If `r - b_t = 0` with `J > 0`, then
  (F1) gives `|J| >= j*`, so `r' >= v_min > |b_t'|` by (F3): `r - b_t` crosses upward and cannot
  return to `0` (at `r = b_t` it is again `>= j*` in modulus and rises). Hence, with `J > 0`,
  `r - b_t` crosses zero at most once, upward. The same argument with `J < 0` gives `r' <= -v_min`,
  a crossing at most once, downward.

By (a), `J` is `> 0`, then possibly `< 0`, then stays `< 0`. By (b), `r - b_t` crosses `0` upward
at most once while `J > 0`, and downward at most once while `J < 0`. So the four phases
`(J>0, r<=b_t)=I1`, `(J>0, r>b_t)=O_+`, `(J<0, r>b_t)=O_-`, `(J<0, r<=b_t)=I2` occur in the order
`I1, O_+, O_-, I2`, each at most once, with `O = O_+ ∪ O_-` a single interval. In `I2`, `r' <= -v_min < 0`,
so `r` falls from `b_t` to `d1` and then below, within the length bound of section 3. The walk
therefore reaches `r = d1 < d` within `T_spin`, contradicting (NH). QED

**Why not in the program.** `lasts` proves invariants of one smooth ODE. Lemma O needs the sign of
`J` and the side of `r` against a moving boundary `b_t` at once; the phase index is not a smooth
function. Expressing it would need a new rule (a chemlean PR); the checker is not made laxer, and
the step is named rather than hidden. Its three ingredient bounds are mechanised in section 3.

**Consequence.** Under (NH), `P_0(d1) >= gamma*` is impossible, so `P_0(d1) < gamma*`. This is the
contrapositive of the walk and is the input to section 5.

## 5. Explicit T* and S*

    T_ax    = 2 (X + Y)/c,   X = 2 rho0 vm,   Y = rho0 sqrt(c),   c = eps_min theta/4,   (B3 6.3)
    T_spin  = 2 Rad/v_min + 2 h_max/beta,
    T*      = max(T_ax, T_spin).

`S*` is the least `S >= max(S1, 32 rho0)` with all of: `S^3 >= 5 M T*^2`; `tau <= min(eps_min theta/8, beta)`;
the drifts `tau T*`, `tau_e T*` below the margins of sections 3 and 6; `j*/Rad > (1 + sigma) kappa tau_e/(2 eps_min^2)`;
and the S1 drifts below `G_theta/2` (section 6). Each is a power bound in `S`, so `S*` is finite.
None asks for history.

## 6. Closing the spin test at d_adm

As in B3 section 6.5. `P_0(d1) < gamma*` says `h_0^2 > g_0(d1) - gamma*`, `g_0(x) = 2 kappa x + 2 eps_0 x^2`.
By part A, `g_0(d1) - g_0(d_adm) >= theta^2 d^2 |eps_0| >= G_theta`
(`the_test_curve_rises_by_a_fixed_step`). The S1 curve is `g(x) = g_0(x) + 2 Delta_eps x^2`, so
`h_0^2 - 2 h_0 Delta_s > g(d_adm)` once `2 Delta_eps d^2 + 2 h_max Delta_s < G_theta/2`
(`a_small_deficit_at_d1_passes_the_spin_test_at_d_adm`). Then `(h_0 - Delta_s)^2 > g(d_adm)` and
`h_0^2 > G_theta/2 > Delta_s^2`, so `|s_0| > Delta_s`: test 3 at `d_adm`. Test 1 at `d_adm` is
local, `eps_bar < 0` is B1 (section 1 of B3), and part A gives test 2 at `d_adm`. QED (Theorem F).

## 7. The spin slack is not a function of the launch state (kept)

Program `a_radial_pair_meets_every_launch_row_but_the_spin_slack`. Masses 1, G = 1. The pair at
distance 1 at rest relative to each other; the far body at distance `S = 2000` on the same line;
all at rest. Then `E = -U < 0`, `rho0 = 3/U < 3`, `S = 2000 >= 16 rho0`, `S >= S1` (`S1` is about
1365), `R' = 0 >= 0`, all gaps `>= d = 1/4`, and the axis `a = 1/2 >= d`. So every row of test 1
and test 2 holds. But `h_0 = 0 < g(d) = 3/4`: test 3 fails. The line is invariant (B3 J9), so `h`
stays `0`; on the line `r'' = -kappa/r^2 + (tidal stretch)`, negative for `r <= 1`, `R >= 1000`
(`on_the_line_the_pull_never_turns_outward`), so `r` falls to `0` and the pair collides. So the
spin slack is not implied by the other rows, nor by B1/B2, which this state meets. It **needs** the
bounded-window floor, which is section 3.

## 8. What Theorem F hands to S2

The program's table (`theorem_F_reads_one_window_and_S2_supplies_it`) classifies every admission row
as DATA, LOCAL, B1, B2, or FLOOR, with exactly three FLOOR rows (the axis in the Case I / boundary
pair, part A; the spin, part S; and the compact-phase floor). All three need one thing: `min gap >= d`
on the compact phase and `[t_L, t_L + T*]`. That window is class C of the t1 ledger. S2 certifies it;
Theorem F turns it into admission at clearance `d_adm`, with no margin vector carried and no
switch-time quantity. Claim (i) of `s2-switch-certificate-carry` is therefore not a premise of D.

## 9. Checks

```sh
uv run chemlean three_bodies/leaves/b4-s1-excursions-window-admission.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-window-admission.chem.py
```

The first reports "not finished (19 theorems; resting 1 on sorry, 15 on assumptions)" and no false
claim. `--sorries` lists one: `the_four_phase_walk_reaches_d1_within_T_spin` (the order lemma,
section 4). `--sorries` on `general_theorem.chem.py` was not run: no file there changed. No float run.
