# m1-extract-h2: mechanical micro-ledger for child H2 under parent H

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child `H2`
of parent `H` in [`LEAF_B.md`](../LEAF_B.md), row `H2 = Compute the motion over one revolution
in the band`, with children H21, H22, H23, H24. It is read-only: no existing leaf, program or
ledger is edited, and no proof program is written. It extracts only elementary obligations that
current chemlean could check as exact algebra, order, substitution or quotient/remainder steps.
Nothing here closes `H2`, `H` or `D`, and no row is a self-declared strict closure.

## The exact remaining claim of child H2

`LEAF_B.md` (read): **H2 -- Compute the motion over one revolution in the band**, split into
H21 remove the inner phase to arbitrary fixed order, H22 determine the orientation and spin
rates, H23 compute the averaged torque at the locked orientation, H24 find the two expanding and
two contracting directions. The precise statements and their blockers are in the eight H2 leaves
(read): `h21-equivariant-normal-form`, `h21-return-map-differentiated`,
`h22-inner-averaged-rates`, `h22-spin-rate-and-frame-lock`, `h23-outer-eccentricity-drift`,
`h23-torque-integration-by-parts`, `h24-slow-row-correction-terms`,
`h24-lambda-assembly-and-saddle`, and the directly linked dependency ledger
`r2-g1-h22-r1-displacement-vs-statement`. Every H2 leaf is `proved-conditional` or conditional
on read joins; none is strict-closed.

The combined claim H2 hands to H3/H4 is:

> On the compact band `0 < b0 <= -B/p^2 <= b1 < K/2`, in the section chart
> `z = (u1, u2, phi, v)` of note 184, the truncated one-revolution return map is
> `Pi(z;p) = z + p M(z;p)`, smooth through `p=0` with Taylor coefficients bounded in `C^m`;
> the slow rows over one revolution are `D0 u1 = 2 u2 + w Y1/4 + O(p)`,
> `D0 u2 = 3 u1 + O(p)`, `D0 C = p^4 (T + O(p))`, `D0 phi = p^2 v + O(p^3)`, with the averaged
> torque `T = nu p^4 * 5 X Y1/16 + O(p^5)`; the correction terms `m2, m3, m4` assemble
> `Lambda = (15 - 35 nu + w^2)/32 > 0`, `w = 5(alpha-beta)/4`; and the normal linearization has
> two fast eigenvalues `+-sqrt 6 + O(p)` and two slow eigenvalues `+-p^2 sqrt(Lambda)|A| + O(p^3)`.

The coverage map below shows every case of that claim. Rows are eligible; every piece that fails
the rule is listed with its reason in DROPPED. `A06` (FTC/integrals), `A15` (symbolic
trigonometry) and wave-integral composition are not used by any eligible row; every circle
average, integral and trigonometric derivative is in DROPPED.

## Eligibility rule used

A piece is eligible only if it is a single self-contained implication whose antecedents are
explicit scalar, polynomial or geometric hypotheses and whose one step is finite algebra, order,
substitution, or quotient/remainder, provable by current chemlean (`show`, `exact`, `given`). No
row imports a continuous integral, a trigonometric derivative, a cited source, a read-only join,
external analysis, or numerical evidence. No row assumes its own conclusion as a hypothesis; the
exponents and bracket forms that appear as antecedents are the leaf's own declared data, not the
target statement. A `sqrt` appears only where a positive square root is an exact antecedent.

Notation: `nu = alpha beta`, `alpha + beta = 1`, `delta = alpha - beta` (so `delta^2 = 1 - 4 nu`),
`K = 1 + gamma > 0`, `sK^2 = K`, `sK > 0`, `w = 5 delta/4`, `W = 1 + X x + Y1 y`,
`x^2 + y^2 = 1`, `O0 = -3 W x^2 / 4`, `Xi = X Y1`.

## Eligible ledger (H2-01 to H2-52, dependency order)

