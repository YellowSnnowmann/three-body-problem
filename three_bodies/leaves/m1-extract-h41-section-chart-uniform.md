# m1-extract-h41-section-chart-uniform: mechanical micro-ledger

Read-only extraction for child `h41-section-chart-uniform` under parent **H4**. This file writes no
proof program and edits no existing file. It splits the child's exact remaining claim into
elementary obligations with one proof step each, covers every case of that claim, and names every
piece that is not eligible and why. It claims no strict closure. Nothing here closes `H41`, `H4`,
`H`, `M1` or `D`.

## Read basis

- [`h41-section-chart-uniform.md`](h41-section-chart-uniform.md), the whole child (status:
  **reduced**; rests on the two named sorries S4a and S6c).
- [`h41-section-chart-uniform.totum.py`](h41-section-chart-uniform.totum.py), the whole program. It
  checks algebra only; every scalar row below names its theorem.
- [`r2-g2-p0-ledger-h41-h43.md`](r2-g2-p0-ledger-h41-h43.md), the directly linked dependency
  ledger for the child's blockers. I read the answer table (section 1), the entry (i) derivation
  (`2 C_B p^4 <= d`, exponent `1/4`), and the four-root/smallness conditions. The child's `p0` is
  copied from this ledger as antecedent, not rederived.
- The child's own quotations of notes 95, 183, 184 and 185. I did **not** reopen those notes; the
  child marks what was read and what was quoted, and every note fact used here is in DROPPED.

No outside paper was read. The child uses no float run; every program number is an exact integer
or fraction. Sources not read are marked in DROPPED.

## The exact remaining claim of the child

`LEAF_B.md` row `H41` (read): "Construct an invariant surface for the exact map." The child's
corrected lemma (its section 1) is this. Fix the masses with `alpha != beta`, `d in (0, d0]` with
`24 d <= rho K`, and `|E+1/2| <= d p^2`; constants written `c, C, c_k, C_k` depend only on the
masses and `k`. On the band `d <= t <= 6d`, with `z` in a fixed ball:

- **(A) Chart.** `(lambda, t, z)` is a smooth chart of the reduced section; it and its inverse have
  `C^8` norms at most `C`.
- **(B) Return.** There is `c_B` such that for `0 < p <= c_B min(1, d^(1/4))` every section point in
  the band has a first return; it is a transverse root; its chi-time lies in
  `[2 pi/(1+C p^3), 2 pi/(1-C p^3)]`; over the arc `s, k, m, c`, the inner energy and the inner
  eccentricity vector move by at most `C p^3`, and `rho B` by at most `C p^6`.
- **(C) Physical return time.** `p^3 T = 2 pi Omega_0(t) + Rem` with
  `c_0 d^(-3/2) <= Omega_0 <= C_0 d^(-3/2)`; the crude bound `p^3 T <= C d^-2` holds; the `C^8` size
  of `Rem` is `O_d(p)` (via S4a).
- **(D) Map.** For each `N` there is `n(N)` such that, if S4a holds at order `n`, the exact and
  normal-form return maps differ in `C^8` by at most `C_N d^(-B_N) p^N`.

The original "uniform in `d`" clause is **false** for the physical return time (the child's section
5); the corrected form above replaces it. The eligible rows are the finite algebra, order and
exponent core of (A) to (D). Every analytic, dynamical, sourced or numerical piece is in DROPPED.

## Eligibility rule used

A piece is eligible only if it is one self-contained implication whose antecedents are explicit
scalar or geometric hypotheses and whose single step is finite algebra, order, substitution, or
quotient/remainder. It must not need `A06` (FTC2 / any definite integral), `A15` (symbolic
trigonometry), wave-integral composition, a cited mathematical source, an unproved read-only join,
external analysis, or numerical evidence. A hypothesis is never the desired conclusion; a join's
conclusion appears only as an antecedent of a one-step implication, and the join itself is in
DROPPED. No conclusion is weakened and no bound is widened.

