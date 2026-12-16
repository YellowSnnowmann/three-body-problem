# m1-extract-h23: mechanical micro-ledger for child h23-torque-integration-by-parts under parent H2

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child
`h23-torque-integration-by-parts` of parent `H2` in [LEAF_B.md](../LEAF_B.md), row
`H23 = Compute the averaged torque at the locked orientation`. Scope files (read in full):
[`h23-torque-integration-by-parts.md`](h23-torque-integration-by-parts.md) (270 lines) and
[`h23-torque-integration-by-parts.totum.py`](h23-torque-integration-by-parts.totum.py) (621
lines). Read only the directly linked dependency material needed for the blockers: the child's
own `R1`, `R2`, `R4` joins and, for context, the H2 ledger row
[`m1-extract-h2.md`](m1-extract-h2.md). Not read, not used: notes 184 to 187 beyond the child's
one-line status remark, and any outside paper (the child uses none).

This is read-only: no existing leaf, program or ledger is edited, and no proof program is
written. Nothing here closes `H23`, `H2`, `H` or `D`. No row is a self-declared strict closure.

## The exact remaining claim of h23

The child is `proved-conditional`. Its machine-checked section 2 derives `(3)`, the rates `F`,
`G`, `O0`, and section 3 gives a hand order count. What remains (section 5, `--sorries`) is
exactly two pieces: `R1, R2` (the normal form and band inputs from leaves H21 and H22) and `R4`
(the section 3 order bookkeeping). The claim being divided is the target

    mean over theta in [0, 2 pi] of  I(theta) = nu p^4 * 5 X Y1 / 16 + O(p^5),
    I(theta) = -2 x y W (1 + C/(rho H)) a^2 l^2 q^(-3) / (1 - Omega),

with `x = cos theta`, `y = sin theta`, `W = 1 + X x + Y1 y`, `O0 = -3 W x^2/4`, and `X, Y1` the
section values. The same target in frozen form is note 183 (4):
`-2 mean(x y W O0 + x^3 F/3 - y^3 G/3) = 5 X Y1 / 16`.

The target is an average (an integral) and the source rates are read from note 183. Both are
ineligible by the round rule. What is eligible is the finite algebra that the child's program
checks: scalar/rational identities and pure polynomial (dot/cross, substitution, collect)
identities. These are recorded below; the average itself and the order bookkeeping are entered
in DROPPED.

## Joins made by reading (no program checks these) -- all dropped

- **R1.** Normal form (H21, note 183 s.1): `I` and `|L|` fixed, `L = s + rho h`, outer force is
  `grad <Psi>/rho` to relative `p^6`, `|s|` moves `O(p^7)` per circuit. Read-only join. D01.
- **R2.** Band sizes (H22, note 183 s.1-2): `a^2, |s|, p^2 Q, l^2, 1 + C/(rho H)` are
  `1 + O(p^2)`, `c = sigma p + O(p^2)`, noncircular/octupole/hexadecapole forces are relative
  `p^4` and belong to H24. Read-only join. D02.
- **R3.** Calculus rules: product and chain rule, `d/dr_i (r.r)^(-1/2) = -r_i (r.r)^(-3/2)`,
  the `d/dtheta` time change, the frame identity `g.df = (g.dk - c g.dm)/l`, and the
  fundamental theorem of calculus. Read-only join / external calculus. D03.
- **R4.** Order bookkeeping (section 3): Taylor in `H` and the sizes of the remainders. Hand
  proof, external asymptotic analysis. D04.

## Sources, and read status

Read in full: the child `.md` and `.totum.py`. Read only the directly linked ledger
`m1-extract-h2.md` for the parent row. The child's cited notes 95 (section 1) and 183 (all) are
marked read by the child; the child's own status claims for notes 184-187 are not used here.
No outside paper is used. Anything that rests on a cited note or a read-only join is dropped
(D20), not used as a hypothesis of an eligible row.

## Eligibility rule used

