# H4-K1: closed regularized charts and transport of the H21 data

Lemma `h4-k1-data-angle-data-transfer`, kind reduction (new-math). Serves G1-H21,
G2-H41chart and H6. Program:
[h4-k1-data-angle-data-transfer.chem.py](h4-k1-data-angle-data-transfer.chem.py).

**Status: proved-conditional.** The two open atlas statements of the previous version are
now proved, rather than cited. The Kepler position and velocity are written in closed form in
regularized Delaunay-Poincare coordinates. A contraction with explicit constants proves
holomorphy through `e = 0` at every order. Three charts, one for each coordinate axis, cover
all inclinations, including the joint circular/planar locus. The complex covering, overlap
bounds, common chart margin and common `p`-disc are proved below.

This is not strict closure. The Cartesian D1-D3 data are still read joins, and canonicality of
the classical Delaunay variables away from their angular degeneracies is a named `sorry`.
No second agent has checked the whole chain. Nothing is weakened, and no float run is used.

## Joins by reading, and sources

* **J-DATA.** The Cartesian formulas `Psi = p^6 psi(q,Y',p^2)`,
  `|psi| <= M |y|^-3`, `rho B = rho p^2 J'(Y',V')`, and
  `{F,G}_p = {F,G}_in + (p/rho){F,G}_out` are read from
  [r2-g1-h21-data-exact-weights](r2-g1-h21-data-exact-weights.md) (**read in full**) and
  [r2-g1-h21-induction-and-p-analyticity](r2-g1-h21-induction-and-p-analyticity.md)
  (**read**, sections 0-2). The relative Cauchy bounds and their corrected radii are from
  [r3-k1-data-relative-cauchy](r3-k1-data-relative-cauchy.md) (**read in full**). The real
  constants `r0 = 1/16`, `Rq0 = 169/100`, `t* = 5/2704` are from
  [r3-k1-data-real-set-constants](r3-k1-data-real-set-constants.md) (**read in full**).
  Their own branch, Schwarz and real-identification dependencies are not re-proved here.
* **S-DEL.** Away from `e = 0` and the node singularity, the classical Delaunay map is
  canonical. This is the only property of that map used without derivation here. Its analytic
  inverse away from the degeneracies is independently recovered in section 3.6, and the
  circular Jacobian is computed directly in section 3.5. No text on Delaunay variables was
  read. This remains a named `sorry`, not a silently used textbook citation.
* **Context, not used as proof.** The circle-action corrections and the real tube were read in
  [r2-g1-h21-circle-action-complex-tube](r2-g1-h21-circle-action-complex-tube.md) (full),
  [r3-k1-data-reality-of-generators](r3-k1-data-reality-of-generators.md) (sections 0-3),
  [H-README.md](H-README.md), [H-ROUND2.md](H-ROUND2.md), and the k1 section of
  [H-ROUND3.md](H-ROUND3.md). Sections H/H6/H7 of [LEAF_B.md](../../LEAF_B.md) were read.
* No paper or web source is used. In particular, nothing here rests on a quoted source for
  Poincare regularization. The contraction, holomorphic-limit, inverse-map and covering
  arguments are written out below. All numerical checks in the program use exact rationals.

## 1. Exact claim

Fix inner mass parameter `mu = 1`. Let `K_in` be the compact real inner set

    a in [7/10, 13/10],     e <= 3/10,

with every mean anomaly, periapsis direction and orbital orientation included. Write
`s = q x u`, `G = |s|`, and `a = -1/(2 eps)`. On `K_in`,

    r = |q| in [a(1-e), a(1+e)] subset [49/100, 169/100],

so `K_in` is closed, bounded, and away from collision. Boundedness of `u` follows from
`|u|^2 = 2/r-1/a <= 200/49`. The outer scaled Cartesian factors `(Y',V')` are not changed.