Conventions. `p` is small and positive, `d > 0`, `rho, K, kappa > 0` are mass constants,
`sqrt(K)` is `sK` with `sK^2 = K`, `rK = rho K`. A row marked **CHECKED** has its exact statement
already in the named leaf theorem; **EXPRESSIBLE** means the same constructs (`show`, `exact`,
`using`, `change`) can state it but no program for that row was written in this pass.

## Coverage of every case of the child's claim

| case | exact case | disposition |
|---|---|---|
| A1 | s.2 slice gauge: `f, i, g` orthonormal, `g.k = 0`, `g in inner plane` | H41S-04, H41S-05 |
| A2 | s.2 `C` to `H` inverse, `dC/dH` sign, slope of `H` in `C` | H41S-01, H41S-02, H41S-03 |
| A3 | s.2 `|A|` from `E`; band `e^2 in [1/2,1]`, `1-e^2 >= 4d/(rK)` | H41S-08 |
| A4 | s.2 inner longitude: Lagrange identity, `dlambda/dF >= 1-e` | H41S-06, H41S-07 |
| A5 | s.2 dimension `12-3-1-1-1 = 6`, free rotation, smooth slice and quotient | dropped D-A5 |
| A6 | s.2 chart `C^9`-close to the physical chart | dropped under S4a (D-S4a) |
| A7 | s.2 `c` and `v` differ by `O(p)` in `v` (J1) | dropped D-J1 |
| B1 | s.3 working set (H1): `a, r, s^2, H, l` bounds | H41S-09, H41S-10, H41S-11 |
| B2 | s.3 Newton equations and mean-value force bounds `|P|, |s'|, |h'|, |dPsi/dY|` | dropped D-B2; only algebra H41S-12, H41S-13 |
| B3 | s.3 transversality `dtheta/dchi = 1-Omega`, `|Omega| <= C_Omega p^3` | H41S-14 to H41S-19 |
| B4 | s.3 drift of `s, k, m, c, eps, b` by `C p^3` | integral dropped D-B4; post-integration H41S-23 |
| B5 | s.3 `rho B` drift `C p^6` in one revolution | integral dropped D-B4; post-integration H41S-20, H41S-21 |
| B6 | s.3 continuity/bootstrap `(H1)` persists to `theta = 2 pi` | pointwise margin H41S-26; bootstrap dropped D-B6 |
| B7 | s.3 existence, uniqueness, transversality and analyticity of the return | dropped D-B7 |
| B8 | s.3 chi-time window `[2pi/(1+Cp^3), 2pi/(1-Cp^3)]` | H41S-24 |
| B9 | s.3 outer orbit closed over the arc, `-rho B >= d p^2/2` | H41S-22 |
| B10 | s.3 `p0 = c_B min(1, d^(1/4))`, all other conditions mass-only | H41S-25; mass-only part read (D-B10) |
| B11 | s.3 rates `|eps'|, |b'| <= M/R^3` | dropped D-B11 |
| C1 | s.5 area law `T = (Q^2/H) 2 pi (1-e^2)^(-3/2)` and its limit | dropped D-C1 |
| C2 | s.5 cleared identity `p^3 T -> 2 pi Omega_0` | H41S-27 |
| C3 | s.5 two-sided `c_0 d^(-3/2) <= Omega_0 <= C_0 d^(-3/2)` | H41S-28, H41S-30 |
| C4 | s.5 `k`-th `t`-derivative grows by `d^(-3/2-k)` | one derivative H41S-29; higher derivatives dropped D-C4 |
| C5 | s.5 crude `p^3 T <= C d^-2` | H41S-31 |
| C6 | s.5 `C^8` remainder of `p^3 T` | dropped under S4a (D-S4a) |
| D1 | s.6 normal-form field structure and sizes `p^-3 d^-2` | dropped D-D1 |
| D2 | s.6 S4a remainder, near-identity change, `C^10` bound | dropped D-S4a |
| D3 | s.6 scaling `mu = p^3 d^2`, `||Z~||_{C^k} <= mu^-k ||Z||_{C^k}` | H41S-32, H41S-33 |
| D4 | s.6 differentiated comparison lemma (Gronwall, Faa di Bruno, return root) | dropped D-D4 |
| D5 | s.6 bookkeeping: unscaled `C^8` difference, `n = N + 27` | H41S-34 |
| D6 | s.6 what (D) gives for the normal-form return map | dropped D-D6 |
| D7 | s.6 S6c constants the same over the `(E,L)` family | dropped D-S6c |
| E1 | s.1 the original "uniform in `d`" clause, now false | no row asserts it; refutation D-C1 with H41S-28, H41S-29 |
| E2 | s.1 uniform in `eta` needs `eta <= d` | dropped D-E2 |
| E3 | s.1 "admissible `L`" is one parameter `p = rho sqrt(K)/|L|` | definition/read, D-E3 |

