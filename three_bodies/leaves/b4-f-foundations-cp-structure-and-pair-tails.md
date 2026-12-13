# b4-f-foundations-cp-structure-and-pair-tails

Group **f-foundations**, residuals **f-foundations-r24**, **f-foundations-r25**, **f-foundations-r26**.
Serves node F3 of [`LEAF_B.md`](../../LEAF_B.md) and the F3 part of the D-to-Q interface.

Program: [`b4-f-foundations-cp-structure-and-pair-tails.chem.py`](b4-f-foundations-cp-structure-and-pair-tails.chem.py).
`uv run chemlean` prints `not finished (17 theorems; resting 2 on sorry, 8 on assumptions)`.
`--sorries` lists exactly the two named `sorry`s of section 9.

**Status: proved-conditional.** Parts (a), (b), (c) below are the corrected statements of r24,
r25, r26. Their positive content is proved, by hand in this file and by the exact algebra of the
program. Two steps are named: the normally hyperbolic stable-manifold theorem H1 (read, not
re-proved) and the classification of three-body central configurations J4a (textbook, not read).
The word "analytic" is neither proved nor assumed. The third clause of r25, *a uniform positive
spin floor for positive pair energy*, is **not left open**: it is **refuted** (section 6), and the
positive floor that does hold, on the clearing set only, is proved there. No node is closed; strict
closure needs a second-agent sound check that this file does not receive.

This leaf supersedes [`f3-cp-structure.md`](f3-cp-structure.md),
[`f3-never-near-without-negative-pair-energy.md`](f3-never-near-without-negative-pair-energy.md) and
[`f3-pair-tail-integrals.md`](f3-pair-tail-integrals.md) for the parts stated here, and it adopts
the exact clearance criterion of the sibling
[`b4-f-foundations-e0-gate-and-u2.md`](b4-f-foundations-e0-gate-and-u2.md). It does not edit them.

## 1. The three statements

Write `r_ij` for the distances, `M = m1 + m2 + m3`, `G = 1` unless said otherwise, the centre of
mass fixed at 0, energy `E = 0`. A motion is **completely parabolic** (CP) if it has no collision on
`[0, infinity)` and all three `r_ij -> infinity`.

**(a) CP structure.** A CP motion has `P = rho rho'^2` increasing to a finite `P_inf > 0`, with
`rho ~ (9 P_inf / 4)^(1/3) t^(2/3)`; its shape tends to one central configuration, and
`P_inf = 2 U(c)/M`. The set of initial states of CP motions is the disjoint union, over the
finitely many rotation classes `N` of central-configuration rest points of the reduced flow, of the
stable manifolds `W^s(N)`; each is an injectively immersed `C^infinity` submanifold of the `E = 0`
surface, of codimension 2 at Lagrange and 1 at Euler. Hence it is Lebesgue-null. **Analyticity is
neither shown nor assumed.**

**(b) Pair energy and spin.** At `E = 0`, a pair that is near (within `A` of its centre) with the
leaver far and moving with speed at least `w` has strictly negative pair energy; the explicit
threshold is `R - A > 2G(m1+m2)^2/(M w^2)`. The final clearance inequality is **gate-free**: it
holds for every real pair-energy bound `q`, not only `q < 0`. In this regime the pair is bounded by
`rho = g/(-q)` with `g = G(m1+m2)`, so `q < 0` and the spin tail is controlled (finite drift,
explicit).

**(c) Pair tails.** The tidal bound `|f| <= 2 m3 r/(R-r)^3` and the rates `|L|' <= r|f|`,
`h' <= |x'| |f|`, integrated, give: a finite energy tail with closed form
`K = m3(A/D0^2 + u/(d D0))/d`; a finite spin tail for `q <= 0`; and, for a size that grows
linearly (`u > 0`), only a finite-horizon log. The divergence is a fact about the crude bound, not a lower bound for the true
drift.

**(d) The spin floor, resolved.** *A uniform positive spin floor for pairs with positive energy
bound `q > 0` does not exist* (refuted; section 6). On the clearing set — bound pairs whose radial
minima tend to `q_inf >= d` — there **is** a uniform floor `c_inf >= sqrt(g d)`, but it is a
*consequence* of clearance (`d <= q_inf <= a`), not an input. So no certificate can assume a global
spin floor to fire the gate-free test; that is the precise obstruction.

## 2. Sources, and whether they were read

Every source is named; nothing rests on a source that was only quoted.

