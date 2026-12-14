# m1-extract-r6-forced-eccentricity: mechanical micro-ledger for child r6-forced-eccentricity under parent R

Date: 2026-12-14. Read-only extraction. This file adds no proof program and edits no existing
file. It does not close the child, node R, B or D, and claims no strict closure. Every eligible
row is one self-contained elementary implication; every excluded piece is named in DROPPED with
its reason.

## Sources, and read status

- **Read in full:** [`r6-forced-eccentricity.md`](r6-forced-eccentricity.md) (323 lines) and
  [`r6-forced-eccentricity.chem.py`](r6-forced-eccentricity.chem.py) (480 lines).
- **Ran, read-only:** `uv run chemlean --sorries three_bodies/leaves/r6-forced-eccentricity.chem.py`
  prints `not finished (20 theorems; resting 3 on sorry, 1 on assumptions)`. The three `sorry`
  theorems are `averaging_remainder_is_small`, `outer_orbit_corrections_are_relatively_small`,
  `the_equal_mass_case_is_circular_to_all_orders_in_the_mean`. The other seventeen are exact
  rational or Gaussian-rational algebra and pass. None of the three is discharged here.
- **Directly linked dependency ledgers read:** [`m1-extract-r.md`](m1-extract-r.md), the parent
  R ledger, in full (297 lines); and the header and sections 0-1 of
  [`r2-g6-r-circular-sorryB-parabolic-outer-orbit.md`](r2-g6-r-circular-sorryB-parabolic-outer-orbit.md),
  only to fix the status of sorry B (it is stated as proved by hand there, with analytic joins).
- **Not read, nothing below rests on them:** `r1-parabolic-asymptotics.md` (only quoted inside
  r6), notes 41, 180, 182 and 183, and every paper (Kozai, Lidov, Ford-Kaula-Tremaine, Naoz).

## Rule used

Eligible: one self-contained implication over rationals, real scalars, formal Laurent
polynomials in `z, w` (with `i^2 = -1`), or finite mass cases, with exact antecedents and **one**
proof step: a substitution, an expansion, a rearrangement, a sign division, an addition of two
inequalities, an order comparison, or a quotient/remainder reduction. A scalar or geometric fact
enters only as the exact antecedent of the implication. No desired conclusion is placed among a
row's hypotheses. Dropped: anything needing A06 (FTC2), A15 (symbolic trigonometry), wave-integral
composition, a cited mathematical source, an unproved read-only join, external analysis
(integration, integration by parts, limits, Gronwall, compactness), or numerical evidence.

Tags. **CHECKED** = the carrying program proves exactly this row (theorem named). **CHECKABLE** =
follows by the one named step from the stated antecedents using a current chemlean construct
(`show`, `exact`, `unknown`/`given`, `sqrt`); not a new program and not executed here. No row uses
a float. `z = exp(i phi)`, `w = exp(i theta)` are formal symbols only in the algebraic rows; the
reading that they are phases is a dropped join (R6FE-D4, -D6, -D18).

Legend for the formal circle data used in rows 11-28: `q = ((z+z^-1)/2, (z-z^-1)/(2i), 0)`,
`v = sigma*(-(z-z^-1)/2, (z+z^-1)/(2i), 0)`, `Yhat = ((w+w^-1)/2, (w-w^-1)/(2i), 0)`. These are
Laurent polynomials, not trigonometric functions.

## 0. The exact remaining claim

From r6 sections 5-7. Setting: inner pair `m1, m2`, `m = m1+m2`, `a_m = m2/m`, `b_m = m1/m`,
`q = x1-x2`, `kappa = G m`, third mass `m3`, `Y` = third body minus pair centre, `R = |Y|`,
`d = (m2-m1)/m`; outer parabolic with `R'^2 = 2K/R`, `K = G(m+m3)`; `mu3 = m3/m`; `sigma = +-1`
the inner spin sign. The child's claim, conditional on sorries A and B:

> Let the inner orbit tend to a circle, `E_inf = 0`, semi-major axis `a_inf`; let `d != 0` and,
> in space, `cos^2 iota_inf != 1/5`. Then as `R -> inf`,
> `E(R) = i sigma (3 sqrt2/16) d mu3 sqrt(kappa/K) (a_inf/R)^(5/2) e^(i theta_inf)(1 + O(R^-1/2))`
> (planar), and in space with the factor `(1-5 cos^2 iota_inf)(hhat x Yhat)_inf`; hence
> `e(R)^2 = C^2 (a_inf/R)^5 (1+O(R^-1/2))`, `C^2 = (9/128)(m1-m2)^2 m3^2/(m^3(m+m3))`.
> The order `R^-5/2` is one power below the note-41 allowance `R^-3/2`, and `5/2 > 1/2 + delta`
> for every `delta < 2`, so the note-182 hypothesis `e >= R^(-1/2-delta)` fails at a circular
> limit. In the equal-mass case `d = 0`: no secular source at `e = 0`, and `e(R)` is the forced
> oscillation of order `R^-3` (sorry C beyond finite order).

For node R this child supplies a **negative** result: at a departure with a circular limit the
eccentricity is far below the thresholds that notes 41 and 182 assume, so neither note constrains
that case. The remaining blockers are exactly the three sorries, the joins J1-J6, the spatial
plane motion, and the general parity argument; the eligible rows below are the exact algebra that
does not need them.

## 1. Coverage of every case of the child's claim

| case of the child | eligible rows | dropped / not eligible |
| --- | --- | --- |
| setting algebra: mass ratios, `d`, `kappa/K` | R6FE-01, -02, -05, -06 | — |
| quadrupole force coefficient (degree 1) | R6FE-07, -08 | R6FE-D4 (force identification) |
| octupole force coefficient (degree 2) | R6FE-09, -10 | R6FE-D4 |
| planar, prograde `sigma=+1`, Fourier data | R6FE-11 to -24 | R6FE-D6, -D18 |
| planar, retrograde `sigma=-1` | R6FE-17, -47 | R6FE-D6 |
| quadrupole secular source at `e=0` | R6FE-11, -12, -18, -30 | R6FE-D1 (averaging read) |
| octupole secular source at `e=0` | R6FE-13, -14, -29 | R6FE-D1 |
| degree 3 at `e=0` | R6FE-15 | R6FE-D7 |
| degree 4 at `e=0` | R6FE-16 | R6FE-D7 |
| the general all-degree parity statement (any `j`) | R6FE-18 (concrete `j=1..4`: -12, -15, -16) | R6FE-D7 |
| forced oscillation and its amplitude | R6FE-19 to -23, -25, -26 | R6FE-D10 |
| octupole oscillating-part bound `111/64` | R6FE-24 | R6FE-D18 |
| quadrupole linearisation in `e` | R6FE-27, -28 | R6FE-D6, -D1 |
| spatial octupole source and factor | R6FE-29, -32, -33 | R6FE-D17 |
| spatial quadrupole source zero | R6FE-30 | R6FE-D17 |
| special direction `cos^2 iota = 1/5` | R6FE-31 | R6FE-D8 |
| planar as `y3 = 0` special case | R6FE-26 | R6FE-D22 |
| tail constant (two ways) | R6FE-34 to -38 | R6FE-D20 |
| leading coefficient `C^2`, samples | R6FE-39 to -41 | — |
| order `R^-5/2` bookkeeping | R6FE-42, -44 | R6FE-D19 |
| modulus `e^2 = C^2 (a/R)^5` | R6FE-43 | R6FE-D19 |
| note-41 allowance `R^-3/2` comparison | R6FE-44 | R6FE-D15 |
| note-182 threshold `R^(-1/2-delta)` | R6FE-45 | R6FE-D16 |
| unequal masses (`m1<m2` and `m1>m2`) | R6FE-02, -05, -46 | R6FE-D19 |
| equal masses `d=0` | R6FE-03, -04, -39, -41, -46, -48 | R6FE-D9 |
| outer orbit `R(t)`, `theta(t)` | none | R6FE-D2 |
| averaging remainder along the orbit | none | R6FE-D1 |
| spatial plane motion, `iota` drift | none | R6FE-D17 |
| `e(R) != 0` at every finite `R` | none | R6FE-D14 |
| reading corrections in r6 section 0 | R6FE-05, -31, -32, -33, -39, -40, -43 | R6FE-D14, -D13, -D22 |
| float evidence, section 8 | none | R6FE-D11, -D21 |

