# H4 K1: the quadrupole's leading v-displacement is p^4, not p^6, on the arc

Lemma `h4-k1-data-quadrupole-v-coeff`. Kind: computation. Program:
[h4-k1-data-quadrupole-v-coeff.chem.py](h4-k1-data-quadrupole-v-coeff.chem.py).
It serves S4a of [r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md) and is
the "Strategy C" continuation of [h4-k1-data-cart-s4a](h4-k1-data-cart-s4a.md) and
[h4-k1-data-angle-s4a](h4-k1-data-angle-s4a.md).

**Status: proved-conditional, parked.** The mathematical chain is complete: the quadrupole is
**derived** from the Newtonian interaction, the leading term uses only the first-step definition
`G_6 = chi(Z_6)` and one standard smooth-flow fact (so the H21 Cauchy/Lie estimates are not used),
the explicit arc point and its one-parameter family are **on the arc** with the spin identity
`|L| = rho sqrt(K)/p` imposed exactly, reality is checked at the real point, and the refutation is
carried to its consequences. What is left is the identification join **J-CONTRACT** and the textbook
**SMOOTH-FLOW** fact, and the absence of a second-agent check of the whole chain. Neither join can be
discharged by a program, so the leaf stays conditional and is **parked**; it is not strictly closed.

**What the second repair round changes.** Two parts of the previous text were loosened and are now
exact. (i) The arc box of the interface uses `a`, `b`, `c` for the **inner** semimajor axis, the
**inner** eccentricity vector and `c = k.m`; the earlier text reused `a`, `b` for the **outer**
velocity components of `V'`, so its line `|b| = 0 <= 3/10` read as a contradiction of its own
`b = 1`. The outer components are renamed `v_r` (radial) and `v_t` (tangential) throughout sections
5 and 6, and the program now checks the full inner box for the family, not only the point. (ii)
`J-CONTRACT` is made precise: it is a **definitional** naming agreement, not a lemma. H21 section 1
*defines* the normal-form map `Phi` as the composite of the time-one maps and the contract's clause
(A) names its chart change as that near-identity map; note 183 line 90 *defines*
`v = (C - sigma p)/p^2`, and h41 section 2 refers to note 183 for `v`. The program now checks that
the note-183 `C` and the h41 `C` are the same formula. `SMOOTH-FLOW` is standard ODE dependence.

**What the previous pass repaired, against the independent verdict.** The previous explicit point
was **off the arc**. It set the outer tangential speed squared to `2(K - d/rho)`, so `Lambda = speed ~
sqrt(2K)`. But the spin identity `|L| = rho sqrt(K)/p` forces `Lambda^2 = K - p^2/rho^2`, i.e.
`Lambda ~ sqrt(K)`, and the old point then realises `p = rho sqrt(K)/|L| ~ rho sqrt(K)`, **above**
the arc threshold `p <= 2 rho sqrt(K)/5`. Sections 4 and 5 replace it by a genuine arc point and a
family that keeps `d` fixed while `Lambda -> sqrt(K)` from below, so that `p -> 0`. The two lesser
wording errors the verdict found are also corrected: the honest remainder is `O(p^6)` and cart-s4a's
`O(p^5)` is *looser* (not sharper) than the truth; and the `p^{9-3}` typo in the old section 3.2 is
the weight-8 count `8 + 1 - 3 = 6` used everywhere here.

The result. Assume the H21 scheme to first order: the first generator is `G_6 = chi(Z_6)` with
`Z_6 = -(Psi - <Psi>)`, so `G_6 = -p^6 U + O(p^8)` with `U = chi(psi~)` the zero-mean inner-Kepler
primitive of the oscillatory quadrupole. Its time-one map `Phi_6` moves the contract action `v` by

    Delta v = {v, G_6} + O(p^10) = -(C_H/rho) {Lambda, U}_out p^4 + O(p^6),   C_H = dC/dH <= -rho/2. (0)

On the explicit arc family of section 5, `C_H = -rho` exactly, so

    Delta v = -(3 gamma/8) sin(2 beta) sin(2 s) p^4 + O(p^6),                                        (1)

with `beta` the outer direction angle and `s` the inner longitude. The coefficient is nonzero
whenever `sin(2 beta) sin(2 s) != 0`, and

    |c_v| >= (3 gamma/16) |sin(2 beta) sin(2 s)|;   c_v = -216 gamma/625 at sin 2 beta = sin 2 s = 24/25. (2)

Hence `|Delta v| >= c_0 p^4` with `c_0 = 216 gamma/625 > 0` at that point, and the claimed
`C p^6 d^-9` bound fails once `p^2 < (c_0/C) d^9`. Since the family carries arbitrarily small `p`
at **fixed** `d` (section 5), no constant `C` makes the `p^6` bound hold: it is **false**, and the
true order is `p^4`. The coefficient is real-analytic on the arc and nonzero at one arc point, so it
is nonzero on a dense open subset: a **generic** point has a `p^4`, not `p^6`, displacement in `v`.

