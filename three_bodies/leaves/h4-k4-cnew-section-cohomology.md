# h4-k4-cnew-section-cohomology

Leaf of k4-cnew (subtree H, node H4), serving the **section-only Poincare normalisation** route.
Program: [h4-k4-cnew-section-cohomology.totum.py](h4-k4-cnew-section-cohomology.totum.py). `uv run
totum` on it says "not finished (17 theorems; resting 5 on sorry, 4 on assumptions)";
`--sorries` lists S-return, S-assemble, S-xi, J-flow, J-uniqueness, and nothing else. The program
checks the exact operator and scalar algebra; the rest is by hand.

## Verdict

**proved-conditional.** The operator core is **proved completely**: the cohomological equation of
the exact inner Kepler circle action on the section (solvability by the zero-mean primitive, a
`C^k` bound with **no derivative loss**, and uniqueness of the zero-mean solution). This is the
reason the section route has no small divisor. The construction of the section change `Chi_P`, the
exact definition `C_P = C(|L|, H_P)`, the direct `C^k` and `xi`-weighted remainder bounds, the
physical ripple and generic displacement, and the identification `C_P = C*`, are **conditional on
named steps**: S-return (the section map exists, is smooth, and expands in the fast phase and in
`p`), S-assemble (the finitely many time-1 maps compose to a symplectic section change), S-xi (the
`xi`-weighted a priori bounds), and joins J-flow, J-uniqueness. No claim is weakened; nothing is
widened; no case is dropped.

