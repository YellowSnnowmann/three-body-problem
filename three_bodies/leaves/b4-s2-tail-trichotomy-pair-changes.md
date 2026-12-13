# b4-s2-tail-trichotomy-pair-changes (round 2): the trichotomy, its obstruction, and the Case window

Serves the non-H fleet, group s2-tail. Covers inventory residual IDs `s2-tail-r5` (trichotomy with
pair changes) and `s2-tail-r16` (B4 trichotomy). It attacks the trichotomy lemma itself.

**Status: reduced.** The earlier revision of this file proved the equivalence as a *relabelling* of
the open core and left six program `sorry`s. This round changes three things; it does not repeat the
reduction for its own sake.

1. **Every step is now shown.** The program is **sorry-free** (`--sorries` lists nothing). The
   physical and analytic inputs are written out as hand joins J1, J2', J3, J5, J1', J6, J7 in
   section 7; `NFD` is a definition, not a reading join. The equivalence itself is a theorem.
2. **A precise obstruction (section 5, checked).** The turn-wise estimates of the pinch are
   satisfied by turn-data with `R_n` arbitrarily large, so **the equivalence cannot be upgraded to a
   bound by the pinch and the turn geometry alone**. This is the honest form of "the reduction is not
   a smaller problem": it is now proved, not asserted.
