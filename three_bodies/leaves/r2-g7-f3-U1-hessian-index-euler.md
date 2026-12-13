# r2-g7-f3-U1: each Euler central configuration is a saddle of U-tilde (Morse index 1)

**Status: proved-conditional on hand joins only.** No `sorry`. Every algebraic step is
checked by program; the calculus steps (J1 to J4) are hand joins, listed below.
The statement is true as written, with the metric fixed (see "Statement").

Program: [r2-g7-f3-U1-hessian-index-euler.chem.py](r2-g7-f3-U1-hessian-index-euler.chem.py).
`uv run chemlean` passes (13 theorems, 2 resting on a `given`). `--sorries` lists none.

## Sources and joins

| Source | Status |
| --- | --- |
| Smale, Palmore (Morse index of central configurations) | Named. **Not read.** Nothing rests on them. |
| Moeckel, notes on central configurations | Named. **Not read.** Nothing rests on them. |
| The earlier leaf `f3-cp-structure` (same Hessian split, J2 and J3 there) | Read, in this repo. Its polynomial `num` is re-derived and re-checked here; nothing is imported. |

Joins made by reading (no program checks them). Also by reading: in `transverse_negative_longitudinal_positive`, `A`, `B`, `D` are fresh unknowns, so the link from `gap_is_positive` to its `given` `D > A B` is by hand.

* J1. At a critical point, the Hessian of U-tilde equals the Hessian of U on the sphere
  `{I = 1, centre 0}`, which is `D^2 U + lam M` on tangent vectors, `lam = U / I`.
  Section 2.
* J2. The planar Hessian of `1/|d|` at `d = (dx, 0)` is `diag(2, -1) / |dx|^3`.
  Plain differentiation: `D^2 (1/r) = (3 d d^T - r^2 Id) / r^5`.
* J3. Both tangent directions are the third eigenvector `y3` of `N = M^-1 L`. Section 3.
* J4. `lam mu3 = D`: the product of the nonzero eigenvalues of a 3 by 3 matrix with `det = 0`
  is its second symmetric function. The program checks `det N = 0` and `e2(N) = D`.
* J5. Passing from `{I = 1}` to the shape sphere (mod rotation) does not change the
  Hessian on the horizontal space (section 2).
* J6. The collinear shapes form a circle on the shape sphere with three arcs, one per
  middle body (section 5). Used only for the "global minimum on the arc" remark.

## Statement

Planar problem, `G = 1`, `m_i > 0`. Let `q` be in the plane, centre of mass 0, `I = sum m_i |q_i|^2`,
`U = sum m_i m_j / r_ij`, `U~ = U sqrt(I)`. `U~` is invariant under scaling and rotation, so it is a
function on the shape sphere `S = {I = 1} / SO(2)`. Give `S` the metric induced from the mass
metric `|v|^2 = sum m_i |v_i|^2` (horizontal vectors on `{I = 1}`). The signs below do not depend on
this choice; the equal-mass numbers do, by a constant factor.

**Theorem.** Let `q` be a collinear central configuration (CC): `grad U = -lam M q`, points on a line.
Then the Hessian of `U~` at `[q]` is diagonal in the longitudinal and transverse directions, with

* longitudinal eigenvalue `(2 mu3 + lam) > 0`,
* transverse eigenvalue `(lam - mu3) < 0`,

where `lam = U / I > 0`, and `mu3 > lam` is the third eigenvalue of `M^-1 L` (section 3). So the
Hessian is nondegenerate, has one negative and one positive eigenvalue, and the Morse index
is 1. Equal masses, `I = 1`: eigenvalues `29 sqrt2 / 2` and `-7 sqrt2 / 2`.

Corollary (hand, section 5). On each of the three collinear arcs, `U~` has exactly one critical
point (this is the Euler CC of that arc), and it is the strict minimum of `U~` on the arc.

## 1. Set-up

Take the collinear line as the x-axis, order `1, 2, 3` left to right, `r12 = a`, `r23 = b`,
`r13 = a + b = c`. Weights `w_ij = m_i m_j / r_ij^3 > 0`. `L` is the weighted graph Laplacian
`(L u)_i = sum_j w_ij (u_i - u_j)`, so `u.L u = sum_{i<j} w_ij (u_i - u_j)^2` and `L 1 = 0`.
Let `N = M^-1 L`; it is self-adjoint for the mass inner product, `N 1 = 0`, and `N` is
positive on `1^perp` (all `w_ij > 0`, graph connected).

