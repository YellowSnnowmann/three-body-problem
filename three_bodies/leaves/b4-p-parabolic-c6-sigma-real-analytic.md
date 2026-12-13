# b4-p-parabolic-c6. `v*` is real-analytic on the section (revised)

Group p-parabolic (node P, node P2, core c3-p2, strategy C(iv)). Kind: source import plus a
field-analyticity step (modulo the standard Kepler join J-KEPLER) and a proved reduced case.
Residuals of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 8 covered: `p-parabolic-r75` (the BFM Corollary 2.11
analytic clause), `p-parabolic-r76` (J2, the analytic field and its order table), `p-parabolic-r77`
(J3, the Poincare map between sections). The lemma is the named sorry `AN` of
[p2](p2-equality-is-stable-manifold.md): `v*` is real-analytic on the section.
Files: this note and
[`b4-p-parabolic-c6-sigma-real-analytic.chem.py`](b4-p-parabolic-c6-sigma-real-analytic.chem.py).

**Status: proved-conditional.** One named sorry: `r75`, the analyticity of the local stable
manifold of the parabolic periodic orbit `N` (BFM Corollary 2.11). Everything else is proved here
or is a listed join (H16 the hypothesis; `J4`, `J-KEPLER`, `J-BFM-K3` read joins). What is new
against both the source leaf
[c3-p2-s3-l1](c3-p2-s3-l1-sigma-real-analytic.md) and the previous attempt at this leaf:

1. **`r76` is proved, with no sorry** (Section 3). The field in the blown-up variables is
   real-analytic at `x = 0` because the interaction is analytic by the Legendre expansion and the
   inner position `q(b, theta)` is analytic in the slow data `b` and the phase `theta` through the
   **analytic Kepler circle action** (the source's section 2 device, upgraded from smooth to
   analytic), not through a periapsis-frame mean anomaly. The periapsis frame degenerates at
   circular inner orbits (`A = 0`): `q` has no limit there and is not analytic in the periapsis
   elements (Section 3, counterexample), so the earlier version of this leaf, which used that
   frame, was wrong at `A = 0`. The circle-action phase repairs it; circular orbits are ordinary
   periodic orbits of the Kepler flow, not singular (p2 section 5.2). The previous attempt proved
   `r76` only on a sorry `J-FLOW` (the analytic flow of the full three-body field). The general
   `J-FLOW` is **not used**; the only flow input is the standard analyticity of the two-body
   Kepler flow in `(t, state)`, a join J-KEPLER (Section 0).
2. **The conclusion does not need `r77` or the analytic flow theorem** (Section 4). The lemma
   asks for *some* `S0' >= S0`. Taking `S0' = S1 = max(S0, 4 rho^(2))` puts the whole range inside
   the disk of the BFM parametrisation, and the open-closed argument uses only the `K`-graph and
   H16 (c). The section-to-section Poincare map `r77` is needed **only** to lower `S0'` to `S0`,
   which the lemma does not ask. So `r77` and its input drop out, and with them the whole
   `J-FLOW` sorry of the previous attempt.
3. **The reduced case of `r75` is proved** (Section 5). Freeze the slow data and drop the
   `theta`-dependence: the stable graph is analytic by an explicit contraction (Banach fixed
   point on `|x| <= rho`). The resonance ratio `c/a = 2` is computed exactly and the analytic
   class removes the non-analytic homogeneous branch. This discharges `r75` on the abelian part
   and pins the remaining gap to the coupling (Section 6).

Net: the conclusion `v*` real-analytic on `D° x (S1, infinity)` rests on the **single** named
sorry `r75`, down from the previous attempt's two (`r75` and `J-FLOW`), under H16, the read-only
topological join `J4`, the standard Kepler-flow join `J-KEPLER`, and the BFM read join
`J-BFM-K3`. `strict_closed = false`: `r75` is open, `J4` and `J-BFM-K3` are read joins, and H16
is a hand proof under review.

## 0. Joins by reading, and sources

