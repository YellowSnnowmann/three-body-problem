# m1-extract-h62: mechanical micro-ledger for H62 under parent H6

**Scope.** Child **H62** of node **H6** under **H** (and hence under **M1**), with the statement in
[`three_bodies/notes/185-b-shrinking-band.md`](../notes/185-b-shrinking-band.md) section 3,
"Angular equations through the limiting apocentre". This is a ledger, not a proof: it writes no
chemlean program, edits no existing file, and closes no node. H62 stays **non-strict**, resting on
the hand joins and size estimates named below. Nothing here declares a strict closure.

**The remaining claim, exactly.** In the units of note 95, with `q0 = p^2 H^2/K`, `W = 1 + A.N =
q0 xi`, note 185 section 3 claims:

1. the reconstruction `zeta = sqrt(K/q0) m x (A+N)` and the clock `dchi/dtime = sqrt(K q0) p^3 xi^2`;
2. the physical-time perturbation rates from a Hamiltonian term `M xi^3`: `O(M xi^3)` for inner
   elements and `h`, `O(p M xi^3)` for `A`, `O(p M xi^4)` for the extra part of `N`;
3. that division by the `chi` rate leaves a factor `xi` in every perturbation, and that one circuit
   changes `t` by `O(p^-5 exp(-b0/p^3))` from the sole term `F`;
4. the energy relation (3) and the root estimates (4) for `e, W` near `e = 1`, including `t = 0`,
   `psi = pi`, with `W` comparable to `t + 1 + cos psi` for positive `t`;
5. the angular speeds `dtheta/dchi, dpsi/dchi = 1 + O(p^4)` for `c = O(p)`, frame terms canceling
   in `psi`;
6. regularity of the slow variables `z`, the rates `db/dchi = O(p^5)`, `dC/dchi = O(p^3)`, and
   that the divided return rows of note 183 (2) hold uniformly to `t = 0` with bounded `t, z`
   derivatives, the `p^12 xi^3` part of `U` costing `O(p^9)` in `b, C` and `O(p^10)` in `A` per
   revolution.

Only the finite algebra, order, substitution, quotient and exponent arithmetic are eligible. The
root existence, the smoothness, the rate estimates, the uniform return rows and the circuit
integral are hand analysis and are dropped.

**Sources, and read status.** Read in full: note 185 (sections 1 to 7; H62 is section 3), and the
three directly linked dependency leaves that serve H62:
[`r2-g6c-h62-angular-root-to-apocentre.md`](r2-g6c-h62-angular-root-to-apocentre.md) and its
program, [`r2-g6c-h62-perturbation-rates-xi3.md`](r2-g6c-h62-perturbation-rates-xi3.md) and its
program, and [`r2-g6c-h62-return-rows-uniform-to-zero.md`](r2-g6c-h62-return-rows-uniform-to-zero.md)
and its program; also the H6/H62 lines of [LEAF_B.md](../../LEAF_B.md). These are marked **read**.
Not read: notes 52, 95, 183, 184, 89, 100, 101, 104, 105, except as quoted inside note 185 or the
three leaves. Nothing in the eligible rows rests on them; every eligible row uses only the exact
antecedents written in the row. No outside paper is used. A float run is not used; all numbers are
exact.

**Method.** Each eligible row is one self-contained elementary implication: exact scalar or
geometric hypotheses, one exact conclusion, exactly one proof step (a polynomial or cross-product
identity, an order comparison, a substitution, a quotient, or an integer exponent count). A row
names the routine that checks it (`show`, `given`, polynomial expansion, or exponent tuples). No new
or lax proof rule is proposed. A scalar hypothesis is admitted only as the exact antecedent of the
implication; no desired conclusion is hidden as a hypothesis. Rows already closed by the three
sibling programs are cross-referenced in section 4.

**Legend.** ELIGIBLE = finite algebra, order, substitution, quotient or exponent arithmetic that
current chemlean can check and that needs none of the excluded inputs. DROPPED = needs A06 (FTC2 /
definite integrals), A15 (symbolic trigonometry / `pi`), wave-integral composition, a cited
mathematical source, an unproved read-only join, external analysis, or numerical evidence, or is the
open dynamical conclusion.

## 1. The exact remaining claim, split

The child decomposes into: the definitions and reconstruction; the perturbation rate table; the
division by the clock; the energy identity and the root estimates; the angular speeds; the slow
variable regularity and the uniform return rows. The chain is:

