# m1-extract-h22-inner-averaged-rates: mechanical micro-ledger for child h22 under parent H2

**Scope.** Child **h22-inner-averaged-rates** of the [proof tree](../../LEAF_B.md)
(node H2 under H, "Compute the motion over one revolution in the band"), with
its statement in [h22](h22-inner-averaged-rates.md) sections 1 and 5 to 7 and
its reading-joins J1 to J6. This is a ledger, not a proof: it writes no chemlean
program, edits no existing file, and closes no node. h22 stays
**proved-conditional** on J1 to J6 and on the one `sorry`
`the_remainders_are_o_of_p`. Nothing here declares a strict closure.

**Sources, and read status.**

- Read in full: `three_bodies/leaves/h22-inner-averaged-rates.md` (308 lines)
  and `three_bodies/leaves/h22-inner-averaged-rates.chem.py` (490 lines).
- Read as the directly linked dependency for the one open blocker (R1):
  `three_bodies/leaves/r2-g1-h22-r1-displacement-vs-statement.md` (289 lines)
  and its header. It corrects R1: the size `p^6` is right, the `v^3` and the
  `O(|b|)`-at-`b=0` reading are not, and for the *original* `u` the ripple is
  genuinely `O(p)`. This sharpens D05 below.
- Read for standing only: `LEAF_B.md` the H tree and the H2 line,
  `three_bodies/leaves/m1-micro-inventory.md` the H2 rows.
- Not opened here: notes 95, 98, 100, 101, 183. h22 quotes them; each is marked
  in h22 as read or not re-read. Nothing in this ledger rests on a paper, and
  note 101 is dropped as a source (D11).

**Method.** Each eligible row is one self-contained elementary implication with
exact hypotheses, one exact conclusion, and exactly one proof step. The step is
a finite polynomial identity, a rational/quotient substitution, an order
comparison, or a finite enumeration. A scalar or geometric fact is admitted
only as the exact antecedent of an implication, never as a desired conclusion.
No new or lax proof rule is proposed.

**Legend.** ELIGIBLE = finite algebra, order, substitution or quotient that
current chemlean can check and that needs none of the excluded inputs. DROPPED
= needs A06 (FTC2), A15 (symbolic trigonometry), wave-integral composition, a
cited source, an unproved read-only join, external analysis, or numerical
evidence, or is the open conclusion itself. A **phase average is an integral**
over the circle; h22's inner mean and outer mean are therefore dropped as
derivations (D07, D08), and their outputs appear below only as hypotheses of
conditional rows.

## 0. The exact remaining claim

Notation is h22's, from note 183 (2) under the note 95 conventions. Inner
semi-major axis and gravitational parameter are 1 at leading order. `b` is the
inner eccentricity vector with `b = p^2 (u1 i + u2 g)`; `k` is the inner normal,
`m` the outer normal, `c = k.m`, `l^2 = 1-c^2`; `i = m`, `f = l k - c i`,
`g = m x f`, so `k x i = -g`, `k x g = i`, `i x g = -k`. The outer eccentricity
vector is `A = X f + Y1 g`, `W = 1 + X x + Y1 y`, `N = x f + y g`. `D0` is the
change over one outer revolution, divided by `2 pi a0 p^3`; `a0` is the outer
semi-major axis in the note 95 units, `a0 = 3 gamma/(4 sqrt K)`.

h22's exact claim (sections 1, 5, 6; theorems
`the_lemma_h22_rows_one_and_two` and `the_remainders_are_o_of_p`):

> `D0 u1 = 2 u2 + w Y1/4 + O(p)`, `D0 u2 = 3 u1 + O(p)`, with
> `w = 5 (alpha - beta)/4`, at `c = 0`; and, at every `c`,
> `D0 b_i = 2 (1 - c^2/2) b_g`, `D0 b_g = (3 - 4 c^2) b_i`, the octupole
> `D0 b_i = (w/4) p^2 Y1`, `D0 b_g = 0`, the sharp row-two term
> `(11/4) w c X p^2`, and the frame rate `D0 s = -c l g` (so a rotation `O(p)`).