### H21 -- normal-form weights and order counts (`h21-equivariant-normal-form` §2-3)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H2-01 | integer `s >= 6` | `2 s >= s + 6` | subtract `s` from both sides |
| H2-02 | integer `s >= 6` | `s + 6 >= 12` and `min(12, s+6) = 12` | substitute `s >= 6`; the smaller of `12` and a number `>= 12` is `12` |
| H2-03 | integer `s >= 6` | `s + 1 <= s + 3 <= s + 6` | add `1 <= 3 <= 6` to `s` |
| H2-04 | integers `a, b >= 0` | `a + b <= a + b + 1` | the outer bracket part is one power above the inner part; `0 <= 1` |
| H2-05 | scaled outer field of `rho B` is `p^2 * (p/rho)`, `rho` fixed | the field exponent is `3` | add exponents: `2 + 1 = 3` |
| H2-06 | integer `s >= 6` | inner displacement `p^s` has `s >= 6`; outer `p^(s+1)` has `s+1 >= 7` | add `0` and `1` to `s >= 6` |
| H2-07 | integer `n >= 6` | the step count `n - 6` is a nonnegative integer, independent of `p` | subtract the constant `6` from the constant `n` |
| H2-08 | integer `s`, and the earlier draft weight `min(12, s+6)` | at `s = 12`: `12 < 13 = s + 1`, while `s + 6 = 18 >= 13` | evaluate the two integers at `s = 12` |

### H21 -- return map and the p^12 term (`h21-return-map-differentiated` §1,4,6,7)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H2-09 | `p` a formal small parameter | `p^12 * p^-3 = p^9` (spin, b rows); `p^12 * p^-2 = p^10` (scaled outer rows) | add exponents: `12-3=9`, `12-2=10` |
| H2-10 | `u = b/p^2`, `v = (C - sigma p)/p^2`, `D`-field share `p^9` in the chart | `u, v` rows get `p^9 * p^-2 = p^7`; the `phi` row gets `p^9` | add exponents: `9-2=7` |
| H2-11 | `3` powers per slow-time derivative, `2` per chart derivative, `C^8` (so `k=8`), `eps = p^(n-5)` | `kappa = 3+2 = 5`; the `C^8` loss is `3*8 = 24`; the error is `p^(n-5-24) = p^(n-29)`, so take `n = N + 29` | add exponents: `5+24=29`, `3*8=24` |
| H2-12 | the raw action `j = I` loses `2` powers per derivative, `8` derivatives | the raw-`j` correction is `2*8 = 16` extra powers | multiply `2 * 8 = 16` |
| H2-13 | `D` costs `p^7` in `u,v` and `p^9` in `phi`; stated errors are `p^4` in `u`, `p^6` in `v, phi` | `p^7 = p^3 * p^4`, `p^7 = p * p^6`, `p^9 = p^3 * p^6` | add exponents: `3+4=7`, `1+6=7`, `3+6=9` |
| H2-14 | `beta = -B/p^2`; `beta` changes by `O(p^6)` in the numerator over one circuit | `beta` changes by `O(p^6 / p^2) = O(p^4)` | subtract exponents: `6-2=4` |

### H21 -- the compact band (`h21-return-map-differentiated` §2)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H2-15 | `0 < b0 <= beta <= b1`; `1-d <= eta^2 <= 1+d`, `0 < d < 1`; `2 b1 (1+d) < K`, `K > 0`; `abs(A)^2 = 1 - 2 beta eta^2 / K` | `0 < 1 - 2 b1(1+d)/K <= abs(A)^2 <= 1 - 2 b0(1-d)/K < 1` | bound `beta eta^2` between `b0(1-d)` and `b1(1+d)`, multiply by `-2/K` (order reverses), add `1`; the two strict ends use `2 b1(1+d) < K` and `b0(1-d) > 0` |
| H2-16 | `X^2 + Y^2 = abs(A)^2 <= a1^2`, `0 <= a1 < 1`, `x^2 + y^2 = 1`, `W = 1 + X x + Y1 y` | `W >= 1 - a1 > 0` | Lagrange identity `(X x + Y1 y)^2 <= (X^2+Y1^2)(x^2+y^2) <= a1^2`, so `X x + Y1 y >= -a1` |

