# b4-s2-tail-small-finites: the small finite steps of the S2 tail

Leaf `b4-s2-tail-small-finites` (group s2-tail, node S2 of [LEAF_B.md](../../LEAF_B.md)).
Kind: unification of six bounded computations or textbook steps.
Program: [b4-s2-tail-small-finites.chem.py](b4-s2-tail-small-finites.chem.py).

**Status: proved-conditional.** Every algebraic step below is checked by the program (42 theorems).
Two steps are textbook and are named `sorry`s: the open-and-closed ODE continuation (J-OC) and the
scope of the r29 converse (J-SEMI, no tangential contact of the switch surface). **A third step of
the earlier version, the uniform per-switch loss `c`, is no longer a hypothesis** (section 4): it is
derived and the two-sorry leaf now carries the constant explicitly. Six further steps are named
joins by reading. Each of the six pieces is a complete, correct finite statement; together they are
the finite substrate the S2 tail stands on. **None of them closes a parent alone**, and the leaf
proves no all-time statement (`NB(d, S1)`, `Q_II`) and no rational start.

Residual ids covered: **s2-tail-r24** (compact spin bootstrap), **s2-tail-r28** (finite-segment
switch budget), **s2-tail-r29** (margin as a state function), **s2-tail-r36** (infinite switches
and the DENS hypothesis), **s2-tail-r63** (Jacobi change map), **s2-tail-r64** (hysteresis dwell).
This supersedes the older leaves below that carry those ids, with the corrections in section 10.

What this pass changes over the earlier version of this file:

1. Two read-only joins are gone. J-LAGRANGE (the plane cross-product bound) and J-POLAR (the
   polarisation of the Jacobi metric) are now checked on two and three coordinate unknowns
   (`the_lagrange_identity_in_space`, `the_jacobi_isometry_in_the_plane`).
2. One sorry is retired: the per-switch loss `c` is proved to be a data constant, not a hypothesis
   (section 4).
3. The r29 converse is made precise and its unconditional reading is shown false (section 5).
4. A Euclidean width bound is checked directly, so a valid loss constant needs no operator-norm
   join (`the_euclidean_width_bound_is_three`).

## 1. Sources, read or quoted