A row is eligible only if it is a single self-contained implication whose antecedents are
explicit scalar, polynomial or geometric hypotheses and whose one step is finite algebra,
substitution, order, or quotient/remainder checkable by current totum. No row imports a
circle average, a continuous integral, a trigonometric derivative, the FTC, a cited source, a
read-only join, external analysis, or numerical evidence. A positive square root appears only as
an exact antecedent. The quadrupole force form, when it appears, is an explicit polynomial
hypothesis, not a derived step; its derivation is dropped (D08).

Notation: `nu`, `gam`, `K`, `sK`, `p`, `q`, `a`, `l`, `c`, `x`, `y`, `X`, `Y`, `w` are real
symbols with `K = sK^2`, `sK > 0`, `rho = gam/(K nu)`, `H = sK q / p`, `Q = q^2/p^2`,
`R = Q/w`, `W = 1 + X x + Y y`, `x^2 + y^2 = 1`, `a0 = 3 gam/(4 sK)`,
`sigma = nu sK/(2 gam)`, `O0 = -3 W x^2/4`, `T1 = (15 l^2 x^2 - 3 - 6 l^2) x`,
`T2 = (15 l^2 x^2 - 3) y`, and at `l = 1`, `T1 = (15 x^2 - 9) x`, `T2 = (15 x^2 - 3) y`.

## Case coverage of the child's claim

| case | exact case | disposition |
| --- | --- | --- |
| C01 | the target mean and the definition of `I`, `O0` (s.1) | the average is dropped (D05); the `O0` form is carried in E17 |
| C02 | s.2 item 1, quadrupole of `Psi` | series/truncation dropped (D06); coefficient arithmetic E04 |
| C03 | s.2 item 2, ring mean of the quadrupole | dropped (D07) |
| C04 | s.2 item 3, ring mean over `rho` | E05 |
| C05 | s.2 item 4, quadrupole acceleration | derivation dropped (D08); the force form is a hypothesis in E15, E16 |
| C06 | s.2 item 5, Kepler part keeps the eccentricity vector | E12 |
| C07 | s.2 item 6, osculating velocity and radius | E13 |
| C08 | s.2 item 7, in-plane rate ignores the normal force | E14 |
| C09 | s.2 item 8, inertial rate is `F, G` | E15 |
| C10 | s.2 item 9, spin rate of note 183 | E16 |
| C11 | s.2 item 10, frame rate is `nu p^4 O0` | E17 for the `g.ds/l` part; `1/abs(s)` and `c g.dm/l` dropped (D09) |
| C12 | s.2 item 11, `f, g` are the derived rates (S2) | E18 |
| C13 | s.2 item 12, `C(H)`, `dC/dH` | E06 |
| C14 | s.2 item 13, `c` and the cosine | E07 |
| C15 | s.2 item 14, torque factor three | E19; the `D0 C = mean (3)` reading dropped (D05) |
| C16 | s.3 step 1, `S` a function of `H` alone | dropped (D10) |
| C17 | s.3 step 2, `H` driven by `I` | dropped (D11) |
| C18 | s.3 step 3, Taylor in `H` | dropped (D12) |
| C19 | s.3 step 4, running-integral identity | dropped (D13, FTC) |
| C20 | s.3 step 5, `mean J` | dropped (D14) |
| C21 | s.3 step 6 and the final `nu p^4 5 X Y1/16` | dropped (D15) |
| C22 | s.4, `X Y1 = abs(A)^2 sin(2 phi)/2` and the `Lambda` feed | sine identity dropped (D16); rational sum E08; H24 terms dropped (D17) |
| C23 | s.5 gap `R1` | dropped (D01) |
| C24 | s.5 gap `R2` | dropped (D02) |
| C25 | s.5 gap `R4` | dropped (D04) |
| C26 | mutation controls | dropped (D18), numerical evidence |
| C27 | cited notes 95, 183, 184-187; leaves H21, H22 | dropped (D20), cited/read sources |
| C28 | float runs (`b_polar_averages.py`, `b_polar_torque.totum.py`) | dropped (D19), numerical evidence |
| C29 | any route through A06, A15, wave-integral composition | dropped by the round rule (D21) |
| C30 | the whole theorem `h23_torque_value` / any strict closure | dropped (D22), still rests on two sorries |

