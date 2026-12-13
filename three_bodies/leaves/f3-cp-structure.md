# Leaf f3-cp-structure: completely parabolic orbits at E = 0

Serves node F3 of `LEAF_B.md`. Kind: textbook.

Status: **proved-conditional.** Parts A and B are shown, with joins by reading. Part C, the
structure of the set, is shown up to three textbook theorems that are named and not re-proved
(H1, H2, H3 below). Part D, "nowhere dense", is shown, conditional on one more classical fact
(H4: the set of states that hit is Lebesgue-null). The word "analytic" in the statement is not
shown: I get C^infinity. The exact algebra is checked in
[the program](f3-cp-structure.chem.py) (11 theorems, no `sorry`).

The earlier attempt left five gaps. Four are closed here:

- A1a (`P` bounded) is a join of two files the repo already has (section 3).
- B4 (rest points are central configurations) is the reduced flow written out (section 2).
- C1/C2 (hyperbolicity and dimension) follow from the Hessians of `U` on the shape sphere. All three
  signs are computed and checked here (section 5). The codimension is 2 at Lagrange and 1 at Euler.
- C3 ("nowhere dense") is true, but not for the reason the statement gives. It follows from a
  dichotomy that the repo already proves: at E = 0 with no hit, a motion is either completely
  parabolic, or a pair stays bound and the third body leaves with speed to spare. The second set
  is open (section 7).

## Joins made by reading, and sources

No program checks the following. Each is marked **hand** where it is used.

- J1. `fact_zero_push.chem.py`, `fact_zero_all_part.chem.py`, `fact_zero_one_leaves.chem.py`,
  `fact_what_is_left.chem.py`: headers and statements read. Their proofs were not re-run here.
  What I use: `rho' = u`, `rho u' = W - u^2`, `u^2 <= 2W`, `P = rho u^2` never falls once `u > 0`,
  `u > 0` comes and stays. If `P` has a top, each distance is above `delta rho / 2` from some time
  on. If `P` passes every bound, one pair stays within a fixed distance for good. These files
  are stated for "no hit" (no two bodies come within some `d > 0`). Checked on re-reading: every step
  used here (size grows, `P` never falls, `fact_zero_all_part`, `fact_zero_one_leaves`) needs only that
  no collision happens, not `d`. Only the last step of `what_is_left_at_zero_energy` uses `d`, and
  this leaf does not use that step. So section 7 may take "no collision" with no uniform `d`.
- J2. The reduced flow (section 2). This is my own derivation, by hand. The radial law
  `nu' = |w|^2 / 2` is checked in the program (`radial_law_squared`). The tangential law is
  by hand.
- J3. The Hessian computations of section 5: the linear algebra (the eigenvectors of the weighted
  Laplacian, and the second variation of `1/r` under a sideways shift) is by hand. The
  polynomial inequalities and identities are checked in the program.
- J4. Textbook facts, not looked up. (a) For three bodies, every central configuration (CC) is
  Lagrange's equilateral triangle or one of Euler's three collinear ones, and each ordering on a
  line gives exactly one Euler CC up to scale and rotation. (b) A triangle that is not degenerate
  is fixed by its three side lengths up to an isometry. The infinitesimal motions that keep all
  three lengths are rotations. (c) Barbalat's lemma, and the inequality `sup|f'|^2 <= 4 sup|f| sup|f''|`
  on a half-line.
- H1. Stable manifold theorem for a compact, normally hyperbolic manifold of equilibria. An orbit
  that converges to the manifold converges to one point of it. The set of such orbits is an
  injectively immersed C^infinity manifold, with dimension = dim N + the number of eigenvalues with
  negative real part. Textbook (Fenichel; Aulbach; Hirsch, Pugh and Shub). **Quoted, not read.**
- H2. The center-stable manifold theorem. Not needed once H1 applies. I use it only in a remark.
  **Quoted, not read.**
- H3. A countable union of C^1 submanifolds of positive codimension is Lebesgue-null.
  Standard measure theory. **Recalled, not looked up.**
- H4. The set of states on the `E = 0` surface whose motion has a collision (binary or triple) is
  Lebesgue-null. Saari, "Improbability of collisions in Newtonian gravitational systems",
  Trans. AMS 162 (1971). **Quoted, not read.** Caveat: the statement used here is for the `E = 0` surface, which is
  itself null in phase space, so a phase-space theorem does not give it at once. It needs the version
  for a fixed energy level, or the sketch in section 7. A sketch is in section 7. It is not shown.
- Saari and Hulkower, J. Diff. Eq. 41 (1981): **not read.** Nothing rests on it. My codimensions
  (2 at Lagrange, 1 at Euler) are my own count. I have not compared them with the paper.
- McGehee, Invent. Math. 27 (1974), and "Singularities in classical celestial mechanics":
  **not read.** The reduced flow below is in his spirit, but I derived it myself.
- Marchal and Saari (1976), Chazy (1922), Moeckel's notes on CCs: **not read.** Nothing rests on them.
- Float run (evidence, not proof). Five random mass triples, Euler CC by root finding: the CC value
  `lam` was the middle eigenvalue of `m^-1 L` each time. This agrees with section 5. Not kept.

## 1. The statement, split, and verdict

The setting: planar or spatial, masses `m_i > 0`, `G = 1`, centre of mass at rest at 0, `E = 0`.
A motion is *completely parabolic* (CP) if it has no collision on `[0, infinity)` and all three
`r_ij -> infinity`.

- (A) `P = rho rho'^2 -> P_inf`, finite and positive, and `rho ~ (9 P_inf / 4)^(1/3) t^(2/3)`.
  **True. Shown** (section 3).