* **H1. Hirsch, Pugh and Shub, "Invariant manifolds", Bull. Amer. Math. Soc. 76 (1970),
  Theorem 2.1. READ** (the announcement, retrieved and read in this session). Hypotheses, pinned:
  `V` is a compact `C^1` submanifold of a finite-dimensional Riemannian manifold; `f` is a `C^r`
  diffeomorphism that is `r`-normally hyperbolic to `V`, i.e. `T M|_V = N^+ + T V + N^-` is
  invariant, `f` contracts on `N^-` and expands on `N^+` more sharply than on `T V`. Conclusion:
  `V` is `C^r`, `W^s(V)` and `W^u(V)` are `C^r` submanifolds tangent along `V` to `N^- + T V` and
  `N^+ + T V`, they meet in `V`, and every `x in W^s(V)` has `y in V` with
  `d(f^n x, f^n y) -> 0`. So `dim W^s(V) = dim V + dim N^-`, and the codimension is `dim N^+`.
  The theorem is for a diffeomorphism; the flow version is the time-one map, and the global stable
  set is the saturation of the local one, an injectively immersed `C^r` manifold. It gives `C^r`,
  **not analyticity**. Used as the named `sorry` H1.
* **H3.** A countable union of `C^1` submanifolds of codimension at least one is Lebesgue-null.
  Standard measure theory, **recalled, not looked up.** Used once, in part (a).
* **J4a. The classification of three-body central configurations** (Lagrange equilateral, and one
  Euler collinear order per ordering, up to scale and rotation). Textbook (Moulton; Moeckel's
  notes). **NOT read.** Used only to say there are finitely many classes and to count them; the
  codimension count does not need it. Named `sorry` J4a.
* **Saari, "Improbability of collisions in Newtonian gravitational systems", Trans. Amer. Math.
  Soc. 162 (1971), 267-271. READ** (abstract, the theorem, and the closing caveats, retrieved in
  this session). The theorem is: the set of initial conditions in the full phase space leading to
  a collision in finite time has Lebesgue measure zero (with a correction in the 1972 erratum for
  `k = 2, 3`). **Crucial correction of the old citation:** the paper says explicitly that for
  `n > 3` it is not known whether the statement holds on a fixed energy or fixed angular momentum
  surface, "and the statement need not be the same". So Saari does **not** give a fixed-`E = 0`
  collision-null theorem. Nothing in this leaf uses Saari; the nullity of the CP set comes from H1
  and H3, not from Saari. The "nowhere dense" conclusion of
  [`f3-cp-structure.md`](f3-cp-structure.md) section 7 rested on the fixed-energy version and is
  therefore **not available**; this leaf does not claim it.
* **BFM. Baldoma, Fontich and Martin, "Invariant manifolds of parabolic fixed points (I)",
  arXiv:1603.02533. ABSTRACT READ ONLY.** It gives an a posteriori stable-manifold theorem at
  parabolic fixed points; regularity may be lost in differentiable cases; applications include
  parabolic infinity. Not load-bearing here: our rest points are **normally hyperbolic**, not
  parabolic. BFM confirms independently that analyticity is not automatic.
* **Zhao (CPAM), through [`CORE-c5-s2tail.md`](CORE-c5-s2tail.md) leaf A3. READ ONLY AS THAT
  NOTE REPORTS IT.** A positive-measure set of bounded collisionless orbits with `liminf gmin = 0`
  on each negative level; so over the reals the pair spin can tend to 0. Used in section 6 as
  corroboration of the elementary refutation; the refutation itself does not rest on it.
* **Sibling [`b4-f-foundations-e0-gate-and-u2.md`](b4-f-foundations-e0-gate-and-u2.md). READ.**
  Its section A gives the exact clearance criterion `c_inf^2 > Theta(d) = 2 d (g + h_inf d)`
  (sufficiency and sharp necessity) and the existence of `h_inf < 0`, `c_inf`. Adopted in
  section 6.
* **McGehee, Moulton, Moeckel, Chazy, Marchal and Saari (1976).** **NOT read.** Named only;
  nothing rests on them. The reduced flow of section 3 is derived here from scratch.
* **Repo programs, READ and RUN in this worktree** (section 10): `fact_zero_push`,
  `fact_zero_all_part`, `fact_zero_one_leaves`, `fact_what_is_left`; and the superseded leaves'
  programs.
* **No float run is used as proof anywhere in this leaf.**

## 3. Part (a): the reduced flow, the rest points, and the stable manifolds