No case of the child's claim is omitted: every eligible part is a row below and every other part
is in DROPPED with its reason.

## Eligible obligations (H23-E01 to H23-E20)

### Scalar, rational, and quotient/remainder rows

**H23-E01. The product `2 a0 sigma` is `3 nu/4`.**
*Hypotheses:* `a0 = 3 gam/(4 sK)`, `sigma = nu sK/(2 gam)`, `gam, sK, nu` real and nonzero.
*Conclusion:* `2 a0 sigma = 3 nu/4`.
*Step:* substitute both definitions; `2 * (3 gam/(4 sK)) * (nu sK/(2 gam))`; cancel `gam`, `sK`.
*Check:* rational identity, the child's `2 a0 sigma = 3 nu/4` (note 183 check).

**H23-E02. The rate ratio `2 a0/(rho sK)` is `3 nu/2`.**
*Hypotheses:* `a0 = 3 gam/(4 sK)`, `rho = gam/(K nu)`, `K = sK^2`, `sK > 0`.
*Conclusion:* `2 a0/(rho sK) = 3 nu/2`.
*Step:* substitute `a0`, `rho`: `(3 gam/(2 sK)) * (K nu/(gam sK)) = 3 K nu/(2 sK^2)`; use `K = sK^2`.
*Check:* rational identity.

**H23-E03. The action identity `H^2 = K Q`.**
*Hypotheses:* `H = sK q/p`, `Q = q^2/p^2`, `K = sK^2`, `p` nonzero.
*Conclusion:* `H^2 = K Q`.
*Step:* square `H = sK q/p`; substitute `K = sK^2`; `sK^2 q^2/p^2 = K Q`.
*Check:* substitution identity, the child's `H^2 = K Q`.

**H23-E04. The binomial coefficients are `1, -1/2, 3/8`.**
*Hypotheses:* `c_k = C(2k,k)/(-4)^k` for `k = 0, 1, 2`.
*Conclusion:* `c_0 = 1`, `c_1 = -1/2`, `c_2 = 3/8`.
*Step:* evaluate `C(2,1)/(-4) = 2/(-4)` and `C(4,2)/16 = 6/16`.
*Check:* rational arithmetic. Only the coefficients are eligible; the series itself is D06.

**H23-E05. Dividing the ring mean by `rho` multiplies by `K nu`.**
*Hypotheses:* `rho = gam/(K nu)`, `a` real.
*Conclusion:* `gam a^2 / rho = K nu a^2`.
*Step:* `gam/rho = gam * K nu/gam = K nu`; multiply by `a^2`.
*Check:* substitution/quotient.

**H23-E06. The cleared form of `dC/dH = -(rho + C/H)`.**
*Hypotheses:* `Cnum = L2 - 1 - rho^2 H^2`, `Cnum = 2 rho H C`, `dnum = -2 rho^2 H`.
*Conclusion:* `H dnum - Cnum = -(2 rho^2 H^2 + Cnum)`.
*Step:* substitute `dnum` and `Cnum`; both sides equal `-rho^2 H^2 - L2 + 1`.
*Check:* polynomial identity, the child's `c_is_a_function_of_h_on_a_circuit`. This is the
quotient rule for `C = Cnum/(2 rho H)` cleared of denominators; the derivative itself is D03.

**H23-E07. The cosine `c` is fixed by `H` and `abs(s)`.**
*Hypotheses:* `abs(L)^2 = s^2 + 2 rho H s c + rho^2 H^2`, `s` real.
*Conclusion:* `abs(L)^2 - 1 - rho^2 H^2 = 2 rho H s c + s^2 - 1`.
*Step:* subtract `1 + rho^2 H^2` from both sides of the expansion; collect.
*Check:* substitution identity, the child's `c_and_the_cosine`.

