# m1-extract-p: mechanical micro-ledger for node P under Q

Read-only extraction. This file writes no proof program and edits no existing file. It states
the elementary obligations that remain under node **P** of [`LEAF_B.md`](../../LEAF_B.md),
one proof step each, and it names every piece that is **not** eligible and why. It claims no
strict closure. All statements are over the reals or rationals; no float run and no numerical
evidence is used.

Sources read: [`LEAF_B.md`](../../LEAF_B.md) (P, P1, P2, P3 and their rows); the three direct
children in `m1-micro-inventory.md` section P: `b4-p-parabolic-a5-section-admissibility-and-
critical-shot`, `b4-p-parabolic-b2-computable-separation-equivalence`,
`b4-p-parabolic-a7-limit-binary-exists-corrected-rate` and their programs; and note 16 only as
the hand input the leaves cite. No other leaf file was opened for this ledger.

## The exact remaining claim of P

Under the Q regime (negative total energy, NOHIT with floor `d`, no positive-speed escape), the
third alternative is a **final zero-speed escape**: one body leaves with `R -> infinity` and
`R' -> 0`, and the remaining pair stays a bounded, non-colliding binary (Chazy parabolic-elliptic
final motion). Node P decides this alternative by three sub-claims:

- **P1** locate the last outward leg on an explicit section and certify a critical shot there;
- **P2** certify equality at the escape threshold `v = v*` (not a bracket around it);
- **P3** certify the floor on the whole future of the remaining binary.

The eligible rows below are the scalar, order, substitution and quotient cores of those three
sub-claims. Rows are conditional; a row never assumes its own conclusion. Where a physical
antecedent is a limit, an integral, an averaging, a cited hand proof or a read-only geometric
join, the antecedent itself is in **DROPPED**, not smuggled into a hypothesis.

## P1. Locate the last outward leg (section admissibility, r11 to r14)

Constants: `Bp = G m_k (m_i+m_j)`, `W = -n eps0/2 > 0`, `a = 2A/W`, `w0 = W/(2n)`. Route strings
name the existing check in `b4-p-parabolic-a5-...chem.py`; `given`/`show` are chemlean's
hypothesis and exact-order forms.

| id | exact hypotheses | exact conclusion | one proof step | chemlean route |
|---|---|---|---|---|
| P1-01 | `B>0`, `W>0`, `a>=0`, `R>=S`, `r<=a`, `a+2B/W<=S` | `B/(R-r) <= W/2` | `R-r >= S-a >= 2B/W`, so `B/(R-r) <= B/(2B/W)=W/2` | `the_far_potential_drops_below_half_the_floor`: `given(...)` then `show(...)` |
| P1-02 | `E<=-W`, `K_out>=0`, `U_far>=-W/2`, `W>0` | `E-K_out-U_far <= -W/2` | add `E<=-W`, `-K_out<=0`, `-U_far<=W/2` | `the_pair_energy_stays_below_the_margin`: linear order |
| P1-03 | `n>0`, `n*eps <= -W/2` | `eps <= -W/(2n)` | divide by the positive `n` | `the_inner_energy_stays_below_the_margin_over_n` |
| P1-04 | `n>0`, `-n*eps0/2 = W`, `2*n*w0 = W` | `w0 = -eps0/4` | `w0 = (-n eps0/2)/(2n) = -eps0/4` | `the_band_margin_is_a_quarter_of_the_crossing_energy` |
| P1-05 | `W>0`, `A>0`, `r>0` | `2*A*r - W*r^2 <= A^2/W` | `A^2/W-(2Ar-Wr^2) = W(r-A/W)^2 >= 0` | `the_energy_closure_forces_the_pair_inside_a` |
| P1-06 | `A>0`, `W>0` | `2*A*(2A/W) - W*(2A/W)^2 = 0` | substitute `a=2A/W`: `4A^2/W-4A^2/W=0` | `the_crossing_radius_equality_is_impossible` |
| P1-07 | none | `7/8 <= 15/17` | cross-multiply: `119 <= 120` | `the_two_pull_constants_are_below_their_integer_bounds` |
| P1-08 | none | `16/9 <= 2` | cross-multiply: `16 <= 18` | same theorem, second conjunct |
| P1-09 | `c>=15/16`, `0<mean<=17/16` | `c/mean >= 15/17` | `c/mean >= (15/16)/(17/16) = 15/17` | `the_pull_lower_bound_follows_from_the_cosine_identity` |
| P1-10 | `H>=0`, `a>=0`, `S>0`, `rt>0`, `rt^2=S`, `rt>=4096H`, `S>=1024a` | `4H/rt + a/S <= 1/512` | `4H/rt<=1/1024`, `a/S<=1/1024`, sum `=1/512` | `the_direction_condition_is_met_above_the_two_size_thresholds` |
| P1-11 | `drift=H*I`, `I<=4/rt`, `H>=0`, `rt>0` | `drift <= 4H/rt` | multiply `drift=H*I<=H*4/rt` | `the_direction_drift_is_bounded_by_the_radial_integral` |
| P1-12 | `0<=aa<=1/4`, `x>=1` (`aa=a/S`) | `2/(x-aa)^3 <= 128/(27x^3)` | `x-aa >= (3/4)x`, so `2/(x-aa)^3 <= 2/((3/4)^3x^3)` | `the_instantaneous_torque_bound_in_scaled_units` |
| P1-13 | `0<=Q<=3σ/56`, `σ>0` | `(256/81)*Q <= σ/2` | `(256/81)(3/56)=768/4536 <= 1/2` | `the_never_turning_spin_loss_stays_below_half_the_floor` |
| P1-14 | `n>0`, `σ=n*sqrt(κd)/4`, `κd>=0` | `4σ^2/n^2 = κd/4` | `σ^2=n^2κd/16`, then multiply | `the_low_spin_centrifugal_term_is_a_quarter_of_the_kepler_term` |
| P1-15 | `n!=0`, `σ^2=n^2κd/16`, `0<d<=r` | `4σ^2/(n^2 r^3) <= κ/(4r^2)` | `4σ^2/n^2=κd/4`; `d/r^3 <= 1/r^2` | same theorem, order step |
| P1-16 | `κ>0`, `0<r<=a` | `κ/(4r^2)-κ/r^2+κ/(4a^2) <= -κ/(2a^2)` | `1/r^2 >= 1/a^2`, so lhs `<= -3κ/(4a^2)+κ/(4a^2)` | `the_low_spin_radial_acceleration_is_at_most_minus_half_kappa_over_a_squared` |
| P1-17 | `V>0` | `5V/2 > 2V` | `5/2 > 2` | `a_negative_radial_acceleration_over_T_caps_the_speed_drop` (arithmetic step only) |

