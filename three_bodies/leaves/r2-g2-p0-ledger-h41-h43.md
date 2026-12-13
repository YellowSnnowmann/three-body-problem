# r2: one ledger p0(d) for the smallness conditions in H41 to H43

Lemma `r2-g2-p0-ledger-h41-h43` (serves G2-H41chart, kind computation). Round 2, second attack.
Program: [r2-g2-p0-ledger-h41-h43.chem.py](r2-g2-p0-ledger-h41-h43.chem.py).

**Status: reduced.** This is sharper than the first attempt. Every exponent that can be shown is at
most `1/4`. The ledger gives `p0(d) = c d^(1/4)`, given five named sorries. Each sorry is an
explicit statement with its own exponent bound.

The first attempt's answer `e = 5/8` is **withdrawn as a bottleneck**. It is the price of the chart
`T = t/p^12` only. With `T = t/ell`, where `ell = c p^12 d^(5/2)`, the graph transform needs no
power of `d` (section 3). The unknown `beta` of the first attempt splits in two. One part is
removed: the Cartesian normal form can be built on a tube whose width does not depend on `d`
(section 4). The other part is the named sorry CL-fixed.

## Joins made by reading, and sources

Sources and what I did with them:

* [h41-section-chart-uniform.md](h41-section-chart-uniform.md), sections 3 and 5: **read** in round 1.
  It gives entry (i). Not reopened this round.
* [h43-herman-normal-form.md](h43-herman-normal-form.md), [h43-herman-hypotheses-and-separation.md](h43-herman-hypotheses-and-separation.md):
  **read** in round 1. They give entries (ii) and (iii). Herman's theorem: statement only, as quoted
  there from arXiv:1507.02050 section 3.6. The proof is **not read**. Nothing here depends on it
  beyond the threshold `1/4`.
* [h41-graph-transform-gap.md](h41-graph-transform-gap.md), sections 1 and 5: **read** (lines 40 to 70
  reopened). [r2-g2-graph-transform-d-dependent-constants.md](r2-g2-graph-transform-d-dependent-constants.md):
  **read in full**. Its margins M2 to M5 are used as stated.
* [h42-area-density-and-crossing.md](h42-area-density-and-crossing.md): J1 to J7 **read** in round 1. It gives entry (iv).
* [r2-g2-corrected-interface-contract.md](r2-g2-corrected-interface-contract.md): **read in full**.
  I used C0_return_time, the band `[d, 6d]` with `m_d` at `6d`, and its section 4 (CL_triangular).
* [r2-g2-scaled-secular-d-powers.md](r2-g2-scaled-secular-d-powers.md): **read in full**. I used the
  relative twist error `p^4/d`. That is float evidence there, not proof.
* [r2-g1-h21-data-exact-weights.md](r2-g1-h21-data-exact-weights.md): sections 1 to 6 **read**.
  Section 4 below corrects how its constants are chosen.
* [r2-g1-h21-induction-and-p-analyticity.md](r2-g1-h21-induction-and-p-analyticity.md): section 0 (data
  D1 to D4) **read**. Its proof is **not reread**. I use its conclusion as it states it.
* [r2-g2-normal-form-domain-contains-arc.md](r2-g2-normal-form-domain-contains-arc.md): sections 0 to 4
  **read** (N0, the set K, Lemma A).
* [r2-g2-arc-field-bounds-chi-clock.md](r2-g2-arc-field-bounds-chi-clock.md), [r2-g2-joint-regime-d-equals-p-to-s.md](r2-g2-joint-regime-d-equals-p-to-s.md):
  **only the first 60 lines were read.** Nothing here rests on them.
* [Note 184](../notes/184-b-polar-band.md), section 3 (lines 160 to 300): **read**. Note 183 line 98
  (`Delta = 2 pi a0 p^3`) and line 227 (`Lambda > 0`): **read**. I did not rederive either note.
