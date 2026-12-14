# m1-extract-h24-slow-row-correction-terms: mechanical micro-ledger

Date: 2026-12-14. Extract step for child `h24-slow-row-correction-terms` under parent `H2`
(`H24 Find the two expanding and two contracting directions`) in [`LEAF_B.md`](../LEAF_B.md).
Sources read: the child markdown and program, and the directly linked sibling ledger
[`h24-lambda-assembly-and-saddle.md`](h24-lambda-assembly-and-saddle.md) (which names this leaf as
join J1). This file is read-only in effect: no existing file is edited, and no proof program is
written. It does not close `H24`, `H2` or `H`, and no row is a self-declared strict closure.

## The exact remaining claim of the child

From [`h24-slow-row-correction-terms.md`](h24-slow-row-correction-terms.md) (read): on the graph
`u1 = 0`, `u2 = z = -w Y1/8`, with `W = 1 + X x + Y1 y`, the three circle means, after removing the
common `p^4`, are

    m2 = mean[-W d_theta(3 x^2 z^2 + 15 z^2 y^2)/3] = 0
    m3 = mean[-w W^2 d_theta((5x^2-1) z y)]          = w^2 X Y1/32
    m4 = mean[-(1-3nu) W^3 d_theta P4(x)/2]          = 15 (1-3nu) X Y1/32

with `P4(x) = (35 x^4 - 30 x^2 + 3)/8`; hence `Lambda = 5nu/16 + w^2/32 + 15(1-3nu)/32 =
(15 - 35nu + w^2)/32 > 0` for `0 < nu <= 1/4`. The child also derives the mass factors
`c2 = nu`, `c3 = -nu(alpha-beta)`, `c4 = nu(1-3nu)`, the angle-part normalisations of the second,
third and fourth moments, an order count (`W^(n-1)`, `p^(2n-4)`, frozen entries), a sign-of-`w`
cross-check, and one open completeness join (its only `sorry`). Every case of this claim is mapped
in the coverage table; the eligible ones are rows below, the rest are in DROPPED.

Two facts fix the scope. The central objects `m2, m3, m4` are **circle averages**, and every Kepler
mean in section 2 is an average over the eccentric anomaly. So the final values and the Kepler
polynomial means cannot be eligible. What remains mechanically is the finite algebra that turns the
stated polynomial data into the stated angle parts, the mass factors, the `Lambda` arithmetic, the
sign-of-`w` coefficient extraction, and exponent bookkeeping.

## Eligibility rule used

A piece is eligible only if it is a single self-contained implication whose antecedents are explicit
scalar, polynomial or geometric hypotheses and whose one step is finite algebra, order, substitution,
or quotient/remainder provable by current chemlean (`show`, `given`). No row uses the fundamental
theorem of calculus, a circle average or integral (`A06`), symbolic trigonometry (`A15`), wave-integral
composition, a cited mathematical source, an unproved read-only join, external analysis, or numerical
evidence. No row assumes the child's target value as a hypothesis. A scalar prefactor shared by both
sides is not asserted to be a mean.

Notation: `alpha, beta` reals, `alpha + beta = 1`, `nu = alpha beta`, `delta = alpha - beta`;
`x, y` reals with `x^2 + y^2 = 1`; `D` the circle derivation with `D x = -y`, `D y = x`;
`P4(x) = (35 x^4 - 30 x^2 + 3)/8`; `W = 1 + X x + Y1 y`; `z = -w Y1/8`.

## Eligible ledger (H24-01 to H24-22, dependency order)

### Mass factors of the multipole moments (`§2`, program `the_mass_factors...`)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H24-01 | `alpha + beta = 1`, `nu = alpha beta`, `c2 = beta alpha^2 + alpha beta^2` | `c2 = nu` | factor `alpha beta (alpha + beta)`, substitute `alpha + beta = 1` |
| H24-02 | `alpha + beta = 1`, `nu = alpha beta`, `delta = alpha - beta`, `c3 = -beta alpha^3 + alpha beta^3` | `c3 = -nu delta` | factor `alpha beta (beta^2 - alpha^2) = alpha beta (beta - alpha)(alpha + beta)`, then `beta - alpha = -delta` |
| H24-03 | `alpha + beta = 1`, `nu = alpha beta`, `c4 = beta alpha^4 + alpha beta^4` | `c4 = nu (1 - 3 nu)` | factor `alpha beta (alpha^3 + beta^3)` and use `alpha^3 + beta^3 = (alpha+beta)^3 - 3 alpha beta (alpha+beta)`, then substitute |

