# c3-p2-s3-l1. Sigma is real-analytic at finite S

Serves the named sorry AN of [p2](p2-equality-is-stable-manifold.md), and the first step of
strategy S3 (definability) for core problem c3-p2.
Status: **proved-conditional, for the corrected statement (section 1); checked adversarially, four repairs made
(S1 factor 4, O(S^(-1/2)) slow-data offset, transversality in section 6 via H16 (f), target section above S1).** It rests on H16,
on one cited theorem whose proof I did not read (BFM, section 0), and on two hand joins
that no program checks (J2, J3). Nothing else is open in the corrected statement.
Program: [the program](c3-p2-s3-l1-sigma-real-analytic.chem.py)
(12 theorems, 3 named sorries; 7 theorems rest on stated assumptions such as `x > 0`).

## 0. Joins by reading, and sources

- **BFM = Baldoma, Fontich, Martin, arXiv 1603.02533v1, "Invariant manifolds of parabolic fixed
  points (I)".** I downloaded the PDF and read the text of the abstract, the introduction, all of
  section 2 (set-up, Theorem 2.4, Corollary 2.5, Theorem 2.8, Corollary 2.9, Theorem 2.10,
  Corollary 2.11) and section 9 (the analytic case), and the first page of section 10.
  **Not read:** the proofs of sections 6, 7, 8, and the end of section 10. Section 9 itself says
  "we skip the details". **Not read:** the companion BFM II, "Approximations by..." (I know it only as
  [BFM20b] in the GMPS reference list; I have not found or read it), on which the approximate solution K<= and its analyticity rest (section 2.1.3 quotes
  it). The typeset formulas came through a text extractor with the fraction bars lost; I restored
  them from the layout. So the cited statement is read, its proof is not.
- **GMPS = Guardia, Martin, Paradela, Seara, arXiv 2207.14351.** I downloaded it and read
  section 2.1 to 2.2 (lines about the McGehee coordinates and the sentence quoted below). **Not
  read:** the rest. The sentence: "the dynamics at infinity is foliated by the periodic orbits
  (eta, xi) = constant ... Thanks to [BFM20a, BFM20b], these periodic orbits have local stable and
  unstable invariant manifolds, which are analytic (away from infinity) and smooth with respect to
  parameters and to the base periodic orbit." Their field there is
  `x' = -x^3 y (1 + O2), y' = -x^4 (1 + O2), z' = O6, t' = 1` with `t` the periodic variable. This
  is the same shape as my section 3. It is a statement in a paper, with no proof there. I use it
  as a guide only. Nothing rests on it.
- McGehee 1973: **not read** (title and abstract only, as in the earlier notes). Nothing rests on it.
- [p2](p2-equality-is-stable-manifold.md) sections 0 to 6 and
  [r2-g8-o](r2-g8-o-parabolic-manifolds-3body.md) sections 1 to 6: **read.** From them I take H16,
  Theorem A (graph and sign), and the exact form of the field. I do **not** use p2's
  Theorem C1 (C^1), so this note is independent of J4 to J9 of p2.
- Hand joins that no program checks:
  - (J1) H16, as in p2 section 1, including (a) to (e). It is a hand note under review.
  - (J2) The three-body field in the variables of section 3 is real-analytic near `x = 0`, and the
    orders listed in section 3 are all the terms (Legendre expansion in `x^2 q`; the circle
    action is analytic). The program checks the displayed terms, not that the list is complete.
  - (J3) The transport step of section 6 (the section-to-section map is analytic and defined near
    Sigma for `S0 <= S <= S1`).
  - (J4) The compact family has the product shape of section 1.
- The program checks: the leading terms in theta-time, the cancellation by the shear, the BFM
  constants for one stable direction, the dimension count, the transport time bound.
- No float run is used.

## 1. What is wrong with the statement as posed, and the corrected statement

1. **"Each phase circle of N has a local stable manifold" is not the right object.** In t-time
   the points of N are not fixed. The circle is one periodic orbit of the inner phase. BFM treats
   a **parabolic periodic orbit of a periodic vector field**, and the circle of a given slow datum
   is exactly that, if the inner phase `theta` is used as the time (section 3). The stable set
   of the circle is a curve (one stable direction `x`), not a manifold of the size of N. The
   manifold `W^s(N)` is the union over the slow data. So the "slow data" are **parameters in
   the BFM theorem and also dynamical variables of the full system.** Both views are used,
   and the second is why the statement needs section 4.