* Note 185 (5), (6): **read in round 1, not rederived.** Nothing here rests on them.
* Cauchy estimates, Faa di Bruno: standard, **not looked up**.

Joins that no program checks:

* **L1.** Each condition is copied as the leaf writes it. I did not recheck the leaf's own proof of it.
* **L2.** The form of the map in note 184 section 3. The `lambda` shift is `omega = p^-3 W(t, z)`. The
  slow eigenvalue is `1 - Delta p^2 (sqrt(Lambda) e(t) + o(1))`, with `Delta = 2 pi a0 p^3`. D is
  diagonal with `t`-smooth entries. The `y` variable is the displacement in the eigenbasis divided by
  the same scale as `T`.
* **L3.** The J4 constraint count of section 6 is by dimension. It is a derivation from the note text,
  not a quotation.
* **L4.** The hand argument of section 4. The chem file checks its two inequalities. It does not check
  the induction that uses them.

Named sorries in the program (`--sorries` lists all five):
**S-cart** (section 4), **CL-fixed** (section 5), **TWIST-ERR** (entry ii-b), **K-unif** (`kappa`),
**P-free** (eigenbasis and y-row). Round 1's L4 sorry and its S-upper sorry are no longer used.
TWIST-ERR covers both readings, and the `ell` chart does not need S-upper.

Notation. `d = s^2`, `s > 0`, `d <= 1`, `24 d <= rho K`. The band is `t in [d, 6d]`, as corrected in the contract leaf.
`m_d = min |Omega0'| ~ d^(-5/2)`, `M_d = max |Omega0'|`, and `M_d/m_d = 6^(5/2)` exactly
(`the_ratio_of_the_twist_derivative_on_the_band_is_a_pure_number`).
**Exponent convention.** `p0(d) = c d^e`. A larger `e` is a stricter condition when `d < 1`. The ledger
exponent is the **maximum** over the entries.

## 1. The answer

| # | Condition | Where | Exponent `e` | Status |
|---|---|---|---|---|
| 0 | `p <= 1/5`, `p <= p1`, `p <= p2`, `p <= 5 rho sqrt(K)/11`, `C_Omega p^3 <= 1/2` | h41-section-chart-uniform 252 | 0 | masses only, read |
| i | `2 C_B p^4 <= d` | h41-section-chart-uniform 240, 253, 254 | **1/4** | shown (chem), two routes |
| ii-a | `p^3 <= mu d / 8` | h43-herman-normal-form 113 | -1/2 | shown (chem), vacuous |
| ii-b | `abs(a' + b_t - Omega0') <= m_d/4` | h43-herman-normal-form 101 | 1/4 or 0 | shown given TWIST-ERR |
| ii-c | `abs(r) <= 11/10`, `abs(b_t) <= m_d/4`: `C p^(N-a) d^(-b) <= 1/10` | h43-herman-normal-form 108 | `b/(N-a)` | given S-cart, CL-fixed |
| iii | `norm(phi)_{C^4} <= 1/4` | h42 58; h43-herman-hyp 148, 182 | `b/(N-a)` | given S-cart, CL-fixed |
| iv-a | `p <= 1/10` | h42-area-density 188 | 0 | shown (chem) |
| iv-b | `K_n p^n <= 1/10`, `n, J >= 5c + 6 + m`, J4 inverse `p^(-c) d^(-c')` | h42-area-density 40, 167 | `b/(N-a)` | given S-cart, CL-fixed |
| v | graph transform M2: `300 E <= kp/8` | graph-transform-gap 303; r2 graph-transform M2 | 5/8 in `T = t/p^12`; **0** in `T = t/ell` | shown (chem) given P-free |
| v' | M3, M4, the y-row of A2, in `T = t/ell` | r2 graph-transform M3, M4 | 0 | shown (chem) given P-free |
| v'' | M5 and the way back to `t` (`ell^-5`) | r2 graph-transform M5, section 4 | `b/(N-a)` | fixed powers, absorbed by `N` |
| vi | `kappa`: the `o(1)` of the slow eigenvalue | note 184 line 223 | `e_kappa <= 1/4` | K-unif |
| vii | comparison over one return | contract section 4 | `e_cmp <= 1/4` | CL-fixed |