## P2. Certify equality at the escape threshold (computable-separation arithmetic)

`Delta = v - v*`, `e` an error bound, `A` an approximation with `|Delta-A|<=e`, `phi` a
separation value. These are the exact-arithmetic cores of Steps A to C and of Theorem O; the
computability/recursion theory that frames them is DROPPED.

| id | exact hypotheses | exact conclusion | one proof step | chemlean route |
|---|---|---|---|---|
| P2-01 | `p<v*<q`, `q-p<=e/2`, `e>0` | `|v*-(p+q)/2| <= e` | `|v*-(p+q)/2| <= (q-p)/2 <= e` | `the_midpoint_of_a_half_width_bracket_has_the_wanted_error` |
| P2-02 | `p<q` | `p < (p+q)/2 < q` | average of two distinct reals | `the_bracket_midpoint_is_strictly_inside` |
| P2-03 | `phi>0`, `|Delta-A|<=phi/3`, `Delta=0` | `|A|<=phi/3 < phi/2` | `|A|<=|Delta|+phi/3=phi/3` | `a_zero_delta_gives_a_small_approximation` |
| P2-04 | `phi>0`, `|Delta-A|<=phi/3`, `Delta>=phi` | `A>=2phi/3 > phi/2` | `A>=Delta-|Delta-A|>=2phi/3` | `the_threshold_half_phi_separates_zero_from_phi_when_error_is_a_third` |
| P2-05 | `phi>0`, `|Delta-A|<=phi/3`, `Delta<=-phi` | `A<=-2phi/3 < -phi/2` | `A<=Delta+|Delta-A|<=-2phi/3` | `the_threshold_half_phi_separates_zero_from_minus_phi_when_error_is_a_third` |
| P2-06 | `e>=0`, `|Delta-A|<=e`, `A>e` | `phi:=A-e>0` and `Delta>=phi` | `Delta>=A-e=phi>0` | `the_separation_value_taken_from_a_search_is_positive_and_below_delta` |
| P2-07 | `e>=0`, `|Delta-A|<=e`, `A<-e` | `phi:=-A-e>0` and `-Delta>=phi` | `-Delta>=-A-e=phi>0` | `the_separation_value_from_a_negative_search_is_positive_and_below_minus_delta` |
| P2-08 | `e>=0`, `Delta-A<=e`, `A-Delta<=e`, `A>e` | `Delta != 0` | `Delta>=A-e>0` | `a_positive_approximation_beyond_its_error_proves_delta_nonzero` |
| P2-09 | `e>=0`, `Delta-A<=e`, `A-Delta<=e`, `A<-e` | `Delta != 0` | `Delta<=A+e<0` | `a_negative_approximation_beyond_its_error_proves_delta_nonzero` |
| P2-10 | `u>0`, `u<r`, `0<f<=1/2` | `u*f < r` | `u*f <= u/2 < u < r` | `the_diagonal_beats_the_separation_value` (Theorem O arithmetic only) |
| P2-11 | `e>0`, `L>0` | `e/L>0` and `L*(e/L)=e` | divide and cancel | `the_lipschitz_modulus_maps_the_error_e_to_the_error_e` |
| P2-12 | `L>0`, `|v1-v2|<=L|d1-d2|`, `|d1-d2|<=e/L` | `|v1-v2| <= e` | multiply the two bounds | `a_lipschitz_bound_and_a_close_pair_give_a_close_value` |
| P2-13 | `m>=1` integer | `1/2 <= 1/2+2^-(m+1) <= 3/4` | `2^-(m+1) <= 1/4` | `the_model_value_stays_inside_the_band` (arithmetic only) |

