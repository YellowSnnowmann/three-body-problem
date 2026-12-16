# b4-m2-transfers-a4-gate-mechanics: the note-107 gate, re-derived, decided, and inert on the 183

Lemma `b4-m2-transfers-a4-gate-mechanics`, group `m2-transfers`, serving node M2 of
[LEAF_B.md](../../LEAF_B.md). Kind: source plus computation. Program:
[b4-m2-transfers-a4-gate-mechanics.totum.py](b4-m2-transfers-a4-gate-mechanics.totum.py)
(53 theorems, **no `sorry`**; `--sorries` lists nothing).

**Status: proved.** Every mathematical step is shown below, no `sorry` is used, nothing is reduced.
`strict_closed = false`, for two honest reasons: (i) no *independent* second agent has yet
sound-checked the file, which the strict rule requires; and (ii) the attachment to the repository's
195 starts uses two data joins, D1 and D2 below, which are the problem's data rather than proved
mathematics. The mathematics (sections 1-5 and 7) is closed; the census (section 6) is an exact
computation on that data.

**Residual IDs covered: `m2-transfers-r5`, `m2-transfers-r6`.** r5 was the named `sorry`
`note_107_mechanics` (note 107 (1) and (2) quoted, not derived). r6 was the exact 195-start decision
plus a uniform statement for the 183 `neither` starts.

What this file shows.

1. **The mechanics is re-derived** from `L^2 <= 2 T I`, `K <= M I U^2`, the band bounds and the
   Cauchy step. (1) excludes the band `y in [t, 1+h]`; (2) gives `l <= G0`. No `sorry`.
2. **The gate is an exactly decidable arithmetic predicate.** At `h = 1` it is
   `K > (A/2+B)^2 (4A+B)`; the other endpoint `(A+B)^3` is always smaller. `W` is carried as a
   rational interval and the decision is monotone in `W`, so agreement at the interval ends is the
   exact answer.
3. **The exact split on the 195 starts** (recomputed here, draw checked row for row):
   0 frozen, 26 gate cases on 12 starts, 559 `neither`, 183 starts ungated for every middle body.
4. **The failed test is inert on the 183, at the level of orbits.** `K <= F_1(2)` is *exactly* the
   condition for a collinear crossing *state* (Theorem U). And for every one of the 549 ungated
   cases the failure is strict, so (Theorem T) the same invariants also carry an *orbit* whose
   nearest pair changes, while section 7.3 gives an orbit with the failure and no change at other
   masses. So the failed test neither forces a change nor forces none: it licenses nothing about
   the pair. The 183 are routed to strategies 2 and 3, not silently dropped.

## Joins and sources

Joins no program checks. Each is a hand step shown in place in this file, not a claim read from a
source.

| Join | What it is | Status |
| --- | --- | --- |
| **J-turn** | From the checked identity `y^3 F_h'` has the sign of `y^3 - h^2`, `F_h` falls on `(0, h^{2/3})` and rises after; `h^{2/3} in [1, 1+h]`, so its maximum on `[t, 1+h]` is an endpoint. | hand, elementary calculus |
| **J-triangle** | `y = r_jk/p <= 1 + h` in the band, by the triangle inequality. | hand |
| **J-space** | `L^2 <= 2 T I` in space: Cauchy-Schwarz on the three components. The planar Lagrange identity is checked. | hand |
| **J-jacobi** | `T = n|q'|^2/2 + f|Y'|^2/2`, `I = n l^2 + f|Y|^2`, `L = n q x q' + f Y x Y'` in the two-vector split. | hand, direct expansion |
| **J-chain** | `K = 2WM L^2 <= 4WT M I <= M I U^2` from `L^2 <= 2TI` and `4T(U-T) <= U^2`. The final inequality is checked directly; the transitivity is by hand. | hand + checked |
| **J-max** | The parabola `n(My - m_i y^2)` is maximised on `[0, t]` at `z = min(t, M/(2m_i))`; the inequality is checked, the min case split is by hand. | hand + checked |
| **J-velocity** | Real `c` with `c^2 I = 2(W - L^2/(2I))` exists when `L^2 <= 2WI`; the explicit velocities are checked algebraically. | hand, standard |
| **J-sqrt** | `s^2 = 2 W0 m_i/((m_j+m_k)M) > 0` has a real nonzero root `s`; standard. | hand |
| **J-flow** | The vector field of the three-body equations is smooth where the three bodies are distinct, so a state with distinct positions has a local orbit; Picard-Lindelof. | hand, standard |
| **J-continuity** | At the tie `r_ij = r_ik = p < r_jk = 2p`, a nonzero rate `2a_i - a_j - a_k` makes `r_ij - r_ik` change sign nearby while `r_jk` stays the largest, so the nearest pair changes. | hand |
| **J-kepler** | The homographic reduction and the boundedness of the Kepler ellipse with `e < 0`, `h != 0`. | hand, standard |
| **J-recip** | The outward `W` enclosure uses that `x -> 1/x` is decreasing on the positives: `s_lo <= |r| <= s_hi` gives `1/s_hi <= 1/|r| <= 1/s_lo`. | hand, monotone reciprocal |
| **D1** | `data/any_start_longer.csv` lists the 195 residual starts, and `draw("litmas", n)` is the start for `n`. The program checks its copy against the repository `draw` on all 195 rows. | data join |
| **D2** | The study's gap floor is `d = 1/1000`. | data join |