- **BFM = Baldoma, Fontich, Martin, arXiv 1603.02533v1, "Invariant manifolds of parabolic fixed
  points (I)".** I did **not** open BFM. The statement of Corollary 2.11 (with its analytic
  clause), Theorem 2.10, Corollary 2.9 and Section 9 is taken from
  [c3-p2-s3-l1](c3-p2-s3-l1-sigma-real-analytic.md) section 3, which read them. Its proof, and
  the companion BFM II on which `K<=` and the analyticity of `K<=` rest, are **not read** by
  anyone here. This is the load-bearing open step (`r75`). The only other use of BFM is the
  Section 9 contraction recorded as `J-BFM-K3`.
- **GMPS = Guardia, Martin, Paradela, Seara, arXiv 2207.14351.** Quoted through the source leaf,
  **not read** by me. Nothing rests on it.
- **Note 16** (`../notes/16-b-radial-graph.md`), sections 1 and 2: **read** in this worktree
  (H16). It is a hand proof under review. The rest is as the source reports it.
- [p2](p2-equality-is-stable-manifold.md) sections 0 to 6: **read.** Theorems A, B, C1, the
  blow-up algebra, `v*` and `Sigma`. Its section 5.2 states the Kepler circle action `Psi` is
  smooth and free where the spin `s != 0`, and that **circular orbits (`A = 0`) are not
  singular**. I use that device; it is the one that makes the field analytic in the slow data
  (Section 3).
- [c3-p2-s3-l1](c3-p2-s3-l1-sigma-real-analytic.md): **read in full.** Source of `r75` to `r77`.
  Its section 2 upgrades p2's smooth circle action to **analytic** (`Phi^t` real-analytic in
  `(t, state)`, `nu(H)` analytic, an analytic local section), giving `(b, theta)` as analytic
  coordinates. That is the step this leaf uses for Lemma 3.2.
- [b4-p-parabolic-b1](b4-p-parabolic-b1-stable-manifold-and-integral-structure.md) sections 1, 3:
  **read.** Its Theorem K is the obstruction quoted in Section 6.
- Kepler's equation and the ellipse parametrisation: standard. Its monotonicity on the elliptic
  part is **checked here**; the analyticity of the circle action is the standard join J-KEPLER.
- McGehee 1973: **not read** (title only). Nothing rests on it.

Hand joins that no program checks:

- **(J-H16)** Note 16 is the hypothesis of the lemma ("On H16"). Its section 6 uniform-inner-family
  clause is the open flag; the source leaf asks for review.
- **(J4)** `D°`, the interior of the compact family, is a finite union of connected open sets, so
  `D° x (S1, infinity)` has one component over each component of `D°`. Used only in Step 5.4 of
  the source (meeting every component). A read-only topological fact about the family, not a gap
  in the analytic argument.
- **(J-KEPLER)** The inner Kepler flow is real-analytic in `(t, state)` on negative-energy,
  noncollision states, its frequency `nu(H)` is analytic for `H < 0`, and an analytic local
  section exists over the compact family. Hence `(b, theta) -> inner state` and `q(b, theta)`
  are real-analytic, including at circular orbits `A = 0`. This is the upgrade of p2 section 5.2
  (smooth) written out in c3-p2-s3-l1 section 2; it is standard, not checked in chemlean. It is
  **not** the general `J-FLOW` of the full three-body field, which stays unused.
- **(J-BFM-K3)** The assembly (Section 7) uses BFM Section 9's contraction in the space `Z_k`
  and the Cauchy estimates on the complex strip (`K3` in c3-p2-s3-l1 section 3). That note
  carries it as part of its `J-BFM`. It is listed here separately so it is not adopted silently;
  it is read through the source, not proved, and is subsumed by `r75`.
- **(J-BFM, `r75`)** The BFM Corollary 2.11 analytic clause. Named sorry.

`J-FLOW` of the previous attempt is **not** a join here: `r76` is proved without it and the
conclusion does not use `r77`.

The program checks: the blow-up, the theta-time leading terms, the shear cancellation, the
completeness of the order table, the BFM constants, the resonance ratio `c/a = 2`, the first rung
as the resonance mean condition, the model problem and the integrating-factor step of the reduced
proof, the monotonicity of Kepler's equation on the elliptic part, the failure of the
periapsis-frame route at `A = 0` (two explicit limits), the dimension count, the diffeomorphism
count and the transport bound. The analyticity of `q` in `(b, theta)` itself is not a program
check: it is the standard Kepler-circle-action join J-KEPLER. No float run is used; every
constant is exact.

## 1. The lemma, and the corrected statement

