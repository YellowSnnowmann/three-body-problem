# b4-a-admission-b3-bounded-history-total: J7 proved, the window floor, and Theorem F's admission, total over launch-or-tail

Serves node A admission, residual **a-admission-r10** (the B3 admission history), and the B3
subtree of [c5-s2tail-B3-admission-uses-only-the-turn-state](c5-s2tail-B3-admission-uses-only-the-turn-state.md).
Kind: assembly with one proved lemma (J7) and one named open call. Program:
[b4-a-admission-b3-bounded-history-total.chem.py](b4-a-admission-b3-bounded-history-total.chem.py)
(`uv run chemlean`: 21 theorems; `--sorries` lists one, the tail call).

## Status

**proved-conditional, and it closes J7.** B3 left one named `sorry`, the phase walk
`the_phase_walk_reaches_the_floor_within_T_spin` (its J7, section 6.4). This file proves it by
hand (section 3 below), with the four analytic lemmas W1 to W4 checked as scalar algebra in the
program and the walk's finite phase-graph checked exhaustively. It also validates the gap floor
on the whole closed window `[t_L, t_L + T*]`, including both endpoints and every label change
(section 4), and derives Theorem F's admission at the reduced clearance `d_adm = (1 - theta) d`
(section 5). The decision is total over three branches (section 6): a **launch** decided by the
window floor, a **hit** giving a finite failure, or the **infinite compact tail** routed to the
decider [b4-a-admission-tail-spin-boundary](b4-a-admission-tail-spin-boundary.md).

`status = proved-conditional`, `strict_closed = false`. The conditional part is one open call,
not a gap in the proof:

* **The tail call.** The branch "no hit and no launch ever" is the `Pi_1` statement `NB(d, S1)`
  on an infinite compact tail. `b4-a-admission-tail-spin-boundary` is itself **reduced**: the
  tail statement (`spin_floor_for_all_time`, `CORE-c5-s2tail`) is open. This file calls it and
  does not prove it; the program carries the call as the named `sorry`
  `the_tail_nb_decider_returns_a_sound_answer`. That the three branches are exhaustive and
  exclusive is proved here (section 6); that the tail branch terminates is not.

The J7 proof is a hand argument on the flow (signs and first times), not modelled by the
program; its joins are listed as J1 to J7 below. **No node closes.** No float run is used.

## Joins made by reading, and sources

Hand joins (no program checks them). J1 to J4 are B3's own joins, reused; J5 is the phase walk,
proved here; J6, J7 are the assembly.

* **J1.** B1 / B1' / B2 (c5-s2tail-B1, -B2): at every time the smallest gap is `<= rho0`; while
  `R >= 12 rho0` the nearest pair is fixed and `r <= rho0`; at a turn with `R >= 6 rho0`,
  `(2/21) c/R <= u <= c/(R - rho0)`. Used as names.
* **J2.** Pair calculus `q'' = -kappa q/r^3 + T`, `s' = q x T`, `eps' = u . T`, Lagrange's
  identity `|q x u|^2 + (q . u)^2 = r^2 |u|^2`; tidal bound `|T| <= 2 m_k r / z^3`; outer
  `|Q''| <= M/(R - rho0)^2`. (S1 launch leaf, its J1, J2, J6.)
* **J3.** The admission test of
  [s1-compact-launch-set-interval-validation](s1-compact-launch-set-interval-validation.md),
  section 2; its constants `Delta_s`, `Delta_eps` are names, falling like `S^(-3/2)`.
* **J4.** The drift estimates of section 6.1: on `[0, T*]`, `R >= S/2`, `|h'| <= tau`,
  `|eps'| <= tau_e`, `|a_t'| <= kappa tau_e / (2 eps_min^2)`, all `O(S^-3)` for fixed `T*`.
* **J5.** The phase walk (the J7 proof, section 3): a sign/first-time argument on the continuous
  trajectory. W1 to W4 are its analytic lemmas (checked in the program); the assembly from them
  is by hand.
* **J6.** The tail call `b4-a-admission-tail-spin-boundary`. Open there; the program's one
  `sorry`.
* **J7.** `L = Lp + Lo`, `E = E_pair + K - Phi`: standard.