**H23-E08. The `Lambda` sum is `(15 - 35 nu + w^2)/32`.**
*Hypotheses:* `nu`, `w` rationals.
*Conclusion:* `5 nu/16 + 0 + w^2/32 + 15(1 - 3 nu)/32 = (15 - 35 nu + w^2)/32`.
*Step:* put all terms over `32`: `10 nu/32 + w^2/32 + (15 - 45 nu)/32`; collect.
*Check:* rational arithmetic, the child's `h24_sum_matches_lambda`. The H24 terms themselves are D17.

### Polynomial and vector identities

**H23-E09. The frame dot and cross.**
*Hypotheses:* `k = (l, 0, c)`, `N = (x, y, 0)`.
*Conclusion:* `k.N = l x`; `k x N = (-c y, c x, l y)`.
*Step:* expand the dot and the three cross-product components.
*Check:* polynomial identity.

**H23-E10. The `6 x y` bracket identity.**
*Hypotheses:* `T1 = (15 x^2 - 9) x`, `T2 = (15 x^2 - 3) y`.
*Conclusion:* `x T2 - y T1 = 6 x y`.
*Step:* factor `x y`; `(15 x^2 - 3) - (15 x^2 - 9) = 6`.
*Check:* polynomial identity.

**H23-E11. The Kepler force leaves the eccentricity vector fixed.**
*Hypotheses:* `n.n = 1`, `h = (R n) x v`, `aK = -K n/R^2`, `Ndot = (v - n (n.v))/R`, `R` nonzero.
*Conclusion:* `aK x h / K - Ndot = 0`.
*Step:* expand `aK x h` and subtract; every component is `v_i (n.n - 1)/R`, which vanishes.
*Check:* polynomial/vector identity, the child's `kepler_part_keeps_the_eccentricity_vector`.

**H23-E12. The osculating velocity and radius.**
*Hypotheses:* `N = (x, y, 0)`, `V = (v1, v2, 0)`, `h = (0, 0, H)`, `H = R(x v2 - y v1)`,
`A = V x h/K - N`, `x^2 + y^2 = 1`.
*Conclusion:* `(K/H) e3 x (A + N) = V` and `K (1 + A.N) R = H^2`.
*Step:* expand `A`, form the cross and dot, substitute `H`; the radius identity is `H^2` minus
`K R (x^2 + y^2 - 1)`.
*Check:* polynomial identity, the child's `osculating_velocity_and_radius`.

**H23-E13. The normal force does not enter the in-plane rate.**
*Hypotheses:* `n = (x, y, 0)`, `V = (v1, v2, 0)`, `h = (0, 0, H)`, `acc = (b1, b2, b3)`,
`rate = acc x h + V x (R n x acc)`.
*Conclusion:* the first two components of `rate` do not contain `b3`.
*Step:* the coefficient of `b3` in each in-plane component is zero; `b3` survives only in
component three.
*Check:* polynomial coefficient identity, the child's
`in_plane_eccentricity_rate_ignores_the_normal_force`.

**H23-E14. The inertial eccentricity rate is `F` and `G` before the frame turns.**
*Hypotheses:* `N = (x, y, 0)`, `k = (l, 0, c)`, `R = Q/w`, `Q = q^2/p^2`, `H = sK q/p`,
`K = sK^2`, `W = 1 + X x + Y y`, `x^2 + y^2 = 1`, the quadrupole force

    acc = (K nu a^2/4) R^(-4) [ (15 (k.N)^2 - 3) N - 6 (k.N) k ],

`V = (K/H)(-(Y + y), X + x)`, and `B = rate` where `rate = acc x h + V x (R N x acc)`, `h = (0,0,H)`.
*Conclusion:* the first two components of `(R^2/(H K)) B` equal

    (nu a^2 p^4 q^(-4)/4) ( W^2 T2 + 6 l^2 W x y (X + x),
                             -W^2 T1 + 6 l^2 W x y (Y + y) ),