The lemma as posed (source section 1): on H16, `v*` is real-analytic on `D° x (S0', infinity)`,
where `D` is the compact family of H16 and `D°` its interior; in theta-time the field has the BFM
shape (`N = M = 4`, `A_p = 4a > b_p = a`) after an analytic shear that kills the direction
drift; it is not analytic at `x = 0` (a clause this leaf does **not** prove; see the scope
paragraph below). This discharges the named sorry `AN` of p2, so
`Sigma = {v = v*}` is a real-analytic hypersurface of the section.

Corrections kept from the source: the phase must be the time (the circles of `N` are periodic
orbits, not fixed points); analyticity is on the interior `D°`; the BFM radius gives the direct
range `S >= S1 = max(S0, 4 rho^(2))` and the transport of the source's section 6 covers
`S0 <= S < S1`. Corrections of this leaf: the source's remark "not analytic at `x = 0`" is
**not needed and not established** (Section 6 of the previous attempt), and the transport is
**not** part of the conclusion (Section 4).

**Scope against the lemma as literally posed.** The lemma's text also contains the clause "it is
not analytic at `x = 0`". This leaf does **not** prove that clause, and makes no claim about the
behaviour at `x = 0` (BFM give only `C^1` there, and Gevrey in special cases). The leaf proves the
corrected statement `AN` of the source, which drops the clause; so it covers `AN`, not the lemma's
literal wording. This is a scope statement, not a gap in the analytic argument: the section has
`x = S^(-1/2) > 0`, and the conclusion is only about `S > S0'`.

## 2. The field, the blow-up, and the BFM shape

Planar, masses positive, `G = 1`, `K = 1` in p2 notation (kept as a letter). Jacobi coordinates:
inner `(q, u)`, outer `(Y, V)`, `R = |Y|`, `e = Y/R`, `h = Y x V`. Blow up: `x = R^(-1/2)`,
`y = R^(1/2) R'`. The program checks `x' = -x^4 y / 2` (chain rule: `dx/dR = -x^3/2`, `R' = x y`).

The outer equation is `f Y'' = -K Y/R^3 + W`, `W` the multipole correction. The interaction
`1/|Y + alpha q| = x^2 / |e + alpha x^2 q|`; its leading inner-dependent term is the quadrupole,
`O(r^2/R^3) = O(x^6)` in the potential and `O(x^8)` in `W`. So

    x' = -x^4 y / 2,   y' = x^3 (y^2/2 - K + h^2 x^2) + O(x^7),
    phi' = h x^4 + O(x^5),   (b, h)' = O(x^6),   theta' = nu + O(x^6),

with `b = (s, A)` the inner Kepler data — the inner spin `s` (bounded away from 0) and the Laplace
vector `A` (the eccentricity vector; `A = 0` on circular orbits) — `phi` the angle of `e`, `theta`
the circle-action phase of section 3. Note that `A` is used as a **vector**; its direction
`arg(A)` is never used, because it does not exist at `A = 0`.

**Theta-time.** Divide by `theta' = nu + O(x^6)`, `nu >= nu0 > 0`. Put `eta = y - y0`,
`y0^2 = 2K`, `a = y0/(2 nu)`, `c = y0/nu`. The program checks

    x' = -a x^4 - x^4 eta/(2 nu) + O(x^5),   eta' = c x^3 eta + (c5 x^5) + O(x^3 eta^2, x^7).

So the `x`-lead has degree 4 (`N = 4`), the `eta`-lead has degree 4 (`M = 4`), and every other
component has degree `>= 5`. "Degree" is the weighted degree with `x` and each transverse
variable of weight 1, so `x^3 eta` has degree 4.

**The shear.** The direction angle drifts at degree 4 (`phi' = h x^4`), so `q(x, 0) != 0` and the
stable curve would not be tangent to the `x`-axis. The analytic change `psi = phi + 2 h x / y`
repairs it: the program checks `h x^4 + 2 h x' / y = 0` with `x' = -x^4 y/2`, and what is left,
`2 x (h' y - h y')/y^2`, has degree `>= 5`. Now `w' = (psi, h, b)' = O(5)` and `q(x, 0) = 0`.

## 3. `r76`, proved: the field is real-analytic and the order table is complete