**Answer.**

    e = max( 0, 1/4, -1/2, 1/4, 0, e_kappa, e_cmp, b_fix/(N - a_fix) ) = 1/4,
    p0(d) = c d^(1/4),

given the five sorries and an order `N >= a_fix + 4 b_fix`
(`the_order_that_makes_beta_at_most_one_quarter`,
`the_ledger_exponent_is_one_quarter_given_the_named_entries`).

The largest **shown** entries are (i) and (ii-b) under the `p^4/d` reading. They have the same origin:
the drift of `rho B` (or of the direction of `A`) is `O(p^4)` relative to a margin of size `d`.

**The check the task asked for.** "The `d^(1/4)` from (i) is dominated by (ii), so H41's `p0` is not
the bottleneck." This is false, for two reasons. First, (ii-a) is vacuous: its exponent is `-1/2`
(section 2). Second, in round 1, (i) was dominated by (v). That held only in the `p^12` chart. In the
`ell` chart, (v) is vacuous. So **H41's `(B)`, with `d^(1/4)`, is the bottleneck among the shown
entries.** It is tied with the twist sign (ii-b) if the `p^4/d` reading is right. Neither is shown to
be needed. Both are sufficient conditions from crude estimates. (i) was rederived independently
from the drift of the binding (`entry_i_rederived_from_the_binding_drift`): `C_B p^6 <= d p^2 / 2` is
the same condition as `2 C_B p^4 <= d`.

## 2. Entry (ii): the premise `d^(7/6)` is wrong (kept from round 1)

`delta = 4 p^3/mu <= d/2` reads `p^3 <= mu d / 8`, with `mu = m_d / 2`. Here `m_d` is the **smallest**
value of `|Omega0'| = (3/2) K (rho/2)^(3/2) t^(-5/2)` on the band, taken at the top end of the band.
So `m_d ~ d^(-5/2)` is **large**. Then `mu d / 8 ~ d^(-3/2)` and `p <= c d^(-1/2)`. That is exponent
`-1/2`, and it is vacuous for `d <= 1`
(`entry_ii_the_strip_window_bound_grows_as_d_shrinks`, `entry_ii_the_bound_is_met_once_p_s_is_below_a_constant`).
The `d^(7/6)` comes from reading `m_d ~ d^(+5/2)`. Where the top end of the band sits, `5d` or `6d`
(contract leaf, item 2), changes only the constant.

**(ii-b) without note 185.** The sign condition `abs(a' + b_t - Omega0') <= m_d/4` needs a relative
error of `Omega0'` below `(1/4) m_d/M_d = 6^(-5/2)/4`. Round 1 used note 185 (5), relative error
`c p^4`, which gives exponent 0. The scaled-secular leaf found `p^4/d` at a generic `phi` (float
evidence). The contract leaf states the target as `C (p + p^4/d)`. I state it as one sorry,
**TWIST-ERR**: `|W - 2 pi Omega0|` and its first `t`-derivative are at most `C (p + p^4/d)` times
`Omega0` and `Omega0'`, with `C` free of `d`. Given that, the condition holds when
`8 C Q p <= 1` and `8 C Q p^4 <= d`, with `Q = 6^(5/2)`
(`entry_ii_b_the_twist_sign_needs_at_most_a_fourth_root`). The exponent is `1/4`. If note 185 is right,
it is 0. **So (ii-b) is at most 1/4 in both readings.** The disagreement between the two readings no
longer matters to the ledger.

## 3. Entry (v): the graph transform needs no power of d in the right chart

