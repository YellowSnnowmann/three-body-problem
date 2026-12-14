# m1-extract-s1t: mechanical micro-ledger for child s1-tidal-force-and-potential-bounds-general under parent S1

Date: 2026-12-14. Read-only extraction. No proof program is written and no existing file is
edited. This file adds one ledger and closes nothing.

## Scope and sources

Parent **S1** is the tidal-force-and-potential-bounds node. Its dependency line in
`three_bodies/leaves/r2-g9-t3-effective-thresholds.md` reads "tidal force and potential
constants, yes, s1-tidal-force-and-potential-bounds-general (one Taylor sorry)". The child
covered here is the all-masses version, `s1-tidal-force-and-potential-bounds-general`.

Read for this extraction: `three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.md`
in full; `three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py` in full; and
`three_bodies/leaves/r2-g10-textbook-taylor-remainder-force.chem.py`, the sibling program that
already checks the same scalar polynomials, to judge what current chemlean proves. The prover
header `src/chemlean/prover.py` was read for what `show` accepts (rational functions,
polynomial inequalities by nonnegative sums, `given`, `exact`, `sorry`). No other leaf or
source was read. The notes named in the child (87 section 2, 41 section 1) were not reread
here and nothing below rests on them.

## The exact remaining claim

The child proves by hand, for all positive masses, every `0 < theta < 1`, `r <= theta R`, and
`R >= S0`, with `s = 1 - theta`, the six bounds and the potential statement

1. `|T| <= C1 r/R^3`, `C1 = 2 m3/s^3`;
2. `|T - T0| <= C2 r^2/R^4`, `C2 = 3 m3 (l1^2+l2^2)/s^4 <= 3 m3/s^4`;
2'. `|T - T0 - (m3 delta/2) D^2F(Y)[q,q]| <= C2' r^3/R^5`,
    `C2' = 4 m3 (l1^3+l2^3)/s^5 <= 4 m3/s^5`;
3. `|Y'' + m_tot N/R^2| <= C3 r^2/R^4`, `C3 = 3 m_tot l1 l2/s^4 <= (3/4) m_tot/s^4`;
4. `|Psi*| <= C4 r^2/R^3`, `C4 = m3/s^3`;
5. `|grad_Y Psi*| <= C5 r^2/R^4`, `C5 = 3 m3/s^4`;
6. `grad_q Psi* = T` and `|Psi* - Psi0| <= (C2/3) r^3/R^4`,

together with the values at `theta = 1/2` and the `1 <-> 2` symmetry of the constants. The
program checks only four scalar facts and marks the analytic part one named sorry
`taylor_remainder_and_segment_steps`. The remaining claim is therefore the theorem as stated,
with the analytic steps still to be supplied. The binders are

    m1, m2, m3 > 0;  M = m1+m2;  m_tot = M+m3;
    l1 = m2/M, l2 = m1/M, delta = l2-l1;
    0 < theta < 1,  s = 1-theta;  r = |q| > 0, R = |Y| > 0,  r <= theta R.

## Method and drop rule

A row is **eligible** only when it is a self-contained elementary implication that current
chemlean can check: a finite polynomial identity, an order step, a substitution, or a
quotient/remainder step, with exact rational or symbolic hypotheses. Explicit scalar hypotheses
are used only as the exact antecedents of that one step; no desired conclusion is written as a
hypothesis. A row is **dropped** if it needs A06 (definite integral or FTC), A15 (symbolic
trigonometry), the wave-integral composition, a cited mathematical source, an unproved
read-only join, external analysis, or numerical evidence. No row below uses A15 or a wave
integral; none is imported by the child.

## Coverage of the child's cases