Sources:

| Source | Read status |
| --- | --- |
| `three_bodies/notes/107-b-handover-gate.md` | **read in full** (sections 1-5, this pass) |
| `three_bodies/b_handover_gate.py` | read in part (docstring and `gate`); not run |
| `three_bodies/b_handover_gate.totum.py` | read (the four polynomial steps) |
| `three_bodies/any_start_map.py` | `draw` read by the program from source |
| `data/any_start_longer.csv` | read by the program (195 rows) |
| `leaves/m2-gate-exact-decision.md`, `.totum.py` | read in full |
| `leaves/s2-switch-gate-all-levels.md` | read |
| `leaves/b4-a-admission-m2-gate.md`, `b4-m2-transfers-gate-from-first-principles.md` | read; sibling re-derivations, not used as a step |
| `leaves/m2-frozen-reduces-to-M1.md`, `m2-band-transfer.md` | read |
| `notes/13-j-hill.md`, notes 183, 184 | not read; nothing here rests on them |
| Any outside paper | none |

No float decides anything. The one use of a float is inside `draw`, to choose a start's scale, as in
the original; the start returned is exact. Every number in the tables is exact rational arithmetic.

## 1. Notation and the two integrals

`G = 1`, positive masses `m_i, m_j, m_k`, centre frame, `M = m_i+m_j+m_k`,

    T = 1/2 sum m_a |v_a|^2,   I = sum m_a |x_a|^2,   L = sum m_a x_a x v_a,
    E = T - U,   U = sum_{a<b} m_a m_b/r_ab,   W = -E > 0,
    A = m_j m_k,   B = m_i(m_j+m_k),   n = A/(m_j+m_k),   f = B/M,
    p = min(r_ij, r_ik),   l = r_jk,   y = l/p,   K = 2 W M L^2.

**Lemma 1.1 (inertia).** `M I = m_i m_j r_ij^2 + m_i m_k r_ik^2 + m_j m_k r_jk^2`. This is
`M I = sum_{a<b} m_a m_b r_ab^2`; checked in one coordinate (`inertia_identity_one_dimensional`),
hence in space coordinate by coordinate. []

**Lemma 1.2 (angular momentum).** `L^2 <= 2 T I.` In the plane
`2TI - L^2 = (sum m_a x_a . v_a)^2 + sum_{a<b} m_a m_b |x_a x v_b - x_b x v_a|^2`, a sum of squares
(`lagrange_identity_planar`). In space it is Cauchy-Schwarz on `L`. []

**Lemma 1.3 (`K <= M I U^2`).** `U^2 - 4T(U-T) = (U-2T)^2 >= 0`, so `4TW <= U^2`; with
`L^2 <= 2TI`, `K = 2WM L^2 <= 4WT M I <= M I U^2` (`four_t_w_leq_u_squared`; the final inequality
from the two givens is `kinetic_energy_gives_the_gate_constant`). [] Lemma 1.3 holds at every state
with `W > 0`, `T > 0`, not only in the band; section 7 uses it there.

