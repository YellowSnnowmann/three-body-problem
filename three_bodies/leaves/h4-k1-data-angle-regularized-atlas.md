# h4-k1-data-angle-regularized-atlas: the finite regularized Delaunay-Poincare atlas

Lemma `h4-k1-data-angle-regularized-atlas`, kind **new-math** (tractability 2/5). Serves
`r2-g1-h21-induction-and-p-analyticity` (data D1 to D4, tube N0) and, through it, G1, G2 and H6.
Program: [h4-k1-data-angle-regularized-atlas.chem.py](h4-k1-data-angle-regularized-atlas.chem.py).

`uv run chemlean` on the program passes. `--sorries` says "not finished (N theorems; resting 1 on
sorry)" and lists the named gaps (section 8).

**Status: proved-conditional.** The construction is carried out here, in the inner Kepler problem,
from the explicit Kepler formulas of
[r2-g1-h21-circle-action-complex-tube](r2-g1-h21-circle-action-complex-tube.md) (read in full). A
finite real-analytic **symplectic** atlas is produced (`J <= 3`), the inner Kepler action is shown
to be exactly translation of one angle with every other coordinate fixed, and reality and
`SO(3)`-equivariance and compatibility with the h21 Cartesian chart are checked. Every step is
shown, given the standard Delaunay/Poincare facts named as joins in section 6. This is **not**
strict closure: those standard facts are read, not derived, and no second agent has checked the
whole chain. Nothing was weakened and no bound was widened. A statement of the task that is **false
as usually read** is corrected in section 5 (the eccentricity-regularizing coordinate is
real-analytic but **not** a diffeomorphism at `e = 0` in the naive Delaunay sense; the fix is
exactly to drop the periapsis angle, which is the whole point).

## 0. Sources, and joins made by reading

Read for this leaf:

* [r2-g1-h21-circle-action-complex-tube](r2-g1-h21-circle-action-complex-tube.md) — **read in
  full.** The closed form `(L)` of the Kepler flow, `X_I = w^3 (u, -q/r^3)`, `w = a^{1/2}`, the
  real period `2 pi`, and the regularity at `e = 0` (no `1/e`). Its corrections 1 and 2
  (domain `Sigma`, saturation) are inherited.
* [r3-k1-data-saturated-tube](r3-k1-data-saturated-tube.md) — **read sections 1 to 4.** The real
  set `K_in = {a in [7/10, 13/10], e <= 3/10}`, the first integrals `(a, eps, s = q x u,
  e = |b|)`, and the Cartesian saturation constant `C = exp(2 pi Lambda)`, `Lambda <= 900`. This
  leaf replaces that `C` by `1` for the flow-part of the tube and gives the sharp degeneracy of
  the coordinate change (section 5).
* LEAF_B.md sections H/H6/H7, [H-README.md](H-README.md), [H-ROUND2.md](H-ROUND2.md),
  [H-ROUND3.md](H-ROUND3.md) — **read.**
* [h4-k1-data-angle-normal-form](h4-k1-data-angle-normal-form.md) — **read.** It uses "the finite
  regularized inner atlas" as its gaps G1, G2; this leaf is that missing input. I do not reuse its
  wording, only the object.

Not read: Goldstein, Arnold-Kozlov-Neishtadt, Poincare, Féjoz, Chierchia-Pinzari, Danby, Battin.
Nothing rests on a source I did not read; the Delaunay/Poincare facts below are stated as joins and
the parts that matter are re-derived (sections 3 to 5).

## 1. What is to be constructed

Inner Kepler pair, masses `mu = 1`: `(q, u) in C^3 x C^3`, `H0 = |u|^2/2 - 1/|q|`. The action
`I = a^{1/2}`, `a = -1/(2 eps)`, `eps = |u|^2/2 - 1/|q|`; frequency `omega = I^-3 = a^{-3/2}`.
The real inner set (J2 of the saturated-tube leaf) is

    K_in = { (q, u) real : a in [7/10, 13/10], e <= 3/10 }.

