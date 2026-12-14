# m1-extract-h22: mechanical micro-ledger for h22-spin-rate-and-frame-lock under parent H2

**Scope.** Child **h22** of node **H2** under **H** (and hence under **M1**), with the statement in
[`h22-spin-rate-and-frame-lock.md`](h22-spin-rate-and-frame-lock.md) and its checks in
[`h22-spin-rate-and-frame-lock.chem.py`](h22-spin-rate-and-frame-lock.chem.py). This is a ledger,
not a proof: it writes no chemlean program, edits no existing file, and closes no node. h22 stays
**proved-conditional**, resting on the hand joins J1 to J6. Nothing here declares a strict closure.

**The remaining claim, exactly.** In the band coordinates of note 183 (normal form (1), inner mean
longitude removed, `K = 1+gamma`, `nu = alpha beta`, `rho = gamma/(K nu)`, `a0 = 3 gamma/(4 sqrt K)`,
`sigma = nu sqrt K/(2 gamma)`, `H = |h|`, `Q = H^2/K`, `m = h/H`, `k = s/|s|`, `c = k.m`,
`l = sqrt(1-c^2)`, `f = (k-cm)/l`, `g = m x f`, `N = x f + y g`, `A = X f + Y1 g`,
`W = 1+X x+Y1 y`), the child claims:

1. the spin rate `ds/dchi = -2 a0 p^3 W (k.N) k x N (1+O(p^2))`, absolute error `O(p^5)`;
2. the frame rate `Omega = nu p^4 O0 + O(p^5)` with `O0 = -3 W x^2/4`, and exact
   `dtheta/dchi = 1 - Omega`;
3. the orientation lock `D0 phi = p^2 v + O(p^3)`, given `c = sigma p + p^2 v + O(p^3)`;
4. two corrections to note 183: the in-plane error is `O(p^6)`, and `dtheta/dchi` is exact.

The arithmetic skeleton is checked or checkable in chemlean. The size estimates (which terms are
`O(p^k)`), the normal form, the force derivation, the circuit integration, and the band hypothesis
`v` bounded are hand joins. A float run is not used.

**Joins made by reading (no program checks these).** J1 the normal form (1) of note 183 s.1, taken
from H21. J2 the relative `O(p^2)` scale errors `a^2 = 1+O(p^2)`, `p H/sqrt K = 1+O(p^2)`,
`p^2 Q = 1+O(p^2)`. J3 the inner means (quadrupole circular, octupole/hexadecapole `O(p^4)`), read
from notes 100 s.5, 101, 105. J4 freezing `X, Y1, c, Q` over one circuit costs `O(p^6)`. J5 `v`
bounded, i.e. `c = sigma p + O(p^2)`, a hypothesis of the band (note 183 s.2), not a result. J6
uniformity in `A` on a compact range `eps <= |A| <= 1-eps`.

**Sources, and read status.** Read in full: `h22-spin-rate-and-frame-lock.md` and its `.chem.py`;
read only the directly linked dependency needed for the blockers, `h22-inner-averaged-rates.md`
(H22 sibling, for the `O0`/frame notation), and the note references inside the child (notes 183
s.1-3, 100 s.5, 104 s.4, 95 s.1). These are cited hand sources, marked **read**, and nothing in the
eligible rows rests on them. No outside paper is used. `h22-inner-averaged-rates.md` marks note 100
as **not re-read**; the child h22 claims only note 100 s.5 by reference, and no eligible row uses it.

**Method.** Each eligible row is one self-contained elementary implication: exact scalar/geometric
hypotheses, one exact conclusion, exactly one proof step (a polynomial or cross-product identity,
an order or quotient comparison, a substitution, or a reciprocal/square step). A row names the
routine that checks it (`show`, `given`, or expansion). No new or lax proof rule is proposed. A
scalar or geometric hypothesis is admitted only as the exact antecedent of the implication; no
desired conclusion is hidden as a hypothesis. The `.chem.py` already closes a subset; those rows
are cross-referenced in section 4.

**Legend.** ELIGIBLE = finite algebra, order, substitution or quotient that current chemlean can
check and that needs none of the excluded inputs. DROPPED = needs A06 (FTC2 / definite integrals),
A15 (symbolic trigonometry / `pi`), wave-integral composition, a cited source, an unproved
read-only join, external analysis, or numerical evidence, or is the open dynamical conclusion.

## 1. The exact remaining claim, split

The child decomposes into: the exact identities (E1)-(E3); the force and torque; the spin rate in
`chi`; the components and `Omega`; the `c, H` facts; the rate of `A` in the frame; the circuit
increment of `phi`; and the two note-183 corrections. Only the algebra and the order consequences
are eligible. The chain is:

1. constants: `nu` from masses, `rho K nu = gamma`, `2 a0 sigma = 3 nu/4`, `3 gamma/(2 sqrt K) = 2 a0`.
2. `R = Q/W` and `1/R = K W/H^2` from E1.
3. `theta' = 1 - Omega` from E3.
4. `Y x N = 0`, `Y x k = -R k x N`, torque, `ds/dt`, then `ds/dchi` (spin rate).
5. `k.N`, `k x N` components; `g.s'`; `g.f'`; `Omega` remainder; `Omega` leading `nu p^4 O0`.
6. `|L|^2`, `C`, `C = sigma p + p^2 v`, `p H/sqrt K = 1`.
7. frame components `X', Y1'`; `phi' = (X A'.g - Y1 A'.f)/|A|^2 - Omega`; in-plane rate, `l^2`
   linearity, `a^2/Q^2 = p^4`, physical `A' = nu p^4 (F_I, G_I)`.
8. circle means; `mean(phi')`; `c - sigma p = p^2 v`; the conditional division `Delta phi/Delta`.

## 2. Case coverage

Every case of the child's claim is assigned eligible rows or entered in section 5. No case is
omitted.

| case | exact case | disposition |
| --- | --- | --- |
| C01 | masses / multipole coefficient `nu` | H22-E01 |
| C02 | `rho K nu = gamma` | H22-E02 |
| C03 | `2 a0 sigma = 3 nu/4`, `a0 sigma = 3 nu/8` | H22-E03, H22-E04 |
| C04 | `3 gamma/(2 sqrt K) = 2 a0` | H22-E05 |
| C05 | E1: `R = Q/W`, `1/R = K W/H^2` | H22-E06, H22-E07; vector derivation dropped (D07) |
| C06 | E2: `V = (K/H) m x (A+N)` | dropped (D08) |
| C07 | E3: `theta' = 1 - Omega` | H22-E08; kinematic/trig derivation dropped (D09) |
| C08 | force `F_o` is the gradient of `Psi_bar` | dropped (D10); coefficient H22-E01 |
| C09 | torque only the `k` term survives | H22-E09, H22-E10 |
| C10 | `ds/dt = -(3 gamma a^2/(2R^3))(k.N) k x N` | H22-E11 |
| C11 | spin rate `ds/dchi` (first claim) | H22-E12, H22-E13, H22-E14 |
| C12 | spin-rate error `O(p^5)`, `a^2 = 1+O(p^2)` | dropped (D02, D26) |
| C13 | `k.N`, `k x N` in the frame | H22-E15 |
| C14 | `g.s'` component | H22-E16 |
| C15 | `dm/dchi = O(p^5)` | dropped (D11) |
| C16 | `g.f' = (g.k' - c g.m')/l` | H22-E17 |
| C17 | `Omega = -2 a0 p^3 c W x^2 - (c/l) g.m'` (exact remainder) | H22-E18 |
| C18 | `Omega = nu p^4 O0 + O(p^5)` (second claim) | H22-E19; `O(p^5)/O(p^6)` dropped (D12) |
| C19 | `|L|^2` expansion | H22-E20 |
| C20 | `C = c|s| + (|s|^2-1)/(2 rho H)` | H22-E21 |
| C21 | `C = sigma p + p^2 v` | H22-E22 |
| C22 | `c = sigma p + p^2 v + O(p^3)` | `O(p^3)` part dropped (D13) |
| C23 | `H = sqrt K/p + O(p)`, `p H/sqrt K = 1+O(p^2)` | exact part H22-E23; `O` parts dropped (D14) |
| C24 | `A' = [F x h + V x (Y x F)]/K` (ODE) | dropped (D15) |
| C25 | in-plane rate is `nu p^4 (F_I, G_I)`, no vertical part | H22-E27, H22-E30, H22-E31; `O(p^6)` dropped (D16) |
| C26 | `l^2` linearity of the rate | H22-E28 |
| C27 | `l^2 - 1 = -c^2` | H22-E29 |
| C28 | frame components `X', Y1'` | H22-E24 |
| C29 | `phi' = (X A'.g - Y1 A'.f)/|A|^2 - Omega` | H22-E25, H22-E26 |
| C30 | circle means `mean(W x^2)`, `mean(F_I)`, `mean(G_I)`, locked means | H22-E32, H22-E33, H22-E34 |
| C31 | `mean` of the inertial rotation `= -(3 nu/8) p^4` | H22-E35 |
| C32 | `mean(Omega) = -a0 p^3 c` | H22-E36 |
| C33 | `mean(phi') = a0 p^3 (c - sigma p) = a0 p^5 v` | H22-E37, H22-E38, H22-E39 |
| C34 | `Delta phi = 2 pi a0 p^5 v + O(p^6)` (circuit integral) | dropped (D17, D18) |
| C35 | `D0 phi = p^2 v + O(p^3)` (lock) | conditional division H22-E40; open conclusion dropped (D25) |
| C36 | note-183 correction 1 (`O(p^6)` in-plane, `-2 a0 p^5 v W x^2(Y1,-X)`) | error-size claim dropped (D16, D19) |
| C37 | note-183 correction 2 (`dtheta/dchi` exact) | H22-E08 |
| C38 | uniformity in `A` (J6) | dropped (D06) |
| C39 | both signs of `theta'`, `Omega`, `ds/dchi` | H22-E08, H22-E14, H22-E18, H22-E19 (no sign restriction used) |
| C40 | any route through A06, A15, wave-integral composition | excluded (D22, D23, D24) |
| C41 | cited sources (notes 183, 100, 101, 104, 105, 95) | dropped (D20) |
| C42 | numerical evidence / float run | dropped (D21) |

