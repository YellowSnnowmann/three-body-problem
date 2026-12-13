# b4-s2-tail-turn-margin-core: the turn-margin core of S2

Group `s2-tail`, core problem c5-s2tail, strategy B (margins at turns, not at switches).
Kind: textbook core, tractability 2/5. Covers residual ids **s2-tail-r13** (B1 far
geometry), **-r14** (B2 turn margin) and **-r15** (B3 admission).
Program: `b4-s2-tail-turn-margin-core.chem.py`.

**Status: proved-conditional.** The whole algebraic core is shown by the program
(B1, the one radius, the two widths, the strict-pair section, the scalar RR'' identity,
the turn bound, the pinch lower and upper, the sharp `104/441` and the relaxed `2/21`,
the limit `u_P R -> c_k`, the clearance arithmetic, the phase-length sum, the ledger).
Exactly **one** step is a named hand proof: the four-phase walk `J7`, written out in
section 10. It is the single `sorry`. Not strict-closed: one hand join (`J7`), the model
inputs listed in section 3, and the cross-node pointer to S1 in section 12.

**What changed against the earlier version of this file.** That version recorded
**seven** `sorry`s. Six of them were not gaps in this argument. `J2` and `J5` are the
Jacobi change of variables and its energy and angular-momentum splits — the definitional
model of the setting (M1-M4 below): their scalar consequences are now checked, and the
change of variables itself enters as a `given` hypothesis. `J-norm` and `J8` are one-line
elementary facts (the reverse triangle inequality on the distance identities, and the
continuity that makes the strict innermost pair locally constant), also `given`, with their
algebra checked. `J6` (collinear invariance) is used only for B3's regression state, which
is not part of this lemma's claim, and is dropped. `J-launch` (the S1 launch test) is a
*cross-node reading* of node S1; the lemma's own claim does not rest on it and it is now a
pointer, not a dependency. Only `J7` remains.

## 1. Sources, read or quoted

| Source | Status |
| --- | --- |
| `c5-s2tail-B1-gap-bound-from-energy.md` | read in full. B1, the gap bound. |
| `c5-s2tail-B2-turn-margin-for-any-innermost-pair.md` | read in full. B2, the pinch and the limit. |
| `c5-s2tail-B3-admission-uses-only-the-turn-state.md` | read in full. B3, Theorem F. |
| `c5-s2tail-B5-what-is-left-of-the-margin-core.md` | read in full. The dichotomy, the open items. |
| `b4-s2-tail-b4-finite-jacobi-turn-foundations.md` | read in full. The same algebra with one radius; agrees with this file. |
| `b4-s2-tail-b4-finite-window-admission.md` | read in full. Theorem F completed; this file restates its reduction. |
| `s1-compact-launch-set-interval-validation.md` | read: header, sources, joins, part 1. Named only. |
| `CORE-c5-s2tail.md`, `LEAF_B.md`, `CONTINUE.md`, `three_bodies/leaves/README.md` | read. The tree, residuals r13-r15, the current hard-core verdict. |
| note 107, notes 87/89, GMPS, Zhao, Fejoz, Herman | **not read here.** Named only where a source leaf names them. Nothing rests on them. |

No paper was used in this file. No web search. No float run.

## 2. Statement

Setting: `G = 1`, masses `m_i > 0`, centre of mass at rest, `E = T - U = -W < 0`,
`Sigma = m_1 m_2 + m_1 m_3 + m_2 m_3`, `b_0 = Sigma/W`. For a pair `{i,j}` with far body `k`:
`q = x_j - x_i`, `r = |q|`, `Y = x_k - c_ij`, `c_ij = (m_i x_i + m_j x_j)/mu`,
`mu = m_i + m_j`, `M = mu + m_k`, `R = |Y|`, `c_k = m_k mu`, `f = m_k mu/M`,
`nu = mu m_k/M`, `E_pair = (m_i m_j/mu)|q'|^2/2 - m_i m_j/r`, `u_P = E_pair - E`,
`Phi = m_k(m_i/d_i + m_j/d_j)` with `d_i, d_j` the far gaps.

A **turn** is a time with `R > S`, `R' = 0`, `R'' <= 0`, at which `P = {i,j}` is the
innermost pair and its far body is `k`.

**Lemma (turn-margin core).**