- (B) The shape `r_ij / rho` tends to the set of CCs. **True, and stronger: it tends to one CC.**
  Also `P_inf = 2 U(c) / M`, with `c` that CC scaled so that `sum m_i |c_i|^2 = M`. Shown (section 4).
- (C) The initial states lie in a finite union of immersed submanifolds of the `E = 0` surface, of
  codimension at least 1. These are stable manifolds of the rest points at infinity.
  **True, with C^infinity in place of analytic, given H1** (sections 5 and 6). Exactly: the CP set is
  a disjoint union of 5 (planar) or 4 (spatial) such manifolds. Lagrange pieces have codimension 2.
  Euler pieces have codimension 1. "Analytic" is not shown.
- (D) Lebesgue-null, and nowhere dense in the complement of the hit set. **Null: true, given H1
  and H3.** **Nowhere dense: true, given also H4** (section 7). As worded, the statement derives
  "nowhere dense" from (C). That step is a non sequitur. An immersed curve can be dense, like an
  irrational line on a torus. The true reason is different (section 7).

## 2. The reduced flow at E = 0 (hand, J2)

Use the mass inner product `<a, b> = sum m_i a_i . b_i` on positions with centre 0. Write
`r = |x|`, so `r^2 = M rho^2`. The equations are `x'' = grad U(x)`, gradient in this metric. `U` is
homogeneous of degree -1. So `<x, grad U(x)> = -U(x)`, and `grad U(x) = r^-2 grad U(x / r)`.

Set `s = x / r` (so `|s| = 1`), `v = r^(1/2) x'`, and a new time `d tau = r^(-3/2) dt`.
A dot is `d / d tau`. Write `v = nu s + w`, with `nu = r^(1/2) r'` and `w = r^(3/2) s' = s-dot`,
so `<s, w> = 0`.

1. Energy 0: `|x'|^2 / 2 = U(x) = U(s) / r`, so `nu^2 + |w|^2 = 2 U(s)`.
2. `v-dot = r^(3/2) (r^(1/2) x')' = (1/2) r r' x' + r^2 grad U(x) = (nu / 2) v + grad U(s)`.
3. `nu-dot = <s-dot, v> + <s, v-dot> = |w|^2 + nu^2 / 2 - U(s) = |w|^2 / 2`, by step 1.
4. `w-dot = v-dot - nu-dot s - nu w = -(nu / 2) w + grad_T U(s) - |w|^2 s`. Here
   `grad_T U(s) = grad U(s) + U(s) s` is the part of `grad U(s)` tangent to the sphere.
   (Use `nu^2 / 2 - |w|^2 / 2 = U(s) - |w|^2`, from step 1.)
5. `r-dot = r nu`.

So, on `E = 0`, the flow of `(s, w, nu)` does not involve `r` at all. The phase space is
`X = { |s| = 1, s` with no collision, `w` tangent at `s`, `nu^2 + |w|^2 = 2 U(s) }`. Since
`U(s) > 0`, `(nu, w)` is never 0 and `X` is a smooth manifold. The `E = 0` surface is `X x (0, inf)`,
with `r` the second factor. This holds after the centre of mass is removed, and without `r = 0`.

