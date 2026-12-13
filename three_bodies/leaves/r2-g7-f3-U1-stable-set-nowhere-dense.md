# r2-g7-f3-U1: the stable set of an Euler central configuration has empty interior

Node F3, kind new-math. Serves `g7-f3`. Status: **proved-conditional.** Every algebraic step is
checked by program. The analysis rests on four named `sorry`s: two textbook facts (H1, H3), one
repo join (Part B of `f3-cp-structure`) and one by-hand check (the slices). No float is used as proof.

Program: [r2-g7-f3-U1-stable-set-nowhere-dense.chem.py](r2-g7-f3-U1-stable-set-nowhere-dense.chem.py).
`uv run chemlean` passes (19 theorems, 5 resting on `sorry`, 3 on assumptions). `--sorries` lists four.

## Joins made by reading, and sources

| Item | Status |
| --- | --- |
| McGehee, Invent. Math. 27 (1974); Marchal and Saari (1976); Saari and Hulkower (1981); Moeckel | Named. **NOT read.** Nothing rests on them. The reduced equations below are derived here from scratch. |
| H1. Stable manifold theorem for a compact normally hyperbolic manifold of equilibria (Fenichel; Hirsch, Pugh, Shub). Classical stable manifold theorem for a hyperbolic equilibrium. | **Quoted, not read.** Sorry `normally_hyperbolic_stable_manifold`. |
| H3. A countable union of C^1 submanifolds of positive codimension is Lebesgue-null, so has empty interior. Fubini for the product with `(0, inf)`. | **Recalled, not looked up.** Sorry `countable_union_of_codim_one_pieces_is_null`. |
| `f3-cp-structure` Parts B and C (CP orbit converges, in the reduced flow, to one rotation class of CCs). | **Read, in this repo.** Hand proof there (Barbalat). Not re-run. Sorry `cp_euler_orbit_converges_in_reduced_flow`. |
| `r2-g7-f3-U1-hessian-index-euler` (Q is diagonal with values `0`, `2 mu3 + lam`, `lam - mu3`; `mu3 > lam`). | **Read, in this repo.** Its program (D > A B) was run there. Used here as the hypothesis `lam > 0`, `mu3 > lam`. |
| J1. The reduced flow (section 2). | Derived by hand here, nothing quoted. |
| J4. Slices are invariant submanifolds (section 6). | By hand. Sorry `slices_are_invariant_manifolds_with_the_same_equilibrium`. |
| Float run (evidence only). A numerical Jacobian of the reduced flow at the Euler point agreed with the section 4 formula to 5 digits, for masses (1,1,1), (1,2,3), (0.3,5,1.7). Script not kept. | Evidence, not proof. |

## 0. The statement, made exact

Planar problem, `G = 1`, masses `m_i > 0`, centre of mass at rest at 0. `E = 0`. Three Euler
classes, one for each middle body.

`W_E` is the set of `E = 0` states with no collision on `[0, inf)`, all `r_ij -> inf`, and
`r_ij / rho` tending to the distance ratios of the Euler CC of class `E`.

**Theorem U1.** In each of the three spaces

1. `S = {E = 0}` (dimension 7),
2. `S_0 = {E = 0, L = 0}` (dimension 6, with the relative topology),
3. `S_c = {E = 0, collinear}` (dimension 3, with the relative topology),

the set `W_E` (intersected with the space) is contained in a countable union of embedded
submanifolds of codimension 1 (codimension one **in that space**). So it is Lebesgue-null there
and has **empty interior** there. Equivalently, its complement is dense.

This needs only: one eigenvalue of the linearisation with positive real part, in the normal
direction. The linearisation is written out in section 4. It has **exactly one** such eigenvalue
in each space.

Corollary (what the earlier leaf asked for). Every state of `W_E` is a limit of states whose
orbits do not tend to Euler. So an open set of `E = 0` orbits never tends to Euler.

Not in U1: that `W_E` is non-empty (it contains the homothetic Euler orbits, which are collinear,
so it is non-empty in all three spaces), the spatial problem (remark in section 7), and the
Lagrange case (codimension 2, not asked).

## 1. Why the rest of the leaf is worth doing

The earlier leaf `f3-no-open-clearance-near-euler-cp` says: if `W_E` had interior, an open set of
`E = 0` orbits would all tend to Euler. None would have a hit. No nearby orbit would be near the
pair. U1 closes that door. It is also the base for "Euler pieces have codimension 1" in
`f3-cp-structure`. Here that count is re-derived from the linearisation and not from memory.

## 2. The reduced equations, from scratch (hand, J1)