The claim is that there are finitely many real-analytic canonical charts
`F_j(x_j) = (q_j(x_j),u_j(x_j))`, complexified on a common-margin neighbourhood of `K_in`,
such that:

1. their images cover a `d`-free Cartesian tube of `K_in`, and their overlap maps and inverse
   Jacobians are bounded by constants depending only on the masses and chart margins;
2. the `I`-flow is exactly `(lambda,Lambda,xi,eta,h,H) ->
   (lambda+s,Lambda,xi,eta,h,H)` in each chart;
3. D1-D3, their reality, and all mixed-derivative estimates transport with the same outer
   anisotropic factors and with constants free of `d`;
4. there is one chart margin `r_chart > 0` and one `p`-disc on which all the transported data
   are defined. The explicit value `p_common = 1/40` works for the Cauchy data below.

Angles are understood modulo `2 pi`. An angle-cylinder strip
`{|Im lambda| < rho}` is used for the global chart. Its universal cover is the ordinary angle
strip used for polydisc Cauchy estimates. This avoids calling a full angle a one-valued
polydisc coordinate.

## 2. Regularized planar coordinates

Suppress the orbital orientation for a moment. Delaunay pairs are `(l,L)` and `(g,G)`, with
`L = Lambda = sqrt(a)`, `G = Lambda gamma`, `gamma = sqrt(1-e^2)`. Put

    lambda = l+g,   s_r = xi^2+eta^2 = 2(Lambda-G),
    xi = sqrt(s_r) sin g,   eta = sqrt(s_r) cos g.                         (P)

The definitions below use `s_r`, not the angular momentum vector `s`.

### 2.1 The canonical two-form

On `s_r > 0`, `xi = r sin g`, `eta = r cos g` and `r dr = dLambda-dG`. Hence

    d xi wedge d eta = (dG-dLambda) wedge dg,
    dLambda wedge d lambda + d xi wedge d eta
      = dL wedge dl + dG wedge dg.                                      (C)

So (P) is canonical away from `e = 0`. Once the closed formulas below are used, both sides of
(C) extend analytically to `s_r = 0`, so (C) holds there as well.

### 2.2 The eccentricity vector is regular at every order

Let `k = (k_1,k_2) = e(cos g,sin g)` and `A = e/sqrt(s_r)`. Direct algebra gives

    G = Lambda-s_r/2,     gamma = G/Lambda = 1-s_r/(2 Lambda),
    e^2 = s_r/Lambda-s_r^2/(4 Lambda^2),
    A^2 = 1/Lambda-s_r/(4 Lambda^2),
    (k_1,k_2) = A (eta,xi).                                               (E)

There is no series truncation. On `Re Lambda > 0` and `|s_r/(2 Lambda)| < 1/2`, the principal
square root defining `A` is holomorphic: its radicand is `Lambda^-1` times a number of real
part greater than `3/4`. Also `Re gamma > 1/2` and `Re(1+gamma) > 3/2`. All the degenerate
Delaunay functions in (E) are therefore holomorphic in `(Lambda,xi,eta)` through `e = 0`.

## 3. The closed regularized Kepler map

### 3.1 Eccentric longitude and an explicit contraction certificate

Define the eccentric longitude `U = E+g`, where `E` is eccentric anomaly. Kepler's equation
becomes

    lambda = U-k_1 sin U+k_2 cos U.                                       (K)

This equation has no division by `e`. We solve it on the explicit domain

    |Im lambda| < rho = 1/20,     ||k|| < 1/3,
    B_lambda = {U : |U-lambda| <= R = 7/10}.                              (D)

Here `||k||` is Hermitian norm. For `U in B_lambda`, `|Im U| < 3/4`. If `v = Im U`, then

    |cos U|, |sin U| <= cosh v,
    |k_1 cos U+k_2 sin U| <= sqrt(2) ||k|| cosh v,
    |k_1 sin U-k_2 cos U| <= sqrt(2) ||k|| cosh v.