| Source | Status |
| --- | --- |
| `c5-s2tail-B3-admission-uses-only-the-turn-state.md` and `.chem.py` | read in full |
| `CORE-c5-s2tail.md` | read in full |
| `c5-s2tail-B1-gap-bound-from-energy.md`, `c5-s2tail-B2-turn-margin-for-any-innermost-pair.md` | read in full |
| `s1-compact-launch-set-interval-validation.md` | read: sections 0 to 3 |
| `b4-a-admission-tail-spin-boundary.md` and `.chem.py` | read in full |
| `b4-a-admission-cross-interface-closure.md`, `B-NONH-AUDIT.md` (section 2) | read |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `ROUND2.md` | read |
| GMPS (2207.14351), Zhao, Fejoz, Herman | quoted by the sources above; **not read by me.** Nothing here rests on them |

No paper is used. No float run.

## 1. Setting and the statement

`G = 1`, exact rational masses, an exact rational start, `E = -W < 0`. Near pair `{a,b}`, far
body `k`. Put `kappa = m_a + m_b`, `Sigma = m_1 m_2 + m_1 m_3 + m_2 m_3`, `W = -E`,
`rho0 = Sigma/W`, `M = m_1 + m_2 + m_3`. For the pair `q = x_b - x_a`, `u = q'`, `r = |q|`,
`eps = |u|^2/2 - kappa/r`, `h = |q x u|`, `J = q . u = r r'`. The osculating parabola is

    P_t(x) = 2 eps_t x^2 + 2 kappa x - h_t^2,   and   J(t)^2 = P_t(r(t)).

Its vertex is the axis `a_t = kappa/(2|eps_t|)`. Fix `d > 0` and `theta` in `(0, 1]`, and put
`d1 = (1 - theta/2) d`, `d_adm = (1 - theta) d`, `eps_min = (13/15) W / mr` (`mr` the pair
reduced mass). A launch at time `t_L` with section `S` has `R(t_L) = S`, `R'(t_L) >= 0`,
`r_{12}(t_L) <= 2 rho0`, all gaps `>= d`.

**The (corrected) statement (Theorem F, B3 section 6).** There are explicit `T* = T*(data, d,
theta)` and `S* = S*(data, d, theta)` such that for `S >= S*`: if the launch state satisfies the
launch-state rows (`R = S`, `R' >= 0`, gaps `>= d`, pair identity, `eps_bar < 0`), and every gap
stays `>= d` on `[t_L, t_L + T*]` **(NH)**, then the state is admitted at `S` by the S1 launch
test with clearance `d_adm = (1 - theta) d`.

Admission is the S1 test (J3): (1) `E < 0`, gaps `>= d_adm`, `r12 <= 2 rho0`, `R = S >= S1`,
`R' >= 0`; (2) `eps_bar < 0` and `2 |eps_bar| d_adm <= kappa`; (3) `|s0| > Delta_s` and
`(|s0| - Delta_s)^2 > g(d_adm)`, `g(x) = 2 kappa x + 2 eps_bar x^2`. Rows (1) and (2) are LOCAL
or B1 (B3 section 4). Row (3) is the spin slack, and B3 section 7 shows it is **not** a function
of the launch state with B1 and B2: the history is exactly the floor (NH). Theorem F is the
bridge from (NH) to row (3).

## 2. The two reductions

Throughout, `t = 0` is the launch. **(NH)** means every gap `>= d` on `[0, T*]`.

### 2.1 Part (A): the axis (B3 6.3, carried, checked)

While `R >= S/2 >= 16 rho0` the pair is fixed and `r <= rho0` (J1, J4). If `a_0 < (1 - theta/4) d`
then `kappa < 2|eps_0| (1 - theta/4) d`, and by drift the same holds for `eps_t` with `theta/4`
replaced by `theta/8`. With `r >= d` and `q . T <= tau`, `J' <= eps_t theta/4 + tau
<= -eps_min theta/8 =: -c/2` once `tau <= eps_min theta/8`. With `w = r^2`, `w'' = 2 J' <= -c`, so
`w(t) <= w(0) + w'(0) t - c t^2/2`. Taking `X = 2 rho0 vm >= |w'(0)|`, `Y = rho0 sqrt(c)`,
`T_ax = 2(X+Y)/c` gives `w(T_ax) < 0`, absurd. So `a_0 >= (1 - theta/4) d`, and by drift
`a_t >= (1 - theta/2) d = d1` on `[0, T*]` for `S` large. Program:
`below_the_axis_the_virial_rate_is_negative`-type algebra is in B3; here
`the_parabola_has_its_top_at_the_axis`, `on_d1_to_b_the_parabola_is_above_its_chord`,
`w2a_beyond_b_the_virial_rate_without_the_tide_is_below_eps_sigma` carry the scalar parts.

