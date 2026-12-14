# m1-extract-h24-lambda-assembly-and-saddle: mechanical micro-ledger

Date: 2026-12-14. Extract step of the mechanical micro-ledger round for child
`h24-lambda-assembly-and-saddle` under parent `H2` of [`LEAF_B.md`](../LEAF_B.md), row
`H24 = Find the two expanding and two contracting directions`. Sources read: the child leaf
[`h24-lambda-assembly-and-saddle.md`](h24-lambda-assembly-and-saddle.md), its program
[`h24-lambda-assembly-and-saddle.chem.py`](h24-lambda-assembly-and-saddle.chem.py), its directly
linked dependency [`h24-slow-row-correction-terms.md`](h24-slow-row-correction-terms.md) (J1), and
the parent ledger [`m1-extract-h2.md`](m1-extract-h2.md) (rows H2-41 to H2-52). This file is
read-only over every existing leaf and program: no existing file is edited and no proof program is
written. It extracts only elementary obligations that current chemlean could check as exact
algebra, order, substitution, or quotient/remainder steps. Nothing here closes `H24`, `H2` or `H`,
and no row is a self-declared strict closure.

## The exact remaining claim of child H24

The leaf is `proved-conditional`, with exactly three `sorry`s (J1, J2, J4) plus a hand join J6. It
hands up: the slow-row coefficients assemble `Lambda = (265 - 660 nu)/512 > 0` for
`0 < nu <= 1/4`; the normal `4x4` block `J_p(z)` of the one-revolution section map in
`z = (u1, u2, phi, v)`, in the chart of note 184 and at the alignments `u1 = u2 = v = 0`,
`phi = 0` or `pi`, has a scaled characteristic polynomial `g_p(k) = p^-4 chi_p(p^2 k)` whose limit
is `det N_0(k) = -6 (k^2 - r^2)` with `r^2 = Lambda |A|^2`; its four eigenvalues are real and
simple, `+-sqrt 6` and `+-p^2 r`, two positive and two negative; and the map multipliers
`1 + Delta l` (with `Delta = 2 pi a0 p^3`) split two above one and two in `(-1, 1)`. This ledger
decomposes that whole statement, then drops every piece an elementary rule cannot reach.

## Eligibility rule used

A piece is eligible only if it is one self-contained implication whose antecedents are explicit
scalar, polynomial or geometric hypotheses and whose one step is finite algebra, order,
substitution, or quotient/remainder, provable by current chemlean (`show`, `given`, `exact`). No
row imports a continuous integral, an average, a trigonometric derivative, a cited source, a
read-only join, external analysis, or numerical evidence. No row assumes its own conclusion as a
hypothesis; every bound that appears as an antecedent is the leaf's own declared smallness or
data, not the target statement. A `sqrt` appears only as an exact positive root taken as an
antecedent. Consequently `A06` (FTC/integrals), `A15` (symbolic trigonometry), and wave-integral
composition are used by no eligible row; they and the read-only joins J1, J2, J4, J6, the
intermediate value theorem, and the quartic root count are all in DROPPED.

Notation: `nu = alpha beta`, `delta = alpha - beta`, `delta^2 = 1 - 4 nu`, `w = 5 delta/4`,
`X = |A| cos phi`, `Y1 = |A| sin phi`, `s = sin phi`, `c = cos phi`, `b = w |A| c/4`,
`t1, t2, tphi` the partials of `T`, `S21 = tphi - t2 b/2`.

## Eligible ledger (H24-01 to H24-26, dependency order)