### H22 -- inner averaged-rate coefficients (`h22-inner-averaged-rates` §2,5,6)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H2-17 | `alpha + beta = 1` | n=0 mass weight `alpha(-beta)^0 + beta alpha^0 = 1`; n=1 weight `alpha(-beta) + beta alpha = 0` | substitute `alpha + beta = 1`; the n=1 terms cancel |
| H2-18 | `alpha + beta = 1`, `nu = alpha beta` | n=2 mass weight `alpha beta^2 + beta alpha^2 = nu` | factor `alpha beta (alpha + beta) = nu` |
| H2-19 | `alpha + beta = 1`, `nu = alpha beta`, `delta = alpha - beta` | n=3 mass weight `alpha(-beta)^3 + beta alpha^3 = nu delta` | factor `alpha beta (alpha^2 - beta^2) = nu (alpha-beta)(alpha+beta)` |
| H2-20 | `alpha + beta = 1`, `nu = alpha beta` | n=4 mass weight `alpha beta^4 + beta alpha^4 = nu (1 - 3 nu)` | factor `alpha beta (alpha^3+beta^3)` and use `alpha^3+beta^3 = (alpha+beta)^3 - 3 alpha beta (alpha+beta)` |
| H2-21 | `P0 = 1`, `P1 = z`, recurrence `(n+1) P_{n+1} = (2n+1) z P_n - n P_{n-1}` | `P2 = (3 z^2 - 1)/2`, `P3 = (5 z^3 - 3 z)/2` | substitute `n=1` then `n=2` and expand |
| H2-22 | orthonormal right-handed frame `(f,g,m)` (`f x g = m`, `g x m = f`, `m x f = g`); `k = c m + l f`, `m = c k + l i`, `l^2 + c^2 = 1`; `b = b_i i + b_g g`; `B = 2 k x b + c b x m - 5 (b.m) k x m` | `B.i = (2 - c^2) b_g` and `B.g = (3 - 4 c^2) b_i` | expand the three cross products in the frame and collect, using `l^2 = 1 - c^2` |
| H2-23 | `D0 b_i = (2 - c^2) b_g`, `D0 b_g = (3 - 4 c^2) b_i`, `b_i = p^2 u1`, `b_g = p^2 u2`, `c = 0` | `D0 u1 = 2 u2`, `D0 u2 = 3 u1` | substitute `c = 0`, then divide both sides by `p^2` |
| H2-24 | rational arithmetic only | `-15/16 (15/4 - 4) = 15/64`; `(4/3)(15/64) = 5/16`; `(5/16) delta = (5 delta/4)/4 = w/4` | multiply and reduce the rationals |
| H2-25 | `2 u2 + w Y1/4 = 0` | `u2 = -w Y1/8` | solve the linear equation by dividing by `2` |
| H2-26 | `U = -(3/2) u1^2 + u2^2 + (w Y1/4) u2` | `dU/du2 = 2 u2 + w Y1/4`, `-dU/du1 = 3 u1` | extract the polynomial coefficients |
| H2-27 | `w = 5 delta/4`, `delta^2 = 1 - 4 nu` | `w^2 = 25 (1 - 4 nu)/16` | square `w` and substitute `delta^2` |
| H2-28 | `M = [[0,2],[3,0]]` | `det(M - l I) = l^2 - 6`, `det M = -6`, `2(-w Y1/8) + w Y1/4 = 0`, `3*0 = 0` | expand the `2x2` determinant and evaluate |