## 2. The band estimates, and (1) excludes the band

In the band `max(r_ij, r_ik) <= h p`, `h >= 1`.

**Lemma 2.1 (band inertia).** `M I <= p^2 (A y^2 + B h^2)`. By Lemma 1.1,
`m_i m_j r_ij^2 + m_i m_k r_ik^2 <= m_i(m_j+m_k) h^2 p^2 = B h^2 p^2` and `m_j m_k r_jk^2 = A y^2 p^2`.
Checked: the difference is a positive telescoping sum (`band_inertia_identity`, `band_inertia_nonneg`). []

**Lemma 2.2 (band potential).** `U <= (A/y + B)/p`. `r_ij, r_ik >= p` and `r_jk = y p`
(`band_potential`). []

**Lemma 2.3 (triangle).** `y <= 1+h`. If `r_ij <= r_ik` then `p = r_ij` and
`l <= r_ij + r_ik <= (1+h)p`; the other case is symmetric. []

**Theorem 2.4 ((1) excludes the band).** Define `F_h(y) = (A/y+B)^2 (A y^2 + B h^2)`. Fix
`0 < t < 1`. If `K > F_h(t)` and `K > F_h(1+h)`, then every band state has `y < t`.

*Proof.* At a band state, Lemma 1.3 with Lemmas 2.1 and 2.2 gives
`K <= M I U^2 <= p^2(Ay^2+Bh^2) . ((A/y+B)/p)^2 = F_h(y)`
(`band_gate_function_is_M_I_U_squared`). The identity
`y^3 F_h'(y) = 2AB(A+By)(y^3-h^2)` is checked (`derivative_identity`), so `F_h` falls then rises,
turning at `h^{2/3} in [1, 1+h]` (J-turn). On `[t, 1+h]` its largest value is
`max(F_h(t), F_h(1+h)) < K`. If `y` were in `[t, 1+h]` this contradicts `K <= F_h(y)`. By
Lemma 2.3 `y <= 1+h` always. Hence `y < t`. [] This is (1) of note 107.

**Corollary 2.5 (the endpoint form at `h = 1`).** `F_1(1) = (A+B)^3` and
`F_1(2) = (A/2+B)^2(4A+B)` (`F1_endpoints`). Also `F_1(t) > F_1(1)` for `0 < t < 1`
(`F_below_one`), and
`F_1(2) - F_1(1) = AB(5A/4 + 2B) > 0` (`F2_dominates_F1`). So the gate at `h = 1` is exactly

    K > F_1(2) = (A/2+B)^2 (4A+B),                                        (GATE)

the larger endpoint subsuming the smaller. []

## 3. The gap bound (2)

**Theorem 3.1 (`l <= G0`).** In the band, with `D = A t^2 + B h^2`,

    W l^2 - A l - B l y + M L^2 y^2/(2D) <= 0,   hence   l <= G0 = A/(W(1 - B^2 D/K)).

*Proof.* `y < t` (Theorem 2.4) and Lemma 2.1 give `I <= D p^2/M`, so `L^2 <= 2TI <= 2T D p^2/M` and
`T >= M L^2/(2D p^2)`. With `W = U - T <= (A/y+B)/p - M L^2/(2D p^2)` and `p = l/y`, multiplying by
`l^2` gives the quadratic inequality. Its left side is convex in `y`; the minimum is
`W l^2 - A l - B^2 D l^2/(2ML^2) <= 0` (completing the square checked in `gap_completion`). Since
`l > 0`, `l (W - B^2 D/(2ML^2)) <= A`. The gate at `t` gives `K > F_h(t) >= B^2 D`
(`gap_denominator_is_positive`), so the denominator is positive, and
`W - B^2D/(2ML^2) = W(1 - B^2D/K)` (`gap_denominator_is_W_minus_B_squared_D_over_two_M_L_squared`).
So `l <= A/(W(1-B^2D/K)) = G0`. [] This is (2) of note 107.