## 3. Eligible obligations

**H22-E01. The multipole coefficient is `nu`.**
*Hypotheses:* `alpha > 0`, `beta > 0`, `alpha + beta = 1`, `nu = alpha beta`.
*Conclusion:* `alpha beta^2 + beta alpha^2 = nu`.
*Step:* factor `alpha beta (alpha+beta)` and substitute `alpha+beta = 1`.
*Route:* `show`; polynomial identity.

**H22-E02. The reduced-mass product is `gamma`.**
*Hypotheses:* `gamma > 0`, `K > 0`, `nu > 0`, `rho = gamma/(K nu)`.
*Conclusion:* `rho K nu = gamma`.
*Step:* substitute `rho`; the `K` and `nu` cancel.
*Route:* `show`; quotient identity.

**H22-E03. The rotation constant.**
*Hypotheses:* `gamma > 0`, `nu > 0`, `s > 0`, `s^2 = K`, `a0 = 3 gamma/(4 s)`,
`sigma = nu s/(2 gamma)`.
*Conclusion:* `2 a0 sigma = 3 nu/4`.
*Step:* substitute `a0, sigma`; `gamma, s` cancel to `3 nu/4`.
*Route:* `show`; checked by `the_constants_of_the_rotation_agree`.

**H22-E04. Half the rotation constant.**
*Hypotheses:* `a0 sigma = 3 nu/4` (H22-E03).
*Conclusion:* `a0 sigma = 3 nu/8`.
*Step:* divide by `2`.
*Route:* `show`; quotient.

**H22-E05. The spin prefactor.**
*Hypotheses:* `gamma > 0`, `s > 0`, `a0 = 3 gamma/(4 s)`.
*Conclusion:* `3 gamma/(2 s) = 2 a0`.
*Step:* substitute `a0`; `2·3 gamma/(4 s) = 3 gamma/(2 s)`.
*Route:* `show`; checked by `the_spin_rate_prefactor_is_two_a0`.

**H22-E06. The outer distance is `Q/W`.**
*Hypotheses:* `K W = H^2/R`, `Q = H^2/K`, `W = 1 + A.N`, `W != 0`.
*Conclusion:* `R = Q/W`.
*Step:* `Q/W = (H^2/K)/W = H^2/(K W) = (H^2/R)/K ... = R` using `K W = H^2/R`.
*Route:* `show`; substitution and quotient. The vector derivation of `K W = H^2/R` is D07.

**H22-E07. The reciprocal distance.**
*Hypotheses:* `R = Q/W` (H22-E06), `R != 0`, `W != 0`, `Q != 0`.
*Conclusion:* `1/R = K W/H^2` with `H^2 = K Q`.
*Step:* invert `R = Q/W` and substitute `Q = H^2/K`.
*Route:* `show`; reciprocal and quotient.

**H22-E08. The frame-lock identity.**
*Hypotheses:* `theta' + Omega = n.N'` and `n.N' = 1` (exact kinematic identities of E3).
*Conclusion:* `theta' = 1 - Omega`.
*Step:* substitute `n.N' = 1` into `theta' + Omega = n.N'` and subtract `Omega`.
*Route:* `show`; substitution. The frame/trig derivation of the two identities is D09.

**H22-E09. The outer direction kills two cross products.**
*Hypotheses:* `Y = R N`, `R != 0`.
*Conclusion:* `Y x N = 0` and `Y x k = -R (k x N)`.
*Step:* `Y x N = R(N x N) = 0`; `Y x k = R(N x k) = -R(k x N)`.
*Route:* `show`; cross-product identity.