The constants satisfy the exact bounds

    cosh(3/4) <= exp(9/32) <= 32/23,
    sqrt(2) < 7/5,
    sqrt(2) ||k|| cosh(3/4) < 13/20 < 7/10.                              (N)

For the first inequality, `(2n)! >= 2^n n!` gives `cosh x <= exp(x^2/2)`, and
`exp y <= 1/(1-y)` for `0 <= y < 1`. The remaining inequalities are rational arithmetic,
checked in the program.

Define `T(U) = lambda+k_1 sin U-k_2 cos U`. By (N), `T` maps the closed ball `B_lambda` into
its interior and has Lipschitz constant at most `13/20`. Starting with `U_0 = lambda`, the
iterates `U_(m+1) = T(U_m)` converge uniformly to the unique root in `B_lambda`, at least at
the geometric rate `(13/20)^m`. Each iterate is jointly holomorphic in
`(lambda,Lambda,xi,eta)`. The locally uniform limit is jointly holomorphic: its iterated
Cauchy integral is the uniform limit of the iterates' Cauchy integrals. This proves
holomorphy without invoking an unexamined analytic-implicit-function theorem.

For real data the iterates are real, so the root is real. Uniqueness gives

    U(lambda+2 pi,k) = U(lambda,k)+2 pi,
    U(conj lambda,conj k) = conj U(lambda,k).                            (UP)

Finally, if

    D := 1-k_1 cos U-k_2 sin U,                                           (R)

then (N) gives `|D| >= 1-13/20 = 7/20`. On real data `D = r/a = 1-e cos E`.

### 3.2 Closed position and velocity formulas

Write a planar vector as a complex scalar, and put

    z = exp(i g),   Z = exp(i U),   k_c = k_1+i k_2 = e z.

Since `z exp(iE) = Z` and `z exp(-iE) = z^2 Z^-1`, direct expansion gives

    z(cos E-e+i gamma sin E)
      = (1+gamma)Z/2 + (1-gamma)z^2 Z^-1/2-k_c.

But `(1-gamma)z^2 = k_c^2/(1+gamma)`. Therefore the planar position `w = q_1+i q_2` is

    w = a [ (1+gamma)Z/2 + k_c^2 Z^-1/(2(1+gamma))-k_c ].                 (Q)

Similarly, with mean motion `n = Lambda^-3` and `a n = Lambda^-1`,

    planar velocity = (i/Lambda)
      [ (1+gamma)Z-k_c^2 Z^-1/(1+gamma) ] / (2D).                         (V)

Indeed `dE/dt = n/D`, and (V) is exactly
`a n z(-sin E+i gamma cos E)/D`. The program checks (Q), (V) and `D = 1-e cos E`
as exact complex-rational identities at rational points of the unit circle; the two-line
expansions above are the general proof.

Every ingredient of (Q), (V) is holomorphic on (D): `U` by section 3.1, `Z^-1 = exp(-iU)`,
`A,gamma,k_c` by (E), and `D` is nonzero. At `k = 0`, they reduce to
`U = lambda`, `w = a exp(i lambda)`, and `velocity = i Lambda^-1 exp(i lambda)`.
**This settles the old G-ATLAS analyticity gap at `e = 0`, to every order.**

### 3.3 Reality and periodicity

The real-coefficient formulas (E), (K), (Q), (V), together with (UP), show that the chart map
commutes with componentwise conjugation. They also show that adding `2 pi` to `lambda` adds
`2 pi` to `U` and leaves `(q,u)` unchanged. There is no branch choice in an angle after these
substitutions.

### 3.4 Three axes remove every node singularity

For axis `j = 1,2,3`, let `H_j = s_j` and `c_j = H_j/G = cos i_j`. On any real unit vector, the
smallest squared component is at most `1/3`. Since `1/3 < 4/9`, at least one axis satisfies
`|c_j| <= 2/3`. Define

    K_j = { (q,u) in K_in : |s_j| <= (2/3)G },     j = 1,2,3.