### 3.1 The reduced flow at E = 0 (hand, J2)

Use the mass inner product `<a,b> = sum m_i a_i . b_i` on positions with centre 0. Write
`r = |x|`, so `r^2 = M rho^2`, and `s = x/r`, `|s| = 1`. Let
`v = r^(1/2) x' = nu s + w`, with `nu = r^(1/2) r'` and `<s,w> = 0`, and a new time
`d tau = r^(-3/2) dt`. A dot is `d/d tau`.

1. Energy 0: `nu^2 + |w|^2 = 2 U(s)`.
2. `v-dot = (nu/2) v + grad U(s)`.
3. `nu-dot = <s-dot,v> + <s,v-dot> = |w|^2/2`.
4. `w-dot = -(nu/2) w + grad_T U(s) - |w|^2 s`.
5. `r-dot = r nu`.

On `E = 0` the flow of `(s,w,nu)` does not involve `r`; the phase space is
`X = { |s| = 1, s collision-free, w tangent, nu^2 + |w|^2 = 2 U(s) }`, and the `E = 0`
surface is `X x (0, infinity)`. In the plane `dim X = 6`, in space `dim X = 10`. The radial law
`nu-dot = |w|^2/2` is checked squared in the program (`the_radial_law_squared`), in the variables
of `fact_zero_push`.

**Rest points.** `w = 0` and `w-dot = 0`, i.e. `grad_T U(s) = 0`, exactly the central-configuration
equation `grad U(s) = -U(s) s`, with `nu = +- sqrt(2 U(s))`. So the rest points are the CCs, at the
two signs of `nu`; a CP motion has `nu -> nu* > 0`, so only `nu* > 0` matters.

### 3.2 Linearisation and normal hyperbolicity (hand, J3; algebra in the program)

At a rest point `(s*,0,nu*)`, `(s,w)` are coordinates on `X` near it. The linear flow is
`sigma-dot = w`, `w-dot = -(nu*/2) w + Q sigma`, where `Q` is the Riemannian Hessian of `U` on the
shape sphere, self-adjoint (J3; the checked algebra is in `f3-cp-structure.chem.py`, re-run here:
`ok (11 theorems)`). It splits into 2-dimensional blocks, one per eigenvalue `h` of `Q`:
`lam^2 + (nu*/2) lam - h = 0`.

* `h > 0`: one root above 0, one below (`a_positive_shape_eigenvalue_gives_one_unstable_root`).
* `h < 0`: both roots have real part below 0
  (`a_negative_shape_eigenvalue_gives_no_unstable_root`).
* `h = 0`: roots `0` and `-nu*/2`. The `0` is tangent to the rotation orbit `N` of `s*`, which
  consists of rest points; the `-nu*/2` is a transverse contracting direction.

The eigenvalue table is J3: at Lagrange both shape directions have `h > 0`; at Euler one has
`h > 0` (along the line) and one `h < 0` (bending). The values were checked in
`f3-cp-structure.chem.py` (`euler_gap_is_positive`, `euler_middle_eigenvalue`,
`lagrange_hessian_is_positive`, `euler_line_hessian_is_positive`); only the implication from the
sign to the root is checked here. So the only zero eigenvalues of the linearisation are tangent to
`N`, and `N` is **normally hyperbolic**. It is compact (a rotation orbit crossed with `nu = nu*`).

### 3.3 The stable-manifold structure

By H1 applied to the reduced flow, `W^s(N)` is an injectively immersed `C^infinity` submanifold of
`X`; its codimension in `X` equals the number of positive eigenvalues `h`, i.e.
`dim N^+ = #{h > 0}`. Hence codimension **2 at Lagrange** and **1 at Euler**
(`the_codimension_is_the_number_of_positive_shape_eigenvalues` checks the two-sign bookkeeping; the
values are J3). Lifting to `X x (0, infinity)` keeps the codimension. The CP set is exactly
`union_N W^s(N) x (0, infinity)`:

* "inside": by section 3.4 the reduced orbit of a CP motion converges to some `N`; H1 then puts it
  in `W^s(N)`.
* "contains": if the reduced orbit converges to `N`, then `nu -> nu* > 0`, so `r -> infinity` and
  `t = integral r^(3/2) d tau -> infinity`; `s` stays near `N`, away from collisions, and every
  `r_ij = r r_ij(s) -> infinity`.

