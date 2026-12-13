# h4-k7-clock-osculating-calculus-base: the textbook base of the two-clock route

Serves core `k7-clock` (the two-clock / osculating-element strategy, Strategy 2).
This leaf does not prove either clock. It isolates the analytic facts the two clocks
leave unproved, states them precisely, checks which are in fact machine-checkable,
audits that the route uses no other calculus, and — this pass — locates one more
residual: the **eccentricity drift inside the lifted clock's turn integral**, which
raises the route's bound from `6.53` to `6.63`. It is the inventory lemma behind the four named
calculus `sorry` of [h4-k7-clock-lifted-periapsis](h4-k7-clock-lifted-periapsis.md)
and behind the Binet elimination of
[h4-k7-clock-binet-periapsis](h4-k7-clock-binet-periapsis.md).

Program: [h4-k7-clock-osculating-calculus-base.chem.py](h4-k7-clock-osculating-calculus-base.chem.py).

**Status: the literal lemma is refuted; the corrected base is proved-conditional,
with an exact obstruction to its strict closure.** The literal sentence is false in
**five** ways (section 7): its clause "cannot be machine-checked" fails for `F4` and
`F8`; `F7` is derived, not primitive; read as a complete inventory it omits the
intermediate value theorem and compactness (`J-top`); it omits the trigonometric
circle `F9`; and — new this pass — its turn-integral clause does not cover the route's
step, because the route's `u = rho r = 1 - e(t) cos theta` has a *drifting* `e` while
the listed `F7` is the constant-`e` integral. The mathematical content the parent needs
is shown: every analytic step of the route is an instance of a small classical base
applied to functions shown `C^1` or `C^2`. This pass goes **beyond** the first two:
`F6` is **eliminated** (a theorem of `F1, F2, F3, F9`, section 3, machine-checked
core); `F5`'s inverse adds no calculus fact beyond `F1` (section 4); `F7` is reduced
to the four cos-moments (section 5, machine-checked); and the drift correction to the
lifted-clock turn integral is stated and machine-checked (sections 5–7). The
irreducible non-machine-checked **calculus** residual is `F1, F2, F3`; the **geometry**
residual is `F9`; the order/continuity residual is `J-top`; the `F5` inverse is `F1`
plus order. Strict closure is **false**: the base is classical and unproved here, the
completeness audit is a read join, and no second agent has read this audit.

## Joins made only by reading, and the named sorries

* **Join A (the audit).** That `F1, F2, F3, F9` (the trigonometric circle), the `F5`
  inverse and the `J-top` facts generate every analytic step of the two clocks is a
  *reading* of the route leaves of section 10, not a program check. A later edit means
  re-reading. It is not a missing mathematical step.
* **Join B (the ledger).** The regularity ledger of section 2 takes, by reading, the
  tube bounds `r < 2.04`, `r|u| < 1.008`, `|T| <= lambda r`, `|B| <= lambda r^2` from
  [direct-first-exit](h4-k7-clock-direct-first-exit.md) and the drift bounds
  `|s - s0| <= 29 lambda`, `|e - e0| <= 29 lambda` from
  [lifted-periapsis](h4-k7-clock-lifted-periapsis.md) and
  [binet-periapsis](h4-k7-clock-binet-periapsis.md); this leaf audits those leaves'
  *use of calculus*, it does not re-prove their bounds. The drift bound `|e - e0| <= 29
  lambda` is exactly what the corrected turn integral of section 5 needs, so Join B is
  load-bearing for the new result.
* **The base itself.** `F1, F2, F3, F9` and the `F5` inverse are textbook and proved
  nowhere here (section 8); the program names them as the sorries of section 11.
  Chemlean has no derivative, no integral and no topology, so they cannot be
  machine-checked.
* **The uniqueness half of `F6`.** The literal `F6` also asserts that any two lifts
  differ by a constant multiple of `2 pi`. The route uses only *existence*, which
  section 3 proves; the uniqueness half is neither used nor proved here (it reduces to
  `F9` plus the addition formulas and is out of scope). Named, not hidden.
* **Join C (the obstruction).** Section 9's claim that the lemma is not a formula of
  chemlean's language is a *reading* of the prover's sources at commit `4146822`
  (`certificates.py`, `functions.py`), not a program check.
* **The periodicity row (part of Join A).** The section-6 row
  `t_m <= int (dt/dtheta) dtheta` is the lifted leaf's osculating reading: the true
  integrand `dt/dtheta` is not `2 pi`-periodic in `theta` when `e` drifts, so the row
  is route-level, not a single application of `F1`.