### Lambda assembly and positivity (`h24-lambda-assembly-and-saddle` §1)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H24-01 | `w = 5 delta/4`, `delta^2 = 1 - 4 nu` | `w^2 = 25 (1 - 4 nu)/16` | square `w` and substitute `delta^2` |
| H24-02 | `nu, w` real | `5 nu/16 + 0 + w^2/32 + 15 (1 - 3 nu)/32 = (15 - 35 nu + w^2)/32` | put the four terms over `32` and collect `nu` |
| H24-03 | `w^2 = 25 (1 - 4 nu)/16` | `(15 - 35 nu + w^2)/32 = (265 - 660 nu)/512` | substitute `w^2` and combine over `512` |
| H24-04 | `0 <= nu <= 1/4` | `(265 - 660 nu)/512 >= 25/128` | `265 - 660 nu` decreases in `nu`; its minimum on the interval is at `nu = 1/4`, giving `100/512 = 25/128` |
| H24-05 | rationals `25, 128` | `25/128 > 0` | `25 > 0` and `128 > 0`; a quotient of positives is positive |

### Alignments and the fast block (`h24-lambda-assembly-and-saddle` §2)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H24-06 | `A2, s, c` real, `s^2 + c^2 = 1`, `s = 0` | `A2 (c^2 - s^2) = A2` | substitute `s = 0`, then `c^2 = 1` |
| H24-07 | `s, c` real, `s^2 + c^2 = 1`, `s = 0` | `c^2 = 1` | substitute `s = 0` into `s^2 + c^2 = 1` |
| H24-08 | `M = [[0,2],[3,0]]`, `l` real | `det(M - l I) = l^2 - 6` and `det M = -6` | expand the `2x2` determinant: `(-l)(-l) - 2*3 = l^2 - 6` |
| H24-09 | `2 u2 + w y1/4 = 0` | `u2 = -w y1/8` | subtract `w y1/4` and divide by `2` |
| H24-10 | `u1 = 0`, `u2 = -w y1/8` | `2 u2 + w y1/4 = 0` and `3 u1 = 0`; at `y1 = 0` this gives `u2 = 0` | substitute the two values; `-w y1/4 + w y1/4 = 0` and `3*0 = 0` |

### Derivative of `T` along the fast graph (`h24-lambda-assembly-and-saddle` §2)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H24-11 | `b = w ac/4`, `dz = -w ac/8` | `dz = -b/2` | substitute `b`: `-w ac/8 = -(w ac/4)/2` |
| H24-12 | `tphi, t2, b, dz` real, `dz = -b/2` | `tphi + t2 dz = tphi - t2 b/2` | substitute `dz` and collect |

### Determinants, no inverse (`h24-lambda-assembly-and-saddle` §4)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H24-13 | `p, k` real; arbitrary entries `e_ij`; `J_p` has `e_ij - p^2 k` on the first two diagonals and last two rows `p^2 e_ij`, with `p^2(e_ii - k)` on the last two diagonals; `N_p(k)` is the same matrix with the last two rows divided by `p^2` | `det(J_p - p^2 k I) = p^4 det N_p(k)` | factor `p^2` out of each of the last two rows (multilinearity of `det`) |
| H24-14 | `N0 = [[0,2,b,0],[3,0,0,0],[0,0,-k,1],[t1,t2,tphi,-k]]`, `S21 = tphi - b t2/2` | `det N0 = -6 (k^2 - S21)` | expand the `4x4` determinant along the first two rows and collect the `k^2` and constant terms |
| H24-15 | `J_inf = [[M,B],[0,0]]`, `M = [[0,2],[3,0]]`, `B` any `2x2`, `l` real | `det(J_inf - l I) = (l^2 - 6) l^2` | expand the block determinant; the `B` block multiplies the zero block and cancels |
| H24-16 | model `J = [[-l,2,b,0],[3,-l,0,0],[0,0,-l,p^2],[p^2 t1,p^2 t2,p^2 tphi,-l]]` | `det J = (l^2 - 6) l^2 - p^4 tphi (l^2 - 6) - p^4 b (l t1 + 3 t2)` | expand the `4x4` determinant and collect in `p^4`; checked by `characteristic_polynomial_of_the_model`, not needed downstream |