## 0. Sources, and status of reading

* [h4-k1-data-cart-s4a](h4-k1-data-cart-s4a.md), sections 1 to 3 and 6, **read in full.** Used for the
  contract chart (1 to 2), the explicit circular family and its oscillation (3), the corrected
  transfer and `b0 = 36` ledger. Correction carried here: its remainder `O(p^5)` is **looser** than
  the honest `O(p^6)`; the refutation does not use the sharper form.
* [h4-k1-data-angle-s4a](h4-k1-data-angle-s4a.md), sections 1 to 6 and 8, **read in full.** Used for
  the exact reduced action `v = (C-sigma p)/p^2`, its derivative, the `a-5` row order, and the open
  `S4a-RESCUE` whose first branch section 6 settles in the negative.
* [h21-equivariant-normal-form](h21-equivariant-normal-form.md), sections 1 to 4, **read.** Used for
  `Z_6 = -(Psi - <Psi>)`, `G_6 = chi(Z_6)`, the weights, `{rho B, G_6}` weight `s+3`, and the
  displacement count (inner `O(p^s)`, scaled outer `O(p^{s+1})`). Its analytic estimates (J4 to J6)
  are its own `sorry` and are **not used** for the leading term.
* [r2-g1-h22-r1-displacement-vs-statement](r2-g1-h22-r1-displacement-vs-statement.md), sections 2,
  4, 7 and 8, **read in full.** Used for `f0 = (9/4) nu^2 T^-1 + ((3 nz^2-1)/2) T +
  (1/4) conj(nu)^2 T^3` and the inner displacement `b o Phi - b = p^6 gamma (P/R)^3 f0 + O(p^8)`.
* [r2-g1-h21-data-exact-weights](r2-g1-h21-data-exact-weights.md), sections 1 to 3, **read.** Used
  only for the shape of `Psi`; the quadrupole is re-derived in section 1 from note 95.
* [h4-k1-data-angle-arc-interface](h4-k1-data-angle-arc-interface.md), sections 0 and 2, **read**,
  for the real box `a in [7/10,13/10]`, `|b| <= 3/10`, `|c| <= 3/4`, `|Y'| >= 1/16`, `tau in
  [d/4,8d]`, the family relation `|L| = rho sqrt(k0)/p`, and the `Lambda` band
  `sqrt(K)/2 <= Lambda <= 2 sqrt(K)`.
* [r2-g2-normal-form-domain-contains-arc](r2-g2-normal-form-domain-contains-arc.md), sections 1 to 3,
  **read.** Used for the real set `K` (section 2 there), the family `|L| = rho sqrt(k0)/p` with
  `L = s + rho h`, and the mass condition `24 d <= rho K`.
* [h41-section-chart-uniform](h41-section-chart-uniform.md), sections 1 and 6, **read**, and
  [r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md), sections 0, 1, 4, 8,
  **read**, for the S4a statement, REM_C8, KAPPA_o1 and the `b0 = beta0 + 27 beta1 + 27` ledger.
* [r3-k1-data-s4a-chart-transfer](r3-k1-data-s4a-chart-transfer.md) and
  [h4-k1-data-beta0-ledger-reconcile](h4-k1-data-beta0-ledger-reconcile.md), **read**, for the
  `d`-ledger `beta0 = 9`, `beta1 = 0`, `b0 = 36`.

Note 95 lines 33 to 50 (the interaction `Psi = lambda[alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R]`
and the definitions `s = q x u`, `h = Y x V`, `L = s + rho h`, `p = rho sqrt(K)/|L|`) **read
directly**; the quadrupole is expanded from it in section 1. Note 183 lines 85 to 96 (the chart `C`,
`v`) **read through the leaves above**; the formulas used are re-derived in section 2. No outside
paper is used. Cauchy on a polydisc, holomorphic/real ODE dependence, Taylor with integral
remainder, and the identity theorem are textbook facts, **not looked up**. No float run is used;
every number in the program is rational.

## 1. The quadrupole, derived from the Newtonian interaction

Note 95 gives the interaction (its line 48 to 49, read)
`Psi = lambda [ alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R ]`, with `alpha + beta = 1`,
`nu = alpha beta`, `lambda nu = gamma`, `R = |Y|`, `N = Y/R`. The three-body `Psi` is not taken as
an opaque input: the quadrupole is its second-order Legendre part, computed here.

For one charge at separation `Y + c q`, put `c` as the small parameter. The norm squared is the
rational quantity `Q(c) = |Y + c q|^2 = R^2 + 2 c (Y.q) + c^2 (q.q)`, and `f(c) = 1/|Y + c q|`
satisfies `Q(c) f(c)^2 = 1`. Comparing Taylor coefficients of both sides ("`a_k`" of `f`),

    a_0 = 1/R,   a_1 = -(Y.q)/R^3,   a_2 = (3 (Y.q)^2/R^2 - q.q)/(2 R^3).                          (4)