2. **"Analytic away from x = 0" has to be read as: analytic for `x > 0`, small.** At `x = 0`
   BFM give only C^1 (and Gevrey in the one-dimensional case, by the earlier notes). The
   section `R = S` has `x = S^(-1/2) > 0`. So this is enough. But **the radius `rho` of the
   BFM parametrisation is small and not computed.** So the direct route works for
   `S >= S1 := max(S0, 4 rho^(-2))` (the factor 4 so that `x < rho/2` forces `x' < rho`, see 5.3; `rho` is also taken
   small enough for the margin in 5.0). For `S0 <= S < S1` one needs the transport of (b) (section 6).
3. **"The time is bounded on compact subsets of {x > 0}"** is true here with an explicit bound
   (section 6). But **it is not needed for `S >= S1`**: the BFM parametrisation covers the section directly.
4. **"On a neighbourhood of the compact family"** needs care. H16 is a statement on the compact
   family `D`. Analyticity is a local property, so what is shown is analyticity on the **interior**
   of `D` times `(S0, infinity)`. For a neighbourhood of the whole of `D`, one would need H16 on a
   slightly larger compact family. That is true if the constants of H16 do not degrade under
   enlarging. I do not know that. So I state the interior.
5. **The statement is about the unreduced section.** I do not quotient by rotation.

**Corrected statement (AN).** Assume H16. Let `D` be the compact family of H16 and
`D°` its interior, and assume J4: `D°` is a finite union of connected open sets, so that
`D° x (S0, infinity)` has the same components as `D°`. Then there is `S0' >= S0` such that
`(d, S) -> v*(d; S)` is real-analytic on `D° x (S0', infinity)`. If J3 is accepted, `S0'` is
`S0` itself. Without J3, `S0' = S1`. Consequently the hypersurface `Sigma = {v = v*(d;S)}` of the
section is a real-analytic hypersurface there.

The proof is sections 2 to 6. The map is not claimed analytic at `x = 0`, and nothing is said about
`S` outside the range.

## 2. The family and its coordinates

Planar, masses positive, `G = 1`, `K = 1` in p2 notation (kept as a letter below). Jacobi
coordinates: inner `(q, u)`, outer `(Y, V)`, `R = |Y|`, `e = Y/R`, `h = Y x V`.

**The inner circle action is analytic.** The Kepler flow `Phi^t` on negative-energy, noncollision
states is real-analytic in `(t, state)`. Its frequency `nu(H) = (-2H)^(3/2) / kappa` is analytic for
`H < 0`. Then `Psi^theta(y) = Phi^(theta / nu(H(y)))(y)` is an analytic circle action, free where
the spin `s != 0` (p2 5.2, J5, there as smooth). Pick an analytic local section `sigma` through
the orbits. Then `(b, theta)`, with `b = (s, A)` (3 numbers, `s . A = 0`), are analytic
coordinates on a neighbourhood of the family, and the Kepler flow is `b' = 0, theta' = nu(b)`.
This is textbook, and it upgrades p2's "smooth" to "analytic" at no cost.

**Blow-up.** `x = R^(-1/2)`, `y = R^(1/2) R'`, so `R' = x y` and (program, p2)
`x' = -x^4 y / 2`, `y' = x^3 (y^2/2 - K + h^2 x^2) + x^(-1) W`, `W = O(x^8)`.
The slow data are `w = (phi, h, b)`, where `phi` is the angle of `e`: five numbers.
`N = { x = 0, y = y0 }`, `y0 = sqrt(2K)`, with `(w, theta)` free: dimension 6 in the
8-dimensional phase space, foliated by circles.

## 3. The field in theta-time has the BFM shape (J2)