* **F6-elimination (section 3) is hand.** The proposition is a prose derivation from
  `F1, F2, F3, F9`; its algebraic core (the cross-product identity, `A' = B' = 0`,
  the initial data, the reconstruction) is machine-checked, but integrating `kappa`,
  concluding `A' = 0` implies `A` constant, and the derivative relations are shown
  by hand.
* **F5-inverse reduction (section 4) is hand.** It is a prose derivation from `F1`
  plus order/continuity (strict monotonicity gives a homeomorphism; the inverse
  derivative is `F1`'s mean-value form).
* **No other join.** Every remaining step is machine-checked or an instance of the
  named base; nothing rests on an outside source (all sources read, section 10).

## 0. What this pass adds over the previous two

The first pass refuted the literal list, showed `F4` and `F8` machine-checked, reduced
`F7` to `F1, F2, F9`, and left the corrected base as `F1, F2, F3, F5, F6`. The second removed
`F6` from the irreducible base (derived), named the trigonometric circle `F9`, and
reclassified the inverse half of `F5`. This pass:

* **Finds the drift defect (sections 5–7).** The route's lifted-clock turn integral
  is taken over `u = rho r = 1 - e(t) cos theta` with a *drifting* `e`, `|e - e0| <= 29
  lambda`. The listed `F7` is the constant-`e` integral, so it does **not** give the
  route's integral. The correct input is the drift shift `29 lambda int_0^{2 pi} |cos
  t| dt = 116 lambda`, which note 89 section 3 kept and the lifted leaf dropped. With it
  the lifted-clock constant is `6.6263... > 6.53` (and `< 7`), not `6.53`. Both the
  constant-`e` value and the drift value are machine-checked in the program.
* **Reduces `F7` to the four cos-moments**, machine-checked: with `I_k = int_0^{2 pi}
  cos^k t dt` and `I_1 = I_3 = 0`, the three turn integrals are `I_0`, `I_0 + e^2 I_2`,
  `I_0 + 3 e^2 I_2`. This makes the derivation explicit rather than asserted.
* **Names the exact obstruction** (section 9): the lemma's coverage clause is not a
  formula of chemlean's language, so `strict_closed = true` is unattainable by a
  program; being conditional here is a tool boundary, not unfinished work.

## 1. The lemma, and the facts stated exactly

The lemma to be checked is: *the non-derived analytic facts of the two-clock route are
the following eight, and all are applied to functions shown `C^1` or `C^2` and cannot
be machine-checked.* Throughout, `[a,b]` is a compact interval and all functions are
real valued.

**F1 (FTC / Newton-Leibniz / Leibniz rule).** (i) If `F` is `C^1` on `[a,b]`, then
`int_a^b F' = F(b) - F(a)`. (ii) If `g` is continuous on `[a,b]`, then `G(t) = int_a^t g`
is `C^1` and `G' = g`. (iii) The integral is additive and monotone on non-negative
integrands: `k >= 0` gives `int_a^d k >= int_a^c k` for `c <= d`. (iv) If `phi` is `C^1`
and strictly increasing, then `int_{phi(a)}^{phi(b)} g = int_a^b g(phi) phi'`
(substitution). The mean-value form of (i) is part of `F1`.

**F2 (chain rule).** If `psi` is `C^1` at `t` and `f` is `C^1` at `psi(t)`, then
`(f o psi)'(t) = f'(psi(t)) psi'(t)`. Its standard corollaries are included: the
elementary derivatives of `|x|`, `1/x`, `sqrt(x)`, `sin`, `cos`, and of `atan2(Z,X)`,
and the clock conversion `d/dt = (h/r^2) d/dphi`.

**F3 (product rule).** If `f, g` are `C^1`, then `(fg)' = f'g + fg'`.

**F4 (Cauchy-Schwarz / Lagrange identity).** For `q, u` in `R^2` or `R^3`,
`|q x u|^2 + (q.u)^2 = |q|^2 |u|^2`; and for real `c, d` with `ct^2 + st^2 = 1`,
`(c ct + d st)^2 <= c^2 + d^2`. (Both polynomial; machine-checked, section 5.)

**F5 (the angular clock).** If `h, r` are continuous on `[a,b]`, `r >= r_min > 0`,
`h >= h_min > 0`, then `phi_dot = h/r^2` is continuous and `phi_dot >= h_min/r_max^2 >
0`. Hence `Phi(t) = Phi(a) + int_a^t phi_dot` is `C^1` and strictly increasing, its
inverse is `C^1`, and `d/dphi = (r^2/h) d/dt` on `C^1` functions.

**F6 (the lifted angle).** If `gamma: [a,b] -> R^2 \ {0}` is continuous, there is a
continuous `theta: [a,b] -> R` with `gamma(t) = |gamma(t)| (cos theta(t), sin theta(t))`;
any two such `theta` differ by a constant multiple of `2 pi`. This is the lifted angle
of `(X, Z) = (1 - rho r, sqrt(rho) y)`.

**F6' (the one-point angle).** For every nonzero `(x0, z0)` in `R^2` there is a real
`th0` with `(x0, z0) = |(x0, z0)| (cos th0, sin th0)`. This is the one-point case of the
polar parametrisation in `F9`.

**F7 (turn integrals).** For every real `e` and `u(theta) = 1 - e cos theta`,
`int_0^{2 pi} u = 2 pi`, `int_0^{2 pi} u^2 = pi(2 + e^2)`, `int_0^{2 pi} u^3 =
pi(2 + 3e^2)`.

**F8 (the pi bound).** `pi < 3.1416`.

**F9 (the trigonometric circle).** `sin` and `cos` are the unit-speed arclength
parametrisation of the unit circle, equivalently the solution of `y'' = -y` with
`y(0) = 0, y'(0) = 1`; `pi` is half the circumference; and the parametrisation closes
up, `(cos(theta + 2 pi), sin(theta + 2 pi)) = (cos theta, sin theta)`. The route uses
the polar parametrisation (whence `F6'`), the periodic values `sin 2 pi = sin 0 = 0`,
`cos 2 pi = cos 0 = 1` (behind `F7`), and `cos^2 + sin^2 = 1` (behind the lift and the
circle form of `F4`). The last is *also* a theorem of `F1` and `F2`; what is genuinely
geometric is the *definition* of `sin`, `cos`, `pi` and the closure at `2 pi`.

Facts `F4` and `F8` are algebraic or numerical, and the program checks them. `F1, F2,
F3, F5, F6', F7, F9` are named sorries, because chemlean has no derivative, integral or
topology. **`F6` is no longer a sorry**: it is derived in section 3.

## 2. Regularity ledger: why the route's functions are `C^1` or `C^2`

The route assumes a **classical solution** of the three-body problem on `[0,7]` (or
`[0,6.53]`): `q = x1 - x2` and `Y = x3 - (mu1 x1 + mu2 x2)` are `C^2`, all mutual
distances positive. Hence `u = q'`, `V = Y'` are `C^1`; `r = |q|`, `R = |Y|` are `C^1`
(`r, R > 0`); `T = gamma (F(x1) - F(x2))` with `F(z) = (Y - z)/|Y - z|^3` is `C^1` (on
the pair segment `|Y - z| > D > 0`); `rho = 2/r - |u|^2`, `y = q.u`, `s = q x u`,
`b = u x s - q/r`, `B = q.T` are `C^1`. In the lifted-clock case `|s0| <= 1/2` and
`rho(0) = 1` give `e0^2 = 1 - |s0|^2 >= 3/4`, and `|e - e0| <= 29 lambda` gives `e >=
0.837 > 0`; so `e = |b|` is `C^1`, `l = sqrt(rho)` is `C^1` (`rho >= 1 - 14.112 lambda
> 0.9858 > 0`), and `X = 1 - rho r`, `Z = l y` are `C^1`. In the Binet case `|s0| >= 1/2`
and `|s - s0| <= 29 lambda` give `h = |s| >= 0.471 > 0`, so `phi_dot = h/r^2` is
continuous. The tube bounds and the drift bounds enter by reading (join B).

## 3. The continuous lift F6 (the C^1 case) is a theorem of F1, F2, F3 and F9

Let `(X, Z): [a,b] -> R^2 \ {0}` be `C^1`; put `e = sqrt(X^2 + Z^2) > 0`, `C = X/e`,
`S = Z/e`, and `kappa = (X Z' - Z X')/e^2 = C S' - S C'`. The route's vector is exactly
of this form (section 2, with `e >= 837/1000`).

> **Proposition.** Under `F1, F2, F3` and `F9` (through `F6'`) there is a continuous
> `theta: [a,b] -> R` with `(X, Z) = e (cos theta, sin theta)`; one such `theta` is
> `theta(t) = th0 + int_a^t kappa`, with `theta' = kappa`.

*Proof.* `e` is `C^1` (`F2`: `sqrt` of the positive `C^1` function `X^2 + Z^2`), so `C,
S` are `C^1` (`F3`). `kappa` is continuous. By `F6'` choose `th0` with `(cos th0, sin
th0) = (C(a), S(a))`; by `F1(ii)` define `theta(t) = th0 + int_a^t kappa`, so `theta`
is `C^1` and `theta' = kappa`. Define `A = C cos theta + S sin theta` and `B = C sin
theta - S cos theta`, both `C^1`. Differentiating (`F2` for `cos theta, sin theta`, `F3`
for the products) and substituting `C' = -kappa S`, `S' = kappa C`, `theta' = kappa`
gives `A' = 0` and `B' = 0`. Hence `A, B` are constant (`F1(i)`). At `t = a`,
`A(a) = cos^2 th0 + sin^2 th0 = 1` and `B(a) = 0`. Solving the two linear relations
(`cos^2 + sin^2 = 1`, `F9`): `C = A cos theta + B sin theta = cos theta` and `S = A sin
theta - B cos theta = sin theta`. So `(X, Z) = e (cos theta, sin theta)`. `square`

The identity `C' = -kappa S` uses only `F3` and algebra: `X Z' - Z X' = e^2 (C S' - S
C')`, so `kappa = C S' - S C'`; then `C' = (X' e - X e')/e^2 = -Z kappa/e = -kappa S`.
The cross-product identity, `A' = B' = 0`, the initial data, and the reconstruction are
machine-checked (section 11). **Scope:** the proposition covers every `C^1` nonvanishing
planar vector, which is what the route supplies; the literal `F6`'s `C^0` case and its
uniqueness clause are not used.

## 4. The C¹-inverse half of F5 adds no calculus fact beyond F1

`F5` has two halves. Continuity and positivity of `phi_dot = h/r^2` are elementary. The
non-elementary half is the `C^1` inverse of the strictly increasing clock `Phi`, and it
reduces to `F1` plus the elementary order facts: `Phi` is strictly increasing
(`Phi(t2) - Phi(t1) = int_{t1}^{t2} phi_dot > 0`, `F1(i)/(iii)`); a continuous strictly
increasing `Phi` is a bijection onto `[Phi(a), Phi(b)]` with continuous inverse (order
completeness of `R`); and the inverse is `C^1` with `(Phi^{-1})'(y) = 1/Phi'(Phi^{-1}(y))`
by the mean-value form of `F1`. So `F5`'s inverse half is the one-dimensional inverse
function theorem, `F1` plus order/continuity; the chain-rule form `d/dphi = (r^2/h) d/dt`
then follows from `F2`. It stays a named `sorry` only because the order facts are the
non-calculus `J-top` bucket of section 9.

## 5. F4 and F8 are machine-checked; F7 is derived; the drift term is named

**F4, F8 machine-checked.** The program proves the Lagrange identity in the plane and in
space, and Cauchy-Schwarz on the circle, exactly; and certifies `pi < 3.1416` and `pi <
22/7`. So `F4, F8` are **not** residuals, contrary to the lemma's "cannot be
machine-checked" clause. (A correction to [r3-k7-clock-turn-integrals](r3-k7-clock-turn-integrals.md)
J1: `22/7 = 3.142857... > 3.1416`, so Archimedes' bound does **not** give `pi < 3.1416`;
chemlean's certified `pi` settles `3.1416` directly.)

**F7 derived, and reduced to the cos-moments.** Expand `u = 1 - e cos theta` and use the
periodic integrals `int_0^{2 pi} 1 = 2 pi`, `int cos = 0`, `int cos^2 = pi`,
`int cos^3 = 0`, each an immediate FTC instance (`F1`, `F2`, `F9`; antiderivatives
`theta`, `sin theta`, `theta/2 + sin 2 theta/4`, `sin theta - sin^3 theta/3`). Writing
`I_k = int_0^{2 pi} cos^k`, `I_1 = I_3 = 0`, the three turn integrals reduce to `I_0`,
`I_0 + e^2 I_2`, `I_0 + 3 e^2 I_2`; with `I_0 = 2 pi`, `I_2 = pi` this is exactly `F7`.
The reduction is machine-checked (section 11). So `F7` is a theorem of `F1, F2, F9`, not
an independent fact.

**The drift term `F7'`.** The route's `u` is `rho r = 1 - e(t) cos theta` with the
*current* eccentricity `e(t)`, and `|e - e0| <= 29 lambda` (join B). The listed `F7`
freezes `e`; the route does not. Pointwise, for either sign of `cos theta`,
`-e cos theta = -e0 cos theta - (e - e0) cos theta <= -e0 cos theta + |e - e0|
|cos theta| <= -e0 cos theta + 29 lambda |cos theta|`; no bound on `e(t)` itself is
needed. So `u <= v := 1 - e0 cos theta + 29 lambda |cos theta|`. The route's
`u = rho r > 0`, and `v >= 1 - e0 + 29 lambda > 0` because `e0 <= 1` (as `e0^2 =
1 - |s0|^2`), so `0 <= u <= v` gives `u^k <= v^k`. The drift-augmented moments are
`int v = 2 pi + 116 lambda` (using the further FTC
moment `int_0^{2 pi} |cos t| dt = 4`, the same fact as `int |sin| = 4` of
[r3-k7-clock-turn-integrals](r3-k7-clock-turn-integrals.md) (ii)),
`int v^2 <= 3 pi + 232 lambda + 841 lambda^2 pi`, and `int v^3 <= 5 pi + 580 lambda +
2523 lambda^2 pi + (24389*8/3) lambda^3`. These are the `F7'` facts the route needs.

## 6. Completeness audit of the route against F1, F2, F3, F9 and J-top

Sections 3 and 4, with the ledger of section 2, exhaust the differential and integral
steps of the two clocks: the only operations are differentiating the displayed `C^1`
functions, integrating their derivatives, taking norms and inner products, constructing
the lift (section 3), evaluating the turn integrals (`F7` / `F7'`), and the
trigonometric values of `F9`. The table records the lifted clock; the Binet clock is the
same list plus `F5`.

| Step (lifted clock) | What is differentiated or integrated | Fact |
|---|---|---|
| `q'' = -q/r^3 + T`, Newton | assumed ODE | hypothesis |
| `rho = 2/r - |u|^2`; `rho' = -2 u.T` | `d(1/r)`, `d|u|^2`, `d(q.u)` | F2, F3 |
| `r' = y/r`, `y' = |u|^2 - 1/r + B` | `d|q|`, `d(q.u)`, `q''` | F2, F3 |
| `|rho - 1| <= int |rho'|`; `R' = w0 + int R''` | integrate a rate | F1 |
| `|s - s0| <= int |s'|`, `|e - e0| <= 29 lambda` | integrate a rate | F1 |
| `|s'| <= lambda r^2`, `|b'| <= 2 lambda r^2 |u|` | `q x T`, `T x s + u x (q x T)` | F3, F4 |
| `e0^2 = 1 - |s0|^2`; `X^2 + Z^2 = e^2`; `e <= 1` | Lagrange identity and algebra | F4 |
| `(X, Z) = e (cos theta, sin theta)`, `theta` continuous | section 3 construction | **F1, F2, F3, F9** |
| `theta' = (X Z' - Z X')/e^2` | section 3, cross-product identity | F1, F2, F3 |
| `|rem| <= sqrt((l'y+lB)^2 + (rho'r)^2)/e` | `(c cos + d sin)^2 <= c^2+d^2` | F4 |
| `t_m = int_{theta_0}^{theta_0+2 pi} (dt/dtheta) dtheta` | substitution, strict increase | F1, J-top |
| `int u, int u^2, int u^3` **with the drifting e** | `u <= v`, drift-shift `116 lambda` | **F1, F2, F9, join B** |
| `t_m <= 6.63` | `pi < 3.1416` and arithmetic | F8 |
| `r(t_m) = (1-e)/rho <= 1 - e0 + 44 lambda` | algebra and the drift bounds | algebra |
| reversed interval `[-6.53,0]` | `d/dsigma q(-sigma) = -q'(-sigma)` | F2 |

Two corrections to the previous pass. (1) The turn-integral row is **not** "`F7`"
alone: the route's `u` has a drifting `e`, so the row is `F1, F2, F9` **plus** the drift
bound of join B (section 7, defect 5). (2) The step `t_m <= int (dt/dtheta) dtheta`
needs the first multiple of `2 pi` (the intermediate value theorem, section 9) and, in
the previous pass's phrasing, "the integrand is `2 pi`-periodic in `theta`" — which is
*false* unless `e(theta)` is `2 pi`-periodic; the correct step is the substitution
identity `t_m = int_{theta_0}^{theta_0 + 2 pi}(dt/dtheta)dtheta` (`F1(iv)`), which needs
no periodicity, followed by the drift-augmented bound `u <= v` with `v` genuinely `2
pi`-periodic. No step uses power series, ODE uniqueness, Green's functions, Fourier
series, or covering-space topology.

## 7. The five defects of the literal sentence (the refutation, carried)

1. **`F4` and `F8` ARE machine-checked** by the program (section 5); the clause is false
   for them.
2. **`F7` is not independent**: derived from `F1, F2, F9` (section 5); listing it as
   non-derived over-counts.
3. **Read as an inventory, the list is incomplete**: the route also uses the intermediate
   value theorem and continuity-plus-compactness (`J-top`, section 9).
4. **The list omits the trigonometric circle `F9`** (section 1).
5. **The turn-integral clause does not cover the route's step (new).** The listed `F7`
   is the constant-`e` integral; the route's `u = rho r = 1 - e(t) cos theta` has
   `|e - e0| <= 29 lambda`, so `int_0^{2 pi} u dtheta = 2 pi - int (e(t(theta)) - e0)
   cos theta dtheta`, and the second term is bounded only by `29 lambda int |cos| = 116
   lambda`, not zero. Note 89 section 3 — the lifted leaf's own source — *kept* this
   term: its numerator is `1 - e0 cos theta + 29 lambda |cos theta|`, whose turn
   integral is `2 pi + 116 lambda`. [h4-k7-clock-lifted-periapsis](h4-k7-clock-lifted-periapsis.md)
   section 6 drops it and claims "the joint integration saves the `116 lambda`"; that is
   false: the joint integration improves the *denominator*, while the `116 lambda` is the
   *numerator's* eccentricity drift, which no reparametrisation removes. With `u <= v`
   (section 5) and `x = a + d u`, `dt/dtheta <= u(1 + x + 2x^2) = (1+a+2a^2) u + (d +
   4ad) u^2 + 2d^2 u^3`, so
   `t_m <= (1+a+2a^2) int v + (d+4ad) int v^2 + 2d^2 int v^3 = 6.6263... > 6.53` and
   `< 7` (machine-checked). So the calculus base needs the **additional** FTC moment
   `int_0^{2 pi} |cos theta| dtheta = 4`, and the computation's bound is `t_m <= 6.63`,
   not `t_m <= 6.53`.

The consequences of defect 5 are carried. The parent
[h4-k7-clock-two-clock-cover](h4-k7-clock-two-clock-cover.md) uses the forward window
`[t0, t0 + 7 a^{3/2}]` and needs only `t_m < 7`; `6.63 < 7`, so **no parent conclusion
is lost** — the cover is still met (the tau clock's own `6.53` is a separate leaf,
untouched by this drift). What changes: [h4-k7-clock-lifted-periapsis](h4-k7-clock-lifted-periapsis.md)
section 0/6 and [h4-k7-clock-two-clock-cover](h4-k7-clock-two-clock-cover.md) section
3/8 must read `6.63 < 7` for the lifted clock, or show the drift term removable (it is
not). No bound, case or dynamical claim is weakened; the number `6.53` attributed to the
lifted clock is corrected to `6.63`. The radius bound `r(t_m) <= 1 - e0 + 44 lambda` is
unaffected (it uses `X(t_m) = +e`, not the time integral). The
[apoapsis counterexample](r3-k7-clock-apoapsis-counterexample.md) is untouched: the
lifted clock assumes `|s0| <= 1/2` (large `e0`), the counterexample refutes an all-time
small-`e` bound, and no conflict arises.

## 8. The corrected, sharpened base

The corrected base is **sufficient for the read route**, conditional on the
completeness audit `J-audit` (Join A, section 6):

    F1 (FTC / Newton-Leibniz, with the mean-value form),
    F2 (chain rule, including the sin, cos derivative identities),
    F3 (product rule),
    F9 (the trigonometric circle: sin, cos, pi, the polar parametrisation),

together with `F5`'s inverse half (`= F1` + order), `F6` (`= F1+F2+F3+F9`, section 3),
`F6'` (the one-point case of `F9`), `F7` (`= F1+F2+F9`, section 5), `F7'` (the
drift-augmented turn integral, `= F1+F9` + the drift bound of join B), and `F4, F8`
(machine-checked). So the irreducible non-machine-checked **calculus** residual is `F1,
F2, F3`; the **geometry** residual is `F9`; the order/continuity residual is `J-top`;
the `F5` inverse is `F1` plus order. The program's named sorries are `F1, F2, F3, F5,
F6', F7(i), F7(ii), F7(iii), F9`; `F6` is a theorem. This sufficiency is claimed
**only on the read audit** (section 6, Join A): it is not machine-checked, no second
agent has read it, and so it is conditional, with strict closure false (section 12).

## 9. Scope: the non-calculus foundations, the obstruction, and Binet timing

* **`J-top` (order, continuity, compactness).** The tube estimates imported from
  [direct-first-exit](h4-k7-clock-direct-first-exit.md) use: continuous functions on
  `[0,7]` have closed sublevel sets; a closed subset of a compact interval attains its
  maximum; at a strict maximum the conditions persist a little. The existence of `t_m`
  and the input packet use the intermediate value theorem. These are elementary real
  analysis, not calculus; they are the third defect.
* **The exact obstruction (new).** A chemlean formula is a polynomial in finitely many
  atoms, and `certificates.py:134 _read_atoms` accepts exactly the kinds `name`, `root`,
  `inverse` (checked against the checkout at commit `4146822`); there is no term former
  for `int_a^b f` or for the derivative of an arbitrary function, and
  `functions.py:32 _plain` refuses `sin`, `cos` of anything but an exact number. (The
  library `src/lib/foundations/calculus.chem.py` does define `derivative` and `integral`,
  but they act on a truncated `Series` or do quadrature with a bound — they cannot carry
  a fact about an arbitrary `C^1` function, so they do not remove this obstruction.) So
  each of `F1, F2, F3, F5, F6', F7, F9` quantifies over a function or a set and is **not
  a formula** of the language; a program can carry it only as `sorry` or `given`. Worse,
  the lemma's *coverage clause* ("this list is sufficient for the route") quantifies
  over a list and over a set of programs, and `use` imports a program's definitions, not
  a hypothesis-provenance relation, so the lemma's own statement is not a formula either.
  Hence `strict_closed = true` is **unattainable by a program**, and being
  `proved-conditional` is a tool boundary, not unfinished work. Removing it would need a
  new term former for the integral, the FTC and its linearity/monotonicity/substitution,
  the product and chain rules, the `sin, cos` derivatives, a `C^1/C^2` predicate, and a
  set/list/function type — each a chemlean change with its certificate, tests and ADR,
  as a separate pull request. This is a reading of the prover's sources (join, not a
  program check).