Count of pieces (J4a): plane, Lagrange 2 (mirror images) plus Euler 3 = 5; space, Lagrange 1
(the mirror image is a rotation) plus Euler 3 = 4. Each is a countable union of embedded pieces,
so the CP set is a countable union of `C^1` submanifolds of codimension at least 1. By H3 it is
**Lebesgue-null**. This proves the stated structure. (Nullity needs only **one** positive shape
eigenvalue at each CC — the line direction at Euler, either direction at Lagrange — plus the
finiteness of J4a; the exact codimensions 2/1 need the full bending sign.)

**Analyticity.** H1 gives `C^r` (here `C^infinity`), not analyticity. BFM records that regularity
can be lost even in differentiable cases. So the old statement's "analytic" is **not shown and is
not assumed**. This is the r24 correction.

**Not claimed.** Nullity is proved. Nowhere density in the `E = 0` surface is **not** proved here,
because it needs the fixed-energy collision-null statement, which Saari (read) explicitly does not
supply for `n > 3`. The old leaf's nowhere-density argument is left as an open item, not carried.

### 3.4 The size law and the shape limit (J1, read)

Take a CP motion. Its distances are continuous, positive and tend to infinity, so they have a
positive minimum; the hypotheses of the zero-energy tree hold. By `fact_what_is_left`,
`what_is_left_at_zero_energy`, `u > 0` comes and stays and `P = rho rho'^2` never falls. If `P` has
no top, `fact_zero_one_leaves.if_P_passes_every_bound_one_leaves_with_speed_to_spare` gives a pair
staying at a fixed distance for good, contradicting "all distances tend to infinity"; so `P` has a
top and settles at `P_inf > 0` (`fact_zero_all_part.P_settles`), and then
`fact_zero_all_part.if_P_is_bounded_all_three_part` gives that all three distances tend to
infinity. Thus `rho rho'^2 -> P_inf`, and `((2/3) rho^(3/2))' = sqrt(P) -> sqrt(P_inf)`, so
`rho ~ (9 P_inf/4)^(1/3) t^(2/3)` and `u -> 0`. The constant is checked in the program
(`the_homothetic_size_constant_is_four_ninths_c_cubed`).

The shape limit is [`f3-cp-structure.md`](f3-cp-structure.md) section 4: compactness from the
minimum distance, `integral |w|^2 d tau < infinity`, Barbalat, the finite set of CC distance
triples (J4a), and connectedness of the limit set give one CC triple; and `nu_inf^2 = 2U(s*)`, so
`P_inf = 2U(c)/M`. These are joins by reading of that leaf and of the zero-energy tree; nothing is
re-proved here.

## 4. Part (b): negative pair energy and the gate-free test

### 4.1 The exact mass split at E = 0 (hand join J1, algebra checked)

Pair bodies 1, 2 with relative vector `x = x1 - x2`, `r = |x|`, `mu = m1 m2/(m1+m2)`, and relative
velocity `x'`. Define the pair's specific relative energy
`h = |x'|^2/2 - G(m1+m2)/r`, so the pair's internal energy is `mu h`. Let the leaver be body 3,
`v3` its velocity, `r13`, `r23` its distances to the pair bodies. In the centre-of-mass frame the
total momentum is zero, so the pair's centre-of-mass velocity is `-m3 v3/(m1+m2)`. Then

    T = mu |x'|^2/2 + m3 M v3^2/(2(m1+m2)),     U = -G m1 m2/r - G m3(m1/r13 + m2/r23),

and `mu |x'|^2/2 = mu h + G m1 m2/r`. Adding,

    E = mu h + m3 M v3^2/(2(m1+m2)) - G m3 (m1/r13 + m2/r23).

At `E = 0` this gives `mu h = G m3(m1/r13 + m2/r23) - m3 M v3^2/(2(m1+m2))`
(`the_pair_energy_at_zero_total_energy`). The kinetic split uses total momentum zero and the
definition of the pair's centre of mass; it is hand join J1, and the rearrangement is checked.

### 4.2 A near pair with a far, fast leaver has negative energy (new)

Suppose `r <= A`, so every point of the pair is within `A` of the pair centre `c`. If the leaver is
at distance `R = |x3 - c|` with `R > A`, then `r13, r23 >= R - A`. Suppose the leaver's speed is at
least `w > 0`. From 4.1,

    h = (m3/mu) [ G(m1/r13 + m2/r23) - M v3^2/(2(m1+m2)) ]
      <= (m3/mu) [ G(m1+m2)/(R-A) - M w^2/(2(m1+m2)) ].

The right side is strictly negative exactly when

    R - A > R* := 2G(m1+m2)^2 / (M w^2).