**The `p^12` chart (round 1, kept as a fact).** With `T = t/p^12` the `lambda`-row of `F - id` has
`T`-derivative `p^12 omega_t = p^9 W_t`, and `|W_t| >= mu ~ d^(-5/2)`. So the A2 constant is
`C >= mu`, and A6 (or M2 of the r2 graph-transform leaf, with `a3 = 0` and `b2 = 5/2`) needs
`p^4 <= c d^(5/2)`, which is exponent `5/8`
(`entry_v_in_the_p12_chart_the_constant_is_at_least_the_twist`,
`entry_v_in_the_p12_chart_a6_gives_p_to_the_fourth_below_d_to_the_five_halves`). The contract leaf
(F4) finds the same.

**The missing idea: scale `T` with `d`.** Nothing in the graph transform fixes the scale `p^12`. The
leaf's own remark is that the size of the shift `omega ~ p^-3` "is fine". Only its **derivative**
enters, through Lemma A (factor `1 + 300 e`) and through margin M2. So take

    T = t / ell,    y = (displacement in the eigenbasis) / ell,    ell = c p^12 d^(5/2),

with `c <= 1` a mass constant. Check each hypothesis of the r2 graph-transform leaf in this chart.

* **A2, order 1, `T`-row.** `ell * omega_t = c p^12 d^(5/2) p^-3 W_t <= c A p^9`, where
  `|W_t| <= A d^(-5/2)` on the band (TWIST-ERR with one derivative, plus `Omega0'`). So `b2 = 0`
  (`entry_v_the_ell_chart_shear_is_free_of_d`).
* **A2, order `k >= 2`.** `ell^k p^-3 d^(-3/2-k) = c^k p^(12k-3) d^(3(k-1)/2) <= c p^9` for
  `p, d, c <= 1` (`entry_v_the_ell_chart_second_order_is_below_the_first`, for `k = 2`; the general `k`
  is the same exponent count). The condition `p^12 <= d` that the `p^12` chart needed is not needed here.
* **A2, `y`-row.** `d_y F_lambda = ell p^-3 (d_z W) P`. Given **P-free** (`|P| <= C` and
  `|d_z (p^3 omega)| <= A d^(-5/2)`), this is at most `c A p^9` (`entry_v_the_ell_chart_y_row_is_free_of_d`).
  The contract leaf estimates `d_z(p^3 omega)` as `d^(-3/2)(p + p^4/d)`, which is inside this bound when `p^4 <= d`.
* **M2.** `E = C2 p^9` and `kp = kappa p^5`, so `2400 C2 p^4 <= kappa` is enough. That is exponent 0
  (`entry_v_the_ell_chart_margin_m2_is_free_of_d`).
* **A3 and M3.** The entries of D are `1 +- O(p^3)` and `1 +- O(p^5)`, smooth in `e(t)`, and `e' = -1/(rho K e)`
  is bounded. So `|d_t D| <= B p^3` and `ell B p^3 <= kappa p^5 / 8` once `8 c B <= kappa`
  (`entry_v_the_ell_chart_derivative_of_d_is_small`). That is exponent 0.
* **`kappa` itself.** `1 - e(t)^2 = 2t/(rho K) <= 12 d/(rho K) <= 1/2`, so `e(t) >= 1/sqrt(2)`
  (`the_slow_eccentricity_stays_above_one_over_root_two`). The slow rate `Delta p^2 sqrt(Lambda) e(t)`, with
  `Delta = 2 pi a0 p^3`, is at least `2 pi a0 sqrt(Lambda/2) p^5` at leading order. That is free of `d`,
  so **`a3 = 0`**. The r2 graph-transform leaf (section 5) left `a3` in `{0, 1}` and read `e(t) >= d`.
  That reading is wrong: `e(t)` is the eccentricity, close to 1. It is `1 - e` that is of order `d`. The
  `o(1)` in note 184's eigenvalue still has to be small. That is **K-unif**, entry (vi).
* **A4 and M4.** `r` is the part of the map that is nonlinear in the displacement, divided by `ell`.
  So its size is `ell` times the second `z`-derivatives of `Z`. The scaled-secular leaf (section 6 (i), given
  S-poly) has the slow rows free of `d` in `z`. So `r = O(ell p^3)` and M4 has exponent at most 0. This
  rests on S-poly of that leaf, which is not a sorry of this file. Here it is part of P-free.