In the repo's variables: `nu^2 = M^(3/2) P`, and `|w|^2 = M^(3/2) rho (2W - u^2)`. So step 3 is
`P' = u (2W - u^2)` of `fact_zero_push` written in the new time. The program checks this, squared.

**Rest points** are the points with `w = 0` and `w-dot = 0`, that is `grad_T U(s) = 0`. This is
exactly the CC equation `grad U(s) = -U(s) s`. Then `nu = +- sqrt(2 U(s))`. This closes B4.

## 3. Part A: P is bounded, and the size law

A1a. Take a CP motion. Its distances are continuous, positive, and tend to infinity. So they have a
positive minimum `d`, and the hypotheses of J1 hold. By `fact_what_is_left`, `u > 0` from some time
on. Then `P` never falls. Either `P` has a top or it does not.

- No top: `fact_zero_one_leaves` gives a pair whose distance is at most a fixed number for good.
  This contradicts "all `r_ij -> infinity`". **Hand join of two repo files.**
- So `P` has a top. `fact_zero_all_part` step 7 then gives each `r_ij > delta rho / 2` from some
  time on.

This is A1a. No new idea was needed. The earlier attempt missed `fact_zero_one_leaves`.

A2. `P` never falls and has a top, so `P -> P_inf < infinity`. `P_inf > 0` because `P > 0` once `u > 0`.

A3. `rho^(1/2) rho' = sqrt(P) -> sqrt(P_inf)`, so `((2/3) rho^(3/2))' -> sqrt(P_inf)`. By Cesaro,
`(2/3) rho^(3/2) / t -> sqrt(P_inf)`, which gives `rho ~ (9 P_inf / 4)^(1/3) t^(2/3)`. As a check, on
the homothetic orbit `rho = C t^(2/3)`, `rho rho'^2 = (4/9) C^3`, so `C^3 = 9P/4`.

Also, `u = rho' -> 0` like `t^(-1/3)`. So the strict speed test can never certify a CP orbit.

## 4. Part B: the shape tends to one CC

B1. Compactness. From A1a, `r_ij(s) = r_ij / r >= delta / (2 sqrt M)` from some time on. So `s(tau)`
stays in the compact set `K = { |s| = 1, every r_ij(s) >= delta / (2 sqrt M) }`. On `K`, `U(s)` is
bounded, so `|w|` and `nu` are bounded. `grad_T U` and its derivative are bounded too. The time
`tau` runs to infinity: `tau = integral r^(-3/2) dt`, and `r^(3/2) ~ const * t`.

B2. `integral |w|^2 d tau = 2 (nu_inf - nu_0) < infinity`, by step 3 and A2.

B3. `d|w|^2 / d tau = 2 <w, w-dot>` is bounded on `K`. By Barbalat (J4c), `|w| -> 0`. The
derivative of `w-dot` is bounded on `K`, and `w -> 0`. So `w-dot -> 0`, by the inequality
`sup|f'|^2 <= 4 sup|f| sup|f''|` applied to tails (J4c). Step 4 then gives
`grad_T U(s(tau)) -> 0`.

B4. The CCs in `K` form a compact set, and it is the zero set of `grad_T U` on `K`. So the
distance from `s(tau)` to that set tends to 0. The distance triple `D(s) = (r_12, r_13, r_23)(s)` takes
only finitely many values on CCs: 4 values by J4a. The limit set of `D(s(tau))` is connected,
because it is the limit set of a continuous curve in a compact set. It also lies in this finite
set. So it is one point. So `r_ij / rho` converges to one CC triple.

B5. More: `s(tau)` converges to one rotation class `N`. The configurations with a given CC triple
form one rotation orbit, or two in the plane for Lagrange: the triangle and its mirror image. The
limit set of `s(tau)` is connected, so it lies in one of them. In space, the mirror image of a planar
triangle is a rotation of it.

B6. `nu -> nu_inf`, and `nu_inf^2 = 2 U(s*)`, from step 1 with `w -> 0`. So
`P_inf = 2 U(s*) / M^(3/2)`. In the repo's scale (`sum m |c|^2 = M`) this is `P_inf = 2 U(c) / M`.
There are only finitely many possible values of `P_inf`: one for Lagrange and one for each Euler
ordering. Let `P_max` be the largest.

## 5. Hessians of U on the shape sphere at each CC (checked algebra, hand linear algebra)