1. `q0 = p^2 H^2/K`, `W = 1 + A.N = q0 xi`; recover `xi`, `sqrt(K/q0)`, `dchi/dtime`.
2. size gates: `R = 1/(p^2 xi)`, `|V| = p|zeta|`, `|h| = 1/(p xi)`; multiply monomials.
3. divide the physical-time rates by `p^3 xi^2`; get the factor `xi` and the `p^-5` clock rate for `t`.
4. substitute the energy decomposition and the conic identity into (3); separate `e0`; extract
   `p^4 W^3`; solve `W = W0/(1-a)`; bound the inverse; compare `W0` with `t + 1 + cos psi`.
5. the exact Kepler-flow cancellations for `h` and `A`; the frame-rate exponent.
6. exponent counts for the `p^12 xi^3` part of `U` in the divided rows; the algebraic circle-mean
   shift that leaves zero means zero.

## 2. Case coverage

Every case of the child's claim is assigned eligible rows or entered in section 5. No case is
omitted.

| case | exact case | disposition |
| --- | --- | --- |
| C01 | `q0 = p^2 H^2/K`, `W = q0 xi` | H62-E01, H62-E02 |
| C02 | reconstruction `zeta = sqrt(K/q0) m x (A+N)` | H62-E03 |
| C03 | clock `dchi/dtime = sqrt(K q0) p^3 xi^2` | H62-E04 |
| C04 | inner-element physical-time rate `O(M xi^3)` | H62-E25 |
| C05 | `dh/dtime = O(M xi^3)` | H62-E07, H62-E25 |
| C06 | `dA/dtime = O(p M xi^3)` | H62-E08, H62-E25 |
| C07 | extra `dN/dtime = O(p M xi^4)` | H62-E25 |
| C08 | `dY'/dtime = O(M xi^3/p)`, `dV'/dtime = O(p^2 M xi^4)` | H62-E25; derivation dropped (D06) |
| C09 | division by the `chi` rate leaves `xi` | H62-E05 |
| C10 | unperturbed `N` rate in `chi` is `m x N` | dropped (D08) |
| C11 | circuit `t`-change from `F` | per-`chi` rate H62-E06; circuit integral dropped (D19) |
| C12 | no differentiation in the fast angle | method condition, dropped (D21) |
| C13 | `psi = theta - phi`, `e = |A|` | definition, used in H62-E12 |
| C14 | energy relation (3) | H62-E09 |
| C15 | `W = 1 + e cos psi` | H62-E12 |
| C16 | smooth root through `e = 1`, `t = 0`, `psi = pi` | order sub-step H62-E24; root dropped (D10) |
| C17 | `e0`, `W0` definitions and values | H62-E16, H62-E17, H62-E18 |
| C18 | `e - e0 = p^4 W^3 g` | H62-E10, H62-E11 |
| C19 | `W = W0 (1 + O(p^4 W0^2))` | H62-E13, H62-E14, H62-E15; smooth error dropped (D12) |
| C20 | `W` comparable to `t + 1 + cos psi` | H62-E16, H62-E17; comparability to `t` dropped (D11) |
| C21 | `dtheta/dchi, dpsi/dchi = 1 + O(p^4)` | exponent sub-step H62-E23; size estimate dropped (D09) |
| C22 | frame and apsidal motion `O(p^4)`, `psi` frame terms cancel | dropped (D09) |
| C23 | extension through `t = 0`; no actual return asserted | dropped (D20, D30) |
| C24 | `theta` independent variable, `t` held constant | setup, dropped (D22) |
| C25 | sections `theta = 0`, `theta = pi`, near periapsis | setup, H62-E18; trig dropped (D22, D27) |
| C26 | lower-limit shift, zero means unchanged | H62-E20; integral proof dropped (D23) |
| C27 | `z` regular after scaling | dropped (D13, D14) |
| C28 | `db/dchi = O(p^5)` | dropped (D15) |
| C29 | `dC/dchi = O(p^3)`, `v` rate `O(p)` | dropped (D15) |
| C30 | bounded derivatives in `t, z` | dropped (D13) |
| C31 | `q0`, `pH` smooth by the spin triangle | dropped (D04, D29) |
| C32 | bounded scaled row derivatives through a circuit | dropped (D13) |
| C33 | divided return rows uniform to `t = 0` | dropped (D16) |
| C34 | `p^12 xi^3` part of `U` per revolution | H62-E21, H62-E22 |
| C35 | integrands use only `W, q0`, spin frame, `e` bounded from zero | dropped (D17) |
| C36 | replacing frozen elements by variations | dropped (D17) |
| C37 | Taylor expansion with uniform remainder | dropped (D17) |
| C38 | no estimate by elapsed physical time | dropped (D17, D30) |
| C39 | implicit zero `z_*(t)`, neighborhood, gaps persist | dropped (D18) |
| C40 | signed `t < 0` neighbourhood | dropped (D20) |
| C41 | cited sources (notes 185, 183, 184, 52, 95, ...) | dropped (D24) |
| C42 | numerical evidence / float run | dropped (D25) |
| C43 | any route through A06, A15, wave-integral composition | excluded (D26, D27, D28) |