* **Binet timing `(T)`.** The open timing step of the Binet clock is **not** covered by
  the base (see [two-clock-cover](h4-k7-clock-two-clock-cover.md) section 4 and
  [binet-periapsis](h4-k7-clock-binet-periapsis.md) section 6): its timing is an integral
  of `r` over a turn, which the Sturm comparison cannot reach and which the sharp
  evaluation resolves only through the tau clock's integrated-twice (Fubini) identity —
  Duhamel, which the two-clock route was to avoid. Recorded as a separate open
  obligation, not papered over here.

## 10. Sources, and whether they were read

* [chemlean language spec](../../../chemlean/docs/specs/language.md), and the prover
  sources `src/chemlean/certificates.py`, `src/chemlean/functions.py` (commit `4146822`):
  **read**. Source for "chemlean has no derivative or integral", for the `sin, cos, pi`
  bound, and for the section-9 obstruction. Not modified.
* [Note 89, sections 1 to 5](../notes/89-b-binary-clock.md): **read in full.** Section 3
  is the lifted clock, section 4 the tau/Binet clock. Its section-3 numerator
  `1 - e0 cos theta + 29 lambda |cos theta|` is the drift term the lifted leaf dropped
  (defect 5).
* [h4-k7-clock-lifted-periapsis](h4-k7-clock-lifted-periapsis.md),
  [h4-k7-clock-binet-periapsis](h4-k7-clock-binet-periapsis.md),
  [h4-k7-clock-direct-first-exit](h4-k7-clock-direct-first-exit.md),
  [h4-k7-clock-osculating-input-packet](h4-k7-clock-osculating-input-packet.md),
  [h4-k7-clock-two-clock-cover](h4-k7-clock-two-clock-cover.md): **read in full.** The
  objects of the audit; their bounds enter the ledger by reading (join B).
