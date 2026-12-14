# m1-extract-h4: mechanical micro-ledger for child H4 under parent H

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child `H4`
of parent `H` in [`LEAF_B.md`](../LEAF_B.md). It is read-only: this file is new, no existing leaf,
program or ledger is edited, and no proof program is written. It extracts only elementary
obligations that current chemlean could check as exact algebra, order, substitution or
quotient/remainder steps. Nothing here closes `H4`, `H41` to `H44`, `H`, `M1` or `D`, and no row
is a self-declared strict closure.

## The exact remaining claim of child H4

`LEAF_B.md` row `H4` (read): **"Prevent drift across the neighborhood for unbounded time."**
Its four children are `H41` (construct an invariant surface for the exact map), `H42` (verify the
area and intersection conditions), `H43` (obtain a separating invariant circle on the surface) and
`H44` (compare a finite crossing to one orbit on that surface). From the nine directly linked
leaves and note 184 sections 3 to 5, the claim is this.

> Fix unequal inner masses, a fixed small `d > 0`, and `24 d <= rho K`. On the band
> `2d <= t <= 5d` (H41 uses `d <= t <= 6d`), for `p <= p0(d)`:
> **(H41)** the exact extended return map has a `C^5` invariant graph
> `M = {z = h(lambda, t)}` with `abs(h - z_*)_{C^5} <= C p^J` for every fixed `J`, and the exact
> return differs from the angle-free normal form by `O_d(p^N)` in `C^8` for every fixed `N`;
> **(H42)** `omega` restricted to `M` equals `2 pi p^2 (1 + O(p^m)) dt ^ dlambda` for every `m`,
> is nowhere zero with one sign, the return is exact on loops of the band, and every essential
> Jordan curve in `abs(r) <= 1` on `M` meets its image;
> **(H43)** there is an invariant essential circle `C` in `abs(R) <= 1`, and the extended base map
> is a homeomorphism of the cylinder that preserves each end, hence each side of `C`;
> **(H44)** a finite traverse with `t_0 >= 4.9 d` and `t_n <= 2.1 d` (or the reverse) cannot exist,
> because the real orbit shadows one graph orbit to within `O(p^4)` and that orbit cannot cross `C`.
>
> **H4:** no safe orbit in the band crosses from one end of the neighborhood to the other, so the
> outer binding cannot drift across it for unbounded time.

The four subcases are the child split used below. The load-bearing content of H4 is this
four-part assembly; the eligible rows are its scalar, order and exponent core. Every analytic,
dynamical, sourced or numerical piece is named in DROPPED.

## Read basis

- [`H-README.md`](H-README.md): the H4 leaf table, the strict-closure rule, the open-leaf ranking.
- [`r2-g2-p0-ledger-h41-h43.md`](r2-g2-p0-ledger-h41-h43.md): the directly linked dependency
  ledger for the H41 to H43 blockers (`p0(d) = c d^(1/4)`, S-cart, CL-fixed, TWIST-ERR, K-unif,
  P-free, the J4 dimension count).
- The nine H4 leaves: [`h41-section-chart-uniform`](h41-section-chart-uniform.md),
  [`h41-averaged-closeness-c8`](h41-averaged-closeness-c8.md),
  [`h41-graph-transform-gap`](h41-graph-transform-gap.md),
  [`h42-exact-reduced-return`](h42-exact-reduced-return.md),
  [`h42-area-density-and-crossing`](h42-area-density-and-crossing.md),
  [`h43-herman-normal-form`](h43-herman-normal-form.md),
  [`h43-herman-hypotheses-and-separation`](h43-herman-hypotheses-and-separation.md),
  [`h44-tube-entry-growth`](h44-tube-entry-growth.md),
  [`h44-shadow-and-crossing`](h44-shadow-and-crossing.md).
- Their programs, read only to see which scalar steps a program already checks. No note and no
  outside paper was read. Sources not read are marked in DROPPED.

## Eligibility rule used