### H22 -- spin rate, frame lock, and phi (`h22-spin-rate-and-frame-lock` §1,3,5,7)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H2-29 | `a0 = 3 gamma/(4 sK)`, `sK^2 = K`, `sK > 0`, `sigma = nu sK/(2 gamma)`, `rho = gamma/(K nu)` | `2 a0 = 3 gamma/(2 sK)`; `2 a0 sigma = 3 nu/4`; `a0 sigma = 3 nu/8`; `2 a0/(rho sK) = 3 nu/2` | substitute the definitions and cancel `gamma`, `sK`, using `sK^2 = K` |
| H2-30 | `k = c m + l f`, `N = x f + y g`, `(f,g,m)` right-handed | `k.N = l x`; `k x N = (-c y) f + (c x) g + (l y) m` | expand the dot and cross products in the orthonormal frame |
| H2-31 | `Omega = -2 a0 p^3 c W x^2 (1 + O(p^2))`, `c = sigma p + O(p^2)`, `2 a0 sigma = 3 nu/4`, `O0 = -3 W x^2/4` | `Omega = nu p^4 O0 + O(p^5)` | substitute `c = sigma p` in the leading term, use `2 a0 sigma = 3 nu/4`; the remainder is `p^3 * p^2 = p^5` |
| H2-32 | `mean(phi') = a0 p^3 (c - sigma p) + O(p^6)`, `c = sigma p + p^2 v`, `Delta = 2 pi a0 p^3` | `a0 p^3 (c - sigma p) = a0 p^5 v + O(p^6)`; `D0 phi = p^2 v + O(p^3)` | substitute `c - sigma p = p^2 v` (exponent `3+2=5`), then cancel `2 pi a0 p^3` |

### H23 -- outer eccentricity drift (`h23-outer-eccentricity-drift` §2,4)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H2-33 | `T1 = x (15 x^2 - 9)`, `T2 = y (15 x^2 - 3)` | `x T2 - y T1 = 6 x y` | factor `x y` and subtract: `(15x^2-3) - (15x^2-9) = 6` |
| H2-34 | `H = sK/p`, `sK^2 = K` | `(K nu/4) * (K/H^4) = nu p^4/4` | substitute `H^4 = K^2/p^4`, so `K/H^4 = p^4/K`, and cancel `K` |
| H2-35 | `dC/dtheta = -2 a0 p^3 W x y (1 + O(p^2))` | `dC/dtheta = -2 a0 p^3 W x y + O(p^5)` | multiply the remainder: `p^3 * p^2 = p^5` |

### H23 -- torque value (`h23-torque-integration-by-parts` §3,4)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H2-36 | `nu`, `w` rationals | `5 nu/16 + 0 + w^2/32 + 15(1-3nu)/32 = (15 - 35 nu + w^2)/32` | put all terms over `32` and collect |
| H2-37 | `w = 5 delta/4`, `delta^2 = 1 - 4 nu` | `Lambda = (15 - 35 nu + w^2)/32 = (265 - 660 nu)/512` | substitute `w^2 = 25(1-4nu)/16` and combine over `512` |
| H2-38 | `0 <= nu <= 1/4` | `Lambda = (265 - 660 nu)/512 >= 25/128 > 0` | `Lambda` decreases in `nu`; its minimum on the interval is at `nu = 1/4`, equal to `100/512 = 25/128` |

### H24 -- slow-row correction terms (`h24-slow-row-correction-terms` §2)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H2-39 | `x^2 + y^2 = 1` | `(4/3)(15/4 e y - 75/16 e y^3) = (5/4)(5 x^2 - 1) e y` | substitute `x^2 = 1 - y^2` on the right and expand both sides |
| H2-40 | `P4(x) = (35 x^4 - 30 x^2 + 3)/8`, `x^2 + y^2 = 1` | `(4/3)(3/8 - 15 y^2/8 + 105 y^4/64) = P4(x)/2` | expand `P4(x)/2` with `x^2 = 1 - y^2` and match coefficients |