Along the line `d/dx_i (1/|x_i - x_j|) = -(x_i - x_j)/r^3`, so
`(grad U)_i = -sum_j m_i m_j (x_i - x_j)/r_ij^3 = -(L x)_i`. The CC equation `grad U = -lam M q`
becomes `L x = lam M x`, i.e. **`N x = lam x`** with `x` the centred positions. Taking the mass
inner product with `x`: `lam I = x.L x = sum w_ij r_ij^2 = U`. So `lam = U / I > 0`
(program: `euler_relations_for_x` checks the gap form, `lam = A = B`).

## 2. The Hessian (hand, J1, J2, J5)

`U` is homogeneous of degree -1. On the sphere `{I = 1}`, the Lagrangian `U + (lam/2)(I - 1)`
has gradient `grad U + lam M q = 0` at `q` (that is the CC equation), and Hessian `D^2 U + lam M`.
On tangent vectors `v` (those with `<v, q>_M = 0`) the sphere's Hessian is this form, because
the first-order term of the constraint is the gradient of the Lagrangian, which vanishes.

`U~` is `U` on the sphere and is degree 0, so its Hessian on the sphere is the same form.
`U` is rotation invariant, so the rotation direction `J q` (J = rotation by 90 degrees) lies in
the kernel of the form, and the Hessian on the quotient is the form restricted to the
horizontal space `H = {v : <v, q>_M = 0, <v, Jq>_M = 0}`. Both `q` and `Jq` are orthogonal
to the translation directions, and translations are removed by centring.

Dimension count: `{centre 0}` has dimension 4, minus radial, minus rotation: `H` has dimension 2.

By J2, for `v = (u, y)` (x-components `u`, y-components `y`, both in `R^3`):

    D^2 U (v, v) = 2 u.L u  -  y.L y.

So `Hess(v, v) = [2 u.L u + lam |u|^2_M] + [-y.L y + lam |y|^2_M]`: no cross term.

## 3. Both tangent directions are y3 (J3)

`H` is `{(u, y)}` with: centre `sum m u = sum m y = 0` (translations removed), `<u, x>_M = 0`
(orthogonal to `q`, since `q = (x, 0)`), and `<y, x>_M = 0` (orthogonal to `Jq = (0, x)`).
So both `u` and `y` lie in `{1, x}^perp` (mass-orthogonal), which is one-dimensional, spanned by the third
eigenvector `y3` of `N`. Therefore `H` is spanned by `(y3, 0)` (longitudinal) and `(0, y3)` (transverse),
and the Hessian is diagonal:

* longitudinal: `2 mu3 |y3|^2 + lam |y3|^2 = (2 mu3 + lam)|y3|^2`;
* transverse: `-mu3 |y3|^2 + lam |y3|^2 = (lam - mu3)|y3|^2`;

where `N y3 = mu3 y3`. The eigenvalues of `N` are `0` (vector 1), `lam` (vector x), `mu3`.

**Longitudinal positivity.** `mu3 > 0` (N positive on `1^perp`) and `lam > 0`. So `2 mu3 + lam > 0`.
No computation is needed. (Program: `transverse_negative_longitudinal_positive`.)

## 4. Transverse negativity: `mu3 > lam`

`mu3` and `lam` are the two roots of `mu^2 - T mu + D`, where `T = tr N` and `D = e2(N)`
(`det N = 0`; checked: `determinant_vanishes`, `second_symmetric_function_is_D`, and
`trace_is_sum_of_pair_terms`). Here

    D = M (w12 w13 + w12 w23 + w13 w23) / (m1 m2 m3).

Let `A = (m1 + m2)/a^3 - m3 (1/b^2 - 1/c^2)/a` and `B = (m2 + m3)/b^3 - m1 (1/a^2 - 1/c^2)/b`.
The accelerations give: second row minus first row of `N x = lam x` reads `a A = lam a`, and
third minus second reads `b B = lam b` (program: `euler_relations_for_x`). So at a CC
**`lam = A = B`**.

**Key identity (checked, `gap_is_the_polynomial`):**

    (D - A B) a^5 b^5 (a + b)^4 = num(a, b, m1, m2, m3),

where `num` is the explicit degree-8 polynomial in the file, valid for all positive `a, b, m_i`
(not only CC). **Key inequality (checked, `gap_is_positive`):** `num` is four squares plus terms
with positive coefficients (the negative monomials `-5 a^5 b^3 m1 m3`, `-11 a^4 b^4 m1 m3`,
`-5 a^3 b^5 m1 m3` are absorbed by `(m3 a^4 - m1 b^4)^2`, `6(m3 a^3 b - m1 a b^3)^2` and two
cross squares; the leftover is `(3 - 25/16) a^5 b^3 m3^2` and similar, all positive). So `D > A B`.

