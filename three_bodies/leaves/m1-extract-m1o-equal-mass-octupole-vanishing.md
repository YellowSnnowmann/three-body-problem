# m1-extract-m1o-equal-mass-octupole-vanishing: mechanical micro-ledger for child `m1o-equal-mass-octupole-vanishing` under parent M1

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child
`m1o-equal-mass-octupole-vanishing` of parent `M1` in [`LEAF_B.md`](../LEAF_B.md). It is
read-only: no existing leaf, program or ledger is edited, and no proof program is written. It
extracts only elementary obligations that current chemlean could check as exact algebra, order,
substitution or quotient/remainder steps. Nothing here closes the leaf, `M1`, `M`, `B`, `H` or
`D`, and no row is a self-declared strict closure.

## The exact remaining claim of the child

The leaf header calls itself "proved-conditional, and the statement as given is corrected"
(read). The corrected claim, in the notation of the leaf, is:

> Let the inner pair have equal masses, so its offsets from the inner centre of mass are
> `alpha = beta = 1/2`, hence `lambda = 0`, `nu = 1/4`, and its tide weights are
> `kappa_l = beta^(l-1) - (-alpha)^(l-1)`. Let `q` be the inner relative vector, `N` the unit
> vector from the inner centre of mass to the outer body, `R` the outer distance, `r_+ = sup abs(q)`
> with `r_+ < R`, and `c` the pair coupling. Then:
>
> 1. the octupole and every odd field degree vanish: `kappa_l = 0` for odd `l`, and
>    `kappa_l = 2^(2-l)` for even `l`; in particular `kappa_2 = 1`, `kappa_3 = 0`, `kappa_4 = 1/4`;
> 2. with the Legendre coefficients `c_2, c_3, c_4` and their `u`-derivatives as displayed, the
>    spin torque satisfies `s'/(3c) = T2(q,N)/R^3 + (5/24) T4(q,N)/R^5 + err7`, where
>    `T2(X,N) = (X.N) X x N`, `T4(X,N) = (X.N)(7 (X.N)^2 - 3 abs(X)^2) X x N`; there is **no**
>    `R^-4` or `R^-6` term, and the next power after `R^-5` is `R^-7`;
> 3. the Kepler mean tensors are `M2`, `M3`, `M4` as displayed; the mean hexadecapole torque is
>    `(5/24)(w x N)/R^5` with `w = 7 M4(N,N,N,.) - 3 tr M4(N,.)`;
> 4. the remainder is `abs(err7) <= (7/24) r_+^6 / R^7`;
> 5. the spin and eccentricity-vector rates follow from the Poisson brackets, and their integrated
>    form is the per-trip net change.
>
> The original lemma ("equal inner masses kill the `R^-4` and `R^-6` torque terms", with error
> `<= C r_+^5/(dR)^6` after `T2` and `T3`) is **false as stated**: the term after `T3` is the
> hexadecapole `(5/24) T4/R^5`, of size `r^4/R^5`, with nonzero weight `alpha^3 + beta^3 = 1 - 3 nu
> = 1/4`. What is true is `kappa_3 = 0` (the octupole) and `kappa_4 = 1/4 != 0` (the
> hexadecapole survives).

Two wording slips in the leaf are corrected by its own formulas and program, and the ledger
follows the formulas, not the slips:

- Section 1 item 1 says "every term of even field degree vanishes". The correct statement, proved
  in section 2 and asserted by the program body (`zero_odd = all(kap[l] == 0 ...)`), is that every
  term of **odd** field degree (`l = 3, 5, ...`) vanishes. The program theorem is even *named*
  `..._vanish_for_even_field_degree`, a misnomer; its docstring and code say "zero for `l` odd".
- The two mass conventions of section 0 item 2 (`alpha` as a mass share or as an offset share)
  change the sign of the cubic weight. At `lambda = 0` they agree, which is the child's case.

## Read basis

- [`m1o-equal-mass-octupole-vanishing.md`](m1o-equal-mass-octupole-vanishing.md): read in full.
- [`m1o-equal-mass-octupole-vanishing.chem.py`](m1o-equal-mass-octupole-vanishing.chem.py): read
  in full; run with `--sorries`, which lists the three named sorries and the final theorem resting
  on them (`17 theorems; resting 4 on sorry`). Every "CHECKED" below names one of its theorems.