Their relative interiors cover `K_in`. On `K_j`, `sin i_j >= sqrt(5)/3`, so the ascending node
and its angle `h_j` are real-analytic. Rotate the planar vectors of (Q), (V) by

    R_(j) = R_z(h_j) R_x(i_j),     cos i_j = H_j/G,
    sin i_j = sqrt(1-(H_j/G)^2).                                         (ROT)

Take `(lambda,Lambda,xi,eta,h_j,H_j)` as the six chart coordinates. On the complex subdomain
`|c_j| < 3/4`, `Re(1-c_j^2) >= 1-|c_j|^2 > 7/16`, so the principal square root in (ROT) is
holomorphic. All other conditions are the explicit open conditions in sections 2.2 and 3.1.
No inclination regularization is needed. In particular, a circular orbit planar to one axis is
covered by either of the other two axes, where its node is nondegenerate. **The joint
`(e = 0,i = 0)` locus is covered, not omitted.**

### 3.5 The map is a local diffeomorphism at the circular orbit

Away from `e = 0`, the inverse is recovered explicitly from `(q,u)` by energy, angular
momentum and the eccentricity vector; section 3.6 lists this inverse. At `e = 0` we compute the
Jacobian directly. It suffices to fix the orbital frame and take `lambda = 0`; rotations only
change the Jacobian by determinant one.

Set `a = Lambda^2`, `A = Lambda^-1/2`. From (K), (Q), (V), at `xi = eta = 0` and `lambda = 0`,
in output order `(Re w,Im w,Re velocity,Im velocity)` and input order
`(lambda,Lambda,xi,eta)`, the real Jacobian is

    [ 0       2 Lambda    0          -a A       ]
    [ a       0           -2 a A     0          ]
    [ -1/Lambda 0         A/Lambda   0          ]
    [ 0       -Lambda^-2  0          A/Lambda  ].                         (J)

Its determinant is

    a A^2 (2 Lambda^2-a) / Lambda^3 = 1,

because `a = Lambda^2` and `A^2 = Lambda^-1`. The program evaluates the full `4 x 4`
determinant exactly and also checks that flipping only the velocity `eta` derivative's sign gives
determinant `-3`, a non-vacuous control.

The remaining inclination coordinates do not change this conclusion. At `s_r = 0`,
`G = Lambda-s_r/2` has no linear `(xi,eta)` term, and `(Lambda,H) -> (G,c) = (Lambda,H/Lambda)`
has triangular Jacobian of determinant `Lambda^-1`. The rotation (ROT) is nondegenerate when
`sin i_j > 0`. The full six-dimensional Jacobian is invertible at every circular point of
every `K_j`. Analyticity and compactness then bound the Jacobian and its inverse on any fixed
compact complex subneighbourhood.

### 3.6 Real bijectivity, complex covering and overlaps

For `e > 0` and `sin i_j > 0`, the inverse chart is explicit: energy gives `Lambda`; `s` gives
`G,H_j`; the node gives `h_j`; the eccentricity vector gives `e,g`; eccentric anomaly gives
`l = E-e sin E`; then (P) gives `(lambda,xi,eta)`. These formulas are real-analytic on the
stated domain. At `e = 0`, `xi = eta = 0`, and `lambda` is the mean longitude from the node,
which is uniquely defined modulo `2 pi`. Each real chart is bijective onto its stated orbital
set. Section 3.5 and the inverse formulas make it a real-analytic diffeomorphism.

For the complex atlas, use the compact real angle torus, not its unbounded universal cover.
If no uniform complex neighbourhood were injective, pairs of points converging to the real
torus would have equal images. Their real limits cannot be distinct, since the real map is
injective and continuous. If they have the same limit, a uniform local-inverse neighbourhood
gives a contradiction. A uniform local-inverse radius and derivative bounds exist because the
explicit map has invertible Jacobian on the compact real domain. This is the usual inverse-map
contraction applied with a fixed linearisation; no compactness constant depends on `d`.