## 3. Eligible obligations

**H62-E01. The scaled distance is `W/q0`.**
*Hypotheses:* `W = q0 xi`, `q0 != 0`.
*Conclusion:* `xi = W/q0`.
*Step:* divide both sides by `q0`.
*Route:* `show`; substitution and quotient.

**H62-E02. The momentum scale.**
*Hypotheses:* `q0 = p^2 H^2/K`, `p > 0`, `H > 0`, `K > 0`.
*Conclusion:* `K q0 = p^2 H^2` and `sqrt(K q0) = p H`.
*Step:* multiply by `K`; take the positive square root.
*Route:* `show`; polynomial and positive square root.

**H62-E03. The reconstruction coefficient.**
*Hypotheses:* `q0 = p^2 H^2/K`, `p > 0`, `H > 0`, `K > 0`,
`zeta = sqrt(K/q0) m x (A+N)`.
*Conclusion:* `zeta = (K/(p H)) m x (A+N)`.
*Step:* `K/q0 = K^2/(p^2 H^2)`, so `sqrt(K/q0) = K/(p H)`.
*Route:* `show`; quotient and positive square root.

**H62-E04. The clock is `H/R^2`.**
*Hypotheses:* `dchi/dtime = sqrt(K q0) p^3 xi^2`, `q0 = p^2 H^2/K`, `xi = 1/(p^2 R)`,
`p > 0`, `H > 0`, `K > 0`, `R > 0`.
*Conclusion:* `dchi/dtime = H/R^2`.
*Step:* substitute `sqrt(K q0) = p H` and `xi^2 = 1/(p^4 R^2)`; `p H p^3/(p^4 R^2) = H/R^2`.
*Route:* `show`; substitution and quotient (program: `hamiltonian_rate_of_chi_is_p3_xi2`).

**H62-E05. The factor `xi` after division.**
*Hypotheses:* physical-time bounds `|w_inner'| <= C M xi^3`, `|h'| <= C M xi^3`,
`|A'| <= C p M xi^3`, `|N'_extra| <= C p M xi^4`; `dchi/dtime = sqrt(K q0) p^3 xi^2` with
`q0` in a fixed positive interval; `xi <= C_0`.
*Conclusion:* per unit `chi`, `|w_inner'|, |h'| <= C' M xi/p^3`, `|A'| <= C' M xi/p^2`,
`|N'_extra| <= C' M xi^2/p^2`.
*Step:* divide each bound by `p^3 xi^2`; the `q0` bounds are `O(1)`; subtract exponents.
*Route:* exponent tuples; checked by `dividing_by_chi_rate_leaves_a_factor_xi`.

**H62-E06. The `t` rate per unit `chi`.**
*Hypotheses:* `t = (I - I_inf)/p^2`, `|dI/dtime| <= C M xi^3` with `M = exp(-b0/p^3)`,
`dchi/dtime >= c p^3 xi^2`, `xi <= C_0`, `p > 0`.
*Conclusion:* `|dt/dchi| <= C' M/p^5`.
*Step:* chain rule `dt/dchi = (dt/dtime)/(dchi/dtime)`, then
`(C M xi^3/p^2)/(c p^3 xi^2) = (C/c) M xi/p^5 <= C' M/p^5`.
*Route:* exponent tuples; checked by `clock_rate_of_t_per_chi_is_p_minus_5_xi`. The integrated
circuit version is D19.

**H62-E07. Kepler flow leaves `h` constant.**
*Hypotheses:* `Y' = V`, `V' = -K Y/R^3`, `h = Y x V`.
*Conclusion:* `dh/dtime = 0` along the Kepler flow.
*Step:* `dh = V x V + Y x (-K Y/R^3) = 0 - (K/R^3)(Y x Y) = 0`.
*Route:* `show`; cross-product identity (program: `kepler_flow_has_zero_rate_of_h`).