A piece is eligible only if it is one self-contained implication whose antecedents are explicit
scalar or geometric hypotheses and whose single step is finite algebra, order, substitution, or
quotient/remainder. It must not need `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral
composition, a cited mathematical source, an unproved read-only join, external analysis or
numerical evidence. An explicit hypothesis is never the desired conclusion; a join's *conclusion*
may appear only as an antecedent of a one-step implication, and the join itself is listed in
DROPPED. No conclusion is weakened and no bound is widened.

Conventions. `p` is small and positive, `d > 0`, `rho, K, kappa > 0` are mass constants,
`a = kappa p^5`, `b = c p^9`, `g = a - b`. `Lsq = abs(L)^2`, `rK = rho K`. A row marked
**CHECKED** has its exact statement already in the named leaf program; **EXPRESSIBLE** means the
same constructs (`show`, `exact`, `change`, `repeats`) can state it but no program for that row
was written in this pass.

## Group A. H41 chart and arc: scalar geometry and order (h41-section-chart-uniform)

| ID | Exact hypotheses | Exact conclusion | The one step | Route |
|---|---|---|---|---|
| H4-01 | `rho>0, H>0, Lsq>=1, A=Lsq-1` | `-(A/(2 rho H^2)) - rho/2 <= -rho/2` and this quantity is `< 0` | `A >= 0`, so the first term is `<= 0`; add `-rho/2` | CHECKED `dC_dH_is_negative_and_at_least_half_rho` |
| H4-02 | `rho>0, A>=0, S>=0, S^2=C^2+A, H=(S-C)/rho` | `rho H^2 + 2 C H = A/rho` and `H >= 0` | substitute `H` and `A = S^2-C^2`, expand | CHECKED `H_is_the_inverse_of_C_in_closed_form` |
| H4-03 | `S>0, A>=0, S^2=C^2+A` | `-S <= C <= S` and `C^2 <= S^2` | `A >= 0` gives `C^2 <= S^2`; take roots with signs | CHECKED `the_slope_of_H_in_C_is_between_minus_two_over_rho_and_zero` |
| H4-04 | `kk=1, mm=1, km=c` (`k.m=c`) | `(k-cm).m=0`, `(m-ck).k=0`, `abs(k-cm)^2=1-c^2` | expand the three dot products with the scalar identities | CHECKED `the_frame_vectors_are_orthonormal_to_k` |
| H4-05 | `cf^2+sf^2=1` | `(ka cf+et sf)^2 + (ka sf-et cf)^2 = ka^2+et^2` | expand and collect; the cross terms cancel | CHECKED `the_lagrange_identity_for_the_eccentric_longitude` |
| H4-06 | `cf^2+sf^2=1, ka^2+et^2<=e^2, 0<=e<1, w=ka cf+et sf` | `1-w >= 1-e` | `w^2 <= ka^2+et^2 <= e^2` gives `w <= e` (the branch `w>e` contradicts it) | CHECKED `kepler_derivative_is_at_least_one_minus_e` |
| H4-07 | `d>0, rK>0, 2d<=t<=6d, 24d<=rK` | with `e2 = 1-2t/rK`: `e2 >= 1/2`, `1-e2 >= 4d/rK`, `e2 <= 1` | substitute `t<=6d`, `t>=2d`, `24d<=rK` | CHECKED `the_band_keeps_the_outer_eccentricity_inside_zero_one` |
| H4-08 | `p>0, K>0, H>0, K=H^2 p^2, Q p^2=1` | `Q^4 K p^6 = H^2` | substitute `Q=p^-2`, `K=H^2p^2`; collect exponents | CHECKED `the_return_time_in_physical_units_is_two_pi_omega_zero` |
| H4-09 | `d>0, t>0, t<=6d, K>0, rho>0, O>0, O^2 8 t^3=K^2 rho^3` | `t^3<=216 d^3` and `O^2 1728 d^3 >= K^2 rho^3` | cube `t<=6d`; multiply the identity by `216` | CHECKED `the_physical_return_time_is_not_bounded_uniformly_in_d` |
| H4-10 | `d>0, t>0, t<=6d, O>0` | `(3/2) O/t >= O/(4d)` | `t <= 6d` gives `1/t >= 1/(6d)`; multiply by `3O/2 > 0` | CHECKED `the_t_derivative_grows_one_power_of_one_over_d_faster` |
| H4-11 | `P>0, X>0, 0<=w0<1, X(1-w0)<=P, P<=X(1+w0)` | `P/(1+w0) <= X <= P/(1-w0)` | divide the two inequalities by the positive factors `1+w0`, `1-w0` | CHECKED `the_chi_clock_return_is_two_pi_up_to_the_frame_rate` |
| H4-12 | `x^2+y^2=1, xd=-w y+y P, yd=w x-x P` | `x yd - y xd = w-P` | expand; `x^2+y^2=1` cancels the `P` term's remainder | CHECKED `the_section_angle_obeys_the_exact_rate_law` |
| H4-13 | `n>=0, a^2<=n` | `n-6a^2+9a^2 = n+3a^2` and `n+3a^2 <= 4n` | collect; `3a^2 <= 3n` | CHECKED `the_tidal_gradient_has_operator_norm_at_most_two` |
| H4-14 | `r>=0, R>=2r, u=R-r` | `u>=R/2`, `u^3>=R^3/8`, `u^4>=R^4/16` | `R-r >= R/2 >= 0`; raise to powers | CHECKED `the_separation_cubed_is_at_least_an_eighth` |
| H4-15 | `K1,M1,c1,cc,il>=0, c1<=K1+M1, cc<=1/2, il<=2, il>0` | `(K1+c1+cc M1) il + cc c1 il^2 <= 6(K1+M1)` | substitute `c1<=K1+M1`, `cc<=1/2`, `il<=2`; collect | CHECKED `the_frame_rate_is_at_most_six_times_the_direction_rates` |
| H4-16 | `K>0,kap>0,kap^2 K=1,p>0,0<=A<=1,iH>0,iR>0,iR<=K(1+A)iH^2,iH<=2p kap` | `iR <= 8p^2` and `iR iH <= 16 p^3 kap` | `K(1+A)<=2K`, `iH^2<=4p^2 kap^2`, `kap^2 K=1`; multiply | CHECKED `the_inverse_lengths_are_of_order_p` |
| H4-17 | `K>0,sK>0,sK^2=K,p>0,V>=0,iR>0,V^2<=2K iR,iR<=8p^2` | `V <= 4 sK p` | `V^2<=16Kp^2`; take the nonnegative root | CHECKED `the_outer_speed_is_of_order_p` |
| H4-18 | `iR,iH,iS,sd,hd,r,ga,Kn,p,kap>0`, `iS<=2`, `r<=3/2`, `p<=1`, `Om iR^2<=6(sd iS+hd iH)iH`, `sd<=16 ga r^2 iR^3`, `hd<=16 Kn r^2 iR^3`, `iH<=2p kap`, `iR iH<=16p^3 kap` | `Om <= 6912(ga+Kn kap) kap p^3` | chain: substitute `sd,hd`, divide `iR^2`, use `iS<=2`, `r^2<=9/4`, `iH<=2p kap`, `iR iH<=16p^3 kap`, then `p<=1` | CHECKED `the_frame_angle_rate_is_of_order_p_cubed_uniformly_in_d` |
| H4-19 | `K,sK,kap,p,V,iR,iH,ga,r,X1,P,D>0`, `sK^2=K`, `kap sK=1`, `r<=3/2`, `V<=4sK p`, `iR<=8p^2`, `iH<=2p kap`, `X1<=2P`, `D<=X1(V iH)192 ga (r^2)(iR^2)` | `D <= 442368 P ga p^6` | chain the six product bounds and collect the constant | CHECKED `the_outer_binding_moves_by_order_p_six_in_one_revolution` |
| H4-20 | `rho>0,p>0,d>0,Cb>0,-rho B0>=d p^2, rho(B-B0)<=Cb p^6, 2Cb p^4<=d` | `-rho B >= d p^2/2` and `B<0` | `rho(B-B0)<=d/2`; add to `-rho B0>=d p^2` | CHECKED `the_outer_orbit_stays_closed_over_the_arc` |
| H4-21 | `M>0,P>0,X1>0,X1<=2P,w>=0,w<=16p^3 kap,kap>0,p>0,Dx<=M X1 w` | `Dx <= 32 P M kap p^3` | substitute `X1<=2P`, `w<=16p^3 kap`; collect | CHECKED `a_rate_of_order_R_to_minus_three_moves_by_order_p_cubed` |

## Group B. H41 C^8 comparison: exponent arithmetic (h41-averaged-closeness-c8)

| ID | Exact hypotheses | Exact conclusion | The one step | Route |
|---|---|---|---|---|
| H4-22 | `p>0` | `p^12/p^3 = p^9` | exponent subtraction | CHECKED `scaling_turns_p_minus_3_into_p_9` |
| H4-23 | `p>0, p<=1` | `p^24/p^3=p^21`, `p^21<=p^9`, `p^36/p^3=p^33`, `p^33<=p^9` | subtract exponents; `p<=1` reverses the order for positive exponents | CHECKED `higher_derivatives_in_the_scaled_variables_are_no_larger` |
| H4-24 | `p>0` | `p^-24 p^-3=p^-27`, `3*8=24`, `3*(8+1)=27` | exponent addition; integer arithmetic | CHECKED `lambda_row_loses_one_more_power_than_the_slow_rows` |
| H4-25 | `p>0, p<=1` | `p^37/p^6/p^27=p^4`, `p^41/p^6/p^27=p^8`, `p^45/p^6/p^27=p^12`, `p^(4+27)p^-24=p^7<=1` | subtract exponents; `p<=1` | CHECKED `choice_of_order_for_the_c8_statement` |
| H4-26 | `p>0` | `p^59/p^6/p^24/p^12=p^17`, `p^69/p^6/p^24/p^12=p^27`, `10+7>10+6`, `20+7>20+6` | exponent subtraction; integer order | CHECKED `h41_interface_budget` |
| H4-27 | `p>0, p<=1` | `p^59/p^6/p^27=p^26` and `p^26<=p^9` | exponent subtraction; `p<=1` | CHECKED `exact_lambda_derivatives_stay_below_p9` |

## Group C. H41 graph transform: contraction arithmetic (h41-graph-transform-gap)

| ID | Exact hypotheses | Exact conclusion | The one step | Route |
|---|---|---|---|---|
| H4-28 | `p>0,C>0,k>0,Cp^4<=k/2` | `C p^9 <= k p^5/2` | multiply by `p^5 > 0` | CHECKED `shear_term_is_half_the_contraction_margin` |
| H4-29 | `p>0,q>0,k>0,C>0,Cp<=k/2,a<=1-kp^5/2,w<=C q p^6` | `a q + w <= q` | `w <= (k/2) q p^5`; add `a q <= q - (k/2)q p^5` | CHECKED `ball_maps_into_itself` |
| H4-30 | `p>0,k>0,x>=0,a<=1-kp^5/2,x<=a x+e` | `(k p^5/2) x <= e` | subtract `a x`; use `1-a >= k p^5/2` | CHECKED `fixed_point_is_small` |
| H4-31 | `p>0,p<1,k>0,C>0,d>=0,a0<=1-kp^5,b<=3Cp^9,3Cp^4<=k/2,dn<=(a0+b)d` | `dn <= (1-kp^5/2)d` | `a0+b <= 1-kp^5+3Cp^9 <= 1-kp^5/2` | CHECKED `one_step_difference_contracts` |
| H4-32 | `0<=e<=1/100` | `(1+e)^6 <= 1+7e` | binomial expansion; `15e^2+...+e^6 <= e(15/100+...)<= e` | CHECKED `leading_factor_of_a_sixth_derivative` |
| H4-33 | `p>0, u>0` | `p^5 (u p^-60) = u p^-55` | exponent addition (`N-5` times `p^-60` is `p^(N-65)` when `u=p^(N-10)`) | CHECKED `distance_exponent_after_rescaling` |

## Group D. H42 exact reduced return: component algebra (h42-exact-reduced-return)

| ID | Exact hypotheses | Exact conclusion | The one step | Route |
|---|---|---|---|---|
| H4-34 | `q1,q2,u1,u2,Y1,Y2,V1,V2,rho` reals | `u1(-q2)+u2 q1+rho(V1(-Y2)+V2 Y1) = (q1u2-q2u1)+rho(Y1V2-Y2V1)` | expand both sides | CHECKED `rotation_generator_pairs_to_angular_momentum` |
| H4-35 | `m1,m2,m3>0`, `mu1=m1m2/(m1+m2)`, `mu2=m3(m1+m2)/(m1+m2+m3)`, `nu=m1m2/(m1+m2)^2`, `gamma=m3/(m1+m2)`, `K=1+gamma` | `mu2/mu1 = gamma/(K nu)` | substitute and cancel `m1+m2`, `m1m2` | CHECKED `outer_weight_is_the_mass_ratio_of_the_jacobi_momenta` |
| H4-36 | `c^2+s^2=1`, `Ru=(c u1-s u2, s u1+c u2)`, `Rw=(c w1-s w2, s w1+c w2)` | `(Ru).(Rw)=u1w1+u2w2` | expand; `c^2+s^2=1` | CHECKED `a_fixed_rotation_keeps_the_primitive` |
| H4-37 | `c^2+s^2=1`, `q'=(-s q1-c q2, c q1-s q2)`, `u'=(c u1-s u2, s u1+c u2)` | `u'.q' = u2 q1-u1 q2` | expand and collect | CHECKED `rotating_a_point_keeps_the_primitive` |
| H4-38 | `rho>0`, `X=(Hu,-Hq,HV/rho,-HY/rho)`, `omega(X,w)=(Xu wq-Xq wu)+rho(XV wY-XY wV)` | `omega(X,w) = -(Hq wq+Hu wu+HY wY+HV wV)` | substitute the components; collect | CHECKED `hamiltonian_field_is_null_on_the_energy_level` |
| H4-39 | `a_s=beta` | `(A+a_x+beta tau_v)-A = a_x+a_s tau_v` | substitute `beta=a_s` | CHECKED `variable_time_chain_rule_leaves_an_exact_term` |
| H4-40 | `J=l` | `P+J(-lift_v) = P-l lift_v` | substitute `J=l` | CHECKED `rotation_back_subtracts_spin_times_the_lifted_angle` |
| H4-41 | `s,h in R^3`, `L=s+rho h` | `abs(s x L)^2 = rho^2(abs(s)^2 abs(h)^2-(s.h)^2)` | expand in components; the `s x s` terms vanish | CHECKED `spin_leaves_the_axis_only_with_the_outer_orbit` |

## Group E. H42 density and crossing: scalar algebra (h42-area-density-and-crossing)

| ID | Exact hypotheses | Exact conclusion | The one step | Route |
|---|---|---|---|---|
| H4-42 | `p2>0, c>0` | `p2 c - 0*0 = c p2` | arithmetic | CHECKED `inner_pairing_of_d_t_and_d_lambda` |
| H4-43 | `W` antisymmetric on `(e_t,e_l,z1,z2)` with `W(e_t,e_l)=A`, `W(e_t,z_i)=C_i`, `W(e_l,z_i)=-B_i`, `W(z1,z2)=D`; `E_t=e_t+a1z1+a2z2`, `E_l=e_l+b1z1+b2z2` | `W(E_t,E_l)=A+b1C1+b2C2+a1B1+a2B2+(a1b2-a2b1)D` | expand by bilinearity and antisymmetry | CHECKED `graph_pairing_expands_by_bilinearity` |
| H4-44 | `main>0, err<=main/10, -err<=main/10` | `main+err>0` and `main+err<=11 main/10` | add the two-sided error bound to `main` | CHECKED `a_small_error_keeps_the_density_positive` |
| H4-45 | `0<s<=1/100, 0<=K<=10` | `K s^2 <= s/10` | `K s <= 10/100 = 1/10`; multiply by `s>0` | CHECKED `an_error_of_order_p_to_the_four_is_a_small_fraction_of_p_squared` |
| H4-46 | `m>=0,n>=0,m<=1/2,0<=e<=1/4,n<=e(m+n)` | `3n<=m` and `m+n<1` | `4n<=m+n` gives `3n<=m`; then `m+n<=1/2+n` and `n<=m/3` | CHECKED `a_near_shear_does_not_identify_two_points_when_the_difference_is_small` |
| H4-47 | `m>=0,n>=0,0<=e<=1/4,n=m,n<=e(m+n)` | `n<=0` | `n <= (1/4)(2n) = n/2` | CHECKED `when_the_first_coordinates_agree_the_second_agree_too` |

## Group F. H43 normal form: twist, strip and bookkeeping (h43-herman-normal-form)

| ID | Exact hypotheses | Exact conclusion | The one step | Route |
|---|---|---|---|---|
| H4-48 | `lam,r,n,g` reals | `(lam+(r+n+g))-n = lam+g+r` | expand | CHECKED `the_twist_coefficient_is_one_by_construction` |
| H4-49 | `w1,w2,n,g` reals | `(w2-n-g)-(w1-n-g) = w2-w1` | expand | CHECKED `the_growth_of_r_is_exactly_the_change_of_omega` |
| H4-50 | `A,B,C` reals | `A-C = (A-B)+(B-C)` | expand | CHECKED `the_increment_splits_into_a_time_part_and_a_longitude_part` |
| H4-51 | `a,b1,b2` reals | `(a+b1)-(a+b2) = b1-b2` | expand | CHECKED `the_longitude_part_does_not_see_the_averaged_rate` |
| H4-52 | `p>0, mu>0, Wt>=mu` | `1/(Wt/p^3)=p^3/Wt` and `p^3/Wt<=p^3/mu` | invert; `Wt>=mu>0` | CHECKED `the_inverse_in_r_gains_p_cubed_per_derivative` |
| H4-53 | `p>0,mu>0,d>0,p^3<=mu d/8` | `4p^3/mu<=d/2`, `(7/2)d-d/2=3d`, `(7/2)d+d/2=4d` | multiply the first by `mu>0`; arithmetic | CHECKED `the_window_of_the_strip_fits_in_the_band` |
| H4-54 | `p>0,mu>0,abs(rstar)<=11/10, rend>=rstar+(mu/p^3)(4p^3/mu)` | `(mu/p^3)(4p^3/mu)=4`, `rend>=29/10`, `rend>2` | cancel `mu,p^3`; add `11/10+4` | CHECKED `the_strip_edges_are_reached_inside_the_window` |
| H4-55 | `p>0,p<=1` | `p^9/p^3=p^6` and `p^6<=p` | exponent subtraction; `p<=1` | CHECKED `the_error_budget_closes_with_o_p_nine_in_t` |
| H4-56 | `p>0,p<=1` | `p^18/p^15=p^3` and `p^3<=1` | exponent subtraction; `p<=1` | CHECKED `even_four_derivatives_at_p_cubed_each_need_only_a_fixed_power` |
| H4-57 | `q>=1, 0<u<1, v>0, v<=u+3, u v q^2>=1` | `v<4` and `q^2 u>=1/4` | `u<1` gives `v<4`; then `q^2u >= 1/v > 1/4` | CHECKED `golden_ratio_is_badly_approximable_core_step` |
| H4-58 | `w>0, abs(a1-w)<=w/4, abs(bt)<=w/4` | `a1+bt>=w/2` and `a1+bt<=3w/2` | add the two one-sided bounds | CHECKED `r_derivative_in_t_has_the_size_of_the_period_gradient` |

## Group G. H43 Herman hypotheses and separation: scalar margins (h43-herman-hypotheses-and-separation)

| ID | Exact hypotheses | Exact conclusion | The one step | Route |
|---|---|---|---|---|
| H4-59 | (i) `q>=1,u>0,u>=1/4`; (ii) `q>=1,u>0,u<1/4,v>0,v<=u+3,uvq^2>=1` | (i) `q^2u>=1/4`; (ii) `v<4` and `q^2u>=1/4` | (i) multiply by `q^2>=1`; (ii) `u<1/4<1` gives `v<4`, then `q^2u>=1/v` | CHECKED `golden_constant_of_type_is_at_least_one_quarter` |
| H4-60 | none (exact rationals) | `14(1/4)^2 = 7/8` | exact rational arithmetic | CHECKED `the_closeness_threshold_for_gamma_one_quarter` |
| H4-61 | none (exact rationals) | `1/(1/4)=4` and `4>=0.123` | exact rational arithmetic | CHECKED `the_regime_delta_over_gamma_is_allowed` |
| H4-62 | `s>0,s^2>=210`; `G>0,G<=1/2` | `s>14`; `(0.097*14)G/(6s)<=0.0162 G` and `0.0162 G<1` | `14^2=196<210`; bound `1/s<1/14`; `0.0162/2<1` | CHECKED `the_graph_lies_inside_the_strip` |
| H4-63 | `-1<=r<=1, -1<=f<=1` | `-2<=r+f<=2` | add the two two-sided bounds | CHECKED `the_image_of_the_strip_stays_in_the_chart` |
| H4-64 | `abs(r)<=3/2, abs(f)<=1/2` | `abs(r+f)<=2` | triangle inequality with the two margins | CHECKED `a_curve_in_three_halves_with_small_phi_has_its_image_in_the_chart` |
| H4-65 | `D>0,e>0,e1>0,e+e1<D` | `D-e-e1>0` | subtract `e+e1` from `D` | CHECKED `a_small_neighbourhood_keeps_the_curves_apart` |
| H4-66 | `B>=0, -B<=b<=B` | `T>c` implies `T+b>c-B`; `T<c` implies `T+b<c+B` | add the one-sided bounds for `b` | CHECKED `a_bounded_displacement_does_not_move_the_ends` |
| H4-67 | `m>0,A>0,I>=m A` | `I>0` | a positive lower bound of a nonnegative quantity | CHECKED `a_positive_density_gives_a_positive_area_so_stokes_gives_a_contradiction` |

## Group H. H44 tube entry: one-step row growth (h44-tube-entry-growth)

| ID | Exact hypotheses | Exact conclusion | The one step | Route |
|---|---|---|---|---|
| H4-68 | `a>0,a<=1,m>0,d>=1+a,v=m,delta>=0,4delta<=a m,e>=0,4e<=a m+4delta` | `d v-e >= (1+a/2)m` | `d m >= (1+a)m`; `e <= a m/4+delta <= a m/2` | CHECKED `forward_step_for_an_unstable_row` |
| H4-69 | `a>0,a<=1,m>0,mp>0,delta>=0,4delta<=a m,m<=(1-a)mp+a mp/4+delta` | `mp >= (1+a/2)m` | `m(1-a/4) <= (1-3a/4)mp`; cross-multiply | CHECKED `backward_step_for_a_stable_row` |
| H4-70 | `a>0,pM>0,m>pM,4delta<=a pM` | `4delta<=a m` | `pM<m`; multiply by `a>0` | CHECKED `the_constant_delta_cannot_hide_a_shrink` |
| H4-71 | `c>1,x>0,y>0,x>=c y` | `x>y` and `c x>y` | `c>1` gives `x>=cy>y`; `cx>x` | CHECKED `the_two_steps_are_not_both_possible` |
| H4-72 | `a>0,et,ec,en>=0,24et<=a,24ec<=a,24en<=a` | `2et+2ec+2en<=a/4` | add the three bounds and multiply by `2` | CHECKED `the_row_error_budget_adds_up` |
| H4-73 | `a>0,bus>0,bsu>=0,w a=24bus,576 bus bsu<=a^2` | `24bus=w a` and `w bsu a<=a^2/24` | substitute `w a`; use the product bound | CHECKED `the_weight_balances_the_two_coupling_blocks` |
| H4-74 | `0<x<=1` | `x-x^2/2 >= x/2` | `x^2<=x`, so `x^2/2<=x/2` | CHECKED `the_elementary_step_behind_the_exit_count` |

## Group I. H44 shadow and crossing: linear rows and geometric error (h44-shadow-and-crossing)

| ID | Exact hypotheses | Exact conclusion | The one step | Route |
|---|---|---|---|---|
| H4-75 | `a>b,b>=0,a<1,u>=s>=0,u2>=(1+a)u-bu,s2<=(1-a)s+bu` | `u2>=(1+a-b)u` and `s2<=u2` | `s2<=(1-a+b)u`; `b<a` gives `1-a+b<=1+a-b` | CHECKED `unstable_dominance_persists_one_step` |
| H4-76 | `a>b,b>=0,a<1,s>=u>=0,s2<=(1-a)s+bs,s2>=0,c=a-b` | `s2<=(1-c)s` and `(1+c)s2<=s` | collect `1-a+b=1-c`; `(1+c)(1-c)<=1` | CHECKED `stable_dominance_persists_backward_and_decays` |
| H4-77 | `u>=s,s>=0,u<=0` | `s<=0` | chain `0<=s<=u<=0` | CHECKED `a_vanishing_vector_stays_vanishing_in_both_types` |
| H4-78 | `a>bb,bb>=0,beta>=0,d>=0,E>0,R>0,RE(1+a)=1,d2<=(1+bb)d+beta R` | `d2 E <= ((1+bb)/(1+a))(d E(1+a))+beta/(1+a)` | multiply by `E`, use `RE=1/(1+a)` | CHECKED `error_recurrence_normalised_by_the_envelope` |
| H4-79 | `q>=0,q<1,b>=0` | the recurrence `e_after<=q e+b`, `e_0=0`, keeps `(1-q)e<=b` | induction (`repeats`); `e<=q e+b` gives `(1-q)e<=b` | CHECKED `the_normalised_error_stays_below_the_geometric_bound` |
| H4-80 | `a>bb,bb>=0,beta>=0,nu>=0,Q>0,Q(1+a)=1,(1-(1+bb)Q)nu<=beta Q` | `(a-bb)nu<=beta` | multiply by `(1+a)` and simplify `(1+a)-(1+bb)=a-bb` | CHECKED `the_end_error_is_beta_over_the_gap` |
| H4-81 | `p>0,k>0,c>=0,C>=0,nu>=0,g>=k p^5/2,g nu<=c p^9 C` | `k p^5 nu<=2c p^9 C` and `k nu<=2c p^4 C` | `k p^5 nu <= 2g nu <= 2c p^9 C`; divide by `p^5` | CHECKED `error_size_in_powers_of_p` |
| H4-82 | `p>0,sigma>0,D>0,rate>=sigma,dr p^3>=rate D,p^3<sigma D/4` | `dr>4` | `dr >= rate D/p^3 >= sigma D/p^3 > 4` | CHECKED `the_strip_and_the_ends_are_far_apart_in_r` |
| H4-83 | `p>0,p<1,e>=0,e<=p^4,D1>=1,p^3<1/4` | `D1-e>=1/2` and `p^4<p^3` | `e<=p^4<p^3<1/2`; `D1>=1` | CHECKED `a_t_error_of_p4_does_not_change_the_side` |

## Coverage of every case of H4

| Case of H4 | Eligible rows | Status of the case |
|---|---|---|
| H41 invariant surface: chart algebra, arc scalar bounds, comparison exponents, graph-transform arithmetic | H4-01 to H4-33 | eligible conditional on S4a, S6c, the normal form, the invariant-graph existence and the comparison calculus, all DROPPED (D-H4-02, D-H4-03, D-H4-06, D-H4-07, D-H4-08) |
| H42 area and intersection conditions: exact-return component algebra, density and crossing algebra | H4-34 to H4-47 | eligible conditional on J1 to J7, Cartan/lift/homotopy, the exactness join J3 and the topology, all DROPPED (D-H4-09 to D-H4-11) |
| H43 separating invariant circle: normal-form scalar, golden-ratio and threshold margins | H4-48 to H4-67 | eligible conditional on Herman's theorem, N1 to N4, A, E, and the cylinder topology, all DROPPED (D-H4-12 to D-H4-16) |
| H44 finite-crossing comparison: tube-entry row growth, shadow decay and crossing margins | H4-68 to H4-83 | eligible conditional on the interface S1 to S5, C1, C2, R, the mean-value form of the `w` map, the lift and the circle separation, all DROPPED (D-H4-17 to D-H4-20) |
| H4 assembly: the conjunction of H41 to H44 forbids a traverse | none | DROPPED in full (D-H4-01) |

No case of `H4` is omitted: each of H41 to H44 has an eligible scalar part and a DROPPED
dynamical part, and the assembly itself is DROPPED.

## DROPPED (ineligible), with the exact reason

- **D-H4-01. The H4 assembly.** "H41 + H42 + H43 + H44 forbid a finite traverse." It composes the
  four child conclusions and the cylinder topology. Ineligible: unproved read-only joins and
  external analysis. No eligible row states it.
- **D-H4-02. H41 S4a and S6c.** The normal form's remainder is `C_n d^-B_n p^n` in `C^9` on the
  whole arc, with a near-identity chart, and its constants are the same over the `(E,L)` family.
  Named sorries read from notes 183/185. Ineligible: read-only join and cited source.
- **D-H4-03. H41 part (A), the chart.** The slice quotient, dimension count, the `C` to `H`
  inverse, Poincare-element smoothness and `C^9` closeness to the physical chart. Uses the
  implicit function theorem, contractions, and the note 95/183 definitions. Ineligible: external
  analysis and read joins. Only the algebra H4-01 to H4-04 is eligible.
- **D-H4-04. H41 part (B), the return over the arc.** Newton's equations in Jacobi form, the
  mean-value bounds for `P`, `dPsi/dY`, the drift integrals, and the continuity/bootstrap
  argument. Ineligible: `A06` (the integral bounds), the mean-value inequality and external
  analysis. Only H4-13 to H4-21 are eligible.
- **D-H4-05. H41 part (C), the physical return time.** The area-law formula
  `T = (Q^2/H) 2 pi (1-e^2)^(-3/2)` and `p^3 T -> 2 pi Omega_0`. Uses the definite angular
  integral and the Kepler mean. Ineligible: `A06` and `A15`. Only the cleared identity H4-08 and
  the order rows H4-09, H4-10 are eligible.
- **D-H4-06. H41 part (D), the differentiated comparison lemma.** Flow differentiation,
  Faa di Bruno, Gronwall, the return-time root and the implicit function theorem. Ineligible:
  external analysis. Only the exponent arithmetic H4-22 to H4-27 is eligible.
- **D-H4-07. H41 averaged closeness, the proof.** Variation of constants (a Duhamel integral),
  Lemma A's Gronwall induction, and the `C^8` difference integral. Joins R1 to R5 are read.
  Ineligible: `A06`, external analysis and read joins. Only H4-22 to H4-27 are eligible.
- **D-H4-08. H41 graph transform, the proof.** Lemmas A and B (composition factor, inverse),
  Banach/contraction, Arzela-Ascoli and the `C^5` limit, invariance of the graph, and the
  original-coordinate rescaling. Joins J1 to J7 are read. Ineligible: external analysis, cited
  topology and read joins. Only H4-28 to H4-33 are eligible.
- **D-H4-09. H42 exact reduced return, the proof.** Cartan's formula, the continuous lift of a
  circle path, homotopy invariance of de Rham periods, the symplectic averaging change of note
  183, and joins J1, J2, J4 to J7. Ineligible: `A06`, cited textbook facts and read joins. Only
  the component algebra H4-34 to H4-41 is eligible.
- **D-H4-10. H42 area density, the chart and the graph.** The Darboux split, the implicit-function
  graph J4 (including the two unnamed `L`-direction constraints), the `p^-c` bounds on
  `omega_w`, J5 (the graph) and J7 (order-independence). Ineligible: read joins and external
  analysis. Only H4-42 to H4-45 are eligible.
- **D-H4-11. H42 crossing, the topology.** J3 (exactness and the winding of the re-rotation
  angle), J6 (the shear form), Jordan-Schoenflies, general position, the annulus, Stokes, and
  smooth approximation of a Jordan curve. Ineligible: cited topology and an unproved join. Only
  H4-46, H4-47 are eligible.
- **D-H4-12. H43 normal form R1 to R3.** Exact return versus model `O(p^N)` in `C^8`,
  `p^3 omega -> Omega_0` in `C^8`, and the graph within `O(p^J)` in `C^5`. Read from notes 184 and
  185. Ineligible: cited source and read join. Only H4-48 to H4-58 are eligible.
- **D-H4-13. H43 inverse-function and composition bounds.** The `C^5` bound for the inverse of
  `t -> W(lambda,t)` and the Faa di Bruno `C^k` composition bound. Ineligible: external analysis
  (cited textbook).
- **D-H4-14. Herman's theorem itself.** The statement from Lazzarini-Marco-Sauzin section 3.6, and
  Herman (Asterisque 103-104). The proof is not read. Ineligible: cited mathematical source. No
  row uses it, not even as an antecedent.
- **D-H4-15. H43 application: N1 to N4, A and E.** `phi` small in `C^4` and `C^0`, the chart
  covering `abs(r)<=2`, the circle's location, the sign of the density, and exactness of the
  return. Ineligible: read joins. Only the scalar margins H4-59 to H4-67 are eligible.
- **D-H4-16. H43 separation on the extended cylinder.** `f_h` a homeomorphism (Banach), the
  Jordan separation of the cylinder by `C`, the end components and `f(U_+) = U_+`. Ineligible:
  cited topology and a read join. H4-66 gives only the displacement inequality.
- **D-H4-17. H44 tube entry: A1 to A5 and J1 to J3.** The H3 neighbourhood, the form and gaps of
  note 184, and the `ln(1+x) >= x/2` and mean-value joins. Ineligible: read joins and external
  analysis. Only H4-68 to H4-74 are eligible.
- **D-H4-18. H44 the derivation of A4 and the weight condition.** The B1 to B4 error estimates
  (coupling, nonlinear, constant, basis change) and the product condition on the two coupling
  blocks. Ineligible: read joins and external analysis. H4-72 and H4-73 give only the scalar
  budgets once the bounds are assumed.
- **D-H4-19. H44 shadow: S1 to S5, the mean-value form and the lift.** The exact return form,
  the mean-value form of the `w` map, `f_h`'s lift and Lipschitz constants, and the `p^M` tube.
  Ineligible: `A06`, external analysis and read joins. Only H4-75 to H4-81 are eligible.
- **D-H4-20. H44 crossing: C1, C2, R and the separation by the circle.** The invariant circle of
  h43, the traverse hypothesis, the monotone twist coordinate, and the Jordan separation of the
  cylinder by an invariant essential circle. Ineligible: read joins and cited topology. Only
  H4-82, H4-83 are eligible.
- **D-H4-21. `A06` (FTC2).** Any definite integral or its evaluation: the area-law angular mean,
  the integral of `R^-3 dt`, the Duhamel/variation-of-constants integral, the action `W`, the
  Poincare-Cartan loop integral, and any energy or spin drift obtained by integration. Excluded by
  the round rule; no eligible row uses one.
- **D-H4-22. `A15` (symbolic trigonometry).** The mean of `(1+e cos psi)^(-2)`, exact trig
  derivatives and quadrature, and the Kepler second moments. Excluded by the round rule. The
  Lagrange identity H4-05 is algebraic, not `A15`.
- **D-H4-23. Wave-integral composition.** The normal-form coefficients and averaging remainder of
  note 183, the Fourier remainder in `C^9`, and every "same estimates at any finite order"
  statement. Excluded by the round rule. Only the exponent bookkeeping H4-22 to H4-27 survives.
- **D-H4-24. Cited sources.** Notes 95, 183, 184, 185 (and 52, 89 through them); Hartman;
  Hirsch-Pugh-Shub; Fenichel; Arnold; Marsden-Weinstein; Herman; Lazzarini-Marco-Sauzin;
  Katok-Hasselblatt; Jordan-Schoenflies and Stokes. Not read or not derived here. Ineligible.
- **D-H4-25. Unproved read-only joins.** Every `J`, `R`, `S`, `N`, `A`, `E`, `C`, `A1` to `A6`,
  `N1` to `N4`, `R1` to `R3`, `S1` to `S5`, `C1`, `C2` named in the nine leaves, and the h43
  circle. They appear only as explicit antecedents of an eligible row; the joins themselves are
  dropped.
- **D-H4-26. Numerical evidence.** The float minimum `0.3820` of `q abs(q gamma_0 - a)` over
  `q < 200000` in h43, and any table, grid or finite run. Evidence only; no row uses one.
- **D-H4-27. Statement repairs, not obligations.** H41's "uniform in `d`" physical return time is
  false and corrected; H42's "curves on the section" is corrected to curves on `M`; H43's "each
  `r`-derivative costs `p^-3`" is corrected; H44's "margin of order `p^4`" is corrected. They are
  fixes to the wording, and no row states them.
- **D-H4-28. Any weakening or circular step.** No row weakens a conclusion or widens a bound, and
  no row uses a desired conclusion as a hypothesis. A piece that would, for example using
  `abs(h - z_*) = O(p^J)` to conclude H41, is dropped under D-H4-08 or D-H4-12.

## Boundary

This ledger is a mechanical decomposition, not a proof of `H4`. It proves no dynamical fact: no
invariant surface, no normal form, no area form, no intersection property, no invariant circle, no
shadowing, no traverse exclusion. It closes no node and decides no orbit. Every eligible row is a
single exact implication, conditional on the dropped joins and child conclusions named above.
`--sorries` on `general_theorem.chem.py` is unchanged: the sole parent `sorry` remains
`what_is_left_is_open`. No strict closure is claimed.