No case of the child is omitted: each clause of (A) to (D) has an eligible scalar part and a
DROPPED analytic part, and the two statement corrections are recorded.

## Eligible obligations

### Group A. Chart algebra (section 2)

| id | exact hypotheses | exact conclusion | one proof step | route |
|---|---|---|---|---|
| H41S-01 | `rho>0, H>0, Lsq>=1, A=Lsq-1` | `A/(2 rho H^2)>=0`, `-A/(2 rho H^2)-rho/2 <= -rho/2`, and this is `<0` | `A>=0` makes the first term `>=0`; add `-rho/2` | CHECKED `dC_dH_is_negative_and_at_least_half_rho` |
| H41S-02 | `rho>0, A>=0, S>=0, S^2=C^2+A, H=(S-C)/rho` | `rho H^2+2 C H = A/rho` and `H>=0` | substitute `H` and `A=S^2-C^2`; expand | CHECKED `H_is_the_inverse_of_C_in_closed_form` |
| H41S-03 | `S>0, A>=0, S^2=C^2+A` | `C^2<=S^2`, `C<=S`, `-S<=C` | `A>=0` gives `C^2<=S^2`; take signed roots | CHECKED `the_slope_of_H_in_C_is_between_minus_two_over_rho_and_zero` |
| H41S-04 | `kk=1, mm=1, km=c` (`k.k=m.m=1, k.m=c`) | `km-c mm=0`, `km-c kk=0`, `kk-2c km+c^2 mm = 1-c^2` | expand the three dot products with the scalar identities | CHECKED `the_frame_vectors_are_orthonormal_to_k` |
| H41S-05 | `c` real, `t=m.(m x k)=0` | `-c t = 0` | substitute the triple product `t=0` | CHECKED `g_lies_in_the_inner_plane` |
| H41S-06 | `cf^2+sf^2=1` | `(ka cf+et sf)^2+(ka sf-et cf)^2 = ka^2+et^2` | expand; the cross terms cancel | CHECKED `the_lagrange_identity_for_the_eccentric_longitude` |
| H41S-07 | `cf^2+sf^2=1, ka^2+et^2<=e^2, e>=0, e<1, w=ka cf+et sf` | `1-w >= 1-e` | `w^2<=ka^2+et^2<=e^2`, so `w<=e`; the branch `w>e` contradicts it | CHECKED `kepler_derivative_is_at_least_one_minus_e` |
| H41S-08 | `d>0, rK>0, t>=2d, t<=6d, 24d<=rK`, `e2=1-2t/rK` | `e2>=1/2`, `1-e2>=4d/rK`, `e2<=1` | substitute `t<=6d`, `t>=2d`, `24d<=rK` | CHECKED `the_band_keeps_the_outer_eccentricity_inside_zero_one` |
| H41S-09 | `4/5<=a<=6/5`, `0<=bb<=1/5`, `rlo=a(1-bb)`, `rhi=a(1+bb)`, `s2=a(1-bb^2)` | `rlo>=1/2`, `rhi<=3/2`, `3/4<=s2<=6/5` | substitute the bounds; `16/25>=1/2`, `36/25<=3/2`, `96/125>=3/4` | EXPRESSIBLE |
| H41S-10 | `rho>0, K>0, sK^2=K, p>0`, `|L|>=rho sK/p`, `|s|<=11/10`, `rho H>=|L|-|s|`, `p<=5 rho sK/11` | `H>=sK/(2p)` | substitute; `rho sK/(2p)>=11/10` by the last hypothesis; divide by `rho>0` | EXPRESSIBLE |
| H41S-11 | `|c|<=1/2`, `l^2=1-c^2`, `l>=0` | `l>=sqrt(3)/2` and `l>=1/2` | `1-c^2>=3/4`; take the root, `sqrt(3)/2>=1/2` | EXPRESSIBLE |