**Lemma 3.1 (multipole analyticity).** Let `c = alpha q` with `|c| <= a` on the compact family.
For `|x^2 c| <= 1/2`, `1/|Y + c| = x^2 / |e + x^2 c|` is real-analytic in `(x^2, e, q)`: the
Legendre expansion `1/|e + z| = sum_k |z|^k P_k(e . z / |z|)` converges uniformly for `|z| <= 1/2`
and each `P_k` is a polynomial. So the interaction is analytic in `(x, q)`.

**Lemma 3.2 (the inner position is analytic in the circle-action coordinates).** The inner
relative position is `q = q(b, theta)`. The pair `(b, theta)` are the analytic coordinates of the
source's section 2: the Kepler flow `Phi^t` on negative-energy, noncollision states is
real-analytic in `(t, state)`, its frequency `nu(H) = (-2H)^(3/2)/kappa` is analytic for `H < 0`,
so `Psi^theta(y) = Phi^(theta / nu(H(y)))(y)` is an analytic circle action, free where the inner
spin `s != 0` (bounded away from 0 on the family). Over a compact piece of the family choose an
analytic local section `sigma` transverse to the orbits; then `(b, theta) -> Psi^theta(sigma(b))`
is analytic, and `q`, its first component, is real-analytic in `(b, theta)`. **Circular inner
orbits `A = 0` are included:** they are ordinary periodic orbits of the Kepler flow with period
`2 pi / nu > 0`, not fixed points, and the circle action is free at them because `s != 0`. No
Delaunay variable and no periapsis frame is used. (Join J-KEPLER; standard.)

**Why the periapsis frame does not work (the error this repair removes).** On an ellipse the
periapsis-frame formula is `q = (a0 (cos E - e), a0 sqrt(1 - e^2) sin E)` with Kepler's equation
`M = E - e sin E`, so `dM/dE = 1 - e cos E >= 1 - e > 0` for `e < 1` (program). By the implicit
function theorem `E` is analytic in `(M, e)`, and `q` is analytic in `(e, M)` **in a fixed
periapsis frame**. But the frame angle `w = arg(A)` is not a function of the eccentricity vector
`A` at `A = 0`: with `theta = M` held at `pi/2`, letting `A -> 0` along `w = 0` gives
`q -> R(0)(0, 1) = (0, 1)`, while along `w = pi/2` gives `q -> R(pi/2)(0, 1) = (-1, 0)` (program
counterexample). So `q` has no limit, hence is neither continuous nor analytic, in the periapsis
elements at `e = 0`. The family admits `e = 0`: H16 bounds the energy and the inner spin `s`
away from 0, which keeps `e` away from 1 but **not** from 0. So the periapsis route cannot prove
analyticity in `b`, and the circle action of Lemma 3.2 is used instead. This is exactly why p2
section 5.2 says circular orbits are not singular.

**Lemma 3.3 (the field is analytic at `x = 0`).** Each component of the theta-time field is
analytic in `(x, eta, w, theta)` near `x = 0`:

- `x' = -x^4 y/2` is polynomial; after dividing by `theta'` it stays analytic;
- `y' = x^3(y^2/2 - K + h^2 x^2) + x^(-1) W` with `x^(-1) W = O(x^7)` analytic in `x^2`
  (Lemma 3.1) and `q` analytic in `(b, theta)` (Lemma 3.2, circle action);
- `phi' = h x^4 + O(x^5)`, `(b, h)' = O(x^6)`, `theta' = nu + O(x^6)`: analytic by Lemmas 3.1
  and 3.2.

Here `w = (psi, h, b)` are the circle-action coordinates, in which `q` is analytic (Lemma 3.2).
Dividing by `theta' = nu + O(x^6)` with `nu >= nu0 > 0` is analytic division by a nonvanishing
analytic function. QED (modulo the standard join J-KEPLER).

**Lemma 3.4 (the order table is complete).** In the un-sheared field the degree-4 terms are
exactly

    x-lead: -a x^4;   eta-lead: c x^3 eta;   phi: h x^4.

*Proof.* By Lemma 3.1 the interaction enters the outer radial equation only through `W = O(x^8)`,
hence `y'` at `O(x^7)`. The outer Kepler part `x^3(y^2/2 - K + h^2 x^2)` contributes the `x`-lead,
the `eta`-lead and the degree-5 terms `x^5 h^2`, `x^3 eta^2`. The inner elements move at `O(x^6)`,
so no `x^3 (w - w0)` term survives at degree 4; the only linear-in-`w` degree-4 term is the
`eta`-lead, whose coefficient depends on the base point through `nu(b0)`. The direction drifts at
`h x^4`, degree 4. Nothing else has degree `< 5`. QED