At a CC: `lam mu3 = D > A B = lam^2`. Since `lam > 0`: **`mu3 > lam`**. Hence `lam - mu3 < 0`.

Note the hypothesis "CC" is genuinely used: `lam` is an eigenvalue of `N` only at a CC, so
`lam mu3 = D` and `lam + mu3 = T` hold only there. (At a CC, `mu3 > lam` is the same as
`lam < T / 2`.) An earlier draft claimed that `lam < T / 2` fails for small `a`; that was wrong,
because `I` stays of order 1 as `a -> 0` with `b` fixed, and was removed. The step is not used.

## 5. The corollary: unique minimum on each arc (hand, J6)

Collinear shapes: `x` on the unit ellipse (mass metric) in the centred plane `R^2`, mod `x ~ -x`
(rotation by pi). The 3 binary collisions are 3 points on this circle (mod sign: 6 points mod
sign is 3), and between consecutive collisions is an arc of fixed order of bodies.
`U~ -> infinity` at the ends of each arc.

The collinear shape circle is the fixed set of the reflection `y -> -y`, and `U~` is invariant
under it. So a critical point of `U~` restricted to the arc has zero transverse gradient
(odd) and is a critical point of `U~`, i.e. a collinear CC. By section 3 every such critical point has
longitudinal Hessian `> 0`, a strict local minimum on the arc. A continuous function on an interval,
tending to infinity at both ends, has a minimum, so a critical point exists. If there were two
critical points `p < q`, both strict local minima, the maximum of the function on `[p, q]` would be at an
interior point, a critical point that is a local maximum, contradicting that every critical point
is a strict local minimum. So the Euler CC of each arc is unique (this reproves Moulton's count)
and is the global minimum of `U~` on the arc. It is nondegenerate with transverse sign negative.

## 6. Equal masses, exact

`m_i = 1`, `x = (-s, 0, s)` with `I = 2 s^2 = 1`, so `s = 1/sqrt2`. Put `r = sqrt2 = 1/s`, `w = 1/s^3 = 2r`.
Then `w12 = w23 = w`, `w13 = w/8`, and

    L = w [[9/8, -1, -1/8], [-1, 2, -1], [-1/8, -1, 9/8]].

* `x = (-1, 0, 1)`: `L x = (5w/4) x`, so `lam = 5w/4 = 5 sqrt2 / 2`. This equals `U / I = (5/(2s))/1`.
* `y3 = (1, -2, 1)`: `L y3 = 3 w y3`, so `mu3 = 3 w = 6 sqrt2`.
* `1`: `L 1 = 0`.

(Program: `equal_mass_eigenpairs`, `equal_mass_hessian_values`, `equal_mass_lam_is_U_over_I`.)

Hessian eigenvalues of `U~`, mass metric on `{I = 1}` / rotation:

* longitudinal `2 mu3 + lam = 12 sqrt2 + 5 sqrt2/2 = 29 sqrt2 / 2` (about 20.506);
* transverse `lam - mu3 = 5 sqrt2/2 - 6 sqrt2 = -7 sqrt2 / 2` (about -4.950).

**Float evidence (not proof).** Central finite differences of `U~` itself (not of the formulas) at the
equal-mass configuration gave 20.50610 and -4.94975, and for five random mass triples the
transverse value was negative, the longitudinal positive, and the cross term 0. This only
tests that the hand derivation of section 2 has no sign slip.

## 7. Dynamical meaning, and what this does not say

The sign pattern (positive along the line, negative across) is what the leaf asks for. What it
does not prove: that the Euler equilibrium on the infinity manifold has a particular number
of unstable directions. That needs the reduced flow's linearization (damping `nu` and the
`-|w|^2 s` term of `f3-cp-structure`), where `U~` enters through its Hessian only; the link
is a hand step in that leaf, not here. A positive `U~`-Hessian along the line gives, in that
flow, a real unstable root (`positive_h_gives_an_unstable_root`), and a negative one gives
stable roots; both are in `f3-cp-structure`, which this leaf feeds. Only the sign data is
supplied here.

## Remaining joins

J1, J2, J5, J6 are standard calculus and are shown on paper above. J3, J4 are linear algebra with
the program's help. Nothing is a `sorry`.