**H62-E08. Kepler flow leaves `A` constant.**
*Hypotheses:* `Y' = V`, `V' = -K Y/R^3`, `h = Y x V`, `N = Y/R`, `R = |Y| != 0`,
`A = V x h/K - N`.
*Conclusion:* `dA/dtime = 0` along the Kepler flow.
*Step:* clear `R^3`: `R^3 dA = -(Y (Y.V) - V R^2) - (R^2 V - (Y.V) Y) = 0`, using
`Y x h = Y (Y.V) - V R^2`.
*Route:* `show`; polynomial cross-product identity (program:
`kepler_flow_has_zero_rate_of_A_after_clearing_R_cubed`).

**H62-E09. The energy identity (3).**
*Hypotheses:* `E = -1/(2 I^2) + rho B + U + F`, `E = -1/(2 I^2) - p^2 D`,
`B = -K p^2 (1 - e^2)/(2 q0)`, `rho > 0`, `K > 0`, `p > 0`, `q0 > 0`.
*Conclusion:* `e^2 = 1 - 2 q0 D/(rho K) - 2 q0 (U+F)/(rho K p^2)`.
*Step:* equate the two expressions for `E`, cancel `-1/(2 I^2)`, substitute `B`, multiply by
`-2 q0/(rho K p^2)`, and rearrange.
*Route:* `show`; substitution and quotient (program: `energy_identity_gives_e_squared`). The conic
identity for `B` is D03; it is used only as the exact scalar antecedent.

**H62-E10. The potential term is `p^4 W^3`.**
*Hypotheses:* `U = p^6 xi^3 u`, `xi = W/q0`, `rho > 0`, `K > 0`, `p > 0`, `q0 > 0`.
*Conclusion:* `2 q0 U/(rho K p^2) = p^4 W^3 kappa` with `kappa = 2 u/(rho K q0^2)`.
*Step:* substitute `U` and `xi`: `2 q0 p^6 (W/q0)^3 u/(rho K p^2) = p^4 W^3 (2u/(rho K q0^2))`.
*Route:* `show`; substitution and quotient (program: `potential_term_is_p_fourth_w_cubed`).
The form `U = p^6 xi^3 u` is D01.

**H62-E11. The root difference.**
*Hypotheses:* `e^2 - e0^2 = -p^4 W^3 kappa`, `e + e0 >= 1`.
*Conclusion:* `e - e0 = p^4 W^3 g` with `g = -kappa/(e+e0)`, and
`|e - e0| <= p^4 W^3 |kappa|`.
*Step:* factor `e^2 - e0^2 = (e-e0)(e+e0)`, divide by `e+e0`, and bound `1/(e+e0) <= 1`.
*Route:* `show`; difference of squares and quotient (program: `e_difference_from_squares`,
`e_difference_from_squares_other_sign`).

**H62-E12. Splitting `W`.**
*Hypotheses:* `W = 1 + e cos psi`, `W0 = 1 + e0 cos psi`.
*Conclusion:* `W = W0 + (e - e0) cos psi`.
*Step:* subtract the two definitions.
*Route:* `show`; substitution. `cos psi` is carried as a symbol; no trigonometric identity is used.

**H62-E13. The fixed-point form.**
*Hypotheses:* `W = W0 + p^4 W^3 g cos psi`, `a = p^4 W^2 g cos psi`.
*Conclusion:* `W (1 - a) = W0`.
*Step:* rewrite `p^4 W^3 g cos psi = W a` and subtract `W a`.
*Route:* `show`; polynomial identity (program: `w_fixed_point_form`).

**H62-E14. The inverse factor bound.**
*Hypotheses:* `|a| <= 1/4`, `W = W0/(1 - a)`.
*Conclusion:* `W = W0 w` with `w = 1/(1-a)` and `|w - 1| <= 2|a| <= 1/2`.
*Step:* `1/(1-a) - 1 = a/(1-a)` and `|1-a| >= 1 - |a| >= 3/4`.
*Route:* `show`; order and quotient (program: `inverse_factor_bound`,
`inverse_factor_bound_negative`).

**H62-E15. The two-scale factor.**
*Hypotheses:* `W = W0 w`, `w - 1 = p^4 W0^2 h`, `W0 != 0`.
*Conclusion:* `W = W0 (1 + p^4 W0^2 h)`.
*Step:* substitute `w = 1 + p^4 W0^2 h` and multiply out.
*Route:* `show`; substitution.