This is `a_near_pair_with_a_far_fast_leaver_has_negative_energy`. It is the exact content of "a
pair cannot be near without negative pair energy". (The same conclusion in the
`P`-passes-every-bound regime is `fact_zero_one_leaves.the_two_that_are_left_are_bound`, read.)

**The regime has `q < 0`.** By the sibling [`b4-f-foundations-e0-gate-and-u2`](b4-f-foundations-e0-gate-and-u2.md)
section A.2 (read), on the same data the pair energy has the explicit ceiling
`q = (-mu3 w^2/2 + m3 M/Lam)/mu < 0` once `Lam > L_* = 2 m3 M/(mu3 w^2)`, and the pair is bounded by
`r <= g/(-q)`. So the `q <= 0` case below is exactly the regime of a bounded pair with a far, fast
leaver; the `q > 0` case is not reached in the pair tail. (The gate `q` of the sibling is the same
ceiling as `h <= q` here.)

### 4.3 The final inequality has no sign gate

**Claim B1.** Let `d > 0`, `p > 0`, `q` any real, with `p^2 > 2 q d^2 + 2 g d`, `g = G(m1+m2)`.
Let `[t0,T)` be an interval on which `r > 0`, the pair spin `c >= p`, and `h <= q`, and let
`r(t0) > d`. Then `r(t) > d` on all of `[t0,T)`.

**Proof.** If `r(t1) <= d`, by continuity there is `t*` with `r(t*) = d`. The polar identity
`|x'|^2 = r'^2 + c^2/r^2` and `h = |x'|^2/2 - g/r` give `2 h d^2 = d^2 r'^2 + c^2 - 2gd`. Then
`c^2 - 2gd >= p^2 - 2gd` and `h <= q`, so `p^2 <= 2 q d^2 + 2gd`, a contradiction. QED.
Checked: `the_final_inequality_has_no_sign_gate`. The sign of `q` is never used; only `d^2 > 0`
multiplies `h <= q`. This is the r25 correction. (The old `never_this_near` used `q < 0`; that
gate is unnecessary here.) The polar identity is exact for any motion with `r > 0`; the
intermediate-value step is hand.

## 5. Part (c): the tidal bound, the rates, and the integrated tails

### 5.1 The vector calculus (hand, complete)

Let `F(z) = z/|z|^3 = -grad(1/|z|)`. Then `DF(z) = (I - 3 n n^T)/|z|^3`, `n = z/|z|`, whose
eigenvalues are `-2` along `n` and `1` on the orthogonal plane; so `|DF(z)| = 2/|z|^3`. The
perturbing force on the pair is `f = -G m3 [F(x1 - x3) - F(x2 - x3)]`. Every point of the segment
`[x2 - x3, x1 - x3]` is `x3` to a point of the segment `[x2, x1]`, and every point of that segment
is within `r` of the pair centre `c`. So every such `z` has `|z| >= R - r`. The mean value
inequality gives

    |f| <= G m3 * (2/(R-r)^3) * |x1 - x2| = 2G m3 r/(R-r)^3.                 (T)

For `L = x cross x'` and `c = |L|`: `x'' = -g x/r^3 + f`, so `L' = x cross f` (the central term is
parallel to `x`), hence `|L'| <= r|f|`; the norm is 1-Lipschitz, so `|(d/dt)|L|| <= |L'|`. For
`h = |x'|^2/2 - g/r`: `h' = x' . f`, so `h' <= |x'| |f|`. Also `|x'|^2 = 2(h + g/r)`. These are
the three rates. Section 5.1 is hand-proved here; the program carries (T) and the rates only as
`given` hypotheses.

### 5.2 The envelope

If `0 < r <= rho = A + u tau` and `R - r >= dd = D0 + dv tau > 0`, then
`r/(R-r)^3 <= rho/dd^3` (checked). So the energy integrand is at most `2G m3 rho/dd^3` and the spin
integrand at most `2G m3 rho^2/dd^3`. Substitute `s = D0 + dv tau`, so `A + u tau = al + be s`
with `be = u/dv`, `al = A - u D0/dv`.

### 5.3 The energy tail (finite, closed form)

`d/dtau (-(al/(2 s^2) + be/s)/dv) = (al + be s)/s^3`, so

    K := 2G m3 integral_0^inf (A + u tau)/(D0 + dv tau)^3 d tau
       = G m3 ( A/(dv D0^2) + u/(dv^2 D0) ) = G m3/(dv D0) (A/D0 + u/dv),