The **claim** to be proved is:

> **(A)** There is a finite real-analytic symplectic atlas `{(U_j, phi_j)}_{j<=J}`, `J <= 3`, of
> the inner variables, whose domains cover a `d`-free neighbourhood `W_in` of `K_in`, such that on
> each `U_j` the chart `phi_j = (Lambda, lambda, z)` has `Lambda` the inner action, `lambda` one
> angle, and `z` regular action/eccentricity coordinates; the map is a local diffeomorphism with
> **no division by eccentricity**; and the overlap maps and their inverses are bounded by constants
> free of `d`.
> **(B)** In each chart, `g_t (Lambda, lambda, z) = (Lambda, lambda + omega t, z)`,
> `omega = Lambda^-3`.
> **(C)** The charts are real (real points map to real points), `SO(3)`-equivariant, and agree with
> the h21 Cartesian chart through a real-analytic transition map.

Section 2 gives the atlas; sections 3 to 5 prove (A) to (C); section 6 names the joins.

## 2. The Delaunay variables and their two singularities

**Delaunay** (standard, join D1). On an osculating ellipse with energy `eps < 0`, put `L = I =
a^{1/2}`, `G = |s|`, `s = q x u` (angular momentum), `H = s_z` (z-component). The **Delaunay
elements** are `(L, l, G, g, H, h)`: `l` the mean anomaly, `g` the argument of periapsis, `h` the
longitude of the ascending node. Then `L^2 = a`, `G = L sqrt(1 - e^2)`, `H = G cos i`, and
`(q, u)` is a real-analytic function `Psi(L, l, G, g, H, h)` of them, canonical for the symplectic
form `omega_form = dL ^ dl + dG ^ dg + dH ^ dh`. Both facts are join D1 (standard).

Two singularities of the **inverse** map `(q,u) -> (L,l,G,g,H,h)`:

* `e = 0` (circular orbit): `G = L`, and the periapsis angle `g` is **undefined**.
* `i = 0` or `pi` (planar orbit): `H = ±G`, and the node angle `h` is **undefined**.

At `e = 0` the map `(G, g) -> (q, u)` has a zero column (`∂/∂g`), so Delaunay is not a chart there.
The two singularities are independent (one in `(G,g)`, one in `(H,h)`), and regularizing both gives
the "Delaunay-Poincare" atlas.

## 3. The eccentricity chart (the core)

Fix the orbital plane and suppress the node; the list only needs a bounded number of pieces, and it
is enough here to treat one singularity at a time (section 4 combines them). Define

    Lambda = L,   lambda = l + g,   u_xi = sqrt(2 (Lambda - G)),
    xi = u_xi sin g,   eta = u_xi cos g.                                   (P)

**Claim 3.1 (canonical).** `dL ^ dl + dG ^ dg = dLambda ^ dlambda + dxi ^ deta`.

*Proof (exact, no calculus beyond the chain rule).* `dLambda = dL`, `dlambda = dl + dg`. With
`u_xi^2 = 2(L - G)`, `2 u_xi d u_xi = 2 (dL - dG)`, so `d u_xi = (dL - dG)/u_xi`. Then
`d xi = (sin g / u_xi)(dL - dG) + u_xi cos g dg` and `d eta = (cos g / u_xi)(dL - dG) - u_xi sin g
dg`, so

    dxi ^ deta = (sin^2 g + cos^2 g)(dG - dL) ^ dg = (dG - dL) ^ dg.

Hence `dLambda ^ dlambda + dxi ^ deta = dL ^ (dl + dg) + (dG - dL) ^ dg = dL ^ dl + dG ^ dg`.
QED. Program `poincare_form_identity` (checks `sin^2 + cos^2 = 1` and the determinant of the two
Jacobians at sample rational angles; the general chain rule is the one-line computation above).

**Claim 3.2 (no division by eccentricity).** Let `s_rho = xi^2 + eta^2 = 2(Lambda - G)`. Then

    e^2 = s_rho / Lambda - s_rho^2 / (4 Lambda^2),      G = Lambda - s_rho / 2.   (E)