**H22-E10. The torque keeps only the `k` term.**
*Hypotheses:* `F_o = (K nu a^2/(4R^4))[(15(k.N)^2-3)N - 6(k.N)k]`, `a = 1`, `Y = R N`,
H22-E09.
*Conclusion:* `Y x F_o = (3 K nu (k.N)/(2R^3)) (k x N)`.
*Step:* expand `Y x F_o`; the `(15(k.N)^2-3)(Y x N)` term vanishes; `-6(k.N)(Y x k) =
6R(k.N)(k x N)`; collect `K nu/(4R^4)·6R = 3Knu/(2R^3)`.
*Route:* `show`; cross-product polynomial identity.

**H22-E11. The spin rate in time.**
*Hypotheses:* `ds/dt = -rho (dh/dt)`, `dh/dt = (3 K nu (k.N)/(2R^3))(k x N)` (H22-E10),
`rho K nu = gamma` (H22-E02).
*Conclusion:* `ds/dt = -(3 gamma (k.N)/(2R^3)) (k x N)`.
*Step:* substitute `dh/dt`; `rho·3Knu = 3gamma`.
*Route:* `show`; substitution.

**H22-E12. The spin rate in `chi`.**
*Hypotheses:* `ds/dt = -(3 gamma (k.N)/(2R^3))(k x N)` (H22-E11), `dt/dchi = R^2/H`,
`1/R = K W/H^2` (H22-E07).
*Conclusion:* `ds/dchi = -(3 gamma K W/(2H^3))(k.N)(k x N)`.
*Step:* multiply by `dt/dchi`: `1/(R^3)·R^2/H = 1/(RH)`; use `1/(RH) = K W/H^3`.
*Route:* `show`; quotient and substitution.

**H22-E13. The `H` power collapses.**
*Hypotheses:* `H = s/p`, `s^2 = K`, `s > 0`, `p > 0`, `K > 0`.
*Conclusion:* `K/H^3 = p^3/s`.
*Step:* `H^3 = s^3/p^3`; `K/H^3 = K p^3/s^3 = p^3/s` since `s^2 = K`.
*Route:* `show`; quotient.

**H22-E14. The first claim (spin rate).**
*Hypotheses:* H22-E12, H22-E13, `3 gamma/(2 s) = 2 a0` (H22-E05), `a = 1`.
*Conclusion:* `ds/dchi = -2 a0 p^3 W (k.N)(k x N)`.
*Step:* substitute `K/H^3 = p^3/s` and `3 gamma/(2s) = 2 a0`; collect `p^3 W`.
*Route:* `show`; substitution. The absolute `O(p^5)` error and `a^2 = 1+O(p^2)` are D02, D26.

**H22-E15. Components of `k.N` and `k x N`.**
*Hypotheses:* `k = c m + l f`, `N = x f + y g`, `(f,g,m)` orthonormal right-handed,
`c^2 + l^2 = 1`.
*Conclusion:* `k.N = l x` and `k x N = (-c y) f + (c x) g + (l y) m`.
*Step:* expand the dot and cross products in the orthonormal basis.
*Route:* `show`; checked by `the_frame_components_of_k_cross_N`.

**H22-E16. The `g` component of `s'`.**
*Hypotheses:* `s' = -2 a0 p^3 W (k.N)(k x N)` (H22-E14), `k.N = l x`, `k x N` as H22-E15.
*Conclusion:* `g.s' = -2 a0 p^3 c l W x^2`.
*Step:* `g.(k x N) = c x`; multiply `(l x)(c x)`.
*Route:* `show`; substitution.

**H22-E17. The derivative of `f` in the `g` direction.**
*Hypotheses:* `f = (k - c m)/l`, `g.f = 0`, `g.m = 0`, `l != 0`.
*Conclusion:* `g.f' = (g.k' - c g.m')/l`.
*Step:* differentiate `f` and take the `g` component; `g.(k - c m) = 0` but `g.f = 0` fixes `g.f'`
from the derivative of `g.f = 0`; divide by `l`.
*Route:* `show`; substitution and quotient.

**H22-E18. The frame rate with exact remainder.**
*Hypotheses:* `Omega = g.f'`, H22-E17, `g.k' = g.s'/|s|`, `|s| = 1`, H22-E16, `l != 0`.
*Conclusion:* `Omega = -2 a0 p^3 c W x^2 - (c/l) g.m'`.
*Step:* substitute `g.k' = g.s' = -2 a0 p^3 c l W x^2` and divide by `l`; keep `-(c/l) g.m'`.
This is exact; no size error.
*Route:* `show`; substitution. The claim `-(c/l)g.m'` is `O(p^6)` is D12.