### H24 -- Lambda assembly and the saddle (`h24-lambda-assembly-and-saddle` §2-5)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H2-41 | `A2, s, c` real, `s^2 + c^2 = 1`, `s = 0` | `A2 (c^2 - s^2) = A2` | substitute `s = 0`, then `c^2 = 1` |
| H2-42 | `b = w ac/4`, `dz = -w ac/8`, `tphi, t2` real | `dz = -b/2`; `tphi + t2 dz = tphi - t2 b/2` | substitute `dz` and collect |
| H2-43 | `p, k` real; arbitrary entries `e_ij`; `N_p(k)` the block matrix with last two rows `(e_2j, e_3j)` and `-k` on the last two diagonals; `J_p` the same with its last two rows multiplied by `p^2` and `p^2 k` on the first two diagonals | `det(J_p - p^2 k I) = p^4 det N_p(k)` | factor `p^2` out of each of the last two rows |
| H2-44 | `N0 = [[0,2,b,0],[3,0,0,0],[0,0,-k,1],[t1,t2,tphi,-k]]`, `S21 = tphi - b t2/2` | `det N0 = -6 (k^2 - S21)` | expand the `4x4` determinant and collect |
| H2-45 | `J_inf = [[M,B],[0,0]]`, `M = [[0,2],[3,0]]`, `B` any `2x2` | `det(J_inf - l I) = (l^2 - 6) l^2` | expand the block determinant; the `B` block cancels |
| H2-46 | reals `a0..a3, e0..e3` | `(a0+e0)(a1+e1)(a2+e2)(a3+e3) - a0a1a2a3 = e0(a1+e1)(a2+e2)(a3+e3) + a0 e1(a2+e2)(a3+e3) + a0a1 e2(a3+e3) + a0a1a2 e3` | expand and cancel the common product |
| H2-47 | `x^2 <= eps^2`, `y^2, z^2, u^2 <= (m+eps)^2`, `m >= 0`, `eps >= 0` | `(x y z u)^2 <= (eps (m+eps)^3)^2` | multiply the four squared inequalities |
| H2-48 | `r > 0`, `d > 0`, `d < r`, `eps < 6 r d`, `-eps <= err <= eps` | `-6((r+d)^2 - r^2) + err < 0`; `-6((r-d)^2 - r^2) + err > 0` | evaluate `(r+-d)^2 - r^2`; use `6 d(2r-d) > 6rd > eps` for the inner sign |
| H2-49 | `s > 0`, `s <= 3`, `eps < 3 s`, `-eps <= err <= eps` | `(6+s-6)(6+s) + err > 0`; `(6-s-6)(6-s) + err < 0` | evaluate: `s(6+s) > 3s > eps`, and `-s(6-s) + 3s = s(s-3) <= 0` |
| H2-50 | `r > 0` | `k^2 - r^2 = (k - r)(k + r)` and `2 r > 0` | difference of squares; add the positive `r` |
| H2-51 | `Delta > 0`, `l > 0` | `1 + Delta l > 1` | add `1` to the positive product |
| H2-52 | `Delta > 0`, `l < 0`, `Delta l > -2` | `-1 < 1 + Delta l < 1` | add `1` to `-2 < Delta l < 0` |

## Coverage of every case of child H2