Relation to the neighbours. This leaf is the dedicated lemma for **S-sec** of
[h4-k4-cnew-map-covariance-sign](h4-k4-cnew-map-covariance-sign.md) (which names S-sec as "the one
genuinely new obligation" and uses it for label-naturality) and for the normalisation used by
[h4-k4-cnew-exact-section-ripple](h4-k4-cnew-exact-section-ripple.totum.py) (which owns the section
*ripple coefficient*, reproduced here only as the displacement consequence). It does not restate
[r3-k4-cnew-definition](r3-k4-cnew-definition.md) beyond its exact `C` formula, and it does not
touch any round-1/2/3 leaf. It writes only itself and its program.

## Sources, and what was read

- [Note 183](../notes/183-b-polar-torque.md), sections 1 to 3. **Read.** The normal form (1), the
  frame, `N = x f + y g`, the scale `P0 = gamma p^6 W^3 (1 + O(p^2))`, `dH/dt = d_theta <Psi>/rho`,
  `dC = -(rho + C/H) dH`, the shrinking domains and "any fixed finite number of derivatives of the
  map in the scaled entries".
- [Note 185](../notes/185-b-shrinking-band.md), sections 1 to 3. **Read.** The exterior chart
  `xi = 1/(p^2 R)`, the weights `(1)`: inner entries `O(p^6 xi^3)`, `N, zeta` `O(p^7 xi^4)`, `xi`
  `O(p^7 xi^5)`, `U = -<Psi> + O(p^12 xi^3)`, `F = O(exp(-b_0/p^3) xi^3)`; the rate bounds of
  section 3 (a smooth term of size `M xi^3` contributes `O(p M xi^3)` to `dA/dtime`, etc.).
- [r2-g5-second-order-averaging](r2-g5-second-order-averaging.md), sections 2 to 5. **Read.** The
  zero-mean primitive `chi f = -(1/2pi) int_0^{2pi}(pi-s) f(g_s z) ds`, `|chi f| <= (pi/2) a` with
  no loss of width; the two operator facts on the mean; the Cauchy estimate; the Gronwall constant
  `l p^3` (fast longitude not in `w`); `J-shift`.
- [r3-k4-cnew-definition](r3-k4-cnew-definition.md), sections 2 to 8. **Read.** `C* = (|L|^2 - 1 -
  rho^2 H^2)/(2 rho H)`; the exact remainder (4.1); the failure of the bare primitive (weight 9);
  the derivative loss S-D0 of the task's `C_new`.
- [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md), sections 2 to 5. **Read.** The ripple to
  be reproduced: `C_old - C_new = (3 nu sqrt K/8) W^3 p^7 cos 2lam (1+O(p)) + O(p^8)` at sections
  and `O(p^6)` between; the correction that `C_old`'s slope at the section is `O(p^4)`.
- [h4-k4-cnew-map-covariance-sign](h4-k4-cnew-map-covariance-sign.md). **Read.** The section
  `Sigma`, the fast mean anomaly `M`, the generator `D_M`, and the statement of S-sec.
- The Poincare normal form of a map and the cohomology of a circle action. Textbook. **From
  memory.** The content used is only the two operator facts of section 2, both proved there.
- No outside paper. No float run.

Joins made by reading (no program checks them):

- **J-flow.** The flow of the true Hamiltonian exists, is smooth, and satisfies the a priori bounds
  of note 185 (1), (3) on a safe prefix: the shrinking domains, the `xi`-weights, the rate bounds.
  Read from note 185.
- **J-weights.** `Psi_osc` has weights 6, 8, 10 below 12; the chain generator adds 3; brackets of
  two corrections start at 12. From note 183 (1) and the multipole sizes; not derived.
- **J-uniqueness.** The Poincare normal form of a map is unique modulo its centraliser. Textbook;
  read from memory, not from a source this session.
- **J-shift.** The section-crossing time shift is absorbed, as in second-order-averaging section 5
  step 4.

## 0. The statement

On the section `Sigma` (fixed energy `E`, fixed `|L|`, the rotation quotient, `theta = 0 mod 2pi`)
of the true three-body flow let `P : Sigma -> Sigma` be the exact first-return map. The lemma
asserts:

1. **Exact fast circle action.** `Sigma` carries the inner Kepler mean-anomaly action `rho_s`
   (period `2pi`), an exact Hamiltonian (hence symplectic) circle action with generator `D_M =
   d/dM`, frequency `1`.
2. **Cohomological solvability (proved).** For every `C^k` zero-mean `f` there is a unique
   zero-mean `chi` with `D_M chi = f`, and `||chi||_{C^k} <= (pi/2) ||f||_{C^k}`. No small divisor:
   the multiplier is `i k`. The return rotation `omega` would instead give `e^{i k omega} - 1`,
   which vanishes at resonance.
3. **Section change and barrier (conditional on S-return, S-assemble).** `G^(j) = chi(rho^(j)_osc)`
   at each order; `Chi_P = exp(X_{G^(1)}) o ... o exp(X_{G^(m)})` is a symplectic near-identity
   section change whose composition removes the fast-phase dependence of the slow components of `P`
   up to weight `n`; `C_P = C(|L|, H_P)` exactly, with `H_P` the outer angular momentum in the
   normal-form coordinates.
4. **`C^k` and `xi`-weighted bounds (conditional on S-return, S-xi).** By differentiating the
   return-map integral equations; no derivative loss from the normalisation.
5. **Ripple and displacement (conditional on S-return).** `C_old - C_P = O(p^6)` generically and
   `O(p^7)` at sections, leading coefficient `(3 nu sqrt K/8) W^3 cos 2lam`, directly from the
   displacement of `Chi_P`.
6. **Uniqueness (proved).** The zero-mean normalisation is unique; hence `C_P = C*` whenever the
   flow normal form is also constructed.

## 1. The section and the exact circle action

`Sigma` is the fixed-`(E, |L|)`, rotation-quotient, `theta = 0` section. On it the inner pair
carries the Kepler Hamiltonian `H_0 = |v_in|^2/2 - 1/|q_in|` (unit inner GM after the mass
normalisation of note 183), whose flow is periodic of period `2pi I^3`, `I` the inner action. The
mean anomaly `M = t/I^3 (mod 2pi)` advances by `2pi` per period. Define

    rho_s = the inner Kepler flow at time s I^3,      s in R/2piZ.

Then `rho_s` is an exact circle action of period `2pi`; it acts on the inner variables only,
fixing the outer pair and the inner action `I` and eccentricity, and it is the flow of the
Hamiltonian `H_0` (rescaled), so it is symplectic. Its generator is

    D_M = d/dM = 1/n d/dt along the inner flow,      n = I^-3 = 1 + O(p^2),

the derivative along the fast angle. In the flow-box coordinates `(M, I, w)` (`w` all slow
variables) the action is `M -> M + s` with `I, w` fixed. **This is the exact periodic inner Kepler
circle action, whose period is the inner Kepler period; it is not the return rotation `omega` of
`P`.**

Fourier decomposition in `M`: a function `f = sum_k f_k(I, w) e^{i k M}`, with `f_0 = <f> =
(1/2pi) int_0^{2pi} f o rho_s ds` the fast mean.

## 2. The cohomological equation of the fast circle action (proved)

**Lemma 2.1 (solvability, unit bound, no derivative loss, uniqueness).** Let `f in C^k(Sigma)`
with `<f> = 0`. Put

    (chi f)(z) = -(1/2pi) int_0^{2pi} (pi - s) f(rho_s z) ds.

Then

  (a) `D_M (chi f) = f` (the derivative along the `rho_s` generator is the prescribed oscillation);
  (b) `<chi f> = 0`;
  (c) `||chi f||_{C^k} <= (pi/2) ||f||_{C^k}`, with **no loss per derivative and no `1/p`, no
      `1/omega`**;
  (d) `chi f` is the unique zero-mean solution of `D_M chi = f`.

*Proof.* (a) Put `F(t) = (chi f)(rho_t z) = -(1/2pi) int_0^{2pi} (pi - s) f(rho_{s+t} z) ds`.
Differentiate in `t` and integrate by parts in `s`:

    dF/dt = -(1/2pi) int_0^{2pi} (pi - s) d/ds [f(rho_{s+t} z)] ds
          = -(1/2pi) { [ (pi - s) f(rho_{s+t} z) ]_0^{2pi} + int_0^{2pi} f(rho_{s+t} z) ds }.

The boundary term is `(pi - 2pi) f(rho_{2pi + t} z) - (pi - 0) f(rho_t z) = -pi f(rho_t z) - pi
f(rho_t z) = -2pi f(rho_t z)`, using periodicity `rho_{2pi + t} = rho_t`. The integral is `2pi
<f> = 0`. So `dF/dt = -(1/2pi)(-2pi f(rho_t z)) = f(rho_t z)`. At `t = 0` this is `D_M (chi f) =
f`. QED(a).

(b) `(chi f)(rho_t z) = -(1/2pi) int (pi - s) f(rho_{s+t} z) ds`; average over `t`:
`<chi f> = -(1/2pi)^2 int int (pi - s) f(rho_{s+t} z) ds dt = -(1/2pi)^2 int (pi - s) [int
f(rho_{s+t} z) dt] ds`. The inner integral is `2pi <f> = 0`. QED(b).

(c) `|chi f| <= (1/2pi)(int_0^{2pi} |pi - s| ds) ||f||_{C^0} = (1/2pi)(pi^2) ||f||_{C^0} = (pi/2)
||f||_{C^0}`. For the `C^k` bound: in the flow-box coordinates `(M, I, w)` the action `rho_s` fixes
`I, w` and shifts `M`, so every coordinate derivative `d_z` (`z = M, I, w`) commutes with the
pull-back `rho_s^*`; hence `d_z` commutes with `chi`, because `d_z(chi f) = int K(s) d_z(f o
rho_s) ds = int K(s) rho_s^*(d_z f) ds = chi(d_z f)`. Iterating, `D_z^alpha (chi f) = chi(D_z^alpha
f)` and `||chi f||_{C^k} <= (pi/2) ||f||_{C^k}`. No derivative is lost and no `p` or `xi` enters
the operator. QED(c).

(d) The general solution of `D_M chi = f` is `chi f + g`, `D_M g = 0`. In the flow-box `D_M =
d/dM`, so `g = g(I, w)` is a function of the slow variables alone. `<g> = g` (the mean of a
slow-variable function over `M` is itself), so `<chi f + g> = 0` forces `g = 0`. QED(d).

**The small-divisor contrast.** On the mode `e^{i k M}` the operator `D_M` is multiplication by `i
k`, of modulus `|k| >= 1` for nonzero integer `k`; its inverse `chi` is multiplication by `1/(i k)`,
of modulus `1/|k| <= 1`. So the cohomological operator of the **fast action** is bounded below by
`1` and its inverse is bounded by `1`. By contrast, the coboundary operator of the **return map**
`P_0` with rotation `omega`, `f -> f(.-+omega) - f`, is multiplication by `e^{i k omega} - 1`,
which **vanishes** when `k omega in 2pi Z` (in particular when the slow rotation passes through a
resonance, or, in the normalised form, at `omega = 0`). This is the small divisor that the fast
action avoids; the program checks both multipliers (the exact `i k` and the vanishing
`e^{i k omega} - 1` at `omega = 0`).

## 3. The section change `Chi_P` and the barrier `C_P` (conditional on S-return, S-assemble)

Work on `Sigma`. Write the first-return map `P = rho_{sigma(z)} o S`, with `S = rho_{-sigma}^{-1} P`
the near-identity "slow" part (`sigma(z)` the fast advance over the return, a function of `z`; the
exact factorisation is part of S-return). Expand the slow displacement in the weight of `p` and in
the fast phase `M`:

    S = id + rho,        rho = sum_j rho^(j),        rho^(j) = <rho^(j)> + rho^(j)_osc,

with `<rho^(j)_osc> = 0` by definition and `rho^(j)` of weight `j` (weights 6, 8, 10, ... below 12,
then the chain and the later generators; J-weights).

**Generators.** `G^(j) = chi(rho^(j)_osc)` (Lemma 2.1). Each `G^(j)` is zero-mean, `D_M G^(j) =
rho^(j)_osc`, and `||G^(j)||_{C^k} <= (pi/2) ||rho^(j)_osc||_{C^k}` (no loss).

**Section change.** `Chi_P = exp(X_{G^(1)}) o exp(X_{G^(2)}) o ... o exp(X_{G^(m)})`, finitely many
time-1 maps of the Hamiltonian vector fields `X_{G^(j)}` of the section symplectic form.

**Barrier.** `C_P = C(|L|, H_P)`, the formula `C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)` read in the
normal-form coordinates on `Sigma`, where `H_P` is the outer angular momentum in those coordinates.
This is the same object the flow normal form calls `C*`; here it is, by construction, a function of
the normal-form jet of the section map.

**Why `D_M` removes the oscillation.** This is the flow-normal-form scheme of note 183 (1) read at
the **map** level. The leading equation there is `{H_0, G} = Z_osc`, which in the flow-box is
exactly `D_M G = Z_osc` (the fast action's generator), solved by Lemma 2.1 with no small divisor.
The section route uses the same generator for the map's own displacement `rho_osc` in place of the
flow generator, so no Lie-series remainder for the flow is needed; the remainder is the map's
expansion remainder, which S-return supplies directly.

**S-assemble.** That the composition of the finitely many time-1 maps equals a symplectic change
such that `Chi_P^{-1} o P o Chi_P` has slow components free of `M` up to weight `n - 1`, with
remainder of weight `n` and `C^k` bounds, is the standard Poincare normal form of a map, done order
by order with the generators above. **From memory**; not written out here. This is the assembly; the
operator content it uses is Lemma 2.1, proved.

## 4. `C^k` and `xi`-weighted bounds by differentiating the return-map integral equations

**(conditional on S-return, S-xi).** Let `phi_t` be the true flow, `Theta` the `theta`-angle
(increasing), and `T(z)` the first return time, the root of `Theta(phi_T z) = 0 mod 2pi`. Then
`P(z) = phi_{T(z)}(z)`. Differentiating the defining identity,

    dP = dphi_T + X_H(phi_T z) (x) dT,        dT = - dTheta . dphi_T / (dTheta . X_H),

with `dTheta . X_H = dTheta/dt = theta-dot >= c_theta p^3` on the band (Q5 of
second-order-averaging; J-flow). The variational flow `dphi_t` solves the linearised equation; its
slow-block norm over one return is bounded by `exp(l p^3 * t_c)`, with `t_c = O(p^{-3})` the
circuit time and `l p^3` the slow Lipschitz constant (Q7: the fast longitude is not among the `w`),
so the exponential is `O(1)`, **not** `exp(O(p^{-3}))`. Hence the slow block of `dP` is `O(1)` up
to the geometric `xi`-weights. Differentiating `k` times and using the note 185 (3) rate bounds
gives, for the weight-`j` oscillating displacement of the slow components,

    ||rho^(j)_osc||_{C^k} <= C_{j,k} p^j xi^{b(k)},

`xi = 1/(p^2 R)`, with the exponents `b(k)` of note 185 (1): inner entries `O(p^6 xi^3)`, `N, zeta`
`O(p^7 xi^4)`, `xi` `O(p^7 xi^5)`. By Lemma 2.1(c) the primitive does not change the weight:

    ||G^(j)||_{C^k} <= (pi/2) C_{j,k} p^j xi^{b(k)}.

So `Chi_P` moves coordinates by the same `O(p^j xi^{b})`, matching note 185 (1), and every
remainder bound carries the `xi`-weight of its input. **No derivative loss** from the normalisation:
this is the section route's replacement for the flow remainder's S-D0 (`||D0 R||_{C^j} <=
K p^{9 - 3j}` of the definition leaf), which loses `p^3` per derivative. Here the `C^k` norm of
`Chi_P`'s displacement is `O(p^j xi^b)` with the same `j` for all `k`, because Lemma 2.1(c) is loss
free.

**Named steps.** S-return: the map `P` exists, is smooth, factorises as `rho_sigma o S`, and its
oscillating displacement expands as above with the `C^k xi`-bounds. S-xi: the `xi`-weighted a
priori bounds (the exponents and the `d`-free constants), from note 185 (1), (3). Both are read
from J-flow.

## 5. The physical ripple and the generic displacement (conditional on S-return)

`C_old` is the physical `C = C(|L|, H_phys)`; `C_P = C(|L|, H_P)`. Since `|L|` is conserved and
kept by `Chi_P`, and `C(H) = (M - rho^2 H^2)/(2 rho H)` at fixed `M = |L|^2 - 1`,

    C_old - C_P = C(H_phys) - C(H_P) = - (rho + C/H)(H_phys - H_P) + (H_phys - H_P)^2 M / (2 rho
                  H^2 (H + (H_phys - H_P)))                          (exact; definition leaf (4.1)).

The displacement `delta H = H_phys - H_P = {H, G^{(1)}} + O(G^{(2)}) = - R_m G^{(1)}/rho + ...`
is `O(p^6)` at leading order (the generator `G^{(1)}` has weight 6; J-weights). The linear factor
`rho + C/H = rho (1 + O(p^2))` is `O(1)`. Hence

    C_old - C_P = O(p^6)     (generic, i.e. between the sections).

**At the sections** the leading displacement is generated by the circular quadrupole `G^{(1)} =
G_6 = (3/8) P0 (A0 sin 2lam - B0 cos 2lam)`, whose amplitude at a section carries the factor `c =
k.m = O(p)` (the section has `q.N = -c cos lam`, so every torque component is `c` times the
off-section one). This gives `delta H = O(p^7)` at the sections, with the leading `cos 2lam`
coefficient

    (3/4) P0 c = (3/4) gamma p^6 W^3 * sigma p = (3 nu sqrt K/8) W^3 p^7,     a0 sigma = 3 nu/8,

using `P0 = gamma p^6 W^3`, `c = sigma p`, `a0 = 3 gamma/(4 sqrt K)`. This is exactly the ripple
`C_old - C_new = (3 nu sqrt K/8) W^3 p^7 cos 2lam (1 + O(p)) + O(p^8)` of
[r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md) (3.3), (5.1), obtained here as the
displacement of `Chi_P` rather than as the zero-mean primitive of `dC/dt`. The scalar algebra
(`P0`, `c`, `a0 sigma`, the passage `p^6 * p = p^7`, and the exact `C(H+t)` identity) is checked in
the program; the section evaluation (that the quadrupole is the leading generator and carries the
factor `c`) is the join J-weights and the ripple coefficient of the
[exact-section-ripple](h4-k4-cnew-exact-section-ripple.totum.py) leaf.

**In `v = (C - sigma p)/p^2`.** `v_old - v_P = (C_old - C_P)/p^2 = O(p^5)` at sections and
`O(p^4)` between, matching section-shift (6.1). The pullback to physical `v` is at section times
only, with cost `O(p^5)` (the `h4-k4-cnew-h4-pullback` route B). Because `C_P` is loss-free
(section 4), **no `D0 R` derivative loss is incurred by `C_P` itself**.

## 6. Uniqueness and `C_P = C*`

**Lemma 6.1.** Suppose `f` is label-natural and zero-mean; then `chi f` is label-natural, and the
zero-mean normalising generator at each order is unique. Hence `Chi_P` and `C_P` are well defined.

*Proof.* Uniqueness is Lemma 2.1(d) at each order: the zero-mean solution of `D_M chi = f` is
unique. Label-naturality: if `f o S = f` for the labelling involution `S` (which fixes `M`, hence
`D_M` and the mean over `M`), then `D_M(chi f o S) = (D_M chi f) o S = f o S = f = D_M chi f`, so
`chi f o S - chi f` is killed by `D_M`; by (d)'s argument it is a constant, and zero mean makes it
`0`. So `chi f o S = chi f`. By induction over the finitely many orders, `Chi_P` is `S`-equivariant
and `C_P` is label-natural. QED. (This is the S-nat content of the covariance leaf, proved here from
Lemma 2.1.)

**Lemma 6.2 (`C_P = C*`).** If the flow normal form of note 183 (1) is also constructed, with
barrier `C*`, then `C_P = C*` on their common domain.

*Proof.* The normal form of a map is unique modulo its centraliser (J-uniqueness, standard Poincare
normal form). Both the flow normal form and the section normal form are zero-mean normalisations of
the same dynamics, and Lemma 6.1 pins the zero-mean representative; their barriers are the same
function of the normal-form jet. Hence `C_P = C*`. QED. This is the a posteriori identification;
the H3/H4 proof of the section route does **not** use it, and runs entirely on `Sigma`.

## 7. What this supplies to H3 and H4

- The barrier is `C_P = C(|L|, H_P)`, exact, with `dC_P = -(rho + C_P/H_P) dH_P` exactly (definition
  leaf (4.1) at fixed `|L|`); its rows are the circuit integrals of the section map, and its `D0`
  is `p^4[T + O(p)]` with `T = Lambda X Y1` on the graph (the rows of `r3-k4-cnew-rows`, used as a
  hypothesis by the monotone leaf).
- The normalisation is loss-free (Lemma 2.1(c), section 4), so `C_P` avoids the flow route's S-D0;
  the only derivative costs are the geometric `xi`-weights of note 185 (1).
- The pullback to physical `C_old` is at section times only, cost `O(p^5)` in `v` (section 5), so
  H4/H5 may run in the section coordinates and pass to `v_old` at the two traverse ends.
- The operator core (Lemma 2.1) discharges the S-sec operator content of
  [h4-k4-cnew-map-covariance-sign](h4-k4-cnew-map-covariance-sign.md); the assembly it names is
  S-assemble here.

## 8. What remains (strictly smaller statements)

1. **S-return.** The first-return map `P` exists, is smooth, and expands in the fast phase and in
   `p`, with the `C^k` and `xi`-weighted bounds of section 4, on a safe prefix. This is the
   dynamical input; it is the map-level analogue of the flow normal form's S-lie, and is the one
   genuinely new obligation of the section route. Read from J-flow (note 185).
2. **S-assemble.** The finitely many time-1 maps compose to a symplectic section change conjugating
   `P` to its normal form. Standard Poincare normal form; from memory, not written out.
3. **S-xi.** The `xi`-weighted exponents and `d`-free constants of note 185 (1), (3). Read.
4. **J-flow, J-weights, J-uniqueness.** Named above. J-uniqueness is used only for `C_P = C*`
   (section 6), which the H3/H4 proof does not need.

None of 1 to 3 is an artefact of this leaf: S-return is the same dynamics obligation the flow route
carries as S-lie/S-H; S-xi is note 185; S-assemble is standard. What the section route **adds**, and
what is proved here, is Lemma 2.1: the fast action's cohomology is solvable with a unit `C^k` bound
and no small divisor, and its zero-mean solution is unique.

## Checks

`uv run totum three_bodies/leaves/h4-k4-cnew-section-cohomology.totum.py`: "not finished (17
theorems; resting 5 on sorry, 4 on assumptions)". `--sorries` on it lists exactly **S-return,
S-assemble, S-xi, J-flow, J-uniqueness**, and nothing else. `uv run ruff check` and `ruff format
--check` pass on the program. `--sorries` on `general_theorem.totum.py` was **not run**: this leaf
edits no file that program imports. The full test suite was not run, as instructed.