### Lipschitz bound for `det` (`h24-lambda-assembly-and-saddle` §5)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H24-17 | reals `a0..a3, e0..e3` | `(a0+e0)(a1+e1)(a2+e2)(a3+e3) - a0a1a2a3 = e0(a1+e1)(a2+e2)(a3+e3) + a0 e1(a2+e2)(a3+e3) + a0a1 e2(a3+e3) + a0a1a2 e3` | expand both sides and cancel the common product `a0a1a2a3` |
| H24-18 | `x^2 <= eps^2`, `y^2, z^2, u^2 <= (m+eps)^2`, `m >= 0`, `eps >= 0` | `(x y z u)^2 <= (eps (m+eps)^3)^2` | multiply the four squared inequalities |
| H24-19 | `t_1..t_24` real with `abs(t_i) <= 4 eps (m+eps)^3` for every `i` | `abs(t_1 + ... + t_24) <= 96 eps (m+eps)^3` | triangle inequality, then `24 * 4 = 96` |

### Sign tests and the slow root (`h24-lambda-assembly-and-saddle` §5)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H24-20 | `r > 0`, `d > 0`, `d < r`, `eps < 6 r d`, `-eps <= err <= eps` | `-6((r+d)^2 - r^2) + err < 0` and `-6((r-d)^2 - r^2) + err > 0` | evaluate `(r+d)^2 - r^2 = 2rd + d^2` and `(r-d)^2 - r^2 = -2rd + d^2`; use `6d(2r-d) > 6rd > eps` |
| H24-21 | `s > 0`, `s <= 3`, `eps < 3 s`, `-eps <= err <= eps` | `(6+s-6)(6+s) + err > 0` and `(6-s-6)(6-s) + err < 0` | `s(6+s) > 3s > eps` for the first; `-s(6-s) + eps < -s(6-s) + 3s = s(s-3) <= 0` for the second |
| H24-22 | `r > 0` | `k^2 - r^2 = (k - r)(k + r)` and `2 r > 0` | difference of squares; add the positive `r` to itself |

### Map multipliers (`h24-lambda-assembly-and-saddle` §5)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H24-23 | `Delta > 0`, `l > 0` | `1 + Delta l > 1` | `Delta l > 0`; add `1` |
| H24-24 | `Delta > 0`, `l < 0`, `Delta l > -2` | `-1 < 1 + Delta l < 1` | `-2 < Delta l < 0`; add `1` to each part |

### Slow eigenvalue form and interval separation (`h24-lambda-assembly-and-saddle` §5)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H24-25 | `Lambda > 0`, `abs(A) > 0`, `r = sqrt(Lambda) abs(A)`, with `sqrt(Lambda) > 0` and `sqrt(Lambda)^2 = Lambda` | `r > 0` and `r^2 = Lambda abs(A)^2` | multiply the two positives; square the product |
| H24-26 | `r > 0`, `0 < d < r`, `0 < s <= 3`, `p^2 * 2 r < sqrt 3` | `0 < p^2 (r - d)` and `p^2 (r + d) < sqrt(6 - s)` | `r - d > 0`; `p^2(r+d) < p^2 2r < sqrt3 <= sqrt(6-s)` since `s <= 3` and `sqrt` is increasing |

## Coverage of every case of child H24