The recursion is exact rational algebra: it never takes a square root. The program checks
`Q f^2 = 1` through `c^2` and the closed form (4) at four rational points with rational `|Y|`.
Writing `N.q = (Y.q)/R`, this is `a_2 = (3(N.q)^2 - q.q)/(2 R^3)`, the familiar quadrupole.

Now combine the two charges with weights `alpha` (separation `c = beta`) and `beta` (separation
`c = -alpha`). The zeroth order is `(alpha+beta)/R - 1/R = 0`. The first order is
`alpha beta a_1 + beta (-alpha) a_1 = 0`: **the dipole cancels**. The second order is
`alpha beta^2 a_2 + beta alpha^2 a_2 = alpha beta (alpha + beta) a_2 = nu a_2`, which with
`lambda nu = gamma` gives

    Psi = p^6 psi_6 + O(p^8),     psi_6 = gamma (3 (N.q)^2 - q.q)/(2 |Y'|^3),                       (5)

since `R = |Y'|/p^2`, hence `R^{-3} = p^6 |Y'|^{-3}`, and there is no odd weight (the next term is
the octupole, weight 8). The program checks the three orders exactly at three rational `alpha`. So
`psi_6` is derived, not read.

## 2. The first generator, and what the time-one map does

By the H21 scheme (section 3 there, read), the first generator is `G_6 = chi(Z_6)` with
`Z_6 = -(Psi - <Psi>)` and `{H0, G_6} = -Z_6`; `chi` is the zero-mean primitive along the inner
Kepler flow. From (5), `Z_6 = -p^6 psi~ + O(p^8)` with `psi~ = psi_6 - <psi_6>`, and `chi` kills the
mean, so

    G_6 = -p^6 U + O(p^8),      U = chi(psi~).                                                      (6)

Write `g_6` for `G_6` and `Phi_6 = g_6^1`, the time-one map. On a tube where the field is bounded,
Taylor with integral remainder gives, for any coordinate `x`,

    x o Phi_6 - x = {x, G_6} + (1/2){{x, G_6}, G_6} + ... .                                          (7)

Here `{x, G_6}` is the field component, and the second-order term is at least `p^{10}`: since
`|G_6| = O(p^6)` and `{v, G_6} = O(p^4)`, bracketing it once more with `G_6` gives `O(p^{10})`
(program, section 5). The scaled bracket splits as `{F, G}_p = {F, G}_in + (p/rho){F, G}_out`
(h21 section 2, read; re-derived in section 3.1 below).

The chart is the one of cart-s4a section 1 and h41 section 1: `Lambda = |Y' x V'| = pH`,
`H = |h|`, and

    C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H),       v = (C - sigma p)/p^2.                             (8)

This is note 183 line 90 verbatim; h41 section 2 writes the same `C` as `(|L|^2-1)/(2 rho H) - rho H/2`,
which is algebraically identical, and the program checks the equality. `v` is note 183's fourth
chart coordinate, referred to by h41 section 2 as such. What is *not* program-checkable is only the
naming of the contract's normal-form chart with the h21 composite (see J-CONTRACT).

## 3. The v-displacement

### 3.1 The derivative dv/dLambda and the outer bracket

Differentiating (8) at fixed `|L|`,

    dv/dLambda = C_H/p^3,    C_H = dC/dH = -(|L|^2-1)/(2 rho H^2) - rho/2 <= -rho/2,               (9)

for `|L| >= 1`. With `H = Lambda/p` and `|L|^2 = rho^2 K/p^2` this is also
`C_H = -rho(K+Lambda^2)/(2 Lambda^2) + p^2/(2 rho Lambda^2)`. The program checks (9) at exact
rational points, from the definition and from the Laurent form.

Because `U` depends on the outer variables only through `Y'` (and on the inner phase), and `Lambda`
depends only on the outer variables,

    Delta Lambda = {Lambda, G_6} = -p^6 {Lambda, U} + O(p^8) = -(p^7/rho) {Lambda, U}_out + O(p^9). (10)

The outer bracket is `{Lambda, U}_out = -(dLambda/dV').(dU/dY')`, and

    dLambda/dV' = (|Y'|^2 V' - (Y'.V') Y')/Lambda = m x Y',                                       (11)

where `m = (Y' x V')/Lambda`. The radial part of `V'` drops in (11) (the numerator is the component
of `|Y'|^2 V'` orthogonal to `Y'`), so (11) holds with a **nonzero radial velocity** too. If
`Y' = N(beta)`, `V' = a N + b tHat` with `tHat = (sin beta, 0, -cos beta)`, `|Y'| = 1`, then
`m x Y' = tHat = -e_beta`; writing `dU/dY' = (dU/dbeta) e_beta + (radial part along N)`, one has
`e_beta.(dU/dY') = dU/dbeta` and `N.(m x Y') = 0`, so the radial part drops:

    {Lambda, U}_out = -(m x Y').(dU/dY') = dU/dbeta.                                              (12)