* **A5, M5, and the way back.** `r(x, 0)` is the `O(p^N)` remainder divided by `ell`. That costs
  `d^(-5/2) p^(-12)` once. Going back to `t` costs `ell^-5 = c^-5 p^-60 d^(-25/2)`
  (`entry_v_the_way_back_to_t_costs_a_fixed_power`). Both are **fixed** powers, the same for every `N`.
  So they enter `b_fix` and `a_fix`, and a larger `N` absorbs them (section 5).

**Conclusion of section 3.** In the `ell` chart the graph transform contributes exponent 0, given
P-free and K-unif. The `5/8` of round 1 is an artefact of `T = t/p^12`. The leaves h41-graph-transform-gap
and r2-g2-graph-transform-d-dependent-constants should state the chart with `ell`. Otherwise every
downstream `p0` carries a `d^(5/8)` that no estimate needs.

## 4. Why `beta` has no slope in N: the Cartesian tube can be chosen free of d

**Where the slope comes from.** The contract and joint-regime leaves write the remainder as
`C_N d^(-B_N) p^N` with `B_N = b0 + b1 N`. If `b1 > 0`, the condition is `p < d^(b1)` for every `N`,
and `e >= b1`. The source of `b1 > 0` is the tube. The Lie steps of H21 use Cauchy estimates, one per
step. If the tube has width `w d`, then `n` steps cost about `(w d / n)^(-n)`. That is `b1 = 1` per step
(`a_tube_of_width_d_costs_a_power_of_d_per_lie_step`). The domain leaf asks for width `sigma0 d^s` (N0).
The data-exact-weights leaf chooses

    sigma0 = r0^2 / (24 R0),    t* = r0^2 / (16 Rq (R0 + sigma0 + Rq)),

where `R0` is an upper bound for `|Y'|`. On the band, `|Y'|` reaches about `4 rho K / d` at the outer
apocentre (domain leaf, Lemma A). So `R0 ~ 1/d` and `sigma0 ~ d`
(`the_old_tube_width_shrinks_like_d`). This choice is crude. `R0` enters only through an absolute
bound on a perturbation that is small **relative to `|y|^2`**.

**The relative bounds (hand, checked).** Let `y` be real with `|y| = Y >= r0`, let `|eta| <= sigma`, and
let `Y' = y + eta`.

* `|Y'.Y' - Y^2| <= 2 Y sigma + sigma^2 <= Y^2/8` once `sigma <= r0/17`, **for every `Y >= r0`**
  (`the_tube_bound_is_relative_to_the_point`). So `Re(Y'.Y') > 0` and `|Y'.Y'| >= (7/8) Y^2`.
* With `t* = r0^2 / (16 Rq (r0 + sigma + Rq))` and `|t| <= t*`, the cross term satisfies
  `|2 c t Y'.q + c^2 t^2 q.q| <= t Rq (2(Y + sigma) + Rq) <= Y^2/8` for every `Y >= r0`
  (`the_cross_term_bound_is_relative_to_the_point`). Divided by `|Y'.Y'| >= (7/8) Y^2`, this gives
  `|w_c| <= 1/7`, as in that leaf.

The rest of section 4 of data-exact-weights goes through word for word. The branch is principal, the
Schwarz step divides by `t^2`, and `|psi| <= 1.07 lambda/Y * 2.1/t*^2 <= M = 2.3 lambda/(r0 t*^2)`.
Now `r0`, `Rq`, `sigma0 = r0/17`, `t*` and `M` depend on the masses only. Take `r0 = 1/16`. This is the
outer pericentre bound `|Y'| >= 1/8 - delta` of the domain leaf. It follows from
`H >= sqrt(K)/(2p)` and holds for every `e < 1`. There is no `d` in it.