1. **B1.** At every time the smallest gap obeys `gmin <= b_0`. It holds for every orbit
   with `E = -W < 0`, gate or not, floor or not.
2. **B2.** At every turn with `R > S >= 6 b_0`, for whichever pair is innermost,
   `gmin <= r <= b_0` and `(2/21) c_k/R <= u_P <= c_k/(R - b_0)`. With the one constant
   `Lam = |L| + max_P sqrt(2 m_r b_0 (c_k/5 + m_i m_j))`,
   `c_k - (c_k b_0 + Lam^2/(2 nu))/R <= u_P R <= c_k + 2 c_k b_0/R` for `R >= 2 b_0`, so
   `u_P R -> c_k` along turns with `R -> infinity`. No gate and no switch history is used.
3. **Theorem F (B3, corrected).** Fix the data, `d > 0` and `0 < theta <= 1`. There are
   explicit `T*` and `S*` such that for a section `S >= S*`, a launch state at `R = S`
   that meets the local rows and keeps every gap `>= d` for time `T*` after the launch
   has the S1 admission rows (tests 1, 2, 3) at `S` with clearance `d_adm = (1 - theta) d`.
   Every condition of admission is then one of: a condition on the data or on the launch
   state (with B1); the STAY margin at a turn, which B2 gives from the turn state alone;
   or **one history quantity, the gap floor `>= d` on the single bounded window**
   `[t_L, t_L + T*]` together with the compact phase before it.

Parts 1 and 2 are the margin; part 3 turns admission into the window floor. The program
checks the algebra; section 3 lists what is `given`, and section 8 is the one hand step.

## 3. Joins no program checks

These are the inputs of the leaf. The program checks their *consequences*; none is a
gap in the program's argument, and each is a definitional fact of the setting or an
elementary fact that lives outside chemlean.

**Model inputs (definitional — the Jacobi change of variables).**

* **M1. The energy split.** `E = E_pair + (f/2)|Y'|^2 - Phi`, so `u_P = Phi - T_out`,
  `T_out = (f/2)|Y'|^2 = (nu/2)|Q'|^2 >= 0`. The kinetic energy in the pair/far
  coordinates splits because `c_ij` is the pair centre (the cross term vanishes). Taken
  as `given` in `the_energy_split_and_the_upper_turn_bound`.
* **M2. The angular-momentum split.** `L = L_p + L_o`, `L_p = mr q x q'`, and at a turn
  `|L_o|^2 = 2 nu R^2 K`. Taken as `given` in `u_times_R_tends_to_c`.
* **M3. The RR'' identity.** `R^2 = Q.Q` gives `R R' = Q.Q'` and
  `R'^2 + R R'' = |Q'|^2 + Q.Q''`. Its scalar rearrangement is **checked** by
  `the_rr_double_prime_identity`; the differentiation itself is a model input.
* **M4. The turn bound.** Newton gives `Q'' = -(M/mu)[m_i F(Q+a_j q) + m_j F(Q-a_i q)]`,
  `F(x) = x/|x|^3`, and Cauchy–Schwarz on each term gives `-Q.Q'' <= M R/(R - b_0)^2`.
  At a turn this gives `T_out <= B_k R/(2 (R - b_0)^2)`. Its scalar consequence is
  **checked** by `the_turn_bound_on_the_outer_kinetic_energy`; the force law and the
  bound are model inputs.

**Elementary facts (one line each, listed so nothing is hidden).**

* **J-norm.** The reverse triangle inequality on the two vector identities
  `x_k - x_i = Y + a_j q`, `x_k - x_j = Y - a_i q` gives `R_A - r <= d_i, d_j <= R_A + r`,
  and `R_A <= max(d_i, d_j)`. Its scalar consequence is **checked** by
  `the_radius_sandwich_from_the_reverse_triangle`.
* **J-strict.** Gaps are continuous, so the strict innermost pair is locally constant;
  beyond `3 b_0` (hence beyond `S_1 = 8 b_0`) a turn is a smooth local maximum of one
  fixed `R_ij`. The arithmetic is **checked** by `beyond_the_section_the_pair_is_strict`.

**One hand proof (a step of the argument, not an input).**

* **J7. The four-phase walk.** Written out in section 8. This is the single `sorry`,
  `the_four_phase_walk_reaches_d1_within_T_spin`. It is a proof step and not a `given`
  because, unlike M1–M4, it is not a fact of the setting: it is the contradiction
  argument that turns the window floor into admission.