At a CC `x` (any scale, `I = |x|^2`, `lam = U(x) / I`), the second derivative of `U` restricted to the
sphere, along a tangent direction `y`, is `Q(y) = <D^2U(x) y, y> + lam |y|^2` (**hand**, J3; this is
the Lagrange function `U + lam |x|^2 / 2`). Rotations give `Q = 0`. What matters is the sign on the
*shape* directions, the tangent directions that are not rotations.

**Lagrange.** By J4b, the three distances are local coordinates on shape space near a triangle.
In them `L = sum m_ij (1 / r_ij + lam r_ij^2 / (2M))`, with `m_ij = m_i m_j`, since
`|x|^2 = sum m_ij r_ij^2 / M`. At the equilateral CC, `lam = M / r^3`. Then `dL / dr_ij = 0` (all
three), and the Hessian of `L` is diagonal with entries `3 m_ij / r^3 > 0`. Checked:
`lagrange_hessian_is_positive`. So `Q > 0` on both shape directions. Both are nondegenerate.

**Euler, along the line.** Displace along the line by `z`, orthogonal to `x` and to the translations.
Here `<D^2U z, z> = 2 sum w_ij (z_i - z_j)^2`, with `w_ij = m_i m_j / r_ij^3`, since `(1/r)'' = 2/r^3`.
So `Q(z) > 0`. Checked: `euler_line_hessian_is_positive`.

**Euler, bending** (a shift `y` perpendicular to the line, orthogonal to the translations and to the
rotation `y = x`). Here `r_ij = |x_i - x_j| + (y_i - y_j)^2 / (2 |x_i - x_j|) + ...`, so
`<D^2U y, y> = -sum w_ij (y_i - y_j)^2 = -<y, L y>`, with `L` the Laplacian of the weights `w_ij`.
The CC equation for a collinear `x` reads `L x = lam m x`. So `x` is an eigenvector of `m^-1 L` with
value `lam`. `1` is one with value 0. `m^-1 L` is self-adjoint in the mass metric, so the third
eigenvector is the bending direction `y ~ (b / m1, -(a + b) / m2, a / m3)`, with value `mu3`. Then
`Q(y) = (lam - mu3) |y|^2`. (**hand**, J3.)

The nonzero eigenvalues are the roots of `mu^2 - T mu + D = 0`, with `T = sum (m_i + m_j) / r_ij^3`
and `D = M (w12 w13 + w12 w23 + w13 w23) / (m1 m2 m3)`. This is the characteristic polynomial of
`m^-1 L`; I checked it in sympy and not in chemlean. So `lam mu3 = D`. Put the line in order 1, 2, 3,
with `r12 = a`, `r23 = b`, `r13 = a + b`. The CC equations give `lam = A = B`, where
`A = (m1+m2)/a^3 - m3 (1/b^2 - 1/(a+b)^2)/a` and `B = (m2+m3)/b^3 - m1 (1/a^2 - 1/(a+b)^2)/b`
(checked: `collinear_relative_accelerations`). The key identity, checked
(`gap_is_the_polynomial`), is

    D - A B = num(a, b, m) / (a^5 b^5 (a + b)^4),

where `num` has 19 terms and only three negative ones: `-5 a^5 b^3 m1 m3`, `-11 a^4 b^4 m1 m3`,
`-5 a^3 b^5 m1 m3`. Four squares cover them:
`(m3 a^4 - m1 b^4)^2`, `6 (m3 a^3 b - m1 a b^3)^2`, `a b (2 m3 a^3 - (5/4) m1 a b^2)^2` and
`a b (2 m1 b^3 - (5/4) m3 a^2 b)^2`. What is left has only plus signs. Checked:
`num_splits_into_squares_and_plus_terms`, `plus_terms_are_positive`, `euler_gap_is_positive`.
So `D > A B` for **every** collinear configuration. At a CC, `A = B = lam`, so
`lam^2 < D = lam mu3`, and `lam < mu3` (`euler_middle_eigenvalue`). So `Q(y) < 0` on bending.

(The bare claim `T > 2U/I` is false for collinear configurations in general. A float search found
ratios near 1/2. So the CC equation is really needed, and it enters through `lam = A = B`.)

Summary: every CC is nondegenerate on shape directions. The table gives the sign of `Q` on the
shape directions.