| Case of the child's claim | Covered by | Status |
| --- | --- | --- |
| §1 `w^2` from `delta`, sum of the four coefficients, `Lambda = (265-660nu)/512`, positivity `>= 25/128 > 0` | H24-01 to H24-05 | eligible rational algebra; the four summands themselves DROPPED (D1) |
| §2 `d(X Y1)/dphi = abs(A)^2` at `s = 0` | H24-06, H24-07 | eligible |
| §2 fast matrix `[[0,2],[3,0]]`: char poly `l^2-6`, `det M = -6`, zero `(0, -w Y1/8)` and `(0,0)` at `Y1 = 0` | H24-08, H24-09, H24-10 | eligible |
| §2 `dz/dphi = -b/2` and `S21 = tphi - t2 b/2` | H24-11, H24-12 | eligible algebra; the identity `S21 = Lambda abs(A)^2` DROPPED (D15) |
| §2 `S21 = Lambda abs(A)^2 = r^2`, `r = sqrt(Lambda) abs(A)` | H24-25 (given the defining equation of `r`) | sqrt algebra eligible; the identification DROPPED (D15) |
| §3 Jacobian block form `J_p = [[M_p,B_p],[p^2 C_p, p^2 D_p]]` and entries `M_p = M + O(p)`, `B_p = [[b,0],[0,0]] + O(p)`, `C_p`, `D_p` limits, `O(p^3)` sizes | none | DROPPED in full (D3, D4, D5, D6) |
| §4 row scaling `det(J_p - p^2 k I) = p^4 det N_p(k)` for arbitrary entries | H24-13 | eligible |
| §4 `det N_0 = -6(k^2 - S21)`; `det(J_inf - l I) = (l^2-6) l^2` | H24-14, H24-15 | eligible |
| §4 model characteristic polynomial (kept, not needed) | H24-16 | eligible |
| §5 telescoping identity, term bound, `24`-term sum `<= 96 eps (m+eps)^3` | H24-17, H24-18, H24-19 | eligible finite algebra; the Leibniz identification of `det` with the 24 signed products DROPPED (D16) |
| §5 slow sign tests `g_p(r+-d)` and fast sign tests `chi_p` at `l^2 = 6+-s` | H24-20, H24-21 | eligible |
| §5 `k^2 - S21 = (k-r)(k+r)` and `2r > 0` | H24-22 | eligible |
| §5 existence of a root between each sign change (IVT) and "a real quartic has at most four roots" | none | DROPPED in full (D7, D8) |
| §5 disjointness of the four intervals for `p` small | H24-26 (given the explicit bound `p^2 2r < sqrt3`) | order core eligible; the smallness existence DROPPED (D10) |
| §5 eigenvalue asymptotics `+-sqrt6 + O(p+eta)`, `+-p^2(r + O(p+eta))`, sharper `+-p^2 sqrt(Lambda)abs(A) + O(p^3)` | none | DROPPED (D9) |
| §5 map multipliers `1 + Delta l`: two above `1`, two in `(-1,1)` | H24-23, H24-24 | eligible algebra; `Delta = 2 pi a0 p^3` and `0 < Delta abs(l) < 2` DROPPED (D14) |
| §6 `abs(A)` contributions vanish at the alignments; `abs(A)` is a `C^1` function of `(t,z)`; `abs(A) -> e(t)` | none | DROPPED in full (D11, D12) |
| §6 neutral `(lambda,t)` pair has multipliers exactly `1`, block triangular | none | DROPPED (D13) |
| §7 precisions to the statement (sharper `O(p^3)`, Fenichel not needed, `S21` is the eliminated derivative) | H24-12, H24-22 (the algebraic content) | restatement; the analytic sharpening DROPPED (D9) |