**Cross-node pointer (not a dependency).**

* The S1 launch test and its excursion theorem (`s1-compact-launch-set-interval-
  validation` sections 2 and 3). The word "admitted" is the S1 test; the test's
  *excursion theorem* is node S1's and is **not** used by this lemma's claim. See
  section 12.

## 4. Step B1: the smallest gap is at most b0

`E = T - U = -W` with `T >= 0` gives `U = T + W >= W`. Each of the three terms of
`U = sum m_a m_b / r_ab` is at most `m_a m_b / gmin`, so `U <= Sigma/gmin`. Hence
`W <= Sigma/gmin`, i.e. `gmin <= b_0 = Sigma/W`. Program
`the_smallest_gap_is_at_most_b0`. This holds at every time and replaces note 107's gate
hypothesis `r_ij <= b`: it needs no gate, no floor and no history. (Strictly `T > 0`
gives `gmin < b_0`.)

## 5. One radius (Reading A, B, C) — resolves the Reading-C residual

B1 left the reading of `R` open: the total-barycentre radius `R_C = |x_k - c_G|` was not
shown to agree with the pair-centre radius `R_A = |x_k - c_ij|`. It is in fact exact:

* `M (x_k - c_G) = (M - m_k) x_k - (m_i x_i + m_j x_j) = mu (x_k - c_ij)`, so
  **`R_C = (mu/M) R_A`** as an equality of lengths
  (`reading_C_is_a_mass_multiple_of_reading_A`).
* The reverse triangle inequality (J-norm) on the two vector identities
  (`the_far_gaps_are_reading_A_plus_a_pair_vector`) gives `R_A - r <= d_i, d_j <= R_A + r`
  and `R_A <= max(d_i, d_j)`, so `R_A <= R_B <= R_A + r` for the largest-gap reading
  `R_B = diam` (`the_radius_sandwich_from_the_reverse_triangle`).

So the three readings differ by the mass factor `max(2, M/mu)` and nothing else
(`reading_C_is_bounded_by_reading_A`). **Resolution.** Adopt Reading A for the turn
radius, as B2 does. Then a statement phrased in Reading C is the same statement with `R`
replaced by `(mu/M) R` and every radius constant multiplied by the explicit mass factor
`M/mu`. In particular the limit of part 2 reads `u_P R_C -> (mu/M) c_k` in Reading C, and
the pinch lower bound reads `(2/21)(mu/M) c_k/R_C`. No mass factor is lost: it is carried
in the open. Nothing new to prove; the residual is bookkeeping, now done.

## 6. The two widths `b` and `b0` — resolves the width residual

B2 flagged that `b_0 = Sigma/W` may differ from note 107's gate width
`b = B/(W - A/d)`, `A = m_j m_k`, `B = m_i(m_j + m_k)`, `Sigma = A + B`. The two are
ordered by one comparison (`gate_width_below_b0_when_the_floor_exceeds_b0`,
`b0_below_gate_width_when_the_floor_is_below_b0`):

    b <= b0   <=>   d >= b0      (equivalently d >= Sigma/W).

**Resolution.** The two widths live in different places and are never substituted for
each other. The turn margin of part 2 uses the energy width `b0`, available at every time
by section 4. The launch gate of note 107 uses `b`, from the same mass constants. When the
hit floor satisfies `d >= b0`, `b <= b0` and the section `S = max(S1, 6 b0)` already
covers the gate; when `d < b0`, `b > b0` and the section is raised to `6 b` with `b`
explicit — and then `R >= 6 b > 6 b0`, so the pinch of part 2 still applies with `b0`. So
using `b0` in the turn pinch loses no mass factor; the section simply follows the ordering
`d` vs `b0`. This is the exact form of the finite-jacobi leaf's Lemma 2.2, re-checked here.

## 7. Step: the strict-pair section S1 = 8 b0

At a time with `R >= S1 := 8 b_0`, section 4 gives `r = gmin <= b_0 = S1/8 <= R/8`, so
`R - r >= 7R/8 > r`; the two other gaps exceed `R - r > r`, so the innermost pair is
strict and, being an open condition, locally constant (J-strict). So beyond `S1` a turn is
a smooth local maximum of one fixed pair's radius, and the no-kink case is closed. The
lemma's own section `6 b_0` is below `S1`; there the strong constant `104/441` is not
available but the relaxed `2/21` is (section 8).