| Source | Status |
| --- | --- |
| `s2-compact-spin-bootstrap.md` | **read in full** (r24) |
| `r2-g3-s2-finite-segment-switch-budget.md` | **read in full** (r28) |
| `r2-g3-s2-margin-as-state-function.md` | **read in full** (r29) |
| `m2-infinite-switches-time.md` | **read in full** (r36) |
| `s2-jacobi-change-map.md` | **read in full** (r63) |
| `s2-hysteresis-dwell-time.md` | **read in full** (r64) |
| `CORE-c5-s2tail.md`, `CONTINUE.md`, `LEAF_B.md`, `leaves/README.md`, `leaves/ROUND2.md` | **read** |
| `b4-s2-tail-validated-segment-and-enclosure.md`, `b4-s2-tail-spin-floor-all-time.md` | status and heads **read** (sibling leaves of the same fleet) |
| `b4-s2-tail-next-launch-id.md`, `b4-s2-tail-switch-gate-transfers.md` | status and heads **read** (siblings; the orbit-level carry is theirs, not this leaf's) |
| Notes 13, 107, 92, 93, 94, 183, 184 | **not read here.** Quoted through the six leaves above. Nothing below rests on their unread parts beyond the named joins. |
| GMPS, Fejoz, Zhao, Herman, Meyer, Moeckel; any outside paper | **not used.** |

No float run is used as proof. The only numbers below that are checked are exact rationals.

## 2. Setting

`G = 1`, exact masses `m_i > 0`, centre of mass at rest, total energy `E = -W < 0`, hit distance
`d > 0`, section `S1 >= d`. For a pair `{i,j}` with far body `k`: `n = m_i m_j / (m_i + m_j)`,
`k = m_i m_j`, `r = |q|`, `q = x_i - x_j`, `s = n |q x q'|`, `E_P = (1/2) n |q'|^2 - k/r`. The
margin (r29) is `u = E_P - E`. `Sigma = m_1 m_2 + m_1 m_3 + m_2 m_3` is the sum of the three mass
products; `gmin` is the least of the three gaps; `h > 1` is the hysteresis ratio; the dwell speed
constant is `V^2 = 2 Sigma / (d mu_min)`, `mu_min` the least reduced mass.

## 3. Step r24 -- the compact spin bootstrap

**Statement.** Let `I = [t0, t0 + Theta]`. Suppose (H1) every gap is `<= S1` on `I`; (H2) all gaps
are `>= d` at `t0`; (H3) for each pair `Theta K_ij <= s_ij(t0) - sigma_ij`, with

    E_cap,ij = max(0, E + (k_ic + k_jc)/d),   sigma_ij^2 = 2 n_ij d (k_ij + d E_cap,ij),
    K_ij = min( 2 n_ij m_c S1^2/d^3 , 4 n_ij m_c S1/d^2 ).

Then the solution exists on all of `I`, all gaps stay `>= d` there, and
`s_ij(t) >= s_ij(t0) - K_ij (t - t0)` for all three pairs and all `t` in `I`.

**Proof.** *(Energy cap.*) The Jacobi split gives `T = (1/2) n_ij |q'|^2 + (1/2) mu |R'|^2` with
`mu > 0`, so `T_pair <= T`. On the good set all gaps are `>= d`, so
`U = k/r + k_ic/a + k_jc/b <= k/r + (k_ic + k_jc)/d`. Hence
`E_pair = T_pair - k/r <= T - k/r = E + k_ic/a + k_jc/b <= E + (k_ic + k_jc)/d`, and
`E_pair <= E_cap`. *(Size from spin.*) Lagrange's identity gives
`s^2 = n^2 (r^2 |q'|^2 - (q.q')^2) <= n^2 r^2 |q'|^2 = 2 n r^2 T_pair = 2 n r (k + r E_pair)
<= 2 n r (k + r E_cap)` (program `the_lagrange_identity_in_space`,
`the_size_from_the_spin_cap`). *(Cut.*) The map `phi(r) = 2 n r (k + r E_cap)` is strictly increasing
for `r > 0` because `n, k > 0` and `E_cap >= 0`; so `s^2 <= phi(r)` and `s^2 >= phi(d) = sigma^2`
force `r >= d` (program `the_corrected_spin_threshold_forces_the_floor`,
`the_corrected_threshold_is_exactly_what_the_bootstrap_consumes`, the monotone cut J-MONO).
*(Tide.*) With `a, b` the other two gaps, `r <= a+b`, `a, b >= d`, the third body's tide gives
`|g(a_vec) - g(b_vec)| <= r (a+b)/(a^2 b^2)` (Lemma T below), so the spin rate obeys
`|ds/dt| <= n m_c r^2 (a+b)/(a^2 b^2) <= K_ij`; the two sharp bounds are `(a+b)/(a^2 b^2) <= 2/d^3`
and, WLOG `a <= b`, `r^2 (a+b)/(a^2 b^2) <= 4 S1/d^2` (program `the_tide_bound_second`,
`the_tide_bound_with_the_size_cap`, `the_suggested_k_is_weaker_than_the_sharp_ones`).
*(Rate.*) `|ds_ij/dt| <= K_ij` on the good set, so `s_ij` loses at most `K_ij (t - t0)` (program
`the_spin_rate_bound_gives_a_linear_loss`, join J-MV). *(Continuation.*) Named `sorry` J-OC
(`the_open_closed_continuation_in_time`): the good-time set `A_t` is nonempty, closed and open in the
connected interval, so it is all of `I`. []

**Lemma T (the tide).** With `A = |x|`, `B = |y|`, `c = |x - y|` and `2 x.y = A^2 + B^2 - c^2`,

    A^4 B^4 |g(x) - g(y)|^2 = (A-B)^2 (A^2 + AB + B^2) + A B c^2        (identity, hand)
                          <= c^2 (A+B)^2,                                 (checked)

so `|g(x) - g(y)| <= c (A+B)/(A^2 B^2)`. The identity is the hand expansion (the sibling leaf
`s2-compact-spin-bootstrap` checks it in its own program); the `<=` step is checked here as
`the_grazing_torque_core`, using `c^2 >= (A-B)^2` (the triangle inequality). So the tide bound that
`K_ij` rests on is a checked inequality plus one hand identity, not a bare read.

**What it is worth.** The theorem certifies only
`Theta* = min_ij (s_ij(t0) - sigma_ij)/K_ij`, a fraction `d/S1` of one local dynamical time, and it
does not iterate. This is the quantitative reason the longer compact segment needs the validated
enclosure of the sibling leaf.

**Named sorry and joins.** J-OC (the continuation). J-MV (mean value). J-LemmaT identity (hand). The
WLOG `a <= b` in the third tide bound is by symmetry of `a, b`.

## 4. Step r28 -- the finite-segment switch budget, and the per-switch loss

**Statement.** On `[0, tau]` with all gaps `>= d` and `V` bounding every relative speed, let
`t_1 < ... < t_N` be the switch times (a switch at `t = 0` counts). Then

1. `N <= 1 + 2 V tau / ((h-1) d)`;
2. with the per-switch loss `c` of the theorem below, if the margin at `0` is `e`, the margin does
   not drop between switches, and `tau < tau* := ((e/c - 1)(h-1)d)/(2V)`, then the margin at `tau`
   is `>= e - N c > 0`;
3. `tau* > 0` if and only if `e > c`.

**Proof.** (1) Consecutive switches satisfy `t_{n+1} - t_n >= tau_h = (h-1)d/(2V)` (step r64). So
`t_N >= (N-1) tau_h`, and `t_N <= tau` gives `(N-1) k <= 2 V tau` with `k = (h-1)d`; rearranged,
`N <= 1 + 2V tau/k` (program `the_switch_count_bound_from_the_dwell_time`). (2) `tau < tau*` means
`2 V tau c < (e - c) k`; with `N k <= k + 2V tau` this gives `N k c < e k`, so `N c < e` (program
`below_tau_star_the_budget_is_not_used_up`, `margin_survives_below_tau_star`). (3) `tau*` has the
sign of `e/c - 1` (program `tau_star_is_positive_exactly_when_the_margin_exceeds_the_loss`,
`tau_star_is_not_positive_when_the_loss_is_at_least_the_margin`). []

**The per-switch loss is a data constant (retires the earlier sorry).** At a switch the state does
not move; only the label changes, from the old pair `P` to the new pair `Q`. The rule (r64) fires
when `g_P = h g_min = h g_Q`, so `r_P = h r_Q` and `r_Q >= d`. The margin is the state function
`u = E_label - E` (r29), so the jump at the switch is `u_Q - u_P = E_Q - E_P` at the same state
(program `the_margin_jump_is_the_pair_energy_difference`). Write `k_P, k_Q` for the two mass
products and `T_P, T_Q` for the two pair kinetic energies, so `E_P = T_P - k_P/r_P`,
`E_Q = T_Q - k_Q/r_Q`. Then

    E_Q - E_P = (T_Q - T_P) - (k_Q - k_P/h)/r_Q.

Now `T_P <= T` (Jacobi split) and `T = E + U < U <= Sigma/d`, so `T_P < Sigma/d` and `T_Q >= 0`. Put
`z = k_Q - k_P/h` and `mu = max(0, z)`, so `mu >= z` and `mu >= 0`. If `z >= 0` then
`-z/r_Q >= -z/d >= -mu/d`; if `z < 0` then `-z/r_Q > 0 >= -mu/d`. Either way
`(T_Q - T_P) >= -T_P >= -Sigma/d`, so

    E_Q - E_P >= -(Sigma + mu)/d.                                   (the per-switch bound)

This is checked as `the_per_switch_margin_jump_is_bounded_below_by_the_data` (target cleared by
`h r_Q d`, hypotheses `h > 0`, `d > 0`, `r_Q >= d`, `T_Q >= 0`, `d T_P <= Sigma`, `mu >= 0`,
`h mu >= h k_Q - k_P`). So the loss `c` of the budget is at most
`c = (Sigma + max_{switch} max(0, k_Q - k_P/h))/d`, a constant of the data (masses, `d`, `h`) alone:
uniform, explicit, and the same for every switch. **The earlier leaf carried this `c` as a named
sorry (`per_switch_loss_c`); it is not a hypothesis.**

**Correction of the earlier norm remark.** The earlier leaf said `c` is uniform "only in the weighted
norm of the Jacobi change". That is true of the loss from re-expressing a state *enclosure* in a new
chart (r63), where the Euclidean width grows by up to `phi`. It is *not* the per-switch *margin*
loss: with the exact state function (r29) the margin jump is read off at the switch surface (the
identity above) and needs no enclosure, so `c` is data-explicit in any norm. The weighted-norm factor
belongs to a computational enclosure realization (the sibling validated-segment leaf), not here.

**What is left of r28.** The bound (2) also assumes the margin does not drop *between* switches. That
carry is node B / M1 (`b4-s2-tail-switch-gate-transfers`), not this leaf. What this leaf shows is
that the *discrete* half is unconditionally a data quantity; only the *continuous* carry remains.

## 5. Step r29 -- the margin as a state function, the correction, and the converse

**The exact identity.** With `E = -W`, `u = E_P - E = E_P + W`. With the Jacobi split
`E = E_P + T_out - U_far` (`U_far = m_k(m_i/d_i + m_j/d_j)`, `T_out = (1/2) f |Y'|^2`),
`u = U_far - T_out` exactly (program `the_margin_is_the_pair_energy_plus_the_binding`,
`the_margin_is_the_far_pull_minus_the_far_motion`). So `u` is a function of the labelled state.

**The claim as worded is ill-posed.** The requested form is: on a compact forward-invariant `Omega`
with all gaps `>= d`, `inf_Omega u > 0` iff `u` is bounded below by a function of `W` and `sup T`.
*Reading A (the function may depend on `Omega`):* take `F = inf_Omega u`; both sides are the same
sentence. *Reading B (one fixed function):* the sufficient direction holds but the necessary
direction is false: `U` rises when the far body is near, so `T` may exceed `U_min` while `u >= eps`
pointwise. So r29 is **reduced**: the honest content is "find a forward-invariant compact `Omega`
inside `{u >= eps}`", and by the trap lemma that is exactly the original tail question.

**The loss picture is an identity, not an estimate.** With `c_k = e_k - e_{k+1}` the margins
telescope: `e_n = e_0 - (c_0 + ... + c_{n-1})` (program
`the_actual_losses_telescope_to_the_state_function`), so a positive floor is
`sup_n (c_0 + ... + c_{n-1}) < e_0`, a statement about the **signed** partial sums, not the sum of
`|c_k|`. Summability of the losses is sufficient, not necessary: the alternating margins
`3/2, 1/2, 3/2, 1/2, ...` keep `inf e = 1/2 > 0` while the summed absolute losses are `4` after four
switches (program `a_margin_can_stay_positive_with_losses_that_do_not_sum`, exact).

**Trap lemma (T, no sorry).** If the forward orbit stays in `Omega` and `u >= eps` on `Omega`, the
margin at every later time is `u` of a state of `Omega`, hence `>= eps`; no loss is summed (program
`the_trap_gives_the_margin_without_summing_any_loss`, one line). The sufficient direction needs no
hypothesis on `Omega` beyond forward invariance.

**Converse C, made precise, and the obstruction.** The earlier leaf claimed: if an orbit has
`inf_t u >= eps` and stays in a bounded region (gaps `>= d`, diameter `<= S1`), then the closure of
its labelled orbit is compact, inside `{u >= eps}`, and forward invariant, *provided the hybrid flow
is semicontinuous*. The compactness and the bound are immediate (`u` is continuous in the position
for a fixed label; labels are discrete, so the infimum over the closure equals that over the orbit).
The forward invariance is where the subtleties live, and the unconditional reading is **false**:

* It holds when the switch surface `{g_P = h g_min}` has **no tangential contact** in the
  limit set. Then the label is locally constant near each limit point, and forward invariance
  follows from continuous dependence of the flow on initial data together with the local finiteness
  of switch times (r64). This is join J-SEMI.
* It fails at a tangential contact, where the first-switch-time map is discontinuous. Model: the
  contracting flow `x'(t) = -x(t)` on the line, switch surface `Psi(x) = x^2` (a double zero at
  `0`). From `x_0 > 0`, `x(t) = x_0 e^{-t}` decreases to the tangential contact `0` and never
  reaches it, so `Psi = x(t)^2 > 0` and the label stays `P` for all `t`; the labelled closure is
  `[0, x_0] x {P}`. But the prescribed flow from the closure point `(0, P)` fires at `t = 0`
  (`Psi(0) = 0`) and continues with label `Q`, so `(0, Q)` lies in the image of the closure under
  the flow and *not* in the closure. The labelled closure is therefore **not** forward invariant.

So the earlier "semicontinuity" hypothesis is neither automatic nor vacuous: the corrected converse
carries the hypothesis (ND) *no tangential contact of the switch surface along the limit set*, and
the unconditional statement is false (the model). Whether (ND) holds for a bounded three-body orbit
is not decided here. Its content is the outer boundary of the open tail question, not a smaller one.

**Named sorry.** J-SEMI, scoped: the converse holds iff (ND); the program records this as
`the_tangency_model_shows_the_converse_needs_no_grazing_contact`, and the model above shows the
hypothesis is needed.

**`u = 0` occurs inside the region.** Equal masses `1`, positions `(0,0), (1,0), (2,0)`, velocities
`(-1/2,0), (-1/2,-1), (1,1)`: momentum `0`, gaps `1, 1, 2 >= 1`, `T = 7/4`, `U = 5/2`,
`E = -3/4`; for `P = (1,2)`, `E_P = -3/4`, so `u = 0` (program
`an_exact_state_with_zero_margin_and_a_wide_enough_floor`). The zero set of `u` is a hypersurface,
not an edge of the region. (The source leaf's prose had `T = U = 3/2`; the exact values are above.)

## 6. Step r36 -- infinite switches and the DENS hypothesis

**Statement and proof.** A switch interval is a time interval on which `i` orbits the bound pair
`jk`; each has length `>= c = (h-1)d/V`. Around a zero `s` of `D = r_ij - r_ik`,
`|D(t)| <= 2V |t - s| < (h-1)d <= (h-1) p` for `|t-s| < (h-1)d/(2V)`, so that interval is in the band
(program `a_half_transit_from_equality_to_an_edge_takes_the_notes_time`). A full transit crosses `D`
from `+(h-1) p(a)` to `-(h-1) p(b)`, so `2V (b-a) >= (h-1)(p(a)+p(b)) >= 2(h-1)d`, i.e.
`b - a >= (h-1)d/V` (program `a_transit_between_the_band_edges_takes_at_least_h_minus_one_d_over_V`).
The transit intervals are pairwise disjoint inside `[0,T]` (J-COUNT), so `N(T) c <= T` (program
`disjoint_transits_of_length_c_fit_in_the_window`), and `|B(T)| >= c N(T)`.

**The correct ending needs DENS.** Infinitely many switches alone give `|B| = infinity` but not
positive density. Under the hypothesis **DENS** (`limsup_T N(T)/T > 0`) one gets
`|B(T)|/T >= c N(T)/T`, hence positive upper density at least `c limsup N(T)/T` (program
`positive_switch_density_gives_positive_bound_density`). The count grows like `log T` for switches
at times `2^n`, which satisfies the count bound yet has density zero (program
`infinitely_many_switches_alone_give_no_density`, the arithmetic only). So the task's "infinitely
many switches imply positive upper density" is **not proved**; the corrected statement is the
conditional one. Named joins: J-COUNT, J-ANALYTIC.

## 7. Step r63 -- the Jacobi change map is an isometry between the weighted forms

**Statement and proof.** From `(i,j;k)` to `(i,k;j)` the change is `(q', Y') = A (q, Y)` with
`a = m_j/kappa`, `b = m_i M/(kappa kappa')`, `c = m_k/kappa'`, `kappa = m_i + m_j`,
`kappa' = m_i + m_k`, `M = m_i + m_j + m_k`, `A = [[a,1],[b,-c]]` (program `q_prime_is_Y_plus_a_q_part`,
`Y_prime_is_the_stated_combination`). Since `m_i M + m_j m_k = kappa kappa'`, `det A = -1` (program
`jacobi_change_determinant_is_minus_one`). With `W = diag(n,f)`, `W' = diag(n',f')`,
`n = m_i m_j/kappa`, `f = kappa m_k/M`, `n' = m_i m_k/kappa'`, `f' = kappa' m_j/M`, one has
`A^T W' A = W` entry by entry (program `jacobi_change_weights_carry_the_metric`), and the metric
identity holds in the **plane** as a check on the two components directly (program
`the_jacobi_isometry_in_the_plane`), so the polarisation step J-POLAR is no longer a read-only join:
the weighted norm is carried exactly (operator norm 1 in the weighted norms). Since
`a^2 + b^2 + c^2 <= 2` (program `jacobi_change_frobenius_bound`), the Euclidean operator norm
satisfies `sigma_1^2 <= F^2 = 1 + a^2 + b^2 + c^2 <= 3`; hence the Euclidean width of the image of
any plane vector is at most `sqrt 3` times the width, checked directly (program
`the_euclidean_width_bound_is_three`), needing no operator-norm join. The sharp constant is
`phi = (1 + sqrt 5)/2 < sqrt 3`, from `sigma_1^2 = (F^2 + sqrt(F^4 - 4))/2` increasing in `F^2`
(program `the_characteristic_polynomial_of_the_gram_matrix`, join J-SPEC).

**Use.** A transfer lemma states its widths in the weighted norm (loss exactly 1, which makes any
enclosure re-expression uniform), or in the Euclidean norm (loss at most `phi`, and at most
`sqrt 3` in the join-free form). Note this is the *enclosure* loss; the per-switch *margin* loss of
section 4 is data-explicit and needs neither.

**Named joins.** J-SPEC (the Euclidean operator norm equals `sigma_1(A)`, and `sigma_1` is increasing
in `F^2`). No `sorry`.

## 8. Step r64 -- the global-minimum hysteresis dwell time

**Statement and proof.** Rule: the current pair `P` is abandoned at the first time `t` (at or after
it was taken) with `g_P(t) = h gmin(t)`, `h > 1`; the new pair is a **global** minimizing pair.
*(Speed bound.*) The Lagrange identity
`(m_a+m_b)(m_a|u_a|^2 + m_b|u_b|^2) = m_a m_b |u_a-u_b|^2 + |m_a u_a + m_b u_b|^2` (program
`the_pair_kinetic_energy_splits_with_the_reduced_mass`) gives `T >= mu_ab |v_a - v_b|^2/2`; with
`E = -W < 0` and all gaps `>= d`, `T < U <= Sigma/d`, so `|v_a - v_b|^2 <= 2 Sigma/(d mu_min) = V^2`.
*(Dwell.*) For consecutive switches `t_1 < t_2` (`P -> Q` at `t_1`, `Q -> X` at `t_2`),
`f = g_Q - g_X` has `f(t_1) <= 0` (Q was minimal) and `f(t_2) = (h-1) g_X(t_2) >= (h-1)d` (program
`the_gap_difference_at_a_switch_is_h_minus_one_times_the_gap`), and `|f'| <= 2V`, so
`t_2 - t_1 >= (h-1)d/(2V)` (program `the_dwell_time_is_the_gap_change_over_twice_the_speed`).
*(Count.*) `N` switches in `[0,T]` give `(N-1) tau_h <= T`, i.e. `N <= 1 + 2VT/((h-1)d)`; on
`[0, infinity)` the switch times are locally finite (program
`the_change_count_is_finite_on_every_compact`). []

**Corrections.** The rule must be "switch to the smallest-gap pair", and at `t = 0` only
`g_P >= h g_Q` is known, so the band statement holds at switches with `t_1 > 0` only. The dwell time
is a lower bound, not the true minimum. Named join J-calc (Lipschitz gaps: `g` is `C^1` with
`|g'| <= |v_ab|`; mean value / intermediate value).

## 9. What the six pieces are, every join, every sorry

| Piece | Residual | Statement | Finite check | Named gap |
| --- | --- | --- | --- | --- |
| Spin bootstrap | r24 | all gaps `>= d` for time `Theta*` | section 3 | J-OC (sorry), J-MV, J-LemmaT identity |
| Switch budget | r28 | `N <= 1 + 2V tau/((h-1)d)`; `c = (Sigma+mu)/d` explicit | section 4 | carry-between-switches (node B) |
| Margin as state function | r29 | `u = U - T` exact; converse needs (ND) | section 5 | J-SEMI (sorry), J-CLOSE-if-(ND) |
| Infinite switches | r36 | `|B| >= c N`; density needs DENS | section 6 | J-COUNT, J-ANALYTIC |
| Jacobi change | r63 | `A^T W' A = W`; `sigma_1 <= phi`, `<= sqrt 3` checked | section 7 | J-SPEC |
| Hysteresis dwell | r64 | `t_2 - t_1 >= (h-1)d/(2V)` | section 8 | J-calc |

**Joins by reading (no program checks them):** J-MV (mean value inequality); J-LemmaT identity (the
hand expansion of `A^4 B^4 |g - g|^2`); J-SEMI (continuous dependence of the flow, no tangential
contact); J-COUNT (disjointness of the transit intervals); J-ANALYTIC (real analytic flow, isolated
zeros of `D`); J-SPEC (Euclidean operator norm `= sigma_1(A)`, monotone in `F^2`); J-calc (Lipschitz
gaps, interior maximum of a `C^2` function is a turn); J-def (reading of NOHIT / turn / excursion /
final departure). **Removed since the earlier version:** J-LAGRANGE and J-POLAR, now checked on
coordinate unknowns.

**Named `sorry`s (2):** `the_open_closed_continuation_in_time` (J-OC, textbook ODE extension);
`the_tangency_model_shows_the_converse_needs_no_grazing_contact` (J-SEMI, the scoped converse, with
the model showing the hypothesis is needed). **Retired since the earlier version:**
`the_per_switch_loss_is_a_hypothesis` -- the per-switch loss is now proved (section 4).

## 10. Corrections carried into this leaf

1. **r24.** The threshold `sqrt(2 n k d)` of the request is wrong in the compact region (`E_pair`
   can be positive); the correct cap is `sigma^2 = 2 n d (k + d E_cap)`, `E_cap = max(0, E +
   (k_ic+k_jc)/d)`. The extra margin `d' > d` is not needed, and the sign of `E` is not used.
2. **r28.** `tau*` is positive **iff** `e > c`; "explicit and positive" needs `e > c`. **And the
   uniform loss `c` is not a hypothesis:** it is `<= (Sigma + max(0, k_Q - k_P/h))/d`, a data
   constant (the earlier leaf and its source `r2-g3-s2-finite-segment-switch-budget` called it
   uncontrolled; with the exact r29 jump it is controlled). The earlier "uniform only in the weighted
   norm" remark is a statement about enclosure re-expression, not the margin jump.
3. **r29.** The `iff` as worded is empty (Reading A) or false in its necessary direction (Reading B);
   the content is the forward-invariant set `Omega`. The converse needs the non-degeneracy hypothesis
   (ND); without it the labelled closure can fail forward invariance (the grazing model). The source
   prose's "`T = U = 3/2`" is corrected to `T = 7/4`, `U = 5/2`, `E = E_P = -3/4`, `u = 0`.
4. **r36.** "Positive upper density from infinitely many switches" is not proved; it needs DENS.
5. **r63.** "Operator norm 1" holds between the two weighted forms `W` and `W'` (they differ); the
   Euclidean loss is `sigma_1 <= phi`, and `<= sqrt 3` in the checked join-free form.
6. **r64.** The rule must be stated exactly (switch to the smallest-gap pair), and the band statement
   holds at switches with `t_1 > 0` only.

## 11. Interface to the parent, and checks

Each piece supplies the next step what it needs: r24 gives a finite short-time floor certificate
(S2(a) on a bounded window); r64 and r28 give the switch bookkeeping, with the per-switch loss now
explicit; r63 makes the enclosure transfer loss bounded; r29 says the margin is a state function so
no loss is estimated; r36 gives the geometry and duration of the switch intervals. Together they
leave the parent S2 with exactly one open input, `NB(d, S1)` on the infinite tail (and, off the
switch path, `ID`), which is not this leaf. No piece rests on H; where the S2 tail needs the all-time
floor `spin_floor_for_all_time`, the interface is stated and the input is left to the separate
all-time work.

```sh
uv run chemlean three_bodies/leaves/b4-s2-tail-small-finites.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-small-finites.chem.py
```

Result: `not finished (42 theorems; resting 2 on sorry, 32 on assumptions)`, and `--sorries` lists
exactly the two named in section 9. The 32 "on assumptions" are the `with given(...)` side conditions
(positivity of masses, `h > 0`, `d > 0`, the stated hypotheses), not gaps. `ruff check` and
`ruff format --check` pass on this file. Full checks (`ruff` over the tree, `pytest`, `--sorries` on
`general_theorem.chem.py`) belong to the final judge and were not run here. No other file was edited;
nothing was committed.