No case is omitted: every eligible part of each section is a row above, and every other part is in
DROPPED with its reason.

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| D1 | The four Lambda summands: `5 nu/16` from note 183 eq (4), and `0`, `w^2/32`, `15(1-3nu)/32` from the three circle means of `h24-slow-row-correction-terms` | circle averages over the eccentric anomaly (`A06` integral plus `A15` trigonometry), a cited note (183), and the sibling leaf is itself conditional on its completeness `sorry`; an unproved read-only join. Only the arithmetic sum is kept (H24-01..05) |
| D2 | J1: `T = Lambda X Y1` on the fast graph, from (4) plus the sibling's three terms | unproved read-only join; sibling conditional; no finite step |
| D3 | J2: rows (2) of note 183 hold on a fixed neighbourhood with `C^1` remainders `O(p)` in `u1,u2`, `O(p^3)` in `phi`, `p^4 O(p)` in `C` | read-only join from note 183; differentiated remainder estimates, analytic |
| D4 | J4: note 184 section 3 chart `(lambda,t,z)`, map `(lambda+omega, t, Z)`, `abs(A)` a `C^1` function of `(t,z)` with bounded derivatives and `abs(A) >= 1/2` | read-only join; cited source (184); no re-derivation |
| D5 | J6: Lipschitz smoothness of `T` and `abs(A)` giving the `O(eta)` rate on the eta-ball | read-only join; external regularity assumption, not checked |
| D6 | §3 the block entries `M_p, B_p, C_p, D_p` and their limits `M + O(p)`, `[[b,0],[0,0]] + O(p)`, `[[0,0],[t1,t2]] + O(p)`, `[[0,1],[tphi,0]] + O(p)` | requires J2, J6, and the freezing of `abs(A)`; asymptotic analysis, not finite algebra |
| D7 | existence of the slow and fast roots from the sign changes (intermediate value theorem) | external analysis; no chemlean continuity or IVT construct |
| D8 | "a real monic quartic has at most four roots", hence exactly four eigenvalues and no others | cited standard theorem (fundamental theorem of algebra); external analysis |
| D9 | eigenvalue asymptotics `l = +-sqrt6 + O(p+eta)`, `l = +-p^2(r + O(p+eta))`, and the sharper `+-p^2 sqrt(Lambda)abs(A) + O(p^3)` | limits and `O`-notation; external analysis |
| D10 | "for `p`, `eta` small" selection of `d = eps_s/(3r)`, `s = eps_f/2`, and `p^2 2r < sqrt3`, i.e. existence of the smallness range | order-limit/existence argument; only the algebraic consequence given an explicit bound is kept (H24-26) |
| D11 | §6 the chain-rule vanishing of the `abs(A)` contributions at the alignments (`d/dabs(A)` of `w abs(A) sin phi/4`, and the `dT/dX = 0` term) | requires J1, J4, and the chain rule; unproved joins plus derivatives |
| D12 | §6 `abs(A)` recovered from energy as a limit that tends to `e(t)` on the band, matching note 184 | J4 plus a limit; cited source |
| D13 | §6 the neutral pair: block-triangular derivative of the `(lambda,t,z)` map with multipliers exactly `1` | J4 chart and map form; unproved read-only join |
| D14 | `Delta = 2 pi a0 p^3` and the range `0 < Delta abs(l) < 2` that makes the split "two expanding, two contracting" | cited note 183/184 value plus an order limit; only the multiplier sign algebra is kept (H24-23, H24-24) |
| D15 | the identification `S21 = Lambda abs(A)^2 = r^2` and the definition `r = sqrt(Lambda) abs(A)` as a consequence | rests on J1; only the pure sqrt algebra given `r`'s defining equation is kept (H24-25) |
| D16 | cited and standard facts: notes 183 and 184 (sections 1-4), `h24-slow-row-correction-terms`, the intermediate value theorem, the degree-`n` root count, the Leibniz determinant formula, and "eigenvalues of `I + Delta J` are `1 + Delta l`" | cited sources plus external analysis; none re-derived inside chemlean. The finite telescoping and `24`-term bound are kept as H24-17..19 |
| D17 | numerical evidence | the leaf made no float run ("every number above is exact"); any float or `Decimal` evidence would be ineligible by the rule, so nothing numerical is admitted |
| D18 | wave-integral composition and any integral or trig atom not already listed | explicitly ineligible by the round rule; H24 contains no wave-integral atom, so no route may import one |

## Boundary

This ledger is a mechanical decomposition, not a proof of H24. It does not derive the four Lambda
summands, does not prove `T = Lambda X Y1`, does not supply the differentiated remainder estimates,
does not build the section chart, and does not establish that the four eigenvalues exist. Those are
D1-D16. Every eligible row is a single exact implication checkable as finite algebra, order,
substitution, or quotient/remainder by current chemlean. Nothing here is weakened, and no row is a
self-declared strict closure. `--sorries` on `general_theorem.chem.py` is unchanged.