### Angle-part normalisations of the moments (`§2`, program `the_*_moment_has_the_stated_angle_part`)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H24-04 | `x^2 + y^2 = 1` | `(4/3)(3 y^2 - 3/4) = x^2 + 5 y^2 - 2` | `(4/3)3 = 4`, `(4/3)(3/4) = 1`, so the left is `4y^2 - 1`; substitute `x^2 = 1 - y^2` |
| H24-05 | `x^2 + y^2 = 1` | `(4/3)(15/4 e y - 75/16 e y^3) = (5/4)(5 x^2 - 1) e y` | multiply rationals `(4/3)(15/4)=5`, `(4/3)(75/16)=25/4`; substitute `x^2 = 1 - y^2` |
| H24-06 | `x^2 + y^2 = 1`, `P4(x) = (35 x^4 - 30 x^2 + 3)/8` | `(4/3)(3/8 - 15 y^2/8 + 105 y^4/64) = P4(x)/2` | multiply rationals to `1/2 - (5/2)y^2 + (35/16)y^4`; put `P4(x)/2` over `16` and substitute `x^2 = 1 - y^2` |

### Circle-derivative polynomials of the angle parts (`§1`, program `_xy_circle_derivative`)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H24-07 | `D x = -y`, `D y = x` | `D(x^2 + 5 y^2) = 8 x y` | product rule: `D(x^2) = 2x(-y)`, `D(5y^2) = 10y(x)`, add |
| H24-08 | `D x = -y`, `D y = x` | `D((5 x^2 - 1) y) = 5 x^3 - 10 x y^2 - x` | product rule on `5x^2 y - y`: `5(D(x^2)y + x^2 D y) - D y` |
| H24-09 | `D x = -y`, `D y = x`, `P4(x) = (35 x^4 - 30 x^2 + 3)/8` | `D P4(x) = -(35 x^3 - 15 x) y / 2` | `P4'(x) = (140x^3 - 60x)/8 = (35x^3 - 15x)/2`, multiply by `D x = -y` |

### `Lambda` assembly and positivity (`§1`)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H24-10 | `nu`, `w` reals | `5nu/16 + 0 + w^2/32 + 15(1 - 3nu)/32 = (15 - 35nu + w^2)/32` | put every term over `32` and collect like terms |
| H24-11 | `0 < nu <= 1/4`, `w` real | `15 - 35 nu + w^2 > 0` | `35nu <= 35/4`, so `15 - 35nu >= 25/4 > 0`; add `w^2 >= 0` |

### Sign-of-`w` cross-check, mechanical part (`§5`)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H24-12 | `U = -(3/2) u1^2 + u2^2 + (w Y/4) u2` | `dU/du2 = 2 u2 + w Y/4` and `-dU/du1 = 3 u1` | read off the polynomial coefficients and differentiate |
| H24-13 | `2 u2 + w Y/4 = 0` | `u2 = -w Y/8` | subtract `wY/4` and divide by `2` |
| H24-14 | `z = -w Y1/8` | `2 z + w Y1/4 = 0` | substitute: `2(-wY1/8) + wY1/4 = -wY1/4 + wY1/4 = 0` |