After the shear the `phi` term is removed, so the sheared field has `q(x, 0) = 0` and its only
degree-4 terms are the `x`-lead and the `eta`-lead — the BFM form. **`r76` is proved** (the
program's `r76_...` theorem, no sorry; it rests on the standard Kepler join J-KEPLER for the
analyticity of `q`). The program checks the integer degrees in a dictionary; the **completeness**
of the table is the argument of Lemma 3.4, not that dictionary check. This is stronger than the
source, which held `r76` as a hand join on `J-FLOW`; the field's analyticity needs no general
flow theorem, only the explicit two-body Kepler flow (J-KEPLER) and the Legendre expansion.

## 4. The conclusion needs only `r75`

The source's corrected statement asks for *some* `S0' >= S0`. Its section 5 proves analyticity on
`D° x (S1, infinity)`, `S1 = max(S0, 4 rho^(2))`, using (i) the BFM parametrisation `K` of the
local stable manifold, (ii) Lemma 4.1 (the `K`-image is a graph over the section data; the
Jacobian is `Id + O(rho)`; the program checks the `7 = 7` count), and (iii) H16 (c) for
uniqueness of `v*`. Its section 6 (the section-to-section Poincare map) is used **only** to lower
`S0'` from `S1` to `S0`. The lemma does not ask for that. So:

- **`r77` is not needed.** Take `S0' = S1`; the whole range lies in the BFM disk `x < rho/2`.
- **The general analytic flow theorem is not needed.** The BFM construction bounds `K` directly
  from the field's jets; no integration of the full flow is used. `r76` supplies the analyticity
  of the field, and it is proved in Section 3 without any general flow theorem; its only flow
  input is the explicit two-body Kepler flow (join J-KEPLER).

The previous attempt carried a single sorry `J-FLOW` "the flow of an analytic field is analytic",
used by both `r76` and `r77`. Both uses are removed: `r76` by Section 3, `r77` by dropping it from
the conclusion. The transport bound `(2/3)(S2^(3/2) - S^(3/2))` is still checked in the program
for the record, but it is not used.

## 5. `r75`, reduced case, proved: the theta-independent stable graph is analytic

Freeze the slow data `w` and drop the `theta`-dependence. The reduced theta-time field is planar
and analytic:
`x' = -a x^4 (1 + x s(x, eta))`, `eta' = c x^3 eta + x^5 r(x, eta)`, with `a > 0`, `c = 2a`
(program: `c/a = 2`), `s, r` analytic. The linearisation at the origin is nilpotent (all leading
terms have degree `>= 3`), with `x` the contracting direction.

**The invariance equation.** For a graph `eta = eta(x)`,
`d eta/dx = eta'/x' = -(c/a) eta/x + Phi(x, eta)`, where
`Phi = 2 eta s (1 + x s)^(-1) - (x/a) r (1 + x s)^(-1)`. The first two terms of the quotient are
`-(c/a) eta/x + 2 eta s(x, eta) + ...`, and `eta/x · x = eta` is analytic, so **`Phi` is analytic
on a neighbourhood of `(0, 0)`** and `Phi(x, 0) = phi1 x + O(x^2)`, `phi1 = -r(x,0)/a|_{x=0}`.
Writing `Phi(x, eta) = phi(x) + eta Psi(x, eta)` with `phi(x) = phi1 x + O(x^2)`:

    d eta/dx = -2 eta/x + phi(x) + eta Psi(x, eta).                       (*)

**The resonance.** The indicial exponent of `(*)` is `-c/a = -2`, a negative integer. The
homogeneous branch `C x^(-2)` is not analytic; the analytic branch is what is wanted. The formal
series `eta = sum_{k>=2} a_k x^k` obeys `(k + 2) a_k = [x^(k-1)](phi + eta Psi)`, a triangular
recursion with **nonzero denominators `k + 2 >= 4`**, so it is unique. The condition that makes
this work is exactly `c/a = 2 > -1`, which is BFM's `A_p > b_p` (`A_p = N a = 4a > a = b_p`)
read on this field. The first rung is `a_2 = -c5/(4a) = -h^2/(2 y0)` (program: the first rung is
the resonance mean condition `4 a A = -c5`), matching the exact outer parabolic energy
`y^2 = y0^2 - h^2 x^2`. This is a check of `r75`'s content, independent of BFM.