| Case of the claim | Eligible rows | Dropped pieces (ids below) |
| --- | --- | --- |
| section 2, first derivative norm | S1T-M01, S1T-M02 | S1T-D03, S1T-D08 |
| section 2, second derivative norm | S1T-M03, S1T-M04, S1T-M05 | S1T-D03 |
| section 2, third derivative norm | S1T-M06, S1T-M07, S1T-M08, S1T-M09 | S1T-D03, S1T-D04 |
| bound 1, `|T| <= C1 r/R^3` | S1T-M27 | S1T-D01, S1T-D08, S1T-D14 |
| bound 2, `|T-T0| <= C2 r^2/R^4` | S1T-M11, S1T-M19, S1T-M28 | S1T-D05, S1T-D07 |
| bound 2', octupole form | S1T-M12, S1T-M13, S1T-M16, S1T-M20, S1T-M29, S1T-M30 | S1T-D06, S1T-D07 |
| bound 3, `|Y''+m_tot N/R^2|` | S1T-M10, S1T-M14, S1T-M21 | S1T-D09 |
| bound 4, `|Psi*|` | S1T-M22 | S1T-D10 |
| bound 5, `|grad_Y Psi*|` | S1T-M26 | S1T-D13, S1T-D14 |
| bound 6, exact potential | S1T-M23 | S1T-D11, S1T-D12 |
| constants at `theta = 1/2` | S1T-M24, S1T-M25 | none |
| mass domain and mass fractions | S1T-M10 to S1T-M18 | none |
| `1 <-> 2` symmetry of constants | S1T-M31 | S1T-D19 |
| segment geometry | S1T-M32, S1T-M33 | S1T-D14 |
| sharpness as `theta -> 0` | none | S1T-D17 |
| joins and sources | none | S1T-D15, S1T-D16, S1T-D18 |
| unconditional theorem / closure | none | S1T-D20 |

## Eligible obligations

Notation: vectors are in `R^3`; `c = z.h`; `C2 = (15c^2-3)/2` and `C3 = (15c-35c^3)/2` in
rows about the third derivative; `s = 1-theta`. Route names in parentheses are the kind of
chemlean step, not a proof file.

### A. Scalar derivative algebra

**S1T-M01 — first derivative polynomial bound (order).**
Hyp: `c` real, `c^2 <= 1`. Concl: `1 + 3 c^2 <= 4`.
Step: `c^2 <= 1` gives `3 c^2 <= 3`; add 1. (Already the shape of
`first_derivative_norm_squared` in the sibling program.)

**S1T-M02 — first derivative norm identity (algebra).**
Hyp: `|z| = |h| = 1`, `c = z.h`, `v = h - 3 c z`. Concl: `|v|^2 = 1 + 3 c^2`.
Step: expand `|v|^2 = |h|^2 - 6c(z.h) + 9c^2|z|^2 = 1 - 6c^2 + 9c^2`.

**S1T-M03 — perpendicular decomposition (algebra).**
Hyp: `|z| = |h| = 1`, `c = z.h`, `w = h - c z`. Concl: `z.w = 0` and `|w|^2 = 1 - c^2`.
Step: `z.w = c - c = 0`, then `1 = |h|^2 = c^2 + |w|^2`.

**S1T-M04 — second derivative norm identity (algebra).**
Hyp: `|z| = 1`, `z.w = 0`, `|w|^2 = 1-c^2`, `v = (9c^2-3) z - 6c w`.
Concl: `|v|^2 = 45 c^4 - 18 c^2 + 9`.
Step: expand, the cross term `2(9c^2-3)(-6c)(z.w)` vanishes, substitute `|w|^2`, collect.

**S1T-M05 — second derivative polynomial bound (algebra/order).**
Hyp: `c^2 <= 1`. Concl: `45 c^4 - 18 c^2 + 9 <= 36`.
Step: `36 - (45c^4-18c^2+9) = 9(1-c^2)(5c^2+3)`, a product of nonnegative factors. (In the
child program as `second_derivative_polynomial_identity` and
`second_derivative_norm_squared_is_at_most_36`.)