## 8. Step B2: the pinch and the limit

**Upper half.** `E = E_pair + T_out - Phi` (M1), so `u_P = Phi - T_out`. `T_out >= 0` and
`Phi <= c_k/(R - r)` (from `d_i, d_j >= R - r`, J-norm) give `u_P <= c_k/(R - r)`; with
`r <= b0` this is `u_P <= c_k/(R - b0)` (`the_energy_split_and_the_upper_turn_bound`,
`the_upper_turn_bound_uses_b0_for_r`).

**Lower half, sharp (S1 section).** At a turn `R' = 0`, `R'' <= 0` give `|Q'|^2 <= -Q.Q''`
(M3), hence `T_out <= c_k R/(2 (R - r)^2)` (M4). With `8 r <= R`,
`Phi >= c_k/(R + r) >= 8 c_k/(9 R)` and `T_out <= 32 c_k/(49 R)`, so
`u_P >= (8/9 - 32/49) c_k/R = 104 c_k/(441 R)` (`the_turn_margin_lower_bound`).

**Lower half, relaxed (6 b0 section).** With `R >= 6 b0` and `r <= b0`,
`u_P >= c_k/(R + b0) - c_k R/(2 (R - b0)^2) >= (2/21) c_k/R > 0`
(`the_margin_relaxes_to_two_over_twentyone`). The two constants are the same pinch at two
sections, `104/441 >= 2/21` (`the_two_margin_constants_agree`). Both are positive, so the
pinch gives `u_P > 0` at every turn beyond `6 b0`.

**The angular form and the limit.** At a turn `Q.Q' = 0`, so `K = |Lo|^2/(2 nu R^2)` (M2).
The outer spin is bounded by `|Lo| <= Lam` with `Lam` mass-, `W`- and `|L|`-dependent (B2
step 5, using the exact pair angular momentum, no lower bound on the gaps). Then
`c_k - (c_k b0 + Lam^2/(2 nu))/R <= u_P R <= c_k + 2 c_k b0/R` for `R >= 2 b0`
(`u_times_R_tends_to_c`). Both edges tend to `c_k`; the sandwich shrinks to `c_k`
(`the_sandwich_shrinks_to_c`): for every `eps > 0` and `R >= max(D/eps, E/eps)` (with
`D = c_k b0 + Lam^2/(2 nu)`, `E = 2 c_k b0`), `|u_P R - c_k| <= eps`. So **`u_P R -> c_k`**.

**Locality.** Every input of the pinch is the data or the state at the turn
(`the_pinch_uses_only_the_turn_state_and_the_data`): `R`, `Phi`, `T_out`, `R' = 0`,
`R'' <= 0`, plus the data `b0`, `c_k`. No gate width, no switch time, no switch count. At
every pair change the margin is computed afresh from that turn's state. In particular the
turn margin is a pointwise state function and needs **no subtree-H input**: if H holds and
gives a diameter bound `D_max`, the same pinch reads `u_P >= 104 c_min/(441 D_max)`, but
this leaf proves the margin without H.

## 9. Step B3: Theorem F, and what it reduces admission to

Fix `d > 0`, `0 < theta <= 1`. Put `S1 = 8 b0` (section 7), `rho0 = b0`,
`d1 = (1 - theta/2) d`, `d_adm = (1 - theta) d` so `0 <= d_adm <= d1 <= d`
(`the_two_clearances_follow_from_d_and_theta`). Let `eps_min = (13/15) W/m_r`,
`G_theta = theta^2 d^2 eps_min`, `gamma* = G_theta/2`, `j*^2 = gamma*/2`,
`a_max = kappa/(2 eps_min)`, `sigma = min(1, theta d eps_min/(2 kappa))`,
`beta = eps_min sigma/2`, `T_ax = 2 (X + Y)/c` (`X = 2 rho0 vm`, `Y = rho0 sqrt(c)`,
`c = eps_min theta/4`), `T_spin = 2 rho0^2/j* + h_max/beta + rho0 sqrt(2/beta)`,
`T* = max(T_ax, T_spin)`; and `S*` the least `S >= max(S1, 32 rho0)` with the finitely many
power bounds of B3 section 6.6 (`the_spin_window_constants_are_explicit`,
`the_phase_length_bounds_sum_to_T_spin`).