Configuration `x` in the centred plane (dimension 4). Mass inner product
`<a, b> = sum m_i a_i . b_i`. `U = sum m_i m_j / r_ij`. The equation is `x'' = grad U(x)`, gradient
in this metric. `U` has degree -1, so

    <x, grad U(x)> = -U(x),   grad U(c x) = c^-2 grad U(x),   D grad U(x) x = -2 grad U(x).

Energy 0: `|x'|^2 / 2 = U(x)`. Put `r = |x|`, `s = x / r`, `v = r^(1/2) x'`, `nu = <s, v>`,
`w = v - nu s` (so `<s, w> = 0`), and a new time `d tau = r^(-3/2) dt`. A dot is `d / d tau`.

1. `r' = <s, x'>` in real time, so `r^(1/2) r' = nu`, and in the new time `r-dot = r nu`.
2. `s-dot = r^(3/2) (x' / r - x r' / r^2) = r^(1/2) x' - s r^(1/2) r' = v - nu s = w`.
3. `v-dot = r^(3/2) (r^(1/2) x')' = (1/2) r r' x' + r^2 grad U(x) = (nu / 2) v + grad U(s)`.
   (`r r' x' = (r^(1/2) r')(r^(1/2) x') = nu v`, and `r^2 grad U(rs) = grad U(s)`.)

So the flow of `(s, v)` does not involve `r`:

    s-dot = v - <s, v> s,      v-dot = (<s, v> / 2) v + grad U(s).          (R)

`|s| = 1` is invariant. `E~ = |v|^2 / 2 - U(s)` satisfies `E~-dot = nu E~` (program:
`energy_zero_is_invariant`, uses `<grad U, s> = -U`). So `E~ = 0` is invariant too. Let

    X = { |s| = 1, E~ = 0 } = { |s| = 1, nu^2 + |w|^2 = 2 U(s) }.

`(r, s, v)` is a diffeomorphism from `{E = 0, no collision}` onto `X x (0, inf)`, with
`x = r s` and `x' = r^(-1/2) v`. `dim X = 6` in the plane. Since `U > 0`, `(nu, w) != 0` on `X`.

Angular momentum. With `J` the rotation by 90 degrees, `L = <x, J x'> = r^(1/2) Lam`, with
`Lam = <s, J w>`. Since `L` is constant and `r^(1/2)-dot = (nu / 2) r^(1/2)`:

    Lam-dot = -(nu / 2) Lam.                                                   (S)

(Program: `spin_decay_matches_rotation_block`. This is a consistency check on the sign of the
damping in section 4.)

**Equilibria.** `s-dot = 0` gives `w = 0`. `v-dot = 0` gives `(nu^2 / 2) s + grad U(s) = 0`, with
`nu^2 = 2 U(s)`. That is `grad U(s) = -U(s) s`: exactly the central configuration equation.
So the equilibria with `nu > 0` are `N x {w = 0, nu = nu*}` with `nu*^2 = 2 U(s*)`, one circle `N`
(the rotation orbit of `s*`) for each Euler class. Reversing the order of bodies is a rotation by
pi, so one circle per class.

## 3. The Euler data (from the earlier leaf, read)

Order 1, 2, 3 on the line, `s* = (x, 0)` with `I = |x|^2 = 1`, so `lam = U(s*) / I = U(s*)`, and
therefore **`nu*^2 = 2 lam`**. Let `L_w` be the weighted Laplacian of the weights
`w_ij = m_i m_j / r_ij^3` and `N_w = M^-1 L_w`. Its eigenvalues are `0` (vector 1), `lam` (vector
`x`) and `mu3` (vector `y3`). The earlier leaf shows `mu3 > lam > 0` (the identity `D - A B > 0`,
checked in its program).

The Hessian of `U` on the unit sphere at the CC, in the mass metric, is
`Q = P (D^2 U) P + lam` on `T = s*^perp`. (Derivation: for a unit sphere and a critical point of
`U`, `Hess_S U = P D^2 U P - <grad U, s*> Id = P D^2 U P + U Id`. Hand.) `T` has the basis
`(0, x)`, `(y3, 0)`, `(0, y3)` (x-parts and y-parts). `Q` is diagonal on it:

| Direction | Name | `Q` value `h` |
| --- | --- | --- |
| `(0, x)` | rotation, tangent to `N` | `0` |
| `(y3, 0)` | along the line | `2 mu3 + lam > 0` |
| `(0, y3)` | bending, across the line | `lam - mu3 < 0` |