| CC | plane: shape directions | space: shape directions | number with Q > 0 |
| --- | --- | --- | --- |
| Lagrange | 2, both + | 2, both + (vertical shifts are rotations, J4b) | 2 |
| Euler (each of 3) | line +, bend - | line +, two bends - | 1 |

## 6. Part C: the rest points at infinity and their stable sets

Linearise the reduced flow at a rest point `(s*, 0, nu*)` with `nu* > 0`. Near it, `(s, w)` are
coordinates on `X`, since `nu` is fixed by step 1. The term `|w|^2 s` is of second order, and
`nu - nu*` multiplies `w`, so it drops out too. The linear flow is `sigma-dot = w`,
`w-dot = -(nu*/2) w + Q sigma`, with `Q` self-adjoint as in section 5. It splits into 2-dimensional
blocks, one for each eigenvalue `h` of `Q`: `lam^2 + (nu*/2) lam - h = 0`.

- `h > 0`: one root above 0 and one below (`positive_h_gives_an_unstable_root`; the product of the
  roots is `-h`).
- `h < 0`: both roots have real part below 0 (`negative_h_gives_two_stable_roots`).
- `h = 0` (rotations): roots `0` and `-nu*/2`. The 0 is tangent to the rotation orbit `N` of `s*`,
  which consists of rest points.

So `N x {w = 0, nu = nu*}` is a compact manifold of equilibria. Its only zero eigenvalues are
tangent to it, so it is normally hyperbolic. By H1, the set `W^s(N)` of points of `X` whose forward
orbit converges to `N` is an injectively immersed C^infinity manifold. Its codimension in `X` is the
number of `h > 0`.

**The CP set is exactly `union_N W^s(N) x (0, inf)`.**
"Inside": by B5 and B6, the reduced orbit of a CP motion converges to some `N`. By H1 it then lies in
`W^s(N)`.
"Contains": if the reduced orbit converges to `N`, then `nu -> nu* > 0`. So `r -> infinity`
(step 5), and `t = integral r^(3/2) d tau` runs to infinity. `s` stays near `N`, away from
collisions, and `r_ij = r r_ij(s) -> infinity`.

Count, with `dim X = 2 (dim config - 1)`:

- plane (`dim X = 6`, `E = 0` surface of dim 7): Lagrange, 2 classes (mirror images), codim 2.
  Euler, 3 classes, codim 1.
- space (`dim X = 10`, surface of dim 11): Lagrange, 1 class, `dim N = 3`, codim 2. Euler,
  3 classes, `dim N = 2`, codim 1.

So the CP set lies in a finite union (5 in the plane, 4 in space) of injectively immersed
C^infinity submanifolds of codimension at least 1, the stable manifolds of the rest points at
infinity. Each is a countable union of embedded pieces `phi_{-n}(W^s_loc)`. So the CP set is null,
by H3. This proves claim (C) with C^infinity in place of analytic. Analyticity is the published
claim; it is not shown here, and nothing below needs it.

Remark. Codim >= 1 needs only one `h > 0` at each CC (line direction or Lagrange), plus H2. It does
not need the bending sign. The bending sign is needed for normal hyperbolicity, and so for the exact
codimensions.

## 7. Part D: nowhere dense, by an open dichotomy

Let `N0 > 0` be the number `N` of `fact_zero_one_leaves`. It depends on the masses only. Define

    HE' = { z in the E = 0 surface : for some t0 >= 0, the motion from z has no collision on
            [0, t0], and at t0, u > 0 and P > N0 }.

1. `HE'` is **open**. The flow map is defined and continuous on the open set of states with no
   collision up to time `t0`. The conditions at `t0` are strict inequalities of continuous
   functions.
2. `HE'` and CP are disjoint. At `t0`, `P >= N0` and `u > 0`. Then `u` stays positive (`P` never
   falls while `u > 0`, so `P > 0`, so `u != 0`), and `P >= N0` from then on. By
   `fact_zero_one_leaves`, a pair stays bound, which is not CP. This holds as long as there is no
   collision. A CP motion has none.
3. A state with no collision and not in `HE'` is CP. By J1, `u > 0` comes and stays, and `P` then
   never falls. `P` can never pass `N0` while `u > 0`, so `P` has a top. By `fact_zero_all_part`,
   all three part, so the motion is CP.

So the `E = 0` surface is the disjoint union of CP, `HE'`, and the colliding states outside `HE'`.
Hence `F = (E = 0 surface) \ HE'` is **closed**, and `CP ⊂ F ⊂ CP ∪ Hit`.