**Theorem 3.2 (frozen order).** If the gate holds and `d > G0`, the order of `r_ij`, `r_ik` is
constant on every safe prefix. A change of order passes through `r_ij = r_ik`, the band at `h = 1`,
where Theorem 2.4 gives `y < t < 1` and Theorem 3.1 gives `r_jk = l <= G0 < d`, against the floor
`r_jk >= d`. [] (No start of the 195 meets this at `d = 1/1000`.)

## 4. The binding fraction eta

Split off the pair `{j,k}`: `q = x_k - x_j`, `Y = x_i - (m_j x_j + m_k x_k)/(m_j+m_k)`, so
`T = T_1 + T_2`, `T_1 = n|q'|^2/2`, `T_2 = f|Y'|^2/2`, `E_jk = T_1 - A/l` (J-jacobi).

**Lemma 4.1 (fractional Cauchy).** `L^2 <= 2(yT_1+T_2)(n l^2/y + f|Y|^2)` for `y > 0`. Write
`L = L_1 + L_2`; `|L_1|^2 <= 2T_1 n l^2`, `|L_2|^2 <= 2T_2 f|Y|^2`; then use
`(X+Z)(U+V) >= (sqrt(XU)+sqrt(ZV))^2 >= L^2`, the AM-GM being the checked identity
`(XW+ZV)^2 - 4XVZW = (XW-ZV)^2` (`amgm_identity`). []

**Lemma 4.2 (second factor).** `n l^2/y + f|Y|^2 <= p^2 C/M`, with
`z = min(t, M/(2m_i))`, `C = B h^2 + n(Mz - m_i z^2)`. From Lemma 2.1 and `I = n l^2 + f|Y|^2`,
`n l^2/y + f|Y|^2 <= (p^2/M)[Ay^2 + Bh^2 + Mn(y-y^2)] = (p^2/M)[Bh^2 + n(My-m_i y^2)]`
(`spin_frame_identity`), and the bracket is maximised at `z` (J-max, `spin_frame_max`). []

**Theorem 4.3 (pair energy is bound).** If the gate holds and `eta = 1 - (A+B)^2 C/K > 0`, then on
every band state `E_jk <= -eta W/(1-y) < 0`.

*Proof.* Lemmas 4.1, 4.2 give `yT_1+T_2 >= M L^2/(2C p^2)`. Since `T = (yT_1+T_2) + (1-y)T_1` and
`T_1 = E_jk + A/l`, and `-W = T - U` with `U <= A/l + B/p`,
`(1-y)E_jk <= -W - M L^2/(2C p^2) + yA/l + B/p`. But `yA/l = A/p` (`spin_fraction_potential`), so
the bracket in `1/p` is maximised at `1/p = 2WC(A+B)/K`, giving `(A+B)^2 C W/K` (`quadratic_max`,
`eta_algebra`). Hence `(1-y)E_jk <= -W + (A+B)^2 C W/K = -W eta`, and `1-y > 0`. [] This is
instantaneous; it carries nothing past the band.

## 5. The exact predicate, `W` as an interval, and monotonicity

`W = -E` is not rational in general (`E` contains square roots of pair distances). For a start the
program brackets every `|r_ab|^2` by rational squares and takes
`W_low = sum m_a m_b/s_ab^hi - T <= W <= sum m_a m_b/s_ab^lo - T = W_high`. The reciprocal is
monotone on the positives (J-recip), so this is an outward enclosure; every bracket is checked
(`every_square_bracket_is_outward`).

* **The predicate.** `A, B, M` are rational functions of the masses, `L^2` is rational for an exact
  start, and `F_1(2)` is rational. GATE is `K > F_1(2)` with `K = 2WM L^2`.