**Convergence (the contraction).** Substitute `eta = x^2 u`. Then
`u' = -4 u/x + Phi(x, x^2 u)/x^2 = (-4 u + phi1)/x + G(x, u)`, `G` analytic. The integrating
factor `x^4` gives `(x^4 u)' = phi1 x^3 + x^4 G(x, u)` (program: exact), hence

    u = T(u) := phi1/4 + x^(-4) int_0^x t^4 G(t, u(t)) dt.                (**)

`T` maps the closed ball `B_r = {u analytic on |x| <= rho : sup |u - phi1/4| <= r}` into itself
and is a contraction for small `rho`: the second term has sup norm at most `(rho/5) sup |G|`
because `x^(-4) int_0^x t^4 dt = x/5` exactly (program), and `G` is bounded and Lipschitz on
`B_r`, so the multiplier `rho/5` makes both the ball-mapping and the contraction hold once `rho`
is small. Banach's fixed point theorem gives a unique analytic `u` on `|x| <= rho`, so
`eta = x^2 u` is the analytic stable graph. The analytic class removes the `x^(-2)` branch
automatically, so the resonance creates no log term. **QED.** The program's
`the_reduced_theta_independent_stable_graph_is_analytic` checks the algebra (resonance ratio,
first rung, model problem, integrating factor); no sorry.

## 6. `r75`, what remains: the coupled analyticity (one named sorry)

The reduced proof does not cover the full system.

1. **The `theta`-dependence.** By Lemma 3.2, `q = q(b, theta)` depends on the phase, so the
   multipole `W = O(x^8)` does too. It enters `eta'` at `O(x^7)`, so the *phase* first bites at
   order 7; the theta-independent model of Section 5 is what remains once it is dropped.
2. **The slow drift.** `w = (psi, h, b)` moves at `O(x^5)` along the ascent, the same order as
   the neighbours of the leading `eta`-correction, so freezing `w` changes the graph already at
   order 5. So the stable manifold is not a graph over `x` alone; it is `eta = eta(x, w, theta)`,
   dimension `1 + 5 + 1 = 7` (program), and the invariance
   equation is a first-order transport equation
   `(d/d theta + x' d/dx + w' . d/dw) eta = N(x, eta, w, theta)` with a singular weight at
   `x = 0`.

This is exactly the theorem BFM prove: the local stable manifold of the parabolic periodic orbit
`N` is analytic, `K = K(x', t, lambda)`. The needed statement, as read in the source leaf, is BFM
Corollary 2.11 with `A_p > b_p`; the hypotheses were checked for this field (Section 3 of the
source and the program: `A_p = 4a > b_p = a`, `B_q = 0`, `q(x, 0) = 0`, the field analytic by
`r76`). Its proof, and the companion BFM II on which `K<=` and its analyticity rest, are **not
read**. That is the one named sorry.

**Why this is the irreducible input.** [b4-p-parabolic-b1](b4-p-parabolic-b1-stable-manifold-and-integral-structure.md)
Theorem K shows that the *structural* route (the read-out of `v*` from the finite-time shooting
roots, p2 section 6) has an exact ceiling: its exponent ledger proves `C^1` and `C^2` and provably
fails from `C^3`, because the phase term at the `(k+1)`-st variation grows like `T^(k-1)`, which is
`o(T^2)` only for `k <= 2`. So no amount of H16-structure gives real-analyticity: an independent
analytic input is required. Section 5 shows that input is not needed on the abelian part; the
coupling of item (1) and item (2) is exactly what it buys.

What is **not** claimed: no proof of the BFM analytic clause; the `x = 0` question (Gevrey) is
not touched — the definability route needs only compact boxes of positive `x`, and BFM's `K` is
analytic in `x'` through `x' = 0` anyway.

## 7. Assembly

Given H16, `r76` (Section 3) and the BFM analytic clause `r75` (Section 6):