**H62-E16. `e0` lies between the two linear bounds.**
*Hypotheses:* `e0^2 = 1 - 2x`, `0 <= x <= 1/8`, `e0 > 0`, `delta = 1 - e0`.
*Conclusion:* `x = delta (2 - delta)/2`, so `x <= delta <= 2x`, and `1 - 2x <= e0 <= 1 - x`.
*Step:* `2x = 1 - e0^2 = (1-e0)(1+e0) = delta (2-delta)`, divide by `2`; `2 - delta <= 2` gives
`x <= delta`, and `1 <= 2 - delta` gives `delta <= 2x`.
*Route:* `show`; order and substitution (program: `e0_between_one_minus_two_x_and_one_minus_x`).

**H62-E17. `W0` is comparable to `delta + 1 + c`.**
*Hypotheses:* `c = cos psi`, `-1 <= c <= 1`, `0 <= delta <= 1/4`, `W0 = 1 + (1 - delta) c`.
*Conclusion:* `(delta + 1 + c)/4 <= W0 <= 2 (delta + 1 + c)`.
*Step:* split on `c >= 0` and `c < 0`. For `c >= 0`, `W0 <= 2 - delta <= 2` and
`W0 >= 1`, while `delta + 1 + c` lies in `[0, 2]`; for `c < 0` write `t = -c` and check the two
linear-in-`t` inequalities at `t = 0` and `t = 1`.
*Route:* `show`; order with a case split (program: `w0_comparable_upper`, `w0_comparable_lower`).

**H62-E18. `e0 = 1` at `t = 0`.**
*Hypotheses:* `D(0) = 0`, `e0^2 = 1 - 2 q0 D(0)/(rho K)`, `q0 > 0`, `rho > 0`, `K > 0`.
*Conclusion:* `e0 = 1`.
*Step:* substitute `D(0) = 0` to get `e0^2 = 1`; take the nonnegative root.
*Route:* `show`; substitution.

**H62-E19. `D` has the sign of `t`.**
*Hypotheses:* `D = t (I + I_inf)/(2 I^2 I_inf^2)`, `I > 0`, `I_inf > 0`.
*Conclusion:* `D/t = (I + I_inf)/(2 I^2 I_inf^2) > 0`; `D = 0` iff `t = 0`, and `sign D = sign t`.
*Step:* divide by `t != 0`; numerator and denominator are positive.
*Route:* `show`; order and quotient.

**H62-E20. A primitive constant drops out of a zero mean.**
*Hypotheses:* `mean` is linear; `mean(g) = 0`; `P` a primitive with `P' = f`; `c` any constant.
*Conclusion:* `mean(g (P + c)) = mean(g P)`.
*Step:* linearity gives `mean(g(P+c)) = mean(gP) + c mean(g)`, and `mean(g) = 0`.
*Route:* `show`; linearity and substitution (program:
`primitive_constant_drops_out_of_a_circle_mean`). The circle-mean integral itself is D23/D26;
the row uses only linearity as an algebraic axiom.

**H62-E21. The `p^12 xi^3` part costs `p^9` and `p^10` per revolution.**
*Hypotheses:* `M = p^12`, per-unit-`chi` rates `M xi/p^3` (inner elements, `h`) and `M xi/p^2`
(`A`, extra `N`); `xi <= C_0`; a revolution has `chi`-length at most a fixed `L`.
*Conclusion:* per revolution `|Delta b|, |Delta C| <= C p^9` and `|Delta A| <= C p^10`.
*Step:* `M xi/p^3 = p^9 xi` and `M xi/p^2 = p^10 xi`; integrate over `chi`-length `L`, use
`xi <= C_0`.
*Route:* exponent tuples; checked by `u_part_cost_per_revolution`.

**H62-E22. The `U` remainder is far below `O(p)` in every divided row.**
*Hypotheses:* per-revolution `|Delta b| <= C p^9`, `|Delta C| <= C p^9`, `|Delta A| <= C p^10`;
row divisors `p^2 Delta = p^5 a_1`, `Delta p^4 = p^7 a_2`, `Delta p^2 = p^5 a_3` with
`Delta = a p^3` and fixed positive `a, a_i`.
*Conclusion:* the divided remainders are `O(p^4)` in `b`, `O(p^2)` in `C`, `O(p^5)` in `A`.
*Step:* subtract exponents: `p^9/p^5 = p^4`, `p^9/p^7 = p^2`, `p^10/p^5 = p^5`; absorb `a, a_i`.
*Route:* exponent tuples; checked by `u_part_in_divided_rows_is_far_below_O_p`.