**S1T-M06 — third derivative norm identity (algebra).**
Hyp: `|z| = |h| = 1`, `c = z.h`, `v = C3 z + C2 h`.
Concl: `|v|^2 = C3^2 + 2c C3 C2 + C2^2`.
Step: `|v|^2 = C3^2|z|^2 + 2C3C2(z.h) + C2^2|h|^2`.

**S1T-M07 — third derivative polynomial bound (algebra/order).**
Hyp: `c^2 <= 1`, `C2, C3` as above. Concl: `C3^2 + 2c C3 C2 + C2^2 <= 16`.
Step: `16 - (C3^2+2cC3C2+C2^2) = (5/4)(1-c^2)(35c^4+2c^2+11) >= 0`. (In the child program as
`third_derivative_polynomial_identity` and `third_derivative_norm_squared_is_at_most_16`.)

**S1T-M08 — third derivative magnitude 24 (order).**
Hyp: `a >= 0`, `a^2 <= 16`, and `|D^3F(z)[h,h,h]| = 6a` for `|z| = |h| = 1`.
Concl: `|D^3F(z)[h,h,h]| <= 24`.
Step: `a^2 <= 16` and `a >= 0` give `a <= 4`; multiply by 6.

**S1T-M09 — truncated generating series (algebra).**
Hyp: `p = 1 + 2ct + t^2`, `S = 1 - 3ct + C2 t^2 + C3 t^3`, with `C2, C3` as above.
Concl: `S^2 p^3 - 1 = t^4 Q(t,c)` for the explicit polynomial `Q` of the sibling program.
Step: expand `S^2 p^3 - 1` and collect; the coefficients of `t^0, t^1, t^2, t^3` vanish. (Same
identity as `gegenbauer_series_is_correct_to_order_three`.)

### B. Mass fractions

All rows B take `l1, l2 > 0` and `l1 + l2 = 1` unless stated.

**S1T-M10 — product bound.** Concl: `l1 l2 <= 1/4`. Step: `(l1-l2)^2 = 1 - 4 l1 l2 >= 0`.
**S1T-M11 — sum of squares.** Concl: `l1^2 + l2^2 <= 1`. Step: `= (l1+l2)^2 - 2l1l2 = 1 - 2l1l2`.
**S1T-M12 — sum of cubes.** Concl: `l1^3 + l2^3 <= 1`. Step: `= 1 - 3 l1 l2 (l1+l2) = 1 - 3l1l2`.
**S1T-M13 — difference of squares.** Concl: `l2^2 - l1^2 = l2 - l1`. Step: `(l2-l1)(l2+l1) = l2-l1`.
**S1T-M14 — the cancellation factor.** Concl: `l1 l2^2 + l2 l1^2 = l1 l2`. Step: `l1l2(l1+l2)`.
**S1T-M15 — asymmetry is below one.** Concl: `-1 < l2 - l1 < 1`. Step: `l2-l1 = 2l2-1` with
`0 < l2 < 1`.
**S1T-M16 — delta in masses.** Hyp: `M = m1+m2 > 0`, `l1 = m2/M`, `l2 = m1/M`.
Concl: `l2 - l1 = (m1-m2)/M`. Step: subtract the two fractions.
**S1T-M17 — each fraction is below one.** Concl: `0 < l1 < 1` and `0 < l2 < 1`.
Step: `l1 = m2/M` and `0 < m2 < M`; same for `l2`.

### C. Constants and the value at theta = 1/2

