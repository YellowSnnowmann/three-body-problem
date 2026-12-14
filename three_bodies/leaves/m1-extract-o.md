# m1-extract-o: mechanical micro-ledger for node O under parent Q

Node **O** of [`LEAF_B.md`](../../LEAF_B.md): "Recognize arbitrarily large returns" (OPEN).
Parent is **Q** ("Separate the remaining negative-energy motions"); by the checked DAG,
`Q <- B, P, O` is a UNION and `O <- O1, O2, O3` is an AND. This file splits O's exact
remaining claim into elementary obligations. It proves nothing about the motion, adds no
chemlean rule, and edits no existing file. `strict_closed = false`; no node is closed.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| [`LEAF_B.md`](../../LEAF_B.md), especially the O rows and "P, O and termination" | **read in full** |
| [`m1-micro-inventory.md`](m1-micro-inventory.md), the O section and the blocked-parent table | **read in full**; this is the directly linked dependency ledger |
| [`b4-o-oscillatory-a1-rational-start.md`](b4-o-oscillatory-a1-rational-start.md) and `.chem.py` | **read in full** (leaf O1's file) |
| [`b4-o-oscillatory-a5-peak-divergence.md`](b4-o-oscillatory-a5-peak-divergence.md) and `.chem.py` | **read in full** (leaf O2's file) |
| [`b4-o-oscillatory-b8-gate-pairchange.md`](b4-o-oscillatory-b8-gate-pairchange.md) and `.chem.py` | **read in full** (leaf O3's file) |
| [`b4-o-oscillatory-real-peak-assembly.md`](b4-o-oscillatory-real-peak-assembly.md) head and `.chem.py` | **read**; used only for the checked O1/O2/O3 assembly arithmetic |
| [`b4-x-integration-dependency-dag.md`](b4-x-integration-dependency-dag.md) | **read** for the O <- O1,O2,O3 edge and the Q UNION node |
| [`CHEMLEAN-WAVE-INTEGRAL-DESIGN.md`](CHEMLEAN-WAVE-INTEGRAL-DESIGN.md) | **read** (header and gap statement); status is design only |
| [`K7-MICRO-LEDGER.md`](K7-MICRO-LEDGER.md), [`K3-K4-MICRO-LEDGER.md`](K3-K4-MICRO-LEDGER.md) | **read** for the construct names and for the meanings of A06 and A15 |
| Notes 37, 38, 39, 41, 107, 142, 143, 182 | **not opened here**; used only as they are carried by the three O leaves |
| Alekseev, GMPS, Sitnikov, Moser, McGehee, Chazy, BFM | **not read**; quoted only in the leaves, nothing here rests on them |

No float run is used. Every number below is exact or an explicit rational bound.

## Method and legend

One row is one elementary implication: one rational inequality, one substitution, one
quotient or remainder step, or one finite induction. Every row names a checked theorem in an
existing O program where one exists, or the exact chemlean construct. The hard exclusions of
the task are applied: A06 (FTC part 2), A15 (the trig-circle certificate), wave-integral
composition, a cited mathematical source, an unproved read-only join, external analysis, and
numerical evidence are all kept out of the eligible rows.

An explicit scalar or geometric premise may be a hypothesis of an eligible row **only** when
the row is a self-contained implication from that premise. Such a premise is *not* thereby
established; where the leaf takes it by reading it is listed again in the dropped section.

Legend: **CHECKED** = an existing theorem in an O program checks the row. **ROUTE** = the row
is elementary and chemlean's `show`/`exact`/`change`/`repeats`/`for_each_n` can carry it, but
it is not a separate existing theorem. **CONDITIONAL** = eligible arithmetic whose antecedent
is one of the dropped premises; the implication is elementary, the antecedent is not proved.

## 1. The claim, and its case split

From `LEAF_B.md` (O rows) and the three child leaves:

> **O.** Under negative energy, no hit and no positive-speed departure, recognize the third
> alternative: the orbit has infinitely many returns to the section `{R = S1}`, with a
> subsequence of return peaks diverging, and the passages through the compact encounters,
> including changes of nearest pair, are valid.

The AND node splits exhaustively:

* **O1** (infinitely many returns of this orbit): (a) an exact rational start `x0` and a
  proposed infinite itinerary or first-return rule; (b) safety of every chosen excursion;
  (c) the intervening times tend to infinity (non-Zeno).
* **O2** (a subsequence of peaks diverges): (a) the binding/peak sandwich at a turn;
  (b) the contraction-to-growth arithmetic; (c) for every bound some actual return peak
  exceeds it.
* **O3** (transitions through close encounters): (a) the note-107 gate forbids a pair change
  through the gated body; (b) change-of-pair bookkeeping with one Jacobi factor and no
  additive loss; (c) next-launch-pair routing, the exhibited rational start and tie
  arithmetic; (d) the section-7 sign-test logic; (e) the occurrence question.

Sections 2 to 4 place every one of these pieces in the eligible ledger or in the dropped
section. The parent edge `O => Q` is the classification read from `general_theorem.chem.py`;
it is dropped.

**Coverage map.** Every piece of the case split appears in at least one of the two lists; no
piece is omitted and no piece is both.

| piece of O's claim | eligible rows | dropped rows |
| --- | --- | --- |
| O1(a) exact rational start and infinite itinerary | O1-05, O1-06, O1-07 (auxiliary arithmetic only) | D02, D03, D05, D06, D07, D08, D09 |
| O1(b) safety of every chosen excursion | none | D04 |
| O1(c) intervening times tend to infinity | O1-01, O1-02, O1-03, O1-04, O1-08, O1-09 | D10, D17 |
| O2(a) binding/peak sandwich at a turn | O2-01, O2-02, O2-03, O2-04, O2-05, O2-20 | D11, D12 |
| O2(b) contraction-to-growth arithmetic | O2-06 to O2-19 | D13, D14 |
| O2(c) for every bound some actual peak exceeds it | O2-12, O2-13 (given the peak lower bound) | D14, D15, D16, D18, D19, D20, D21 |
| O3(a) note-107 gate forbids a gated pair change | O3-01 to O3-06, O3-13 to O3-16 | D22 |
| O3(b) change-of-pair, one factor, no additive loss | O3-07, O3-17 to O3-22 | D23 |
| O3(c) routing, exhibited rational start, tie arithmetic | O3-23 to O3-30 | D24, D25 |
| O3(d) section-7 sign-test logic | O3-31 to O3-34 | none |
| O3(e) occurrence question | none | D26, D27, D28, D29 |
| parent edge `O => Q` | none | D01 |
| external, numerical | none | D30, D31 |

## 2. Eligible obligations: O1

| id | exact hypotheses | exact conclusion | one proof step (route) | status |
| --- | --- | --- | --- | --- |
| O1-01 | `beta > 0`; `beta*M >= 3/4` | `M >= 3/(4*beta)` | multiply the order inequality by `1/beta > 0`; a1 `the_peak_is_at_least_three_quarters_over_the_binding` | CHECKED |
| O1-02 | `M > 0`; `mu > 1`; `Mp >= mu*M` | `Mp > M` | order transitivity: `Mp >= mu*M > M`; a1 `a_growing_ratio_forces_the_peaks_up` | CHECKED |
| O1-03 | `S1 >= 1`; `lam > 1`; `a >= 0`; `S1*(lam-1)*j >= B+a` | `S1*(1+(lam-1)*j) - a > B` | subtract `B`: left side minus `B` is `(S1*(lam-1)*j-(B+a)) + a + (S1-1) >= 0`; a1 `the_peak_bound_passes_any_target` | CHECKED |
| O1-04 | `s > 0`; `c >= 0`; `k >= 1`; `s*(k-1) >= 2*(c+1)` | `(s/2)*(k^2-k) - c*k >= k` | factor `(k/2)*(s*(k-1)-2*(c+1)) >= 0`; a1 `return_times_exceed_any_bound` | CHECKED |
| O1-05 | `b > 0`; `q > 0`; `(a*q-b*p)^2 >= 1` | `((a/b-p/q)*b*q)^2 >= 1` | substitute the identity `(a/b-p/q)*b*q = a*q-b*p`; a1 `distinct_fractions_are_far_apart` | CHECKED |
| O1-06 | `Bq > 1`; `x*Bq = x+mm` | `x = mm/(Bq-1)` | subtract `x`, then divide by the nonzero `Bq-1`; a1 `a_periodic_point_of_an_expanding_map_is_rational` | CHECKED |
| O1-07 | `x = p/q`; `y = r/s`; `q > 0`; `s > 0`; `x^2+y^2 = 3` | `(p*s)^2 + (r*q)^2 = 3*(q*s)^2` | multiply `x^2+y^2 = 3` by `(q*s)^2 > 0` and substitute; a1 `a_rational_solution_of_x2_plus_y2_eq_3_clears_to_integers` | CHECKED |
| O1-08 | for every `n >= 0`: `tau_n >= s*n - c`; `t_0 = 0`; `t_{n+1} = t_n + tau_n`; `s > 0`; `c >= 0` | for every `n >= 0`: `t_n >= (s/2)*(n^2-n) - c*n` | induction on `n` via `repeats`; a5 `the_return_times_reach_any_bound`, real-peak `the_time_reached_is_a_quadratic_in_the_number_of_trips` | CHECKED |
| O1-09 | `t >= (s/2)*(n^2-n) - c*n`; `s*(n-1) >= 2*(c+1)`; `n >= 1`; `s > 0` | `t >= n` | factor `t-n >= (n/2)*(s*(n-1)-2*(c+1)) >= 0`; a5 `the_time_exceeds_any_bound` | CHECKED |

## 3. Eligible obligations: O2

| id | exact hypotheses | exact conclusion | one proof step (route) | status |
| --- | --- | --- | --- | --- |
| O2-01 | real vectors `Y,V`; `Y.V = 0`; `M = abs(Y) > 0`; `K = abs(V)^2`; `h = Y x V` | `h^2 = M^2*K` | Lagrange identity `abs(Y x V)^2 = abs(Y)^2*abs(V)^2-(Y.V)^2`, then `Y.V = 0`; chemlean K7-T02 Lagrange identity | ROUTE |
| O2-02 | `b = 1/M - j/(2*M^2)`; `M > 0` | `2*b*M^2 = 2*M - j` | multiply by `2*M^2`; a5 `the_binding_rearrangement` | CHECKED |
| O2-03 | `2*b*M^2 = 2*M - j`; `j >= 0`; `M > 0` | `b*M <= 1` | from `2*b*M^2 <= 2*M`, divide by `2*M > 0`; a5 `the_binding_is_at_most_one_over_the_peak` | CHECKED |
| O2-04 | `2*b*M^2 = 2*M - j`; `j <= H2`; `M >= S`; `S > 2*H2` | `4*b*M >= 3` | `j < M/2`, so `2*b*M^2 > 3*M/2`; divide by `2*M`; a5 `the_binding_is_at_least_three_quarters_over_the_peak` | CONDITIONAL |
| O2-05 | `2*b*M^2 = 2*M - j`; `j <= H2`; `M > 0` | `b*M >= 1 - H2/(2*M)` | `b*M = 1 - j/(2*M) >= 1 - H2/(2*M)`; a5 `the_sharper_peak_lower_bound` | CHECKED |
| O2-06 | `lam = 3*mu/4`; `mu > 4/3` | `lam > 1` | multiply the inequality by `3/4 > 0`; a5 `mu_above_four_thirds_gives_lambda_above_one` | CHECKED |
| O2-07 | `lam = 3*mu/4`; `lam > 1` | `mu > 4/3` | `mu = 4*lam/3 > 4/3`; a5 `lambda_above_one_gives_mu_above_four_thirds` | CHECKED |
| O2-08 | `b1*M1 <= 1`; `4*b2*M2 >= 3`; `mu*b2 <= b1`; all variables positive | `M2 >= (3*mu/4)*M1` | `mu*b2*M1 <= b1*M1 <= 1`, so `(3*mu/4)*M1 <= 3/(4*b2) <= M2`; a5 `binding_contraction_gives_peak_growth` | CHECKED |
| O2-09 | `Mk >= m0*lam^k`; `M2 >= lam*Mk`; `lam > 1`; `lam^k > 0`; `m0 > 0` | `M2 >= m0*lam^(k+1)` | substitute and use `lam*lam^k = lam^(k+1)`; a5 `one_step_of_the_geometric_peak_bound` | CHECKED |
| O2-10 | `4*beta_j*M_j >= 3`; `beta_j*mu^j <= beta_0`; `mu^j > 0`; `beta_0 > 0` | `4*beta_0*M_j >= 3*mu^j` | multiply `4*beta_j*M_j >= 3` by `mu^j > 0`, then `4*beta_0*M_j >= 4*beta_j*mu^j*M_j`; a5 `a_contracted_binding_gives_an_explicit_rational_peak_bound` | CHECKED |
| O2-11 | `4*b*M >= 3`; `b > 0` | `M >= 3/(4*b)` | divide by `4*b > 0`; a5 `a_small_binding_bound_forces_a_high_peak` | CHECKED |
| O2-12 | `M_{k+1} >= lam*M_k` for all `k >= 0`; `M_0 > 0`; `lam > 1` | `M_k >= M_0*lam^k` for all `k >= 0` | induction on `k` via `repeats`; real-peak `the_peaks_grow_at_least_geometrically` | CHECKED |
| O2-13 | `G > 0`; `lam > 1`; `B` rational; `G*lam^k <= B` for every `k >= 0` | contradiction: no finite `B` bounds `G*lam^k` | `for_each_n` (Archimedes): pick `k` with `G*lam^k - 2*B >= 0`, contradicting `G*lam^k <= B`; real-peak `no_finite_bound_holds_on_the_peaks` | CHECKED |
| O2-14 | `b1 = -E1`; `b2 = -E2`; `E2 = E1 + W` | `b1 - b2 = W` | substitute and simplify; a5 `the_binding_drop_is_the_tidal_work` | CHECKED |
| O2-15 | `b1 - b2 = W`; `b2 <= b1/mu`; `b1 > 0`; `mu > 0` | `W >= b1*(1-1/mu)` | `W = b1-b2 >= b1 - b1/mu`; a5 `a_binding_contraction_is_a_positive_work_bound` | CHECKED |
| O2-16 | `b1 - b2 = W`; `W >= b1*(1-1/mu)`; `b1 > 0`; `mu > 0` | `b2 <= b1/mu` | `b2 = b1-W <= b1 - b1*(1-1/mu) = b1/mu`; a5 `a_positive_work_bound_is_a_binding_contraction` | CHECKED |
| O2-17 | `b1 - b2 = W`; `b2 <= b1/mu`; `mu > 1`; `b1 > 0` | `W > 0` | `W = b1-b2 >= b1*(1-1/mu) > 0`; a5 `a_strict_contraction_needs_strictly_positive_work` | CHECKED |
| O2-18 | `b1 = b2`; `b1 > 0`; `b2 <= b1/mu`; `mu > 0` | `mu <= 1` | `b1 <= b1/mu` gives `1 <= 1/mu`, hence `mu <= 1`; a5 `a_binding_tangency_defeats_every_contraction` | CHECKED |
| O2-19 | `2*c1*W - 2*C0 <= D`; `c1 >= 3/4`; `C0 <= (5/2)*S3`; `W >= 0`; `S3 >= 0` | `D >= (3/2)*W - 5*S3` | replace `c1` and `C0` by the rational surrogates and use order transitivity; real-peak `the_o2_bound_with_rational_surrogates` | CONDITIONAL |
| O2-20 | `4*b*M >= 3`; `b < b0`; `b0 > 0` | `M > 3/(4*b0)` | `4*b0*M > 4*b*M >= 3`, divide by `4*b0`; real-peak `the_peak_is_at_least_three_quarters_over_the_binding_bound` | CHECKED |

## 4. Eligible obligations: O3

| id | exact hypotheses | exact conclusion | one proof step (route) | status |
| --- | --- | --- | --- | --- |
| O3-01 | `A,B,h,y > 0`; `g(y) = (A/y+B)^2*(A*y^2+B*h^2)` | `y*g'(y) - 2*g(y) = 2*A*B*(A+B*y)*(y^3-h^2)` | `change(g,[(y,1)])` exact derivative, then expand; b8 `the_gate_function_has_the_note_107_derivative_sign` | CHECKED |
| O3-02 | `0 < t <= y`; `y^3 <= h^2`; `t^3 <= h^2`; `h >= 1`; `A,B > 0` | `g(y) <= g(t)` | direct polynomial difference under the order constraints (derivative-sign identity O3-01); b8 `the_gate_function_is_decreasing_before_its_minimum` | CHECKED |
| O3-03 | `y <= 1+h`; `y^3 >= h^2`; `(1+h)^3 >= h^2`; `h >= 1`; `A,B > 0` | `g(y) <= g(1+h)` | direct polynomial difference under the order constraints; b8 `the_gate_function_is_increasing_after_its_minimum` | CHECKED |
| O3-04 | `t <= y <= 1+h`; `t < 1`; `h >= 1`; `g(t) < K`; `g(1+h) < K`; O3-02 and O3-03 | `g(y) < K` | split on `y^3 <= h^2` or `y^3 >= h^2`; apply O3-02 or O3-03 and transitivity; b8 `the_band_values_of_the_gate_function_are_all_below_K` | CHECKED |
| O3-05 | `h >= 1`; `0 < t < 1` | `h^2 >= 1`; `(1+h)^3 >= h^2`; `t^3 < h^2` | order algebra; b8 `the_critical_point_lies_inside_the_band` | CHECKED |
| O3-06 | `W = U-T`; `L^2 <= 2*T*I`; `T > 0`; `I > 0`; `M > 0`; `W > 0`; `U > 0` | `2*W*M*L^2 <= M*I*U^2` | `L^2 <= 2*T*I` and `U^2 = (T+W)^2 >= 4*T*W`, multiply by `M*I > 0`; b8 `the_energy_split_bounds_K_by_the_inertia` | CHECKED |
| O3-07 | point masses `m_a > 0` at `x_a` with velocities `v_a`; `L = sum m_a*(x_a cross v_a)`; `T = sum (m_a/2)*abs(v_a)^2`; `I = sum m_a*abs(x_a)^2` | `L^2 <= 2*T*I` | Lagrange identity / sum of squares; chemlean K7-T02 Lagrange identity (plane and space) | ROUTE |
| O3-08 | `m = m_j+m_k > 0`; `M = m_i+m`; `S = abs(Y)^2`; `r_ij^2+r_ik^2-l^2 = 2*D`; `S = (m_j^2*r_ij^2+m_k^2*r_ik^2+2*m_j*m_k*D)/m^2` | `S + (m_j*m_k/m^2)*l^2 = (m_j*r_ij^2+m_k*r_ik^2)/m` | substitute `2*D` and expand; b8 `the_far_position_identity_general` | CHECKED |
| O3-09 | `m = m_j+m_k`; `M = m_i+m`; `h >= 1`; `r_ij <= h*p`; `r_ik <= h*p`; O3-08 identity; `A = m_j*m_k`; `B = m_i*m` | `A*(M/m)*l^2 + B*S <= A*l^2 + B*h^2*p^2` | substitute both band bounds into O3-08; b8 `the_inertia_is_at_most_the_band_value_general` | CHECKED |
| O3-10 | `U = A/l + m_i*m_j/r_ij + m_i*m_k/r_ik`; `B = m_i*(m_j+m_k)`; `l = y*p`; `r_ij >= p`; `r_ik >= p`; `p > 0` | `(A/y+B)/p >= U` | substitute `r_ij,r_ik >= p` and `l = y*p`, combine fractions; b8 `the_potential_is_at_most_its_band_value` | CHECKED |
| O3-11 | `(A/y+B)/p >= U`; `U > 0` | `((A/y+B)/p)^2 >= U^2` | square preserving order on nonnegative sides; b8 `the_square_of_an_upper_bound` | CHECKED |
| O3-12 | `p^2*(A*y^2+B*h^2) >= MI`; `((A/y+B)/p)^2 >= U2`; `MI >= 0`; `U2 >= 0` | `(A/y+B)^2*(A*y^2+B*h^2) >= MI*U2` | multiply two inequalities with nonnegative sides; b8 `the_product_of_the_inertia_and_potential_bounds` | CHECKED |
| O3-13 | `K <= MIU2`; `(A/y+B)^2*(A*y^2+B*h^2) >= MIU2` | `K <= g(y)` | order transitivity; b8 `the_chain_gives_K_at_most_g` | CHECKED |
| O3-14 | `p > 0`; `t > 0`; `t < 1`; `r_jk >= p` | `r_jk > t*p` | `r_jk >= p > t*p`; b8 `a_gated_tie_is_impossible` | CHECKED |
| O3-15 | `p > 0`; `0 < t < 1` | `t*p < p` | multiply `t < 1` by `p > 0`; b8 `a_gate_forbids_the_switch_through_the_gated_body` | CHECKED |
| O3-16 | `K <= g(y)`; `g(y) < K`; `y <= 1+h`; O3-04 for the actual band point | `y < t` | contradiction: `t <= y` would put `y` in the band and give `g(y) < K <= g(y)`; with `y <= 1+h`, order trichotomy gives `y < t` (the leaf's J-contra) | ROUTE |
| O3-17 | `m_i,m_j,m_k > 0`; `n = m_i*m_j/kappa`; `f = kappa*m_k/M`; `n' = m_i*m_k/kapp`; `f' = kapp*m_j/M`; `q' = Y+(m_j/kappa)*q`; `Y' = (m_i*M/(kappa*kapp))*q-(m_k/kapp)*Y` | `n*q^2+f*Y^2 = n'*q'^2+f'*Y'^2` | substitute the map and expand; b8 `the_change_map_carries_the_weighted_form` | CHECKED |
| O3-18 | same masses; `a = m_j/kappa`; `b = m_i*M/(kappa*kapp)`; `c = m_k/kapp`; `W = diag(n,f)`; `W' = diag(n',f')`; `A = [[a,1],[b,-c]]` | `A^T*W'*A = W` entrywise (`e11 = n`, `e12 = 0`, `e22 = f`) | expand the three entries; b8 `the_weights_satisfy_the_matrix_identity` | CHECKED |
| O3-19 | `m_i,m_j,m_k > 0`; `a,b,c` as in O3-18 | `a^2+b^2+c^2 <= 2` | expand and use mass positivity; b8 `the_frobenius_square_is_at_most_two` | CHECKED |
| O3-20 | `s > 0`; `s >= 1`; `s^2+1 <= 3*s` | `s <= 3` | if `s > 3` then `s^2-3*s+1 = s*(s-3)+1 > 0`, contradicting `s^2+1 <= 3*s`; b8 `the_euclidean_factor_is_below_two` | CHECKED |
| O3-21 | `phi > 1` | `phi^2 > phi` | multiply `phi > 1` by `phi > 0`; b8 `one_application_is_one_factor_and_two_would_compound` | CHECKED |
| O3-22 | `e > 0`; `c > 0`; `m*c >= e` | `e - m*c <= 0` | subtract `m*c`; b8 `an_additive_per_change_loss_uses_up_any_margin` | CHECKED |
| O3-23 | `r >= 0`; `s >= 0`; `r^2 < s^2` | `r < s` | `s^2-r^2 = (s-r)*(s+r) > 0` and `s+r > 0`; b8 `squares_order_gives_gap_order` | CHECKED |
| O3-24 | `rL >= 0`; `ro >= 0`; `rL^2 < ro^2` | `rL < ro` | O3-23; b8 `the_launch_pair_certified_strictly_nearest_has_no_tie_involving_it` | CHECKED |
| O3-25 | `Lp <= r2`; `r2 <= Uo` | `Lp <= Uo` | order transitivity; b8 `a_tie_is_never_certified` | CHECKED |
| O3-26 | `rL >= 0`; `ro >= 0`; `rL^2 >= LL`; `Uo < LL`; `ro^2 <= Uo` | `ro < rL` | `ro^2 <= Uo < LL <= rL^2`, so `ro^2 < rL^2`; O3-23; b8 routing theorem | CHECKED |
| O3-27 | `a = (-8,0)`; `b = (8,0)`; `c = (0,15)` | `abs(a-b)^2 = 256`; `abs(a-c)^2 = 289`; `abs(b-c)^2 = 289`; `256 < 289` | exact rational arithmetic (substitution and order); b8 `the_rational_start_launches_the_pair_ab_strictly_nearest` | CHECKED |
| O3-28 | `E = 4/25 + 1/7500 - 1/16 - 2*(1/17)` | `E < 0` | exact rational arithmetic; b8 `the_rational_start_has_negative_energy` | CHECKED |
| O3-29 | `r > 0`; `R > 0`; `3*r^2 >= 4*R^2` | `R^2 + r^2/4 <= r^2` | rearrange `4*R^2 <= 3*r^2`; b8 `the_isosceles_tie_is_below_the_third_gap_iff_three_r2_ge_four_R2` | CHECKED |
| O3-30 | `r >= 19`; `R = 15` | `3*r^2 >= 4*R^2`; `r^2-(R^2+r^2/4) > 0` | substitute `r >= 19`: `3*r^2 >= 1083 > 900 = 4*R^2`; `(3/4)*r^2-R^2 >= 1083/4-225 > 0`; b8 `at_the_re_entry_the_two_smallest_gaps_are_equal_and_below_the_third` | CHECKED |
| O3-31 | `c > 0`; `psi > 0` | `c*psi > 0` | product of positives; b8 `a_regular_zero_is_positive_on_the_incoming_side` | CHECKED |
| O3-32 | `psi != 0` (respectively `psi > 0`) | `psi^2 > 0` (respectively `psi^3 > 0`) | squares of nonzero and cubes of positives; b8 `a_tangent_minimum_is_positive_off_the_reference_phase`, `a_degenerate_odd_zero_is_positive_on_one_side` | CHECKED |
| O3-33 | `psi` real | `-psi^2 <= 0` | square is nonnegative; b8 `a_wrong_side_tangent_maximum_has_no_positive_value_at_all` | CHECKED |
| O3-34 | `psi != 0` | `-psi^2 < 0` | square of nonzero is positive; b8 `a_wrong_side_tangent_maximum_is_strictly_negative_off_the_reference_phase` | CHECKED |

## 5. Dropped pieces, and why each is ineligible

Each row is one excluded piece of O's claim. The tag names the exclusion. A piece may carry
more than one.

| id | dropped piece | reason it is ineligible |
| --- | --- | --- |
| D01 | `O => Q` third alternative: under negative energy, no hit, no positive-speed departure, `B or P or O` | classification read from `general_theorem.chem.py`; unproved read-only join and cited program source, not an elementary implication |
| D02 | O1: existence of an exact rational `x0` with `Osc(x0)` (Q-O; residuals r1, r44, r11) | OPEN dynamical existence; rests on note 143's matched-limit construction and the real flow — cited source, read join, external analysis |
| D03 | O1: the proposed infinite itinerary or first-return rule `Rl` with (N1)-(N5), `F = G|_N` (Q-Omega) | OPEN; needs the QE oracle a6, the enclosure a7 and the ODE substrate Q1-Q4 — read joins and external analysis |
| D04 | O1(b): every chosen excursion returns safely, all gaps at least `d` for all time | OPEN; the horseshoe joins J-loop, J-N, J-dur, J-cov, J-hyp of `b4-o-oscillatory-real-shift` are read, not proved |
| D05 | O1(a): entry `x0 in N` by a finite sign test in a radical tower (J-entry) | unproved read-only join from a2/a3; the radical-tower sign oracle is not part of this leaf |
| D06 | `P^2+R^2 = 3*W^2` has no nonzero integer solution ("3 is not a sum of two rational squares") | cited number-theory source (Fermat, a prime 3 mod 4); chemlean has no integer/divisibility type, so the existing program leaves it as `sorry` |
| D07 | a nonzero whole number has square at least 1 (integrality of `a*q-b*p`) | needs an integer/well-ordering certificate chemlean cannot state; existing program `sorry` |
| D08 | the Gauss map lowers the denominator, so a rational continued fraction has a finite itinerary | needs integer division/denominator descent and Lagrange's theorem; cited source and existing program `sorry` |
| D09 | transfer of the linear continued-fraction/expanding-model answer to the three-body return map | external analysis; the leaf itself says the coding is only a continuous semiconjugacy and the two models are unrelated |
| D10 | O1(c) and O2(c): the actual orbit's return times tend to infinity, using the visit duration `D >= (pi/2)*M^(3/2)-2*C0` (o2 item 2) | requires A06 (FTC part 2), A15 (trig/angle), the Beta integral `int_0^1 sqrt(x/(1-x)) dx = pi/2`, and wave-integral composition — all excluded; the constants are a hand join |
| D11 | the visit hypotheses `M >= S`, `j <= H2`, `S > 2*H2` (note 41 section 1), as antecedents of O2-04 | unproved read-only join from note 41; only the implication O2-04 is eligible, not these premises |
| D12 | J1 / J-bind: the binding is the flipped outer Kepler energy at the turn, with note 39's scaling | read join and cited source (note 39, o6 `sorry`); O2-02 is only the algebra once the formula is given |
| D13 | J-work: `dE_out/dt = V.W`, hence `E2 = E1+W` between consecutive peaks | read join from note 37; the identity O2-14 is only the algebraic rearrangement |
| D14 | r18-core: uniform strict contraction `beta(Fy) <= beta(y)/mu` with rational `mu > 4/3` on an invariant set | OPEN dynamics; the a5 leaf proves it is not a consequence of note 143's hypotheses and neither proves nor refutes it |
| D15 | note 143 hypotheses: infinite matched-edge sequence, per-leg strict clearance, section-7 sign test or nonzero derivative | cited source and read join; OPEN in its own leaves |
| D16 | matched-limit orbit existence: one real orbit following the prescribed binding intervals and returning to `R = S` | read join J-orbit and external diagonal fixed-point analysis |
| D17 | J-flow: the flow exists and composes on the safe level | unproved read-only join (t1 join 3) |
| D18 | note 182 arithmetic-approximation restrictions at crossings | cited source and OPEN; supplies no finite certificate here |
| D19 | the o2 Beta-function estimate and its constants `c1 = pi/4`, `C0 = (pi*sqrt2/2)*S^(3/2)` | external analysis, A06/A15 and wave-integral composition; the `pi` and `sqrt2` bounds are cited, not checked in O |
| D20 | O2: the actual peak sequence exists and diverges along the real orbit (the conclusion of O2) | depends on D14, D15, D16 and D10; no elementary step produces the orbit or the peaks |
| D21 | O2: the exact-rational divergent peak sequence is realized by a rational start (r22/r44) | OPEN rational admission; same gap as D02 |
| D22 | the note-107 level table, 12 of 195 gated levels and 26 level-body pairs | quoted table from note 107; a cited source, not re-derived in the ledger |
| D23 | the change-map derivation (the formula `q' = Y+(m_j/kappa)q`, `Y' = ...`) | read join `s2-jacobi-change-map`; only the algebraic identities O3-17 to O3-19 are eligible given the map |
| D24 | nearest-pair continuity: a pair change needs a tie | read join J-tie; standard continuity, no program |
| D25 | the three-way routing and the next-launch pair identity from `r2-g4-ledger-L4` | read join and cited leaf; only the routing arithmetic O3-23 to O3-26 is eligible |
| D26 | HN2 and the statewise certificate existence (b6 Theorem E'), including the phase-saturated floor and `Q` meeting the collision set | OPEN and external analysis; the correction in b8 removes this premise rather than proving it |
| D27 | r36 occurrence: whether the real symmetric passage is a wrong-side tangent maximum (the `F*` sign question on the `E*` orbit) | OPEN, the single named `sorry` in b8; needs the `E*` orbit existence |
| D28 | `E*` orbit existence (r23) and the `F*` sign question (r24) | OPEN; no elementary certificate in the leaf |
| D29 | the saturated label-free floor and the `Q intersect Sigma_c` collision-set analysis | external analysis and OPEN; no finite O3 certificate |
| D30 | external literature: Alekseev, GMPS, Sitnikov, Moser, McGehee, Chazy, BFM, parabolic invariant manifolds | quoted only, not read; nothing in O rests on them, and they are external analysis |
| D31 | any float run or numerical peak/return experiment | numerical evidence is excluded; the leaves use none, and exact rational surrogates are separated above |

## 6. Corrections and mechanical notes

* The b8 theorem `the_euclidean_factor_is_below_two` proves only `s <= 3` from
  `s > 0`, `s >= 1`, `s^2+1 <= 3*s`. The docstring's sharper `sigma_1 <= sqrt 3 < 2` is not
  what the program checks. O3-20 records the checked `s <= 3`; the `< 2` bound is not used by
  any eligible row.
* O2-19 is the arithmetic of the rational surrogates. The antecedent duration bound
  `2*c1*W-2*C0 <= D` is exactly D10 and is dropped; O2-19 does not show the duration bound.
* O3-16 is the only logical assembly row kept eligible. It is pure order trichotomy from the
  checked halves O3-04 and O3-13; the leaf calls the last step `J-contra`, and no existing
  program theorem states the assembled implication. It is marked ROUTE, not CHECKED.
* The exact start in O3-27 and its negative energy O3-28 are finite rational checks at one
  exhibited point. They establish no orbit and no infinite itinerary; they are inputs to the
  transition bookkeeping only.

## 7. What this ledger does not claim

* It does not close O, O1, O2, O3, Q or D. `strict_closed = false`.
* The eligible rows are arithmetic and small algebra. They do not supply the rational start,
  the infinite itinerary, the safety of the excursions, the binding contraction, the visit
  duration, the matched-limit orbit, the gate level table, or the r36 occurrence.
* Dropped pieces D01 to D31 are exactly the parts that would need A06, A15, wave-integral
  composition, a cited source, an unproved read-only join, external analysis or numerical
  evidence. None is replaced by a hypothesis of the same name: an antecedent that is dropped
  is named in the row and again here.
* No new chemlean rule is proposed, and no checker is made laxer.