**H62-E23. The frame rate is `O(p^4)` for `c = O(p)`.**
*Hypotheses:* `Omega = -2 a0 p^3 c W x^2 + O(p^6)`, `c = c_1 p`, `a0 > 0`,
`W x^2` bounded, `p > 0`.
*Conclusion:* `Omega = O(p^4)`.
*Step:* the leading term is `2 a0 c_1 (W x^2) p^4`; the `O(p^6)` term is smaller.
*Route:* exponent arithmetic; checked by `frame_rate_exponent`. The exact frame formula and the
`c = O(p)` hypothesis are D04/D09.

**H62-E24. The derivative in `e` is bounded below.**
*Hypotheses:* `dG/de = 2e + p^4 r`, `e >= 3/4`, `|p^4 r| <= 1/4`.
*Conclusion:* `dG/de >= 5/4`.
*Step:* `2e >= 3/2` and `3/2 - 1/4 = 5/4`.
*Route:* `show`; order (program: `ift_derivative_in_e_bounded_below`). The implicit-function
theorem that consumes this bound is D10.

**H62-E25. The physical-time rate table.**
*Hypotheses:* monomial size gates `|V| = p |zeta|`, `|h| = 1/(p xi)`, `R = 1/(p^2 xi)`,
`|dxi/dY| = p^2 xi^2`, `|dN/dY| = p^2 xi`, `|dG/dV| = 1/p`, `|G| = M xi^3`, with `zeta, Y`
and the inner variables bounded.
*Conclusion:* `|dY'/dtime| = O(M xi^3/p)`, `|dV'/dtime| = O(p^2 M xi^4)`,
`|dh/dtime| = O(M xi^3)`, `|dA/dtime| = O(p M xi^3)`, `|dN'_extra/dtime| = O(p M xi^4)`.
*Step:* multiply exponents: `dY' = G (1/p)`; `dV' = xi^2 p^2 xi^2` and `xi^3 p^2 xi`;
`dh' = R dV'` and `dY' |V|`; `dA' = |V| dh'` and `dV' |h|`; `dN' = dY'/R`.
*Route:* exponent tuples; checked by `physical_time_rates_have_the_stated_powers`. The
chain-rule derivations of the gates and of `dG/dY` are D05/D06.

## 4. Already machine-checked, not open obligations

The three sibling programs already check these eligible rows: `hamiltonian_rate_of_chi_is_p3_xi2`
(E04), `dividing_by_chi_rate_leaves_a_factor_xi` (E05),
`clock_rate_of_t_per_chi_is_p_minus_5_xi` (E06), `kepler_flow_has_zero_rate_of_h` (E07),
`kepler_flow_has_zero_rate_of_A_after_clearing_R_cubed` (E08),
`energy_identity_gives_e_squared` (E09), `potential_term_is_p_fourth_w_cubed` (E10),
`e_difference_from_squares` and `e_difference_from_squares_other_sign` (E11),
`w_fixed_point_form` (E13), `inverse_factor_bound` and `inverse_factor_bound_negative` (E14),
`e0_between_one_minus_two_x_and_one_minus_x` (E16), `w0_comparable_upper` and
`w0_comparable_lower` (E17), `primitive_constant_drops_out_of_a_circle_mean` (E20),
`u_part_cost_per_revolution` (E21), `u_part_in_divided_rows_is_far_below_O_p` (E22),
`frame_rate_exponent` (E23), `ift_derivative_in_e_bounded_below` (E24), and
`physical_time_rates_have_the_stated_powers` (E25). E01, E02, E03, E12, E15, E18, E19 are
elementary implications of the same kind, not yet written as programs. None is an open dynamical
claim. The sibling leaves' summary theorems still rest on their named `sorry`s (HU, the rate reads,
the structure hypothesis S, and textbook ODE/IFT); `--sorries` on those programs lists exactly
those.

## 5. Dropped pieces, with reasons

- **D01. HU: the form and derivative bounds of `U`.** `U = p^6 xi^3 u` with `u` `C^k`, bounded
  with its first `k` derivatives uniformly in `p`, including `xi = 0` and the `zeta` slot. A
  read-only join owned by H61; the sibling leaves name it `hypothesis_form_of_U`. Ineligible. E10
  keeps only the exact exponent algebra.