The coefficient half is finite algebra once the averages and moments are given.
The remainder half is exactly R1 to R5, held in one `sorry`. r2-g1 shows the
`O(p)` in the original `u` is real and cannot be lowered, so it is not a weak
bound to be removed.

## 1. Case coverage of h22's claim

Every case is assigned eligible rows or entered in section 4. No case is
omitted.

| case | exact case | disposition |
| --- | --- | --- |
| C01 | Legendre generating series to `n = 3` | H22-E01; generating function itself dropped (D09) |
| C02 | mass weights `n = 0, 1` cancel | H22-E02 |
| C03 | mass weights `n = 2, 3, 4` = `nu, nu delta, nu(1-3nu)` | H22-E03 |
| C04 | basis signs `k x i = -g`, `k x g = i`, `i x g = -k` | H22-E04 |
| C05 | outer direction `N = (-c x, l x, y)`, `l^2 = 1-c^2` | H22-E05 |
| C06 | quadrupole clock factor `4/3` | H22-E06; clock join dropped (D03) |
| C07 | octupole clock factor `(4/3) p^2 delta` | H22-E07; `Q p^2 = 1` dropped (D03) |
| C08 | quadrupole at every `c`: `2(1-c^2/2)`, `3-4c^2` | H22-E08; inner rates dropped (D07) |
| C09 | quadrupole at `c = 0`: rates `2` and `3` | H22-E09 |
| C10 | octupole at `c = 0`: `(5/16) delta p^2 Y1`, `b_g = 0` | H22-E10 |
| C11 | `w = 5 delta/4`, so `(5/16) delta = w/4` | H22-E11 |
| C12 | divide by `p^2`: `D0 u1 = 2u2 + (w/4)Y1`, `D0 u2 = 3u1` | H22-E12 |
| C13 | frame spin `D0 s = -c l g` | H22-E13 |
| C14 | frame rotation is `O(p)` since `c = sigma p` | H22-E14; `c = sigma p` reading dropped (D03/D16) |
| C15 | sharp row-two term `(11/4) w c X p^2` | H22-E15, H22-E16 |
| C16 | fast part: char poly `t^2-6`, equilibrium `u2 = -wY1/8` | H22-E17, H22-E18 |
| C17 | first-row `c^2` corrections are `O(p^2)`, inside `O(p)` | H22-E19 |
| C18 | the remainders R1 to R5 (`O(p)`) | dropped (D05) |
| C19 | J1 Gauss form | dropped (D01) |
| C20 | J2 freezing over one inner period | dropped (D02) |
| C21 | J3 clock `dt = R^2 dtheta/H`, `R = Q/W`, `1/(QH)` | dropped (D03); only E06/E07 algebra conditional |
| C22 | J4 frozen `k, m, A` and outer plane | dropped (D04) |
| C23 | J6 note 95 sign convention `q = r2 - r1` | dropped (D06) |
| C24 | inner mean over the mean anomaly; quadrupole/octupole polynomials | dropped (D07); their outputs are hypotheses of E08, E10, E13, E15 |
| C25 | outer theta mean and circle-moment table | dropped (D08); values are hypotheses of E08, E10, E13, E15 |
| C26 | hexadecapole `O(R^-5)`, `e^2` quadrupole, `a = 1+O(p^2)` | dropped (D15) |
| C27 | note 101 (6)/(7) cross check | dropped as a source (D11); the polynomial is E08/E15 |
| C28 | `b . (D frame) = 0` at leading order | dropped (D17) |
| C29 | float evidence, section 8 and the float quadrature | dropped (D14) |
| C30 | the statement rows as unconditional facts | dropped (D19); only conditional rows |
| C31 | any route through A06, A15, wave-integral composition | excluded (D20) |
| C32 | strict closure | not asserted (D21) |

## 2. Eligible obligations

**H22-E01. The Legendre series truncates to four terms.**
*Hypotheses:* `u, x` symbols; `z = u^2 - 2 u x`; the binomial coefficients
`1, -1/2, 3/8, -5/16` are taken.
*Conclusion:* the truncation at `u^3` of `1 - z/2 + 3 z^2/8 - 5 z^3/16` equals
`1 + x u + ((3x^2-1)/2) u^2 + ((5x^3-3x)/2) u^3`.
*Step:* substitute `z`, expand, and collect powers of `u` up to the third.
*Route:* `show`; polynomial identity (`legendre_series_gives_the_multipoles`).