- [`m1-micro-inventory.md`](m1-micro-inventory.md): the directly linked dependency ledger; its
  `M1` section lists this leaf as an M1 leaf, non-strict. Read.
- [`m1-extract-m1.md`](m1-extract-m1.md): the parent extraction. Its `D-M1-13` already drops "the
  `m1o` leaves" wholesale as cited sources and external analysis. Read for that row only.
- Notes 104, 49, 105, Murray-Dermott, Bernstein/Zygmund, Milankovitch/LRL, Szego: **not read**;
  they are named only as the sources the leaf itself marks unread. Nothing below rests on them.

No float run is used. Every number below is exact.

## Eligibility rule used

A piece is eligible only if it is one self-contained implication whose antecedents are explicit
scalar or geometric hypotheses and whose single step is finite algebra, order, substitution, or
quotient/remainder. It must not need `A06` (FTC2 / integral term former), `A15` (symbolic
trigonometry), wave-integral composition, a cited mathematical source, an unproved read-only join,
external analysis, or numerical evidence. A desired conclusion is never used as a hypothesis: a
join's conclusion may appear only as an explicit antecedent of a one-step implication, and the
join itself is listed in DROPPED. No conclusion is weakened and no bound is widened. A conditional
row (`CONDITIONAL`) whose antecedent is a dropped premise is marked as such; the antecedent is not
thereby proved.

Legend. **CHECKED**: an existing theorem in the leaf's program proves the row. **ROUTE**: the row
is elementary and chemlean's `show`/`exact`/`change`/`repeats` can carry it, but it is not a
separate existing theorem. **CONDITIONAL**: eligible arithmetic whose antecedent is a dropped
premise.

Conventions. `alpha, beta` are the two inner-body shares with `alpha + beta = 1`; equal masses are
`alpha = beta = 1/2`. `lambda = alpha - beta`, `nu = alpha beta`. `kappa_l = beta^(l-1) -
(-alpha)^(l-1)`. `q` is the inner relative vector, `N` a unit vector, `u = q.N`, `w = abs(q)^2`,
`R > 0`, `r_+ >= abs(q)`, `c` the coupling. `e` is orbital eccentricity (`0 <= e < 1`), distinct
from the energy magnitude; `p` is the pericentre unit vector, `y` the in-plane perpendicular,
`sh = p x y`, `b = e p`, `a = 1`. `abs(.)` and `x` are written out in table cells. Every row is
one step.

## Eligible ledger

### Group A: the offset weights and the octupole cancellation (MO-01 to MO-10)

| ID | Exact hypotheses | Exact conclusion | The one step | Status |
|---|---|---|---|---|
| MO-01 | real `alpha, beta`, `alpha + beta = 1`; `lambda = alpha - beta`; `kappa_l = beta^(l-1) - (-alpha)^(l-1)` | `kappa_2 = 1` | `kappa_2 = beta - (-alpha) = beta + alpha = 1` | CHECKED |
| MO-02 | as MO-01; `nu = alpha beta` | `kappa_3 = -lambda` | `kappa_3 = beta^2 - alpha^2 = (beta - alpha)(beta + alpha) = -(alpha - beta) = -lambda` | CHECKED |
| MO-03 | as MO-01; `nu = alpha beta` | `kappa_4 = 1 - 3 nu` | `kappa_4 = beta^3 + alpha^3 = (alpha + beta)^3 - 3 alpha beta (alpha + beta) = 1 - 3 nu` | CHECKED |
| MO-04 | `alpha = beta = 1/2`; `kappa_l` as MO-01 | `kappa_2 = 1`, `kappa_3 = 0`, `kappa_4 = 1/4` | substitute `1/2`: `1/2 + 1/2 = 1`; `1/4 - 1/4 = 0`; `1/8 + 1/8 = 1/4` | CHECKED |
| MO-05 | `alpha = beta = 1/2`; `l` odd, `l >= 3`; `kappa_l` as MO-01 | `kappa_l = 0` | `l - 1` is even, so `(1/2)^(l-1) = (-1/2)^(l-1)`; the difference is zero | CHECKED |
| MO-06 | `alpha = beta = 1/2`; `l` even, `l >= 2`; `kappa_l` as MO-01 | `kappa_l = 2^(2-l)` | `l - 1` is odd, so `(-1/2)^(l-1) = -(1/2)^(l-1)`; `kappa_l = 2 (1/2)^(l-1) = 2^(2-l)` | CHECKED |
| MO-07 | `kappa_3 = 0` (MO-04); degree-3 torque `T_3 = kappa_3 c R^-4 (dc_3/du) q x N` for vectors `q, N`, scalars `c, R` | `T_3 = 0` for every `q, N, R` | multiply the product by `kappa_3 = 0` | ROUTE |
| MO-08 | `kappa_l = 0` for odd `l` (MO-05); degree-`l` torque carries `R^(-l-1)`; `kappa_6 = 1/16` (MO-06) | no `R^-4` or `R^-6` term; surviving powers `R^-3, R^-5, R^-7, ...`; the first power after `R^-5` is `R^-7` and its weight is nonzero | odd `l` gives odd `l+1` in `{4, 6, ...}`, substitute `kappa_l = 0`; `kappa_6 = 2^(-4) = 1/16 != 0` | ROUTE |
| MO-09 | `kappa_4 = 1/4` (MO-04) | `kappa_4 != 0`, so the hexadecapole (field degree 4) weight does not vanish; the original lemma's "no term after `T3`" is false | `1/4 != 0` | ROUTE |
| MO-10 | `alpha = beta = 1/2`; `W_j = beta^j - alpha^j`, `j >= 1` | `W_2 = 0` and `W_4 = 0` | `beta^j - alpha^j = 0` when `alpha = beta` | ROUTE |