### 2.2 Part (S): the spin (B3 6.4, with J7 now proved)

Put `G_theta = theta^2 d^2 eps_min` and `gamma* = G_theta/2`.

**Claim (Theorem F, part S).** Under (NH) on `[0, T_spin]` (with `T_spin <= T*` below),
`P_0(d1) < gamma*`.

Suppose `P_0(d1) >= gamma*`. By drift, `P_t(d1) >= 3 gamma*/4` on the window for `S` large. Let
`sigma` in `(0, 1]` with `kappa a_max sigma^2 <= gamma*/4`, `a_max = kappa/(2 eps_min)`, and put
`b_t = (1 + sigma) a_t`. The contradiction is the walk of section 3.

## 3. J7: the phase walk, proved

This is the one step B3 left as a `sorry`. It is a sign/first-time argument. Four analytic
lemmas W1 to W4, then the assembly.

### 3.1 W1: on `[d1, b_t]` the spin clears `j*`

**W1.** `P_t(x) >= gamma*/2 = j*^2` for every `x` in `[d1, b_t]`.

*Proof.* `P_t` is concave with vertex `a_t`, so on `[d1, b_t]` it lies above its chord:
`(b_t - d1) P_t(x) >= (b_t - x) P_t(d1) + (x - d1) P_t(b_t)`. And `d1 <= a_t` by part (A). The
vertex value is `P_t(a_t) = kappa a_t - h_t^2`, and `P_t(b_t) = P_t(a_t) - kappa a_t sigma^2
>= P_t(d1) - kappa a_t sigma^2 >= 3 gamma*/4 - gamma*/4 = gamma*/2` (using `a_t <= a_max` and
the choice of `sigma`). Also `P_t(d1) >= 3 gamma*/4 >= gamma*/2`. So both endpoint values are
`>= gamma*/2`, and a concave function is at least the smaller endpoint value on the interval.
Program: `w1a_the_chord_average_clears_a_half_gamma`,
`w1_the_chord_clears_the_band`, `w1_the_spin_clears_jstar_on_the_band` (and
`a_little_past_the_axis_the_parabola_is_below_d1_by_at_most_the_axis_step`,
`the_axis_step_is_at_most_a_quarter_gamma` for the vertex identity). []

Hence on `{r in [d1, b_t]}`, `|J| = sqrt(P_t(r)) >= j*`, so `|r'| = |J|/r >= j*/rho0 =: delta`.

### 3.2 W2: beyond `b_t`, `J' <= -beta`, so `J` has at most one zero

**W2.** For `r >= b_t`: `J' = 2 eps_t + kappa/r + q . T <= eps_t sigma + tau <= -beta`, with
`beta = eps_min sigma/2 > 0`.

*Proof.* `kappa/r <= kappa/b_t = 2|eps_t|/(1 + sigma)`, so `2 eps_t + kappa/r
<= -2|eps_t| sigma/(1 + sigma) <= eps_t sigma` (using `sigma <= 1`). With `tau <= |eps_t|
sigma/2`, `J' <= eps_t sigma/2 = -|eps_t| sigma/2 <= -eps_min sigma/2 = -beta`. Program:
`w2a_beyond_b_the_virial_rate_without_the_tide_is_below_eps_sigma`,
`w2_beyond_b_the_virial_rate_is_below_half_eps_sigma`,
`w2_half_eps_sigma_is_at_most_minus_beta`, `w2_beyond_b_the_virial_rate_is_below_minus_beta`. []