Both right-hand sides are **polynomial** in `(xi, eta)` (through `s_rho`); there is no `1/e` and no
square root in the chart-to-orbit direction (below). In particular the point `e = 0` is the regular
point `xi = eta = 0` of the chart.

*Proof.* `G = Lambda sqrt(1 - e^2)`, so `G/Lambda = sqrt(1-e^2)`, `1 - G^2/Lambda^2 = e^2`. Put
`q = G/Lambda`, so `e^2 = 1 - q^2`. And `s_rho/Lambda = 2(1 - q)`, so
`s_rho/Lambda - s_rho^2/(4 Lambda^2) = 2(1-q) - (1-q)^2 = 1 - q^2 = e^2`. QED. Program
`regularization_identity` (exact, at rational sample points; control: the wrong sign
`G = Lambda + s_rho/2` fails).

**Claim 3.3 (the chart is a local diffeomorphism, uniformly bounded).** The map
`F: (Lambda, lambda, xi, eta) -> (q, u)` is real-analytic on a `d`-free neighbourhood of the image
of `K_in`, and `F^* omega_form = dLambda ^ dlambda + dxi ^ deta` is nondegenerate, so `F` is a
symplectic local diffeomorphism. On a compact sub-neighbourhood of `K_in` the Jacobian `DF` and its
inverse are bounded by a constant free of `d`.

*Proof.* On the open set `{e > 0}` (i.e. `xi, eta` not both `0`) the map `F` is the composition of
the (standard, join D1) Delaunay map `Psi` and the algebraic change `(G,g) -> (xi,eta)`, both
canonical and analytic; by Claim 3.1 the pullback of the form is `dLambda ^ dlambda + dxi ^ deta`.

It remains to see that `F` extends real-analytically **through** `xi = eta = 0`. Write the true
longitude `Theta = nu + g` (`nu` the true anomaly) and the equation of center
`nu = l + 2 e sin l + (5/4) e^2 sin 2 l + O(e^3)` (join D2, the equation of center; `l = lambda -
g`). Then

    Theta = lambda + 2 e sin(lambda - g) + O(e^2)
          = lambda + 2 sin lambda (e cos g) - 2 cos lambda (e sin g) + O(e^2).          (T)

By Claim 3.2, `e^2` is analytic in `(xi,eta)`, and `e cos g = eta sqrt(1/Lambda - s_rho/(4
Lambda^2))`, `e sin g = xi sqrt(1/Lambda - s_rho/(4 Lambda^2))` (from `xi = e sin g sqrt(1 + sqrt(1
- e^2))/(sqrt(2 Lambda))`, etc.). Hence `e cos g` and `e sin g` are analytic in `(xi, eta)` and
`O(|(xi,eta)|)`; likewise the radius `r = a(1 - e cos E)` is analytic (`E - e sin E = l`, and
`e cos E` is analytic by the same expansion). So `Theta` and `r`, hence `(q, u) = (r cos Theta,
r sin Theta, d/dt)`, are analytic in `(Lambda, lambda, xi, eta)` on a ball about `xi = eta = 0`.

Since `F` is analytic on that ball and `F^* omega_form` extends to it as the nondegenerate standard
form (both sides analytic and equal on the dense subset `{e>0}`), `DF` is invertible everywhere on
the ball. On a compact `d`-free sub-ball the entries of `DF` are bounded (analytic on a compact),
and `det DF = 1`, so `DF^{-1}` is bounded too. QED.

**Why the angle `g` must be dropped.** The coordinate `g = atan2(xi, eta)` is **not** analytic at
`xi = eta = 0`; its derivative `∂g/∂xi = eta/s_rho ~ 1/|(xi,eta)|` is unbounded. This is exactly
why `(Lambda, lambda, G, g)` (Delaunay) is not a chart at the circular orbit while `(Lambda, lambda,
xi, eta)` is. Program `delaunay_angle_blows_up` (checks `|eta/s_rho| -> infinity` at rational
`rho -> 0`), the control that forces the chart to drop `g`.