### Group B: Legendre coefficients, torque factors, and the degree-by-degree torque (MO-11 to MO-22)

| ID | Exact hypotheses | Exact conclusion | The one step | Status |
|---|---|---|---|---|
| MO-11 | indeterminates `u, w, t`; `c_0 = 1`, `c_1 = u`, `c_2 = (3u^2 - w)/2`, `c_3 = (5u^3 - 3uw)/2`, `c_4 = (35u^4 - 30u^2 w + 3w^2)/8`; `F = sum_{l=0}^4 c_l t^l`; `G = (1 - 2ut + wt^2) F^2 - 1` | the coefficients of `t^0, t^1, t^2, t^3, t^4` in `G` all vanish | expand `(1 - 2ut + wt^2)F^2` and collect powers of `t` | CHECKED |
| MO-12 | `c_2 = (3u^2 - w)/2` | `dc_2/du = 3u` | differentiate the polynomial in `u` | CHECKED |
| MO-13 | `c_3 = (5u^3 - 3uw)/2` | `dc_3/du = (15u^2 - 3w)/2` | differentiate in `u` | CHECKED |
| MO-14 | `c_4 = (35u^4 - 30u^2 w + 3w^2)/8` | `dc_4/du = (5/2) u (7u^2 - 3w)` | differentiate in `u`, collect `(5/2)u` | CHECKED |
| MO-15 | `c_2 = (3u^2 - w)/2` | `dc_2/dw = -1/2` | differentiate in `w` | CHECKED |
| MO-16 | `c_4 = (35u^4 - 30u^2 w + 3w^2)/8` | `dc_4/dw = (3w - 15u^2)/4` | differentiate in `w`, collect `/8` | CHECKED |
| MO-17 | vectors `q, N`; `u = q.N`; `w = q.q`; `c = c(u,w)`; `grad c = (dc/du) N + 2 (dc/dw) q` | `q x grad c = (dc/du)(q x N)` | `q x q = 0` and bilinearity of the cross product | ROUTE |
| MO-18 | `kappa_2 = 1` (MO-04); `dc_2/du = 3u` (MO-12); degree-2 term of `s'/(3c)` is `kappa_2 (dc_2/du) q x N / (3 R^3)`; `T2(X,N) = (X.N)(X x N)` | degree-2 term `= T2(q,N)/R^3 = u q x N / R^3` | `1 * 3u / 3 = u` and `u = q.N` | ROUTE |
| MO-19 | `kappa_3 = -lambda` (MO-02); `dc_3/du = (15u^2 - 3w)/2` (MO-13); degree-3 term of `s'/(3c)` is `kappa_3 (dc_3/du) q x N / (3 R^4)` | degree-3 term `= -lambda (5u^2 - w)/2 * q x N / R^4`; zero when `lambda = 0` | `-lambda (15u^2 - 3w)/6 = -lambda (5u^2 - w)/2` | ROUTE |
| MO-20 | `kappa_4 = 1/4` (MO-04); `dc_4/du = (5/2)u(7u^2 - 3w)` (MO-14); degree-4 term of `s'/(3c)` is `kappa_4 (dc_4/du) q x N / (3 R^5)`; `T4(X,N) = (X.N)(7(X.N)^2 - 3 abs(X)^2)(X x N)` | degree-4 term `= (5/24) T4(q,N)/R^5` | `(1/4)(5/2)/3 = 5/24`; `u = q.N`, `w = abs(q)^2` | ROUTE |
| MO-21 | vectors `X, N`, `abs(N) = 1`; `T4(X,N) = (X.N)(7(X.N)^2 - 3 abs(X)^2)(X x N)`; `abs(X) <= r_+`; `R > 0` | `abs((5/24) T4(X,N)/R^5) <= (25/12) r_+^4 / R^5` | `abs(X.N) <= abs(X)`; `abs(7u^2 - 3w) <= 10 abs(X)^2`; `abs(X x N) <= abs(X)`; product `<= 10 abs(X)^4 <= 10 r_+^4`; multiply `5/24` | ROUTE |
| MO-22 | MO-18; MO-19 at `lambda = 0`; MO-20; MO-08 | `s'/(3c) = T2(q,N)/R^3 + (5/24) T4(q,N)/R^5 + (terms at powers `R^-7, R^-9, ...`)` | add the three coefficients; the odd powers are absent (MO-08); the size of the tail is MO-37 | ROUTE |