### Group B. Return algebra (section 3)

| id | exact hypotheses | exact conclusion | one proof step | route |
|---|---|---|---|---|
| H41S-12 | `n>=0, a^2<=n` | `n-6a^2+9a^2 = n+3a^2` and `n+3a^2<=4n` | collect; `3a^2<=3n` | CHECKED `the_tidal_gradient_has_operator_norm_at_most_two` |
| H41S-13 | `r>=0, R>=2r, u=R-r` | `u>=R/2`, `u^3>=R^3/8`, `u^4>=R^4/16` | `R-r>=R/2>=0`; raise to the powers | CHECKED `the_separation_cubed_is_at_least_an_eighth` |
| H41S-14 | `K1,M1,c1,cc,il>=0, c1<=K1+M1, cc<=1/2, il>0, il<=2` | `(K1+c1+cc M1) il+cc c1 il^2 <= 6(K1+M1)` | substitute `c1<=K1+M1`, `cc<=1/2`, `il<=2`; collect | CHECKED `the_frame_rate_is_at_most_six_times_the_direction_rates` |
| H41S-15 | `K>0, kap>0, kap^2 K=1, p>0, 0<=A<=1, iH>0, iR>0, iR<=K(1+A)iH^2, iH<=2p kap` | `iR<=8p^2` and `iR iH<=16p^3 kap` | `1+A<=2`, `iH^2<=4p^2 kap^2`, `kap^2 K=1`; multiply | CHECKED `the_inverse_lengths_are_of_order_p` |
| H41S-16 | `xx<=yy, zz>=0, ww<=xx zz` | `ww<=yy zz` | multiply the first by `zz>=0` | CHECKED `raise_a_factor` |
| H41S-17 | `x1>=0, x2>=0, x1<=y1, x2<=y2` | `x1 x2<=y1 y2` | multiply the two nonnegative one-sided bounds | CHECKED `product_of_bounds` |
| H41S-18 | `x^2+y^2=1, xd=-w y+y P, yd=w x-x P` | `x yd-y xd = w-P` | expand; `x^2+y^2=1` cancels the remainder | CHECKED `the_section_angle_obeys_the_exact_rate_law` |
| H41S-19 | `iR,iH,iS,sd,hd,r,ga,Kn,p,kap>0`, `iS<=2`, `r<=3/2`, `p<=1`, `Om iR^2<=6(sd iS+hd iH)iH`, `sd<=16 ga r^2 iR^3`, `hd<=16 Kn r^2 iR^3`, `iH<=2p kap`, `iR iH<=16p^3 kap` | `Om<=6912(ga+Kn kap) kap p^3` | substitute `sd, hd`; use `iS<=2`, `r^2<=9/4`, `iH<=2p kap`, `iR iH<=16p^3 kap`, `p<=1` | CHECKED `the_frame_angle_rate_is_of_order_p_cubed_uniformly_in_d` |
| H41S-20 | `K>0, sK>0, sK^2=K, p>0, V>=0, iR>0, V^2<=2K iR, iR<=8p^2` | `V<=4 sK p` | `V^2<=16K p^2`; take the nonnegative root | CHECKED `the_outer_speed_is_of_order_p` |
| H41S-21 | `K,sK,kap,p,V,iR,iH,ga,r,X1,P,D>0`, `sK^2=K`, `kap sK=1`, `r<=3/2`, `V<=4sK p`, `iR<=8p^2`, `iH<=2p kap`, `X1<=2P`, `D<=X1(V iH)192 ga(r^2)(iR^2)` | `D<=442368 P ga p^6` | chain six product bounds and collect the constant | CHECKED `the_outer_binding_moves_by_order_p_six_in_one_revolution` |
| H41S-22 | `rho>0, p>0, d>0, Cb>0, -rho B0>=d p^2, rho(B-B0)<=Cb p^6, 2Cb p^4<=d` | `-rho B>=d p^2/2` and `B<0` | `rho(B-B0)<=d/2`; add to `-rho B0>=d p^2` | CHECKED `the_outer_orbit_stays_closed_over_the_arc` |
| H41S-23 | `M>0, P>0, X1>0, X1<=2P, w>=0, w<=16p^3 kap, kap>0, p>0, Dx<=M X1 w` | `Dx<=32 P M kap p^3` | substitute `X1<=2P`, `w<=16p^3 kap`; collect | CHECKED `a_rate_of_order_R_to_minus_three_moves_by_order_p_cubed` |
| H41S-24 | `P>0, X>0, w0>=0, w0<1, X(1-w0)<=P, P<=X(1+w0)` | `X<=P/(1-w0)` and `X>=P/(1+w0)` | divide the two inequalities by the positive factors `1-w0`, `1+w0` | CHECKED `the_chi_clock_return_is_two_pi_up_to_the_frame_rate` |
| H41S-25 | `Cb>0, d>0, p>0, c>0, c^4=1/(2Cb), p<=c d^(1/4)` | `2 Cb p^4<=d` | raise `p<=c d^(1/4)` to the fourth power; use `c^4=1/(2Cb)` | EXPRESSIBLE |
| H41S-26 | `a0 in [9/10,11/10]`, `|b0|<=1/10`, `|c0|<=1/4`, `da<=1/10`, `db<=1/10`, `dc<=1/10`, `a=a0+da`, `|b|<=|b0|+db`, `|c|<=|c0|+dc` | `4/5<=a<=6/5`, `|b|<=1/5`, `|c|<=1/2` | add the one-arc drifts to the entrance bounds | EXPRESSIBLE |