- Given H4 (Hit null), `F` is closed and null, so it has empty interior. So CP is nowhere dense in
  the `E = 0` surface.
- In the complement `C` of the hit set: CP `= C \ HE'` is relatively closed in `C`. If an open `V`
  met `C` only in CP, then `V ⊂ CP ∪ Hit`, which is null, so `V` would be empty. So CP is nowhere
  dense in `C` too. This is the claimed (D), and it rests on H4.

Why H4 is believed (sketch, not shown). A triple collision forces angular momentum 0 (Sundman).
`{L = 0}` is the zero set of a polynomial that is not identically 0, so it is null. Binary collisions
form, after Levi-Civita or KS regularisation, the flow-out of a submanifold of codimension
`dim(position)`. That flow-out has codimension at least 1. H3 then gives null. The regularisation
step is quoted, not read.

## 8. Corrected statement

Planar or spatial Newtonian three-body problem, masses `> 0`, centre fixed, `E = 0`. Let a motion
have no collision on `[0, infinity)` and all `r_ij -> infinity`. Then:

1. `P = rho rho'^2` increases to `P_inf = 2 U(c) / M`, finite and positive. Here `c` is one
   central configuration, scaled by `sum m |c|^2 = M`. Also `rho ~ (9 P_inf / 4)^(1/3) t^(2/3)`,
   and `u ~ (2/3)(9 P_inf / 4)^(1/3) t^(-1/3) -> 0`.
2. `(r_12, r_13, r_23) / rho` converges to the triple of that one CC. The configuration `x / rho`
   converges to its rotation class, and `w -> 0`.
3. (H1, H3) The set of initial states of such motions is the disjoint union, over the 5 (plane) or
   4 (space) rotation classes of CCs, of injectively immersed C^infinity submanifolds of the `E = 0`
   surface. Lagrange pieces have codimension 2 and Euler pieces codimension 1. The set is null.
4. (with H4) The set is nowhere dense in the `E = 0` surface and in the complement of the hit set.
   With no hypothesis, its union with the colliding states outside `HE'` is closed.
5. (exact dichotomy) Every non-colliding `E = 0` motion is CP, or it reaches `u > 0, P > N0` (a bound
   pair, and an escaper with speed to spare), and never both. Finer: if at some moment `u > 0` and
   `P > P_max` (B6), the motion is not CP.

"Analytic" (as stated) is not shown. "Nowhere dense *because* it is a finite union of immersed
manifolds" is a wrong inference, though the conclusion is true.

## 9. What this does for node F3

- **The structural reason.** CP is the closed (relative to non-hit states), null, nowhere dense
  complement of the open set `HE'`. So any open set that contains a CP state also contains `HE'`
  states. Near an Euler CP state, the codimension-1 manifold locally separates states, and states
  on both sides can be in `HE'`. That is a heuristic, not shown: which pair binds on each side is
  not worked out. An interval-checkable certificate, which needs an open set of states with one fate,
  cannot be built around a CP state. Speed tests also fail on CP orbits, since `u -> 0` (A3).
- **Which nearby orbits are certified.** Every non-colliding state that is not CP is in `HE'`. So
  it is eventually caught by the open test "`u > 0` and `P > N0`". The sharper test "`u > 0` and
  `P > P_max`" also excludes CP. But by itself it does not give a bound pair, and a further step to
  `P > N0` is still needed. The loose-pair clearance of the binary after escape is a separate
  matter (`LEAF_B.md`, F1/F2).
- This leaf does not settle clearance for CP orbits themselves. That is the other half of F3.

## 10. What is left (strictly smaller than the lemma)

1. H1 for this flow (quoted textbook theorem; its hypotheses, compact `N` and normal hyperbolicity,
   are checked in sections 5 and 6).
2. H4: collision states at `E = 0` are null (Saari 1971, quoted). Only part D needs it.
3. Analyticity of `W^s(N)`, if the analytic form is wanted. Nothing in F3 uses it.
4. J4a: the classification of three-body CCs and the uniqueness of the Euler ratio for each order
   (textbook). B4 needs only that there are finitely many CC distance triples.
5. Optional: put the characteristic polynomial of `m^-1 L` into chemlean (it was checked in sympy
   only), and the vector form of the reduced flow (section 2, steps 2 to 4).