### Group C: Kepler mean tensors, conditional on the moment table (MO-23 to MO-26)

The moment table `M` used below is `M: <x> = -3e/2`, `<x^2> = (1 + 4e^2)/2`, `<y^2> = (1 - e^2)/2`,
`<xy> = 0`, `<x^3> = -5e(3 + 4e^2)/8`, `<xy^2> = -5e(1 - e^2)/8`, `<x^4> = 3(1 + 12e^2 + 8e^4)/8`,
`<x^2 y^2> = (1 - e^2)(1 + 6e^2)/8`, `<y^4> = 3(1 - e^2)^2/8`, and `<x^a y^b> = 0` for `b` odd. The
rows take `M` as explicit hypotheses. The Kepler averaging that produces `M` is **not** eligible
and is DROPPED (D-MO-03); the rows prove only the algebraic assembly from the table to the
tensors.

| ID | Exact hypotheses | Exact conclusion | The one step | Status |
|---|---|---|---|---|
| MO-23 | `a = 1`; `p, y, sh` orthonormal with `sh = p x y`; `b = e p`, `0 <= e < 1`; `(a/m) s s = (1 - e^2) sh sh`; `2 M2 = a^2(1 - e^2) Id - (a/m) s s + 5 b b`; `M` gives `<x^2>, <y^2>, <xy>` | `M2_pp = <x^2>`, `M2_yy = <y^2>`, `M2_py = 0` | substitute `p, y, sh` into the 3x3 matrix and read the three components | CHECKED |
| MO-24 | `b = e p`; `M2` as MO-23; `M3 = 5 b^3 - (15/4) sym(b M2)`; `M` gives `<x^3>, <xy^2>` | `M3_ppp = <x^3>`, `M3_pyy = <xy^2>` | substitute `b = e p` and the components of `M2`, collect | CHECKED |
| MO-25 | `b = e p`; `M2` as MO-23; `M4 = -9 b^4 + 3 sym(bb M2) + (3/2) sym(M2 M2)`; `M` gives `<x^4>, <x^2 y^2>, <y^4>` | `M4_pppp = <x^4>`, `M4_ppyy = <x^2 y^2>`, `M4_yyyy = <y^4>` | substitute `b = e p` and the components of `M2`, collect | CHECKED |
| MO-26 | `M` as above; the orbit is symmetric under `y -> -y` | every mean `<x^a y^b>` with `b` odd is zero, and every `M3`/`M4` component with an odd number of `y` slots vanishes | substitute `y -> -y`: odd monomials change sign while the mean is unchanged, so the mean is zero | CHECKED |