(Rotation: `-x.L_w x + lam |x|^2 = 0` since `L_w x = lam M x`. Program:
`euler_signs_from_hessian_leaf`.) Equal masses: `lam = 5 sqrt2 / 2`, `mu3 = 6 sqrt2`,
`h = 29 sqrt2 / 2` and `-7 sqrt2 / 2`.

## 4. The linearisation, written out

Perturb the equilibrium `p* = (s*, v* = nu* s*)`: `s = s* + sigma`, `v = nu* s* + eta`. On the
tangent space of `X` at `p*`:

* `|s| = 1` gives `<s*, sigma> = 0`.
* `dE~ = <v*, eta> - <grad U(s*), sigma> = nu* <s*, eta> + U <s*, sigma> = nu* <s*, eta>`. So
  `<s*, eta> = 0`.

Set `omega = eta - nu* sigma`, the first-order change of `w`. Then `omega` is tangent too:
`<s*, omega> = 0`. So `(sigma, omega) in T x T`, dimension 6.

From (R): `sigma-dot = eta - nu* sigma = omega`. From (R) again, with `D grad U(s*) = H`:

    eta-dot = (nu* / 2) eta + H sigma    (the term (<s,v>/2) v changes by (nu*/2) eta + 0, since delta nu = <s*, eta> = 0)
    omega-dot = eta-dot - nu* sigma-dot = (nu*/2)(omega + nu* sigma) - nu* omega + H sigma
              = -(nu*/2) omega + (nu*^2 / 2 + H) sigma.

With `nu*^2 / 2 = U` and the tangential projection (`<s*, H sigma> = <H s*, sigma> = 2U <s*, sigma> = 0`
by `D grad U(s*) s* = -2 grad U(s*) = 2 U s*`), the equation on `T x T` is

> **`sigma-dot = omega`,  `omega-dot = -(nu* / 2) omega + Q sigma`,   `nu*^2 = 2 U(s*)`,   `Q = Hess_S U(s*)`.**   (Lin)

(Program: `omega_equation_scalar_part` checks the scalar step.) Rotation invariance gives the
same linearisation at every point of `N`, conjugated by the rotation.

Blocks. In an eigenvector `y` of `Q` with `Q y = h y`, put `(sigma, omega) = (alpha y, beta y)`:

    ( alpha )'   ( 0    1   ) ( alpha )
    ( beta  )  = ( h  -nu*/2 ) ( beta  ),      p(x) = x^2 + (nu*/2) x - h.

Program: `block_characteristic_polynomial`, and `eigenvector_is_a_shape_direction` (a root `x` has
eigenvector `(sigma, omega) = (y, x y)`).

| Block | `h` | Roots of `p` | Count |
| --- | --- | --- | --- |
| rotation `(0, x)` | `0` | `0` and `-nu*/2` | one zero, one stable |
| line `(y3, 0)` | `2 mu3 + lam > 0` | one root `> 0`, one `< 0` | **one unstable**, one stable |
| bend `(0, y3)` | `lam - mu3 < 0` | both real parts `< 0` | two stable |

Why (checked): `p(0) = -h` and `p(1 + h) > 0`, and `p` strictly increases on `x >= 0`, so for
`h > 0` there is exactly one positive root `r`, and the other root is `-nu*/2 - r < 0`
(`positive_h_gives_exactly_one_positive_root`, `other_root_is_minus_a_minus_r`). For `h < 0`,
`p > 0` on `x >= 0`, so no root has `Re >= 0` for real roots, and `p(x) = (x + nu*/4)^2 - (nu*^2/16 + h)`
shows that complex roots have real part `-nu*/4 < 0`
(`negative_h_gives_two_stable_roots`). For `h = 0`, `p = x (x + nu*/2)`
(`rotation_block_has_simple_zero`).

Explicit roots, `a = nu*/2`: `x = -a/2 +- sqrt(a^2/4 + h)`. With `nu*^2 = 2 lam`, `a^2/4 = lam / 8`:

    line:  a^2/4 + h = 9 lam / 8 + 2 mu3 > 0       (always two real roots)
    bend:  a^2/4 + h = 9 lam / 8 - mu3             (complex iff mu3 > 9 lam / 8)

(Program: `euler_block_discriminants`.) Equal masses, `k = sqrt 2`: `nu*^2 = 5k`, and
`a^2/4 + h` is `237 k / 16 > 0` (line) and `-51 k / 16 < 0` (bend): the line roots
are `-nu*/4 +- sqrt(237 k / 16)`, about `3.912` and `-5.242`, the bend roots are
`-nu*/4 +- i sqrt(51 k / 16)`, about `-0.665 +- 2.123 i`. (Program: `equal_mass_linearisation`.
The decimals are float evidence only, matching the numerical Jacobian.)