**H22-E19. The second claim (frame rate leading term).**
*Hypotheses:* `Omega_lead = -2 a0 p^3 c W x^2` (H22-E18 with the remainder dropped),
`c = sigma p`, `2 a0 sigma = 3 nu/4` (H22-E03), `O0 = -3 W x^2/4`.
*Conclusion:* `Omega_lead = nu p^4 O0`.
*Step:* `-2 a0 (sigma p) p^3 W x^2 = -(3 nu/4) p^4 W x^2 = nu p^4 (-3 W x^2/4)`.
*Route:* `show`; substitution. The `O(p^5)` remainder and `c = sigma p + O(p^2)` are D12, D13.

**H22-E20. The `L` square expansion.**
*Hypotheses:* `L = s + rho h`, `h = H m`, `s = |s| k`, `c = k.m`.
*Conclusion:* `|L|^2 = |s|^2 + 2 rho H c |s| + rho^2 H^2`.
*Step:* expand `|s + rho h|^2`; `s.h = |s| H (k.m) = |s| H c`; `|h|^2 = H^2`.
*Route:* `show`; dot-product identity.

**H22-E21. Solving for `C`.**
*Hypotheses:* `C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)`, H22-E20, `rho H != 0`.
*Conclusion:* `C = c|s| + (|s|^2 - 1)/(2 rho H)`.
*Step:* substitute `|L|^2`; the `rho^2 H^2` terms cancel; divide each remainder by `2 rho H`.
*Route:* `show`; substitution and quotient.

**H22-E22. `v` rearranges to `C`.**
*Hypotheses:* `v = (C - sigma p)/p^2`, `p != 0`.
*Conclusion:* `C = sigma p + p^2 v`.
*Step:* multiply both sides by `p^2` and add `sigma p`.
*Route:* `show`; quotient.

**H22-E23. The `H` normalization.**
*Hypotheses:* `H = s/p`, `s^2 = K`, `s > 0`, `p > 0`, `K > 0`.
*Conclusion:* `p H/s = 1`.
*Step:* `p(s/p)/s = 1`.
*Route:* `show`; quotient. The `1+O(p^2)` form is D14.

**H22-E24. The frame components of `A'`.**
*Hypotheses:* `A = X f + Y1 g`, `A.m = 0`, `(f,g,m)` orthonormal, `f.f' = 0`, `g.f' = Omega`,
`f.g' = -Omega`.
*Conclusion:* `X' = A'.f + Omega Y1` and `Y1' = A'.g - Omega X`.
*Step:* differentiate `A = X f + Y1 g`; `A'.f = X' + X f'.f + Y1 g'.f = X' - Omega Y1`;
`A'.g = Y1' + X f'.g + Y1 g'.g = Y1' + Omega X`.
*Route:* `show`; substitution.

**H22-E25. The numerator of `phi'`.**
*Hypotheses:* H22-E24, `|A|^2 = X^2 + Y1^2`.
*Conclusion:* `X Y1' - Y1 X' = X A'.g - Y1 A'.f - Omega(X^2 + Y1^2)`.
*Step:* substitute `X', Y1'` and collect `-Omega(X^2 + Y1^2)`.
*Route:* `show`; polynomial identity.

**H22-E26. The angle rate.**
*Hypotheses:* `phi' = (X Y1' - Y1 X')/|A|^2`, H22-E25, `|A|^2 != 0`.
*Conclusion:* `phi' = (X A'.g - Y1 A'.f)/|A|^2 - Omega`.
*Step:* substitute the numerator and split the fraction.
*Route:* `show`; substitution. The arctan-derivative identity is D19.

**H22-E27. The in-plane rate is the stated polynomial.**
*Hypotheses:* normalized units (`K = H = nu = a = 1`, `Q = 1`); `F_o = (W^4/4)[(15x^2-3)N -
6x f]` at `l = 1`; `V = m x (A+N)`; `Y = N/W`; `rate = W(F_o x m) + V x (N x F_o)`;
`rate = W^3 A'`; `W != 0`; `F_I = (W^2 T2 + 6Wxy(X+x))/4`, `G_I = (-W^2 T1 + 6Wxy(Y1+y))/4`,
`T1 = (15x^2-9)x`, `T2 = (15x^2-3)y`.
*Conclusion:* `A'.f = F_I`, `A'.g = G_I`, `A'.m = 0`.
*Step:* expand `W^3 A' = W(F_o x m) + V x (N x F_o)`, read off `rate.f = W^3 F_I`,
`rate.g = W^3 G_I`, `rate.m = 0`, and divide by `W^3`.
*Route:* `show`; checked by `the_in_plane_apsidal_rate_is_the_stated_polynomial`.