* **Monotonicity in `W`.** `K` is strictly increasing in `W` (`K_rises_with_W`), and
  `G0 = A/(W - B^2D/(2ML^2))` falls as `W` rises. The subtlety is that at `h = 1` the `D` inside
  `G0` is `D = B + A t^2`, and `t = t_min(W)`, the root of `F_1(t) = K`, is not fixed: `F_1`
  decreases on `(0,1)` (the sign of `y^3 F_1'` is that of `y^3 - 1`, `derivative_identity`) while
  `K` rises, so `t`, and with it `D`, shrinks as `W` rises. A smaller `D` only lowers the
  subtrahend `B^2D/(2ML^2)`, so the denominator still rises and `G0` still falls; this is checked
  at fixed `D` (`G0_falls_with_W`) and with `D` shrinking
  (`G0_falls_with_W_and_a_shrinking_threshold`). The census decides gate or frozen at each end
  with its own `t`, so both `K` and `G0` move the safe way. Hence if the verdict at `W_low` and at
  `W_high` agree, it is the exact verdict for the true `W`: a gate at `W_low` proves the gate at
  `W >= W_low`; a failure at `W_high` proves the failure at `W <= W_high`.
* No equality is ever tested for `W`; only rational bounds, outward rounded.

## 6. The exact split on the 195 starts

The program takes the 195 numbers from `data/any_start_longer.csv`, draws each exact start, encloses
`W` (width about `2^-119`), and decides GATE at both ends. It also reproduces the note-107 `G0`
bisection for the freezing test `d > G0`.

Checked exactly (`@main` prints the row; the theorems are `the_source_table_lists_195_starts`,
`the_copied_draw_matches_the_repository_draw_on_all_195`, `every_case_is_decided_at_both_ends_of_the_W_interval`,
`zero_frozen_26_gate_cases_on_12_starts_559_neither_183_ungated`,
`the_gate_cases_have_positive_binding_fraction`, `the_four_sampled_levels_of_note_107_are_found_again`):

| quantity | value |
| --- | --- |
| starts, (start, middle body) cases | 195, 585 |
| cases decided, `open`/`undecided` | 585, none |
| order frozen at `d = 1/1000` | 0 |
| gate proven | 26 cases on 12 starts |
| neither | 559 cases |
| starts ungated for every middle body | 183 |
| `eta > 0` in the gate cases | all 26 |

The 12 gate starts are 101, 314, 341, 376, 551, 1059, 1102, 1320, 1544, 1561, 1947, 1987. The
other 183 are `neither` for all three middle bodies. This agrees with
[m2-gate-exact-decision](m2-gate-exact-decision.md) and
[s2-switch-gate-all-levels](s2-switch-gate-all-levels.md), and the four sampled levels of note 107
section 3 come out again inside its rounded bounds.

The census also checks the sign the uniform theorem below needs: for every ungated case, `K` at
`W_high` is *strictly* below `F_1(2)`
(`every_ungated_case_is_strictly_below_the_large_y_endpoint`; 549 = 183 x 3 cases, each with the
margin `F_1(2) - K > 0`). Since `K` rises with `W`, the true `K` is strictly below `F_1(2)`. So
every one of the 183 is certified to fail at the large-y endpoint `y = 1+h = 2`, strictly, uniformly
in the data, not by a grid in `t`.

*Independent cross-check.* A separate float run, not sharing this program's code, read the same CSV,
re-implemented `draw` from `any_start_map.py` and computed `W` from floats, and found the same split:
195 starts, 26 gate cases on the same 12 starts, 559 neither, 183 ungated, with the largest
`K/F_1(2)` among ungated cases about 0.9889 (draw 1126, i = 2). The float run is evidence, not a
proof; the proof is the exact arithmetic above.

## 7. The uniform statement for the 183

### 7.1 The large-y test is sharp for collinear crossings

**Theorem U (sharpness).** Fix masses and `A, B, M` as above, `W > 0`, `L >= 0`, `K = 2WM L^2`, and
`F_1(2) = (A/2+B)^2(4A+B)`. The following are equivalent.

* (a) `K <= F_1(2)`.
* (b) There is a state of the three bodies with centre-frame energy `-W`, angular momentum magnitude
  `L`, and positions `r_ij = r_ik = p < r_jk = 2p` for some `p > 0`.

*Proof.*

(b) => (a). At such a state the Lagrange form (Lemma 1.1) gives
`M I = m_i m_j p^2 + m_i m_k p^2 + m_j m_k (2p)^2 = (4A+B)p^2`, and
`U = B/p + A/(2p) = (A/2+B)/p`. Lemma 1.3 (valid at every state, not only in the band) gives
`K <= M I U^2 = (4A+B)(A/2+B)^2 = F_1(2)`.