## P3. Certify future clearance of the remaining binary (tail of the limit binary)

Hypotheses follow the a7 leaf: `m=m1+m2`, `K=m+m3`, `M_in=m1m2/m`, `M_out=m m3/K`, `nu<=1/4`,
`a_max=m1m2/|E|`, `H=(|L|+2M_in sqrt(m a_max))/M_out`, `eps<0`, `E<0`. The exact rates are DROPPED;
the following are their exact algebraic cores and the limit-element substitutions.

| id | exact hypotheses | exact conclusion | one proof step | chemlean route |
|---|---|---|---|---|
| P3-01 | none | `2*(4/3)^3 = 128/27 <= 19/4` | `16/27*... ` reduce: `2*64/27=128/27`, `128/27<=19/4` | `the_constant_arithmetic_of_the_bounds` |
| P3-02 | none | `(3*256)/(4*81) = 64/27 <= 12/5` | rational arithmetic | same theorem |
| P3-03 | `R>0`, `E>0`, `R*E >= (8/3)*m3*m` | `(4/3)*m3*m/R <= E/2` | multiply by `3R`: `4 m3 m <= (3/2) R E` | `energy_step_keeps_the_binary_bound` |
| P3-04 | `m>0`, `m1,m2>0`, `m=m1+m2`, `eps<0`, `eps*m1*m2 = -E*m`, `E>0`, `a=m/(2*(-eps))` | `a = m1*m2/(2E)` | `-eps=E*m/(m1m2)`, substitute into `a` | `the_limit_semi_major_axis_is_fixed_by_the_total_energy` |
| P3-05 | `a=m/(2*|eps|)`, `|eps|>=|E|/(2M_in)`, `M_in=m1*m2/m` | `a <= m1*m2/|E|` | `a<=m/(2|E|/(2M_in))=m*M_in/|E|=m1m2/|E|` | P3 Section 3.2 (substitution; no integral) |
| P3-06 | `0<e<1`, `r<=a*(1+e)` | `r <= 2a` | `1+e<2` | Section 3.2 (orbit bound with ellipticity as hypothesis) |
| P3-07 | `|s|^2<=2*m*r`, `r<=2*a_max`, `m,a_max>=0` | `|s| <= 2*sqrt(m*a_max)` | `|s|^2 <= 4*m*a_max`, take square root | Section 3.2 (square-root monotonicity) |
| P3-08 | `M_out>0`, `M_out*|h|<=|L|+M_in*|s|`, `|s|<=2*sqrt(m*a_max)` | `|h| <= (|L|+2*M_in*sqrt(m*a_max))/M_out` | substitute and divide | Section 3.2 |
| P3-09 | `K>0`, `R>0`, `R*K >= 8*H^2` | `H^2/R^3 <= K/(8R^2)` | multiply both sides by `R^3` | `the_radial_error_terms_are_below_a_quarter_of_the_kepler_term` |
| P3-10 | `K>0`, `a_max>=0`, `R>0`, `R^2>=256*a_max^2` | `256*K*a_max^2/(27R^4) <= K/(8R^2)` | `a_max^2/R^2<=1/256` and `1/27<=1/8` | same theorem |
| P3-11 | none | `1/8 + 1/27 <= 1/4` | `35/216 <= 54/216` | Section 3.3 (gives `|R''+K/R^2|<=K/(4R^2)`) |
| P3-12 | none | `2*(256/27)/3 = 512/81` | rational arithmetic | `the_theta_of_the_radial_law_is_of_order_R_to_minus_two` |
| P3-13 | `K>0`, `w>0`, `w^2=2K`, `A0=(3/2)w` | `A0^2 = 9K/2` | `A0^2=(9/4)w^2=(9/4)(2K)` | `the_time_law_constant_is_nine_halves_K` |
| P3-14 | `K>0`, `w>0`, `w^2=2K` | `3*(2/(3w)) = 2/w` | cancel the `3` | `the_sharp_rate_constants` |
| P3-15 | `A=u x s/m - q/r`, `s=q x u`, `eps=|u|^2/2 - m/r`, `m>0` | `|A|^2 = 1 + 2*eps*|s|^2/m^2` | expand in components; the cross terms cancel | `eccentricity_identity_e2_equals_one_plus_two_eps_s2_over_m2` (symbolic identity) |
| P3-16 | `m>0`, `p>=x`, `w>=y`, `x,y>=0` | `1-2*p*w/m^2 <= 1-2*x*y/m^2` | `2*p*w >= 2*x*y` | `the_spin_bound_makes_the_limit_eccentricity_less_than_one` |
| P3-17 | `a>0`, `d>0`, `m1m2>0`, `E>0`, `a=m1m2/(2E)`, `a*(1-e)=d` | `e = 1 - 2*d*E/m1m2` | `e=1-d/a=1-2dE/(m1m2)` | `equality_fixes_the_limit_eccentricity` |
| P3-18 | `|s_inf|^2=m*a_inf*(1-e^2)`, `rho_inf=|s_inf|^2/(m(1+e))`, `|s_inf|>=σ/2`, `e<=1`, `m>0` | `rho_inf >= σ^2/(8m)` | `|s_inf|^2/(m(1+e)) >= (σ^2/4)/(2m)` | Section 3.8 |
| P3-19 | `|N|=1`, `h.N=0` | `|h x N| = |h|` | Lagrange identity `|h x N|^2=|h|^2|N|^2-(h.N)^2` | `a_perpendicular_pair_has_cross_norm_equal_to_its_norm` (symbolic identity) |
| P3-20 | `eps*d^2 + m*d - |s_inf|^2/2 = 0` | `|s_inf|^2 = 2*(eps*d^2 + m*d)` | multiply by `2`, move terms | `the_phase_condition_is_one_real_equation_in_the_limit_elements` |