### Group D: the hexadecapole mean torque and its contractions (MO-27 to MO-33)

| ID | Exact hypotheses | Exact conclusion | The one step | Status |
|---|---|---|---|---|
| MO-27 | `b` in `R^3`; symmetric `M2` in `R^(3x3)`; `N` in `R^3`; `M4 = -9 sym(b^4) + 3 sym(bb M2) + (3/2) sym(M2 M2)`; `M4(N,N,N,.)_v = sum M4_(i,j,k,v) N_i N_j N_k`; `tr M4(N,.)_v = sum M4_(i,i,k,v) N_k`; `w = 7 M4(N,N,N,.) - 3 tr M4(N,.)` | `w` equals the closed vector `7 m4nnn - 3 tr4n`, with `m4nnn = -9 bN^3 b + (3/2)(bN NMN b + bN^2 MN) + (3/2) NMN MN` and `tr4n = -9 abs(b)^2 bN b + (1/2)[abs(b)^2 MN + bN trM b + 2 bN M2 b + 2 (b.MN) b] + (1/2)[trM MN + 2 M2^2 N]`, where `bN = b.N`, `NMN = N.M2.N`, `MN = M2 N`, `trM = tr M2` | contract the symmetric tensor in the three output components and collect; a polynomial identity in the 12 indeterminates `b(3), M2(6), N(3)` | CHECKED |
| MO-28 | `M4` as MO-27; `M4(N^4) = sum M4_(i,j,k,l) N_i N_j N_k N_l` | `M4(N^4) = -9 bN^4 + 3 bN^2 NMN + (3/2) NMN^2` | contract all four slots with `N`: the `b^4`, `sym(bb M2)` and `sym(M2 M2)` pieces | ROUTE |
| MO-29 | `M4` as MO-27; `tr M4(N,N) = sum M4_(i,i,j,k) N_j N_k` | `tr M4(N,N) = -9 abs(b)^2 bN^2 + (1/2)[abs(b)^2 NMN + bN^2 trM + 4 bN (b.MN)] + (1/2)[trM NMN + 2 abs(MN)^2]` | contract one pair of slots and two slots with `N`; collect | ROUTE |
| MO-30 | `M4` as MO-27; `trtr M4 = sum M4_(i,i,j,j)` | `trtr M4 = -9 abs(b)^4 + (1/2)[2 abs(b)^2 trM + 4 b.M2 b] + (1/2)[trM^2 + 2 tr(M2^2)]` | contract both pairs of slots; collect | ROUTE |
| MO-31 | `u = q.N`, `w = abs(q)^2`; `M2 = <q q>`; `NMN = N.M2.N`, `trM = tr M2`; `c_2 = (3u^2 - w)/2` | `<c_2> = (3 NMN - trM)/2` | substitute `u^2 -> N.M2.N`, `w -> tr M2` in the mean of `c_2` | ROUTE |
| MO-32 | `u = q.N`, `w = abs(q)^2`; `M4 = <q q q q>`; MO-28 to MO-30; `c_4 = (35u^4 - 30u^2 w + 3w^2)/8` | `<c_4> = (35 M4(N^4) - 30 tr M4(N,N) + 3 trtr M4)/8` | substitute `u^4 -> M4(N^4)`, `u^2 w -> tr M4(N,N)`, `w^2 -> trtr M4` | ROUTE |
| MO-33 | `w` as MO-27; `s'/(3c) = sum_l kappa_l c R^(-l-1)(dc_l/du) q x N /(3c)`; the degree-4 mean torque is `(5/24) w x N / R^5`; `3c = 3c` | mean spin rate at order `R^-5`: `<ds/dt>_5 = 3c (5/24)(w x N)/R^5 = (5c/(8 R^5)) w x N` | `3 * 5/24 = 15/24 = 5/8` | ROUTE |

### Group E: the remainder arithmetic (MO-34 to MO-37)