with `T1 = (15 l^2 x^2 - 3 - 6 l^2) x`, `T2 = (15 l^2 x^2 - 3) y`.
*Step:* expand the two cross products, substitute `R = Q/w`, `w = W`, `Q = q^2/p^2` and
`H = sK q/p`, and collect; use `K = sK^2`.
*Check:* the child's `the_inertial_eccentricity_rate_is_f_and_g`. The force derivation (item 4)
is D08 and is not used as a step; the force is the stated polynomial hypothesis.

**H23-E15. The spin rate at the locked orientation.**
*Hypotheses:* as in E14 for `N`, `k`, `acc`, `R`, `Q`, `H`, `K`; `rho = gam/(K nu)`,
`a0 = 3 gam/(4 sK)`, `spin = -rho (R^2/H)(R N x acc)`.
*Conclusion:* `spin = -2 a0 p^3 a^2 q^(-3) W (k.N) (k x N)`.
*Step:* expand `R N x acc`, substitute `rho`, `K = sK^2`, `H = sK q/p`, `R = Q/w`, `w = W`, and
collect; `gam` cancels to give `a0`.
*Check:* the child's `the_spin_rate_of_note_183`.

**H23-E16. The frame rate is `nu p^4 O0` at `abs(s) = 1`.**
*Hypotheses:* `spin_g = c x (-2 a0 p^3 a^2 q^(-3) W l)`, `Omega = spin_g/l`, `c = sigma p`,
`2 a0 sigma = 3 nu/4` (E01), `O0 = -3 W x^2/4`.
*Conclusion:* `Omega = nu p^4 a^2 q^(-3) O0`.
*Step:* substitute the `g`-component and `c = sigma p`; `-2 a0 sigma p^4 W x^2 = -(3 nu/4) p^4 W x^2
= nu p^4 O0`.
*Check:* the child's `the_frame_rate_is_nu_p4_o0`. The factors `1/abs(s)` and `c g.dm/l` are D09.

**H23-E17. `f` and `g` are the derived rates.**
*Hypotheses:* at `l = a = q = 1`, `w = W`, the E14 in-plane rate `(fi, gi)`; the frame turn
`(nu p^4 O0)(Y, -X)`; `F = (1/4)(W^2 T2 + 6 W x y (X + x)) + O0 Y`,
`G = (1/4)(-W^2 T1 + 6 W x y (Y + y)) - O0 X`, with `T1 = (15 x^2 - 9) x`, `T2 = (15 x^2 - 3) y`.
*Conclusion:* `fi + (nu p^4 O0) Y = nu p^4 F` and `gi - (nu p^4 O0) X = nu p^4 G`.
*Step:* substitute `l = a = q = 1` in E14, add the turn, and collect the `nu p^4` coefficient.
*Check:* the child's `f_and_g_of_note_183_are_the_derived_rates` (S2).

**H23-E18. The third spin component is `a0 p^3` times `(3)` without its two factors.**
*Hypotheses:* `spin` as in E15, `k = (l, 0, c)`, `N = (x, y, 0)`.
*Conclusion:* `spin_3 = a0 p^3 (-2 x y W a^2 l^2 q^(-3))`.
*Step:* `(k x N)_3 = l y`; substitute into E15: `-2 a0 p^3 a^2 q^(-3) W (l x)(l y)`, collect.
*Check:* the child's `the_torque_factor_three` (the `m`-component identity). The reading that its
average is the mean of `(3)` is D05.

## Already machine-checked, not open obligations