## Coverage

- P1 cases: the far-potential half floor (P1-01), the energy band and its margin (P1-02 to
  P1-04), the closure forcing `r<a` (P1-05, P1-06), the radial-bound pull constants (P1-07 to
  P1-09), the direction threshold (P1-10, P1-11), the never-turning spin loss (P1-12, P1-13), and
  the r14 spin floor (P1-14 to P1-17). Every scalar core of r11 to r14 that the a5 leaf proves
  without a limit or an integral is present.
- P2 cases: the bracket estimate (P2-01, P2-02), both threshold branches and the zero branch
  (P2-03 to P2-05), the separation value in both signs (P2-06, P2-07), the two nonzero witnesses
  (P2-08, P2-09), the Theorem O diagonal arithmetic (P2-10), the Lipschitz modulus (P2-11, P2-12)
  and the model band (P2-13).
- P3 cases: the tide and quadrupole constants (P3-01, P3-02), the bootstrap (P3-03 to P3-08), the
  radial-law error terms (P3-09 to P3-12), the time-law and rate coefficients (P3-13, P3-14), the
  Runge-Lenz identity (P3-15), the limit-eccentricity bound (P3-16), the limit-element
  substitutions (P3-04, P3-17), the periapse floor (P3-18), the perpendicular cross norm (P3-19)
  and the turning-point rearrangement (P3-20).

The uncovered parts of P's claim are exactly the DROPPED pieces. They are not hidden obligations;
each is named with its reason.

## DROPPED (ineligible, with reason)

**D-INT definite integrals / FTC / antiderivatives (A06).** `int_1^inf (128/27)x^-3 sqrt(x)dx =
256/81`; `int_t^inf R^-3 dt = (2/(3 sqrt K))R^-3/2`; `int_t^inf R^-2 dt`; `int_t^inf |s'|`,
`|A'|`; `theta = -2 int_R^inf R''`; `R'^2/2 = -int_R^inf R''`; the speed-drop `int_0^T r''`; the
Jacobian/Fubini and change-of-variable steps of the P3 tail. Reason: each needs chemlean's absent
definite-integral / FTC2 term former (K7-A05, K7-A06), so no `change` or `show` argument reaches
it. Only the closed-form *arithmetic* of these integrals survives, as P1-13, P3-12.