**H22-E02. The first two mass weights cancel.**
*Hypotheses:* `alpha + beta = 1`; weights `weight_n = alpha (-beta)^n + beta alpha^n`.
*Conclusion:* `weight_0 = 1` and `weight_1 = 0`.
*Step:* `n=0` gives `alpha+beta = 1`; `n=1` gives `-alpha beta + beta alpha = 0`.
*Route:* `show`; substitution.

**H22-E03. The higher mass weights are `nu` and `nu delta`.**
*Hypotheses:* `alpha + beta = 1`, `nu = alpha beta`, `delta = alpha - beta`,
`weight_n = alpha (-beta)^n + beta alpha^n`.
*Conclusion:* `weight_2 = nu`, `weight_3 = nu delta`, `weight_4 = nu (1 - 3 nu)`.
*Step:* `alpha beta^2 + beta alpha^2 = alpha beta (alpha+beta) = nu`;
`-alpha beta^3 + beta alpha^3 = alpha beta (alpha^2 - beta^2) = nu delta (alpha+beta)`;
`alpha beta^4 + beta alpha^4 = nu ((alpha+beta)^3 - 3 alpha beta (alpha+beta)) = nu (1-3nu)`.
*Route:* `show`; factor and substitute (`the_two_inner_masses_enter_through_nu_and_delta`).

**H22-E04. The basis cross products have the stated signs.**
*Hypotheses:* in `(i,k,g)` triples, `i=(1,0,0)`, `k=(0,1,0)`, `g=(0,0,1)`.
*Conclusion:* `k x i = -g`, `k x g = i`, `i x g = -k`.
*Step:* evaluate the three cross products entrywise.
*Route:* `show` (`the_signs_of_the_frame_at_cc_zero`).

**H22-E05. The outer direction in the frame is `(-c x, l x, y)`.**
*Hypotheses:* `m = c k + l i`, `c = k.m`, `l^2 = 1 - c^2`, `f = l k - c i`,
`N = x f + y g`.
*Conclusion:* in `(i,k,g)`, `N = (-c x, l x, y)`, and `l^2 + c^2 = 1`.
*Step:* substitute `f` and `g` and collect the `i, k, g` parts.
*Route:* `show`; substitution.

**H22-E06. The quadrupole clock factor is `4/3`.**
*Hypotheses:* `gamma > 0`, `S > 0`, `a0 = 3 gamma/(4 S)`, `1/(Q H) = p^3/S`,
`p > 0`; the quadrupole change over one revolution is `(gamma/(QH)) * (2 pi mu)`
and `D0 = change/(2 pi a0 p^3)`, with `mu` a symbol.
*Conclusion:* `D0 = (4/3) mu`.
*Step:* substitute `a0` and `1/(QH)`; `gamma/(S a0) = 4/3`; `2 pi` and `p^3` cancel.
*Route:* `show`; quotient algebra.

**H22-E07. The octupole clock factor is `(4/3) p^2 delta`.**
*Hypotheses:* as E06, plus `Q p^2 = 1`, `1/(Q^2 H) = p^5/S`; the octupole change
is `(gamma delta/(Q^2 H)) * (2 pi mu2)`.
*Conclusion:* `D0 = (4/3) p^2 delta mu2`.
*Step:* `1/(Q^2H) = (1/(QH))(1/Q) = (p^3/S)(p^2) = p^5/S`; then
`gamma/(S a0) = 4/3` and `p^5/p^3 = p^2`.
*Route:* `show`; quotient algebra.