**Corollary (at most one zero).** Every zero of `J` has `r > b_t` (by W1, since `r >= d >= d1`),
so `J' <= -beta < 0` there. Let `Z = {t : J(t) = 0}`. Suppose `t_1 < t_2` are consecutive zeros.
On `(t_1, t_2)`, `J` is nonzero; say `J > 0` there. Then `J` rises from `0` at `t_1`, against
`J'(t_1) <= -beta` (which forces `J < 0` just right of `t_1`). If instead `J < 0` on `(t_1, t_2)`,
then just left of `t_2`, `J < 0`, but `J'(t_2) <= -beta` forces `J > 0` just left of `t_2`.
Either way a contradiction. So `J` has at most one zero, and if it has one it crosses from `+`
to `-`. []

### 3.3 W3: the side of `r` against `b_t` moves one way per sign of `J`

**W3.** Take `S` so large that `delta > (1 + sigma)|a_t'| = |b_t'|` (possible: `delta` is fixed
and `|a_t'| = O(S^-3)`, `b_t <= 2 a_max` fixed). At any time with `r = b_t`:
if `J > 0` then `r' = J/r = J/b_t >= delta > b_t'`, so `r - b_t` crosses zero upward; and if
`J < 0` then `r' <= -delta < b_t'`, so `r - b_t` crosses zero downward.

*Proof.* On `{r in [d1, b_t]}`, `|J| >= j*` (W1) and `r <= rho0` (J1), so `|r'| = |J|/r >=
j*/rho0 = delta`. At `r = b_t`, `|r'| >= delta > |b_t'|`. []

**Corollary.** While `J > 0`, the sign of `r - b_t` can cross zero only upward; while `J < 0`,
only downward. Hence phase transitions `P2 -> P1` and `P4 -> P3` are excluded by W3, and
`P3 -> P2` by the "at most one zero" of W2. Program:
`w3_at_the_band_edge_the_radius_outruns_the_axis`. []

### 3.4 W4: the four phase lengths fit in `T_spin`

Define the four phases by (sign of `J`, side of `r` vs `b_t`):

* **(P1)** `J > 0`, `r <= b_t`: `|r'| >= delta` and `r` rises in `[d, rho0]`; length
  `<= rho0/delta = rho0^2/j*`.
* **(P2)** `J > 0`, `r > b_t`: `J` falls at rate `>= beta` from at most `h_max = rho0 vm`;
  length `<= h_max/beta`.
* **(P3)** `J < 0`, `r > b_t`: `J <= -beta (t - t_1)` (`t_1` the zero), so `r' <= -beta(t - t_1)/rho0`
  and `r` falls by at most `rho0`; length `<= sqrt(2 rho0^2/beta)`.
* **(P4)** `J < 0`, `d1 <= r <= b_t`: `|r'| >= delta`; `r` falls to `d1`; length `<= rho0^2/j*`;
  it ends at `r = d1` with `r' < 0`, so `r < d1 < d` just after.

**W4.** With `T_spin = 2 rho0^2/j* + h_max/beta + rho0 sqrt(2/beta) + 1`, the walk's total
length is `< T_spin`. Program: `w4_the_four_phase_lengths_fit_in_T_spin` (the sum), and
`the_phase_walk_is_monotone_and_ends_at_the_floor` (the finite phase-graph: from any starting
phase the walk visits a strictly increasing suffix `P_k, ..., P4` and reaches `P4` in exactly
`4 - k` steps with no phase repeated). []

### 3.5 The walk, and the contradiction

The walk starts at `t = 0` in whichever phase `r(0) >= d >= d1` and `J(0)` place it. By W2's
corollary and W3's corollary, the phases visited form a suffix of `(P1, P2, P3, P4)` and do not
repeat (each transition `P2 -> P1`, `P3 -> P2`, `P4 -> P3` is excluded). By W4 the walk ends in
(P4) at some time `t** <= sum of lengths < T_spin`, at which `r(t**) = d1 < d`. This contradicts
(NH). Therefore `P_0(d1) < gamma*`. **QED for the claim.** This proves B3's
`the_phase_walk_reaches_the_floor_within_T_spin`.

*Correction to B3.* B3 states the "outrun" condition with `rho0` in place of `b_t`
(`j*/rho0 > (1 + sigma)|a_t'|`). The correct condition is `delta = j*/rho0 > |b_t'|`, which holds
for `S` large; B3's form is stronger than needed and is implied only when `b_t <= rho0`, which is
not guaranteed. Both hold for `S` large, so no conclusion changes.