Use `theta` as the time. The inner phase obeys `theta' = nu(b) + O(x^6)` with `nu > 0` on the
family, so dividing by it gives a `2 pi`-periodic vector field in `theta`, analytic in
`(x, y, w)` near `x = 0` (J2: the interaction is `x^2`-analytic by Legendre, since
`1/|Y + alpha q| = x^2 / |e + alpha x^2 q|`). Each point `(x = 0, y = y0, w = w0)` is then a
**fixed point of the periodic field**, for every `theta`. Put `eta = y - y0`.

The program checks these orders (all in `theta`-time, `N = M = 4`):

| component | leading term | degree | what BFM needs |
| --- | --- | --- | --- |
| `x` | `-a x^4`, `a = y0 / (2 nu(b0)) > 0` | 4 | `p`, with `a_p > 0` |
| `eta` | `(y0 / nu(b0)) x^3 eta` | 4 | `q`, `q(x, 0) = 0` |
| `eta` rest | `x^3 eta^2`, `x^3 eta (b - b0)`, `x^5 h^2`, `x^7` | >= 5 | in `g` |
| `b, h` | `x^6 f` | 6 | in `g` |
| `phi` | `h x^4`, **degree 4** | 4 | **violates `q(x,0) = 0`** |

**The shear.** The direction angle drifts at degree 4 (rate `h x^4`), so `q(x, 0) != 0`, and
the stable curve would be `phi = phi_inf + c x`, not tangent to the `x`-axis. This is repaired by
the analytic change `psi = phi + 2 h x / y`. The program checks that the degree-4 terms cancel exactly:
`h x^4 + 2 h x' / y = 0` with `x' = -x^4 y / 2`. What is left is `2 x (h' y - h y') / y^2` of
degree >= 5. Now `w' = (psi, h, b)' = O(5)` and `q(x, 0) = 0`.

**Translation to the origin.** For a base point `lambda = (psi0, h0, b0)` (5 parameters), put the
fixed point of `lambda` at the origin: the BFM variables are `x` (n = 1) and
`(eta, w - w0)` (m = 6 dimensions: eta, psi, h, b1, b2, b3). The leading parts `p, q`
have coefficients that depend on `lambda` only through `nu(b0)`, and the corrections are `O(5)`
uniformly in `lambda` on compact sets. This is the form (2.20) of BFM.

**The hypotheses, checked (program).**
- `N = M = 4`, `a_p = a > 0` (H1').
- `A_p = N a = 4a`, `b_p = a`. So `A_p > b_p` (the analytic clause), and `d_p = b_p`, and `1 - A_p/d_p = -3`.
- `D_y q(x, 0) = x^3 diag(c, 0, ..., 0)`, `c = y0 / nu > 0`. In the sup norm, `||Id - x^3 D|| = 1`,
  so `B_q = 0`. Then H2 for `M = N` reads `B_q > -N a_p`, true. H2' reads `2 + B_q / c_p > max(1 - A_p/d_p, 0) = 0`, true.
- H3: the point `x - a x^4` is at distance `>= x/2 >= a_V x^4` from the complement of `V = (0, rho)`, for small `rho`.
- `q(x, 0, lambda) = 0` (after the shear). HP holds (analytic, uniform on compact `lambda`).
- The field is analytic, so `r = infinity` and the differentiability conditions are empty.

**What this gives (BFM Corollary 2.11, Corollary 2.9, Section 9; cited, proof not read).**
For `Lambda` open with compact closure in the domain of the field, there are `rho > 0`, `gamma > 0`,
an analytic map `K(x', t, lambda)` on `V_rho x R/(2 pi Z) x Lambda`, and a reparametrisation `Y`
with `K = (x', 0) + O(x'^2)`, and

- (K1) the orbit of the field through `(K(x', t, lambda), t)` stays on `K` and tends to the
  fixed point of `lambda` (their (2.22) and (2.24)). So `K` is **contained** in the stable set. They prove
  equality only if `A_p, B_q > 0`, and `B_q = 0` here. So I do not claim equality (this is why section 5 is needed).
- (K2) `K` is real-analytic jointly in `(x', t, lambda)` (Corollary 2.11, "if F is real analytic and `A_p > b_p`").
- (K3) By Section 9, `K` is the fixed point of a contraction in the space `Z_k` of functions analytic on
  `Omega(rho, gamma) x Lambda(gamma)`, with norm `sup |h| / |x|^k`, `k = l - N + 1`. Here
  `Lambda(gamma) = {Im lambda <= gamma^2}`. So the remainder `K^> = K - K^<=` is `O(|x|^k)` uniformly
  on this **complex** strip around `Lambda`. Cauchy estimates on the strip then give
  `D_lambda K^> = O(|x|^k / gamma^2)` and `D_x K^> = O(|x|^(k-1) / gamma)`. The same holds for the
  approximate part `K^<=`: `D_lambda (K^<= - (x, 0)) = O(|x|^2)` is part of the hypotheses (their item (b)).
  This reads the analytic proof only through its statement of the function space. The proof is
  "skipped" in the paper, so the use of K3 is the weakest read join of this note (J-BFM).

**Status.** The theorem is applied to its stated hypotheses. The conclusion is conditional on BFM's proof (sorry
`bfm_corollary_2_11...` in the program) and on J2.