- **D02. The form of `F`.** `F = O(exp(-b0/p^3) xi^3)` by the Cauchy estimate on note 52. A cited
  read join. Ineligible.
- **D03. The conic identity for `B`.** `B = -K p^2 (1-e^2)/(2 q0)` from `|A|^2 = 1 + 2 B H^2/K^2`
  and the bracket scaling of note 52. A read join; E09 uses it only as the exact scalar antecedent.
  Ineligible as a derivation.
- **D04. `q0` and `pH` smooth in `(p, C)` near `p = 0` by the spin triangle.** A read claim.
  Ineligible.
- **D05. The physical-time rate derivation.** The chain rule and product rule for `dY'`, `dV'`,
  `dh'`, `dA'`, `dN'` from a Hamiltonian term `M xi^3 g`, including the cancellation of the Kepler
  terms. Analysis and read bracket structure; only the exponent arithmetic E25 is eligible.
  Ineligible.
- **D06. The size gates of the chart.** `R = 1/(p^2 xi)`, `|V| = p |zeta|`, `|h| = 1/(p xi)`,
  `|dxi/dY| = p^2 xi^2`, `|dN/dY| = p^2 xi` derived by vector calculus, and `dG/dY` by the chain
  rule. External analysis. Ineligible; E25 uses them as exact monomial hypotheses.
- **D07. The prefix bounds.** `R >= c p^-2`, `|V| = O(p)`, `|h| = O(1/(p xi))`, `|b| = O(p^2)`,
  `q0` bounded away from `0` and infinity. Read from H61 / note 185 section 2. Ineligible.
- **D08. The unperturbed `N` rate in `chi`.** `dN/dchi = m x N`, unit angular speed. A read
  kinematic fact from the note 183 frame. Ineligible as a derivation.
- **D09. The angular speed estimates.** `dtheta/dchi = 1 + O(p^4)`, `dpsi/dchi = 1 + O(p^4)`,
  the frame and inertial apsides moving `O(p^4)` per unit `chi`, and the cancellation of the frame
  term in `psi`. Size estimates and a read frame. Ineligible; only the exponent E23 is eligible.
- **D10. The smooth root of the `e` equation through `e = 1`, `t = 0`, `psi = pi`.** Existence,
  uniqueness and smoothness by a contraction mapping / implicit function theorem, with bounds
  uniform in `p`. Textbook external analysis. Ineligible; only the order sub-step E24 is eligible.
- **D11. The comparability `W` comparable to `t + 1 + cos psi`.** Uses `D = t(1+O(p))` through
  `q0 = 1+O(p)` and `delta` comparable to `t`, i.e. the size joins D04 and D07. Ineligible; only
  the exact inequalities E16, E17 (and the exact proportionality E19) are eligible.
- **D12. The smooth error after extracting `p^4 W0^2`.** `W = W0(1 + p^4 W0^2 h)` with `h` `C^k`
  and bounded, also at `W0 = 0`. A smoothness/IFT statement. Ineligible; the exact factorization
  E13 to E15 is eligible.
- **D13. Bounded derivatives in `t, z` of the scaled rows.** "The same estimates hold with bounded
  derivatives in `t` and `z`"; derivatives of the bounded scaled rows stay bounded through a
  circuit. A regularity/compactness claim. Ineligible.
- **D14. The slow variables `z` of note 184 regular after scaling.** A read claim from note 184.
  Ineligible as a source.
- **D15. The slow rates `db/dchi = O(p^5)`, `dC/dchi = O(p^3)`, `v` rate `O(p)`.** Size estimates
  using the zero frozen mean of `xyW` on a circle and the octupole bound. Cited and a size
  estimate. Ineligible.
- **D16. The divided return rows of note 183 (2) uniform to `t = 0`.** The full uniform statement,
  including finite derivatives in `t, z`, rests on the structure hypothesis S (the slow right side
  `C^k` on the closed set with a Taylor expansion in `p`), read from notes 183/184 and the sibling
  leaves. Ineligible; E21, E22 keep only the exponent counts.
- **D17. The return-row analysis.** "The integrands use only `W, q0`, the spin frame and `e`
  bounded away from zero"; replacing the frozen elements by their variations; the Taylor expansion
  through the stated orders with uniform remainder on the closed angular interval. Analysis and
  read. Ineligible.