The other data of the induction leaf are D2 to D4. D2: `J' = |V'|^2/2 - K/|Y'|`, with
`|V'|^2 <= 2K/|Y'|` because `J' < 0`, so it is bounded on the tube by `C/r0`. D3: the bracket, which
has no constants. D4: the inner circle action, inner only. None of them involves `d`. So the induction
should give `Phi_n` and the remainder `Z_n` with `|Z_n| <= C_n |p|^n` on a tube of width `sigma_n`,
where `C_n` and `sigma_n` are **free of `d`**. This is **S-cart**. It is a sorry because the induction
leaf is itself proved-conditional, and I did not rerun its proof with these constants. Its statement
asks only for `Psi` holomorphic and bounded on a `p`-independent tube. That is exactly what is now
supplied.

**What S-cart buys.** The Hamiltonian normal form has `b1 = 0`. In it, `d` enters only after the
normal form. It enters through the chart to `(lambda, t, z)`: the margins of Lemma A of the domain leaf
are of order `d`, and the unit of `c` is of order `d`. It also enters through the return time
`~ p^-3 d^(-3/2)`, and through the change to the `ell` chart. Each of these costs a **fixed** power of `d`,
paid once per derivative and at most nine derivatives. None of them is paid once per Lie step.

The real set need not be cut to the band at all. K of the domain leaf has `tau in [d/4, 8d]`, and that
cut is where its `d`-margin comes from. It is needed for the chart, not for the normal form.

## 5. What is left of `beta`: the passage to the section

**CL-fixed** (named sorry). From the Cartesian normal form to the return map in `(lambda, t, z)`, in
`C^8`, the error is at most `C_N d^(-b_fix) p^(N - a_fix)`. Here `b_fix` and `a_fix` do not depend on
`N`, and the bound holds for `p <= c d^(e_cmp)` with `e_cmp <= 1/4`.

Given CL-fixed, each of (ii-c), (iii), (iv-b) and (v'') is a condition `C_N d^(-b) p^(N-a) <= const`
with `b` and `a` fixed. Its exponent is `b/(N-a)`, which is at most `1/4` once `N >= a + 4b`
(`a_fixed_d_power_gives_an_exponent_that_shrinks_with_the_order`,
`the_order_that_makes_beta_at_most_one_quarter`). The order of choices is: masses, then `d`, then
`J` and `M`, then `N` (large enough for this), then `p0(d)`. `N` does not depend on `d`, so
`p0(d) = c_N d^(1/4)` is a single power law.

The open part of CL-fixed is the comparison over one return. Gronwall in the `t` chart gives
`exp(C d^(-B'))`, which is not a power of `d` (domain leaf, item 3; contract leaf, section 4). The
contract leaf's CL_triangular sketch is the way out. In the chi clock, `(theta, t, z)` is driven by a
field with no `d`-power (arc-field-bounds: `b_k = 0` for the oscillating part, and scaled-secular:
`m = 0` for the slow rows). `lambda` is only driven and does not feed back. If that sketch holds, the
Gronwall factor is a mass constant and `e_cmp = 0`. I did not prove it. The bound `e_cmp <= 1/4` in the
sorry is the target the ledger needs, not a result.

**What would break the answer.** Any of these:
1. `e_cmp > 1/4`.
2. `e_kappa > 1/4`.
3. The induction needs a `d`-dependent tube for a reason other than the one in section 4. One candidate
   is the inner complexification D4. It is inner only, so I see no `d` in it.
4. The real outer set must be bounded, so that a sup over an unbounded tube fails. The bounds above are
   pointwise in `Y`, so I see no reason for this.

## 6. J4 of h42: the two missing constraints (from round 1, unchanged)