**H22-E08. The quadrupole folds to `2(1-c^2/2)` and `3-4c^2` at every `c`.**
*Hypotheses:* per unit `gamma/R^3`, to first order in `e`,
`b_i' = -3/2[-5 b_i n1 n3 + b_g(n1^2 - 4 n3^2 + 1)]`,
`b_g' = -3/2[b_i(4n1^2 - n3^2 - 1) + 5 b_g n1 n3]`; `N = (-c x, l x, y)`;
moments `mu(W)=1`, `mu(W x^2)=1/2`, `mu(W y^2)=1/2`, `mu(W x y)=0`; factor
`4/3` (E06).
*Conclusion:* `D0 b_i = 2(1 - c^2/2) b_g` and `D0 b_g = (3 - 4 c^2) b_i`.
*Step:* substitute `n1=-cx, n2=lx, n3=y`; `mu(W(-cxy)) = 0` drops the `n1 n3`
terms; `(4/3)(-3/2) = -2`; `mu(W(c^2x^2 - 4y^2 + 1)) = c^2/2 - 1` and
`mu(W(4c^2x^2 - y^2 - 1)) = 2c^2 - 3/2`; collect.
*Route:* `show`; polynomial identity (`one_revolution_turns_b_by_the_two_two_by_two_rates`).
Conditional on the dropped inner average (D07) and moments (D08).

**H22-E09. At `c = 0` the quadrupole rates are `2` and `3`.**
*Hypotheses:* `D0 b_i = 2(1 - c^2/2) b_g`, `D0 b_g = (3 - 4c^2) b_i`, `c = 0`.
*Conclusion:* `D0 b_i = 2 b_g` and `D0 b_g = 3 b_i`.
*Step:* substitute `c = 0`.
*Route:* `show` (`at_the_quadrupole_level_the_rows_are_two_and_three`).

**H22-E10. The octupole forcing at `c = 0` is `(5/16) delta p^2 Y1`.**
*Hypotheses:* per unit `gamma delta/R^4` at `e=0`,
`e'_i = -15/16 n3(5n1^2 + 5n3^2 - 4)`, `e'_g = 15/16 n1(5n1^2 + 5n3^2 - 4)`;
`c = 0`, so `n1 = 0`, `n3 = y`; moments `mu(W^2 y) = Y1`, `mu(W^2 y^3) = 3Y1/4`;
factor `(4/3) p^2 delta` (E07).
*Conclusion:* `D0 b_i = (5/16) delta p^2 Y1` and `D0 b_g = 0`.
*Step:* `n1=0` gives `e'_i = -15/16 y(5y^2-4)`, `e'_g = 0`; `5(3Y1/4) - 4Y1 = -Y1/4`;
`(-15/16)(-Y1/4)(4/3) = 5/16`.
*Route:* `show` (`the_octupole_forcing_is_five_sixteenths_delta_Y`).

**H22-E11. `(5/16) delta` is `w/4`.**
*Hypotheses:* `w = 5 delta/4`.
*Conclusion:* `(5/16) delta = w/4`, hence `D0 b_i = (w/4) p^2 Y1`.
*Step:* `delta = 4w/5`; `(5/16)(4/5) = 1/4`.
*Route:* `show`; rational identity.

**H22-E12. Dividing by `p^2` gives the two rows at `c = 0`.**
*Hypotheses:* `p > 0`, `b_i = p^2 u1`, `b_g = p^2 u2`,
`D0 b_i = 2 b_g + (w/4) p^2 Y1`, `D0 b_g = 3 b_i`.
*Conclusion:* `D0 u1 = 2 u2 + (w/4) Y1` and `D0 u2 = 3 u1`.
*Step:* substitute `b = p^2 u` and divide each equation by `p^2` (E09, E11).
*Route:* `show`; substitution and quotient.

**H22-E13. The frame spins at `-c l` about `i`.**
*Hypotheses:* per unit `gamma/R^3`, `s' = (3/2) n2 (-n3, 0, n1)`;
`N = (-c x, l x, y)`; moments `mu(W)=1`, `mu(W x y)=0`, `mu(W x^2)=1/2`;
factor `4/3` (E06).
*Conclusion:* `D0 s = (0, 0, -c l)`.
*Step:* i-part `-(3/2) l mu(Wxy) = 0`; k-part `0`; g-part
`-(3/2) c l mu(Wx^2) = -(3/4) c l`, times `4/3` gives `-c l`.
*Route:* `show` (`the_frame_does_not_turn_at_the_leading_order`).