finite for `dv > 0` (`the_energy_tail_has_an_explicit_finite_constant`; the primitive identity and
the closed form are checked, the fundamental-theorem step is hand). `K` has the unit of a speed.
The bootstrap: let `a = h0 + g/rmin`, `sv > 0` with `sv^2 >= 2a`, and put `Q = K sv + 2K^2`. Then
`Q^2 - 2K^2(a+Q) = 2K^3 sv + K^2(sv^2 - 2a) > 0`, so `K sqrt(2(a+Q)) < Q`; on the set where
`h <= h0 + Q`, `|x'|^2 <= 2(a+Q)` (using `r >= rmin`), so `h - h0 <= sqrt(2(a+Q)) K < Q`; the set is
open and closed, hence everything. Thus `h <= h0 + Q` for all `tau >= 0`.

### 5.4 The spin tail

`c(t) >= c0 - 2G m3 integral r^2/(R-r)^3 d tau`.

* `u = 0` (size stopped at `A`): the integral is `A^2/(2 dv D0^2)`, so
  `c >= c0 - G m3 A^2/(dv D0^2)` (`the_spin_tail_for_a_stopped_size_is_finite`).
* `q <= 0`: section 4.4 of the old leaf gives `r <= C(1+tau)^(2/3)`, hence `r r'^2 <= 2g` and the
  finite drift `D` with `c >= c0 - D` (`the_pair_grows_sublinearly_when_its_energy_is_nonpositive`,
  `the_torque_integrand_is_integrable_under_sublinear_growth`).
* `u > 0`: for `dv tau >= D0` the envelope is at least `u^2/(8 dv^3 tau)`
  (`the_spin_tail_for_a_growing_size_is_harmonic`), so only `p_T = c0 - D(T)` with
  `D(T) ~ (2G m3 u^2/dv^3) ln T` is available.

The divergence of the spin **bound** for `u > 0` is the r26 correction: the old statement "each
integral converges" is **false** for the spin when `u > 0`. It is true for the energy always, and
for the spin when `q <= 0`. This is a fact about the crude bound; section 6 says what the true spin
does.

## 6. Part (d): the spin floor, resolved

The old leaf left open "a global positive spin floor" and named it a `sorry`. It is not open: the
uniform floor is **false** for `q > 0`, and where it is true (the clearing set) it is a consequence
of clearance. Both halves are now stated, the second with its algebra checked in the program.

### 6.1 The uniform floor for q > 0 is false (refuted)

**Claim S0.** There is no positive number `p` such that every pair with energy bound `q > 0` has
spin `c >= p`.

*Proof.* A hyperbolic Kepler pair of specific energy `u > 0` has, at its radial minimum `s > 0`,
`c^2 = 2 s (g + u s)`, and `c -> 0` as `s -> 0` with `u` fixed. So for every `p > 0` there is such
a pair with `c < p`; the infimum of `c` is `0`. QED. The program checks two exact members
(`no_uniform_positive_spin_floor`): with `g = 1`, `u = 1/2`, the pairs at `s = 1/100` and
`s = 1/10000` have `c^2 = 201/10000` and `20001/100000000`, positive and decreasing. This needs no
tide. At `E = 0` it agrees with the sibling
[`b4-f-foundations-e0-gate-and-u2`](b4-f-foundations-e0-gate-and-u2.md) (which records `c_inf = 0`
is not excluded) and with [`CORE-c5-s2tail.md`](CORE-c5-s2tail.md) leaf A3 (Zhao: on negative
levels the pair spin can tend to `0` over the reals). The crude torque bound's log-divergence for
`u > 0` (section 5.4) is a separate fact about the bound.

### 6.2 On the clearing set a floor does exist — as a consequence of clearance

**Claim S1.** Let the pair be bound with `h_inf < 0` and clear `d` on a tail (`r(t) >= d` for large
`t`), with limiting radial minimum `q_inf`. Then `q_inf >= d` (clearance) and `q_inf <= a` (a
periastron is at most the semi-major axis `a = g/(2|h_inf|)`), and at a radial minimum
`c^2 = 2 q (g + h_inf q) = F(q)` with `F` increasing on `[0, a]`. Hence
`c_inf^2 = F(q_inf) >= F(d) = Theta(d) = 2 d (g + h_inf d) >= g d > 0`, so `c_inf >= sqrt(g d)`.