No case is omitted: each is either assigned eligible rows or entered in DROPPED.

## 2. Eligible obligations (dependency order)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| R6FE-01 | `m1>0`, `m2>0`, `m=m1+m2`, `a_m=m2/m`, `b_m=m1/m` | `a_m + b_m = 1` | put over `m`: `(m2+m1)/m = m/m` [CHECKED: `the_dipole_cancels_...`] |
| R6FE-02 | as R6FE-01 | `a_m^2 - b_m^2 = (m2-m1)/m` | factor `(m2^2-m1^2)/m^2 = (m2-m1)(m2+m1)/m^2` [CHECKED: same theorem] |
| R6FE-03 | `a=b>0`, `j` in `{2,4,6}` | `a^j - b^j = 0` | substitute `a=b` [CHECKED: `the_octupole_factor_vanishes...`] |
| R6FE-04 | `a>0` | `-(a^3) - a^3 = -2 a^3 != 0` | collect and use `a^3>0` [CHECKED: same theorem] |
| R6FE-05 | `d=(m2-m1)/m`, `m>0` | `abs(d)=abs(m1-m2)/m`, and `d=0` iff `m1=m2` | pull `m>0` out of the modulus; a quotient is zero iff its numerator is [CHECKABLE] |
| R6FE-06 | `G>0`, `kappa=G m`, `K=G(m+m3)`, `m>0`, `m3>0` | `sqrt(kappa/K) = sqrt(m/(m+m3))` | cancel the positive `G` under the positive square root [CHECKABLE] |
| R6FE-07 | `Y.Y=1`, formal `q`; `F(Y+lambda q)=(Y+lambda q)(1+2 lambda(q.Y)+lambda^2(q.q))^(-3/2)` | the `lambda` coefficient of `F(Y+lambda q)` is `q-3(q.Y)Y` | expand `(1+u)^(-3/2)=1-(3/2)u+O(u^2)` and collect `lambda` [CHECKED: `the_quadrupole_force_is_minus_G1`] |
| R6FE-08 | `a_m+b_m=1`; `f_2 = G m3 * [lambda-coefficient of F(Y-a_m q)-F(Y+b_m q)]`; `Y.Y=1` | `f_2 = G m3 (3(q.Y)Y - q)` | the difference is `(-a_m-b_m)(q-3(q.Y)Y) = -(q-3(q.Y)Y)`; substitute [CHECKABLE] |
| R6FE-09 | `Y.Y=1`, formal `q` | the `lambda^2` coefficient of `F(Y+lambda q)` is `(1/2)[15(q.Y)^2 Y - 6(q.Y)q - 3(q.q)Y]` | expand to `lambda^2`; coefficients `-3/2` and `15/8`, collect [CHECKED: `the_octupole_force_is_G2`] |
| R6FE-10 | `a_m^2-b_m^2=(m2-m1)/m=d`; `f_3 = G m3 * [lambda^2-coefficient of F(Y-a_m q)-F(Y+b_m q)]` | `f_3 = G m3 d (1/2)[15(q.Y)^2 Y - 6(q.Y)q - 3(q.q)Y]` | the difference coefficient is `(a_m^2-b_m^2)G_2 = d G_2`; substitute [CHECKABLE] |
| R6FE-11 | formal circle data; `f = 3(q.Yhat)Yhat - q`; `B = 2(v.f)q - (q.v)f - (q.f)v` | `B = -(i/2)z -(9i/4)z^-1 w^2 +(3i/4)z^3 w^-2` | multiply out in `Q(i)[z^+-1,w^+-1]` and collect [CHECKED: `the_quadrupole_series_...`] |
| R6FE-12 | as R6FE-11 | coefficient of `z^0` in `B` is `0` | all `z`-exponents of `B` are odd; read off [CHECKED: same theorem] |
| R6FE-13 | formal circle data; `f = G_2`; `B` as R6FE-11 | `B = -(15i/16)[3 z^-2 w^3 + w + (1/5)z^2 w^-1 - z^4 w^-3]` | multiply out and collect [CHECKED: `the_octupole_series_...`] |
| R6FE-14 | as R6FE-13 | coefficient of `z^0` in `B` is `-(15i/16)w` | read off the `z^0` terms [CHECKED: `the_octupole_secular_source...`] |
| R6FE-15 | formal circle data; `f = G_3` (degree-3 series coefficient) | coefficient of `z^0` in `B` is `0` | multiply out; the constant term vanishes [CHECKED: `the_secular_rate..._odd_degree`] |
| R6FE-16 | formal circle data; `f = G_4` (degree-4 series coefficient) | coefficient of `z^0` in `B` is nonzero, and its `w^1` coefficient has `abs2 > 0` | multiply out; read the nonzero Gaussian rational [CHECKED: `the_degree_four_source...`] |
| R6FE-17 | formal circle data with `sigma=-1`, and with `sigma=+1`; `B_sigma` the bracket | `B_(-1) = -B_(+1)` for `j=1,2,3,4` | `B` is linear in `v`, `v(-1)=-v(1)`, and `q.v=0` kills the `(q.v)f` sign [CHECKED: `a_retrograde_inner_orbit_flips...`] |
| R6FE-18 | `P` a Laurent polynomial in `z` with every `z`-exponent odd | coefficient of `z^0` in `P` is `0` | `z^0` has even exponent; no monomial equals it [CHECKABLE] |
| R6FE-19 | `z,w` formal; `osc = -(1/2)z +(9/4)z^-1 w^2 +(1/4)z^3 w^-2`; `D_z(z^k)=i k z^k` | `D_z(osc) = -(i/2)z -(9i/4)z^-1 w^2 +(3i/4)z^3 w^-2` | differentiate monomials: `i k c_k z^k` with `k=1,-1,3` [CHECKED: `the_quadrupole_forced_eccentricity...`] |
| R6FE-20 | real `c1,c2,c3` with `abs(c1)=1/2`, `abs(c2)=9/4`, `abs(c3)=1/4` | `abs(c1)+abs(c2)+abs(c3) = 3` | `1/2+9/4+1/4 = (2+9+1)/4` [CHECKED part of same theorem] |
| R6FE-21 | as R6FE-20 | `abs(c2)-abs(c1)-abs(c3) = 3/2` | `9/4-1/2-1/4 = (9-2-1)/4` [CHECKABLE] |
| R6FE-22 | `abs(z)=abs(w)=1`; `osc` of R6FE-19 | `abs(osc) <= 3` | triangle inequality: `abs(sum)^2 <= (sum abs)^2`, a sum of squares `>=0` [CHECKABLE] |
| R6FE-23 | `abs(z)=abs(w)=1`; `osc` of R6FE-19 | `abs(osc) >= 3/2` | reverse triangle: `abs(c2) = abs(osc-(c1+c3)) <= abs(osc)+abs(c1)+abs(c3)` [CHECKABLE] |
| R6FE-24 | `OCT = -(15i/16)[3z^-2w^3 + w + (1/5)z^2w^-1 - z^4w^-3]`; sum over `z`-exponent `k != 0` of `abs(Im c_k)/abs(k)` | the sum equals `111/64` | `45/32 + 3/32 + 15/64 = 111/64` [CHECKED: `the_octupole_series_and_its_oscillating_part`] |
| R6FE-25 | phases `p1=phi`, `p2=2 theta-phi`, `p3=3 phi-2 theta` | `p2+p3 = 2 p1` | add: `(2theta-phi)+(3phi-2theta)=2phi` [CHECKABLE] |
| R6FE-26 | spatial source R6FE-29; `y3=0`; `y1=(w+w^-1)/2`, `y2=(w-w^-1)/(2i)` | the planar coefficient is `(15/16)(-i w) = -(15i/16)w` | substitute `y3=0`; `y2-i y1 = (w-w^-1)/(2i)+(w+w^-1)/(2i)=w/i=-i w` [CHECKABLE] |
| R6FE-27 | formal `z,w`; `e` truncated above degree 1; `q=( (z+z^-1)/2 - e((z+z^-1)/2 + ((z-z^-1)/(2i))^2), (z-z^-1)/(2i) + e((z-z^-1)/(2i))((z+z^-1)/2), 0 )`; `v=D_z q`; `f=3(q.Yhat)Yhat-q` | the `z^0` coefficient of `B` is `i e(3/4 + (15/4)w^2)`, and its `e^0` term is `0` | multiply out, keep terms of degree `<=1` in `e` [CHECKED: `the_averaged_quadrupole_rate_is_linear_in_e`] |
| R6FE-28 | `c,s` real with `c^2+s^2=1`; map `E -> (3/4)E + (15/4)(c+is) conj(E)` written in real coordinates | its real `2x2` matrix has determinant `(3/4)^2-(15/4)^2 = -27/2 != 0`, so the map is invertible | expand `E=x+iy`; determinant `(9/16)-(225/16)(c^2+s^2)` [CHECKABLE] |
| R6FE-29 | planar circle data; `Y=y` with `y.y=1`; `f=G_2`; reduce modulo `y1^2+y2^2+y3^2=1` | the `phi`-independent (constant) part is `(15/16)(1-5 y3^2)(y2,-y1,0)` | multiply out and reduce `y1^2` by the relation [CHECKED: `the_spatial_octupole_source...`] |
| R6FE-30 | planar circle data; `Y=y`, `y.y=1`; `f=G_1` (degree-1 series coefficient) | the constant part of the quadrupole bracket is the zero vector | multiply out; all surviving terms cancel [CHECKED: same theorem, `zero_vec(quad)`] |
| R6FE-31 | `y3^2=1/5` | `1-5 y3^2 = 0` | substitute [CHECKED: `the_source_vanishes_at_cos_squared_one_fifth`] |
| R6FE-32 | `e3=(0,0,1)`, `y=(y1,y2,y3)` | `e3 x y = (-y2,y1,0)`, so `(y2,-y1,0) = -(e3 x y)` | component cross product [CHECKABLE] |
| R6FE-33 | `cos^2 iota = y3^2` (valid for either spin sign) | `1-5 y3^2 = 1-5 cos^2 iota` | substitute `y3^2=cos^2 iota` [CHECKABLE] |
| R6FE-34 | `K>0`, `c0>0`, `c0^3 = 9K/2` | `c0^-3 = 2/(9K)` | invert the cube: `1/(9K/2)` [CHECKABLE] |
| R6FE-35 | `K>0` | `(3/5)^2 * (2/(9K)) = 2/(25K)` | `9/25 * 2/(9K)` [CHECKED: `the_tail_integral_constant_two_ways`] |
| R6FE-36 | `K>0` | `(2/5)^2 * (1/(2K)) = 2/(25K)` | `4/25 * 1/(2K)` [CHECKED: same theorem] |
| R6FE-37 | `K>0`, `c0>0`, `c0^3=9K/2`; both sides positive | `(3/5)c0^(-3/2) = (2/5)/sqrt(2K)` | square both sides via R6FE-34 to -36; equal positive squares give equal positive numbers [CHECKABLE] |
| R6FE-38 | both sides positive | `(15/16)(sqrt2/5) = 3 sqrt2/16` | squares: `225/256 * 2/25 = 9/128 = 18/256` [CHECKED: `the_two_constants_multiply_to_...`] |
| R6FE-39 | `m=m1+m2>0`, `m3>0`; `C^2=(9/128)(m1-m2)^2 m3^2/(m^3(m+m3))` | `C^2` is rational, and `C^2=0` iff `m1=m2` | a quotient is zero iff its numerator is; `(m1-m2)^2=0` iff `m1=m2` [CHECKED: `the_leading_coefficient_squared...`] |
| R6FE-40 | `C=(3 sqrt2/16) abs(m1-m2) m3/(m sqrt(m(m+m3)))`, `m,m3>0` | `C^2 = (9/128)(m1-m2)^2 m3^2/(m^3(m+m3))` | square: `(3sqrt2/16)^2=9/128`, `abs(m1-m2)^2=(m1-m2)^2`, `sqrt(m(m+m3))^2=m(m+m3)` [CHECKABLE] |
| R6FE-41 | rational masses | `C^2(1,2,3)=1/256`, `C^2(2,2,5)=0`, `C^2(1,3,1)=(9/128)4/(64*5)`, `C^2(3,1,1)=C^2(1,3,1)` | substitute and reduce [CHECKED: same theorem] |
| R6FE-42 | rational exponents `alpha=-4`, `beta=1/2`, `gamma=1` | `alpha+beta+gamma = -5/2` | add [CHECKABLE] |
| R6FE-43 | `C>=0`, `a>=0`, `R>0`, `abs(u)=1`, `E=C(a/R)^(5/2) u` | `abs(E)^2 = C^2 (a/R)^5` | `abs(E)^2=C^2((a/R)^(5/2))^2 abs(u)^2`; `(x^(5/2))^2=x^5` for `x>=0` [CHECKABLE; antecedent is the unproved vector asymptotic, R6FE-D19] |
| R6FE-44 | rational exponents | `5/2 = 3/2 + 1` and `3 = 5/2 + 1/2` | add/subtract [CHECKABLE] |
| R6FE-45 | real `delta < 2` | `1/2+delta < 5/2`, hence `-5/2 < -(1/2+delta)` | add `1/2`, negate [CHECKABLE] |
| R6FE-46 | `m1>0`, `m2>0` | exactly one of `m1<m2`, `m1=m2`, `m1>m2` holds; in the unequal cases `d != 0` | order trichotomy on the rationals; R6FE-05 [CHECKABLE] |
| R6FE-47 | `sigma` in `{+1,-1}` | the two signs, with R6FE-17, cover prograde and retrograde and exhaust the case split | enumerate the two-element set [CHECKABLE] |
| R6FE-48 | `m1=m2`; `d=(m2-m1)/m`; `f_3` of R6FE-10; `C^2` of R6FE-39 | `d=0`, so the octupole coefficient `f_3` is zero and `C^2=0` | substitute `m1=m2` in R6FE-02, R6FE-10, R6FE-39 [CHECKABLE] |