### Group C. Physical return time (section 5)

| id | exact hypotheses | exact conclusion | one proof step | route |
|---|---|---|---|---|
| H41S-27 | `p>0, K>0, H>0, K=H^2 p^2, Q p^2=1` | `Q^4 K p^6 = H^2` | substitute `Q=p^-2`, `K=H^2 p^2`; collect exponents | CHECKED `the_return_time_in_physical_units_is_two_pi_omega_zero` |
| H41S-28 | `d>0, t>0, t<=6d, K>0, rho>0, O>0, O^2 8 t^3=K^2 rho^3` | `t^3<=216 d^3` and `O^2 1728 d^3>=K^2 rho^3` | cube `t<=6d`; multiply the identity by `216` | CHECKED `the_physical_return_time_is_not_bounded_uniformly_in_d` |
| H41S-29 | `d>0, t>0, t<=6d, O>0` | `(3/2) O/t >= O/(4d)` | `t<=6d` gives `1/t>=1/(6d)`; multiply by `3O/2>0` | CHECKED `the_t_derivative_grows_one_power_of_one_over_d_faster` |
| H41S-30 | `d>0, t>0, t>=2d, K>0, rho>0, O>0, O^2 8 t^3=K^2 rho^3` | `O^2 64 d^3<=K^2 rho^3` | cube `t>=2d`; multiply the identity by `64` | EXPRESSIBLE |
| H41S-31 | `d>0, p>0, K>0, sK^2=K, rho>0, iR>0, iH>0, X1>0, T>=0, iR<=2rhoK/(d p^2), iH<=2p/sK, X1<=4pi, T<=X1 iR^2 iH` | `p^3 T<=32 pi rho^2 K sK/d^2` | substitute the three bounds; `4·4·2=32`, exponents `p^-4·p·p^3=1`, `d^-2` | EXPRESSIBLE |

### Group D. Comparison bookkeeping (section 6)