| ID | Exact hypotheses | Exact conclusion | The one step | Status |
|---|---|---|---|---|
| MO-34 | `l` even; `kappa_l = 2^(2-l)` (MO-06); degree-`l` term `<= (l/3) abs(kappa_l) abs(q)^l / R^(l+1)`; `rho = abs(q)/(2R)`, so `abs(q) = 2 rho R` | degree-`l` term `<= (4l/(3R)) rho^l` | `(l/3) 2^(2-l) (2R)^l = (l/3) 4 R^l`; multiply by `rho^l/R^(l+1)` | ROUTE |
| MO-35 | rationals `4/3`, `14`, `1/64` | `(4/3) * 14 * (1/64) = 7/24` | multiply the fractions | CHECKED |
| MO-36 | `rho = abs(q)/(2R)`; `R > 0`; `abs(q) = r` | `(4/3) * 14 * rho^6 / R = (7/24) r^6 / R^7` | substitute `rho^6 = r^6/(64 R^6)` and simplify | ROUTE |
| MO-37 | `sum over even l >= 6 of l rho^l <= 14 rho^6` (DROPPED, D-MO-06); MO-34; MO-36; `r <= r_+` | `abs(err7) <= (7/24) r_+^6 / R^7` | multiply the geometric-tail bound by `4/(3R)` and substitute MO-36 | CONDITIONAL |

## Coverage of every case of the child's claim

| Case of the child's claim | Eligible rows | Status of the case |
|---|---|---|
| Offset weights at equal masses; octupole (`l = 3`) vanishes | MO-01 to MO-10 | eligible exact algebra; the tide-offset reading and the `alpha`-convention are DROPPED (D-MO-02) |
| Legendre coefficients `c_2, c_3, c_4` and their `u`/`w` derivatives | MO-11 to MO-16 | eligible exact polynomial algebra; the Legendre expansion itself is DROPPED (D-MO-01) |
| Torque factor `q x grad c`, and the `R^-3`, `R^-4`, `R^-5` coefficients | MO-17 to MO-20 | eligible; the chain-rule gradient form is a DROPPED join (D-MO-19) |
| Corrected statement: `T2/R^3 + (5/24) T4/R^5`, no `R^-4`/`R^-6`, next `R^-7` | MO-08, MO-09, MO-19 (at `lambda = 0`), MO-20, MO-22 | eligible; the size `r^4/R^5` bound MO-21 |
| The original lemma is false (hexadecapole survives with weight `1/4`) | MO-03, MO-04, MO-06, MO-09, MO-20 | eligible exact algebra; the numeric witness `720929/182250` is DROPPED (D-MO-15) |
| Kepler mean tensors `M2`, `M3`, `M4` | MO-23 to MO-26 | eligible *conditional on the moment table*; the Kepler averaging is DROPPED (D-MO-03) |
| Hexadecapole mean torque `w = 7 M4(N,N,N,.) - 3 tr M4(N,.)` | MO-27 to MO-33 | eligible exact contraction algebra; the phase average `<T4> = w x N` is DROPPED (D-MO-04) |
| Remainder `(7/24) r_+^6/R^7` | MO-34 to MO-37 | eligible arithmetic; Bernstein, term-by-term gradient and the infinite tail sum are DROPPED (D-MO-05, D-MO-06) |
| Spin and eccentricity-vector rates from Poisson brackets | MO-33 (leading arithmetic only) | mostly DROPPED: brackets cited and sampled only (D-MO-08), sign test sampled (D-MO-09) |
| Per-trip net change `Delta s`, `Delta A` | none | DROPPED in full; rests on the three sorries (D-MO-10) |
| `lambda != 0` case | MO-19 (algebra only) | the leaf does not treat it; note 105 cited (D-MO-13) |
| Joins: `s' = q x tide`, offsets, Legendre, Kepler mean, covariance, scaling | none | all DROPPED (D-MO-01, D-MO-02, D-MO-03, D-MO-11, D-MO-12, D-MO-19) |
| `E_s`, `E_A` bounds; outer-path correction; `d`-dependence | none | DROPPED, not tried (D-MO-14) |
| Numerical / sampled evidence of any kind | none | DROPPED (D-MO-18) |
| Parent edge to `M1` | none | DROPPED; this child does not close `M1` (D-MO-20) |

No case of the child's claim is omitted: each case has either an eligible mechanical part or a
DROPPED entry, and most have both. The leaf's own three named sorries are D-MO-05, D-MO-07 and
D-MO-08; the final theorem is D-MO-10.

## DROPPED (ineligible), with the exact reason