**D-A15 symbolic trigonometry / pi.** The polar angle of `Y`, the unit-vector parametrization
`(cos θ, sin θ)`, `(cos)'=-sin`, `(sin)'=cos`, angle addition, and any `pi` comparison. Reason:
chemlean's `sin,cos,pi` are inexact error balls and `turn` is exact only at rational shares
(K7-A15). Node P does not otherwise need a symbolic angle: the direction drift is an integral
(D-INT) and a norm comparison (D-GEO).

**D-WAVE wave-integral composition / phase averaging.** Lemma J6 (the oscillating remainder
`|int_t^inf \tilde F|<=C R^-3`), the exact Kepler mean torque `<q x 3(q.N)N-part> =
3(T N) x N`, its integral giving the `R^-3/2` rate, and the beyond-all-orders / Borel-sum
remark. Reason: wave-integral composition and a zero-mean phase average over an osculating
ellipse; no such term former or composition rule exists.

**D-SRC cited hand sources.** Note 15 (HS spin-loss rate `(28/3)Q sqrt(1-S/T)`; the pull-range
geometry J1 and the Jensen step) and note 16 (HT transport `D<=z/1000`; HU uniform tidal
estimate; H16 graph and single speed; H16(f) Lipschitz constant). Note 132 (the invalid-route
distance `R^-C`). Reason: hand proofs under review, cited, not read here; they are not
self-contained antecedents. (The pure arithmetic `x^6<x^3` behind the note-132 route is
elementary, but it belongs to a refuted route, not to P's claim.)

**D-JOIN unproved read-only joins.** Picard-Lindelof existence/uniqueness/continuous dependence;
connectedness of the speed interval and the `T union F != I` middle-shot argument (r13); the mean
value theorem on force segments; the derivative identities `A'=(U x s+u x s')/m`, `N'=(h x N)/R^2`,
`R''=-K/R^2+|h|^2/R^3+Z.N`, and `d/dt(R'^2-4/R)=2R'(R''+2/R^2)`; the declaration that the
declared rates are Newton's physical rates; the Jacobi energy split as a symbolic identity (the
program only samples it); the orbital facts `r<=a(1+e)` and `e<1`. Reason: read-only joins no
program checks, or identities only sampled.

**D-GEO geometric / norm joins.** `|Y - xi_a| >= R - r` (vector triangle inequality); the law of
cosines and the Jensen convexity step `mean(t^-2)>=1/mean(t^2)`; `||Dg||=2/|x|^3` and
`||D^2g||<=6/|x|^4` (J1, J2). Reason: read-only hand joins; only their scalar consequences
(P1-01, P1-09) are eligible.

**D-EXT external analysis / limits.** `R'->0`, `R->infinity`, existence and Cauchy convergence of
`eps_inf,s_inf,A_inf`; `o(1)` sharpness of the exact rates; the Archimedean step `(forall n,
|y_n|<=2^-n) => y=0`; real-analyticity and continuity of `v*`; compactness and the extreme-value
theorem; monotone rational-power thresholds. Reason: one-variable analysis and limits outside
chemlean's exact algebra, and outside the eligible antecedent class.

**D-COMP computability / recursion theory.** Theorem L1 (`Z_sec` decidable iff a computable
separation exists), Lemma A (existence of the dovetailing bracket), Lemma P (Post's dovetail),
Theorem O (existence, undecidability, no separation), the `Pi^0_1` / `Sigma^0_2` levels, and the
S1/S2/S3 interfaces. Reason: Turing-machine and recursion theory (Post, Kleene, Turing), plus
unproved hand interfaces. Only their arithmetic cores survive (P2-01 to P2-13).

**D-NUM numerical / finite evidence.** The finite-model checks over a 9-point domain, the
rational-state samples of the Runge-Lenz, Jacobi and perpendicular identities, and any float run.
Reason: numerical evidence, not a proof step. The symbolic identities themselves are retained as
P3-15 and P3-19.

**D-OPEN open existence statement.** "There is a rational start in `Z_sec`" or "`Z_sec` is empty";
`Z_sec` empty-or-infinite; the phase condition `H_phase`. Reason: these are the open questions of
P2/P3, not obligations that split into elementary steps.

## What this does and does not do

This file isolates 50 eligible elementary obligations. It does not prove P, does not close P1, P2
or P3, and does not claim strict closure. The genuine analytic, computable, cited and
join-dependent content of P is in DROPPED, unweakened and unproved. No existing file was edited
and no chemlean program was written or run for this extraction.