(a) => (b). Set `p = (A/2+B)/(2W) > 0`. Then `U = (A/2+B)/p = 2W`
(`crossing_potential_is_twice_W`), so `T = U - W = W > 0`. By Lemma 1.1,
`I = (4A+B)p^2/M`, and
`2 W I = F_1(2)/(2WM) >= K/(2WM) = L^2`
(`crossing_max_angular_momentum_squared`; equivalently
`F_1(2) - K = 2WM(2WI - L^2)`, `gate_gap_is_the_angular_momentum_room`). Place the bodies collinear
with `i` between `j` and `k` at distances `p, p, 2p`. In the centre frame write their positions
`d_a x` with `I = sum m_a d_a^2`; set `v_a = c d_a x + g d_a y` with `g = L/I` and
`c^2 I = 2(W - L^2/(2I)) >= 0`. Then `sum m_a v_a = 0`, the kinetic energy is `W` and the angular
momentum is `L z` (`crossing_velocity_energy_and_angular_momentum`, checked for two bodies; the
general case is the same sum over `a`; the existence of real `c` is J-velocity). So the state
exists. []

The theorem says the bound `K <= M I U^2` is *attained with equality* on the collinear crossing
`y = 2`: there `M I U^2 = F_1(2)`. It also says the large-y test `K > F_1(2)` is exactly the
exclusion of that crossing family.

### 7.2 The failure is consistent with a change of the order (Theorem T)

Theorem U gives a crossing *state*. To say the failure "does not license a change of pair" at the
level of orbits, a state is not enough; here is an orbit.

**Theorem T.** Fix masses `m_i, m_j, m_k > 0`, `A = m_j m_k`, `B = m_i(m_j+m_k)`, `M = m_i+m_j+m_k`,
`W > 0`, `L >= 0`, `K = 2 W M L^2`. If `K < F_1(2)`, then there is a state of the three bodies with
centre-frame energy `-W` and angular momentum magnitude `L`, at the tie `r_ij = r_ik = p < r_jk = 2p`
with `p = (A/2+B)/(2W)`, whose orbit has a *transversal* crossing: the rate of `r_ij` minus the rate
of `r_ik` is nonzero there, so the nearest pair changes from `{i,k}` to `{i,j}` across it.

*Proof.* Take the tie shape of Theorem U: collinear, `i` between `j` and `k`. Put the tie axis along
`x` with the centre frame positions `x_i = q`, `x_j = q - p`, `x_k = q + p`, `q = p(m_j-m_k)/M`
(`the_tie_shape_has_its_centre_of_mass_at_the_origin`); then `M I = (4A+B)p^2`
(`the_tie_shape_inertia`), and `U = 2W`, so the energy to supply is `T = W`.

Choose the along-axis velocities `a_j = a_k = s`, `a_i = -(m_j+m_k)s/m_i`. This has no drift
(`the_transversal_family_has_no_drift`) and kinetic energy `M(m_j+m_k)s^2/(2m_i)`
(`the_transversal_family_binds_the_energy`). Set `s^2 = 2 W0 m_i/((m_j+m_k)M)`, `W0 = W - L^2/(2I)`;
then that kinetic energy is `W0`. Since `K < F_1(2)`, the tie room is positive:
`F_1(2) - K = 2W(2W(4A+B)p^2 - M L^2)` (`the_gate_gap_is_twice_W_times_the_tie_room`), so
`2W(4A+B)p^2 > M L^2` and hence `W0 > 0` (`the_tie_room_gives_the_base_energy`); then `s^2 > 0`
(`a_strict_gate_gives_a_real_transversal_scale`), so a real nonzero `s` exists (J-sqrt).

Add the rigid rotation `v_a -> v_a + omega x_a^e f` (a unit perpendicular `f`), with `omega = L/I`.
This changes only the perpendicular components, so the along-axis velocities — and the rate below —
are untouched; it adds angular momentum `omega I = L` and kinetic energy `(1/2)omega^2 I = L^2/(2I)`
(`the_rotation_adds_angular_momentum_and_energy`). So the state has kinetic energy
`W0 + L^2/(2I) = W`, angular momentum `L z`, and no drift.