**Count in the plane.** `dim T x T = 6`: one zero (tangent to `N`), one unstable, four stable.

## 5. The unstable root is transverse, never along the manifold

The task asks: what if the unstable eigenvalue lies along `N`?

**It cannot.** `N` is a manifold of equilibria, so the vector field vanishes along it. So the
tangent `TN` is in the kernel of the linearisation. If `A v = x v` with `v` in `TN`, then
`x v = A v = 0`, so `x = 0` (or `v = 0`). So an eigenvector with `x != 0` is never in `TN`. In
addition the kernel is exactly `TN`: in the blocks the only zero root is the simple zero of the
rotation block (`rotation_block_has_simple_zero`), and `Q` has no other kernel (the earlier leaf
shows the shape directions are nondegenerate). The unstable eigenvector is `(sigma, omega) = (y_line, x_+ y_line)`, where `x_+ > 0` is the positive root and `y_line = (y3, 0)`. Its `sigma` part is the line direction, orthogonal to
`(0, x)` in the mass metric. So it is **transverse to `N`**: `T(p*) = TN + E^s + E^u` with
`dim E^u = 1`.

What would change if it did not hold:

* If some shape direction had `h = 0` (a second zero root), `N` would not be normally hyperbolic. Then
  H1 does not apply. One would use the **centre-stable manifold** theorem. It still gives a
  codimension-1 set containing all orbits that stay near `N`, because the unstable root from the
  line direction is there regardless of the bend sign. So the *empty interior* part of U1
  survives. Only the exact dimension count would need more. That case does not occur at an Euler
  CC (checked in the earlier leaf), so it is a remark, not used.
* If no `h` were positive, `W_E` would be open near `N`. That is the failure mode U1 excludes. The
  sign of the line direction (`2 mu3 + lam > 0`, no computation, `mu3 > 0` and `lam > 0`) is what
  excludes it. The mirror of the sign would be a sink.

## 6. From the linearisation to the sets (H1, H3, hand)

**The reduced flow of `X`** is a smooth flow `Phi^tau` on the manifold `X` (near `nu > 0`, away
from collisions). Let `N*` be an Euler circle with `nu* > 0`. `N*` is compact. By section 4 the
linearisation on `T X` at each point of `N*` has the zero root with multiplicity 1 on
`TN*`, and all other roots off the imaginary axis. So `N*` is a **compact normally hyperbolic
manifold of equilibria**. By H1:

* the points of `X` whose forward orbit converges to `N*` form `W^s(N*)`, an injectively
  immersed manifold of dimension `dim N* + n_s = 1 + 4 = 5`, so **codimension 1 in `X`** (`dim X = 6`);
* `W^s(N*) = union over integers n >= 0 of (Phi^n)^-1 (W^s_loc)`, where `W^s_loc` is the local
  stable set, an embedded disc bundle over `N*` of codimension 1. `Phi^n` is a diffeomorphism from its open domain.
  So each piece is an embedded codimension-1 submanifold, and there are countably many.

By H3 each piece is null, so `W^s(N*)` is null and has empty interior in `X`. With `S = X x (0, inf)`
the same holds in `S`.

**`W_E` lies inside `W^s(N*) x (0, inf)`.** A state of `W_E` is CP with Euler limit shape. By
Part B and the 'Inside' step of Part C in `f3-cp-structure` (**sorry**
`cp_euler_orbit_converges_in_reduced_flow`), its reduced orbit tends to one rotation class
of CCs, namely `N*`, with `w -> 0` and `nu -> nu* > 0`. (Convergence of the shape alone does
not give `w -> 0`, `nu -> nu*`. That is Part B, by Barbalat.) So `W_E` is in the product, and a subset of a
set with empty interior has empty interior. This proves part 1 of U1.

**Part 2, the slice `L = 0`.** From (S), `L = 0` iff `Lam = <s, J w> = 0` (`r > 0`). Let
`Y = X cap {Lam = 0}`. Then `{E = 0, L = 0} = Y x (0, inf)`.

* `Y` is a submanifold of `X` of dimension 5: `d Lam = <s, J delta w> + <delta s, J w>`, and at
  any point `delta w = eps J s` is allowed (tangent to the sphere, `nu` adjusts), so `d Lam != 0`.
  By (S) `Y` is invariant. It contains `N*` (`w = 0`).