- **D-MO-01. The Legendre expansion.** `1/abs(R N - x) = sum_l abs(x)^l P_l(cos g)/R^(l+1)` for
  `abs(x) < R`, its term-by-term gradient, and the identification of `c_l` as the coefficients of
  `(1 - 2ut + wt^2)^(-1/2)`. Leaf joins 3; textbook, recalled, **not read**. Ineligible: a cited
  mathematical source and an unproved read-only join. Only the finite generating relation MO-11 is
  eligible.
- **D-MO-02. The tide reading `s' = q x (tide)` and the two-offset tide.** Leaf joins 1 and 2: the
  pair's own force is central so only the outer field twists `s`, and the tide is the outer field
  at the two offsets `-alpha q`, `beta q`. The leaf itself flags the `alpha`-as-mass-share versus
  offset-share convention. Ineligible: unproved read-only joins. Only the `kappa_l` algebra
  (MO-01 to MO-10) is eligible.
- **D-MO-03. The Kepler time mean and the Wallis averages.** `u dt = dq`; the time mean is the
  eccentric-anomaly mean with weight `1 - e cos E`; `(1/2pi) int cos^i sin^j =
  (i-1)!!(j-1)!!/(i+j)!!`. Leaf join 4; Murray-Dermott ch. 2, recalled, **not read**. A phase
  average over an ellipse; wave-integral composition. Ineligible: cited source, wave-integral
  composition. Only the assembly from the explicit moment table (MO-23 to MO-26) is eligible.
- **D-MO-04. The mean torques `<q x grad c_l>` and `<T4(q,N)> = w x N`.** The leaf states the
  mean hexadecapole torque and checks `l = 2, 4` only at 45 rational samples (3 frames x 5
  ellipses x 3 unit vectors). The general mean is a phase average, and the samples are evidence
  only. Ineligible: wave-integral composition and numerical/sampled evidence. Only the general
  contraction identity MO-27 and the arithmetic MO-31 to MO-33 are eligible.
- **D-MO-05. Bernstein's inequality and term-by-term gradient.** `abs(d/dg P_l(cos g)) <= l`, hence
  `abs(q x grad(abs(q)^l P_l)) <= l abs(q)^l`; and differentiation inside the Legendre sum. Leaf
  named sorry 1; a cited textbook fact, and symbolic trigonometry. Ineligible: cited source,
  external analysis, `A15`. Only the arithmetic MO-34 to MO-36 is eligible.
- **D-MO-06. The infinite geometric tail.** `sum_{j>=0} (6+j) 2^(-j) = 14`, used as
  `sum_{l even >= 6} l rho^l <= 14 rho^6` for `rho <= 1/2`. The infinite series sum is external
  analysis; the program checks only 60 terms (`sum(...) < 14`), which is evidence, not the limit.
  Ineligible: external analysis and numerical evidence. Only `(4/3)*14*(1/64) = 7/24` (MO-35) is
  eligible.
- **D-MO-07. The orbit-average / primitive replacement (sorry 2).** `the_orbit_average_replaces_
  the_instantaneous_degree_four_torque_with_a_boundary_error`: norm bounds for the primitive of
  the oscillating degree-4 tensor of `q`, its time-derivative error, and the analogue of the note
  105 section 2 boundary terms. Unproved in the program and hand analysis. Ineligible: external
  analysis.
- **D-MO-08. The Poisson brackets and the rates (sorry 3).** `{s_i,s_j} = e_ijk s_k`,
  `{s_i,A_j} = e_ijk A_k`, `{A_i,A_j} = e_ijk s_k/(m a)` for every Kepler state, and
  `<ds/dt> = -(g_s x s + g_A x A)`, `<dA/dt> = -(g_s x A + g_A x s/(m a))`. Milankovitch /
  Laplace-Runge-Lenz, recalled and **not read**; checked only at samples. Ineligible: cited source,
  external Hamiltonian mechanics, sampled evidence.
- **D-MO-09. The sign test and the three-route equivalence.** `the_other_sign_of_the_last_bracket_
  is_rejected` and `the_averaged_potential_gives_the_spin_and_eccentricity_rates_with_sigma_plus_
  one` compare direct orbit averages with bracket rates at 45 exact rational samples. Sampled
  evidence; it fixes a sign but proves nothing for all states. Ineligible: numerical/sampled
  evidence.