The rate of `r_ij` minus the rate of `r_ik` at the tie is `2 a_i - a_j - a_k`
(`radial_rate_difference_at_the_tie`), which is `-2 M s/m_i != 0`
(`the_transversal_family_flips_the_order`). Since `r_ij = r_ik = p` there and `r_jk = 2p > p`, by
continuity `r_ij - r_ik` changes sign in a neighbourhood and `r_jk` stays the largest, so the nearest
pair changes from `{i,k}` to `{i,j}`. The orbit exists near the state (J-flow). [] []

The construction is exact and rational except for `s`, whose square is positive. A worked instance
(computed independently of the program, exact): masses `(1,2,3)`, `i = 0`, `W = 1`, `L = 10` give
`A = 6`, `B = 5`, `M = 6`, `K = 1200 < F_1(2) = 1856`, `p = 4`, `I = 232/3`, `W0 = 41/116 > 0`,
`s^2 = 41/1740`, `(2a_i-a_j-a_k)^2 = 492/145 != 0`, and the assembled state has `T = W` and angular
momentum `L`.

### 7.3 A gate-failing exact orbit with no change of pair

The claim "failure does not imply a change" needs an orbit with no change.

Take the exact masses and collinear shape of note 107 section 5:
`m = (33872, 592, 1776)/19479`, `X = (0, 1, 4/3)`, `X_cm = 37/453`,
`xi_a = X_a - X_cm = (-37/453, 416/453, 189/151)`. The program checks exactly
(`the_euler_shape_is_a_central_configuration`)

    sum_b m_b (X_a - X_b)/|X_a - X_b|^3 = xi_a     for a = 0, 1, 2.

So the Euler collinear shape is a central configuration with constant `1`. Consequently, for any
planar solution `z(t)` of `z'' = -z/|z|^3`, the motion

    x_a(t) = xi_a z(t) + (uniform centre-of-mass motion)

solves the three-body equations with `G = 1`: the relative positions are `(xi_a-xi_b) z =
(X_a-X_b) z`, the accelerations are `xi_a z''`, and the gravitational sums are
`-xi_a z/|z|^3` by the identity. (The common translation only fixes the centre of mass.)

Take `z(0) = 1/324`, `z'(0) = 2i`. Its Kepler energy is `2^2/2 - 324 = -322 < 0` and its angular
momentum is `(1/324)(2) = 1/162 != 0`; `1 + 2 e h^2 = 1 - 644/26244 > 0`, so the radial quadratic
has two positive roots and `|z(t)|` stays in a positive interval
(`the_kepler_witness_is_a_bounded_ellipse`, J-kepler). With
`S = sum m_a xi_a^2 = 1588928/8823987`, the relative potential constant is also `S`
(`the_homographic_potential_constant_equals_the_inertia_constant`), so the centre-frame energy
magnitude and angular momentum of the three-body motion are

    W = S (1/(1/324) - 2^2/2) = 322 S = 511634816/8823987 > 0,
    L = S (1/324)(2) = S/162 = 794464/714742947.

The program checks exactly (`the_homographic_witness_fails_the_gate_at_every_middle_body`) that
`K = 2WM L^2 < F_1(1) < F_1(2)` for every middle body `i`. So the gate fails for all three choices.

Every pair distance is `r_ab(t) = |X_a - X_b| |z(t)|`. The shape factors are
`|X_1-X_2| = 1/3 < |X_0-X_1| = 1 < |X_0-X_2| = 4/3`
(`the_nearest_pair_of_the_euler_shape_is_always_the_second_pair`), so `{1,2}` is the strict nearest
pair at every time. The pair never changes, yet the gate fails.

### 7.4 The failed test licenses nothing about the pair

The failed test `T_fail` (`K <= F_1(2)`) reads only the invariant triple (masses, `W`, `L`). Say it
*licenses a change* if every orbit with `K <= F_1(2)`, for any masses, has a change of nearest pair,
and *licenses no change* if every such orbit has none. Both are global statements about the test,
quantified over all orbits with those invariants and any masses, not tied to one start.