| Case of `H2` | Covered by | Status of the case |
| --- | --- | --- |
| H21 normal form: weights of the data, scheme, order counts, step count, displacement exponents | H2-01 to H2-08 | eligible order/arithmetic core; existence of the normal form and its estimates DROPPED (D1, D2) |
| H21 normal form: `p`-analyticity, `C^m` remainder bounds, real-system shape | none | DROPPED in full (D3, D4) |
| H21 return map: existence, smoothness, Taylor in `p`, true-vs-truncated `C^8` | H2-09 to H2-12 (exponent bookkeeping only) | chart/ODE/Gronwall argument DROPPED (D5, D6) |
| H21 return map: `p^12` cost per row and against stated errors | H2-09, H2-10, H2-13 | eligible exponent arithmetic; sharpness example DROPPED (D19) |
| H21 band: eccentricity in the band, conic factor positivity | H2-15, H2-16 | eligible order/algebra; `eta` near one and band persistence DROPPED (D7, D8) |
| H22 inner rates: mass weights of the multipole, Legendre coefficients, bracket components, the `2`,`3` coefficients at `c=0` | H2-17 to H2-23 | eligible algebra given the averaged bracket form; the average that fixes `2`,`3` DROPPED (D8) |
| H22 inner rates: octupole coefficient `w/4`, the fast equilibrium, `2:3` ratio, `w^2` | H2-24 to H2-27 | eligible algebra; the octupole circle mean DROPPED (D8, D9) |
| H22 inner rates: remainder `O(p)`, sharp second-row `O(p)` `(11/4)w c X` | none | DROPPED in full (D8, D9) |
| H22 spin/frame: constants `2a0`, `2a0 sigma`, `k.N`, `k x N`, `Omega` exponent, `D0 phi` | H2-28 to H2-32 | eligible algebra/exponent core; mean rates DROPPED (D8, D10) |
| H23 outer drift: `x T2 - y T1 = 6xy`, power constant, `dC` exponent | H2-33 to H2-35 | eligible algebra/order; the usable `dC` remainder DROPPED (D11) |
| H23 torque: `Lambda` assembly and positivity | H2-36 to H2-38 | eligible rational algebra; the torque value `5XY1/16` DROPPED (D12, D13) |
| H24 correction terms: the two `p^4` angle parts `Phi_3`, `Phi_4` | H2-39, H2-40 | eligible algebra on `x^2+y^2=1`; the Kepler means and completeness DROPPED (D14, D15) |
| H24 saddle: alignment, graph derivative, determinants, telescoping bound, sign tests, multiplier signs | H2-41 to H2-52 | eligible algebra/order core; IVT root existence, degree-four count and the `C^1` joins DROPPED (D16, D17) |