### Order bookkeeping (`§2`-`§4`)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H24-15 | `e = p^2 z` | `e^2 = p^4 z^2` and `p^2 e = p^4 z` | add exponents `2+2=4` in each product |
| H24-16 | integer `n`; `R^{-(n+1)}` contributes `W^{n+1}` and `dt` contributes `W^{-2}` | net `W` exponent is `n-1`; for `n = 2, 3, 4` it is `1, 2, 3` | subtract exponents `(n+1)-2 = n-1`; substitute `n = 2, 3, 4` |
| H24-17 | `(p^2 Q)^{-(n+1)/2} = (1 + O(p^2))^k` with fixed `k`; a retained term is order `p^4` | the `Q` factor changes a `p^4` term only by `O(p^6)` | first correction of `(1+O(p^2))^k` is `O(p^2)`; multiply `4+2=6` |
| H24-18 | `X`, `Y1` change by relative `O(p^4)` over a circuit; retained terms are relative order `p^4` | freezing `X, Y1` changes a retained term by relative `O(p^4)`, absolute `O(p^8)` | multiply orders `4+4=8`; relative `8-4=4` |
| H24-19 | `u2` differs from `z` by `O(p)`; retained terms are relative order `p^4` | the deviation changes a retained term by absolute `O(p^5)`, relative `O(p)` | multiply orders `4+1=5`; relative `5-4=1` |
| H24-20 | declared order fact: the `n`-th circle multipole enters at relative order `p^(2n-4)` | every `n >= 5` circle term is `O(p^6)`, hence does not enter relative order `p^4` | `2n-4 >= 6` for `n >= 5`, and `6 > 4` |
| H24-21 | `a = I^2 = 1 + O(p^2)` acts as a constant factor on a relative `p^4` term | the correction is `O(p^6)`, hence does not enter relative order `p^4` | multiply `4+2=6`; `6 > 4` |
| H24-22 | the canonical-change remainder is `O(p^12)`; retained terms are `O(p^4)` | the remainder is `O(p^8)` smaller than the retained order | subtract exponents `12-4=8` |

## Coverage of every case of the child's claim

| Case of the child | Covered by | Status |
| --- | --- | --- |
| Mass factors `c2, c3, c4` of the multipole moments | H24-01 to H24-03 | eligible polynomial algebra |
| Angle parts `Phi_2, Phi_3, Phi_4` (quadratic, third, fourth) | H24-04 to H24-06 | eligible substitution/algebra on `x^2+y^2=1` |
| Circle derivative `d_theta` of each angle part | H24-07 to H24-09 | eligible polynomial differentiation |
| The three means `m2 = 0`, `m3 = w^2 X Y1/32`, `m4 = 15(1-3nu) X Y1/32` | derivative part H24-07 to H24-09; averaging in D1 | final values DROPPED (circle averages) |
| Kepler means of the second, third, fourth moments; pericentre-out-of-plane formula | none | DROPPED in full (D2, D14) |
| Legendre average / addition theorem and circle parts `P3(0)`, `P4(0)`, `P5(0)` | none | DROPPED (D3) |
| `Lambda` assembly and positivity | H24-10, H24-11 | eligible rational/order algebra |
| "Common `p^4` is `p^4` alone" wording and the `(25-45nu+w^2)/32` alternative | none | DROPPED as a remark (D10) |
| Order count: `W^(n-1)`, `Q`-powers, frozen `X,Y1`, frozen `u2`, `a = I^2`, `p^12` remainder | H24-15 to H24-22 | eligible exponent bookkeeping; analytic inputs DROPPED (D4, D5, D8) |
| Higher multipoles: `n=3` exact/`e^3`, `n=4` `e^2`, `n=5`, `n=6` circle parts | H24-20 (arithmetic only) | analytic order facts DROPPED (D13) |
| Completeness: no other relative-`p^4` term (the `sorry`) | none | DROPPED in full (D6) |
| Frame terms (`Omega`, drift of `X, Y1`) making term (4) | none | DROPPED (D7) |
| Sign-of-`w` cross-check: `U` partials, equilibrium, consistency | H24-12 to H24-14 | eligible coefficient algebra; `U`'s mean coefficients DROPPED (D9) |
| Torque rule and the `W^(n-1)` derivation from `R^{-(n+1)}` and `dt` | H24-16 (exponent arithmetic only) | the physical rule DROPPED (D5) |
| Sources, joins, and numerical `5/16` run | none | DROPPED (D12, D15) |

