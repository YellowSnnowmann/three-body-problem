# h4: the `a > 0` rows and the arc variations at a zero of `G` (second pass)

Lemma `h4-k9-uc-a-positive-arc-variation-meromorphy` (serves k9-uc, the `U_b` case).
Program: [h4-k9-uc-a-positive-arc-variation-meromorphy.chem.py](h4-k9-uc-a-positive-arc-variation-meromorphy.chem.py)
(24 theorems, 3 named `sorry` steps; `uv run chemlean` says "not finished (24 theorems; resting 4 on
sorry, 18 on assumptions)" — the 4 are the three `sorry` steps plus the result that uses them — and
`--sorries` lists the three names; the 18 "assumptions" are the `given` blocks: the `U_b` hypotheses,
the nonzero denominators, the explicit examples. Both commands were run on this file only. `ruff check`
and `ruff format --check` pass.)

**Role.** The parent [h4-k9-uc-full-monodromy-module](h4-k9-uc-full-monodromy-module.md) defines the
monodromy module `V` of the second `p`-adic digit by four classes `(V1)-(V4)` and proves, via
`Lambda = ell_i o Mon_{u0}`, that the fixed logarithm `L_+` is not in `V`. This leaf is the row-by-row
proof of the two classes the r3 leaf left as sorries: **class (V3)**, the `a > 0` rows (r3 sec 8), and
**class (V4)**, the arc variations (its sec 6.3 item 4). The sibling
[h4-k9-uc-ub-boundary-and-a-positive](h4-k9-uc-ub-boundary-and-a-positive.md) §5 reaches the same
`a > 0` conclusion independently (Corollary 15).

**The literal lemma is refuted; the load-bearing replacement is proved-conditional, parked.** The task says the
time integrals of the `a > 0` factors `1/G_sigma`, `1/F_sigma` "introduce no branch at the zeros of
`G`, `F`". This is **false** on the bare shape (section 2): at a simple zero `u0` of `G` the `a = 1`
shapes `R/G_sigma`, `1/G_sigma` are simple poles, and their time integral `int shape (1+u^2)/a du` has
the nonzero residue `R(u0)/(a G'(u0))` — a genuine logarithm at `u0`. The sentence is true on the
*exact* term `G_sigma^(p-a) R^(-2p+2a-r)` (analytic at `u0`) and vacuous if no time integral occurs;
the parent uses the middle object (its class `(V1)`/`(V3)`, sec 3 there), where it is false.

The replacement the parent needs is that `ell_i(phi) = lim_{u->i} (u-i)^5 phi` kills every generator of
the second-digit identity except `L_+`. Writing `Mon_{u0}` for the monodromy about a zero `u0` of `G`
and `ell = Mon_{u0}/(2 pi i)` for the log-coefficient, the whole lemma reduces to

    ell( every generator of V other than L_+ )  has pole order <= 4 at u = +-i,

since `ell_i` reads exactly the order-five pole and vanishes on every pole of order `<= 4`; a pole of
order `>= 6` makes `ell_i` diverge, so it is not admissible either, and `(V5)` excludes every order
`>= 5` (it states `<= 4`). `L_+ = kappa_+ (log G - log G(0)) H_+` has `ell(L_+) = kappa_+ H_+`, of
order five at `u = i`, with `ell_i(H_+) = Dbar nl/4 != 0` (`ell_i_of_h_plus_is_dbar_nl_over_four`).

**This pass settles three things the first pass left open, and removes two of its reads.**

* **R. `R-conv` resolved.** The first pass left open whether two or more *nested* outer time integrals
  could defeat `ell_i`. They cannot (section 7): the log-coefficient of a `k`-fold convolution is
  `rho0 (T(u)-T(u0))^(k-1)/(k-1)!`, a power of the entire function `T(u) - T(u0)`, hence of pole order
  `0` at `u = i`. A nested integral never adds a pole at `u = i`
  (`the_k_fold_convolution_log_coefficient_is_a_power_of_the_time`,
  `ell_i_kills_every_entire_germ`).