No case of `H2` is omitted: every eligible part of each case is a row above, and every other part
appears in DROPPED with its reason.

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| D1 | H21 normal-form existence: the generators `G_s = chi(Z_s)`, the homological equation `{H0,G_s} = -Z_s`, the averaging operator `A`, the primitive `chi` of a zero-mean function, and the Lie series | requires averaging and integrating a zero-mean function (`A06`/FTC) plus the read-only circle action J3 of note 52; no chemlean term former for the average or the primitive |
| D2 | H21 Cauchy and Lie-series estimates (W1-W3): the weight of a bracket, of the average, of the primitive, of the time-one map, and the `C^m` bounds; the textbook cited is Arnold-Kozlov-Neishtadt | analytic hand proof; the textbook was not read; a cited source plus external analysis |
| D3 | H21 analyticity of the multipole series in `p` (join J6 / sorry N1) | assumed and not checked; an unproved read-only join |
| D4 | H21 shape of the real system and multipole weights (J2), and the circle action (J3) | read from notes 52, 183, 185; cited sources read but not re-derived; read-only joins |
| D5 | H21 return-map existence and smoothness: smooth dependence of ODE solutions on data and parameters, the implicit function theorem, the return-time map | external analysis (standard ODE/IFT), join J6; no chemlean function/solution type |
| D6 | H21 remainder `N2`: the `C^9` bound on the true remainder | the sibling leaf's section 4; a proved-conditional dependency, not a mechanical step |
| D7 | H21 `eta` near one: from `eta^2 + 2 t eta = 1 - q` with `abs(t), q <= eps <= 1/8`, conclude `eta < 2` and `abs(eta^2-1) <= 5 eps` | needs a quadratic-root sign/IVT argument (external analysis), not finite algebra |
| D8 | every continuous circle mean and integral: `mean(x^2)=1/2`, `mean(W x^2)`, `mean(W x y)=0`, `mean(W^2 y)`, `mean(W^2 y^3)`, `mean(F_I)=3Y1/8`, `mean(G_I)=-3X/8`, the outer-orbit and inner-orbit averages, and every `D0` normalisation by `2 pi a0 p^3` | continuous averages over a circle/ellipse: `A15` (trigonometry) plus `A06` (integral); no chemlean integral term former |
| D9 | H22 remainders R1-R5 and the sharp second-row `O(p)` `(11/4) w c X` (matched to note 101 (7)) | named sorry; relative-size estimates of neglected terms; the sharp term needs the octupole circle mean (D8) and a cited note |
| D10 | H22 frame/spin mean rate `D0 s = -c l g`, the mean of `phi'`, and the exact kinematic `dtheta/dchi = 1 - Omega` with its trig derivatives | circle means (D8) and `A15` symbolic trigonometry; the frame kinematics use `d/dtheta` of `cos`, `sin` |
| D11 | H23 usable `dC/dtheta` remainder J5 and the note's hand join that no other `p^4` correction acts inside a circuit | unproved analytic order count; open read join; not a finite step |
| D12 | H23 ring mean of the quadrupole and the average of `(3)` over one circuit, giving `mean I = nu p^4 * 5 X Y1/16 + O(p^5)` | `A06`/`A15` (mean/integral of a trigonometric polynomial); the value `5/16` is an integral |
| D13 | H23 running-integral identity `mean(Pi I) = pi (mean I)^2` (via `Pi' = I`, `Pi(0)=0`), and the by-parts / without-parts primitives | the fundamental theorem of calculus (`A06`); the polynomial shadow `a_function_times_its_running_integral...` checks an algebraic proxy, not the integral statement |
| D14 | H24 slow-row Kepler means: `_kepler_mean`, the binomial half-moments, and the exact polynomial means of the second, third and fourth moments | encode circle averages over the eccentric anomaly (external rational constants fed to the prover); `A15`/`A06`; the means are not proved inside chemlean |
| D15 | H24 completeness of the `p^4` terms (the sorry: no other relative-`p^4` term enters `D0 C`) | unproved; open join; analytic order count |
| D16 | H24 existence and count of the four eigenvalues: a sign change gives a root (intermediate value theorem) and a real quartic has at most four roots (fundamental theorem of algebra) | external analysis / standard theorems; no chemlean continuity or root-count construct |
| D17 | H24 `C^1` remainder estimates J2, the chart/map form J4, `T = Lambda X Y1` on the fast graph J1, and Lipschitz J6 | read-only joins; the sibling leaf is itself conditional |
| D18 | H21-H24 read-only joins J1-J7 across the eight leaves: notes 52, 95, 98, 100, 101, 105, 183, 184, 185 conventions, the section chart, the outer vectors, the band, the normal form | cited sources; several read, none re-derived; ineligible by the rule |
| D19 | H21 sharpness of the `p^7` bound under the stated `D`, via the example `D = (b.N) f(R~)` | external analysis and a constructed example; not mechanical algebra |
| D20 | the float and numerical evidence: `h22-inner-averaged-rates` §8 integration, `r2-g1-h22-r1` §3 float runs, and every `Decimal`/float quadrature in the H2 leaves | numerical evidence only; a float run is a guess and decides nothing |
| D21 | wave-integral composition and any integral or trig atom not already listed | explicitly ineligible by the round rule; `H2` has no wave-integral atom, so no route may import one |

## Boundary

This ledger is a mechanical decomposition, not a proof of `H2`. It does not prove the normal
form exists, does not compute any average, does not integrate any torque, and does not establish
the four real eigenvalues; those are `D1`-`D21`. Every eligible row is a single exact
implication checkable as finite algebra, order, substitution, or quotient/remainder by current
chemlean. Nothing here is weakened, and no row is a self-declared strict closure. `--sorries` on
`general_theorem.chem.py` is unchanged.