The child's `.totum.py` already checks E04 (inside `the_quadrupole_of_psi_has_coefficient_gamma`),
E05 (`ring_mean_over_rho_is_the_k_nu_potential`), E06 (`c_is_a_function_of_h_on_a_circuit`), E07
(`c_and_the_cosine`), E08 (`h24_sum_matches_lambda`), E11
(`kepler_part_keeps_the_eccentricity_vector`), E12 (`osculating_velocity_and_radius`), E13
(`in_plane_eccentricity_rate_ignores_the_normal_force`), E14
(`the_inertial_eccentricity_rate_is_f_and_g`), E15 (`the_spin_rate_of_note_183`), E16
(`the_frame_rate_is_nu_p4_o0`), E17 (`f_and_g_of_note_183_are_the_derived_rates`), and E18
(`the_torque_factor_three`). E01, E02, E03, E09, E10 are elementary scalar/vector identities of
the same kind, used inside those checks but not yet named as separate program theorems. None is
an open dynamical claim, and none is the target average.

## DROPPED pieces, with reasons

- **D01. `R1`, the normal form (H21, note 183 s.1).** An unproved read-only join from a cited
  source: `I`, `|L|` fixed, `L = s + rho h`, the `grad <Psi>/rho` force, `|s|` moving `O(p^7)`.
  No program checks it. Ineligible.
- **D02. `R2`, the band sizes (H22, note 183 s.1-2).** An unproved read-only join: the
  `1 + O(p^2)` sizes, `c = sigma p + O(p^2)`, the H24 force order. Ineligible. This is why E14's
  prefactor `l^2 a^2 q^(-4) = 1 + O(p^2)` and E16's `1/abs(s) = 1 + O(p^2)` are not used.
- **D03. `R3`, the calculus rules.** Product/chain rule, `d/dr_i (r.r)^(-1/2)`, the `d/dtheta`
  time change, the frame identity, and the FTC are external calculus and a read-only join.
  Eligible rows use only pre-derived polynomial expressions; no derivative of a trigonometric
  atom appears in a row.
- **D04. `R4`, the section 3 order bookkeeping.** The Taylor expansion in `H` and the remainder
  sizes are a hand proof with asymptotic `O(p^k)` analysis. Ineligible.
- **D05. The target average `mean I = nu p^4 5 X Y1/16 + O(p^5)`.** A continuous circle average
  (an integral) of a trigonometric polynomial. It needs A06 (FTC/integral) and A15 (trig); the
  value `5/16` is an integral, not finite algebra. `the_frozen_torque_has_zero_circle_mean`,
  `the_means_of_f_and_g_vanish`, `equation_four_by_parts`, `equation_four_without_parts` and
  `the_value_is_independent_of_how_fast_the_scale_factors_move` all evaluate circle means through
  the child's rational-moment `mean` helper, so they are dropped as a whole. Ineligible.
- **D06. The quadrupole series and its truncation (item 1).** `(1+z)^(-1/2) = 1 - z/2 + 3 z^2/8`
  is the general binomial theorem (external analysis) and a series truncation. Only the
  coefficient arithmetic is kept (E04). Ineligible as a series.
- **D07. The ring mean of the quadrupole (item 2).** `mean over the circle of (3 u^2 - 1)/2 =
  (1 - 3 n3^2)/4` is a circle average (A15/A06). Ineligible.
- **D08. The quadrupole acceleration (item 4).** Deriving it differentiates `U1` with
  `d/dr_i (r.r)^(-1/2)`, which is the read join R3 and external calculus. Ineligible; E14, E15
  carry the resulting force as an explicit polynomial hypothesis.
- **D09. The dropped frame-rate factors (item 10).** Replacing `1/abs(s)` by `1 + O(p^2)` and
  dropping `c g.dm/l` use the band sizes R2 and the frame identity R3. Ineligible; E16 states the
  `abs(s) = 1` identity only.
- **D10. Section 3 step 1, `S` is a function of `H` alone.** The derivative bounds `dS/dH = O(p)`,
  `d^2 S/dH^2 = O(p^2)` and the `O(p^9)` drift of `l^2` through `|s|` need R1, R2 and order
  analysis. Ineligible.
- **D11. Section 3 step 2, `H` is driven by `I`.** `dC/dtheta = a0 p^3 I + O(p^7)` and
  `H - H(0) = mu0 Pi + O(p^7)` combine R4 with the H24 force order. Ineligible.