1. `K` is a graph over the section data (source Lemma 4.1; the Jacobian is `Id + O(rho)`, using
   the BFM Section 9 Cauchy estimates, join `J-BFM-K3`; program's `7 = 7` count), so
   `v^K(d, S) = S^(-1/2) y^K` is analytic on an open set `U` of `(d, S)`.
2. Every `K`-point over `D°` with `S > S1` is an unresolved shot: `x` decreases, `R' = x y > 0`,
   `R R'^2 = y0^2 + O(x^2)`, and the inner state stays in the family by H16 (a); so by H16 (c),
   `v^K = v*` there.
3. `U` is open (item 1), closed in `D° x (S1, infinity)` (compactness of the parameters plus
   H16), and meets every component of `D°` (J4). So `U = D° x (S1, infinity)` and `v* = v^K` is
   analytic there.

Hence `v*` is real-analytic on `D° x (S1, infinity)`, `Sigma = {v = v*}` is a real-analytic
hypersurface of the section, and `AN` of p2 is discharged conditionally on H16, `J4`, `J-KEPLER`,
`J-BFM-K3` and `r75`. The statement with `S0' = S1` is what the lemma asks; the sharp threshold
`S0' = S0` would need the transport `r77` and the general analytic flow theorem, and is not
claimed.

## 8. Residual ledger and what is not claimed

| Residual | What is settled | Status |
| --- | --- | --- |
| `p-parabolic-r76` (J2) | field real-analytic at `x = 0`, order table complete (Section 3) | **proved** (no sorry; join J-KEPLER) |
| `p-parabolic-r77` (J3) | not needed for the conclusion; the transport bound is checked | **dropped** (optional) |
| `p-parabolic-r75` (BFM) | reduced case proved (Section 5); hypotheses checked; coupling = BFM | open (one named sorry) |

Not claimed:

- No proof of the BFM analytic clause; its proof and BFM II are unread. `r75` is open. The BFM
  Section 9 contraction and Cauchy estimates (`J-BFM-K3`) are read through the source, not proved.
- The clause "not analytic at `x = 0`" is not proved and not claimed; the leaf covers the
  corrected statement `AN`, which drops it (Section 1).
- The sharp threshold `S0' = S0` (needs `r77` and the general analytic flow theorem) is not
  claimed.
- H16 is a hand proof under review; `J4` is a read-only topological join; `J-KEPLER` is the
  standard Kepler-flow analyticity, not checked in chemlean.
- The analyticity is on `D°`, the interior of the family, not a neighbourhood of the closed `D`.
- Nothing here says a rational start avoids `Sigma`; that is the arithmetic question (T3).
- `strict_closed = false`.

## 9. Checks

```sh
uv run chemlean three_bodies/leaves/b4-p-parabolic-c6-sigma-real-analytic.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-p-parabolic-c6-sigma-real-analytic.chem.py
```

The first prints

    b4-p-parabolic-c6: exact algebra checked (blow-up, theta-time BFM shape, the shear, the
    complete order table, the BFM constants A_p = 4a > b_p = a, the resonance ratio c/a = 2,
    the first rung eta = -h^2 x^2/(2 y0) as the resonance mean condition, the reduced
    theta-independent analytic stable graph, the Kepler monotonicity and the periapsis-frame
    counterexample (q analytic only via the standard circle-action join J-KEPLER), the
    dimension count, the diffeomorphism count, the transport bound); r76 (analytic field)
    rests on J-KEPLER and the Legendre expansion; the conclusion v* real-analytic on
    D° x (S1, infinity) rests on the single named sorry r75 (BFM analytic clause) and needs
    neither r77 nor the general analytic flow theorem
    ...: not finished (21 theorems; resting 2 on sorry, 16 on assumptions)

`--sorries` lists exactly **one** named step, `bfm_corollary_2_11_with_its_analytic_clause_applies_to_the_theta_time_field`
(`r75`), waited on by `b4_p_parabolic_c6_sigma_real_analytic`. The 16 "assumptions" are the
`given` hypotheses of the scalar checks, not gaps. `ruff check` and `ruff format --check` pass. No
float run is used; every constant is exact.

The leaf was not independently checked by a second agent. Under the strict rule it is **not
closed**: `r75` is open, `J-KEPLER` and `J4` are read joins, `J-BFM-K3` is read through the
source, and H16 is under review.