**S1T-M18 — the gap is positive and below one.** Hyp: `0 < theta < 1`, `s = 1-theta`.
Concl: `0 < s < 1`. Step: subtract from 1 in the order.
**S1T-M19 — C2 against 3 m3/s^4.** Hyp: `m3 > 0`, `s > 0`, `l1^2+l2^2 <= 1`.
Concl: `3 m3 (l1^2+l2^2)/s^4 <= 3 m3/s^4`. Step: multiply the bound by `3m3/s^4 > 0`.
**S1T-M20 — C2' against 4 m3/s^5.** Hyp: `m3 > 0`, `s > 0`, `l1^3+l2^3 <= 1`.
Concl: `4 m3 (l1^3+l2^3)/s^5 <= 4 m3/s^5`. Step: multiply by `4m3/s^5 > 0`.
**S1T-M21 — C3 against (3/4) m_tot/s^4.** Hyp: `m_tot > 0`, `s > 0`, `l1 l2 <= 1/4`.
Concl: `3 m_tot l1 l2/s^4 <= (3/4) m_tot/s^4`. Step: multiply by `3m_tot/s^4 > 0`.
**S1T-M22 — C4 is half of C1.** Hyp: `C1 = 2m3/s^3`, `C4 = m3/s^3`.
Concl: `C4 = C1/2`. Step: divide the two formulas.
**S1T-M23 — the comparison constant of bound 6.** Hyp: `C2 = 3m3(l1^2+l2^2)/s^4`.
Concl: `C2/3 = m3(l1^2+l2^2)/s^4`. Step: divide by 3.
**S1T-M24 — constants at theta = 1/2.** Hyp: `theta = 1/2`. Concl:
`2/(1-theta)^3 = 16`, `3/(1-theta)^4 = 48`, `(3/4)/(1-theta)^4 = 12`,
`1/(1-theta)^3 = 8`, `4/(1-theta)^5 = 128`. Step: `1-theta = 1/2`, evaluate the powers.
(In the child program as `constants_at_theta_one_half`.)
**S1T-M25 — the five constants at theta = 1/2.** Hyp: `theta = 1/2` and the definitions of
`C1, C2, C2', C3, C4, C5`. Concl: `C1 = 16m3`, `C2 <= 48m3`, `C2' <= 128m3`,
`C3 <= 12m_tot`, `C4 = 8m3`, `C5 = 48m3`. Step: substitute the S1T-M24 values into
S1T-M19 to S1T-M21.
**S1T-M26 — bound 5 scalar composition.** Hyp: `m3 > 0`, `s > 0`, `K <= 6 r^2/(sR)^4`,
`C5 = 3m3/s^4`. Concl: `(m3/2) K <= C5 r^2/R^4`.
Step: `(m3/2)(6r^2/(s^4R^4)) = 3m3 r^2/(s^4R^4) = C5 r^2/R^4`.
**S1T-M27 — bound 1 constant substitution.** Hyp: `C1 = 2m3/s^3`, `s = 1-theta`.
Concl: `2 m3 r/(sR)^3 = C1 r/R^3`. Step: `(sR)^3 = s^3R^3`; substitute `C1`.

### D. Assembly arithmetic and the segment

**S1T-M28 — two-arm first-order coefficient.** Hyp: `r, R, s > 0`,
`a1 <= 3 l1^2 r^2/(sR)^4`, `a2 <= 3 l2^2 r^2/(sR)^4`.
Concl: `a1 + a2 <= 3 (l1^2+l2^2) r^2/(sR)^4`. Step: add the two inequalities and collect.
**S1T-M29 — two-arm second-order coefficient.** Hyp: `r, R, s > 0`,
`b1 <= 4 l1^3 r^3/(sR)^5`, `b2 <= 4 l2^3 r^3/(sR)^5`.
Concl: `b1 + b2 <= 4 (l1^3+l2^3) r^3/(sR)^5`. Step: add and collect.
**S1T-M30 — the asymmetry factor, delta >= 0.** Hyp: `m3 > 0`, `delta >= 0`, `a >= 0`,
`a <= 6 r^2/R^4`, `r, R > 0`. Concl: `(m3 delta/2) a <= 3 m3 delta r^2/R^4`.
Step: multiply by `(m3 delta/2) >= 0` and use `(m3 delta/2) * 6 = 3 m3 delta`. The case
`delta <= 0` is the same row with `delta` replaced by `-delta`.
**S1T-M31 — the constants are symmetric in 1 and 2.** Hyp: `l1 = m2/M`, `l2 = m1/M`, and the
definitions of `C1, C2, C2', C3, C4, C5`. Concl: exchanging `m1` and `m2` (so `l1 <-> l2`
and `delta -> -delta`) leaves `C1, C2, C2', C3, C4, C5` unchanged.
Step: `l1^2+l2^2`, `l1^3+l2^3` and `l1 l2` are symmetric, `m3`, `m_tot`, `s` are unchanged.
**S1T-M32 — segment scalar consequence.** Hyp: `rho = |Y + s q|` with `rho >= R - |s| r`,
`|s| <= 1`, `0 <= r <= theta R`, `0 < theta < 1`. Concl: `rho >= (1-theta) R`.
Step: `rho >= R - |s|r >= R - r >= R - theta R`.
**S1T-M33 — the segment parameter is below one in size.** Hyp: `l1, l2 > 0`, `l1+l2 = 1`,
`s` in the interval `[-l2, l1]`. Concl: `|s| <= 1`. Step: `l1 < 1` and `l2 < 1` bound both
ends.