| id | exact hypotheses | exact conclusion | one proof step | route |
|---|---|---|---|---|
| H41S-32 | `mu>0, p>0, d>0, mu=p^3 d^2, Z>=0, C>0, n>=0, k>=0, Z<=C p^n d^-B` | `mu^-k Z <= C p^(n-3k) d^(-B-2k)` | substitute `mu=p^3 d^2`; multiply the exponents | EXPRESSIBLE |
| H41S-33 | `p>0, d>0` | `(p^3 d^2)^-9 = p^-27 d^-18`, `3·9=27`, `2·9=18` | exponent arithmetic | EXPRESSIBLE |
| H41S-34 | `p>0, d>0, C>0, N>=0, n=N+27` | `C d^(-B-18) p^(n-27) = C d^(-B-18) p^N` | subtract `27` from `n` | EXPRESSIBLE |

## What the rows give and do not give

- They give the finite skeleton of the child: the frame and `C`-to-`H` algebra (H41S-01 to
  H41S-05), the Kepler/Lagrange and band algebra (H41S-06 to H41S-08), the working-set order
  bounds (H41S-09 to H41S-11), the operator/product/order chain behind `|Omega| <= C_Omega p^3`
  (H41S-12 to H41S-19), the drift and closedness arithmetic (H41S-20 to H41S-23), the chi-clock
  and `p0` arithmetic (H41S-24, H41S-25), the pointwise `(H0)`-to-`(H1)` margin (H41S-26), the
  cleared return-time identity and the `d`-growth order rows (H41S-27 to H41S-31), and the
  exponent bookkeeping of `(D)` (H41S-32 to H41S-34).
- They do **not** prove the child. Every dynamical input is dropped: S4a, S6c, the chart's
  smoothness and dimension count, Newton's equations and the mean-value force bounds, the drift
  integrals, the continuity/bootstrap argument, the existence and analyticity of the return, the
  area law and Kepler mean, the differentiated comparison lemma, the normal-form field, and every
  join. No eligible row produces the chart, the return, the physical time or the map; each row is
  a single scalar implication conditional on the dropped joins.
- **No strict closure.** `strict_closed` is not asserted. The child's `reduced` verdict stands,
  resting on S4a and S6c. `--sorries` on `general_theorem.totum.py` is unchanged.

## DROPPED (ineligible, with reason)

- **D-S4a. The named sorry S4a.** For every `n` there are `C_n, B_n` with `||Z||_{C^9} <=
  C_n d^-B_n p^n` on a neighbourhood of the arc in `(lambda, theta, t, z)`, the change of
  coordinates `C^9`-close to the identity, and `||X||_{C^10} <= C d^-B`. Read from notes 183/185,
  the child's own sorry. Ineligible: unproved read-only join and cited source. H41S-32 to H41S-34
  only take its conclusion as an antecedent.
- **D-S6c. The named sorry S6c.** The constants of S4a are the same for every `(E, L)` with
  `|E+1/2| <= d p^2`. A statement about reading note 183's canonical change, not rederived.
  Ineligible: unproved read-only join.
- **D-A5. Part (A), the smooth chart and its dimension.** The rotation about `L` acts freely, the
  slice `{g=g0}` meets each orbit once, the quotient is that slice, and the count
  `12-3-1-1-1=6` matches `(lambda, t, u1, u2, phi, v)`. Uses the implicit function theorem and the
  note 95/183 definitions (J1). Ineligible: external analysis and read joins. Only H41S-01 to
  H41S-11 are eligible.
- **D-A5b. Part (A), smoothness of the Poincare elements and `(X, Y1)`.** `e = sqrt(1-2t/rK)` and
  its `t`-derivatives bounded uniformly in `d`, `F(lambda, kappa, eta)` a contraction with
  constant `e_in` and its `k`-th derivative a polynomial in `(1-e_in)^-1`. A hand induction and a
  root smoothness argument. Ineligible: external analysis. H41S-06 and H41S-08 give only the
  algebraic steps.
- **D-A6. Part (A), `C^9` closeness to the physical chart.** The chart variables are the
  normal-form ones and are `C^9`-close to the physical variables. Ineligible: it is S4a (D-S4a).