**H22-E28. The rate is linear in `l^2` and in-plane.**
*Hypotheses:* `rate(l^2)` as in H22-E27 with `l^2` an atom; `rate(0)`, `rate(1)` its values.
*Conclusion:* `rate(l^2) = rate(1) + (l^2 - 1)(rate(1) - rate(0))` componentwise and
`rate(l^2).m = 0`.
*Step:* the cross-product expansion is affine in `l^2`; the vertical component vanishes at both
`l^2 = 0` and `l^2 = 1`, hence identically.
*Route:* `show`; checked by `the_apsidal_rate_is_linear_in_l_squared_and_stays_in_plane`.

**H22-E29. The `l^2` remainder is `-c^2`.**
*Hypotheses:* `c^2 + l^2 = 1`.
*Conclusion:* `l^2 - 1 = -c^2`.
*Step:* subtract `1` from `l^2 = 1 - c^2`.
*Route:* `show`; polynomial identity.

**H22-E30. The scale collapses to `p^4`.**
*Hypotheses:* `a = 1`, `Q = 1/p^2`, `p != 0`, `nu > 0`.
*Conclusion:* `nu a^2/Q^2 = nu p^4`.
*Step:* `a^2/Q^2 = 1/(1/p^2)^2 = p^4`.
*Route:* `show`; quotient. The relative `O(p^2)` correction is D16.

**H22-E31. The physical in-plane rate.**
*Hypotheses:* H22-E27 in normalized units, H22-E30, `rate = W^3 A'` with `W != 0`.
*Conclusion:* `A'.f = nu p^4 F_I` and `A'.g = nu p^4 G_I`.
*Step:* rescale the normalized `A'.f = F_I` by the factor `nu a^2/Q^2 = nu p^4`.
*Route:* `show`; substitution.

**H22-E32. The circle mean of `W x^2`.**
*Hypotheses:* `W = 1 + X x + Y1 y`, `(x,y)` on the unit circle, mean over `theta`.
*Conclusion:* `mean(W x^2) = 1/2`.
*Step:* `mean(x^2) = 1/2`, `mean(x^3) = mean(x^2 y) = 0` (odd moments vanish).
*Route:* `show`; checked by `the_frame_rate_has_circle_mean_one_half_of_minus_three_nu_over_four`.

**H22-E33. The circle means of `F_I, G_I`.**
*Hypotheses:* `F_I, G_I` as in H22-E27.
*Conclusion:* `mean(F_I) = 3 Y1/8` and `mean(G_I) = -3 X/8`.
*Step:* reduce the polynomial means with `mean(x^2)=mean(y^2)=1/2` and vanishing odd moments.
*Route:* `show`; checked by `the_frame_rate_alone_does_not_vanish`.

**H22-E34. The locked means vanish.**
*Hypotheses:* `O0 = -3 W x^2/4`, `F_I, G_I` as in H22-E27.
*Conclusion:* `mean(F_I + O0 Y1) = 0` and `mean(G_I - O0 X) = 0`.
*Step:* `mean(O0) = -3/8`; `mean(F_I) = 3Y1/8` cancels `Y1 mean(O0)`; likewise for `G_I`.
*Route:* `show`; checked by `the_frozen_apsidal_rate_in_the_locked_frame_has_zero_mean`.

**H22-E35. The mean inertial rotation.**
*Hypotheses:* H22-E31, H22-E32, H22-E33, `|A|^2 = X^2 + Y1^2`, `|A|^2 != 0`, mean is linear.
*Conclusion:* `mean((X A'.g - Y1 A'.f)/|A|^2) = -(3 nu/8) p^4`.
*Step:* `X mean(G_I) - Y1 mean(F_I) = -3X^2/8 - 3Y1^2/8 = -(3/8)(X^2+Y1^2)`; divide by `|A|^2`.
*Route:* `show`; polynomial identity.

**H22-E36. The mean frame rate.**
*Hypotheses:* `Omega_lead = -2 a0 p^3 c W x^2`, H22-E32.
*Conclusion:* `mean(Omega_lead) = -a0 p^3 c`.
*Step:* `-2 a0 p^3 c · (1/2) = -a0 p^3 c`.
*Route:* `show`; substitution.

**H22-E37. The mean angle rate.**
*Hypotheses:* H22-E35, H22-E36, `mean(phi') = mean((X A'.g - Y1 A'.f)/|A|^2) - mean(Omega)`
(linearity), `a0 sigma = 3 nu/8` (H22-E04).
*Conclusion:* `mean(phi') = a0 p^3 (c - sigma p)`.
*Step:* `-(3 nu/8)p^4 + a0 p^3 c = -a0 sigma p^4 + a0 p^3 c = a0 p^3(c - sigma p)`.
*Route:* `show`; substitution.

**H22-E38. The `c` displacement is the spin lag.**
*Hypotheses:* `c = sigma p + p^2 v` (H22-E22).
*Conclusion:* `c - sigma p = p^2 v`.
*Step:* subtract `sigma p`.
*Route:* `show`; substitution.

