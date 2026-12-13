# h4-k4-cnew-cstar-rows34

Lemma h4-k4-cnew-cstar-rows34, under k4-cnew. Kind: computation. **Second repair pass** (after the third escalation).
Program: [h4-k4-cnew-cstar-rows34.chem.py](h4-k4-cnew-cstar-rows34.chem.py).
`uv run chemlean` on it prints "not finished (43 theorems; resting 6 on sorry, 22 on assumptions)",
exit 0, no false theorem. `--sorries` lists exactly `S1_tail`, `J_row3`, `S_avg_row`, `S_disc`,
`S_coords`, `B_d_V`, and nothing else. `ruff format --check` passes; `ruff check` reports 79 findings
(the long-line and style classes shared with the neighbouring `r3-k4-cnew-*.chem.py` programs:
72 `E501`, 4 `RUF059`, 3 `SIM300`), none of them a repo gate.

This repair pass leaves the claim, the hypotheses and every bound exactly as they were. It makes one
earlier loose step precise: the factor `1/(1 - Omega)` in `E_Om` is replaced by `1` at the cost of
`O(p^8)`, now machine-checked (`the_om_quotient_tail_is_O_p_eight`), and section 6 says so. It also
points O1 (section 3) at the sibling's reconciliation, Lemma 8(c).

Status: **proved-conditional. Strict closure is NOT met.** Rows 3 and 4 for `C*` hold on `B(d, V)`;
the exact algebra is machine-checked. The remaining analysis is one first-order averaging estimate
plus the normal-form existence and the true-vs-averaged bridge, none of them algebraic and none
proved in any leaf. Nothing is weakened: rows 3 and 4 are stated exactly as in note 183 (2), and no
bound is widened.

## What this pass adds, and why it is not the earlier reduction