Phase space has dimension 12. Note 184 section 3 says: "use the section, fixed E, L and quotient by
rotations around L ... hold g fixed in space perpendicular to L". The constraints are the vector `L`
(3), `E` (1), the section (1) and the slice (1). That is 6, and `12 - 6 = 6 = dim(lambda, t, z in R^4)`.
The leaf names `|L| - L_0`, `theta_g`, `sigma` and `H' - E`. So **the two missing constraints are the
other two components of `L`**: the direction of `L` is fixed
(`entry_iv_the_two_missing_constraints_by_dimension_count`). The contract leaf says they are "not
recoverable". This count recovers them, as a derivation (L3) and not a quotation.

* `L = s + rho h` does not depend on the inner longitude. Note 183 section 1 says the normal form
  keeps `L` exactly. So J2's sentence "four constraint functions do not see `l`" should read **five**.
  The bound on `d_lambda W` is unchanged.
* Their rows in the 6 by 6 block of J4 have entries up to `p^-1` (through `h ~ sqrt(K)/p`). So the
  "inverse at most `p^(-c)`" must hold with them in. This is not shown. It stays J4, as read. For the
  ledger it is a fixed power `p^(-c) d^(-c')`, inside CL-fixed and entry (iv-b).
* Naming doubt. Note 183 uses `sigma` for a constant. So "`sigma`, the outer phase" in the leaf is
  probably the section function `theta`. Flagged for the J4 author.

## 7. What the downstream leaves should write

1. **H41 `(A)`**: `p <= p0(d) = c d^(1/4)`. The constant `c` depends on the masses and on the fixed
   order `N`. This holds given the five sorries.
2. **h41-graph-transform-gap and the r2 graph-transform leaf**: use `T = t/ell` and `y = displacement/ell`,
   with `ell = c p^12 d^(5/2)`. Then `b2 = b3 = 0` and `a3 = 0`. Their `e0` is then `max(1/4, b5'/(N-M-5))`,
   where `b5'` includes the fixed `ell` costs.
3. **r2-g1-h21-data-exact-weights**: replace `sigma0 = r0^2/(24 R0)` by `sigma0 = r0/17`, and replace
   `R0` in `t*` by `r0`. The constants are then free of the outer size. This is what makes `b1 = 0`.
4. **Every "for p small"** in h42 and h43 becomes "for `p <= p0(d)`", with this ledger cited.

## 8. Open, as smaller statements

* **S-cart**: rerun the induction leaf on the relative tube. Check that its Cauchy shrinkage uses
  only `sigma0`, `M` and `t*`.
* **CL-fixed**: the chi-clock comparison over one return, with a mass-constant Gronwall factor,
  and with chart costs that are fixed powers of `d`.
* **TWIST-ERR**: `C (p + p^4/d)` relative, with one `t`-derivative and `C` free of `d`. Contract
  C0_return_time. Scaled-secular E2 decides between `p^4` and `p^4/d`. The ledger does not care which.
* **K-unif**: the `o(1)` of the slow eigenvalue in note 184 is below `sqrt(Lambda)/4` for
  `p <= c d^(1/4)`. h332 makes its constants depend on `eps(d)` without saying how.
* **P-free**: the eigenbasis of note 184 has bounds free of `d` in `C^6`. The note says so
  ("uniformly as d decreases"), but that is read, not rederived. It also has
  `|d_z(p^3 omega)| <= A d^(-5/2)` and `r = O(ell p^3)` (scaled-secular S-poly).
* Herman: whether closeness `1/4` is enough. The proof is not read.

## 9. Checks run

    uv run chemlean three_bodies/leaves/r2-g2-p0-ledger-h41-h43.chem.py
    uv run chemlean --sorries three_bodies/leaves/r2-g2-p0-ledger-h41-h43.chem.py

The first prints "not finished (31 theorems; resting 6 on sorry, 26 on assumptions)". No claim fails.
The six are the five named sorries and the aggregate theorem. The second lists S-cart, CL-fixed,
TWIST-ERR, K-unif and P-free.

I did not run ruff, the test suite, or `--sorries` on `general_theorem.chem.py`, as the task said. No
other file was touched. No float run was used. Every number here is exact arithmetic or a read join.