**Theorem F.** Let `S >= S*`. Suppose the launch state at `R = S` meets the local rows
(`R' >= 0`, every gap `>= d`, the pair nearest) and that every gap stays `>= d` on
`[0, T*]` after the launch (hypothesis (NH)). Then the S1 test rows hold at `S` with
clearance `d_adm`. The proof is B3 sections 6.1 to 6.6, completed in
`b4-s2-tail-b4-finite-window-admission` sections 6 to 9; the two parts:

* **Part (A), the axis.** If the osculating axis `a_0 = kappa/(2|eps_0|)` were below
  `(1 - theta/4) d`, then with `r >= d` the virial rate `J' = 2 eps + kappa/r + q.T` would
  be `<= -eps_min theta/8`, so `w = r^2` would be concave at rate `c` and reach `0` within
  `T_ax = 2(X + Y)/c`, contradicting (NH). Hence `a_0 >= (1 - theta/4) d`, and by drift
  test 2 holds at `d_adm`.
* **Part (S), the spin.** If `P_0(d1) >= gamma*`, the parabola
  `P_t(x) = 2 eps_t x^2 + 2 kappa x - h_t^2` is high on `[d1, (1+sigma) a_t]` and its virial
  rate is `<= -beta` beyond, so the **four-phase walk** of `J = r r'` (section 10) forces
  `r < d` within `T_spin`, contradicting (NH). Hence `P_0(d1) < gamma*`, and a short
  computation gives test 3 at `d_adm`.

**Reduction.** The only rows that need more than the launch state are the spin slack, the
Case I and boundary axis rows, and the compact-phase floor. Theorem F shows the first three
follow from the gap floor on `[t_L, t_L + T*]`. So

    admitted at S  <=>  the gap floor holds on the window  [t_L, t_L + T*]  (up to the factor 1 - theta),

and with the compact phase before the launch this is the one history quantity admission
needs (`the_window_floor_gives_the_clearance`). No switch-time quantity enters. (The
`<=>`'s right-to-left direction is Theorem F; its left-to-right direction is the S1
excursion theorem, node S1's, and is not used by this lemma's claim.)

## 10. The four-phase walk J7 (hand)

At a turn, `J = q.u = r r'`. On `[d1, b_t]` (`b_t = (1 + sigma) a_t`) one has `|J| >= j*`,
so `|r'| >= j*/rho0`; for `r >= b_t` one has `J' <= -beta`. Facts: (1) `J` vanishes only
where `r > b_t`; (2) at a zero `J' <= -beta < 0`, so `J` crosses zero at most once, from
`+` to `-`; (3) at `r = b_t`, `|r'| >= j*/rho0 > |b_t'|`, so `r - b_t` crosses zero only
outward while `J > 0` and only inward while `J < 0`. Hence the walk visits the four phases
`P1` (`J>0`, `r <= b_t`), `P2` (`J>0`, `r > b_t`), `P3` (`J<0`, `r > b_t`), `P4`
(`J<0`, `d1 <= r <= b_t`), each at most once, in that order, with lengths at most
`rho0^2/j*`, `h_max/beta`, `rho0 sqrt(2/beta)`, `rho0^2/j*`. So within `T_spin` the walk
reaches `r = d1` with `r' < 0`, contradicting (NH). This is the one named `sorry`; section
12 says why it is a hand step and not expressible as a `rates` list.

## 11. The ledger: data, launch state, or the window floor

`every_admission_condition_is_data_launch_state_or_the_window_floor` checks the table: the
energy sign and the pair identity are data or B1; the axis, spin and STAY margin rows that
need more than the launch state need exactly the gap floor on one bounded window (class
FLOOR); no row names a switch time, a gate or a carried margin. This is the (Sw)-free
interface B3 asks for: the `per_switch_loss_c` of `s2-switch-certificate-carry` and the
183 ungated levels are off the margin path.

## 12. The precise obstruction: why this leaf is not strict-closed

Strict closure needs every step shown with no `sorry`, no read-only join and no open
reduction. Three separate things stand in the way, and each is intrinsic rather than a
lack of effort:

1. **The phase walk `J7` is not a `rates` motion.** chemlean follows a motion with
   `lasts`/`event`, which fix one rate formula for a whole path: "a force that changes when
   a body crosses a line cannot" be written, because an `if` on unknowns picks one formula
   once (`docs/specs/cases.md`). The walk's governing inequality for `J'` changes when `r`
   crosses the *moving* level `b_t = (1 + sigma) a_t`, and the walk is a case analysis over
   *which* phase comes next. No chemlean construct represents a piecewise sign walk, and
   none of `lasts`, `event`, `happens`, `reaches`, `joined` applies. So `J7` is a genuine
   hand proof.
2. **The model inputs M1–M4 are not expressible.** chemlean has no differentiation and no
   vectors, so the Jacobi change of variables, the splits and the RR'' identity cannot be
   derived inside a `*.chem.py`. They are the setting, and enter as `given` hypotheses. A
   library program stating them does not exist to `use`.
3. **The S1 test is another node.** The word "admitted" is the S1 launch test, and its
   excursion theorem is node S1's. This leaf is careful to rest its claim on the S1 *rows*
   at `d_adm` (proved here), not on the S1 *theorem*; but any statement that a launch is
   "admitted and then keeps the floor" reaches into S1 by reading.

So the leaf closes its own finite and algebraic content, and the residual is exactly:
**one hand proof (`J7`) and the listed model and elementary inputs.** It is not an open
mathematical reduction, and it does not rest on any subtree-H input.

## 13. Residual ids, and what remains open

* **s2-tail-r13 (B1 far geometry).** The gap bound (section 4), the strict-pair section
  (section 7) and the one radius (section 5). Covered; joins J-norm, J-strict.
* **s2-tail-r14 (B2 turn margin).** The pinch `(2/21) c_k/R <= u_P <= c_k/(R - b0)`, its
  sharp form `104/441`, and the limit `u_P R -> c_k` (section 8). Covered; joins M1–M4.
* **s2-tail-r15 (B3 admission).** Theorem F, the reduction to the window floor, and the
  ledger (sections 9, 11). Covered as a reduction; joins M1, M3, M4, J7.

Not covered, and not claimed: the all-time core. The lemma reduces admission to a bounded
window but does **not** decide the infinite compact tail. What stays open (with the leaves
that own it):

1. **NB(d, S1).** The all-time gap floor on the compact tail; equivalently the spin floor
   `|ell_P(t)| >= sigma_0 > 0` for all time (`r2-g3-s2-tail-floor-invariant`,
   `c5-s2tail-B5`). `spin_floor_for_all_time`.
2. **Q_II.** `sup R_n < infinity` for every rational start with no hit and no final
   departure (`is_kind_O_empty_in_case_II`; B4/B5, statement P of `CORE-c5-s2tail.md`).
   This is what would turn the pinch's pointwise margin into a common margin
   `(2/21) c_min/sup R_n`. The pointwise pinch cannot decide it (B5: `u_n R_n` stays
   between two constants in kind O).
3. **ID.** Which pair is nearest at the next launch (`L4`).
4. **The S1 feed.** Whether the S1 drift leaves (DR, uniform `S*`) can use the turn margin
   in place of a carried launch margin (B5 section 7). Unchecked.

No node closes. The lemma removes the switch from the interface and pins admission to one
bounded window; the decision `sup R_n < infinity` (Q_II) remains the open core.

## 14. Checks

```sh
uv run chemlean three_bodies/leaves/b4-s2-tail-turn-margin-core.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-turn-margin-core.chem.py
uv run ruff check three_bodies/leaves/b4-s2-tail-turn-margin-core.chem.py
uv run ruff format --check three_bodies/leaves/b4-s2-tail-turn-margin-core.chem.py
```

`uv run chemlean` reports: no false theorem or assertion, and

    not finished (26 theorems; resting 2 on sorry, 21 on assumptions)

The 21 "on assumptions" are the `given` hypotheses of each theorem (positivity of the
masses, `theta <= 1`, `8 r <= R`, the model inputs M1–M4, J-norm, and so on); they are
listed in section 3, not hidden. The 2 "on sorry" are the four-phase walk and the core
theorem that uses it. `--sorries` lists one gap,
`the_four_phase_walk_reaches_d1_within_T_spin`, `waiting for` `the_turn_margin_core`.
`ruff check` and `ruff format --check` pass. No float run. Only the two files of this leaf
were written; no old leaf or chemlean file was edited, and nothing was committed.
