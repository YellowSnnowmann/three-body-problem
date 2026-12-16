# m1-extract-m1o-trip-net-signed-invariant: mechanical micro-ledger for child `m1o-trip-net-signed-invariant` under parent M1

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child
`m1o-trip-net-signed-invariant` of parent `M1` in [`LEAF_B.md`](../LEAF_B.md). It is read-only:
this file is new, no existing leaf, program or ledger is edited, and no proof program is written.
It extracts only elementary obligations that current totum could check as exact algebra,
order, substitution or quotient/remainder steps. Nothing here closes the leaf, `M1`, `M`, `B`,
`H` or `D`, and no row is a self-declared strict closure.

## The exact remaining claim of the child

[`m1o-trip-net-signed-invariant.md`](m1o-trip-net-signed-invariant.md), section 6 (read): the
statement as given is corrected. The exact claim that remains is:

> **Setting.** Circular coplanar inner orbit of radius `a`, mean motion `n`, inner phase
> `phi = n t + phi0`, outer path with direction `N` and angle `psi`, `g = phi - psi`, outer mass
> `c` (small). The quadrupole tide is `U = -(c a^2/(4 R^3))(1 + 3 cos 2g)`, the pair energy
> obeys `eps' = -u . grad U`, and to first order in `c`
> `Delta eps = -(3 c a^2 n/2) Im(e^{2 i phi0} Z)`, `Z = integral R^-3 e^{i(2 n t - 2 psi)} dt`.
>
> **Corrected Theorem 1.** With `K = 3 c a^2 n/2 > 0`, `Z = X + i Y`, `Delta eps = -K Im(e^{2 i
> phi0} Z)`. Then (a) `Delta eps` and `Delta sqrt a` have a positive constant times
> `-Im(e^{2 i phi0} Z)`; (b) `Delta eps` has zero mean over `phi0`; (c) it is identically zero,
> or takes both signs on every set of launches closed under `phi0 -> phi0 + pi/2`; (d) a definite
> sign is false unless the set fixes the phase; (e) for symmetric outer legs
> `Delta eps = -(3 c a^2 n/2) W sin(2 g_apo)` with `W` real; (f) `Delta j_z = Delta eps/n`, so
> `eps - n j_z` is constant at first order.
>
> **(A) as stated is false:** the osculating `sqrt a` does not telescope; its first value is
> `O(c a^2/S^3)`, not zero, when `W != 0`. Smaller left-open pieces: (i) `|E| <= C S^-3 rho`
> with explicit `C`; (ii) the normalized action is constant to all formal orders with
> `|J_K(T)-J_K(0)| <= C exp(-c T_out/T_in)`; (iii) eccentric and non-coplanar inner orbits;
> (iv) a possible second-order drift.

The ledger splits this into (A) the finite algebra of the tide, the energy rate and the spin;
(B) the finite algebra of the imaginary part and the sign structure of the linear form, in the
two cases `(X,Y) != (0,0)` and `(X,Y) = (0,0)`; (C) the finite algebra of the symmetric-leg
product `W(C + iS)`; (D) the exact boundary-term derivative identity; (E) the `sqrt a` sign
algebra. Every integral, analytic estimate, cited source, numerical run and unproved join is in
DROPPED.

## Read basis

- [`LEAF_B.md`](../LEAF_B.md): row `M1` (read) and the B-to-encounter paragraph.
- [`m1-extract-m1.md`](m1-extract-m1.md): the directly linked parent extraction; reused for the
  M1 notation (`R`, `r`, section `S`, margins) and the parent's DROPPED inventory, which records
  this child (D-M1-13) as ineligible in full at the M1 level.
- [`m1o-trip-net-signed-invariant.md`](m1o-trip-net-signed-invariant.md) and
  [`m1o-trip-net-signed-invariant.totum.py`](m1o-trip-net-signed-invariant.totum.py): read in full.
  The seven theorems and the two named sorries fix the mechanical core.
- [`m1o-trip-map-normal-form.md`](m1o-trip-map-normal-form.md): the directly linked sibling
  (its `T0_2` is join J5 of the target); read only to identify the `T0_2` blocker.

No note or outside paper was read. Sources the target itself marks unread are marked in DROPPED;
nothing here rests on a paper.

## Eligibility rule used