**H22-E14. The frame rotation is `O(p)`.**
*Hypotheses:* `|c| <= C p` (the reading `c = sigma p`), `c^2 + l^2 = 1`.
*Conclusion:* `|D0 s_g| = |c l| <= C p`.
*Step:* `|l| <= 1`; multiply `|c| <= C p` by `|l| <= 1`.
*Route:* `show`; order.

**H22-E15. The sharp row-two term is `(11/4) w c X p^2`.**
*Hypotheses:* `e'_g = (15/16) n1(5n1^2 + 5n3^2 - 4)`; `N = (-c x, l x, y)`, so
`n1 = -c x`; take the part linear in `c`; moments `mu(W^2 x) = X`,
`mu(W^2 x y^2) = X/4`; factor `(4/3) p^2 delta` (E07).
*Conclusion:* `D0 b_g = (55/16) delta c X p^2 = (11/4) w c X p^2`.
*Step:* linear part `(15/16)(-c x)(5y^2-4)`; `5 mu(W^2xy^2) - 4 mu(W^2x) = -11X/4`;
`(4/3)(15/16)(-c)(-11X/4) = (55/16) c X`; `(55/16)(4/5) = 11/4`.
*Route:* `show` (`the_octupole_forcing_of_the_second_row_is_of_order_cc`).

**H22-E16. The sharp term is `O(p)` after dividing by `p^2`.**
*Hypotheses:* `D0 b_g = 3 b_i + (11/4) w c X p^2`, `b_g = p^2 u2`,
`b_i = p^2 u1`, `|c| <= C p`, `|X| <= Cx`, `|w| <= W0`.
*Conclusion:* `D0 u2 = 3 u1 + (11/4) w c X` and
`|(11/4) w c X| <= (11/4) W0 C Cx p`.
*Step:* divide by `p^2`; bound the product of the three magnitudes.
*Route:* `show`; quotient and order.

**H22-E17. The fast matrix has characteristic polynomial `t^2 - 6`.**
*Hypotheses:* `M = [[0,2],[3,0]]`.
*Conclusion:* `det(t I - M) = t^2 - 6`.
*Step:* `(t)(t) - (2)(3)`.
*Route:* `show` (`the_fast_part_has_roots_sqrt_6_and_the_stated_equilibrium`).

**H22-E18. The stated equilibrium solves the rows.**
*Hypotheses:* `u1 = 0`, `u2 = -w Y1/8`.
*Conclusion:* `2 u2 + w Y1/4 = 0` and `3 u1 = 0`.
*Step:* `2(-wY1/8) + wY1/4 = -wY1/4 + wY1/4 = 0`; `3*0 = 0`.
*Route:* `show`; substitution.

**H22-E19. The first-row `c^2` correction is `O(p^2)`, inside `O(p)`.**
*Hypotheses:* `D0 b_i = (2 - c^2) b_g`, `c^2 <= C^2 p^2`, `b_g = p^2 u2`,
`|u2| <= U`.
*Conclusion:* `|D0 u1 - 2 u2| <= C^2 p^2 U`.
*Step:* divide by `p^2`; bound `c^2 |u2| <= C^2 p^2 U`; `p^2 <= p` for `p <= 1`.
*Route:* `show`; order.

## 3. Already machine-checked, not open obligations

The child's `.chem.py` already closes the exact-fraction counterparts of E01,

E02, E03, E04, E08, E09, E10, E13, E15, E17, E18 as the theorems
`legendre_series_gives_the_multipoles`,
`the_two_inner_masses_enter_through_nu_and_delta`,
`the_inner_average_of_the_quadrupole_is_linear_in_b`,
`the_inner_average_of_the_octupole_does_not_need_b`,
`one_revolution_turns_b_by_the_two_two_by_two_rates`,
`at_the_quadrupole_level_the_rows_are_two_and_three`,
`the_octupole_forcing_is_five_sixteenths_delta_Y`,
`the_octupole_forcing_of_the_second_row_is_of_order_cc`,
`the_frame_does_not_turn_at_the_leading_order`,
`the_signs_of_the_frame_at_cc_zero`, and
`the_fast_part_has_roots_sqrt_6_and_the_stated_equilibrium`.
The remaining eligible rows (E05, E06, E07, E11, E12, E14, E16, E19) are
elementary implications of the same kind, not yet written as separate programs.
None is an open dynamical claim. The one `sorry` is E-class-disjoint: it is
D05, and no eligible row uses it.