3. **The one place the reduction shrinks the core (section 6, checked).** A margin of positive
   square implies a finite radius ceiling, and the pair virial supplies such a margin whenever
   `2 W d > Q_2 := max over pairs of m_a m_b`. So **a kind-O orbit forces `2 W d <= Q_2`**: `Q_II` is
   confined to the single Case II window `{2 W d <= Q_2}`. (The m2-transfers group states the same
   fact for pair changes in `b4-m2-transfers-b3-trichotomy.md`, read; it is re-derived here in this
   leaf's `Rmax` setting and is new to the s2-tail group.)

Program: `b4-s2-tail-trichotomy-pair-changes.chem.py` — runs clean, 20 theorems, no failed step, no
`sorry`. Exact results in section 9.

## 1. Sources, and whether they were read

| Source | Status |
| --- | --- |
| `c5-s2tail-B4-trichotomy-with-pair-changes.md` (all) and program | **read in full.** The earlier reduction; its section 3 separation and section 5 bounds are reused. |
| `c5-s2tail-B5-what-is-left-of-the-margin-core.md` (all) and program | **read in full.** Its B1-B4 facts, Theorem 4.1 and the far-set Lemmas 3.1-3.3 are the model for sections 4 and 7. |
| `r2-g3-s2-caseII-restated-trichotomy.md` (all) | **read in full.** Theorem T, (U), (L), **Theorem V** (the pair virial) and section 8.3 (Case I). Section 6 here adapts Theorem V from a frozen pair to `Rmax` turns. |
| `r2-g4-ledger-K3-margin-from-diameter-bound.md` (all) and program | **read in full.** The `104/441` split of sections 4.2 and 7.4 is its section 3. |
| `b4-m2-transfers-b3-trichotomy.md` (sections 1-10) | **read.** Proves the same Case-window corollary for pair changes. Cited; not the source of section 6's proof. |
| `b4-s2-tail-b4-analytic-kind-o-arithmetic.md` (all) | **read.** Its Prop 4.2 proves the Case-I exclusion for a *frozen* pair only. |
| `chemlean/docs/specs/language.md` | **read in full.** |
| `LEAF_B.md`, `CONTINUE.md`, `three_bodies/leaves/README.md`, `B-NONH-AUDIT.md`, `CORE-c5-s2tail.md` | **read.** The tree, the residual ids, the hard-core verdict. |
| Outside literature (GMPS, Zhao, Fejoz, Herman, Sitnikov, Chazy, Moeckel) | **none used, none read.** |

`the_end_state.chem.py` and `fact_what_is_left.chem.py` are **not** read here: `NFD` is defined in
section 2, so nothing depends on the reading. `S1` enters only through `S1 >= 8 b0`.

## 2. Setting and definitions

`G = 1`. Masses `m_1, m_2, m_3 > 0`. `E = -W < 0`, `W > 0`. **NOHIT(d):** every gap is `>= d > 0`
for all `t >= 0`, so the motion exists for all time. **NFD (defined here):**
`liminf_{t -> infinity} diam(t) < infinity`, `diam` the largest gap.

    Sigma = m_1 m_2 + m_1 m_3 + m_2 m_3,   b0 = Sigma / W,
    delta = min over ordered pairs (a,b) of  m_a/(m_a+m_b)   in (0, 1/2].

For a body `k` with the other two `i, j`: `R_k = |x_k - c_ij|`, `c_ij = (m_i x_i + m_j x_j)/mu`,
`mu = m_i + m_j`, `M = mu + m_k`, `nu = mu m_k/M`, `B_k = m_k mu`. Let `Rmax(t) = max_k R_k(t)`,
`B_min = min_k B_k`, `B_max = max_k B_k` over the three far bodies, and `Q_2 = max over pairs {a,b}
of m_a m_b`.

**Section.** `S = max(S1, 8 b0, 2 b0/delta)`, `S1` the end-state size, taken `>= 8 b0`. (The floor
`8 b0`, not round 1's `6 b0`, is what the constant `104/441` needs; correction C1 of round 1.)

**Turn.** A time `t_n` with `Rmax(t_n) > S` that is a **local maximum of Rmax**. Write `R_n =
Rmax(t_n)`, `r_n` = the nearest gap at `t_n`. The **far body** of the turn is the `k` with
`R_k(t_n) = R_n`; its pair `{i,j}` is the other two. At the turn `u_n = E_pair(i,j) - E`.

**MG.** Some `e > 0` with `u_n >= e` at every turn. **BR.** `sup_n R_n < infinity` (sup of the empty
set is `0`; then MG is vacuous and BR holds).

## 3. The two one-sided bounds at a turn (arithmetic; program section A-B)

Fix a turn, pair `{i,j}`, far body `k`, `R = R_n`, `r = r_n`.

**(a) The nearest gap is at most `b0`** (at *every* time). `K >= 0` and `E = K - U = -W` give
`U >= W`; each term `m_a m_b/r_ab <= m_a m_b/g` for the smallest gap `g`, so `U <= Sigma/g`. Hence
`g <= b0`. No gate, no hit distance, no history. Program: `the_nearest_gap_is_at_most_b0`.

**(b) At a turn the far body is the third body of the nearest pair.** Let `{i,j}` have `r <= b0`,
`k` the third body, `D` the largest gap. `R_k` is the distance from `x_k` to a point of the segment
`[x_i,x_j]`, so `R_k <= D`; and `R_k >= D - b0`. For `i`, `R_i = |x_i - c(jk)| <= r + (m_k/(m_j+m_k))
r_jk <= b0 + (1-delta) D`. With `D delta > 2 b0` (`R_n > S >= 2 b0/delta`), `R_k > R_i, R_j`, and the
identification is **strict**, hence locally constant. Program: `the_far_body_has_the_largest_radius`,
`a_turn_radius_exceeds_the_largest_gap_over_the_section` (join J5).

**(c) Room.** `r <= b0` and `R >= S >= 8 b0` give `R >= 8 r`, `R - r >= 7R/8`, `R + r <= 9R/8`,
`R - r > 0`. Program: `a_far_turn_leaves_room_for_the_pair`.

**(Lower bound on `u`.)** By J2, `u = Phi - K_out`, `Phi = m_k(m_i/d_i + m_j/d_j)`,
`K_out = (nu/2)|Y'|^2`, `d_i, d_j in [R-r, R+r]` (J5). So `Phi >= B_k/(R+r) >= 8B_k/(9R)`. At a turn
`R' = 0`, and J2' gives `f h^2/R^3 <= B_k/(R-r)^2` with `f = nu`; hence
`K_out = f h^2/(2R^2) <= B_k R/(2(R-r)^2) <= 32 B_k/(49R)`. So

    u >= (8/9 - 32/49) B_k/R = 104 B_k/(441 R) >= 104 B_min/(441 R) > 0.            (L)

**(Upper bound on `u`.)** `Phi <= B_k/(R-r)` and `K_out >= 0`, so

    u <= B_k/(R - r) <= B_max/(R - r),   hence   u (R - r) <= B_max.               (U)

Program: `the_pair_potential_beats_eight_ninths_of_B_over_R`,
`the_outer_kinetic_energy_is_at_most_thirty_two_over_49`,
`the_margin_at_a_turn_is_at_least_104_over_441`,
`the_margin_at_a_turn_is_at_most_B_over_R_minus_r`, `the_kind_O_pinch`. Both bounds are pointwise at
the turn and name no pair, no switch, no gate and no history.

## 4. The trichotomy (proof)

**Theorem 1 (MG <=> BR), no NFD needed.** *(BR => MG)* Let `Sigma_t = sup_n R_n < infinity`. At
every turn `R_n <= Sigma_t`, so by (L) `u_n >= 104 B_min/(441 Sigma_t) =: u*`; if `Sigma_t > 0` then
`u* > 0`, if `Sigma_t = 0` there are no turns and MG is vacuous. *(MG => BR)* Let `u_n >= e > 0`. By
(U) `e <= B_max/(R_n - r_n)`, so `R_n <= r_n + B_max/e <= b0 + B_max/e < infinity`. Exclusive and
exhaustive: `sup_n R_n` is finite or not. Program: `a_common_turn_margin_iff_bounded_turn_radii`.
The pair is never named in either bound, so pair changes cost nothing.

**Theorem 2 (BR <=> bounded diameter), under NFD.** *(diameter => BR)* `R_n = Rmax(t_n) <=
diam(t_n) <= D`. *(BR => diameter)* Suppose `Sigma_t < infinity` but `sup_t rho = infinity` (`rho(t)`
= the `R` of the nearest pair at `t`). NFD gives finite `L` and times `s_j -> infinity` with
`rho(s_j) <= L`. Choose `T` with `rho(T) > max(Sigma_t, L, b0, rho(0))`; `T` is far, in a component
`C` of the open far set `F` (J1'). Let `s_1 < T` be the left end of `C` (`rho(s_1) = rho(0)` if
`C` starts at `0`, else `rho(s_1) = S`), and `s_2 > T` the right end (`rho(s_2) = S`) or, if `C` is
unbounded above, an NFD time in `C` (`rho(s_2) <= L`). Then `rho(s_1), rho(s_2) <= max(L, rho(0), S)
< rho(T)`, so `rho`'s maximum on `[s_1,s_2]` is interior: a local maximum with `rho > S`, i.e. a turn
with `R_n > Sigma_t` — a contradiction. Program: `bounded_turn_radii_iff_bounded_diameter`,
`an_interior_maximum_exceeds_the_turn_bound`,
`the_nearest_radius_and_the_diameter_differ_by_at_most_the_gap`; J1' is the hand topology.

**NFD is necessary** for Theorem 2: a monotone final departure has `Rmax -> infinity` with no
interior maximum, so BR can hold while the diameter is unbounded. Theorem 1 does not need it.

**The pinch.** By (L) and (U), at every turn whatever the pair:
`104 B_min/441 <= u_n R_n` and `u_n (R_n - r_n) <= B_max`; with `r_n <= R_n/8` also `u_n R_n <=
(8/7) B_max`. Program: `the_kind_O_pinch`.

## 5. NEW: the obstruction — the reduction is not improvable by the turn-wise estimates

Round 1's honest complaint ("to know the margin you must already know `sup R_n`") is now a theorem
about the *method*, not a remark.

**Theorem 3 (obstruction; checked).** For **every** `R >= 8 b0` there are turn-data satisfying the
whole pinch: with `0 < r <= b0`, `B_min <= B <= B_max`, and `u = 104 B/(441 R)`,

    104 B_min/441 <= u R,    u <= B/(R - r),    u (R - r) <= B_max.

Since `R` ranges over all of `[8 b0, infinity)`, the turn-wise estimates are consistent with
arbitrarily large turn radii. Program: `the_turn_wise_data_admit_unbounded_radii`.

**Consequence.** Any proof of BR (equivalently MG, by Theorem 1) that uses only the pinch and the
turn geometry would apply to these data with `R -> infinity`, which it cannot. So the equivalence
`MG <=> BR` **cannot be upgraded to a bound** by local estimates: BR needs a global dynamical input
(an invariant region, a measure of the whole orbit), not the turn-wise numbers. The `104/441` lower
edge is sharp for `r/R <= 1/8` (its minimising `r = R/8` is attained in the family above), and the
upper edge is `(8/7) B_max`, so the two sides are separated only by the bounded factor `(8/7)/(104/441)
≈ 4.85`.

**What Theorem 3 does not say.** It does **not** assert that a kind-O orbit exists; that is open
(`Q_II`, `CORE-c5-s2tail.md`). It is a statement about the reach of the turn-wise argument: it rules
out one *class* of proofs of BR, and locates the missing input. This is a precise obstruction, not a
refutation of the trichotomy (the trichotomy is true).

## 6. NEW: the one place the reduction shrinks the core — kind O forces Case II

**Theorem 4 (Case window).** If `2 W d > Q_2 = max over pairs of m_a m_b`, then `sup_n R_n <
infinity`. Equivalently: **a kind-O orbit forces `2 W d <= Q_2`.**

*Proof.* Let `delta_min = W - Q_2/(2d) > 0`. At a far turn the pair `{i,j}` is strict and its far
body `k` is the third body (section 3b). The **pair virial** (J6, J7, section 7) over the window
`[t_n, t_n + R_n]`, on which `R >= 3R_n/4` so the nearest pair is constant and `|q|` ranges over
`[d, b0]`, gives `mu/(2b0) - err_n <= -e(t_n) <= mu/(2d) + err_n` with `err_n = O(1/R_n)`, i.e.

    W - m_i m_j/(2d) - mr err_n  <=  u_n  <=  W - m_i m_j/(2b0) + mr err_n,   mr err_n = O(1/R_n).

The three error terms are `mr b0 V/R_n`, `8 mr m_k b0^2/R_n^3`, `16 mr m_k b0 V/R_n^2` (`V` bounds the
pair speed, section 7). For `R_n >= R_I` (an explicit constant from the data: the largest `mr`,
`m_k`, `b0`, `V` and `1/delta_min` occur at some pair) each term is at most `delta_min/6`, so
`u_n >= delta_min/2`. With (U) and `m_i m_j <= Q_2`, Theorem 5 below (`a_case_one_margin_forces_a_
radius_ceiling`) gives

    R_n <= b0 + 2 B_max / delta_min   for every turn with R_n >= R_I,

and turns with `R_n < R_I` are bounded by `R_I`. So `sup_n R_n <= max(R_I, b0 + 2 B_max/delta_min) <
infinity`. QED. Program: `kind_O_is_confined_to_case_two`, `a_case_one_margin_forces_a_radius_
ceiling`.

**Theorem 5 (arithmetic; checked).** If `2 W d > Q_2`, `m = m_i m_j <= Q_2`, `delta = W - m/(2d)`,
`u >= delta/2`, `u <= c/(R - r)`, `c <= c_max`, `r <= b0`, then `delta > 0` and
`R <= b0 + 2 c_max/delta`. Program: `a_case_one_margin_forces_a_radius_ceiling`.

**Consequence.** `Q_II` — round 2's open core, "is every rational start of Case II bounded?" — is
confined to `2 W d <= Q_2`. Outside that single window the trichotomy gives MG, BR and a bounded
diameter unconditionally. This is the s2-tail-group rendering of the Case-I exclusion (the
`m2-transfers` sibling `b4-m2-transfers-b3-trichotomy.md`, read, states the same for pair changes);
it is a genuine shrink of the open core, which round 1's reduction was not.

**Case II is exactly the hard window.** Inside `2 W d <= Q_2` the pair virial returns
`W - m_i m_j/(2d) <= liminf u_n`, with the lower side `<= 0`; the static bounds are consistent with
`u_n -> 0`, and the static route cannot decide it. That is `Q_II`/statement P/Herman, named open in
`CORE-c5-s2tail.md` and not weakened here.

## 7. The hand joins, shown

Each is hand calculus, hand real analysis, or hand topology. None is a program step, so the program
in section 9 carries no `sorry`.

1. **J1. Jacobi equations and the radial identity.** With `x_i = x_k - Q - a_j q`, `x_j = x_k - Q +
   a_i q` (`a_i = m_i/mu`), `Q = x_k - (m_i x_i + m_j x_j)/mu`, the Newton equations give
   `Q'' = -(M/mu)[m_i F(Q + a_j q) + m_j F(Q - a_i q)]`, `F(x) = x/|x|^3`. Also `R^2 = Q.Q` gives
   `R R' = Q.Q'` and `R'^2 + R R'' = |Q'|^2 + Q.Q''`. Valid at every time.
2. **J2. Energy split.** In the centre frame the kinetic energy splits as `T = mr|q'|^2/2 +
   nu|Q'|^2/2` (`mr = m_i m_j/mu`, `nu = mu m_k/M`); with `E = T - U`, `U = m_i m_j/r + Phi`,
   `Phi = m_k(m_i/r_ik + m_j/r_jk)`, and `E_pair = mr|q'|^2/2 - m_i m_j/r`, this is `E = E_pair +
   K_out - Phi`, so `u = Phi - K_out`. Hand algebra.
3. **J2'. Radial equation at a turn.** `Y'' = x_k'' - c_ij'' = F_k(1/m_k + 1/mu) = F_k/nu`, so
   `nu Y'' = F_k` (**not** `M Y'' = F_k`; round 1's program stated `M Y'' = F_k`, a factor error — the
   reduced mass is `nu`, and the pair CM is not at rest, so the outer equation carries `nu`). With
   `R' = 0`, `h = |Y x Y'| = R|Y'|`, and `f := nu`, `f R'' = f h^2/R^3 + Yhat.F_k`. Each force term
   obeys `-Yhat.F_k <= B_k/(R-r)^2` because `|Y + a q| >= R - r`; a turn has `R'' <= 0`, so
   `f h^2/R^3 <= B_k/(R-r)^2`.
4. **J3. A local maximum of Rmax is a turn of one R_k.** `Rmax = max_k R_k` with `R_k` smooth where
   positive. If `t_n` is a local maximum of `Rmax` and `Rmax(t_n) = R_k(t_n)`, then near `t_n`
   `R_k <= Rmax <= Rmax(t_n) = R_k(t_n)`, so `R_k` has a local maximum: `R_k' = 0`, `R_k'' <= 0`.
   Also a continuous function on a closed interval with an interior value above both ends has such an
   interior maximum. Elementary real analysis.
5. **J5. Geometry of the Jacobi distances.** `x_k - x_i = Y + a_j q` with `|a_j q| <= r`, so
   `d_i, d_j in [R-r, R+r]`; `x_i - c_ij = -(m_j/mu) q` and `x_i - c_jk = ...`, giving `R_k >= D - b0`
   and `R_i <= r + (m_k/(m_j+m_k)) r_jk <= b0 + (1-delta) D` (triangle inequalities).
6. **J1'. The far set.** At a far time the nearest pair is strict (`r <= b0 <= R/8`, other gaps
   `>= R - r >= 7R/8 > r`), and strict inequalities persist nearby, so `F = {t : some nearest pair
   has R > S}` is open and the pair is locally constant on it (constant on each component). On a
   component `(a,b)` with `a > 0`, `R(a) = S` (else the component reopens); likewise at `b <
   infinity`. Continuity and the triangle inequality.
7. **J6. Pair equation and tide bound.** `q'' = -mu q/r^3 + tau` with `tau = m_k[(Q - a_i q)/r_jk^3 -
   (Q + a_j q)/r_ik^3]`, `|tau| <= 2 m_k r/(R - r)^3`, `|Q''| <= M/(R - b0)^2`, and the identities
   `e' = q'.tau`, `(q.q')' = 2e + mu/r + q.tau` with `e = |q'|^2/2 - mu/r`. Hand calculus.
8. **J7. Window bootstrap and the virial.** On `[t_n, t_n + R_n]`: `Q(t_n).Q'(t_n) = 0` gives
   `|Q(t_n) + s Q'(t_n)| >= R_n`, and a Taylor-with-remainder bootstrap using `|Q''| <= M/(R_n/2 -
   b0)^2` keeps `R >= 3R_n/4` on the whole window for `R_n >= 32 M`; then the nearest pair is constant
   (`R > 2 b0 >= 2r`) and `d <= |q| <= b0`. Integrating the identity of J6 over the window with
   `T = R_n`, `G := integral |tau| <= 16 m_k b0/R_n^2`, gives the virial of section 6 with `b -> b0`.
   Hand analysis, exactly as `r2-g3-s2-caseII-restated-trichotomy.md` section 8.2 (read), with `b0`
   in place of the gate bound `b`.
9. **NFD.** A definition (section 2), not a reading.

## 8. What this gives, and what it does not

**Gives.**
1. The trichotomy `MG <=> BR <=> bounded diameter` for pair-changing orbits in the `Rmax`-turn
   formulation, with every step shown (Theorems 1, 2; hand joins J1, J2', J3, J5, J1').
2. The sharp constants at a turn: `104 B_min/441 <= u_n R_n <= (8/7) B_max`, `u_n(R_n - r_n) <=
   B_max`, `u_n > 0`, and the correct section floor `8 b0`.
3. **The obstruction (Theorem 3):** the pinch is consistent with unbounded `R_n`, so no turn-wise
   argument proves BR; the reduction is genuinely a relabelling of the core.
4. **The shrink (Theorem 4):** kind O forces `2 W d <= Q_2`; `Q_II` is confined to that window.

**Does not.**
1. Prove Q_II inside the window `2 W d <= Q_2`. That is statement P / Herman, open (round 2's core).
2. Prove NB(d, S1) or ID. Untouched.
3. Assert that any kind-O orbit exists (real or rational). Theorem 3 is about the method, not
   existence.
4. Feed the S1 drift leaves: whether they can consume `u*` instead of a carried launch margin is the
   unchecked `J-S1` proviso of `B5` section 7. Named, not settled.
5. Use subtree H. There is no interface to H.

## 9. Checks

    uv run chemlean three_bodies/leaves/b4-s2-tail-trichotomy-pair-changes.chem.py
    -> ok (20 theorems; resting 20 on assumptions); exit 0, no failed step, no sorry.

    uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-trichotomy-pair-changes.chem.py
    -> ok (20 theorems; resting 20 on assumptions). No named `sorry` is listed.

    Negative control: with `104 B/(441 R)` replaced by `105 B/(441 R)` the file is refused at its
    line ("cannot show '(R u - 5/21 B)/(R) >= 0' for every case"), so the checker is active.

`wc -l` on this file: under 500. Not run (the final judge's): ruff, pytest, `--sorries` on
`general_theorem.chem.py`. No float run is used as proof; every number is an exact fraction. No file
outside this leaf's two was edited; no commit was made.