* **L. The `a > 0` ledger is uniform in `a`.** At `u = +-i`, `R = rho*unit` with `rho -> 0`: the shapes
  `R/G_sigma`, `1/G_sigma`, `R^2/G_sigma^2`, `A_a = R^(2a-2)/G_sigma^a`,
  `B_a = B0(R^(2a-1)/G_sigma^a)` satisfy `rho^5 * shape -> 0` for **every** `a >= 1`
  (`the_a_positive_shapes_are_killed_by_ell_i_uniformly_in_a`). The largest pole order is `1` (only
  `B_1`). So the census `a <= 2` of the `s^3` band and the band bound `a <= 2/lambda` of note 130 are
  not used for the killing, and the boundary `n^2 = 1/2` is no exception
  (`the_minus_log_is_regular_at_a_zero_of_g`).
* **O. The one dangerous germ is exhibited.** A generator whose log-coefficient has a pole of order
  exactly `5` at `u = i` is *not* killed and *can* cancel the leading pole of `H_+`. The canonical such
  germ — a second-digit arc variation of the fixed `R^-5` leading shape — has `ell_i` value
  `4 (n+il)[dDbar (n+il) + 2 Dbar (dn + i dl)]/(2i)^5`, generically nonzero
  (`the_second_digit_arc_variation_germ_is_not_killed`; at `n = l = 3/5`, `Dbar = -1/18`, `dn = 1/7`,
  `dl = 2/11`, `dDbar = 0` it is `-5/1848 - i/3080 != 0`). So the isolation is **exactly equivalent** to
  the single statement `(V5)` of section 6: every non-leading generator has a log-coefficient of pole
  order `<= 4` at `u = +-i`. `(V5)` cannot be dropped, and it is the only arc-variation fact the
  argument uses.

The first pass's reads S3 (the arc variation is a data derivative of the Kepler flow) and S4 (its
valuation) are replaced by `(V5)` alone; its analysis read `S1` and its `a > 0` taxonomy read `S2`
remain. Strict closure is **no**: `S1` is analysis chemlean cannot carry, `S2` and `(V5)` are reads from
note 129 sec 7 and note 130 sec 2, and no second agent has checked the whole argument.

## Joins made by reading or by hand (no program checks them)

* **R1. Note 129 sec 7, read in full.** The `a > 0` rows of the wider band `s^3` are the four rows
  `(1,0,1,1,-1,1,1)`, `(2,0,1,1,-1,0,0)`, `(2,0,2,2,-2,0,0)`, `(2,1,1,2,-2,-1,0)` in the fields
  `(r,b,a,k,L-p,J0-j,loss)`. After extracting `G_sigma^p R^(-2p)` the remaining factors are
  `R/G_sigma`, `1/G_sigma`, `R^2/G_sigma^2`; every remaining bracket is `-B0 = -R^-1 d/du`; the last row
  needs a mean quadrupole and vanishes through first degree. The budget is
  `2r+b+a+2(L-p+b+a)+3 loss+d <= 6`; the enumeration of its survivors is exact
  (`the_wider_band_rows_from_the_budget`), the note's rules are read.
* **R2. Note 130 sec 2, read.** The `a > 0` rows are time derivatives of
  `B_a = B0(R^(2a-1)/G_sigma^a)` and `A_a = R^(2a-2)/G_sigma^a`, with scalar coefficients multiples of
  `(e.g_sigma)^p E_sigma^a` independent of `j`; the degree `a` is bounded independently of `p` for fixed
  `lambda` (`a <= 2/lambda`), **not** by `2`.
* **R3. Note 187 sec 2, read in full.** On an exact outer apsis the chart is
  `Y(u) = (1-u^2) N + 2u P`, `R = 1+u^2`, `aT = u+u^3/3`; the two signs of time are `u` and `-u`; the
  quadratics are `G = A(1-u^2)+2Ju` (plus sign) and `F = C(1-u^2)-2Du` (minus sign), with
  `A = N.g_+`, `C = N.g_-`, `J = P.g_+`, `D = P.g_-`, `g_+ = (1,-i,0)/2`, `g_- = (1,i,0)/2`. The minus
  branch is `F(u)` itself, not `F(-u)`. `U_b` is `N2 = 0`, `l^2 = n^2`, `nl != 0`, `N.N = P.P = 1`,
  `N.P = 0`.