**H22-E39. The mean angle rate is the lag.**
*Hypotheses:* H22-E37, H22-E38.
*Conclusion:* `mean(phi') = a0 p^5 v`.
*Step:* substitute `c - sigma p = p^2 v`; `a0 p^3 · p^2 v = a0 p^5 v`.
*Route:* `show`; substitution.

**H22-E40. The conditional lock division.**
*Hypotheses:* `Delta phi = 2 pi a0 p^5 v`, `Delta = 2 pi a0 p^3`, `a0 > 0`, `p > 0`.
*Conclusion:* `Delta phi/Delta = p^2 v`.
*Step:* cancel the common exact factor `2 pi a0 p^3`; `p^5/p^3 = p^2`.
*Route:* `show`; quotient. The antecedents `Delta phi`, `Delta` are the dropped circuit integral
(D17, D18); this row is only the exact division.

## 4. Already machine-checked, not open obligations

The child's `.chem.py` closes H22-E03, H22-E05, H22-E15, H22-E27, H22-E28, H22-E32, H22-E33 and
H22-E34 as the theorems `the_constants_of_the_rotation_agree`,
`the_spin_rate_prefactor_is_two_a0`, `the_frame_components_of_k_cross_N`,
`the_in_plane_apsidal_rate_is_the_stated_polynomial`,
`the_apsidal_rate_is_linear_in_l_squared_and_stays_in_plane`,
`the_frame_rate_has_circle_mean_one_half_of_minus_three_nu_over_four`,
`the_frame_rate_alone_does_not_vanish`, and
`the_frozen_apsidal_rate_in_the_locked_frame_has_zero_mean`. The remaining eligible rows
(H22-E01, E02, E04, E06 to E14, E16 to E26, E29 to E31, E35 to E40) are elementary implications of
the same kind, not yet written as programs. None is an open dynamical claim. The child's summary
theorem `the_lock_lemma_given_its_order_estimates` rests on the five `sorry`s J1 to J5; `--sorries`
on the child lists exactly J1 to J5.

## 5. Dropped pieces, with reasons

- **D01. J1, the normal form (1) of note 183 s.1.** A read join from H21; the child says no program
  checks it. Ineligible.
- **D02. J2, the relative `O(p^2)` scale errors** `a^2 = 1+O(p^2)`, `p H/sqrt K = 1+O(p^2)`,
  `p^2 Q = 1+O(p^2)`. Size estimates by hand; the middle uses `c = O(p)` (D05). Ineligible.
- **D03. J3, the inner means** (quadrupole circular, octupole and hexadecapole `O(p^4)`). Cited
  hand estimates from notes 100 s.5, 101, 105. Ineligible as a source.
- **D04. J4, freezing `X, Y1, c, Q` over one circuit costs `O(p^6)`.** A hand size estimate.
  Ineligible.
- **D05. J5, `v` bounded, i.e. `c = O(p)`.** A hypothesis of the band (note 183 s.2), not derived.
  Ineligible as an input; E22/E38 use only the algebraic rearrangement.
- **D06. J6, uniformity in `A`** on a compact range and the blow-up near `|A| = 0, |A| = 1`. A
  uniformity selection, not finite algebra. Ineligible.
- **D07. The vector derivation of E1**: `N.(V x h) = H^2/R`, `K(1+A.N) = H^2/R`. Vector calculus
  and a read join. Ineligible; E06 keeps only the scalar quotient.
- **D08. E2**, `V = (K/H) m x (A+N)` from `V x h = K(A+N)` and `V.h = 0`. A vector triple-product
  identity plus the read join; no program checks it. Ineligible.
- **D09. The kinematic derivation of E3**: frame derivatives, `n.f' = cos(theta) Omega`,
  `n.g' = sin(theta) Omega`, and `h = R^2 N x N'` giving `n.N' = 1`. Symbolic trigonometry and
  frame differentiation. Ineligible; E08 keeps only the substitution.
- **D10. The multipole expansion of `Psi` and its gradient `F_o = grad(Psi_bar)/rho`.** Calculus on
  the third-body potential plus cited notes 100/101/105. Ineligible; only the coefficient E01 and
  the torque algebra E10 survive.
- **D11. `dm/dchi = O(c p^4) = O(p^5)`.** A size estimate on the outer normal. Ineligible.
- **D12. The `Omega` remainder.** `-(c/l) g.m' = O(p^6)` and the relative `O(p^2)` error giving
  `O(p^6)`/`O(p^5)`. Size estimates. Ineligible; E18 keeps the exact remainder algebraically.
- **D13. `c = sigma p + p^2 v + O(p^3)`.** From `C = c + O(p^3)` with `|s| = 1 + O(p^2)`. Size
  estimate. Ineligible; E22/E38 use only the exact rearrangement.