A piece is eligible only if it is one self-contained implication whose antecedents are explicit
scalar or geometric hypotheses and whose single step is finite algebra, order, substitution, or
quotient/remainder. It must not need `A06` (FTC2 / any integral term former), `A15` (the trig
circle at a symbolic angle), wave-integral composition, a cited mathematical source, an unproved
read-only join, external analysis, or numerical evidence. A desired conclusion is never used as a
hypothesis: a join's conclusion may appear only as an explicit antecedent of a one-step
implication, and the join itself is listed in DROPPED. No conclusion is weakened and no bound is
widened.

Conventions. `c, s` are `cos g, sin g`; `c2, s2` are `cos 2g, sin 2g`; `rho = 1/R`; `v = R'`;
`w = psi'`; `n` is the inner mean motion; `c` is the outer mass (the target's symbol). `cphi =
cos 2 phi0`, `sphi = sin 2 phi0`, `C = cos theta`, `S = sin theta` are abstract real symbols for
the real and imaginary parts of unit complex numbers. `DE` abbreviates `Delta eps`, `DE(d,e)` the
value of the linear form at a pair `(cphi, sphi) = (d, e)`. `K = 3 c a^2 n/2`. Every row is one
step; `show` means `unknown(...)` with `given(...): return show(...)`; `repeats` is induction.

## Eligible ledger

### Group A: the tide, the energy rate and the spin (finite algebra)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M1O-01 | `c = cos g`, exact rationals | `(3c^2 - 1)/2 = (1 + 3(2c^2 - 1))/4` | expand the right side `(1 + 6c^2 - 3)/4` and collect |
| M1O-02 | `c = cos g`, `s = sin g` as symbols | `-4 c s = -2(2 c s)` | collect like terms on both sides |
| M1O-03 | `U = -(c a^2/(4R^3))(1 + 3 c2)`, `dU = (3 c a^2/(2R^3)) s2`, `eps' = -n dU` | `eps' = -(3 c a^2 n/(2R^3)) s2` | substitute `dU`, then multiply by `-n` |
| M1O-04 | `q = a(c,s,0)`, `u = n a(-s,c,0)`, `F = (F1,F2,0)` | `u . F = n (q x F)_z` | expand both sides to `n a(-s F1 + c F2)` |
| M1O-05 | `eps_change = n spin_change`, `n > 0` | `spin_change = eps_change/n` | divide the equality by `n > 0` |
| M1O-06 | `eps_change = n spin_change` | `eps_change - n spin_change = 0` | subtract the right side from both sides |

### Group B: the imaginary part and the sign structure of `-K Im(e^{2 i phi0} Z)`

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M1O-07 | `Z = X + i Y` (`X,Y` real), `cphi`, `sphi` symbols | `Im((cphi + i sphi)(X + i Y)) = Y cphi + X sphi` | expand the product and take the imaginary part |
| M1O-08 | `L(d,e) = Y d + X e` | `L(Y,X) = X^2 + Y^2` | substitute `d = Y`, `e = X`; collect |
| M1O-09 | `L(d,e) = Y d + X e` | `L(-Y,-X) = -(X^2 + Y^2)` | substitute `d = -Y`, `e = -X`; collect |
| M1O-10 | `L(d,e) = Y d + X e`, `lam > 0` | `L(lam Y, lam X) = lam L(Y,X)` | factor `lam` out of the linear form |
| M1O-11 | `L(d,e) = Y d + X e` | `L(Y,X) + L(-Y,-X) = 0` | add the values `X^2+Y^2` and `-(X^2+Y^2)` |
| M1O-12 | `X != 0` | `X^2 + Y^2 > 0` | `X^2 > 0`, `Y^2 >= 0`, add |
| M1O-13 | `Y != 0` | `X^2 + Y^2 > 0` | `Y^2 > 0`, `X^2 >= 0`, add |
| M1O-14 | `X = 0`, `Y = 0` | `Y d + X e = 0` for all `d,e` | substitute `X = Y = 0` |
| M1O-15 | `DE(d,e) = -K L(d,e)`, `L(Y,X) = X^2 + Y^2` | `DE(Y,X) = -K(X^2 + Y^2)` | substitute `L(Y,X)` into `DE` |
| M1O-16 | `DE(d,e) = -K L(d,e)`, `L(-Y,-X) = -(X^2 + Y^2)` | `DE(-Y,-X) = K(X^2 + Y^2)` | substitute `L(-Y,-X)`; `-K * -(X^2+Y^2)` |
| M1O-17 | `K > 0`, `X^2 + Y^2 > 0` | `-K(X^2 + Y^2) < 0 < K(X^2 + Y^2)` | multiply the positive sum by `-K < 0` and by `K > 0` |
| M1O-18 | `DE(Y,X) = -K(X^2+Y^2)`, `DE(-Y,-X) = K(X^2+Y^2)` | `DE(Y,X) + DE(-Y,-X) = 0` | add the two equal and opposite values |

### Group C: the symmetric-leg product `W(C + iS)` (the `W sin(2 g_apo)` factor)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M1O-19 | `C`, `S`, `cphi`, `sphi` symbols, `W` symbol | `Im(W(C + iS)(cphi + i sphi)) = W(S cphi + C sphi)` | expand `(C+iS)(cphi+i sphi)`, take the imaginary part, multiply by `W` |
| M1O-20 | `DE = -K Im(e^{2 i phi0} Z)`, `Im(e^{2 i phi0} Z) = W u` | `DE = -(K W) u` | substitute the second equality into the first |
| M1O-21 | `DE = -(K W) u`, `W = 0` | `DE = 0` | a zero factor annihilates the product |
| M1O-22 | `K > 0`, `W > 0`, `u > 0`, `DE = -(K W) u` | `DE < 0` | `(KW)u > 0`, then negate |
| M1O-23 | `K > 0`, `W > 0`, `u < 0`, `DE = -(K W) u` | `DE > 0` | `(KW)u < 0`, then negate |
| M1O-24 | `K > 0`, `W != 0`, `u != 0`, `DE = -(K W) u` | `DE != 0` | `K != 0`; a product of nonzero factors is nonzero |

### Group D: the exact boundary-term derivative identity

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M1O-25 | `rho' = -rho^2 v`, `c2' = -2(n - w) s2` (declared rates) | `(rho^3 c2)' = -3 rho^4 v c2 - 2 rho^3 (n - w) s2` | product rule on `rho^3` and `c2`, then substitute the two rates |
| M1O-26 | `(rho^3 c2)' = -3 rho^4 v c2 - 2 rho^3 (n - w) s2` | `n rho^3 s2 = -(1/2)(rho^3 c2)' - (3/2) rho^4 v c2 + w rho^3 s2` | expand `-2rho^3(n-w)s2`, move terms, divide by `2` |
| M1O-27 | `K = 3 c a^2 n/2`, `c > 0`, `a > 0`, `n > 0` | `K > 0` | product of positives `3 c a^2 n/2` |

### Group E: the `sqrt a` sign

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M1O-28 | `a > 0`, `m > 0`, `m da = 2 a^2 de` | `m^2 da^2 = 4 a^4 de^2` | multiply the equality by itself, then substitute `(2a^2)^2` |
| M1O-29 | `a > 0`, `sa > 0`, `sa^2 = a`, `m > 0`, `m ds = a sa de`, `de != 0` | `ds de > 0` | `ds = (a sa/m) de`, so `ds de = (a sa/m) de^2 > 0`; `a sa/m > 0` |

## Coverage of every case of the child's claim

| Case of the claim | Eligible rows | Status of the case |
|---|---|---|
| Quadrupole `P2(cos g)` in double angle, and `U` | M1O-01, M1O-02 | eligible; the trig-derivative reading is DROPPED (D-M1O-14) |
| Energy rate `eps' = -n dU/dphi` from the tide | M1O-03 | eligible conditional on the declared derivative `dU` (D-M1O-14) and J1 (D-M1O-01) |
| `eps' = n j_z'`, `Delta j_z = Delta eps/n`, `eps - n j_z` constant | M1O-04, M1O-05, M1O-06 | eligible conditional on J1's conclusion taken as an antecedent (D-M1O-01) |
| The exact first-order integral formula for `Delta eps` | none | DROPPED in full (D-M1O-03); its algebraic consequences are M1O-07 to M1O-18 |
| `Delta eps = -K Im(e^{2 i phi0} Z)`, imaginary-part expansion | M1O-07 | eligible as an expansion with `Z = X + iY` |
| Zero mean over `phi0` | M1O-11, M1O-18 | eligible only as the two-value (antipodal) average; the continuous mean is DROPPED (D-M1O-08) |
| Both signs unless `Z = 0`; case `(X,Y) != (0,0)` | M1O-08, M1O-09, M1O-12, M1O-13, M1O-15, M1O-16, M1O-17 | eligible as opposite signs at the two abstract pairs; placing them on the phase circle is DROPPED (D-M1O-08) |
| Both signs unless `Z = 0`; case `(X,Y) = (0,0)` | M1O-14 | eligible: the form vanishes for all `(d,e)` |
| A definite sign is false unless the set fixes the phase | M1O-17 (existence of both signs) | eligible core; the "every closed set" quantifier is DROPPED (D-M1O-08) |
| `(B) holds` | M1O-15, M1O-16, M1O-17 | same eligible core as the both-signs case |
| Symmetric legs: `Delta eps` proportional to `W sin(2 g_apo)` | M1O-19, M1O-20 | eligible as the abstract product/substitution; parity of the integral and the angle identification are DROPPED (D-M1O-07) |
| Sign and vanishing of the symmetric-leg value | M1O-21, M1O-22, M1O-23, M1O-24 | eligible by product-of-signs arithmetic |
| `(A) as stated is false`: osculating `sqrt a` not zero when `W != 0` | M1O-24, M1O-27, M1O-28, M1O-29 | eligible for the nonzero/sign core; the `O(c a^2/S^3)` size is DROPPED (D-M1O-05) |
| `sqrt a` sign agrees with energy sign | M1O-28, M1O-29 | eligible conditional on the differential reading D-M1O-14 |
| Boundary-term exact identity behind the `O(S^-3)` term | M1O-25, M1O-26 | eligible as the exact derivative identity |
| (i) `|E| <= C S^-3 rho` with explicit `C` | none | DROPPED in full (D-M1O-04) |
| (ii) normalized action; exponential bound | none | DROPPED in full (D-M1O-06) |
| (iii) eccentric and non-coplanar inner orbits | none | DROPPED in full (D-M1O-09) |
| (iv) second-order drift | none | DROPPED in full (D-M1O-10) |
| Float evidence (section 5 table) | none | DROPPED in full (D-M1O-11) |
| Sources, `T0_2` link and joins J1 to J5 | none | DROPPED in full (D-M1O-01, -02, -12) |

No case of the child's claim is omitted: each case has either an eligible mechanical part or a
DROPPED entry, and most have both.

## DROPPED (ineligible), with the exact reason

- **D-M1O-01. Join J1 (the quadrupole tide and `eps' = -u . grad U`).** That the tide is
  `-c a^2 P2(cos g)/R^3` per unit reduced mass and that the pair energy rate is `-u . grad U` is
  a textbook join the target marks unread. It appears only as the antecedent `U` and `eps' = -n
  dU/dphi` of M1O-03 and as J1's conclusion in M1O-05/M1O-06. Ineligible: unproved read-only join.
- **D-M1O-02. Join J2 (first order in `c`).** That the inner path is the unperturbed circle and
  the outer path the unperturbed Kepler leg, with an unbounded `O(c^2)` remainder, is a read-only
  approximation join. Ineligible: unproved read-only join.
- **D-M1O-03. The exact first-order integral formula.** `Delta eps = -(3 c a^2 n/2)
  Im(e^{2 i phi0} Z)`, `Z = integral_0^T R^-3 e^{i(2 n t - 2 psi)} dt`, and `Delta sqrt a` from
  it. Needs a definite integral (FTC, `A06`), the complex wave-integral atom, and J2. Only its
  algebraic consequences, with the formula taken as an explicit antecedent, are eligible
  (M1O-07 to M1O-18, M1O-20).
- **D-M1O-04. Join J3 and `boundary_term_dominates`.** `W = 2 S^-3 sin(theta_f)/theta_f' + E`
  and `|E| <= C S^-3 rho` with explicit `C` (piece (i)). A second integration by parts, a named
  `sorry`, constants not written out. Ineligible: external analysis, `A06`, a named `sorry`.
- **D-M1O-05. The size claim `O(c a^2/S^3)` and the sign/size of `W`.** The boundary-term size,
  `theta_f = nT - 2(psi_f - psi_m)`, the sign changes of `sin(theta_f)` as `T` varies, `W = 0`
  near `theta_f = k pi`, and the "codimension one analytic exceptional set". Ineligible: external
  analysis on an integral. Only M1O-24 (nonzero) and M1O-27 (positive `K`) are eligible.
- **D-M1O-06. Join J4, piece (ii), and `normalised_action_net_change_is_exponentially_small`.**
  Adiabatic invariance, normal-form action, and `|J_K(T) - J_K(0)| <= C exp(-c T_out/T_in)`.
  Neishtadt 1981/84 recalled and NOT read; endpoints at finite `S` are uncovered; a named
  `sorry`. Ineligible: cited source, external analysis, named `sorry`.
- **D-M1O-07. The time-reversal factorization of `Z`.** `Z = e^{i(nT - 2 psi_m)} W` with `W`
  real by even/odd cancellation of the integrand, and `2 g_apo = 2 phi0 + nT - 2 psi_m` via the
  angle-addition formula. Integral parity is external analysis; the angle addition is `A15`. Only
  the abstract product expansion M1O-19 and the substitution M1O-20 are eligible.
- **D-M1O-08. The continuous mean over `phi0`, and closure under `phi0 -> phi0 + pi/2`.**
  Averaging over the phase needs an integral (`A06`), and sending `(cphi, sphi)` to the antipodal
  pair uses `cos(2 phi0 + pi) = -cos 2 phi0`, `sin(2 phi0 + pi) = -sin 2 phi0` (`A15`), and the
  unit-circle parametrization of the phase. Only the two-point opposite values M1O-15/M1O-16 and
  their pair-average M1O-18 are eligible. The "on every closed set" quantifier is not proved.
- **D-M1O-09. Piece (iii): eccentric and non-coplanar inner orbits.** The Fourier sum over
  harmonics `k`, the replacement of the single frequency `2n` by `k n`, and the persistence of
  `Im(e^{i k phi0} Z_k)`. Open; needs `A06`, `A15` and external analysis.
- **D-M1O-10. Piece (iv): the second-order drift.** Whether a phase-independent second-order
  drift exists, from the boundary and the backreaction on the outer motion, and the conservation
  of `a` in the secular quadrupole system. Open new mathematics; external analysis.
- **D-M1O-11. The float evidence of section 5.** The `Rmax`/`W`/leading-term table by adaptive
  quadrature. The target itself marks it as evidence for section 4 and nothing more, using the
  first-order formula. Ineligible: numerical evidence.
- **D-M1O-12. Sources, J5, and the model restriction.** Notes 105/108/109, Neishtadt,
  Landau-Lifshitz (marked recalled, NOT read; note 109 and note 18 not read), and J5 ("Leaf 1
  trip map `T0_2`" not opened; the model is note 105 sec 1 restricted to circular coplanar
  inner motion). Ineligible: cited sources and an unproved read-only join.
- **D-M1O-13. `A06`, `A15` and wave-integral composition in general.** FTC2 and any integral term
  former, symbolic trigonometry at a symbolic angle, and any wave-integral atom. Explicitly
  excluded by the round rule; no eligible row uses one. The target's `.totum.py` checks the
  polynomial identities of M1O-01, -02, -04, -25, -28 only; the derivative, integral and trig
  readings stay dropped.
- **D-M1O-14. The calculus readings behind the differentials.** `eps = -m/(2a)`, the chain-rule
  step `d sqrt a = a^{3/2} d eps / m`, and `d/dphi cos 2g = -2 sin 2g`. These are unproved
  readings (the trig derivative is `A15`-adjacent; the differential chain rule is calculus). They
  appear only as the explicit antecedents `m da = 2a^2 de`, `m ds = a sa de`, `dU`, `c2' = -2(n-w)
  s2` of M1O-03, M1O-25, M1O-28, M1O-29; their derivations are not claimed.

## Boundary

This ledger is a mechanical decomposition, not a proof of the leaf or of `M1`. It proves no
dynamical fact: no invariant, no telescoping, no normalization, no adiabatic estimate, no sign of
`W`, no size of the boundary term. It decides no launch set and closes no node. Every eligible row
is one exact implication, conditional on the dropped joins, calculus readings and child
conclusions named above. No strict closure is claimed. `--sorries` on `general_theorem.totum.py` is
unchanged: the sole parent `sorry` remains `what_is_left_is_open`.