## 4. Dropped pieces, with reasons

- **D01. J1, the Gauss form `e' = f x h + v x (q x f)`.**
  It differentiates `e = v x h - q/r` along the ODE and uses `h' = q x f`, i.e.
  vector calculus and an equation of motion. External analysis, not finite
  algebra. Ineligible.
- **D02. J2, freezing `N`, `R` and the plane over one inner period.**
  The claim that the change is of relative size `p^3` is a dynamical reading of
  the flow, not a scalar identity. Ineligible.
- **D03. J3, the outer clock `dt = R^2 dtheta/H`, `R = Q/W`, `H = sqrt(K)/p+O(1)`,
  `Q = H^2/K`, `1/(QH) = p^3/sqrt(K)`, `Q p^2 = 1`.**
  A read join from note 183 section 1, with an `O(1)` remainder. Ineligible as a
  fact. E06 and E07 keep only the downstream quotient algebra, conditional on
  the exact forms `a0 = 3 gamma/(4 sqrt K)`, `1/(QH) = p^3/S`, `Q p^2 = 1`.
- **D04. J4, the outer plane normal to `m`, and `k, m, A` frozen over one
  revolution.**
  A dynamical statement about the drift. Ineligible; its `O(p^2)` drift is in
  R5 (D05).
- **D05. J5, the remainders R1 to R5 (the one `sorry`
  `the_remainders_are_o_of_p`).**
  R1 (normal-form removal, `p^6`/`p^12` sizes), R2 (freezing `O(p^5)`, `O(p^3)`
  in `u`), R3 (`e^2`, `n=4`, `a = 1+O(p^2)`), R4 (clock `1+O(p)`), and R5
  (`k, m` drift, `b . (D frame)`) are all hand estimates of remainder sizes and
  rest on notes 98 and 101. They are external analysis and cited sources.
  **r2-g1-h22-r1 corrects R1:** the `v^3` and the `O(|b|)` are wrong as stated,
  and for the original `u` the ripple is genuinely `O(p)`, not smaller. So the
  `O(p)` of the two rows cannot be lowered by a better argument, which is why
  no eligible row tries to. Ineligible.
- **D06. J6, the note 95 convention `q = r2 - r1`.**
  A convention join. If `q` were reversed then `delta`, `w` and `z` change
  sign, and no algebra here fixes that. Ineligible as a fact; E08, E10, E15
  take the sign of `delta` as given through their hypotheses.
- **D07. The inner mean over the mean anomaly (h22 section 4).**
  The quadrupole and octupole rate polynomials are obtained by the integral
  `(1/2 pi) int (.) (1 - e cos E) dE` and by the circle moments. That is a
  definite integral and a trigonometric parametrisation, i.e. A06 and A15. The
  polynomials are therefore **dropped as derivations** and appear only as
  hypotheses of E08, E10, E13, E15.
- **D08. The outer theta mean and the circle-moment table.**
  `mean(x^2) = mean(y^2) = 1/2`, `mean(x^2 y^2) = 1/8`, `mean(W) = 1`,
  `mean(W x^2) = mean(W y^2) = 1/2`, `mean(W x y) = 0`, `mean(W^2 y) = Y1`,
  `mean(W^2 y^3) = 3Y1/4`, `mean(W^2 x) = X`, `mean(W^2 x y^2) = X/4` are
  trigonometric integrals over the circle. Ineligible as facts; used only as
  hypotheses in E08, E10, E13, E15, where the downstream step is pure algebra.
- **D09. The Legendre generating function `1/|Y-x| = sum |x|^n P_n/R^(n+1)`.**
  Taken as textbook knowledge and, h22 says, not looked up. A cited/series
  identity. Ineligible as a fact; E01 keeps only the finite truncation that the
  program checks as a polynomial identity.