## 4. Sigma as a graph over (d, S): the K-image is a graph

Work in extended phase space `(x, y, phi, h, b, theta)` (8 coordinates, `theta` as a coordinate).
The image `M_K = { (K(x', t, lambda), theta = t) }` has parameters `(x', t, lambda)`: `1 + 1 + 5 = 7`
dimensions (program), a hypersurface of the 8-dimensional space.

**Lemma 4.1 (the K-image is a graph over the other seven coordinates).** For `rho` small, the map
`(x', t, lambda) -> (x, psi, h, b, theta)` is an analytic local diffeomorphism, where `x = K_x(x', t, lambda)`.

*Proof.* The columns of the Jacobian are:
`d/dx'`: `(1 + O(x'), *, *, ..., 0)`; `d/dt`: `(*, ..., 1)` in the `theta` slot; `d/dlambda`: `(0, Id_5 + O(x'^2)) `
in the slow slots, by K3. Everything marked `*` is `O(x')`. The matrix is the identity plus
`O(rho)`, so it is invertible for `rho` small. The `theta` row has `1` only in the `t` column
(`theta = t` exactly). QED

So there is an analytic function `y^K(x, psi, h, b, theta)` on an open set `U` with `M_K = {y = y^K}`.
Undo the shear to return to `phi`: `psi = phi + 2 h x / y` involves `y`, so the graph condition is
`F(y) := y - y^K(x, phi + 2 h x / y, h, b, theta) = 0`. Here `d F / d y = 1 + d_psi y^K * 2 h x / y^2 = 1 + O(x)`,
since `d_psi y^K` is bounded (the Jacobian of Lemma 4.1 is `Id + O(rho)`). So the implicit function theorem gives an analytic
`y(x, phi, h, b, theta)` for small `rho`. Then `M_K` is the graph of `y` over an open set of the original coordinates
`(x, phi, h, b, theta)`. (The earlier wording, `d psi / d phi = 1`, was not the relevant derivative.)

**Dictionary.** The data `d` of the section are `(inner state (b, theta), phi, h perpendicular)`, 6
numbers. The section is `x = S^(-1/2)`. And `v = R' = x y`. So the open set above is an open set
`U` of `(d, S)` (7 numbers) and `v^K(d, S) = S^(-1/2) y^K` is analytic on `U`. By the section restriction
`x = S^(-1/2)` is a coordinate, not an equation.

## 5. U is all of the domain: v* = v^K

Let `D° x (S1, infinity)` be the domain (the family `D` is p2's: inner state in a compact set
with `H < 0` bounded away from 0 and `|s|` bounded away from 0, `|h| <= H0`, `r <= a`).
Choose `Lambda` open, containing the closed set of slow data `(psi, h, b)` of `D` with
a margin. Then `rho` and `gamma` are uniform (K3). **5.0 (margin).** The slow data `lambda` of a K-point differ from the `d`-data
of its point by `|lambda - d| <= c x` (not `x^3`): `psi = phi + 2 h x / y` shifts the angle by `O(x)`, and the other
slow data move by `O(x^2)` (the cited bound `K = (x',0) + O(x'^2)`). The margin of `Lambda` around the slow data of `D` is fixed
first, `delta`, and `rho` is then shrunk so that `c rho < delta`. Then `x < rho` keeps `lambda` inside `Lambda`.