The program checks (12) at three rational points, two of them with a nonzero radial velocity, by
differentiating the explicit `U` and forming the bracket from the vector formula (so both the
Jacobian `dLambda/dV'` and the "radial part drops" step are checked, not asserted).

### 3.2 The oscillatory quadrupole, its primitive, and the coefficient

At `b = 0` the inner orbit is a circle of radius one. Write `q(s) = e1 cos s + e2 sin s`,
`T = e^{i s}`, and let `nu` be the in-plane complex part of `N = Y'/|Y'|`. Then
`N.q = Re(conj(nu) T)`, so `(N.q)^2 = (1/4)(conj(nu)^2 T^2 + 2 |nu|^2 + nu^2 T^-2)`, with mean
`|nu|^2/2`. With `q.q = 1` and (5),

    psi~ = (3 gamma/(8 |Y'|^3)) (conj(nu)^2 T^2 + nu^2 T^-2).                                        (13)

The primitive acts by `chi[T^k] = T^k/(i k)`, `k != 0`, and drops the mean, so

    U = -(3 gamma/(8 |Y'|^3)) Im(nu^2 T^-2)
      = (3 gamma/(8 |Y'|^3)) (Re(nu^2) sin(2 s) - Im(nu^2) cos(2 s)).                               (14)

On the family of section 5, `nu = cos beta` is real and `|Y'| = 1`, giving
`psi~ = 3 gamma cos^2(beta) cos(2s)/4` and `U = 3 gamma cos^2(beta) sin(2s)/8`. The program checks
(13) to (14) as exact identities in `(nu, conj(nu), T)` for several exact `nu`, and checks
`dU/ds = psi~` and zero mean. From `U = 3 gamma cos^2(beta) sin(2 s)/8`,

    dU/dbeta = -3 gamma sin(2 beta) sin(2 s)/8.                                                     (15)

Combining (7), (9), (10), (12), (15), and using `{v, G_6} = (dv/dLambda) Delta Lambda` to leading
order,

    Delta v = (C_H/p^3) (-(p^7/rho) dU/dbeta) + O(p^6)
            = -(C_H/rho) dU/dbeta p^4 + O(p^6)
            = (3 gamma C_H/(8 rho)) sin(2 beta) sin(2 s) p^4 + O(p^6).                              (16)

This is (1). The remainder is `O(p^6)`: it is the sum of the weight-8 part of `G_6` (giving
`8 + 1 - 3 = p^6`), the `p^{-1}` tail of `dv/dLambda` times (10) (giving `p^6`), and the
second-order Lie term (giving `p^{10}`). cart-s4a's `O(p^5)` is true but **looser** than this; the
refutation uses only the sharp `p^4` leading term. The sign of the whole displacement is fixed by
the convention for `Phi_6` (h22 R1, J2); the magnitude and the non-vanishing are convention-free.

### 3.3 Why no other channel enters at this order

`v = (C - sigma p)/p^2` depends on the phase only through `|L|` and `H = |h| = |Y x V|`: by (8),
`C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)`. Here `|L| = rho sqrt(K)/p` is the conserved angular
momentum, fixed along the motion and, by h21 section 3, preserved **exactly** by every generator
(`{G_s, L} = 0`, so `L o Phi = L`). Hence `v` is a function of the outer variables alone and
`{v, G_6}_in = 0`; the displacement of `v` runs only through `H = Lambda/p`, i.e. through (10):
`Delta v = (dv/dLambda) Delta Lambda`. The inner coordinates move by `O(p^6)` as **separate rows**
of the chart change (`u_1, u_2`), but they do not enter the `v` row.

The later generators are strictly smaller. By h21 section 3, the second generator is
`G_7 = chi(Z_7)` with `Z_7 = {rho B, G_6} + (rest - A rest)`; its leading term `{rho B, G_6}` is
`X_{rho B} G_6 = O(p^3) O(p^6) = O(p^9)`. Its `v` row is
`(dv/dLambda){Lambda, G_7} = O(p^{-3}) O(p^{10}) = O(p^7)`, below `p^4`; the third generator, of
size `O(p^12)`, gives `O(p^{10})`, and so on. Composing the `Phi_{G_6}` factor after maps that move
`Lambda` by `O(p^{10})` adds only `O(p^7)`. Hence the leading `v` row of the composite
`Phi~_n = Phi_{G_6} o Phi_{G_7} o ...` is the `p^4` of (16): there is no cancellation of the
leading term, and the composite has the same order as its first factor. The program checks these
exponents (it cannot check the hand bounds themselves).

## 4. The arc point: the spin identity forces Lambda ~ sqrt(K)

This is the step the independent verdict found missing. Let `s = q x u`, `h = Y x V` be the inner
and outer angular momenta, `L = s + rho h` the conserved total spin, and `m = h/|h|`. In the scaled
variables `Y' = p^2 Y`, `V' = V/p`, one has `h = (Y' x V')/p`, so `|h| = Lambda/p = H` and
`rho h = rho Lambda m/p`. With `k = s/|s|` and `c = k.m`, `s.h = |s||h|c`, so

    |L|^2 = |s|^2 + rho^2 Lambda^2/p^2 + 2 rho c |s| Lambda/p.                                     (17)

The family fixes `|L| = rho sqrt(K)/p`. Multiplying (17) through by `p^2`,

    rho^2 Λ^2 + 2 rho c |s| Λ p + |s|^2 p^2 = rho^2 K.                                             (18)

As `p -> 0` with `|s|`, `c` bounded, (18) gives `Λ -> sqrt(K)`; solving the quadratic in `Λ`,

    Λ = -c |s| p/rho + sqrt(K - |s|^2 p^2 (1-c^2)/rho^2) = |sqrt(K) n - p s/rho|,                 (19)

where `n = L/|L|`. The last form is exact: with `|L| = rho sqrt(K)/p`, one has
`sqrt(K) n = p(s + rho h)/rho = p s/rho + p h`, and `|h| = Λ/p`, so `|sqrt(K) n - p s/rho| = p|h| =
Λ`. It is the arc-interface identity. So **every arc point has `Λ = sqrt(K) + O(p)`**, i.e.
`Λ^2 = K - O(p^2)`; the old explicit point, with
`Λ^2 = 2(K - d/rho) ~ 2K`, cannot satisfy `|L| = rho sqrt(K)/p` for small `p` at all (solving (18)
there gives `p^2 = rho^2(K - Λ^2) < 0`). With `c = 0` and `|s| = 1`, (18) is the exact identity

    Λ^2 = K - p^2/rho^2,       p = rho sqrt(K - Λ^2).                                             (20)

## 5. The explicit arc point and the family

### 5.1 The point

Take `rho = 3`, `K = 90001/90000`, `d = 1/30000`, `p = 1/100`, and

    Y' = (3/5, 0, 4/5),   V' = (7/5, 0, 1/5)   [so V' = v_r Y' + v_t tHat, v_r = v_t = 1],
    q(s) = (3/5, 4/5, 0),  u(s) = (-4/5, 3/5, 0)   [unit circular inner orbit, cos s = 3/5],

with `tHat = (4/5, 0, -3/5)`, `Y'.tHat = 0`. Then `|Y'| = 1`, `Y'.V' = 1` (radial velocity one, so
**not** tangential), `Y' x V' = (0,1,0)`, so `Λ = 1`, `m = e_2`; and `s = q x u = e_3`, so
`c = k.m = e_3.e_2 = 0`, `|s| = 1`. The energy is
`tau = rho(K/|Y'| - |V'|^2/2) = 3(K - 1) = 3/90000 = 1/30000 = d`. The spin identity (20) holds
exactly: `Λ^2 = 1 = K - p^2/rho^2 = 90001/90000 - (1/10^4)/9`. Equivalently
`|L|^2 = |s|^2 + rho^2 Λ^2/p^2 = 1 + 9·10^4 = 90001 = rho^2 K/p^2`. The masses are realisable:
`nu = alpha beta = (K-1)/(rho K) = 1/(3·90001) ≈ 3.7·10^{-6} <= 1/4`.

The **inner** box of the interface (its `a`, `b`, `c`) holds for the unit circular orbit:
`a_in = 1` (from `1/a_in = 2/r - |u|^2 = 1`), `b_in = u x s - q/r = 0`, `c = k.m = 0`, so
`a_in = 1 in [7/10,13/10]`, `|b_in| = 0 <= 3/10`, `|c| = 0 <= 3/4`. The **outer** conditions hold
too: `|Y'| = 1 >= 1/16`, `tau = d`, `Λ = 1 in [sqrt(K)/2, 2 sqrt(K)]`, `24 d = 1/1250 <= rho K =
3.000033`, `p^2 = 10^{-4} <= 4 rho^2 K/25 = 1.44`, and `C_H = -rho`. The outer radial velocity
`v_r` is not constrained by the box. The program checks every one of these exactly, including the
realness of `V'`, the spin identity, the inner box, and `C_H = -rho`.

### 5.2 The family, and `p -> 0` at fixed `d`

Keep `rho = 3`, `K = 90001/90000`, `Y' = (3/5,0,4/5)`, `d = 1/30000`, and the same inner orbit, and
let `V' = v_r Y' + v_t tHat`, `tHat = (4/5, 0, -3/5)`. For a rational parameter `m` put

    (v_r, v_t) = ( 1 - 2(1+m)/(1+m^2),  1 - 2 m(1+m)/(1+m^2) ).                                     (21)

Then `v_r^2 + v_t^2 = 2` **identically** (clear denominators: `(1+m^2)^2(v_r^2+v_t^2-2) = 0`; the
program verifies the equivalent polynomial identity
`(m^2-2m-1)^2 + (1-2m-m^2)^2 = 2(1+m^2)^2`). Hence `Y' x V' = v_t e_2`, so `Λ = |v_t|`,
`|V'|^2 = v_r^2 + v_t^2 = 2`, and

    tau = rho (K/|Y'| - |V'|^2/2) = rho (K - 1) = 1/30000 = d          for EVERY m.                (22)

So every member has `d` fixed. The inner orbit is unchanged, so the inner box `a_in = 1`,
`b_in = 0`, `c = 0` holds for every member; and `v_r` is free in the outer box, so **every** member
is on the arc. The member `m = -1` is `v_r = v_t = 1`, the point of section 5.1. As `m` decreases
from `0` to `m* = -2.78·10^{-6}`, `v_t(m) = 1 - 2m(1+m)/(1+m^2)` is continuous and strictly
increasing (its derivative `-2(1+2m-m^2)/(1+m^2)^2` is negative in `m` there, so `v_t` rises as `m`
falls), from `v_t(0) = 1` to `v_t(m*) = sqrt(K) = 1.00000556...`. On `m in (m*, 0)` one has
`1 < v_t < sqrt(K)`, so `Λ = v_t` is in the band and `p = rho sqrt(K - v_t^2) in (0, 1/100)`. Since
rational `m` are dense in `(m*, 0)`, the family carries arc points with `p` over a dense
subset of `(0, 1/100)`, in particular with `p -> 0`, all at the **same** `d`. The program verifies
`(v_r,v_t)` on the circle for several rational `m`, `tau = d` and `Λ = |v_t|` in band for each, and
`1 < v_t < sqrt(K)` (checked as `v_t^2 < K`) for the members near `m = 0`.

This is what makes the refutation uniform: the arc is not a knife-edge in `p`, and `d` does not
shrink with `p`.

## 6. The refutation, and the true order

On the family `C_H = -rho` **exactly**: from (9), `|L|^2 = rho^2 K/p^2` and `H^2 = Λ^2/p^2` with
(20) give `(|L|^2-1)/(2 rho H^2) = (rho^2 K - p^2)/(2 rho Λ^2) = rho/2`, so `C_H = -rho/2 - rho/2 =
-rho`. Hence `|c_v| = (|C_H|/rho)|{Λ,U}_out| = |{Λ,U}_out| = (3 gamma/8)|sin 2 beta sin 2 s|`, and
with `cos beta = cos s = 3/5` (so `sin 2 beta = sin 2 s = 24/25`)

    |Delta v| >= c_0 p^4,      c_0 = 3 gamma/8 · (24/25)^2 = 216 gamma/625 > 0,                     (23)

for `p` small (the `O(p^6)` remainder is `o(p^4)`). The claimed estimate
`||Phi~_n - id||_{C^9} <= C p^6 d^-9` implies, in particular, the sup bound `|Delta v| <= C p^6
d^-9`. But

    c_0 p^4 > C p^6 d^-9      whenever      p^2 < (c_0/C) d^9,                                     (24)

and the family carries `p -> 0` at fixed `d` (section 5.2). So for every constant `C` there are arc
points where the `p^6` bound fails: it is **false**. The program checks (24) with exact rationals
(`p = d^5`, `C = 1`) and checks that the ratio `c_0 p^4/(C p^6 d^-9) = (c_0/C) d^9 p^{-2}` increases
without bound as `p` shrinks.

This is not a failure of a coarse estimate. The quadrupole `psi_6` fixes `U` by (14), and
`{Lambda, U}_out` is the displayed nonzero function (15)/(12); no chart, clock, or Cauchy step can
remove a leading term of a fixed sign at a real point. The corrected order is `p^4`: the lower bound
(23) holds here, and cart-s4a section 5 supplies the conditional upper bound `C p^4 d^-9`
(`Lambda` of order `p^7` times `dv/dL = C_H/p^3`, `C_H` bounded). So, given that upper bound, the
`v` row of `Phi~_n - id` is `Theta(p^4)`, not `p^6`; the lower bound alone, which is unconditional
here, is what refutes the contract.

The first branch of the S4a-RESCUE obligation of angle-s4a asked to "prove two extra powers of `p`
in every reduced `v` derivative through order nine, and prove the corresponding `p^6` near-identity
`v` estimate". Section 6 shows that branch is **false**: the first `v`-displacement is `p^4`, not
`p^6`. So the rescue cannot be of that form. The only remaining branch of that obligation is the
other one it names, "identify a different reduced action chart and prove that the entire downstream
contract still applies to it"; this leaf does not decide whether such a chart exists.

## 7. Relation to h22 R1's f0

Let `b = q u^2 - u (q.u) - q/r` be the inner eccentricity vector, conserved by the Kepler `H0`. The
primitive `chi` commutes with `{b, .}`: for any `F`, `{b, F o g_t} = {b,F} o g_t`, so
`{b, chi F} = chi {b, F}`. The inner rate of `b` under the tide is `{b, -Psi}`; at `b = 0` its mean
vanishes and it equals the Gauss rate `g0` of h22 R1 (read, section 2). Hence, at `b = 0`, the
dimensional primitive is

    F0 := chi g0 = -chi {b, psi~} = -{b, U},      so      b o Phi_6 - b = p^6 F0.                   (25)

Because `U` already carries the factor `gamma (P/R)^3 = gamma/|Y'|^3`, `F0 = gamma (P/R)^3 f0` with
R1's dimensionless `f0`. So `b o Phi_6 - b = p^6 gamma (P/R)^3 f0`, exactly h22 R1's statement, and
the program checks that R1's `f0` is the primitive of its `g0` (`d f0/ds = g0`, zero mean). **The
inner `b` row and the outer `v` row are the inner and outer components of the same generator `U`:**
`f0 = -{b,U}/(gamma (P/R)^3)`, while the `v` coefficient is `c_v = -(C_H/rho) {Λ,U}_out`.

It would be **false** to say `f0` *is* the `v` coefficient: `f0` is a function of the inner longitude
and `N` with harmonics `-1, 1, 3`, while `c_v` involves the outer derivative of `U` with harmonics
`+-2` in `s`. They are different Poisson brackets of the same `U`. Both are nonzero generically, so
both reduced rows contribute a `p^4` displacement to `Phi~_n - id`.

## 8. Consequences for the parent claims

* **(A) of H41'.** The chart change still tends to the identity at fixed `d`, now with the corrected
  size `||Phi~_n - id||_{C^9} <= C p^4 d^-9`. The strong `p^6` version must be withdrawn. Any consumer
  that made the chart error `O(1)` uniformly used `p^6`; with `p^4 d^-9` it needs `p <= c d^{9/4}`,
  and to keep the error below a radius of order `d` it needs `p <= c d^{5/2}` (cart-s4a section 6).
* **(D) ledger.** The `v` row is `p^4`, so the clocked weight reindexes `n -> n+5` (cart-s4a). The
  `d`-exponent is unchanged: `d^-9` is the Cauchy count of nine derivatives, independent of the
  field's power of `p`. Hence `beta0 = beta0' = 9`, `beta1 = 0`, `b0 = 36`, `b1 = 0`, and the `P3`,
  `P4` lines keep their `d`-exponents (beta0-ledger-reconcile). The corrected order shift is
  `d`-free.
* **REM_C8.** Its stated form is `|p^3 T - 2 pi Omega_0(t_B)|_{C^8(t)} <= C d^{-B_R} p^{a_R}` with
  `a_R = 4`, `B_R = 19/2` (the k3 leaves, read). This is the return-time remainder, a different
  object from the near-identity chart error, so this leaf does not worsen it; the corrected `p^4`
  chart error is the same order as `a_R = 4`, and no `p^6` assumption survives inside it. Nothing
  here proves REM_C8; it remains a named `sorry` of the contract.
* **KAPPA_o1.** Its threshold is `p <= c d^{B_o/a_o}`. This leaf changes no `d`-exponent, so that
  threshold's `d`-power is unchanged; the chart error entering downstream is now `p^4 d^-9`, so any
  smallness line that multiplied a `p^6` chart error must be rebased on `p^4`.
* **H41.** Survives conditionally as (A)+(D) above, on H1/H2 and the H21 normal form, with the
  corrected `p^4 d^-9` chart error and the unchanged `b0 = 36` ledger. The `p^6` phrasing does not
  survive.
* **H44.** Its pullback compares a finite crossing to an orbit through the near-identity chart.
  Replacing `p^6 d^-9` by `p^4 d^-9` tightens its threshold; it does not close, and round 3 already
  records that h44's pullback test is wrong and must use route B (H-ROUND3, "Corrections to round-1
  and round-2 leaves"). H44 does not survive in its current form.
* **H6.** Remains open. Its weakest link, S4(EXCL) uniformity in `d` for `exp(-a/p^3) <= d <= d0`
  (H-ROUND3), is untouched; and every H6 threshold that used the `p^6` chart error must be recomputed
  with `p^4 d^-9`. This leaf does not close H6.

In short: the corrected displacement is `p^4 d^-9`; the `d`-bookkeeping (`b0 = 36`) and the
chart-change clause of H41 survive it; H44 and H6 do not close and must be rebased.

## 9. Joins and named sorries

Joins made only by reading:

* **J-CONTRACT (a definitional naming join, not a lemma).** H21 section 1 *defines* the
  normal-form map `Phi` as the composite `Phi_{G_6} o Phi_{G_7} o ...` of the time-one maps, and
  the contract's clause (A) names its chart change as that near-identity map; note 183 line 90
  *defines* `v = (C - sigma p)/p^2`, and h41 section 2 refers to note 183 for `v`. Formulas (8), (9)
  and the bracket factor `p/rho` are re-derived here, and the program checks that note 183's `C`
  equals h41's `C`. What is not machine-checked is the naming agreement itself: that the contract's
  "normal-form chart" is this h21 map and not some other near-identity map. That agreement is what
  makes the refutation a statement about the contract's object.
* **J-ARC.** The point of section 5.1 and the family of section 5.2 satisfy the real box of
  h4-k1-data-angle-arc-interface section 0 exactly, including the spin identity `|L| = rho sqrt(K)/p`
  (section 4). The box's own derivation is Lemma A of r2-g2-normal-form-domain-contains-arc, **read
  but not re-checked**; that leaf is itself conditional on its inputs N0-N3, Ch, H1, and the
  round-3 audit records Lemma A as read-not-checked. The membership in the **complex** normal-form
  tube for small `p` is *not* used, because the lower bound is taken on the real flow through a real
  point.
* **J-FAMILY.** The family is parametrised by the standard rational chart on the circle
  `v_r^2 + v_t^2 = 2`; that `tau = d` for every member and that `p -> 0` at fixed `d` uses only the
  algebraic identity `v_r^2+v_t^2=2` (checked) and the continuity of `v_t(m)`. No numerical member
  with an irrational `p` is evaluated; only the base member `m = -1` (with `p = 1/100` rational) is.
* **J-CONSEQUENCE.** The statuses of REM_C8 (`a_R = 4`, `B_R = 19/2`), KAPPA_o1, H44 and H6, and the
  ledger arithmetic `b0 = beta0 + 27 beta1 + 27 = 36`, are taken from their leaves as read; nothing
  here proves them.
* **Kepler facts used by name, not rederived:** `b = q u^2 - u(q.u) - q/r` is conserved by `H0`, the
  Gauss rate form `g0 = {b,-Psi}`, and `{b, chi F} = chi {b,F}`; (25) follows from these.
* **Textbook facts used by name:** Cauchy on a polydisc, holomorphic/real ODE dependence and the
  Taylor expansion (7) with integral remainder, and that a real-analytic function not identically
  zero has zero set with empty interior.

Named sorries (two, none used to make the coefficient nonzero):

* **SMOOTH-FLOW.** The flow of a bounded analytic Hamiltonian `G_6` exists for time one on a small
  tube and its time-one map differs from the identity by the vector field plus `O(field^2)`, i.e. (7).
  Standard ODE dependence (h21 section 4 item 2 states it); used, not machine-checked.
* **J-CONTRACT.** Listed again as the definitional naming join above; it is the step that connects
  the computed coefficient to the contract's `Phi~_n`. It is not a lemma and cannot be closed by a
  program: it fixes which named object the contract's clause (A) refers to.

Both sorries are read/textbook identifications, not gaps in the shown mathematics. With no
second-agent check of the whole chain, the leaf stays **proved-conditional** and is parked; no
program edit can change that status.

The quadrupole derivation, the primitive, the outer bracket, the spin identity, the arc point and
family, the generic non-vanishing, the `p^6` refutation, and the `d`-ledger are **not** `sorry`; they
are shown in sections 1 to 8. In particular the far weaker input that the first pass used, the H21
analytic Cauchy/Lie estimates (J4 to J6), is **not** used.

## 10. Checks

    uv run chemlean three_bodies/leaves/h4-k1-data-quadrupole-v-coeff.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k1-data-quadrupole-v-coeff.chem.py

The first reports `not finished (14 theorems; resting 1 on sorry)`. Thirteen theorems pass on exact
rationals: the Newtonian expansion's second-order coefficient is the quadrupole (four points); the
dipole cancels and only the quadrupole survives (three mass ratios); the closed quadrupole equals the
position expansion; `dU/ds = psi~` with zero mean; R1's `f0` is the primitive of its `g0`; the outer
bracket equals `dU/dbeta` at three points (two with a nonzero radial velocity);
`dv/dLambda = C_H/p^3` with `C_H <= -rho/2` (and note 183's `C` equals h41's `C`); the **explicit
arc point** in the box with the spin identity `|L|^2 = rho^2 K/p^2`, the full inner box and
`tau = d`; the **arc family** (`v_r^2+v_t^2=2` by the polynomial identity, `tau = d` for every
member, `Lambda = |v_t|` in band, `v_t^2 < K` on the near-`m=0` members); the coefficient and its
`3 gamma/16` bound with `c_v = -216 gamma/625`; the `p^6` refutation and its diverging ratio; the
leading-`v`-row exponent bookkeeping (the weight-6 part gives `p^4`, and every other contribution is
`p^6`, `p^7` or `p^10`); and the unchanged `d`-ledger. The fourteenth names the two sorries above.
`--sorries` prints exactly those two.
`uv run ruff check` and `uv run ruff format --check` pass. No float is used, and only this leaf's two
owned files were written.