- **D10. The potential gradient `f = grad_q Psi` and `P_n(-cos) = (-1)^n P_n`.**
  Vector calculus differentiation of `1/|Y ± beta q|` and the parity of
  Legendre polynomials (a symbolic-trigonometric identity). Ineligible; E03
  keeps only the algebraic weight reduction.
- **D11. Note 101 (6) and (7) as a cross check.**
  A cited result, read not re-derived. It supports no row; the polynomial it
  matches is E08/E15, which stand on their own hypotheses. Ineligible as a
  source.
- **D12. Note 98, the normal form for `b`.**
  Cited in R1 and not re-read. Ineligible.
- **D13. Note 183 section 2 (2) and section 1, and note 95's conventions.**
  The statement and the mass dictionary are read sources. They define the goal;
  they prove nothing. Ineligible as facts.
- **D14. The float evidence (h22 section 8, and the float quadrature in the
  review note).**
  Numerical evidence. A float run is a guess, not a proof; h22 says neither run
  was kept. Ineligible.
- **D15. The hexadecapole `O(R^-5)`, the `e^2` quadrupole terms, and
  `a = 1 + O(p^2)`.**
  Remainder-size estimates, part of R3. Ineligible; the coefficient rows work at
  `e = 0`/first order and `a = 1` exactly, and the corrections are dropped.
- **D16. The units `a = 1`, mean motion `1`, and the reading `c = sigma p`.**
  Unit conventions plus an asymptotic reading of the small tilt. Ineligible as
  facts; E14 uses `|c| <= C p` only as a hypothesis, E19 uses `c^2 <= C^2p^2`.
- **D17. `b . (D frame) = 0` at the leading order.**
  The geometric argument that a rotation about `i` leaves `i` fixed, moves `g`
  toward `k`, and `b` has no `k` component, is a geometric reading of the frame,
  not a finite algebraic identity as stated. Ineligible; it belongs with R5.
- **D18. The claim that the `O(p)` is sharp and equals note 101 (7)'s
  `-11 w sigma a_*/4`.**
  A cited-source comparison, with a sign bookkeeping from a reversed `g` in note
  101. Ineligible; only the algebra E15/E16 is eligible.
- **D19. The statement rows `D0 u1 = 2u2 + wY1/4 + O(p)`,
  `D0 u2 = 3u1 + O(p)` as facts.**
  Taking either as a hypothesis assumes the conclusion. Only the stepwise
  implications E08 to E12 and E15/E16 are eligible, and they carry the inner
  average and moments as explicit hypotheses.
- **D20. Any route through A06, A15, or wave-integral composition.**
  No eligible row uses a definite integral, a symbolic angle, a trigonometric
  parametrisation, or a phase average. The inner and outer means are exactly
  such routes and are dropped (D07, D08). Excluded by the round rule.
- **D21. A self-declared strict closure.**
  `strict_closed` is not asserted. h22 remains `proved-conditional` on J1 to J6
  and on the one `sorry` D05. This ledger is mechanical only.

## 5. What the eligible rows give, and what they do not

- They give the **arithmetic and algebraic skeleton** of h22: the multipole
  weights (E01 to E03); the frame basis and the outer direction (E04, E05); the
  two clock factors `4/3` and `(4/3)p^2 delta` (E06, E07); the quadrupole fold
  at every `c` and at `c = 0` (E08, E09); the octupole constant `(5/16)delta =
  w/4` (E10, E11); the division to `u` (E12); the frame spin `-c l` and its
  `O(p)` size (E13, E14); the sharp row-two term and its size (E15, E16); the
  fast part and its equilibrium (E17, E18); and the `O(p^2)` first-row
  correction (E19).
- They do **not** prove h22. Every coefficient row is conditional on the dropped
  inner average (D07) and circle moments (D08); the clock factors are
  conditional on J3 (D03); and the `O(p)` remainder is entirely D05, which
  r2-g1 shows is real. The coefficients `2, 3, w/4, 11/4` are the algebra of
  those conditional rows; the passage from the averaged field to the return map
  is not shown.
- **No strict closure.** `strict_closed` is not asserted, and no `sorry` is
  discharged here. h22 remains conditional on J1 to J6 and on the one `sorry`,
  and parent H2 remains open.