- **D-J1. The join J1 and the note 95/183 definitions.** Units and `k, m, c, l, f, g, C, chi`;
  `|L|^2 = |s|^2 + rho^2 H^2 + 2 rho |s| H c`; `c` and `v` differ by `O(p)` in `v`; the identity
  `1/R = K(1+A.N)/H^2` and `B = K^2(|A|^2-1)/(2H^2)`. Read from notes 95 and 183. Ineligible:
  unproved read-only join.
- **D-B2. Part (B), Newton's equations and the mean-value force bounds.** `q''`, `Y''`,
  `s'=gamma q x P`, `h'=-K nu q x P`, `rho h'=-s'`, `eps'=u.dPsi/dq`, `rho B'=V.dPsi/dY`, and the
  bounds `|P|<=16 r/R^3`, `|s'|<=16 gamma r^2/R^3`, `|h'|<=16 K nu r^2/R^3`,
  `|dPsi/dY|<=192 gamma r^2/R^4`. Uses the mean-value inequality, the third-derivative bound
  `24/|x|^4`, and hand calculus (J3). Ineligible: external analysis. H41S-12 and H41S-13 give only
  the algebraic norm and separation steps.
- **D-B3. Part (B), the exact rate law's geometry.** `N = Y/R`, `dN/dt = (h x N)/R^2`, `m` normal
  to `N`, and `g` in the inner plane. Ineligible: hand calculus (J3) and read joins.
- **D-B4. Part (B), the drift integrals.** Each of `s, k, m, c, eps, b` has a rate at most
  `M/R^3`; `dt = (R^2/H) dchi`; the integral of `R^-3 dt` over the arc is at most
  `4 pi · 16 p^3/sqrt(K)`; and `rho |B-B0|` is at most the integral of `|V||dPsi/dY| dt`. Every
  one is a definite integral over the arc. Ineligible: `A06` (FTC2) and external analysis. H41S-21
  and H41S-23 give only the post-integration arithmetic.
- **D-B5. Part (B), the rate bounds `|eps'|, |b'| <= M/R^3`.** `eps' = u.dPsi/dq` gives
  `|eps'|<=16 gamma|u|r/R^3`; `b=u x s-q/r` gives `b'=gamma P x s+u x s'` and its bound; `k'`,
  `m'` bounded through `|s'|, |h'|`. Ineligible: hand calculus and the force bounds D-B2.
- **D-B6. Part (B), the continuity/bootstrap argument.** Let `chi*` be the supremum of the chi up
  to which `(H1)` holds and `theta<2 pi`; then `(H1)` holds a little beyond `chi*`, so it holds
  until `theta=2 pi`. Ineligible: external analysis (a continuity argument). H41S-26 gives only
  the pointwise margin arithmetic.
- **D-B7. Part (B), existence, uniqueness, transversality, analyticity of the return.** `-B >=
  d p^2/(2 rho)>0` gives `|A|<1`, `R<=2 rho K/(d p^2)`; `dchi/dt>0`; `dtheta/dchi>=1/2`; the
  unique root `chi_1` is real analytic in the starting point by the implicit function theorem.
  Ineligible: external analysis and the implicit function theorem.
- **D-B10. Part (B), the mass-only status of the other smallness conditions.** That `p1, p2,
  1/5, 5 rho sqrt(K)/11, C_Omega` determined by `C_Omega p^3<=1/2` are mass constants, so
  `p0 = c_B min(1, d^(1/4))`. A read of the definitions and the `d`-dependence of entry (i) in the
  p0 ledger. Ineligible: read join. H41S-25 gives only the fourth-root arithmetic.
- **D-C1. Part (C), the area law and the Kepler mean.** `T = (Q^2/H) · 2 pi/(1-e^2)^(3/2)` by the
  area law, the mean of `(1+e cos theta)^-2` over a circle being `2 pi/(1-e^2)^(3/2)`, and the
  limit `p^3 T -> 2 pi Omega_0`. Ineligible: `A06`, `A15`, and a cited source. H41S-27 gives only
  the cleared identity.