- **D18. The implicit zero `z_*(t)`, the fixed neighborhood and the two pairs of gaps persisting to
  `t = 0`.** The dynamical conclusion of note 184 section 3, conditional on S and the read rows.
  Ineligible and open in this ledger.
- **D19. The circuit `t`-change `O(p^-5 exp(-b0/p^3))`.** Integrating the per-`chi` rate over a
  circuit uses a definite integral and the `2 pi` length (A06, A15). Ineligible; only the per-unit
  `chi` bound E06 is eligible.
- **D20. The signed `t < 0` side.** For `t < 0` the point `W = 0` lies on the circle and the
  limiting orbit is hyperbolic; the sibling angular-root leaf restricts to `t >= 0`. The signed
  neighbourhood of note 185 is not covered. Ineligible.
- **D21. "No differentiation in the fast angle along the trajectory."** A method condition that
  makes the estimate valid; verifying it is analysis, not a finite step. Dropped as a condition,
  not an obligation.
- **D22. The `theta`-variable setup.** Using `theta` as the independent variable with `t` held
  constant when `F` is omitted; the section choices `theta = 0` (alignment) and `theta = pi`
  (opposition); "the section is near periapsis". Setup read from notes 183/184; the trig
  `theta = 0, pi` is A15. Ineligible.
- **D23. The lower-limit shift at `theta = pi`.** The proof that moving the section changes the
  lower limits of the primitives without changing the circle means needs differentiation in
  `theta0` and circle integrals (A06). Ineligible; E20 keeps only the algebraic linearity.
- **D24. Cited mathematical sources.** Notes 185, 183, 184, 52, 95, 89, 100, 101, 104, 105 and the
  three `r2-g6c-h62` leaves, all cited by reference. Nothing in the eligible rows rests on them;
  they are marked read only for the item named. Ineligible as sources.
- **D25. Numerical evidence / float run.** No float run is used in note 185 or the sibling leaves;
  none is admitted. A float run is a guess, not a proof. Ineligible.
- **D26. A06 (FTC2 / definite integrals).** The circuit integrals (D19) and the circle means as
  integrals (D23) need definite integration. Excluded; E20 uses only mean linearity as an
  algebraic axiom, and E21/E22 use fixed `chi`-lengths.
- **D27. A15 (symbolic trigonometry / `pi`).** `cos psi` identities, `theta = pi`, `psi = pi`, and
  the `2 pi` factors use trigonometric atoms and `pi`. Excluded; no eligible row evaluates a
  trigonometric function. `c = cos psi` and `psi` are carried as symbols.
- **D28. Wave-integral composition / phase averaging.** The passage from pointwise rates to the
  divided return rows over a circle is phase averaging. Excluded; E21/E22 are exponent counts over
  a fixed `chi`-length, not phase integrals.
- **D29. The smooth chart dependence `H` through `q0` and `pH` (spin triangle).** Same read join as
  D04; ineligible.
- **D30. Scope disclaimers and the open conclusion.** "These formulas make no assertion that an
  actual parabolic orbit returns"; "there is no estimate here by elapsed physical time"; the
  actual-return and uniform-row conclusions are open or read. Dropped as conditions, not
  obligations. No strict closure is asserted.

## 6. What the eligible rows give, and what they do not

- They give the **arithmetic skeleton** of H62: the definitions and reconstruction (H62-E01 to
  E04); the exponent table and the factor `xi` (E05, E06, E25); the exact Kepler-flow
  cancellations for `h` and `A` (E07, E08); the energy identity and the root algebra (E09 to E17);
  the `t = 0` values (E18, E19); the mean-shift linearity (E20); and the `U`-remainder exponent
  counts (E21, E22), plus the frame exponent and the derivative lower bound (E23, E24).
- They do **not** prove H62. The missing inputs are exactly the dropped joins D01 to D08, the
  analysis D09 to D13, the uniform-row and regularity inputs D14 to D18, the circuit integral D19,
  the signed side D20, and the excluded routes D26 to D28. No eligible row shows that `U` has the
  form `p^6 xi^3 u`, that `B` is the conic value, that the root is smooth through `e = 1`, that
  `dtheta/dchi = 1 + O(p^4)`, or that the divided return rows are uniform.
- **No strict closure.** `strict_closed` is not asserted. H62 remains non-strict, resting on the
  hand joins and size estimates named above. The eligible rows are only the mechanical part,
  recorded so a reviewer can see exactly what is left.