Shrinking this neighbourhood also puts `(q_j,u_j)` in any prescribed Cartesian tube of `K_j`.
In particular, put `q_j` inside the relative D1 tube around its real centre. Three charts
suffice. Their complex tubes cover a neighbourhood of `K_in`: otherwise a sequence would
converge to a real point omitted by all three open real chart domains, contradicting
`min_j |s_j|/G <= 1/sqrt(3) < 2/3`.

On an overlap, the transition is `F_i^-1 o F_j`, hence holomorphic. Finitely many compact
overlap closures give uniform bounds for it and its inverse. Define `C_chart` to be the
largest of the finitely many suprema of `||DF_j||`, `||DF_j^-1||`, and the overlap Jacobians.
It is a finite pure mass-and-chart constant. Take `r_chart` to be the smallest positive margin
of the three chart domains after the D1 containment shrink. **This settles the old G-CPLX
gap.**

## 4. Transport of D1-D4 and all derivative estimates

### 4.1 D1 and the common `p`-disc

On chart `j`, define

    psi_j(x_j,Y',t) = psi(q_j(x_j),Y',t),
    Psi_j(x_j,Y',p) = p^6 psi_j(x_j,Y',p^2).                             (D1')

The chart does not depend on `p`. Holomorphic composition preserves D1, and the chart shrink
in section 3.6 keeps the same real outer centre `y`. Therefore the exact same bound
`|psi_j| <= M |y|^-3` holds; no larger `M` is needed.

The relative Cauchy leaf uses `|t| <= t*/2` for `t`-derivatives. It therefore suffices to take
`|p| < sqrt(t*/2)`. The explicit rational choice `p_common = 1/40` satisfies

    (1/40)^2 < t*/2 = 5/5408,

checked in the program. There are no additional chart `p`-radii to intersect, because the
atlas is independent of `p`.

### 4.2 Mixed derivatives

Shrink once more by `r_chart/2`. For multi-indices `alpha` in the six inner chart coordinates,
`beta` in `Y'`, and `k` in `t`, the polydisc Cauchy estimate gives

    |d_x^alpha d_Y'^beta d_t^k psi_j|
      <= alpha! beta! k! M |y|^(-3-|beta|)
         r_min^(-|alpha|) (2 sqrt(3)/sigma)^(|beta|) (2/t*)^k.          (E1')

Here `r_min = min(r_chart/2,rho_angle/2) > 0` is a common per-coordinate inner radius. The
outer Cauchy radius is `sigma |y|/(2 sqrt(3))`, whose inverse supplies exactly the displayed
`|y|`-weight. Every `V'`-derivative is zero, because `Psi` has no `V'` dependence. Derivatives in `p` follow by the finite chain rule applied to
`p^6 psi_j(p^2)`, as in the relative Cauchy leaf. After bounding factorials and finitely many
radii by one `C_*(n,chart)`, these are exactly the required mixed bounds with the Cartesian
`|y|`-weight. Inner chart derivatives add no `|y|` power, and each `Y'`-derivative adds one.
No constant involves `d`.

### 4.3 D2, D3 and the rigid circle action

D2 is unchanged because `rho B = rho p^2 J'(Y',V')` has no inner variable. Given S-DEL and
(C), the chart is canonical, including at `e = 0` by analytic continuation. Consequently

    {F,G}_p = {F,G}_j + (p/rho){F,G}_out,

with `{,}_j` the standard bracket in `(lambda,Lambda,xi,eta,h_j,H_j)`.

For real `s`, replacing `lambda` by `lambda+s` replaces the root of (K) by `U+s` and leaves
`Lambda,xi,eta,h_j,H_j` fixed. This is the Kepler flow of `I = Lambda`; the physical `H0`-flow
advances `lambda` by `Lambda^-3 t`. It is `2 pi`-periodic by (UP). On `K_in`,

    3/5 < omega = a^(-3/2) < 9/5,

again checked by exact rational arithmetic. The product angle-cylinder strip times action
polydiscs is invariant with factor `1`, and nested Cauchy loses no extra width. The old
reverse-time Gronwall factor is not used. The primitive of a zero-`lambda`-mean function is
its one-angle integral divided by `omega`, so no small divisor enters.

### 4.4 Reality of data, generators and maps

The chart commutes with conjugation (section 3.3), and the outer variables and `p` are
untouched. D1-D3 therefore retain their reflection symmetry. The circle action fixes the
real form and translates only the real part of `lambda`, so averaging and the explicit
one-angle primitive preserve reality. A real Hamiltonian generator has a real vector field;
conjugating its flow gives another solution with the conjugate initial point, and uniqueness
makes the two flows agree. The transported generators and the maps `Phi_s` and their inverses
are real on real chart points. This reproves the needed reality transfer instead of quoting
the reality leaf.

## 5. Constants and parent interface

* `rho_angle = 1/20`, root ball `R = 7/10`, eccentricity bound `||k|| < 1/3`,
  contraction and denominator loss `13/20`, and `|D| >= 7/20`: explicit above.
* Three inclination charts with real cutoff `2/3` and complex cutoff `3/4`: explicit above.
* `C_chart` and `r_chart`: finite maxima and minima of the explicit three-chart construction,
  after the D1 containment shrink. They are independent of `d` and `p`.
* `p_common = 1/40`: explicit, and strictly inside the relative Cauchy `p`-disc.
* Derivative constants: finite factorial-and-radius expressions in section 4.2, hence depend
  only on masses, derivative order and chart/data margins.

This supplies the inner angle-chart data used by G1, G2 and H6. It does not assert the old
Cartesian N0 statement refuted in H-ROUND3, and it does not by itself prove the outer arc-only
S4a interface or the induction's later shrinking `p`-radii. Those are separate parent joins.

## 6. Remaining named sorries and verdict

1. **J-DATA.** Cartesian D1-D3, the relative tube identification and their earlier branch and
   Schwarz dependencies are read, not re-derived in this leaf.
2. **S-DEL.** Canonicality of classical Delaunay variables away from `e = 0` and the node
   singularity is not derived here. The regularized two-form at the circular locus then
   follows by (C) and analytic continuation. All analyticity, covering and Jacobian statements
   are independent of this sorry.
3. **Strict review.** No second agent has checked this complete new argument.

The previous G-ATLAS and G-CPLX sorries are removed. The old uncollected chart `p`-stars are
also gone: there are none, and `p_common = 1/40` is explicit. Status remains
**proved-conditional**, and `strict_closed = false`, solely for the reasons above and the
parent interfaces named in section 5.

## 7. Program and checks

The program checks the exact contraction constants, regularization identities, closed
position/velocity algebra on exact complex-rational points, the full circular Jacobian and a
negative control, the three-axis covering inequalities, rigid angle translation, frequency
bounds, unchanged outer weights, and `p_common = 1/40`. It has one theorem with named `sorry`
for J-DATA and S-DEL. The general analytic proofs are in sections 2-4; exact point checks are
not presented as proofs of those general statements.

Commands:

    uv run chemlean three_bodies/leaves/h4-k1-data-angle-data-transfer.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k1-data-angle-data-transfer.chem.py

Both commands exit 0. The first prints

    exact regularized-atlas and data-transfer checks passed
    remaining read joins: J-DATA and S-DEL
    ...: not finished (11 theorems; resting 1 on sorry)

The second reports the same 11-theorem status and lists only J-DATA at line 253 and S-DEL at
line 258. `uv run ruff check` and `uv run ruff format --check` on the program also pass.
The full-repository checks and the general-theorem `--sorries` run were not run, as instructed.
No other file was written, and no round-1, round-2 or round-3 leaf was changed.