* [r3-k7-clock-turn-integrals](r3-k7-clock-turn-integrals.md),
  [r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md),
  [r3-k7-clock-regularised-ode](r3-k7-clock-regularised-ode.md),
  [r3-k7-clock-duhamel](r3-k7-clock-duhamel.md),
  [r3-k7-clock-integrated-twice](r3-k7-clock-integrated-twice.md): **read** (the
  statements and the parts cited). The Duhamel and integrated-twice leaves are **not**
  used by the two-clock route.
* [h4-k7-clock-calculus-base](h4-k7-clock-calculus-base.md) (Strategy 1),
  [h4-k7-clock-calculus-base-one-place](h4-k7-clock-calculus-base-one-place.md)
  (Strategy 3), [H-README.md](H-README.md), [H-ROUND2.md](H-ROUND2.md) (G6a),
  [H-ROUND3.md](H-ROUND3.md) (k7), [CORE-H-k7-clock.md](CORE-H-k7-clock.md), and
  `LEAF_B.md` sections H, H6, H7: **read**. The Strategy-1 sibling's minimal core is
  `{C1, C2, C4}`; the one-place sibling's obstruction is independently re-checked in
  section 9.
* **No outside paper was read.** `F1, F2, F3, F5, F6', F9` are classical theorems marked
  "no source read"; nothing rests on a paper. `pi < 3.1416` is quoted (Archimedes) but
  chemlean's certified `pi` settles it. No float run is used; every number in the program
  is an exact rational.