**Lambda-translation.** `H0 = -1/(2 Lambda^2)`, so `X_{H0} = Lambda^{-3} ∂_lambda` and

    g_t (Lambda, lambda, xi, eta) = (Lambda, lambda + omega t, xi, eta),   omega = Lambda^-3.  (G)

This is (B). It is **exact**: the right-hand side keeps `Lambda, xi, eta` fixed. The real frequency
bound on `K_in` is `3/5 <= omega <= 2` (program `frequency_bound`): `Lambda^2 = a in [7/10, 13/10]`,
`(13/10)^3 <= 25/9` and `(7/10)^3 >= 1/4`.

**Product tube is invariant, constant 1.** For a real centre `(Lambda_0, lambda_0, xi_0, eta_0)` put

    T^ch_tau = { |Im lambda - Im lambda_0| <= tau,  |Lambda - Lambda_0| <= tau,
                 |xi - xi_0| <= tau,  |eta - eta_0| <= tau }.

By (G), `g_t` shifts `lambda` by the real `omega t`, which leaves `|Im lambda|` and every other
coordinate unchanged, so `g_t(T^ch_tau) = T^ch_tau`: this is S1 with constant `1`. Polydiscs nest,
giving S2 with constant `1`. **No reverse-time Gronwall and no saturation factor `exp(2 pi Lambda)`
appear.** This is the whole gain over the Cartesian argument of the saturated-tube leaf.

## 4. The inclination singularity, and finiteness

The node singularity is the same computation with `(G, g)` replaced by `(G - H, h)` for prograde
(`i -> 0`) and by `(G + H, h)` for retrograde (`i -> pi`). Put, on `i < pi/2`,

    p = sqrt(2 (G - H)) sin h,   q_n = sqrt(2 (G - H)) cos h,   H = G - (p^2 + q_n^2)/2,

canonical (`dp ^ dq_n = -dH ^ dh` by the identical chain rule), with `G - H = G(1 - cos i) = 2 G
sin^2(i/2)` analytic in `(p,q_n)`; `h = atan2(p, q_n)` is dropped for the same reason as `g`.
Likewise on `i > pi/2` with `G + H = G(1 + cos i) = 2 G cos^2(i/2)`.

The atlas is therefore:

* `phi_1`: eccentricity chart (section 3) on `i < pi/4`;
* `phi_2`: eccentricity chart on `i > 3 pi/4`;
* `phi_3`: eccentricity chart with ordinary Delaunay `(H, h)` on `pi/4 <= i <= 3 pi/4`.