*Proof.* The identity `c^2 = 2 q (g + h_inf q)` at `r' = 0` is the polar split. `F'(r) = 2 g +
4 h_inf r = 2g - 4|h_inf| r > 0` for `r < g/(2|h_inf|) = a`. With `d <= q_inf <= a`, `F` is
increasing on `[d, q_inf]`, so `c_inf^2 = F(q_inf) >= F(d)`. The lower bound `F(d) >= g d` is
`g + 2 h_inf d >= 0`, i.e. `2|h_inf| d <= g`; from `2|h_inf| q_inf <= g` and `q_inf >= d` this
holds. QED. The program checks both inequalities (`the_clearing_set_has_a_spin_floor`): the
difference `F(q) - F(d) = 2(q-d)(g + h(q+d)) >= 0`, and `F(d) >= g d`, given `q >= d` and
`2(-h) q <= g`. The same `Theta(d)` is the sibling's sharp threshold (its Theorem A5(b)).

**The obstruction.** `q_inf >= d` is the clearance conclusion itself. So the floor `sqrt(g d)`
cannot be assumed to *prove* clearance: a certificate that fires the gate-free test B1 with a
global `p` is circular. The honest route is the sibling's: per orbit, decide `c_inf^2 > Theta(d)`,
and the residual is the value of `c_inf` for the orbit at hand — a spin estimate, not an energy
identity. This leaf supplies the pair-tail layer that route consumes, with the corrected sign gate
and the corrected spin tail; it does **not** supply a uniform floor.

## 7. What this does for F3 and the P2-P3 interface

* **F3 classification.** Part (a) is the zero-energy classification: CP motions are exactly the
  stable manifolds of the CC rest points, codimension 2 (Lagrange) and 1 (Euler), null. The word
  "analytic" is removed.
* **F3 clearance.** The gate-free test B1 is sound for any `q`. In the bounded-pair/far-fast-leaver
  regime, part (b) supplies `q < 0` exactly, and part (c) supplies a finite spin drift. A
  certificate `r > d` follows whenever the resulting per-start floor `p = c0 - D` satisfies
  `p^2 > 2 q d^2 + 2 g d`. No uniform `p` is available (section 6): for `q > 0` it is refuted, and
  on the clearing set it would be circular.
* **P2-P3 interface.** The pair left behind at a parabolic final escape is a bound pair with
  `h_inf < 0`; part (b) identifies the exact threshold beyond which `h < 0`, and part (c) gives the
  tail estimates used by the P3 clearance leaves. The exact P2 equality question (`Delta = 0` at
  the escape threshold) and the limit-binary/periapse equality stay with the P2/P3 leaves and
  [`CORE-c3-p2.md`](CORE-c3-p2.md). What this leaf settles is the pair-tail layer they consume, with
  the corrected sign gate, the corrected spin tail, and the spin-floor obstruction.
* **ALLPART.** The failure of ALLPART at central configurations is
  [`f3-allpart-fails-at-any-central-config.md`](f3-allpart-fails-at-any-central-config.md); part (a)
  is consistent with it: a CP orbit is homothetic, on which the strict speed test fails.

## 8. Joins made only by reading

No program checks the following; each is flagged where used.

* **J1.** The zero-energy tree: `fact_zero_push`, `fact_zero_all_part`, `fact_zero_one_leaves`,
  `fact_what_is_left`. Statements and programs read; all four run `ok` here.
* **J2.** The reduced flow of section 3.1, by hand; the radial law is checked.
* **J3.** The Hessian signs and the block form of section 3.2: hand linear algebra; the checked
  algebra is `f3-cp-structure.chem.py`, read and re-run.
* **J4a.** The CC classification, used for the count of pieces. Not read.
* **J-CP-set.** The identification CP `=` union of `W^s(N) x (0,infinity)`, combining J1, section
  3.4, and H1 (two-line argument, not a program check).
* **J-shape.** The shape limit of section 3.4 is `f3-cp-structure.md` sections 4 and 6, read.
* **J-split.** The kinetic/potential split of section 4.1 is hand; the rearrangement is checked.
* **J-kepler-limit.** Section 6.2 uses that a pair with a receding leaver converges to a Kepler
  pair with parameters `(h_inf, c_inf)` and limiting periastron `q_inf`, and that `q_inf <= a`.
  Standard for an integrable-in-time perturbation; the same join as the sibling's.
* **J-sibling.** The exact clearance criterion `c_inf^2 > Theta(d)` and the ceiling `q < 0` of
  [`b4-f-foundations-e0-gate-and-u2.md`](b4-f-foundations-e0-gate-and-u2.md), read.