## Dropped pieces and why each is ineligible

Each entry names the criterion: **A06** (definite integral or FTC), **S** (cited source),
**J** (unproved read-only join), **E** (external analysis), **N** (numerical evidence). No
piece here needs A15 or the wave-integral composition.

| id | dropped piece | why ineligible |
| --- | --- | --- |
| S1T-D01 | `T = -m3 int_{-l2}^{l1} DF(Y+s q) q ds`, the integral representation of the tidal force (bound 1). | Fundamental theorem of calculus along a segment. A06. The scalar constant arithmetic is S1T-M27. |
| S1T-D02 | Taylor with integral remainder (A) and (B) of the child, section 3. | FTC and Taylor's theorem. A06 and E. |
| S1T-D03 | `D^kF(z)[h,...,h]` is `k!` times the `t^k` coefficient of `F(z+th)`, and homogeneity of degree `-(k+2)`. | Real-analytic Taylor uniqueness and the identification of derivatives with series coefficients; read join J2/J3 of the child. E and J. The finite polynomial identities are S1T-M02 to S1T-M09. |
| S1T-D04 | The Gegenbauer generating function of `(1+2ct+t^2)^{-3/2}` and uniqueness of its series. | Cited standard generating function plus analytic uniqueness. S and E. The finite truncation check is S1T-M09. |
| S1T-D05 | Bound 2: `F(Y-l2q) - F(Y+l1q) = -DF(Y)q + E` with `|E| <= 3(l1^2+l2^2) r^2/(sR)^4`. | Uses S1T-D02 (Taylor remainder) and S1T-D03. A06, E, J. The coefficient addition is S1T-M28. |
| S1T-D06 | Bound 2': the order-two Taylor form (B) and `|remainder| <= 4(l1^3+l2^3) r^3/(sR)^5`. | Uses S1T-D02 and S1T-D03. A06, E, J. The coefficient addition is S1T-M29. |
| S1T-D07 | Bound 2': the absolute-value norm combination `|T-T0| <= 3m3|delta| r^2/R^4 + C2' r^3/R^5`. | Needs the triangle inequality for `R^3` norms and absolute values of vector quantities; chemlean has no vector term former or norm rule, so this is an unproved read-only join about norms, not a scalar polynomial step. J. The scalar multiplication is S1T-M30. |
| S1T-D08 | `||DF(z)|| = 2/rho^3` and `|D^kF| <= 2,6,24` at general `rho`; hence bound 1's `m3 * 2r/(sR)^3`. | Operator norm (spectral) and homogeneity (S1T-D03), then S1T-D01. E and J. The scalar squared-norm bounds at unit vectors are S1T-M01 to S1T-M08. |
| S1T-D09 | The equation for `Y''`, the cancellation `l2 l1 DF q - l1 l2 DF q = 0`, and bound 3's Taylor remainder. | Derivation from Newton's equations (hand/read join) plus S1T-D02. J and A06. The finite cancellation factor is S1T-M14 and the constant bound is S1T-M21. |
| S1T-D10 | Bound 4: `|Psi*| <= int_0^1 C1 t r^2/R^3 dt = (C1/2) r^2/R^3`. | Definite integral of `t`. A06. The arithmetic `C4 = C1/2` is S1T-M22. |
| S1T-D11 | Bound 6: `Phi`, `grad phi = -F`, `grad_q Phi = T`, and `grad_q Psi* = T` by the fundamental theorem. | Differentiation (chain and product rules) and FTC. A06 and E. |
| S1T-D12 | Bound 6: `Psi0 = m3(3(q.N)^2-r^2)/(2R^3)` and `|Psi* - Psi0| <= (C2/3) r^3/R^4`. | `int_0^1 t dt = 1/2` and `int_0^1 t^2 dt = 1/3`. A06. The constant `C2/3` is S1T-M23. |
| S1T-D13 | Bound 5: the formula for `grad_Y Psi*`, the cancellation of `psi'(0)`, and Taylor's remainder for `psi`. | Differentiation under the integral and Taylor remainder. A06 and E. The scalar composition is S1T-M26. |
| S1T-D14 | The reverse triangle inequality `|Y+s q| >= R - |s| r` and the segment bound `|Y+s q| >= (1-theta)R` as a vector statement. | Vector norm axiom with no chemlean term former. J. Its scalar consequence, given `rho >= R - |s|r`, is S1T-M32; the parameter bound is S1T-M33. |
| S1T-D15 | The Kepler inequality `r <= a(1+e) < 2 a_hi` and the choice `S0 = 2 a_hi/theta` (J4b). | Unproved read-only join about osculating elements. J. The theorem needs only the explicit hypothesis `r <= theta R`. |
| S1T-D16 | Float evidence J5: 200000 random draws with ratio at most 0.9995. | Numerical evidence. N. |
| S1T-D17 | Sharpness of `C1` as `theta -> 0`, with `q || N` giving `T0 = 2m3 q/R^3`. | A limit `theta -> 0` and the identification of `T0`. E. |
| S1T-D18 | Uses of notes 87 and 41, and the claim that the constants here are new. | Cited sources and read joins; nothing in the child rests on them. S and J. |
| S1T-D19 | The equations of motion from Newton's law, and the reduction to other far bodies by relabelling. | Physics derivation and a relabelling read join. J and E. Only the `1 <-> 2` constant symmetry is scalar (S1T-M31). |
| S1T-D20 | The unconditional theorem as one closed statement. | Depends on S1T-D01 to S1T-D14. The eligible rows are a mechanical skeleton only; no strict closure is claimed. |

## Joins made by reading

No program checks these, and no eligible row rests on them.

- **J-deriv.** The formulas for `D^2F` and `D^3F` and the derivative-as-coefficient
  identification are read from the child's sections 2 and 3; dropped as S1T-D03.
- **J-series.** The generating function and the uniqueness of the series are read; dropped as
  S1T-D04.
- **J-taylor.** Taylor with integral remainder and the segment norm bound are the child's
  named sorry; dropped as S1T-D02 and S1T-D14.
- **J-kepler.** `r <= a(1+e)` is a read join; dropped as S1T-D15 and not needed.
- **J-dynamics.** The equations of motion and the potential construction are read; dropped as
  S1T-D09 and S1T-D11.

## What this ledger does not do

It does not write or run a proof program. It does not edit any existing file. It does not
declare the child or parent S1 strict or closed. The eligible rows certify only the finite
scalar algebra, the mass-fraction order facts, the constant arithmetic, the `theta = 1/2`
values, the `1 <-> 2` symmetry, and the scalar segment consequence. The analytic content of
bounds 1 to 6 and the exact-potential identity remain dropped and open, so no row above may be
read as closing the child.