- **D12. Section 3 step 3, Taylor in `H`.** Expanding `S(H)` to second order and bounding the
  remainder is external Taylor/order analysis (R4). Ineligible.
- **D13. Section 3 step 4, the running-integral identity.** `mean(Pi I) = pi (mean I)^2` uses
  `Pi' = I`, `Pi(0) = 0`, and the fundamental theorem of calculus (A06). The program's
  `a_function_times_its_running_integral_has_mean_half_its_mean_squared` is only a polynomial
  proxy and itself uses a trigonometric derivative and a circle mean, so it is dropped too.
  Ineligible.
- **D14. Section 3 step 5, `mean J`.** Expanding `Omega`, the rate errors `O(p^5)`, the change of
  `W` within the circuit, and the primitives `PhiF, PhiG` all use circle means (A15/A06) and
  order bookkeeping (R4). Ineligible.
- **D15. Section 3 step 6 and the final value.** `S0 = 1 + O(p^2)` (R2) and the assembly
  `mean I = nu p^4 5 X Y1/16 + O(p^5)` are the target average plus a band input. Ineligible; this
  is the conclusion, not a step.
- **D16. Section 4, `X Y1 = abs(A)^2 sin(2 phi)/2`.** A trigonometric identity involving the
  section angle `phi` (A15). Ineligible.
- **D17. Section 4, the H24 terms.** The terms `0`, `w^2/32`, `15(1 - 3 nu)/32` are not checked
  here (the child says so); only their rational sum is kept (E08). The terms themselves are an
  unproved dependency. Ineligible.
- **D18. Mutation controls of section 2.** Changing `-3/4` to `-1/2`, `6` to `5`, `a0`, `3/8` to
  `1/2`, `15` to `14` and re-running is a numerical experiment (and a deleted copy). Ineligible.
- **D19. Float and numerical evidence.** `three_bodies/b_polar_averages.py`,
  `three_bodies/b_polar_torque.totum.py`, and any `Decimal`/float quadrature. A float run is a
  guess, not a proof. Ineligible.
- **D20. Cited sources.** Notes 95 (s.1), 183 (all), 184-187, and leaves H21/H22. Read but not
  re-derived; nothing may rest on a cited source as an eligible hypothesis. Ineligible.
- **D21. Any route through A06, A15, or wave-integral composition.** No eligible row uses a
  definite integral, a trigonometric derivative, a phase average, or a composed wave integral.
  Such a route is excluded by the round rule.
- **D22. The general theorem `h23_torque_value` and any strict closure.** It rests on the two
  `sorry`s (`R1, R2` and `R4`); `--sorries` lists both. No self-declared closure is made here.

## Boundary: what the eligible rows give, and what they do not

- They give the **algebraic skeleton** of h23: the constant and unit identities (E01 to E03,
  E05), the series coefficient arithmetic (E04), the `C(H)` and cosine substitutions (E06, E07),
  the `Lambda` sum (E08), the frame and bracket identities (E09, E10), the Kepler/osculating/
  in-plane vector algebra (E11 to E13), the exact inertial, spin, frame, `F/G` and torque-factor
  identities (E14 to E18). Together they reproduce every exact polynomial statement the child's
  program checks, without any average or derivative taken inside a row.
- They do **not** prove h23. The target average `mean I = nu p^4 5 X Y1/16 + O(p^5)` (D05, D15),
  the input joins R1/R2 (D01, D02), the calculus rules R3 (D03), and the order bookkeeping R4
  (D04, D10 to D14) are all ineligible. No eligible row establishes that `I` has that mean, that
  `S` is a function of `H`, or that the remainders are `O(p^5)`.
- **No strict closure.** `strict_closed` is not asserted. h23 remains conditional on R1, R2 and
  on the hand proof R4; the eligible rows are only the mechanical algebra, recorded so a reviewer
  can see exactly what is left.