## 11. Checks run

`uv run chemlean three_bodies/leaves/h4-k7-clock-osculating-calculus-base.chem.py`:

    h4-k7-clock-osculating-calculus-base: base facts pass; lifted 6.63 with drift; 9 sorries
    ...: not finished (31 theorems; resting 9 on sorry, 12 on assumptions)

`uv run chemlean --sorries` on the same file lists exactly the nine named facts:
`sorry_newton_leibniz_ftc`, `sorry_chain_rule`, `sorry_product_rule`,
`sorry_angular_clock_positivity_and_c1_inverse`, `sorry_angle_of_one_nonzero_vector`,
`sorry_trigonometric_circle`, `sorry_turn_integral_of_u`,
`sorry_turn_integral_of_u_squared`, `sorry_turn_integral_of_u_cubed`.

`uv run ruff check` and `uv run ruff format --check` pass on the program.

The program checks, with exact rationals and no float:

* `F4`: the Lagrange identity in the plane and in space, and Cauchy-Schwarz on the circle;
* `F8`: `pi < 3.1416` and `pi < 22/7`, both from chemlean's certified `pi`;
* the convexity/reciprocal inequalities, and the regularity lower bounds `e >= 837/1000`,
  `h >= 471/1000`, `rho > 0.9858`;
* the radial equation and the Binet elimination in multiplied and divided form;
* the lift core: `kappa = (X Z' - Z X')/e^2 = C S' - S C'`, `A' = B' = 0`, the initial
  data, and the reconstruction `C = A cos phi + B sin phi`, `S = A sin phi - B cos phi`;