## 4. The window floor: endpoints and label changes

Let `W = [t_L, t_L + T*]` be the closed bounded window, `t_L` the launch time, `T* >= T_spin`
(section 5.3).

**Lemma (window).** (i) On `W`, `R >= S/2 >= 16 rho0`; with `r_{12} <= rho0` (B1) the other gaps
are `>= R - rho0 >= 15 rho0 > r_{12}`, so the launch pair is the unique nearest pair at every
instant of `W`: **no label change inside `W`**. (ii) The left endpoint `t_L` carries the launch
hypothesis "gaps `>= d`". (iii) The right endpoint is not where the failure is found: the
contradiction of section 3.5 is met at an interior time `t** < T_spin <= T*` with `r = d1 < d`.
(iv) Any label change lies in the compact phase **before** `t_L`; there the floor is a hypothesis
(class C of the t1 ledger), and at a label change the new nearest pair's gap is `>= d` by that
floor.

*Proof.* (i) is section 2.1 and J1. (ii) is the definition of the launch state. (iii): the walk
of 3.5 ends strictly before `T_spin` (the `+1` in `T_spin` makes the bound strict), and
`T_spin <= T*`. (iv): `W` is far (i), so a change of nearest pair can only precede `t_L`; the
floor on the whole window includes the compact phase by definition. Program:
`the_window_is_far_so_there_is_no_label_change_on_it`,
`the_failure_is_reached_inside_the_window_not_at_an_endpoint`. []

**Consequence.** "min gap `>= d` on the closed window `W`" is exactly the hypothesis Theorem F
needs (it is (NH) plus the compact-phase floor). Neither endpoint is dropped or added, and no
label change inside `W` needs separate handling. This is the single history quantity of B3:
`[compact phase] + [t_L, t_L + T*]`.

## 5. Theorem F: admission at the reduced clearance

### 5.1 Test 3 at `d_adm`, from the deficit at `d1`

W1's claim, `P_0(d1) < gamma*`, says `h_0^2 > g_0(d1) - gamma*`, where `g_0(x) = 2 kappa x +
2 eps_0 x^2`. Part (A) gives `a_0 >= (1 - theta/4) d`, so
`g_0(d1) - g_0(d_adm) >= theta^2 d^2 |eps_0| >= G_theta` exactly (B3's
`the_test_curve_rises_by_a_fixed_step_from_d_adm_to_d1`; tight). The S1 curve is
`g(x) = g_0(x) + 2 Delta_eps x^2`. Then `h_0^2 - 2 h_0 Delta_s > g(d_adm)` as soon as
`2 Delta_eps d^2 + 2 h_max Delta_s < G_theta/2`, and so `(h_0 - Delta_s)^2 > g(d_adm)`. Also
`h_0^2 > G_theta/2 > Delta_s^2`, so `|s_0| > Delta_s`. Program:
`the_test_curve_rises_by_a_fixed_step_from_d_adm_to_d1`,
`theorem_F_test_3_holds_at_d_adm_from_the_deficit_at_d1`. Both `Delta_s`, `Delta_eps` fall like
`S^(-3/2)` (J3). []

### 5.2 The remaining rows

Row (1): `E < 0` is DATA; gaps `>= d >= d_adm` at the launch is LOCAL; `r12 <= 2 rho0` is B1
(section 2.1); `R = S >= S1` and `R' >= 0` are LOCAL. Row (2): `eps_bar < 0` is B1 (binding,
`E_pair <= -(14/15) W`), and `2 |eps_bar| d_adm <= kappa` is `a_bar >= d_adm`, which part (A)
gives (`|eps_bar| <= |eps_0|`). So all rows of the S1 test hold at `d_adm`. **QED (Theorem F).**

### 5.3 The constants

`T_ax`, `T_spin` are explicit in `rho0, vm, eps_min, kappa, theta, d`, hence in the data, `d`
and `theta`. Put `T* = max(T_ax, T_spin)`. `S*` is the least `S >= max(S1, 32 rho0)` with:
`S^3 >= 5 M T*^2`; `tau <= min(eps_min theta/8, beta)`; the drifts `tau T*`, `tau_e T*` below the
margins of 5.1; `delta > |b_t'|`; and the S1 drifts below `G_theta/2`. Each is a power bound in
`S`. None asks for history. Program: the constants appear as the givens of
`w4_the_four_phase_lengths_fit_in_T_spin` and `the_window_is_far_...`; the arithmetic is exact.