The first two passes reduced the rows to a single quoted item `S_avg`, then to the ledger
`{S_avg_row, S_disc, S_coords}`. The third escalation attacked the lemma itself and recorded four
named results: O1 and O2 are new (their arithmetic is machine-checked; the reading of "frozen
potential" in O1 and of "no improvement" in O2 is an argument resting on the reads, not a theorem);
R1 sharpens J-row3; E1 is kept from the sibling and made exact. This repair pass adds only the
`O(p^8)` precision of `E'_Om` and the sibling cross-reference.

* **O1. A precise obstruction: the row is not a function of the frozen (averaged) potential.** The
  frozen circle mean of `x y W` — the whole `n = 2` quadrupole torque — is exactly `0` (note 183 s3:
  "the frozen mean of `x y W` is zero"). So the frozen means of the multipole torque give
  `T_frozen = 15(1-3nu) X Y1/32 - w X u2/4`, and on the graph `Lambda_frozen = (15 - 45 nu + w^2)/32`.
  The row needs `T = T_frozen + 5 nu X Y1/16`, the within-circuit **drift** term of note 183 (4). Hence
  any derivation that uses only the frozen averaged potential returns the wrong `T`, missing the whole
  `5 nu X Y1/16`. At `nu = 1/4` the frozen constant is `15/128 < 25/128`, so such a derivation would
  not even reach the theorem's positivity bound. The drift term is controlled exactly by the
  pointwise first-order flow `(A1)/(A5)` [= the sources' `B1` to `B5`], which are open reads.
* **O2. A two-sided precision bound.** The `O(p)` remainder of row 4 has the explicit `v`-linear part
  `p v Theta`, `Theta = (2 gamma/sqrt K)(3X/8 - 1/4) Y1`, nonzero on the open set `X = 0, Y1 = 1/2`.
  Therefore the row cannot be strengthened to `p^4 [T + O(p^2)]`: its relative remainder is genuinely
  `O(p)`, and its constant is `Theta(V) = O(V)`, not `o(V)`.
* **R1. J-row3 is reduced to one read.** The rest `E'` of `d(X, Y1)/dtheta` has circuit mean
  `O(p^6)`. The only non-elementary input is the `p^5`-part of the frame rate `Omega`. Its
  non-circular part is the torque `tau_rest` of the `n >= 3` multipoles; by the **proved** multipole
  parity table `tau_rest = O(p^7)` (this is what [xy-drift-remainder](r2-g5-xy-drift-remainder.md) s8
  states: "the octupole part is `p^7` by the parity table"), and `c g.dm = O(p^6)` from the ONE read
  `dm/dchi = O(p^5)` of note 183 s2. So `J_row3` rests on the parity table plus that single read,
  agreeing with note 183 s2's finer "noncircular torque `O(p^7)`".
* **E1. The equivalence is kept and made exact.** Row 4 for `C*` and row 4 for the scalar `H` are the
  **same** estimate (sibling `cstar-section-increment` Lemma 6), through the exact identity
  `dC* = -(rho + C*/H) dH` with `rho + C*/H = rho(1 + O(p^2)) > 0`. So no exact algebra, torque
  identity or multipole mean can close the row: the first-order averaging estimate is exactly the
  missing input.

## Sources, with read / quoted status

- [Note 183](../notes/183-b-polar-torque.md), sections 1 to 4. **Read in full, this session.** The
  normal form (1) (`O(p^6)`/`O(p^7)` change, `p^12 D + O(p^n)`, `D` free of the inner longitude,
  derivative estimates); the frame `(f, g, i)`, `c = sigma p + p^2 v + O(p^3)`, `l^2 = 1 - c^2`, the
  section `theta = 0`; `L = s + rho h`, `p = rho sqrt K/|L|`, `a0 = 3 gamma/(4 sqrt K)`,
  `sigma = nu sqrt K/(2 gamma)`, `C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)`; `dH/dt = d_theta <Psi>/rho`,
  `dC = -(rho + C/H) dH`, the rate (3), the value (4), the three means, (5); `Omega = -2 a0 p^3 c W x^2
  + O(p^6) = nu p^4 O0 + O(p^5)`; "the frozen mean of `x y W` is zero"; "the noncircular torque error
  is `O(p^7)`"; `dm/dchi = O(p^5)`; "higher multipoles cost at least `p^6` in the secular rate". Rows
  1 and 2 (2) are quoted from note 101, not needed here.
- [r3-k4-cnew-rows](r3-k4-cnew-rows.md), sections 1 to 8. **Read.** The means with `kappa`, the row-3
  leading term, the boundary term, `p v Theta`, the domain `B(d, V)`. Its two corrections (row 4 not
  uniform in `v`; row 3 needs `|A| >= d`) are kept.
- [r2-g5-source-ledger](r2-g5-source-ledger.md), sections 1 to 3, 6. **Read.** `S1`, `S2`, `S3`,
  `S7a` of its table, the exhaustion, `S4`/`S5`, the refutation of the physical `C`.
- [r2-g5-multipole-parity-table](r2-g5-multipole-parity-table.md), sections 1 to 5. **Read.** The
  theorem `U_n = sum_j P_{n,j}`, `j <= n`, `j = n mod 2`; the order `2(n+j-2)`, a multiple of 4; the
  `p^4` terms `(2,0), (2,2), (3,1), (4,0)`; the tail `n >= 7` at `O(p^10)`. Its hand joins H1, H2
  (parity for all `n`; the `theta`-derivative by Cauchy) are reads.
- [r2-g5-multipole-tail-bound](r2-g5-multipole-tail-bound.md), sections 0 to 4. **Read.** The bound
  `|d_theta^j V_{>=M}| <= nu R^-3 rho*^2 c_j M^j t^(M-2)`, `c_0 = 2, c_1 = 4, c_2 = 12`; the
  corollary: `n >= 5` is at most `C p^6` in `D0 C` units. Its `J1` (shape of `U_n`) and `J2`
  (Bernstein) are reads; Bernstein is **quoted** (standard).
- [r2-g5-xy-drift-remainder](r2-g5-xy-drift-remainder.md), sections 1 to 8. **Read in full.** The
  exact rate and `E = E_S + E_c + E_Om + E_rest`, `E_S, E_c, E_rest = O(p^6)`, `E_Om = O(p^5)` with
  the visible `-2 a0 v p^5 W x^2 (Y1, -X)`; `B1` to `B5`; `S1` to `S3`. Its `tau_rest`/`dm/dchi`
  crude `O(p^5)`/`O(p^4)` are kept; the finer `O(p^7)`/`O(p^5)` are note 183's.
- [r2-g5-scale-factors-frozen](r2-g5-scale-factors-frozen.md), sections 1 to 5. **Read.** `(A1)` to
  `(A6)`; the exact `int P' P = 0`; the conclusion `5 nu p^4 X Y1/16 + O(p^5)` whose `O(p^5)` comes
  only from `rho_X, rho_Y`, `rho_Omega`. Its `H2` (Taylor step) is a written hand proof.
- [r2-g5-second-order-averaging](r2-g5-second-order-averaging.md), sections 3 to 6. **Read in full.**
  `Q1` to `Q7`; the weight-12 mean `M2 = (1/2) A{G, Psi_osc}`; `|N| <= 2 C_N p^12` with its
  derivative; `|D0 C|_N <= Gamma p^6` (Step 1); the trajectory term `O(p^9)` (Step 2); the section
  shift `O(p^10)` (Step 4); section 6 on the original coordinates.
- [h4-k4-cnew-cstar-section-increment](h4-k4-cnew-cstar-section-increment.md), Lemma 6, section 8 and
  Lemma 8. **Read.** The `C*` row = the `H` row, the `O(p^12)` quadratic term, and Lemma 8's
  reconciliation of "the frozen part" with this leaf's O1 (8(b) the unweighted integral, 8(c) the
  weighted `T_frozen`).
- [h24-slow-row-correction-terms](h24-slow-row-correction-terms.md), sections 1 to 6. **Read.** The
  three means `m2 = 0`, `m3 = w^2 X Y1/32`, `m4 = 15(1 - 3 nu) X Y1/32`; the W-weight rule `W^(n-1)`;
  the sign of `w`.
- [r3-k4-cnew-definition](r3-k4-cnew-definition.md), sections 1 to 8. **Read.** `C*` is one rational
  function of `(|L|, H)`; the exact `dC* = -(rho + C*/H) dH`; `C* = C_new + R` with `R` of weight 12.
- [h4-k4-cnew-row4-v-completion](h4-k4-cnew-row4-v-completion.md), sections 1 to 4. **Read.** The
  `p^5 v` coefficient `Theta`, from the `c`-derivative route.
- Note 184, notes 52/95/100/101/104/105: **not read** this pass; nothing here rests on them.
- Bernstein's inequality and the geometric-series closed forms: **quoted** (standard); the steps are
  named J-Bernstein and J-geom. No outside paper. No float is used as proof.

## Joins that no program checks

- **J-mean.** `O0, F, G` of note 183 s3 are the `O(1)` coefficients of `d(X, Y1)/dtheta = nu p^4 (F, G)
  + E`, and the inner-eccentricity corrections are relative `O(p^2)`. Read from note 183 s3 and
  xy-drift-remainder s7. The program checks only the circle means.
- **J-kappa.** `kappa = c/(sigma p)` enters `F, G` only through `Omega`, which is linear in `c`, so the
  frame terms are `kappa O0 Y1`, `-kappa O0 X`. Read.
- **J-torque.** The `n`-th multipole contributes `mean[-W^(n-1) d_theta Phi_n]` to the rate (h24 join 1,
  note 183 s3). Read.
- **J-IBP.** The integration by parts in (4) and its boundary term `-2 nu (-mean F/3)`. Read; the
  algebra is checked.
- **J-parity.** The parity table's theorem for all `n` and its tail (its hand joins H1, H2). Read.
- **J-Bernstein.** Bernstein's inequality for real trigonometric polynomials. Quoted; used in the tail
  derivative bound.
- **J-geom.** The closed forms of `sum (1+k)^j t^k`. Quoted; the program re-checks them to order 40.
- **J-refine.** `dm/dchi = O(p^5)` (note 183 s2); `tau_rest = O(p^7)` now follows from the parity
  table (R1). Read.
- **J-norm.** The normal form of note 183 s1 and its derivative estimates. Read; this is `S_coords`.
- **J-freeze.** The within-circuit freezing of the frozen entries costs `O(p)` relative. Read.
- **J-drift.** That the frozen mean of `x y W` is zero and that the `5 nu X Y1/16` of (4) comes from
  the within-circuit drift (note 183 s3). Read; the frozen mean zero is machine-checked (O1).

## 1. The statement

**Coordinates.** Those of note 183 (1), (2): `p, K = 1 + gamma, nu, gamma, a0 = 3 gamma/(4 sqrt K)`,
`w = 5 delta_m/4`, `b = p^2 (u1 i + u2 g)`, `A = X f + Y1 g`, `phi = arg(X + i Y1)`,
`W = 1 + X x + Y1 y`, `x = cos theta`, `y = sin theta`. Section `theta = 0 mod 2 pi`. `D0` is the
increment between consecutive sections divided by `Delta = 2 pi a0 p^3`.

**The function.** `C*` is the formula `C` of note 183 s2 read in those coordinates:

    C* := (|L|^2 - 1 - rho^2 H^2)/(2 rho H),   v := (C* - sigma p)/p^2,   sigma = nu sqrt K/(2 gamma).

**Domain `B(d, V)`.** For `0 < d < 1/2` and `V > 0`: `0 < b0 <= -B/p^2 <= b1 < K/2` (the band of note
183 s1); `|u| <= K`; `d <= |A| <= 1 - d` (so `W >= d` on the circle and `phi` is defined); `|v| <= V`;
`0 < p <= p0(d, V)`.

**Lemma (h4-k4-cnew-cstar-rows34).** On `B(d, V)`, along the true flow in the coordinates of (1), with
`O(p^j)` a quantity bounded by `C(d, V) p^j`:

    D0 phi = p^2 v + O(p^3),                                          (row 3)
    D0 C*  = p^4 [ T(u1, u2, X, Y1) + O(p) ],                          (row 4)

    T(u1, u2, X, Y1) = 5 nu X Y1/16 + 15 (1 - 3 nu) X Y1/32 - w X u2/4,
    T(0, -w Y1/8, X, Y1) = Lambda X Y1,   Lambda = (15 - 35 nu + w^2)/32 >= 25/128.

The `O(p)` constant of row 4 is a function of `(d, V)`; its leading `v`-linear part is the displayed
`p v Theta`, `Theta = (2 gamma/sqrt K)(3X/8 - 1/4) Y1 != 0`. Row 3 needs `|A| >= d`. The two rows are
proved from the averaged potential; `R` never appears.

## 2. Row 3: `D0 phi = p^2 v + O(p^3)`, no use of `R`

**The rate.** `phi = arg(X + i Y1)`, so pointwise `d phi/dtheta = (X dY1 - Y1 dX)/|A|^2`,
`|A|^2 = X^2 + Y1^2`.

**The means.** The frame terms of `F, G` are `kappa O0 Y1`, `-kappa O0 X` (J-kappa). The program
(`the_means_of_F_and_G_with_frame_factor_kappa`) computes `mean F = (3/8)(1 - kappa) Y1`,
`mean G = -(3/8)(1 - kappa) X`; at `kappa = 1` both vanish. The whole `v`-dependence sits in `kappa`.

**The increment.** The circuit mean rate of `phi` is
`nu p^4 (X mean G - Y1 mean F)/|A|^2 = nu p^4 (3/8)(kappa - 1)` for every `A` with `|A| > 0` (program:
`row_three_leading_term_is_p_squared_v`), plus the circuit mean of the rest `E'` of
`d(X, Y1)/dtheta` (section 6) divided by `|A|^2 >= d^2`. One circuit is `2 pi` and
`Delta = 2 pi a0 p^3`; with `kappa - 1 = p v/sigma + O(p^2)` and `nu/(a0 sigma) = 8/3` (program:
`nu_over_a0_sigma_is_eight_thirds`),

    D0 phi = nu (3/8) p (kappa - 1)/a0 + O(p^6)/d^2 /Delta = p^2 v + O(p^3).                       (2.1)

The `O(p^3)` has two sources: the `O(p^2)` in `kappa - 1` (one further power of `p`; program:
`row_three_residual_is_O_p_cubed`), and `mean(E')/Delta` with `mean(E') = O(p^6)` (section 6). `R`
does not enter: `v` is read in the coordinates of (1), and (2.1) uses only `c`.

## 3. Row 4: the identity, the multipole means `T`, and the split into a frozen part and a drift

**The identity (no `R`).** `C*` is a function of `(|L|, H)` alone, and `dC*/dH = -(rho + C*/H)`
**exactly** (program: `dCstar_is_minus_rho_plus_Cstar_over_H_dH`). So
`D0 C* = -(rho + C*/H) D0 H + O(p^12)` with `rho + C*/H = rho(1 + O(p^2)) > 0`, and `D0 H` is the
section increment of the one scalar `H` under the true flow. No `R`, no `S-H`, no derivative of a
remainder. The `O(p^12)` is the quadratic term of the exact expansion
(`the_exact_expansion_of_Cstar_in_H`; sibling `cstar-section-increment` Lemma 1).

**`T` from the multipole means.** By the torque rule (J-torque), `D0 H = -(1/rho)` times the circle
mean of `-W^(n-1) d_theta Phi_n` summed over multipoles. The program checks the four contributions:
`n = 2` circular quadrupole `5 nu X Y1/16` (`the_circular_quadrupole_mean_is_five_nu_over_sixteen_X_Y1`);
`n = 3` octupole `-w X u2/4` general, `w^2 X Y1/32` on the graph
(`the_third_multipole_mean_is_minus_w_u2_X_over_four`); `n = 4` hexadecapole `15(1-3nu) X Y1/32`
(`the_fourth_multipole_mean_is_fifteen_one_minus_three_nu_over_thirtytwo`). Their sum is (program:
`T_is_the_sum_of_the_three_multipole_means`)

    T(u1, u2, X, Y1) = 5 nu X Y1/16 + 15 (1 - 3 nu) X Y1/32 - w X u2/4.                            (3.1)

On the graph `u2 = z = -w Y1/8`, `T(0, z, X, Y1) = Lambda X Y1`, `Lambda = (15 - 35 nu + w^2)/32`
(program: `T_on_the_graph_is_Lambda_X_Y1`). For `0 < nu <= 1/4`, `Lambda >= 25/128`, equality at
`nu = 1/4` (`Lambda_is_at_least_25_over_128_for_nu_at_most_one_quarter`,
`w_squared_is_25_over_16_times_one_minus_four_nu`).

**O1. `T` is not a function of the frozen averaged potential.** The frozen circle mean of `x y W`,
which is the whole `n = 2` quadrupole torque at `kappa = 1`, is exactly `0` (program:
`the_frozen_mean_of_the_quadrupole_torque_is_zero`; note 183 s3). So the frozen means of the multipole
torque give only

    T_frozen(u1, u2, X, Y1) = 15 (1 - 3 nu) X Y1/32 - w X u2/4,                                      (3.2)

and on the graph `T_frozen = Lambda_frozen X Y1`, `Lambda_frozen = (15 - 45 nu + w^2)/32`. The row
needs `T = T_frozen + 5 nu X Y1/16` (program: `T_splits_into_a_frozen_average_and_a_drift_term`;
`Lambda_frozen_is_below_the_drift_corrected_Lambda`, which checks `Lambda - Lambda_frozen = 5 nu/16`).
The `5 nu X Y1/16` is the within-circuit **drift** term of note 183 (4): it is produced by the
integration by parts of the change of `W` in a circuit, not by any frozen mean. Consequently the row
is **not** a function of the frozen averaged potential (program:
`the_row_needs_the_drift_not_only_the_frozen_mean`): with `nu X Y1 > 0` the deficit `5 nu X Y1/16` is
strictly positive and cannot be obtained from (3.2). At `nu = 1/4` the frozen constant is `15/128`,
below the required `25/128` (program: `the_frozen_constant_fails_the_barrier_threshold_at_nu_quarter`).
The drift term is controlled exactly by the pointwise first-order flow `(A1)/(A5)` [= the sources'
`B1` to `B5`, hand reads], which is what the residue `S_avg_row` names.

*Reconciliation with the sibling.* The sibling
[cstar-section-increment](h4-k4-cnew-cstar-section-increment.md) Lemma 8(b) says the frozen
**unweighted** within-circuit integral `∮ d_theta<Psi> dtheta` is zero, because it is an exact
derivative over a period. That is a different integral from the **weighted** multipole torque means
here: the sibling's Lemma 8(c) (written to reconcile with this leaf, read this session) states the
frozen weighted means give `T_frozen` and the deficit is exactly `5 nu X Y1/16`, which is this
section's O1. Both statements hold; `T_frozen` in (3.2) is the statement to use for `T`, and any
reader meeting "the frozen part" in either leaf should read it as the weighted means of (3.2), not
as the unweighted integral of Lemma 8(b).

**The remainder.** `D0 C* = p^4 [T + O(p)]`. The `O(p)` bound (so `O(p^5)` absolute) is a ledger of
named pieces (section 9): the `v`-linear term `p v Theta` (section 4, `O(p^5)` times `V`); the
multipole tail `n >= 5` (`O(p^6)`, section 5); the within-circuit scale-factor, tilt and `u`-deviation
corrections (`O(p^5)` or smaller, section 7); the true-vs-averaged discrepancy (`O(p^6)`, section 8).
All are inside `p^4 O(p) = p^5`. The program checks the exponents
(`every_named_row_four_remainder_is_inside_p_five`).

## 4. The `v`-linear part, and O2: the row cannot improve past `O(p)`

The `v`-dependence is `kappa = 1 + p v/sigma + O(p^2)`. Row 3 gives `p^2 v` through (2.1). Row 4 gets
the frame contributions to term (4) and its integration-by-parts boundary; the program computes

    -2 nu mean(x y W kappa O0 + x^3 F/3 - y^3 G/3) = nu X Y1 (3 kappa/8 - 1/16),
    boundary = -2 nu (-mean F/3) = (nu/4)(1 - kappa) Y1.

Subtracting the `kappa = 1` value `5 nu X Y1/16` leaves (program:
`the_v_linear_part_of_row_four_is_p_v_Theta`)

    nu (kappa - 1)(3X/8 - 1/4) Y1 = p v (2 gamma/sqrt K)(3X/8 - 1/4) Y1 =: p v Theta(X, Y1).         (4.1)

**O2.** `Theta` is not identically zero (program:
`Theta_is_nonzero_so_the_row_cannot_improve_past_O_p`): at `X = 0, Y1 = 1/2` it is `-gamma/(4 sqrt K)`.
So the deficit of the row from `p^4 T` is, at the displayed order, exactly `p^5 v Theta`, which is
nonzero whenever `v != 0` on that open set. Hence the row cannot be strengthened to
`p^4 [T + O(p^2)]`; its relative remainder is genuinely `O(p)`. For `|v| <= V` (program:
`the_v_part_is_inside_O_p_only_for_bounded_v`), `|p v Theta| <= p V max|Theta|`, so the `O(p)`
constant is at least linear in `V` and is **not** `o(V)`. On `|c| <= c_bar p` alone `|v|` may be of
size `1/p` and `p v Theta` is of order one, the same order as `T`; the domain `B(d, V)` bounds `|v|`.
The dependence on `d` is through `W >= d` and `|A| >= d`.

## 5. S1: the multipole tail is `O(p^6)` (hand-bounded, not cited)

**Claim.** On `B(d, V)`, the multipoles `n >= 5` contribute at most `C(d,V) p^6` to `D0 C*`, inside the
claimed `p^5` remainder; in row 3 they contribute at most `C p^6` to the circuit mean rate, i.e.
`O(p^3)` after dividing by `Delta`.

**Order count (checked).** The term `(n, j)` of the inner-averaged multipole potential is of relative
order `2(n + j - 2)` on the scale `c_2/R^3`, with `0 <= j <= n` and `j = n mod 2` (parity table,
theorem and s4; J-parity). Hence `n + j` is even and the order is a multiple of 4 (program:
`multipole_orders_are_multiples_of_four`). The terms of relative order at most `p^4` are exactly
`(2,0), (2,2), (3,1), (4,0)` (`the_p4_multipole_terms_are_exactly_the_four`). Every `n >= 5` has order
at least 8 (`the_n_ge_5_tail_is_inside_the_p_five_remainder`).

**The tail bound.** The parity table gives no order `p^1, p^2, p^3, p^5, p^6, p^7`, so nothing lies
between `p^4` and `p^8`. The crude geometric tail bound of
[multipole-tail-bound](r2-g5-multipole-tail-bound.md) then suffices: with
`t = rho*/R <= rho* p^2/R0 <= 1/2` on `B(d, V)` (there `R = Q/W >= p^-2/2`, `rho* <= 5/2` for
`p <= p0`),

    |d_theta^j V_{>=M}| <= nu R^-3 rho*^2 c_j M^j t^(M-2),   c_0 = 2, c_1 = 4, c_2 = 12

(its Steps 1 to 6; the closed forms at `t <= 1/2` are bounded by `2, 4, 12`, which the program
re-checks: `the_geometric_tail_sum_is_bounded`). At `M = 5` this is `O(p^6)`, and `p^6 <= p^5` for
`p <= 1`.

**From the potential tail to `D0 C*`.** The torque is `d_theta` of the same terms with the weight
`W^(n-1)` (J-torque); the weight only changes `rho*` to `rho* Wmax`, the same geometric count. So the
`n >= 5` share of `D0 C*` is `O(p^6)`, and its share of the row-3 rate is `O(p^6)`, i.e. `O(p^3)` in
`D0 phi`. Two steps here are hand steps: from the potential tail to the torque tail (the "hand sketch"
paragraph of the tail-bound leaf s1, whose weights `W^(n-1)` and time measure are read from note 183),
and the angle derivative of the tail (the parity table's H2, Cauchy on `G_n` in `N`, not written out).
The remaining reads are J-Bernstein and J-parity.

## 6. J-row3 (R1): the rest `E'` has circuit mean `O(p^6)`

**Decomposition.** [xy-drift-remainder](r2-g5-xy-drift-remainder.md) s7 gives
`d(X, Y1)/dtheta = nu p^4 (F, G) + E` with `E = E_S + E_c + E_Om + E_rest`, where `E_S` (scale `S~-1`),
`E_c` (tilt `c^2`), `E_rest` (`L[a_rest]`) are `O(p^6)`, and `E_Om = (Omega/(1 - Omega) - nu p^4 O0)
(Y1, -X)` is `O(p^5)` with the visible `v` term `-2 a0 v p^5 W x^2 (Y1, -X)`. Keeping the `kappa` part
of the frame rate in `F, G` and subtracting the visible `v` term,

    E' = E_S + E_c + E_rest + E'_Om,   E'_Om := (Omega/(1 - Omega) - kappa nu p^4 O0)(Y1, -X).

**The `1/(1 - Omega)` is dropped at `O(p^8)`.** `Omega = O(p^4)` (note 183 s2: `Omega = -2 a0 p^3 c W x^2
+ O(p^6)` with `c = O(p)`), so `Omega/(1 - Omega) = Omega + Omega^2/(1 - Omega) = Omega + O(p^8)`
(program: `the_om_quotient_tail_is_O_p_eight`). Up to that `O(p^8)`, `E'_Om = (Omega - kappa nu p^4
O0)(Y1, -X)`, which is the quantity analysed below; the `O(p^8)` is far inside the `O(p^6)` target, so
writing `E'_Om` in the second form is exact at the order that matters.

**The visible term cancels (checked).** With `2 a0 sigma = 3 nu/4` the visible `v` part of `Omega` and
the `(kappa-1) nu p^4 O0` frame excess are equal (program: `E_prime_is_the_sum_of_four_parts`).

**The size of `E'_Om` — R1.** What survives is `Omega - kappa nu p^4 O0`. Note 183 s2 gives
`Omega = -2 a0 p^3 c W x^2 + O(p^6)`, and its non-circular part is `tau_rest` (the torque of the
`n >= 3` multipoles) plus `c g.dm`. Now:

- `tau_rest = O(p^7)`: the `n >= 3` multipole torque is relative `p^4` to the ring torque
  (`tau_ring = O(p^3)`), which is the parity table's content; this is what xy-drift-remainder s8
  records ("the octupole part is `p^7` by the parity table") and it agrees with note 183 s2.
- `c g.dm = O(p^6)`: `dm/dchi = O(p^5)` (note 183 s2, the one remaining read) and `c = O(p)`.

So `Omega - kappa nu p^4 O0 = O(p^6)`, and `E'_Om = O(p^6)`. With `E_S, E_c, E_rest = O(p^6)`,
`E' = O(p^6)` pointwise, `mean(E') = O(p^6)`, and `mean(E')/Delta = O(p^3)` in `D0 phi`, inside the
row-3 remainder. This is J-row3. Its order arithmetic is checked (program:
`J_row3_reduces_to_the_parity_table_and_one_read`, `mean_of_E_prime_is_O_p_six`). **Residue of R1:
the parity table (proved) plus the single read `dm/dchi = O(p^5)`.**

## 7. S3, S4, S5: the within-circuit corrections

The scale factors `H, C, l`, the `Q`-powers `(p^2 Q)^(-3/2)` and `1/(1 - Omega)` are exact smooth
functions of the state. [scale-factors-frozen](r2-g5-scale-factors-frozen.md) s3 to s5 shows, with a
Taylor expansion and integral remainder, that their contribution is `O(p^6)` after the exact
`int P' P = 0`, and that the `O(p^5)` of its conclusion comes **only** from the pointwise remainders
`rho_X, rho_Y` of `(A1)` and `rho_Omega` of `(A5)`. Those are the estimates `|X' - nu p^4 F|`,
`|Y1' - nu p^4 G| <= M p^5` and `Omega = nu p^4 O0 + r_Omega`, `|r_Omega| <= M p^5`, proved in
[xy-drift-remainder](r2-g5-xy-drift-remainder.md) given its `B1` to `B5` (read from note 183 s2).
They are **pointwise**, not a section-map comparison, so S3 is exact algebra given `B1` to `B5`, and is
*independent of* `S_avg_row`.

The tilt is ledger S4: `c` enters the `p^4` terms only through `l^2 = 1 - c^2` (relative `O(p^2)`) and
the additive `-11 c u1 w Y1/4` (`O(p)`). The `u`-deviation is ledger S5: `T` is affine in `u2` with
slope `-w X/4` and has no `u1`, so a deviation `u2 = O(p)` moves `T` by `O(p)`, hence `D0 C*` by
`O(p^5)`. **This `O(p^5)` is inside the allowed `p^4 O(p) = p^5`; the earlier pass's table called
section 7's pieces `O(p^6)`, which is too strong for the `u`-deviation — its correct size is
`O(p^5)`, still inside the row.** Both are exact polynomial counts, read.

## 8. S2 and S7a: the true-vs-averaged discrepancy is `O(p^6)`

The row above is for the flow of `E0 = H0 + rho B - <Psi>`. The true flow in the coordinates (1) has
`E = E0 + N` with `N = p^12 D + O(p^n)` (`S_coords`). [second-order-averaging](r2-g5-second-order-averaging.md)
s5 bounds `N`'s share of `D0 C`: direct share `|D0 C|_N <= Gamma p^6`,
`Gamma = 6 kappa_theta C_N/(a0 c_chi d)` (its Step 1, from `Q1` to `Q7` and `J-rate`); trajectory term
`O(p^9)` (its Step 2); section shift `O(p^10)` (its Step 4, `J-shift`). Each is `<= p^5`. By the exact
identity of s3 the same factor `-(rho + C*/H) = O(1)` multiplies the `H`-difference, so the discrepancy
of `D0 C*` is inherited from that of `D0 H` and is `O(p^6)`. That is `S2` and `S7a`. It is a hand
estimate from named hypotheses (`Q1` to `Q7` = h21's J2, J3): tubes invariant under the circle action;
bracket constants; `|Psi| <= a p^6`; the `rho B` field of size `p^3`; `dH/dt = d_theta F/rho`, one
circuit of `chi`-length at most `3 pi`, `dchi/dt >= c_chi p^3`; the band inside `T0 - 7d`; the `w`-field
Lipschitz with constant `l p^3`.

## 9. The residue ledger

| Name | What it stands for | Where it stands | Status |
|---|---|---|---|
| S1_tail | the multipole tail `n >= 5` is `O(p^6)` in `D0 C*` | s5, hand | **bounded**; reads J-parity, J-Bernstein, J-torque |
| J_row3 | the rest `E'` of `d(X,Y1)/dtheta` has circuit mean `O(p^6)` | s6, hand (R1) | **bounded**; = parity table + the one read `dm/dchi = O(p^5)` |
| S_avg_row | for the flow of `E0`, `D0 H = -p^4 [T/rho + O(p)]` | s3, s5, s7 | reduced to S1_tail, S3/S4/S5 and the means; NOT a function of the frozen potential (O1) |
| S_disc | true-vs-`E0` discrepancy of `D0 C*` is `O(p^6) <= p^5` | s8 | hand estimate; hypotheses `Q1`-`Q7`, `J-rate`, `J-shift` (h21 J2, J3) |
| S_coords | the normal form (1) of note 183 s1 exists | s8 | **read** from note 183 s1 |
| B_d_V | the domain and the constancy of the `O`-constants | s1 | **read** from note 183 s1 |

`S1_tail` and `J_row3` are program sorries only because chemlean has no analysis; their hand proofs
are complete modulo the named reads. `S_avg_row` is not independent: it is the multipole means plus
S1_tail plus S3/S4/S5. **But O1 is new: S_avg_row is not a function of the frozen averaged potential
(section 3), so it cannot be discharged by any computation on the frozen means alone; it needs the
pointwise first-order flow, i.e. `(A1)/(A5)` = `B1`-`B5`.** The genuinely open inputs are S_disc's
hypotheses (h21's J2, J3), the read S_coords, the drift leaf's `B1` to `B5`, and the reads J-parity,
J-Bernstein, J-geom, J-torque, J-refine, J-drift, J-freeze.

## 10. Why the lemma cannot be closed from its own resources (precise obstruction)

The obstruction is a chain of three machine-checked or read facts.

1. **Row 4 is exactly the scalar `H` row (E1).** `dC*/dH = -(rho + C*/H)` is exact at fixed `|L|`
   (`dCstar_is_minus_rho_plus_Cstar_over_H_dH`), and `rho + C*/H = rho(1 + O(p^2))` is bounded above
   and below by `p`-independent constants. So `D0 C* = p^4 [T + O(p)]` iff
   `D0 H = -p^4 [T/rho + O(p)]`: the forward direction is checked here
   (`the_row_for_Cstar_is_the_row_for_H_times_one_plus_O_p_squared`) and the reverse in the sibling
   [cstar-section-increment](h4-k4-cnew-cstar-section-increment.md) Lemma 6. There is no route to the
   `C*` row that does not control `D0 H`.
2. **`T` needs the drift, not the frozen potential (O1).** The frozen means give `T_frozen` (3.2), which
   lacks `5 nu X Y1/16`; the frozen mean of the quadrupole torque is `0`. So the row is not algebraic
   in the averaged potential; it needs the first-order flow `(A1)/(A5)`.
3. **`D0 H` for the true flow needs the averaging bridge.** `D0 H` for `E0` is note 183's computation
   (`S_avg_row`); the true-vs-`E0` difference is `S_disc = O(p^6)`, whose hypotheses `Q1`-`Q7` are
   h21's open items. Neither piece is an algebraic consequence of `(1)`'s data.

So, given the model, **row 4 of the lemma is exactly a first-order averaging theorem about the scalar
`H` under the first-return map `Phi`** (row 3 is separate: it follows from the means plus J-row3), and
it is not provable from the exact data (the identity, the multipole means, the multipole parity table)
alone. This is the same obstruction the sibling
[cstar-section-increment](h4-k4-cnew-cstar-section-increment.md) Lemma 6 records, now with the two
extra machine-checked facts O1 (the frozen-mean deficit is exactly `5 nu X Y1/16`) and O2 (the
remainder cannot improve past `O(p)`).

## 11. What this gives the parent (k4-cnew) and H3, H4

- **Parent.** This is the `C*`-form of the rows with constants on `B(d,V)`, with `T` and `Lambda`
  pinned and the `p^5 v` coefficient identified. H3 and H4 need rows 3 and 4 for `C*`; they inherit
  `S_disc`'s hypotheses, `S_coords`, and `B_d_V`, and must say "for `|v| <= V`, constants depending on
  `V`", and "in `C*`".
- **H3 and H4.** Row 4 gives `D0 v = p^2 [T + O(p)]` (program: `D0_of_v_is_D0_of_Cstar_over_p_squared`);
  on the graph `T = Lambda X Y1` with `Lambda >= 25/128`. The parent uses only the size
  `|D0 C*| <= M1 p^4`, which is the `B(d,V)` statement. O1 warns a citer: the constant `Lambda` above
  `Lambda_frozen` is not a formality — omitting the drift gives `15/128 < 25/128` at `nu = 1/4`.
- The row is the same estimate as the `H` row (section 10), so any leaf that closes the `H` row closes
  the `C*` row and conversely.

## Checks

`uv run chemlean three_bodies/leaves/h4-k4-cnew-cstar-rows34.chem.py`: "not finished (43 theorems;
resting 6 on sorry, 22 on assumptions)", exit 0, no false theorem. `--sorries` lists exactly
`S1_tail_the_multipole_tail_is_O_p_six_in_D0_Cstar` (line 673),
`J_row3_the_circuit_mean_of_the_rest_is_O_p_six` (687),
`S_avg_row_the_row_for_the_mean_hamiltonian_flow` (703),
`S_disc_the_true_versus_averaged_discrepancy_is_O_p_six` (719),
`S_coords_the_normal_form_gives_the_coordinates` (732), `B_d_V_the_domain_constants` (746).
`uv run ruff format --check` on the program passes; `uv run ruff check` reports 79 findings (72 `E501`
long lines, 4 `RUF059` unused unpacks, 3 `SIM300` register-style comparisons), the classes shared with
the neighbouring `r3-k4-cnew-*.chem.py` programs (the whole worktree is not ruff-clean: `ruff check .`
reports about 9800 findings). The full test suite and
`--sorries` on `general_theorem.chem.py` were **not** run, as instructed; this leaf edits no file that
program imports. No float run was used. Only the two assigned files were written; no commit made.