* the `F7` reduction: with `I_1 = I_3 = 0`, `int u = I_0`, `int u^2 = I_0 + e^2 I_2`,
  `int u^3 = I_0 + 3 e^2 I_2`;
* the drift shift `29 lambda * 4 = 116 lambda`;
* the constant-`e` lifted constant `pi * C_UB < 6.53`, `C_UB = 2022266079/976562500`;
* the drift-augmented lifted constant `6.53 < (1+a+2a^2) int v + (d+4ad) int v^2 + 2d^2
  int v^3 < 7` with the moments of section 5.

It cannot check `F1, F2, F3, F5, F6', F9, F7` (no derivative, integral or topology), and
does not claim to; the section-3 lift is complete mathematics given `F1, F2, F3, F9`, and
the program carries its algebraic core and the two constants.

## 12. What is open, and strict closure

Shown here, on the read audit (Join A) and conditional on the classical base below:
the sufficiency of the sharpened base; `F6` derived from `F1, F2, F3, F9`;
`F5`'s inverse reduced to `F1` plus order; the machine checks of `F4, F8`, the `F7`
reduction, and the two lifted-clock constants; `F7` derived; the drift defect and its
carried consequence; the exact obstruction; and the five defects.

Open, named:

* **The base itself:** `F1, F2, F3` (calculus), `F9` (the trigonometric circle), the
  `F5` inverse half, and `F6'` (the one-point case of `F9`); all classical and unproved
  here by design, named as sorries.