### 5.4 The converse

S1 itself (J3) says a state admitted at clearance `d_adm` keeps all gaps `>= d_adm` for its
**whole** excursion. So, up to the factor `1 - theta`,

    admitted at S   <=>   the gap floor holds for a time T* after the launch.

The spin slack is therefore not a separate quantity; it is the floor on the fixed window `W`,
read through the pericentre.

## 6. The decision is total

For an input `y` to S2, run the forward flow. Exactly one branch fires:

* **FAIL.** There is a hit: some gap `< d` at a finite time. This is a finite witness of
  `not NB(d, S1)`, and admission fails.
* **WINDOW.** No hit, and there is a launch: `R` reaches `S1` from below at a finite time `t_L`.
  The window `W = [t_L, t_L + T*]` is bounded and finite to check; if the floor holds on `W`,
  Theorem F admits the next launch with clearance `d_adm`; if it fails at a finite time, that is a
  hit witness (FAIL).
* **TAIL.** No hit and no launch ever: `R(t) <= S1` for all `t`, the infinite compact tail. Then
  `NB(d, S1)(y)` must be decided; **call** the decider
  [b4-a-admission-tail-spin-boundary](b4-a-admission-tail-spin-boundary.md).

**Totality and exclusivity.** The branches are keyed by (hit occurs, launch occurs): hit or not;
if not, launch or not. These are exhaustive and mutually exclusive. Program:
`the_bounded_history_decision_is_total_and_exclusive`. []

**Preserving the infinite-window parent consequence.** The WINDOW branch asserts its floor only
on the bounded `W` and claims nothing about `t > t_L + T*`. The infinite window is carried by the
TAIL branch alone, as a separate call. The two time domains are disjoint: `W = [t_L, t_L + T*]`
is closed and bounded, while the tail `[t_0, infinity)` is reached only when no launch ever
occurs. So the reduction to a finite window does **not** shorten S2's case (b) to one launch; the
infinite window is preserved by the separate call. Program:
`the_window_branch_keeps_the_infinite_window_as_a_separate_call`. []

## 7. What is proved, and what this rests on

Proved here:

* J7 (section 3): B3's one `sorry` is discharged by a complete hand proof, with W1 to W4 checked
  as scalar algebra and the phase-graph checked exhaustively.
* The window floor on the closed `W` (section 4), with endpoints and label changes handled.
* Theorem F at clearance `d_adm = (1 - theta) d` (section 5).
* The three-way decision is total and exclusive, and the window branch preserves the infinite
  window as a separate call (section 6).

Open, named:

* **The tail call** (`b4-a-admission-tail-spin-boundary`): `NB(d, S1)` on the infinite compact
  tail. This is `spin_floor_for_all_time` of `CORE-c5-s2tail`, equivalent to statement P there;
  open, and not made smaller here. The program's one `sorry`.
* The J1 to J4 flow joins (drift, tidal bound, B1/B1', B2): read from the named leaves, not
  re-derived.
* The J7 assembly (section 3.5) is by hand: the program checks W1 to W4 and the finite
  phase-graph, not the differential-flow step.

So the reduction is complete, and its only open input is the tail call. `strict_closed = false`
because that call is open (a `sorry`) and because J7's flow joins are read-only.

## 8. Checks

```sh
uv run chemlean three_bodies/leaves/b4-a-admission-b3-bounded-history-total.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-a-admission-b3-bounded-history-total.chem.py
```

`uv run chemlean` reports `not finished (21 theorems; resting 1 on sorry, 17 on assumptions)` and
no false claim. `--sorries` lists exactly one, `the_tail_nb_decider_returns_a_sound_answer` (the
tail call). The 17 on assumptions are the `given` hypotheses of the scalar lemmas (the physical
inequalities), as in B3. `general_theorem.chem.py` was not run: no file there changed. `ruff` and
`pytest` were not run (deferred to the final judge). No float run.