- **D-MO-10. The per-trip net change (final theorem, sorry 4).**
  `the_net_change_over_one_trip_has_no_r_to_the_minus_four_term...` rests on D-MO-05, D-MO-07 and
  D-MO-08; there is no per-power statement for the integral over the actual trip, and the
  feedback of the quadrupole on `R(t), N(t)` is not expanded. Ineligible: external analysis and
  the three sorries.
- **D-MO-11. Covariance and the sampled tensor identity.** Leaf join 5: the planar tensor identity
  "holds in every frame because it is a tensor identity"; the program checks the full 3D `M4`
  identity on 3 frames x 5 ellipses. Ineligible: an unproved read-only join and sampled evidence.
- **D-MO-12. Scaling in `a`.** The program works at `a = m = 1`; the general case is said to follow
  "by dimensions". Ineligible: an unproved read-only join / external dimensional argument.
- **D-MO-13. The `lambda != 0` case.** `kappa_3 = -lambda` and the octupole mean `M3` of note 105;
  the leaf explicitly does not treat it. Note 105 cited, not read. Ineligible: cited source.
  Only the algebra MO-19 is eligible.
- **D-MO-14. The untried bounds.** Bounds on `E_s`, `E_A`; the outer-path correction; the
  dependence of the `c/R^(l+1)` weights on `d`. The leaf lists these as "not tried". Ineligible:
  external analysis.
- **D-MO-15. The original false statement and its numeric witness.** The lemma's "error after `T2`
  and `T3` is `<= C r_+^5/(dR)^6`" is false. The leaf's witness "frame 2, `e = 3/5`,
  `N = (2,1,2)/3`, first component `720929/182250 != 0`" is a numerical/sample value and decides
  nothing by itself. The *statement* of the correction is eligible as MO-09, MO-20; the witness is
  DROPPED as numerical evidence.
- **D-MO-16. Cited sources.** Note 105 (tide expansion, `T2`, `T3`, `M2`, `M3`, the error bound),
  notes 104 and 49, Murray-Dermott ch. 2, Bernstein/Zygmund, Milankovitch/LRL, Szego, the Legendre
  generating function. Marked in the leaf as read or not read; nothing here rests on them.
  Ineligible: cited mathematical sources.
- **D-MO-17. `A06`, `A15` and wave-integral composition.** FTC2 / any integral term former,
  symbolic trigonometry, and any wave-integral or phase-average atom. Explicitly excluded by the
  round rule. No eligible row uses one.
- **D-MO-18. Numerical and sampled evidence of every kind.** The 45 samples, the 3-frame x
  5-ellipse `M4` checks, the 60-term tail sum, the specific rational sample `720929/182250`, and
  any float run (the leaf records none). Numerical evidence decides nothing.
- **D-MO-19. Unproved read-only joins.** The chain-rule form `grad c = (dc/du) N + 2 (dc/dw) q`;
  the cross-product reduction `q x q = 0` is used inside MO-17 but the gradient form is an
  antecedent only. List: `J-tide`, `J-offset`, `J-Legendre`, `J-Kepler-mean`, `J-grad`,
  `J-covariance`, `J-Bernstein`, `J-LRL`, `J-scale`. Ineligible as facts; each appears only as an
  explicit antecedent of an eligible row.
- **D-MO-20. The parent edge to `M1`.** This leaf is a non-strict child of `M1` (inventory row
  `M1`, and `D-M1-13` of [`m1-extract-m1.md`](m1-extract-m1.md)). Nothing here establishes the M1
  turn margin or any M1 leaf; the edge `m1o -> M1` is DROPPED. The leaf itself does not close the
  child (three sorries).

## Boundary

This ledger is a mechanical decomposition, not a proof of the child. It proves no dynamical fact:
no tide reading, no Kepler average, no mean torque, no Bernstein bound, no Poisson bracket, no
per-trip change. Every eligible row is one exact implication, conditional on the dropped joins and
premises named above. The program's three named sorries (D-MO-05, D-MO-07, D-MO-08) and the final
theorem (D-MO-10) stay open. The corrected statement is recorded: the octupole (`l = 3`) vanishes,
the hexadecapole (`l = 4`, weight `1/4`) survives, and the original error bound is false. No
strict closure is claimed for this child or for `M1`.