- **D-C4. Part (C), higher `t`-derivatives.** Each further `t`-derivative of `Omega_0` costs another
  factor of order `1/d`, so the `C^8` norm is of order `d^(-3/2-8)`. Needs the differentiated
  closed form and the band. H41S-29 checks one derivative's `d^-1` growth only.
- **D-D1. Part (D), the normal-form field.** `X` has `lambda' = omega(theta,t,z)` free of `lambda`
  with `R^2/H <= C p^-3 d^-2`, `theta'=1-Omega`, `t'=0`, `z'=g(theta,t,z)` free of `lambda`; the
  exact field is `X+Z`. Read from note 183 (1) and note 184. Ineligible: read-only join and cited
  source.
- **D-D4. Part (D), the differentiated comparison lemma (J4).** Flow differentiation, Faa di
  Bruno, Gronwall, the induction on `j`, the return-time root by the implicit function theorem,
  and the `C^k` bound `C_j(S,M) max_i z_i`. Ineligible: external analysis (cited textbook).
  H41S-32 to H41S-34 check only the exponent bookkeeping.
- **D-D6. Part (D), the consequence for the normal-form return map.** `(lambda, t, z) -> (lambda +
  omega_ret(t,z), t, Z(t,z))` with `p^3 omega_ret = Omega_0(t)(1+o(1))` in `C^8`, and the reading
  that the exact map is `C^8` with constants `C d^-B`. Follows S4a and the comparison. Ineligible:
  read join and S4a.
- **D-E2. The correction "uniform in `eta` needs `eta <= d`."** `t = -rho B/p^2 + (E+1/2)/p^2 +
  O_d(p^2)`, so a fixed `eta` with `d -> 0` makes the offset wider than the band. Read from note
  184 section 1. Ineligible: read-only join.
- **D-E3. The correction "admissible `L` is one parameter."** `p = rho sqrt(K)/|L|`, the direction
  of `L` gauged out. A definition from note 184, not an implication. Ineligible: read join.
- **D-SOURCES. Cited sources not read or not derived here.** Notes 95, 183, 184, 185 (and 52, 89
  through them); Kepler's laws; Hartman; the mean value inequality, Gronwall, the implicit
  function theorem, the area law. Ineligible: cited source.
- **D-JOINS. Unproved read-only joins.** J1 to J4 of the child and the named sorries S4a, S6c.
  They appear only as explicit antecedents; the joins themselves are dropped.
- **D-WAVE. Wave-integral composition.** The normal-form coefficients and averaging remainder of
  note 183, the Fourier remainder in `C^9`, and any "same estimate at any finite order" statement.
  Excluded by the round rule. Only the exponent bookkeeping H41S-32 to H41S-34 survives.
- **D-A06 A15. Any route through `A06` or `A15`.** Every definite or angular integral and every
  symbolic trigonometric identity. Excluded by the round rule; no eligible row uses one. H41S-06
  and H41S-07 are algebraic, not `A15`.
- **D-FLOAT. Numerical evidence.** The child uses no float run; every program number is an exact
  integer or fraction. A table, grid or finite run would be ineligible.
- **D-UNIF. The false "uniform in `d`" clause.** The original one-line statement, refuted in the
  child's section 5. No row asserts it. The refutation itself uses the area-law limit (D-C1); its
  arithmetic core is H41S-28 and H41S-29. Ineligible as a dynamical statement.
- **D-NO-WEAKEN. Any weakening or circular step.** No row weakens a conclusion or widens a bound,
  and no row uses a desired conclusion (for example `|Omega| <= C p^3` to conclude itself) as a
  hypothesis. A piece that would extract the chart, the return or the map from its own conclusion
  is dropped under its own entry above.

## Boundary

This ledger is a mechanical decomposition, not a proof of `h41-section-chart-uniform`. It proves no
dynamical fact: no chart, no return, no drift estimate, no physical return time, no comparison. It
closes no node and decides no orbit. Every eligible row is a single exact scalar implication
conditional on the dropped joins and the two named sorries. No strict closure is claimed.