## 3. DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| R6FE-D1 | **sorry A**: first-order averaging along the exact orbit, integration by parts of oscillating terms with variable `R, theta, a`, the second-order quadrupole and degree-4 bounds, and the Gronwall closure of the feedback. | Integration, integration by parts, limits and Gronwall are external analysis; the passage from a rate to an integral is A06 territory. Only the rate coefficients (R6FE-11 to -17) and the constant arithmetic survive. |
| R6FE-D2 | **sorry B**: `R(t)=(9K/2)^(1/3)t^(2/3)(1+O(1/R))`, `theta(t)=theta_inf+O(R^-1/2)`, and the inner back-reaction on `Y` changing the main term by a relative `O(R^-1/2)`. | External analysis (the analytic content is stated as hand joins N1-N3 in the sorry-B ledger); a read join to `r1`. No part is finite algebra. |
| R6FE-D3 | **sorry C**: at `m1=m2` the mean eccentricity stays zero beyond every finite order of the adiabatic expansion (remainder controlled with `Omega/n ~ R^-3/2`). | External analysis and an open limit statement; the formal symmetry is only a hand argument, and the all-orders remainder is not bounded by any finite algebra. |
| R6FE-D4 | **J1**: the tidal force on the pair vector is the three-body force, its Taylor expansion in `q`, and the pair centre as origin. J5 (`K=G(m+m3)`, note 41's normalisation) is the same kind of read join. | Unproved read-only join: the program checks the binomial coefficients of `F(Y)=Y/abs(Y)^3`, not that they are the three-body force. Only the coefficient identities (R6FE-07 to -10) are eligible. |
| R6FE-D5 | **J2**: `e' = (1/kappa)[2(v.f)q - (q.v)f - (q.f)v]` for the eccentricity vector `e=(v x h)/kappa - q/r`. | A direct computation stated, not rechecked; a read-only join. Taking it as a hypothesis would not prove it. |
| R6FE-D6 | **J3**: the Kepler expansion to first order in `e`, `x=cos M - e(1+sin^2 M)`, `y=sin M + e sin M cos M`, and the reading of `M` as the inner phase. | Cited/derived mechanics not shown here; a read-only join. Only the resulting polynomial in `z, e` is kept as the antecedent of R6FE-27. |
| R6FE-D7 | the **general parity claim** that a degree-`j` force has harmonics of parity `j`, so every odd degree has no secular source at `e=0`, for all `j`. | The program checks only `j=1,2,3,4`; the all-`j` statement is a hand homogeneity/parity induction. The trivial coefficient lemma is R6FE-18; the composite all-degree claim is a hand argument, not finite algebra. |
| R6FE-D8 | the special direction `cos^2 iota = 1/5`: the "next order takes over" term and its size. | Not computed anywhere; would need the degree-3/4 sources and the spatial averaging (external analysis). Only the vanishing of the leading factor is R6FE-31. |
| R6FE-D9 | the equal-mass conclusion "no secular source at `e=0` at any degree", the mean staying zero, and `e(R)=O(R^-3)` with the `(1+O(R^-3/2))` remainders. | Needs sorry C and the all-`j` parity (R6FE-D3, -D7), plus the asymptotic (R6FE-D19). Only the algebraic vanishing of `d` and `C^2` is R6FE-48. |
| R6FE-D10 | the sharp amplitude minimum `4 sqrt2/3` of the forced oscillation (the md's float scan, minimum near `1.8856`). | Numerical evidence; an exact derivation needs `x=cos2u` with `|x|<=1`, i.e. A15 symbolic trigonometry. The valid, non-sharp bounds `3/2` and `3` are R6FE-22, -23. |
| R6FE-D11 | section 8: the DOP853 float integration, the increment table, and the ten-percent agreement. | Numerical evidence only; a float run is a guess, not a proof. |
| R6FE-D12 | cited or quoted sources: Kozai 1962, Lidov 1962, Ford-Kaula-Tremaine 2000, Naoz 2016 (not read; the octupole order and mass factor are re-derived here); notes 41 and 182 (read, quoted); note 183 (not read); `r1` (only its rate is quoted). | Cited mathematical sources and read-only notes; nothing below rests on them, and no eligible row cites one. |
| R6FE-D13 | r6 section 6 codimension: the map from three-body departures to `E_inf` is a submersion at `0`, deciding codimension two in the true departure set. | Explicitly not attempted in r6; external analysis and open. |
| R6FE-D14 | the reading that the secular (inner-averaged) rate vanishes at `e=0` while the **osculating** `e` oscillates with amplitude of order `R^-3`, so `e` is never exactly `0` at finite `R`. | The identification of the `z^0` coefficient with a time average is a read join; the osculating statement and `e(R)!=0` at every finite `R` need the asymptotic with its remainder (R6FE-D1, -D2, -D19). |
| R6FE-D15 | the note-41 statement that `abs(e-e_inf) <= c R^-3/2` is sharp only when `E_inf != 0`, and the displayed first-order formula for `E(R)-E_inf` there. | The tail integral and the linearised flow are external analysis; only the exponent comparison `5/2=3/2+1` is R6FE-44. |
| R6FE-D16 | the note-182 consequence: at a circular limit the hypothesis `e >= R^(-1/2-delta)` fails at all late crossings; and the spatial projection statement. | Requires the asymptotic along the whole orbit and the crossing identification (read join to note 182 and `r1`). Only the scalar comparison `delta<2` is R6FE-45. |
| R6FE-D17 | the spatial case beyond the algebraic source: the quadrupole torque rotating `hhat` at rate `~ mu3 n (a/R)^3 (hhat.Yhat)`, the drift of `iota` and the plane by `O(R^-3/2)`, carrying `E` with the plane, and the uncomputed spatial quadrupole oscillation. | External analysis and read joins; r6 itself says this is argued, not shown, and not listed in sorry A. Only the algebraic source R6FE-29 to -33 survives. |
| R6FE-D18 | **A06** (FTC2), **A15** (symbolic trigonometry), and **wave-integral composition**: the two tail integrals and their `u=t^(1/3)`, `v=sqrt(2K/R)` evaluations, the reading `z=exp(i phi)`, `w=exp(i theta)`, the cosine/sine identification, the triangle-inequality amplitude as a trigonometric range, and any integral of an oscillating series. | Explicitly ineligible by the round rule. The eligible rows use only formal Laurent polynomials and rational/order arithmetic; the constant squares are R6FE-34 to -38. |
| R6FE-D19 | the composite main asymptotic, its `(1+O(R^-1/2))` remainder, the limit `R -> inf`, and the resulting `e(R)^2=C^2(a/R)^5(1+O(R^-1/2))`. | This is the remaining claim itself: external analysis resting on sorries A and B. Only the conditional modulus step R6FE-43 is eligible, and its antecedent is not established here. |
| R6FE-D20 | the derivation of the tail constant "two ways" as integrals, including the substitution `u=t^(1/3)` and the `c0^3=9K/2` time law. | Integration (A06) and the parabola joins (R6FE-D2). Only the equality of the two squared constants is R6FE-35 to -38. |
| R6FE-D21 | every float, decimal, grid, CSV or seeded-random computation in the r6 material, including the sample values quoted as floats. | Numerical evidence; the exact rational samples are R6FE-41. |
| R6FE-D22 | the physical readings in section 0: that the coefficient's size is independent of the outer angle in the plane, and that in space it depends on the direction through `1-5 cos^2 iota`; also the "`e=0` invariant at that order" phrasing and the codimension-one correction. | Readings/joins, not algebra: they need the unit-vector/modulus interpretation and the direction identification. The algebraic factors are R6FE-29, -31, -32, -33; the reading itself is ineligible. |

## 4. What the eligible rows give, and what they do not

- They give the **exact algebraic skeleton** of the child: the mass factors and the `d` sign
  (R6FE-01 to -06), the two force coefficients (R6FE-07 to -10), the planar Fourier series and
  their constant terms (R6FE-11 to -18), the forced oscillation and its valid amplitude bounds
  (R6FE-19 to -24), the two secular sources (R6FE-14, -30), the spatial factor and the special
  direction (R6FE-29 to -33), the tail constant arithmetic (R6FE-34 to -38), the coefficient
  algebra and samples (R6FE-39 to -41), the order bookkeeping (R6FE-42, -44, -45), and the case
  split by mass sign and spin (R6FE-46 to -48).
- They do **not** prove the child. The missing inputs are exactly the dropped ones: sorries A, B
  and C; joins J1-J6; the general parity argument; the spatial plane motion; the sharp amplitude;
  and the composite asymptotic with its remainder. The main term `C (a/R)^(5/2)` is therefore not
  established, only its algebraic pieces.
- No row hides a conclusion as a hypothesis: R6FE-43 is the single conditional modulus step, and
  its antecedent (the vector asymptotic) is explicitly the dropped R6FE-D19, not established
  here. R6FE-27 similarly takes the first-order Kepler polynomial as the exact antecedent and
  drops the Kepler join (R6FE-D6).
- **No strict closure.** `strict_closed` is not asserted. `r6-forced-eccentricity` remains
  conditional with three `sorry`s; node R remains OPEN. This ledger records the mechanical part
  so a reviewer can see exactly what is left.