No case of the child is omitted: every eligible part is a row, and every other part is in DROPPED
with its reason.

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| D1 | the three circle-mean values `m2 = 0`, `m3 = w^2 X Y1/32`, `m4 = 15(1-3nu) X Y1/32`, and the moment values `mean(x^2 y^2)=1/8`, `mean(x^4 y^2)=1/16`, odd moments vanish | continuous circle averages of polynomial integrands: `A06` (integral) and `A15` (trigonometry); no chemlean integral term former. The derivative polynomials are H24-07 to H24-09; the averaging is not mechanical |
| D2 | Kepler means `_kepler_mean`, `_binom_half`, the exact second/third/fourth moment polynomials in `(e, y)`, and the constant `e^2` parts | rational averages over the eccentric anomaly with external rational half-moments fed to the prover; `A06`/`A15`, not proved inside chemlean |
| D3 | Legendre addition theorem `P4(0)P4(x) = 3P4(x)/8`, the circle parts `P3(0)P3(x) = 0`, `P5(0) = 0` | cited analytic circle average / Legendre addition theorem; a read fact, not finite algebra |
| D4 | multipole potential series, `|q|/R = O(p^2)`, the derivation of the relative order `p^(2n-4)`, and the `c_n` normalisation attributed to notes 183 and 105 | analytic multipole expansion read from cited sources; the `p^(2n-4)` formula is supplied as a declared order fact in H24-20 but not derived |
| D5 | torque rule join 1: `dC` over a circuit is, term by term, the circle mean of `-W^(n-1) d_theta Phi_n`; the identification `W^(n-1) = R^{-(n+1)}` times `dt = dtheta/W^2` | the physical torque rule and averaging are read joins to note 183; only the exponent arithmetic `(n+1)-2 = n-1` (H24-16) is eligible |
| D6 | completeness join 2 (the `sorry`): no term of relative order `p^4` other than (4) and the three listed enters `D0 C`; includes the canonical-change remainder (b), the finite-circuit averaging corrections (d) | unproved; open read join; an analytic order count needing the differentiated return-map estimates of note 183 section 1, which were not redone |
| D7 | the frame terms (`Omega`, drift of `X, Y1`) that make the term (4) | derived in other H22/H23 leaves and read joins; not a self-contained step here |
| D8 | the bounded-frozen-entries derivative-bound argument (join 4) that freezing `X, Y1, z` is an `O(p)` error | argued by reading note 183 with no derivative bounds redone; external analysis. The exponent arithmetic is H24-18 and H24-19, but the analytic bound is not claimed |
| D9 | sign-of-`w` join 3: the order of the two inner bodies in note 183 and the first two rows of note 101; and the circle means giving `U`'s quadratic part `-3/2 u1^2 + u2^2` and linear part `w(Y/4)u2` | read join to notes 183 and 101 (not re-read), plus circle averages (`A06`). Only the coefficient extraction from the stated `U` (H24-12 to H24-14) is eligible |
| D10 | the "not ill-posed" wording that the common factor is `p^4` and not `nu p^4`, and the remark that dividing out `nu p^4` would give `(25 - 45nu + w^2)/32` | the alternative coefficient is not an exact stated identity (it is not what dividing by `nu` gives term by term) and is not used; a remark with no mechanical obligation. `Lambda` itself is H24-10 |
| D11 | the combined estimate "freezing changes the answer by `O(p)` relative (`O(p^8)` absolute against the `p^4` scale)" | mixes the `X,Y1` and `u2` sources; the two clean exponent computations are H24-18 and H24-19, and the combined analytic statement is dropped to avoid importing it |
| D12 | cited sources note 183 (sections 3-4), note 105, note 101, note 184, and the float run `b_polar_averages.py` giving `5/16` | cited mathematical sources (some not re-read) and numerical evidence; a float run is a guess and decides nothing |
| D13 | higher-multipole exact order facts: `n=2` exact in `e`, the `n=3` `e^3` part `p^2 p^6 = p^8`, the `n=4` `e^2` part `p^8`, the `n=5` `e` part `p^2 p^4 p^2 = p^8`, `n=6` `p^8` | each relies on the analytic multipole expansion and its `e`-scaling beyond the pure arithmetic; D4. H24-20 keeps only the arithmetic comparison from the declared `p^(2n-4)` formula |
| D14 | `the_second_moment_for_pericentre_out_of_the_outer_plane_is_exact`, used in section 5 | a Kepler mean over the eccentric anomaly; `A06`/`A15`, same reason as D2 |
| D15 | wave-integral composition and any `A06`/`A15` atom not already listed, plus `--sorries`/`sorry` evaluation of the program | explicitly ineligible by the round rule; the program's single `sorry` is D6 |

## Boundary

This ledger is a mechanical decomposition, not a proof of the child. It does not evaluate any
circle mean, any Kepler mean, or any torque, and it does not establish the completeness of the
`p^4` terms; those are D1-D6. Every eligible row is one exact implication checkable as finite
algebra, order, substitution, or quotient/remainder by current chemlean. Nothing here is weakened,
and no row is a self-declared strict closure. `--sorries` on `general_theorem.chem.py` is unchanged.