* **R4. Note 128 sec 3, read.** `Y = B(1-U^2,2U)`, `R = B(1+U^2)`, `V = 2aB(-U,1)/(1+U^2)`,
  `D(U)-D(U0) = aT`; at the apsidal constant point `B = 1`, `U0 = 0`, so `dT/du = (1+u^2)/a`.
* **R5. Note 129 sec 4, 5 and r3 sec 6.1, read.** `B0` is the signed-time Kepler derivative; the `n`-th
  equation is the `n`-th signed-time derivative at the launch; `G_sigma^p R^(-2p)` is killed by `B0`
  modulo `p`, and `B0^m(G^p R^(-2p)) = p G^p R^(-2p) B0^m(log(G/R^2)) mod p^2`, so the first `p`-adic
  digit of a leading row is its shape and the second digit carries `ell * shape`.
* **R6. h77 join 3, read.** The weights on `U_b` are `A = C = N1/2`; the launch phase convention behind
  this was not checked by anyone (the sibling leaf's residual).
* **K4. r3-k9-uc-ub-order-eight-nine-rows sec 6.3 and h4-k9-uc-characteristic-zero-lift sec 6, read.**
  `a > 0` rows and arc variations at the lower orders enter the second digit as first-digit objects;
  data derivatives of `G_sigma^p` vanish mod `p`.
* **V5. Note 129 sec 7 arc-chase (read in full), load-bearing.** The arc variations at degree `lN`
  contribute constant multiples of `B0(R^-1)`, `1/G_sigma`, `B0(R/G_sigma)`, `R^2/G_sigma^2` —
  first-digit (rational) objects, of pole order `3, 0, 1, 0` at `u = i` — and **not** a second-digit
  (log-bearing) arc variation of the `R^-5` leading shape. This is the same valuation/quantifier-order
  statement as r3 sec 6.3 item 4.

Sources read this pass: notes 129 (full), 130 sec 1-2, 187 (full), 128 sec 1-3; leaves
`r3-k9-uc-ub-order-eight-nine-rows` (full), `r3-k9-uc-ub-order-ten-pole-not-in-span` (full),
`h4-k9-uc-full-monodromy-module` (full), `h4-k9-uc-characteristic-zero-lift` (full),
`h4-k9-uc-logarithm-descent-assembly` (sec 1-3), `h4-k9-uc-ub-boundary-and-a-positive` (full),
`h4-k9-uc-second-digit-fixed-part`, `CORE-H-k9-uc.md`, `LEAF_B.md` (H/H6/H7). Quoted only, nothing
rests on them: notes 74, 124, 126, 127, 181, 185, 186. No outside source. No float run; all program
arithmetic is exact rational. An independent sympy recomputation (in `/tmp`, not the repo) reproduced
`ell_i(H_+) = Dbar nl/4`, all the `a > 0` pole orders at `u = i` (max `1`, at `B_1`), the order-`3` pole
of `B0(R^-1)` and the obstruction value `-5/1848 - i/3080`.

## 1. Setting and exact hypotheses

Complexify at the constant point of an algebraic arc in the apsidal family of note 187. Let `u0` be a
zero of `G`. Keep the exact `U_b` hypotheses (R3, R6):

    (Ub1)  N2 = 0,  l^2 = n^2,  nl != 0,        (Ub2)  N.N = P.P = 1,  N.P = 0,   (Ub3)  A = C = N1/2 != 0.

Write `n = N3`, `l = P3`. Then `N1 P1 = -nl`, and `G(+-i) = (N1 +- P2) +- i P1` has imaginary part
`+-P1` (`g_and_f_at_plus_and_minus_i`, `on_ub_the_collision_values_have_imaginary_part_pm_p1`), whence
`G(+-i) != 0`; a zero at `+-i` would force `nl = 0` (`a_zero_at_plus_i_forces_nl_zero`,
`a_zero_at_minus_i_forces_nl_zero`). In particular `u0` is neither `i` nor `-i`, so `R(u0) != 0`.

`G` and `F` have no common zero: `C G - A F = 2u(CJ+AD)` with `AD+JC = -nl/2 != 0` and `G(0) = A != 0`
(`the_two_quadratics_share_no_zero`, `cross_term_is_minus_nl_over_two`). A double zero of `G` would
force `u0^2 = -1`, excluded, so every zero of `G` is simple
(`a_double_zero_of_g_is_a_collision_point`).

**The minus branch.** The chart parameter for the minus-branch tide is `F(u) = C(1-u^2)-2Du` (R3),
**not** `F(-u)`. On `U_b` `C = A`, so at a zero `u0` of `G`, `F(u0) = A(1-u0^2) - 2Du0 = -2(J+D)u0 =
-2P1 u0 != 0` (since `P1 != 0` and `G(0) = A != 0`). So only `L_+` branches at `u0`
(`the_minus_log_is_regular_at_a_zero_of_g`): the boundary `n^2 = 1/2` is not an exception.

**Time, `B0`, "time integral".** In the chart `T = (u+u^3/3)/a`, so `dT/du = (1+u^2)/a` and
`B0 = (a/R) d/du`; `T(u)` is invertible away from `u = +-i`. A "time integral" is
`int^T f dT' = int^u f (1+u'^2)/a du'`; a "single convolution" is one such integral of a product of two
series terms.

## 2. The literal statement

The phrase "first-digit term at `a > 0`" admits the *exact* term `Phi_a = G_sigma^(p-a) R^(-2p+2a-r)`
(analytic at `u0`) and the *first `p`-adic digit* `shape_a = R^(2a-r)/G_sigma^a`. On the exact term the
literal sentence is true; on the first digit it is false for the `a = 1` shapes `R/G_sigma`,
`1/G_sigma`, whose time integral `int^u shape (1+u^2)/a du` has the residue `shape_0 R(u0)/(a G'(u0))`
(`the_residue_of_the_bare_shape_is_the_reciprocal_derivative`): a logarithm at `u0`. The residue is
nonzero because `R(u0) != 0`, `G'(u0) != 0`, `a != 0` (`the_radius_factor_is_not_zero_at_a_zero_of_g`).
The parent's class `(V1)`/`(V3)` allows "a rational function or a single time convolution of such", i.e.
the first digit, where the sentence is false. **The lemma as worded is refuted**; what survives is the
statement of section 3.

## 3. The log-coefficient operator and the killing criterion

Let `u0` be a zero of `G`. For a germ `f` at `u0` with at worst logarithmic singularities there, write
`f = q(u) log(u-u0) + analytic` with `q` single-valued, and put `ell(f) = q`. Then `Mon_{u0}(f) =
2 pi i ell(f)`, and `ell_i(phi) = lim_{u->i}(u-i)^5 phi` reads exactly the order-five pole
(`ell_i_reads_the_fifth_order_pole`). The rules (S1, section 10):

    ell(rational r) = 0;   ell(r f) = r ell(f) (r rational, i.e. single-valued at u0);
    ell(d/du f) = d/du ell(f);   ell(int^u f du) = Q(u) - Q(u0) + Res_{u0}(f),   Q' = ell(f).

Consequences used below. A rational function has `ell = 0`. A single convolution of a rational `f` whose
integrand has a simple pole at `u0` with residue `rho` gives `ell = rho`, a constant; a pole of order
`>= 2` or none gives `ell = 0`. A rational function has an antiderivative whose only branch points are
its poles, so a convolution of a rational whose poles are only at `u = +-i` has `ell = 0`.

**Killing criterion.** With `Lambda = ell_i o Mon_{u0} = 2 pi i ell_i o ell`: a generator `g` is killed
(`Lambda(g) = 0`) iff `ell(g)` has pole order `<= 4` at `u = i`. A pole of order `>= 6` makes
`Lambda(g)` diverge, so it is not allowed either: the criterion is `<= 4`, not merely `!= 5`. So the
theorem below needs: `ell` of every generator of `V` other than `L_+` has pole order `<= 4` at
`u = i`, while `ell(L_+) = kappa_+ H_+` has order `5` with `ell_i(H_+) = Dbar nl/4 != 0`.

## 4. The `a > 0` rows at both digits, uniform in `a` (S2, read; killing proved)

**First digit.** `Phi_a = exp(p ell) shape_a = (1 + p ell + O(p^2)) shape_a` (R5,
`the_first_digit_is_the_shape_and_the_second_digit_is_the_shape_times_the_log`), so the first digit is
`shape_a = R^(2a-r)/G_sigma^a`, rational in `u`: at `u0` a pole of order `a`, at `u = +-i` a zero or a
pole of order `<= 1`. A pole is single valued, so `ell(shape_a) = 0`. (The literal failure of section 2
is that its *time integral* branches at `u0`; that integral is a convolution, handled next.)

**Second digit.** The second digit is `ell * shape_a`, with `ell(ell shape_a) = shape_a` (the `-2 log R`
in `ell` is single valued at `u0`). At `u = i` its pole order is the order of `shape_a`.

**The ledger at `u = +-i`, uniform in `a`.** Write `R = rho * unit`, `rho -> 0`, `unit != 0`, and `G`,
`G'` regular with `G != 0` at `u = i`. Then `rho^5 * shape -> 0` for every `a >= 1`
(`the_a_positive_shapes_are_killed_by_ell_i_uniformly_in_a`):

    shape                     rho^5 * shape ->          pole order at u=i
    R/G_sigma                 rho^6                     0  (a zero)
    1/G_sigma                 rho^5                     0
    R^2/G_sigma^2             rho^7                     0  (a zero)
    A_a = R^(2a-2)/G_sigma^a  rho^(2a+3)                0  (a zero, a >= 1)
    B_a = B0(R^(2a-1)/G_sigma^a)  rho^(2a+2)            1  (a = 1) or 0 (a >= 2)

The largest pole order is `1`, attained only by `B_1`, and the bound is uniform in `a`. So **no census**
(`a <= 2`) and **no band bound** (`a <= 2/lambda`, R2) is used, and the boundary `n^2 = 1/2` is covered.

**Convolution.** Under one convolution the log-coefficient is the residue, a constant
(section 3); `ell_i` kills constants. So both digits and the convolved case are killed, uniformly in
`a`.

The row *taxonomy* — that the first-digit `a > 0` terms are the shapes `shape_a`, and the second digit is
`ell shape_a`, with no `ell^2` (only one factor of `ell` occurs mod `p^2`, R5) — is the read `S2`
(note 129 sec 7, note 130 sec 2; `a_positive_log_coefficient_taxonomy_sorry`). The *killing* given the
taxonomy is proved.

## 5. The arc variations, and the pole ledger at `u = i`

An arc variation is a term present because the identity is a `t`-coefficient statement along the arc, not
just at the constant point (r3 sec 6.3 item 4, K4). It is a **first-digit** object: the `t^l`-coefficient
of a lower-order first-digit expression, i.e. a data-derivative of a *first-digit* (rational) object.
Hence it is a rational function of `u`, so `ell(arc variation) = 0`, `Mon_{u0} = 0`, and `ell_i` kills it
outright. (This is the precise content of class `(V4)` of the parent, "a data-derivative of the
zero-energy Kepler flow, polynomial in `u, T`".)

The note's own comparison is a pole count. At the critical value `u = i`, note 129 sec 7 lists exactly
the objects an arc variation contributes at degree `lN`: constant multiples of `B0(R^-1)`, `1/G_sigma`,
`B0(R/G_sigma)`, `R^2/G_sigma^2`, with pole orders `3, 0, 1, 0` respectively — the first is `-2u R^-3`,
and `rho^5 * (-2u R^-3) -> rho^2 -> 0`
(`the_arc_variation_shapes_have_pole_order_at_most_three_at_the_collision`). All are `<= 3 < 5`, so they
cannot cancel the order-five pole of `(5)` in note 129's own comparison. **The dangerous shape `R^-5`
(pole order `5`) is not on the list.**

## 6. The one dangerous germ, and the statement `(V5)`

`ell_i` reads *exactly* the order-five pole and vanishes on poles of order `<= 4`; a pole of order
`>= 6` makes it diverge, so it is inadmissible. Thus a generator defeats `ell_i` if and only if its
log-coefficient has a pole of order at least `5` at `u = i` (order `5` gives a nonzero finite value,
order `>= 6` a divergent one); `(V5)` below excludes every order `>= 5`. A first-digit arc variation has
`ell = 0` (section 5) and is killed; the only way an arc variation could defeat `ell_i` is if it were
**second-digit**, i.e. log-bearing. The canonical such germ is the arc variation of the fixed leading
shape `H_sigma = C_sigma R^-3 + Dbar Y3^2 R^-5`: differentiating in the launch data gives
`ell = d(H_sigma) = dC_sigma R^-3 + d(Dbar Y3^2) R^-5` (up to terms of order `>= 6` from `du/d(data)`),
whose order-five coefficient at `u = i` is

    ell_i(d(H_sigma)) = d(Dbar Y3^2)(i) / (2i)^5
                      = 4 (n+i l) [ dDbar (n+i l) + 2 Dbar (dn + i dl) ] / (2i)^5,

because `R^2` vanishes at `u = i` (so the unknown `dC_sigma` drops) and the `P3, P1` variations are the
`dn, dl` terms. This is generically nonzero: with masses fixed (`dDbar = 0`), `Dbar != 0`, `n + i l != 0`
and `dY3(i) = 2(dn + i dl) != 0`, it equals `8 Dbar (n+il)(dn+idl)/(2i)^5 != 0`
(`the_second_digit_arc_variation_germ_is_not_killed`; the explicit value `-5/1848 - i/3080` at
`n = l = 3/5`, `Dbar = -1/18`, `dn = 1/7`, `dl = 2/11`, `dDbar = 0`).

(Note the `a > 0` second-digit arc variations are not dangerous: their shapes have pole order `<= 1` at
`u = i` (section 4), so `ell` of their data-derivatives has order `<= 2 < 5`.)

So a germ of this kind would give `Lambda(g) != 0`, i.e. `g` would cancel the leading pole of `H_+`
inside `Mon_{u0}(left side) = 0`. The isolation therefore holds **if and only if** such a germ is not an
independent generator. That is the single statement

    (V5):  every generator of V other than L_sigma has a log-coefficient of pole order <= 4 at u = +-i
           (note 129 sec 7 gives <= 3 for the arc variations; the a > 0 shapes give <= 1).

`(V5)` is grounded in note 129 sec 7's arc-chase (read in full): there the order `N-1` expression is
forced to vanish "in degrees `l(N-1)` through `lN-1` of `t`", and at degree `lN` "the only contributions
from `N-1` are ... the same matrix at the constant point times four unknown coefficients of `t^l`" —
i.e. the arc variation enters as constant multiples of the four first-digit shapes of section 5, not as
a second-digit germ of the leading shape. r3 sec 6.3 item 4 states the same valuation/quantifier order.
`(V5)` is the read `arc_variation_valuation_sorry`. It is the only arc-variation fact the argument uses;
the first pass's separate reads S3, S4 and the residual `R-conv` are gone.

## 7. Nested convolutions: `R-conv` resolved

The first pass left open whether two or more nested outer time integrals of an `a > 0` shape could
produce a log-coefficient with a pole of order `> 5` at `u = i` (its residual `R-conv`). They cannot.

By the operator rule `ell(int^u f du) = Q(u) - Q(u0) + Res_{u0}(f)` with `Q' = ell(f)` and `R/a du =
dT`: a `k`-fold convolution of a single-valued `f` whose integrand has a simple pole at `u0` with
residue `rho0` has `ell = rho0 (T(u)-T(u0))^(k-1)/(k-1)!`. Indeed `ell(int f) = rho0`, then
`ell(int int f) = rho0 (T-T(u0))`, and each further convolution integrates once in `T`
(`the_k_fold_convolution_log_coefficient_is_a_power_of_the_time`). This is a power of the **entire**
function `T(u) - T(u0)` (`T(u) = (u+u^3/3)/a` is a polynomial in `u`, R3), so it has pole order `0` at
`u = i` and `ell_i` kills it: `x^5 * (polynomial in x)|_{x=0} = 0`
(`ell_i_kills_every_entire_germ`). A convolution of a *log-bearing* term instead raises the power of
`log(u-u0)`; its monodromy then carries a nonzero `log(u-u0)^m` term (`m >= 1`), which the single-valued
right side `P(T)` forbids — an immediate contradiction, again not an obstruction. So no number of nested
integrals adds a pole of order `5` at `u = i`: **`R-conv` is not a hole.**

## 8. The isolation theorem

**Theorem (T).** On exact `U_b` with `0 < n^2 <= 1/2`, let `u0` be a zero of `G`. Suppose

* (assembly, the parent's S1/K5) the second-digit equations assemble at the fixed arc point into one
  identity `sum_alpha c_alpha Phi_alpha(T) = P(T)` with `deg P <= 1`, whose generators are the classes
  `(V1)-(V4)`;
* (S2) the log-coefficients of the `a > 0` generators are the shapes of section 4;
* `(V5)` every non-leading generator has a log-coefficient of pole order `<= 4` at `u = +-i`.

Then `Mon_{u0}` of the left side is nonzero, so the identity fails and `J = 0` is impossible at order
`N(j+1)`, second `p`-adic digit. In particular the fixed `L_+` is not in the span `V` of `(V1)-(V4)`.

*Proof.* `Mon_{u0}(L_+) = 2 pi i kappa_+ H_+` (section 3), of pole order `5` at `u = i`, with
`ell_i(H_+) = Dbar nl/4 != 0`. By section 4 every `a > 0` generator has `ell` of pole order `<= 1` at
`u = i`, uniformly in `a`; by section 5 every first-digit arc variation is rational, so `ell = 0`; by
section 7 a `k`-fold convolution has `ell = rho0 (T-T(u0))^(k-1)/(k-1)!`, of pole order `0`; a rational
generator or a rational second digit of a leading row has `ell = 0`. By `(V5)` — the statement that the
arc-variation generators are first-digit, hence rational, and that no other non-leading generator has a
log-coefficient of pole order `>= 5` — every remaining generator has `ell` of pole order `<= 4`. So the order-five
part of `Mon_{u0}(left side)` equals `2 pi i kappa_+ H_+` alone, which is nonzero and nonconstant; but
`Mon_{u0}(P(T)) = 0` because `P` is a polynomial in `T`, single valued in `u`. Hence
`Mon_{u0}(left side) != 0`, a contradiction. QED.

The theorem uses the assembly of `(V1)-(V4)` at the fixed arc point — the parent's read S1/K5, not
owned here — plus `S1` (section 3) and the two reads `S2`, `(V5)`.

## 9. Degenerate cases

* **Repeated zero of `G` or `F`.** Excluded on exact `U_b` (section 1). If widened, a zero of
  multiplicity `m` gives `Mon = 2 pi i m kappa_+ H_+`, still of order five and nonzero.
* **Zero of `G` at `u = +-i`.** Excluded: `N1 P1 = -nl != 0` (section 1). This is what makes `R(u0) !=
  0` and `T'(u0) != 0` an honest local coordinate.
* **Common zero of `G` and `F`.** Excluded: `AD+JC = -nl/2 != 0`, `G(0) = A != 0`.
* **`A = 0` or `nl = 0`.** Excluded by `(Ub1)`, `(Ub3)`. These are the `h77` degenerate sets.
* **`a = 0`.** Not this leaf's; the separate `a = 0` leaves. This leaf adds `a > 0` and the arc
  variations.
* **`a > p`.** Impossible for selected large primes: the note-130 band has `a <= 2/lambda` independent
  of `p` (R2), and the exponent `p - a` is nonnegative.
* **`n^2 = 1/2`.** Settled: with the note-187 convention the minus branch is `F(u)`, and
  `F(u0) = -2 P1 u0 != 0`, so only `L_+` branches at `u0` (section 1).
* **Complex launch data.** All identities are polynomial in `N`, `P`, `u`; they hold at the complex
  constant point and its zeros. `u0` may be nonreal (note 187 sec 2).
* **`p`-adic quantifier.** Shapes, residues and exponents are used one prime at a time in the
  selected-prime sense of note 129 sec 4-5.

## 10. Named steps, residuals and status

* **S1 (analysis, hand).** `ell(f) = Mon_{u0}(f)/(2 pi i)` and its rules of section 3; the antiderivative
  of a rational with a simple pole is `rho log + analytic`; a rational has zero monodromy; `exp(p ell) =
  1 + p ell mod p^2`; `ell` of a `k`-fold convolution is `rho0 (T(u)-T(u0))^(k-1)/(k-1)!`, entire.
  Proved in prose;
  chemlean has no derivatives, integrals or logarithms, so it is `analysis_sorry`.
* **S2 (read).** The `a > 0` second-digit log-coefficients are the shapes `R/G_sigma`, `1/G_sigma`,
  `R^2/G_sigma^2`, `A_a`, `B_a` (notes 129 sec 7, 130 sec 2). Read;
  `a_positive_log_coefficient_taxonomy_sorry`.
* **(V5) (read, load-bearing).** The arc variations at degree `lN` are the first-digit shapes of
  section 5, not a second-digit germ of the `R^-5` leading shape (note 129 sec 7 arc-chase; r3 sec 6.3
  item 4). Read; `arc_variation_valuation_sorry`. If it failed, the germ of section 6 (`ell_i` value
  `-5/1848 - i/3080`) cancels the leading pole.
* **Residuals (not sorries).** (a) The assembly of the identity `sum c_alpha Phi_alpha = P(T)` at the
  fixed arc point is the parent's read S1/K5 and the companion leaf's S1a/S1b (the census, possibly
  infinite-dimensional); it is not re-derived here. (b) The launch phase convention R6 was checked by no
  one. (c) No second-agent check of the whole argument.
* **Status.** The literal lemma is **refuted** (section 2). The replacement (sections 3-8) is
  **proved-conditional, parked**, on S1, S2, `(V5)`, the parent's assembly read, and R1-R6, K4.
  `R-conv` is **resolved** (section 7); the first pass's reads S3 and S4 are **removed** (replaced by
  `(V5)`). **Strict closure: no.** The single load-bearing open statement is `(V5)`; the single
  load-bearing shared statement is the assembly. The second repair round changed no hypothesis or claim:
  it corrected a prose slip (a pole of order `>= 6` makes `ell_i` *diverge*, it is not killed; `(V5)`
  already says `<= 4`), and confirmed the round-one repair of
  `the_radius_factor_is_not_zero_at_a_zero_of_g`.

## 11. Checks

```text
$ uv run chemlean three_bodies/leaves/h4-k9-uc-a-positive-arc-variation-meromorphy.chem.py
a > 0 rows and arc variations: killed at u0 at both digits for every a (no census); R-conv resolved
(nested convolutions give entire germs); the dangerous R^-5 germ is exhibited and pinned to V5;
the boundary n^2 = 1/2 is not a branch
three_bodies/...: not finished (24 theorems; resting 4 on sorry, 18 on assumptions)
[exit 0]

$ uv run chemlean --sorries three_bodies/leaves/h4-k9-uc-a-positive-arc-variation-meromorphy.chem.py
  ...:528: theorem 'analysis_sorry'                          (S1, analysis, hand)
  ...:543: theorem 'a_positive_log_coefficient_taxonomy_sorry'  (S2, read)
  ...:560: theorem 'arc_variation_valuation_sorry'            (V5, read)
  each waiting for: theorem 'the_a_positive_rows_and_arc_variations_are_killed_at_both_digits'
[exit 0]

$ uv run ruff check ...        -> All checks passed!
$ uv run ruff format --check ... -> 1 file already formatted
```

The 18 "assumptions" are the `given` blocks: the `U_b` hypotheses, the nonzero denominators
`G != 0`, `R != 0`, `unit != 0`, `a != 0`, and the explicit examples. They are hypotheses of exact
theorems, not hidden proof steps. An independent sympy recomputation (in `/tmp`) reproduced
`ell_i(H_+) = Dbar nl/4`, the `a > 0` pole orders at `u = i` (max `1`, at `B_1`), the order-`3` pole of
`B0(R^-1)`, and the obstruction value `-5/1848 - i/3080`. Line numbers move with edits; the three names
are stable.