* The linearisation on `T Y` at `p*` is (Lin) with the `omega`-component along `(0, x)` removed.
  `T Y = { omega perp J s* }`; `sigma` along `(0, x)` stays (that is `TN*`, a constant). It is
  invariant: `sigma_rot-dot = omega_rot = 0`.
* So on `Y` the roots are: one zero, one unstable, three stable. `N*` is normally hyperbolic in `Y`.
  H1 in `Y`: `W^s_Y` has dimension `1 + 3 = 4`, **codimension 1 in `Y`**.
* The set of points of `Y` that converge to `N*` is the same set as `W^s(N*) cap Y`, so
  `W_E cap {L = 0}` is inside `W^s_Y x (0, inf)`. Null, empty interior in `S_0`.

**Part 3, the collinear slice.** The reflection `R: y -> -y` commutes with the flow (U is invariant)
and its fixed set is the collinear configurations with collinear velocity. In the collinear
reduced flow, `s` lies on a circle `S^1` (centred collinear configurations, dimension 2), `w` is one
number, and `X_c` has dimension 2. The equilibria `s = +-x` (the two orders) are **isolated**,
because `N* cap X_c` is two points. The linearisation is only the line block:

    ( alpha )'   ( 0    1   ) ( alpha )
    ( beta  )  = ( h_line  -nu*/2 ) ( beta  ),   h_line = 2 mu3 + lam > 0.

Its roots are one positive and one negative: **a hyperbolic saddle**, and the classical stable
manifold theorem (H1, hyperbolic case) applies. `W^s` is a 1-dimensional immersed curve, codimension 1
in `X_c`. A collinear state whose orbit tends to `N*` tends to the closed set `N* cap X_c`, which is
finite, so it tends to one of the two points. So `W_E cap S_c` lies in a countable union of
embedded arcs in `X_c x (0, inf)`. Null, empty interior in `S_c`.

(The `sorry` `slices_are_invariant_manifolds_with_the_same_equilibrium` holds: the
submersion check for `Lam`, and invariance of the two slices. The program counts the
dimensions in `codimension_one_everywhere`.)

## 7. Dimension table, and remarks

| Space | `dim X` (or slice) | zero (`dim N`) | unstable | stable | codim of `W^s` |
| --- | --- | --- | --- | --- | --- |
| plane, `E = 0` | 6 | 1 | 1 | 4 | 1 |
| plane, `E = 0, L = 0` | 5 | 1 | 1 | 3 | 1 |
| collinear | 2 | 0 | 1 | 1 | 1 |
| space (remark) | 10 | 2 | 1 | 7 | 1 |

(Program: `codimension_one_everywhere`.)

**Spatial remark.** Not asked and not proved. The same linearisation (Lin) holds in space. The
tangent space `T` has dimension 5: two rotation directions (`dim N = 2`), one line, two bending
directions (both `h = lam - mu3 < 0`, by the same 2-dimensional Hessian). The count then gives codimension 1.
Not checked beyond the count. That the two bending Hessian values are equal to the planar one is by symmetry (rotation about the line), a hand claim not shown here.

**What U1 does not give.**

* Not that `W_E` is a single manifold, nor its closure. Only that the complement is dense. The stable manifold may
  accumulate on itself (it is immersed, not embedded). That does not matter here.
* It does not say what the nearby orbits do. That is U2 (departure with small spin), not here.
  It does not say which side of `W^s` the orbits that bind a pair lie on.
* It does not use or give any result on Lagrange (`W^s(Lagrange)` has codimension 2, from two
  positive Hessian values, and is not asked).
* The set is not known to be closed. `f3-cp-structure` shows `CP union Hit` is closed, not `W_E`.

## 8. Verdict

**Proved-conditional.** The statement is true as written. The equation of the linearisation is
(Lin): `sigma-dot = omega`, `omega-dot = -(nu*/2) omega + Q sigma`, `nu*^2 = 2 U(s*)`, with block
polynomial `x^2 + (nu*/2) x - h`. The unstable root is real, simple, and transverse to the manifold
of equilibria. The unstable direction along the manifold cannot happen (section 5).

Open parts, all named:

1. `normally_hyperbolic_stable_manifold` (H1): textbook, quoted, not read.
2. `countable_union_of_codim_one_pieces_is_null` (H3): textbook measure theory.
3. `cp_euler_orbit_converges_in_reduced_flow`: Parts B and C of `f3-cp-structure`, hand proof in the repo.
4. `slices_are_invariant_manifolds_with_the_same_equilibrium`: by hand, section 6.

None of them is a gap in the argument of U1 itself. If the stable manifold theorem is not accepted as
quoted, U1 is not proved. Nothing here weakens the claim.