* It does **not license a change**: section 7.3 is an orbit with the note-107-section-5 masses and
  `K < F_1(1) <= F_1(2)` (so `T_fail` holds) whose nearest pair is always `{1,2}`. One such orbit
  refutes the global claim, so the test cannot license a change. Its masses are not the 183 starts'
  masses: this direction rests on one gate-failing orbit, not one per start.
* It does **not license no change**: by section 6 every one of the 549 ungated cases has `K <
  F_1(2)` strictly, so Theorem T supplies, *with that case's own masses and invariants*, an orbit
  with `T_fail` and a change of nearest pair. This direction is uniform per case over the 183.

So as a statement about the test, over all orbits, the failed test licenses neither a change nor
its absence. The two directions differ in scope: "does not license no change" is uniform over the
183 (Theorem T at each case's own invariants), while "does not license a change" is one global
orbit (7.3) at other masses. Neither direction supplies, at a given start's invariant triple, both
behaviours: nothing here claims a start-specific non-changing orbit, nor that a change is forced
for any one start. At the invariant level Theorem U is exact rather than sampled: `K <= F_1(2)` is
*equivalent* to the existence of the collinear crossing state. The 183 are the open input of
[m2-band-transfer](m2-band-transfer.md) and of the orbit-level B/O split, routed to strategies 2
and 3. Nothing here claims that M2 holds for them.

## 8. What this does and does not give M2

* It **retires r5**: note 107 (1) and (2), `eta` and `G0` are re-derived with no `sorry`; the named
  `note_107_mechanics` of [m2-gate-exact-decision](m2-gate-exact-decision.md) is discharged at its
  source. This holds for every value of the unknowns, not only the 195.
* It **retires r6's arithmetic**: the gate is an exact predicate (GATE), `W` is a rational interval,
  monotonicity in `W` is shown, and the split on the 195 is 0 / 26 on 12 / 559 / 183.
* It gives the **statement for the 183** at the level of orbits: their failure is exactly the
  existence of a crossing state with the same invariants (Theorem U); at each case's own invariants
  Theorem T supplies an orbit with a change, and one gate-failing orbit with no change (7.3, other
  masses) refutes the opposite global claim. So the failed test licenses nothing, with the
  no-change direction uniform per case and the change direction refuted globally. They are open,
  not sampled away.
* It does **not** prove M2. The post-gate transfer for the 26 gate cases is
  [m2-band-transfer](m2-band-transfer.md), which is open and false at the level of a state. The order
  is frozen for none of the 195 at `d = 1/1000`, so the freezing reduction
  [m2-frozen-reduces-to-M1](m2-frozen-reduces-to-M1.md) applies to none of them.
* It does **not** touch subtree H. Where a later theorem needs H, the interface is only that `W` and
  `L` are the conserved values; that dependency is left to the H fleet. No `h-*`, `r3-*`, `h4-*` or
  `CORE-H-*` file is edited.

## 9. Checks

```sh
uv run totum three_bodies/leaves/b4-m2-transfers-a4-gate-mechanics.totum.py
uv run totum --sorries three_bodies/leaves/b4-m2-transfers-a4-gate-mechanics.totum.py
uv run ruff check three_bodies/leaves/b4-m2-transfers-a4-gate-mechanics.totum.py
uv run ruff format --check three_bodies/leaves/b4-m2-transfers-a4-gate-mechanics.totum.py
```

Results: `ok (53 theorems; resting 37 on assumptions)`; `--sorries` lists **nothing**; ruff and
format pass. The 37 "resting on assumptions" are theorems carrying their own `with given(...)`
hypotheses, not external facts. Those hypotheses are of two kinds: sign or order conditions, and
integral or band identities the file establishes separately. For example
`kinetic_energy_gives_the_gate_constant` assumes `2 T mom >= L2`, which is `L^2 <= 2 T I` from
Lemma 1.2, together with `U^2 >= 4 T(U-T)`, which is checked; the band theorems assume the band
bounds. None is an unproved oracle, and `--evidence` shows the census theorems rest on nothing but
their own numbers. The `@main` line prints `starts 195, gate cases 26, ungated 183` and the 26 gate
cases. Full tests and the general theorem's `--sorries` are the final judge's, by instruction.