- **D14. `H = sqrt K/p + O(p)`, `p H/sqrt K = 1+O(p^2)`.** Size estimate. Ineligible; E23 keeps the
  exact conditional `p H/s = 1`.
- **D15. The ODE identification** `A' = [F x h + V x (Y x F)]/K` from `V' = -K N/R^2 + F_o`.
  Differentiation of the eccentricity vector plus the read join J1. Ineligible.
- **D16. The in-plane rate `O(p^6)` error** and `a^2/Q^2 = p^4(1+O(p^2))`, plus the correction
  `-2 a0 p^5 v W x^2 (Y1, -X)`. Size estimates and a correction claim about them. Ineligible; E30
  keeps only the exact conditional.
- **D17. The circuit integration**: `Delta chi = 2 pi (1+O(p^4))` and integrating `phi'` with
  `X, Y1, c, Q` frozen. A definite integral over `theta` (A06) with phase averaging. Ineligible.
- **D18. `Delta phi = 2 pi a0 p^5 v + O(p^6)`.** The integrated circuit increment. Definite
  integral, `pi` (A15), and the `O(p^6)` remainder. Ineligible; E40 keeps only the exact division.
- **D19. The arctan derivative** `phi' = (X Y1' - Y1 X')/|A|^2`. A calculus identity for
  `arg(X+iY1)`; read as the antecedent of E26, not derived.
- **D20. Cited mathematical sources**: notes 183, 100, 101, 104, 105, 95, all cited by reference.
  Nothing in the eligible rows rests on them; they are marked read only for the item named.
- **D21. Numerical evidence / float run.** The child uses no float run ("A float run is not used");
  none is admitted. A float run is a guess, not a proof.
- **D22. A06 (FTC2 / definite integrals).** The circuit integral of `phi'` is D17. Excluded by the
  round rule; no eligible row integrates.
- **D23. A15 (symbolic trigonometry / `pi`).** The frame derivation (D09) and the `2 pi` factor
  (D18) use trigonometry/`pi`. Excluded; no eligible row uses a trigonometric atom.
- **D24. Wave-integral composition / phase averaging.** The mean-over-`theta` passage to `D0 phi`
  is phase averaging. Excluded; the eligible circle means (E32 to E35) are finite polynomial moment
  sums, not phase integrals.
- **D25. The open lock `D0 phi = p^2 v + O(p^3)`** as a statement about the real return map. The
  open dynamical conclusion; taking it as a hypothesis would assume the conclusion. Only the
  conditional division E40 is eligible.
- **D26. The spin rate's absolute `O(p^5)` error** and the bounds `W` bounded, `|k.N| <= 1`. Size
  estimates. Ineligible; E14 keeps only the leading identity.
- **D27. The uniformity claim "for all `|A| < 1`"** as an all-`A` statement. A compact-range
  selection (J6). Ineligible; the circle means are exact for each fixed `X, Y1`, and that exactness
  is all E32 to E35 use.

## 6. What the eligible rows give, and what they do not

- They give the **arithmetic skeleton** of h22: the constants (H22-E01 to E05); the E1 and E3 scalar
  consequences (E06 to E08); the torque-to-spin-rate chain (E09 to E14); the frame components and
  the leading frame rate (E15 to E19); the `C, H` identities (E20 to E23); the rate of `A` and the
  angle rate (E24 to E31); and the circle means ending in the conditional lock division (E32 to
  E40). Together they turn the leading force and the exact circle means into
  `mean(phi') = a0 p^5 v` and `Delta phi/Delta = p^2 v`, given the frozen-circuit antecedents.
- They do **not** prove h22. The missing inputs are exactly the dropped joins J1 to J6 (D01 to D06),
  the vector and calculus derivations (D07 to D10, D15, D19), the size estimates (D11 to D14, D16,
  D26), and the circuit integration (D17, D18). No eligible row shows that `a^2 = 1+O(p^2)`, that
  `-(c/l)g.m' = O(p^6)`, that `c = sigma p + O(p^2)`, or that the real return map obeys the frozen
  increment.
- The two note-183 corrections are recorded honestly: the exact `dtheta/dchi = 1 - Omega` is E08
  (its derivation D09), and the `O(p^6)` in-plane statement is E30/E31 with the error estimates
  D16. The correction `-2 a0 p^5 v W x^2 (Y1, -X)` is a claim about a dropped error term (D16,
  D19) and is not an eligible obligation.
- **No strict closure.** `strict_closed` is not asserted. h22 remains conditional on J1 to J6, and
  the eligible rows are only the mechanical part, recorded so a reviewer can see exactly what is
  left.