* **`J-audit` (join A):** the completeness of the step list is by reading the route leaves.
* **`J-top`:** the first-exit topology and the intermediate value theorem are outside the
  calculus base (section 9).
* **`F6` uniqueness** (out of scope, section "joins").
* **The drift defect (defect 5), carried:** the computation's lifted-clock bound is
  `t_m <= 6.63`, not `6.53`; the lifted leaf and the two-clock cover must be re-read
  accordingly. No parent conclusion is lost (the window is `7`).
* **Binet timing `(T)`:** open, and outside this lemma (section 9).

Strict closure is **false**, and — section 9 — **provably unattainable by a program**: no
chemlean program can even state this lemma, the base is not derived, and the completeness
audit is a read join. What this leaf settles is the exact size and location of the
residual: the calculus facts `F1, F2, F3`; the trigonometric circle `F9`; the `F5`
inverse (= `F1` plus order); the non-calculus `J-top` facts; and the drift-augmented turn
integral `F7'` — with `F4, F8` machine-checked and `F6, F7` derived. The consequences for
the parent are: the four lifted-clock sorries reduce to `F1, F2, F3, F9`; the Binet
elimination reduces to `F2, F3` and the `F5` clock; and the lifted clock's timing is
`6.63 < 7`, not `6.53` — no bound, case or dynamical claim is weakened.