* **J-zhao.** The corroboration in section 6.1, from [`CORE-c5-s2tail.md`](CORE-c5-s2tail.md) leaf
  A3 (Zhao). The refutation does not rest on it.

## 9. Named `sorry`s and open items

The program lists exactly these two, and no others:

1. **H1** `the_stable_manifold_theorem_for_the_reduced_flow`: the normally hyperbolic stable
   manifold theorem. Read (HPS 1970, Theorem 2.1), not re-proved.
2. **J4a** `the_finite_classification_of_central_configurations`: the three-body CC classification.
   Textbook, not read.

The third clause of r25, "a global positive spin floor", is **not** a `sorry`: it is refuted for
`q > 0` and shown to be a consequence of clearance on the clearing set (section 6).

Also open but not a `sorry` of this leaf (they belong to sibling nodes): the fixed-energy
collision-null statement (so nowhere density of CP is not claimed); the value of `c_inf` for a
rational orbit (the sibling's residual); and the P2/P3 equality and limit-binary questions
(section 7).

## 10. What is proved, precisely

1. (a) Given H1 and H3, and J4a for the enumeration: the CP set is the disjoint union of `W^s(N)`
   over the CC rotation classes, each `C^infinity` and injectively immersed, of codimension 2 at
   Lagrange and 1 at Euler, hence null. Size law and shape limit from J1. No analyticity claimed.
2. (b) The exact mass split at `E = 0`; the new negative-energy criterion
   `R - A > 2G(m1+m2)^2/(M w^2) => h < 0`; the regime `q < 0` and `r <= g/(-q)`; the gate-free
   clearance test for every real `q`.
3. (c) The tidal bound and the two rates (hand); the finite energy tail with closed form `K`; the
   bootstrap; the finite spin tail for `q <= 0` and the finite-horizon log for a linearly growing
   size (`u > 0`).
4. (d) The uniform floor for `q > 0` is refuted; on the clearing set `c_inf >= sqrt(g d)`, as a
   consequence of clearance.

Not proved: any uniform positive spin floor; nowhere density of the CP set; the P2/P3 equalities;
the value of `c_inf` for a given orbit.

## 11. Checks run

* `uv run chemlean three_bodies/leaves/b4-f-foundations-cp-structure-and-pair-tails.chem.py`:
  `not finished (17 theorems; resting 2 on sorry, 8 on assumptions)`.
* `uv run chemlean --sorries` on it: lists exactly the two `sorry`s of section 9 (H1, J4a).
* `uv run chemlean --evidence` on it: `no_uniform_positive_spin_floor` and
  `the_energy_tail_has_an_explicit_finite_constant` (among others) rest on nothing but their own
  numbers; `the_clearing_set_has_a_spin_floor` rests on its `given` hypotheses.
* **Prover soundness spot-check.** Changing `201/10000` to `201/9999` in
  `no_uniform_positive_spin_floor` makes chemlean report `theorem ... is false`, so the passing
  refutation is not vacuous.
* `uv run ruff check` and `uv run ruff format --check` on the program: pass.
* Dependency programs, `--sorries`: `fact_zero_push` `ok (14 theorems)`;
  `fact_zero_all_part` `ok (9 theorems)`; `fact_zero_one_leaves` `ok (14 theorems)`;
  `fact_what_is_left` `ok (45 theorems)`. None lists a `sorry`.
* `f3-cp-structure.chem.py` `ok (11 theorems; resting 2 on assumptions)`.
* Full tests, ruff on the whole tree, and `--sorries` on `general_theorem.chem.py` were not run;
  those belong to the final judge.

## 12. Verdict

Parts (a), (b), (c), as corrected, are proved up to H1 and J4a (read or textbook, named) and the
hand vector-calculus and integration steps (shown in full). Part (d) resolves the third clause of
r25: the uniform spin floor is refuted for `q > 0`, and the floor that holds on the clearing set is
a consequence of clearance. The corrections carried here are: the sign gate `q < 0` is
unnecessary; the spin tail converges for `q <= 0` but not for a linearly growing size (`u > 0`);
"analytic CP set" is not
available; and the "global spin floor" is not an open sorry but a refuted-and-circular item. The
new content is the explicit negative-pair-energy criterion and the spin-floor resolution.
**Conditional progress, not closure:** strict closure needs an independent sound check, and the
value of `c_inf` for a rational orbit stays with the sibling node.