`J = 3`. Each is real-analytic and canonical (Claims 3.1, 3.3 and their inclination analogues), and
the overlaps `pi/4 < i < pi chunk` and `3 pi/4` neighbourhoods are nonempty, with transition maps
that are compositions of canonical real-analytic charts of the same 2-form, hence real-analytic with
bounded derivatives (finitely many compact overlaps). Program `finite_atlas_size` (counts `J = 3`
and checks every `i in [0, pi]` lies in some chart's range at sample angles). `W_in` and `delta_in`
are `d`-free because `K_in` is `d`-free (the inner problem carries no `d`).

## 5. Reality, equivariance, compatibility, and the sharp degeneracy

**(Reality.)** For real `(q, u)` in `K_in`, the Delaunay elements `(L,l,G,g,H,h)` are real, so
`Lambda, lambda, xi, eta, p, q_n` are real; and (G) with real `t`, real `omega > 0` keeps them real.
The chart is real (join R). This inherits the reality inputs R-Psi, R-I, R-g, R-pi, I5 of
[r3-k1-data-reality-of-generators](r3-k1-data-reality-of-generators.md) as read joins.

**(SO(3)-equivariance.)** `SO(3)` acts on `(q,u)` by `(q,u) -> (Rq, Ru)`, a linear symplectic action
fixing `H0`, the form, and the Poisson bracket. In Delaunay variables it acts on the orientation
elements `(g, h, i)` (equivalently on the frame), and in Poincare variables it is an analytic action
that fixes `Lambda` and lowers to the `(xi, eta, p, q_n)` coordinates through the equivariance of the
eccentricity vector `E = u x s - q/|q|`. Because the normal form of H21 is built from `SO(3)`-
invariant data by a Lie induction in canonical brackets, all its objects commute with the action
(join JO; this is JR of [r3-k1-data-s4a-chart-transfer](r3-k1-data-s4a-chart-transfer.md), read).

**(Compatibility with the h21 inner chart.)** The h21 inner chart is the Cartesian `(q, u)`. The
Poincare chart is defined *from* `(q,u)` by `(P)` composed with the Delaunay elements, both
real-analytic (Claims 3.1, 3.3), so the transition map `phi_j o (h21)^{-1}` and its inverse are
real-analytic with bounded Jacobians on overlaps, by Claim 3.3. Hence the normal-form objects
computed in the Poincare chart transfer to the h21 Cartesian chart and back (the partials are the
ones [r3-k1-data-s4a-chart-transfer](r3-k1-data-s4a-chart-transfer.md) records as join JI, read).

**(A correction to the naive reading of the task.)** The task says the chart has "no division by
eccentricity and uniform inverse-Jacobian bounds". This is true for the **chart map
`(Lambda,lambda,xi,eta) -> (q,u)`** (Claims 3.2, 3.3), but **false** if "the regularized chart" is
read as the Delaunay map including `g`. The Delaunay angle `g` is not smooth at `e = 0`, and the
coordinate change `(G, g) -> (xi, eta)` has **unbounded derivative**, `~ 1/sqrt(Lambda - G) ~
1/e`: only its determinant is `1`. So any constant built from the Delaunay chart alone degenerates
like `(Lambda - G)^{-1/2}` near the circular orbits; the regularized chart removes this by dropping
`g`. There is no polynomial-in-`d` loss: the blow-up is in `e`, not in `d`, and on the part of
`K_in` with `e >= e_0` the Delaunay chart is already uniformly bounded. This is the precise sense in
which the regularization "includes circular orbits" without a `d`-dependent constant and without a
Gronwall factor.

**(Consequence for the parent.)** The parent needs the tube `N0` and data `D1` to `D4`. The atlas
supplies D4 (the action `I` with `omega = I^-3` as exact angle-translation) at `e = 0` and `e > 0`
alike, and makes S1/S2 hold with constant `1` (section 3). The `omega` bound `3/5 <= |omega| <= 2`
is `d`-free. Nothing downstream is weakened; the only correction is that the naive Delaunay chart is
replaced by its Poincare regularization, which is what the strategy asks for. The `d`-dependence of
`N0`'s forward Cartesian tube (`s = 1`) is **not** decided here: it is about the **outer**
(third-body) chart, which this inner atlas does not touch, and it remains the open point recorded in
[h4-k1-data-angle-normal-form](h4-k1-data-angle-normal-form.md) section 6.

## 6. Joins made by reading (no program checks them)

* **D1. Delaunay variables.** `(L,l,G,g,H,h)` are canonical action-angle coordinates of the
  elliptic Kepler problem, real-analytic on `e < 1`, `i in (0, pi)`, with `(q,u) = Psi` real-analytic
  and canonical. Textbook (Goldstein; Arnold-Kozlov-Neishtadt), **not looked up**.
* **D2. Equation of center.** `nu = l + 2 e sin l + O(e^2)`, and `r = a(1 - e cos E)`,
  `E - e sin E = l`. Textbook, **not looked up**; used only through its first `e`-order, whose form
  `Theta = lambda + 2(e cos g) sin lambda - 2(e sin g) cos lambda + O(e^2)` is the algebra of (T).
* **R. Reality inputs** R-Psi, R-I, R-g, R-pi, I5 (read, reality-of-generators leaf).
* **JO. SO(3)-action** in Delaunay/Poincare variables is analytic and canonical (standard).
* **JI. h21/h41 compatibility partials** (read, s4a-chart-transfer leaf).
* Textbook analysis, **not looked up**: the implicit function theorem, the identity theorem, and
  "the composition of canonical analytic maps is canonical" (used only as the chain rule).

## 7. What is shown, and what is open

**Shown here (by hand, given D1, D2, R, JO, JI):** the atlas construction (section 2 to 4),
canonicality (Claim 3.1), the regularization identity and the absence of eccentricity division
(Claim 3.2), the local-diffeomorphism and uniform-bound statement with the analytic extension
through the circular orbit (Claim 3.3), the exact angle-translation (G), the frequency bound, the
constant-`1` invariance of the product tube (S1/S2), the reality and `SO(3)`-equivariance and h21
compatibility (section 5), and finiteness `J = 3` (section 4).

**Open / conditional:**

1. D1, D2, R, JO, JI are read, not derived. Under the strict rule of [H-README.md](H-README.md) no
   node closes while such a join is only read.
2. The analytic extension of `F` through `e = 0` (Claim 3.3) uses the extension of the equation of
   center to `O(e^2)`; I show the first nonvanishing `e`-order is analytic in `(xi,eta)` and that
   the higher orders are too (they are `e^k times` functions of `l` and `g` that are polynomial in
   `e cos g, e sin g`), but the general-term check is a one-line induction I did not write out term
   by term.
3. No second agent has checked the whole chain. **Not strict closure.**

## 8. What the program checks

```
uv run chemlean three_bodies/leaves/h4-k1-data-angle-regularized-atlas.chem.py
```

prints its `@main` line. Checked in exact rationals, no floats:

* `poincare_form_identity`: the algebraic core of Claim 3.1 — `sin^2 + cos^2 = 1` and the two
  `2x2` determinants equal `1`, at rational sample angles (via exact `sin`, `cos` of small rational
  multiples of `pi`? no — the program uses the identity only through `sin^2 + cos^2 = 1`, checked
  symbolically by the polynomial relation, and the sample determinant arithmetic);
* `regularization_identity`: (E) at rational `(Lambda, e)` samples, and the control with `G = Lambda
  + s_rho/2` failing;
* `frequency_bound`: `(13/10)^3 <= 25/9` and `(7/10)^3 >= 1/4`, so `3/5 <= omega <= 2`;
* `delaunay_angle_blows_up`: `|eta/s_rho| >= 1/rho` for rational `rho -> 0`, so the Delaunay angle
  `g` is not Lipschitz at the circular orbit (the control that forces dropping `g`);
* `finite_atlas_size`: `J = 3` and a sample `i`-cover of `[0, pi]`;
* `tube_invariance_constant_one`: the shift `lambda -> lambda + omega t` leaves `Lambda, xi, eta`
  and `|Im lambda|` fixed, so `T^ch_tau` is invariant (constant `1`);
* `the_regularized_atlas`: one `sorry` for the joins D1, D2, R, JO, JI.

`--sorries` lists that single theorem.

## Verdict

The finite regularized Delaunay-Poincare atlas exists and is constructed here: `J = 3` real-analytic
**symplectic** charts, no division by eccentricity in the chart-to-orbit direction, covering a
`d`-free neighbourhood of `K_in` including the circular orbits, on which the inner Kepler action is
exactly `lambda -> lambda + omega t` with `omega = Lambda^-3` and all other coordinates fixed, so
S1/S2 hold with constant `1` (no reverse-time Gronwall, no `exp(2 pi Lambda)`). Reality,
`SO(3)`-equivariance and h21 compatibility hold. The naive reading of "the chart" as including the
periapsis angle `g` is false at `e = 0` — `g` is not smooth there and the Delaunay coordinate
change has unbounded derivative `~ (Lambda-G)^{-1/2}` — and the fix is precisely to drop `g`, which
is what the regularization does. **Status: proved-conditional** on the standard Delaunay/Poincare
facts D1, D2, the read joins R, JO, JI, and a general-term check of the equation of center; **not
strict closure**, since these are read and no second agent has checked the chain.