**Step 5.1 (K-points are unresolved shots).** Let `p` be a K-point whose data `d` lie in `D°`
and whose `S = x^(-2) > S1`. Its orbit has `x` decreasing (`x' = -x^4 y / 2 < 0`, `y > 0`),
so `R > S` for all later time and `R' = x y > 0`. It tends to a fixed point, so `R -> infinity`
and `R' -> 0`. Also `R R'^2 = y^2 = y0^2 + O(x^2) = 2K + O(S^(-1))`, so `1 <= R R'^2 <= 4` (with `K = 1`: `2 + o(1)`).
Its inner state stays in the family by H16 (a) (it is an unresolved ascent: `R'^2 = y^2 / R <= 4/R`). This is the hypothesis
"unresolved forever" of H16 (c) and (d). So by H16 (c), `v = v*(d; S)`. **Thus `M_K` over `D°` is part of the graph of `v*`.**

**Step 5.2 (U is open in the domain).** Lemma 4.1.

**Step 5.3 (U is closed in the domain).** Let `(d_n, S_n) -> (d, S)` in `D° x (S1, infinity)` with `(d_n, S_n)` in `U`.
The parameters `(x'_n, t_n, lambda_n)` lie in a compact set: `t_n` in a circle, `x'_n` in a compact
subset of `(0, rho)`: `S_n` bounded gives `x_n` bounded below, and `x_n < rho/2` (as `S_n > S1 >= 4 rho^(-2)`) with
`K_x(x') >= x'/2` (small `rho`) gives `x'_n <= 2 x_n < rho`, so the limit stays inside `V_rho`, and `lambda_n` equals the limit of the slow data
along the orbit, which differs from the slow data of `d_n` by `O(S^(-1/2))` (5.0), so it stays in
a compact subset of `Lambda`. Take a convergent subsequence. `K` is continuous on the closed set,
so `K(x', t, lambda)` has the data `(d, S)`. So `(d, S) in U`.

**Step 5.4 (U meets every component).** Let `C` be a component of `D°`. Pick `d in C` and `S'`
large. The K-points over `lambda = (psi, h, b)(d)` have slow data within `O(S'^(-1/2))` of `d`
and the same `theta` can be chosen up to `O(S'^(-1))`. So they have data `d'` with `|d' - d| <= c S'^(-1/2)`. For `S'`
large, `d' in C` (J4: `C` is open and the radius around `d` does not depend on `S'`). So
`U` meets `C x (S1, infinity)`.

**Conclusion.** `U` is open, closed and nonempty in each component. So `U = D° x (S1, infinity)`.
By Step 5.1 `v*(d, S) = v^K(d, S)` there, and `v^K` is analytic. So **`v*` is real-analytic on `D° x (S1, infinity)`.** QED (for `S >= S1`).

Remark. Sigma is then an analytic hypersurface of the section: the graph of an analytic function.
No use was made of p2's C^1 theorem, and no use of the claim that the stable set equals `K`. Only
**one inclusion** (K-points are critical) and H16's uniqueness (c) were needed. The cost was the
open-closed argument.

## 6. The range S0 <= S < S1 by transport (J3)

(b) of the task. Fix `S in [S0, S2]`, `S2 := S1 + 1`. Section 5 gives analyticity only on the open range `S > S1`, so the target section is `R = S2 > S1`,
not `R = S1`. Let `P` be the map from the section at `R = S` to the section at `R = S2`
given by the flow. By H16 (d), on the critical shot `R'^2 >= 1/R`, so `dt = dR / R' <= sqrt(R) dR` and
the time from `S` to `S1` is at most `(2/3)(S2^(3/2) - S^(3/2))` (program, with `S1` there read as `S2`), independent of the data. Near the critical
shot, `R' > 0` still, `R'' < 0` (H16 a), so `P` is defined by the implicit function theorem for the hitting time, and the
flow is analytic away from collisions. So `P` is an analytic local diffeomorphism from a neighbourhood
of `Sigma_S` to a neighbourhood of `Sigma_S1`, jointly in `S`. Hence:

- `P(Sigma_S) subset Sigma_S1`: the critical shot continues to be unresolved.
- `P^(-1)(Sigma_S1) subset Sigma_S`: a point whose image is critical has `R' > 0` and `R >= S` until `S1`, and is
  critical after, so it is unresolved forever, so it is the unique critical speed (H16 c).
- So locally `Sigma_S = P^(-1)(Sigma_S1)`: the preimage of an analytic hypersurface by an
  analytic local diffeomorphism. **Transversality (repaired).** A preimage of an analytic hypersurface is an analytic hypersurface, but being a continuous graph
  over `d` does not make it analytic as a graph (`x = v^3` is a continuous graph with vertical tangent). The earlier
  argument (each v-line crosses once) gives no transversality. What does: by H16 (f), `v*(.; S)` is Lipschitz in `d`, so
  the slice at fixed `S` has no vertical tangent, hence `d_v Phi != 0` for a local analytic defining function `Phi` of
  `P^(-1)(Sigma_S2)`, and the analytic implicit function theorem in `(d, S)` gives `v*` analytic. This uses H16 (f) and
  that `Phi` is a regular defining function (`d Phi != 0`, true as `P` is a local diffeomorphism); it is a hand step, part of J3.

**What is not shown here (J3):** that the domain of `P` contains a neighbourhood of `Sigma_S` of fixed size, and
that `P` stays in the family of H16 (a). Both are open conditions on a compact set, and H16 (a) is stated for the
family, so I judge them routine. It is a join, not shown.

In the corrected statement J3 is thus used only for `S0 < S <= S2` (overlapping the range `S > S1` of section 5).

## 7. What this does and does not give for S3

- It closes the sorry AN of p2, **conditional** as above. The sorry in p2 stays in p2 (this note edits no other file).
- **Definability.** `Sigma` is analytic on `D° x (S0', infinity)`. It is the restriction to a **compact
  box of the interior** that is relatively compact in a domain of analyticity. Analytic functions
  on a neighbourhood of a compact set are definable in `R_an` (restricted analytic functions). The
  statement needs a neighbourhood of the **closed** box in the analytic domain, which section 5 gives for any
  compact subset of `D° x (S0', infinity)`. `S` ranges over a bounded interval in each box: Pila-Wilkie
  applies per box. No claim is made about all S at once. Large `S` is unbounded, and the structure of `v*` as `x -> 0` (Gevrey, not analytic at `x = 0`) means **`Sigma` is not
  definable in `R_an` on all of `S in (S0, infinity)`** in this form. That has to be treated by compact boxes in `S`.
- **The algebraic part.** Not touched here. The next lemmas of S3 must show no semialgebraic arc lies in the reduced Sigma.
- **GL** (global stable set, p2 Proposition E) is not touched. The analytic set here is the **local**
  stable set `{Delta = 0}` of p2 Theorem B only.
- **Arithmetic.** Nothing here says a rational start avoids Sigma.

## 8. Strictly smaller statements left

1. **BFM-I.** BFM Corollary 2.11 with the analytic clause holds as stated in the arXiv text I read. I read the statement and the
   plan of the proof (section 9). The proofs of sections 6 to 8 and BFM II were not read. Close by reading them,
   or by an independent analytic proof of the parametrisation for the field of section 3.
2. **J2.** Completeness of the order table of section 3 (all terms, including the dependence on the inner
   phase of every degree-5 term), and the analyticity of the field in `x` at `x = 0`.
3. **J3.** The domain of the transport map near Sigma.
4. **J4.** Product shape of the family (needed only to meet every component in 5.4).
5. **UNI (not needed).** That the stable set of a fixed point is exactly `K`. Not shown. The note avoids it.
6. **H16.** Everything rests on it.

## 9. Checks

```sh
uv run chemlean three_bodies/leaves/c3-p2-s3-l1-sigma-real-analytic.chem.py
uv run chemlean --sorries three_bodies/leaves/c3-p2-s3-l1-sigma-real-analytic.chem.py
```

The second command lists three sorries: the BFM corollary (proof unread), the analyticity and completeness of the
blown-up field (J2), and the domain of the transport map (J3).
