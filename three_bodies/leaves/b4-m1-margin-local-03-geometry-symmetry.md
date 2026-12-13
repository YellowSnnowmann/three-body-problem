# Lemma b4-m1-margin-local-03-geometry-symmetry

Node M1 outside H. Residual ids **m1-margin-r44** (J-HW, J-SEC), **m1-margin-r46** (continuous
symmetry classification, J2 count, J4 identification, collinear hit claim), **m1-margin-r48**
(quadrupole/octupole secular joins). Program:
`b4-m1-margin-local-03-geometry-symmetry.chem.py` (23 theorems, 6 named `sorry`).

**Status: proved-conditional.** The three packages are independent. Every finite, algebraic,
combinatorial and exact-rational step is shown, most of them mechanized; the genuinely topological
and textbook steps are the six named `sorry` in the program and are proved or reduced by hand in
sections 2 to 4. Nothing here closes a node, and nothing here rests on a source that was only
quoted: each load-bearing step is either proved in this file or named as an unproved `sorry`.

## 0. Joins made by reading, and sources

Joins no program checks (each is listed again where used):

* **J-HW** (section 2). A closed set of covering dimension at most `n-2` does not disconnect `R^n`.
  Reduced here to Alexander duality plus vanishing of cohomology above the dimension. Not proved
  in full.
* **J-SEC** (section 2). The planar reduced launch section is a smooth 4-manifold; the first
  return map is injective, open (a local diffeomorphism) and flux preserving on its domain.
* **J2** (section 3). Marsden-Weinstein reduction count `drop = (0, 2, 4)[k]` at generic nonzero
  momentum, `k` the residual rotation algebra dimension. The program applies the count; the count
  is not derived.
* **J4** (section 3). The secular border `Z_delta = {Theta <= delta^2}` equals the polar band of
  notes 183 and 184.
* **J-KEP** (section 4). Kepler averaging of the tide and the Delaunay/Hamilton form, with the
  `so(3)` Poisson brackets. Its algebraic content is mechanized; the averaging is not.
* **J-TOP** (section 4). A compact regular level of a one degree of freedom Hamiltonian is one
  periodic orbit; the reduced secular space for `0 < |h| < 1` is a 2-sphere.
* **J-BOOK** (section 4). Bernstein's inequality for trigonometric polynomials.

Sources:

| Source | Status |
| --- | --- |
| `c1-c3-invariant-tori-cannot-trap-in-the-4D-section.md` (Prop. 1, 2, N', and (E)) | **read** |
| `c2-m1-c2-two-dimensional-invariant-subsystems.md` (sections 2 to 6, 8) | **read** |
| `m1o-quadrupole-secular-classification.md` (sections 2, 4, 5) | **read** |
| `m1o-equal-mass-octupole-vanishing.md` (sections 1 to 5) | **read** |
| `CORE-c1-drift.md`, `CORE-c2-m1.md` (sections 1, 2, 4, 5) | **read** |
| Hurewicz and Wallman, *Dimension Theory* (1941); Engelking, *Dimension Theory* (1978) | **quoted only**, named by the leaves; not read |
| Alexander duality; cohomological dimension `<=` covering dimension (Spanier, Hatcher) | textbook, **not read**, used by name in the J-HW reduction |
| Marsden-Weinstein reduction; Poincare section; Liouville flux; Bernstein | textbook, **not read**, used by name as named `sorry` |
| GMPS arXiv:2207.14351 | **not read here**; used only through `CORE-c2-m1.md` |

No float run was used as proof. Every number in the program is an exact `Fraction`.

## 1. What the three packages are, and why they are separate

The lemma asks for three packages, each with all hypotheses stated:

* **(a) Non-separation.** `J-HW`: a closed set of codimension at least 2 does not disconnect a
  connected open `n`-manifold. `J-SEC`: the launch section is a smooth 4-manifold and the first
  return map is regular on its domain. These remove the hand-only dimensional argument that the
  KAM-type routes to a common margin need (`c1-c3`, `CORE-c1-drift`).
* **(b) Symmetry classification.** Complete the classification of 2-dimensional invariant
  subsystems beyond the octahedral group, including the reduction count `J2`, the band
  identification `J4`, and the hit claim for the collinear subsystem, keeping all **four**
  families. These remove the "there are three subsystems" overclaim and the `O_h`-only search.
* **(c) Secular joins.** The exact algebra behind the quadrupole and octupole secular theory:
  torque and Poisson identities, the two-sphere topology, one-orbit and period facts, the
  Legendre and Wallis means, Bernstein's inequality, and the degree-4 torque primitive.

They are independent: (a) is topology, (b) is group theory plus one ODE comparison, (c) is exact
algebra of Kepler orbits. The program mechanizes the exact parts of all three; sections 2 to 4 give
the hand parts.

## 2. Package (a): codimension-2 sets do not separate

### 2.1 The dimensions that matter

For `k` degrees of freedom the reduced section has dimension `2k-2` and a Lagrangian torus section
has dimension `k-1`; the torus codimension is `k-1`. A closed torus family with zero-dimensional
index set has dimension at most `k-2` (`c1-c3`, Prop. 1 and section 3). By J-HW it separates the
section only if that dimension reaches the section dimension minus one, i.e. `k-1 <= 1`.

*Proposition A.* Over `k = 1, ..., 12` the separating degrees of freedom are exactly `k <= 2`.
*Proof.* The predicate is `codim(k) = k-1 <= 1`. Its solution set is `{1, 2}`. Mechanized
(`a_zero_dimensional_torus_family_separates_exactly_in_two_degrees_of_freedom`). For the planar
three-body problem `k = 3`: section 4, torus 2, codimension 2, no separation
(`the_planar_three_body_section_is_four_dimensional_with_two_dimensional_tori`). QED.

### 2.2 J-HW, reduced to two standard theorems

Claim. Let `T` be closed in `R^n` with covering dimension `dim T <= n-2`. Then `R^n \ T` is
connected. (For a manifold `L` it follows locally, section 2.3.)

*Proof (reduction).* `R^n \ T` is disconnected iff its reduced Čech cohomology
`H~_0(R^n \ T; Z) != 0`. Alexander duality for a compact set in the sphere gives
`H~_0(R^n \ T; Z) = H~^{n-1}(T; Z)`. For a compact metric space the Čech cohomology vanishes above
the covering dimension: `H^q(T) = 0` for `q > dim T`. Since `n-1 > n-2 >= dim T`, `H^{n-1}(T) = 0`.
So `R^n \ T` is connected. QED, modulo the two named theorems (Alexander duality; cohomological
dimension at most covering dimension). Neither was read here; both are standard. This is a reduction
of J-HW, not its quotation: the two facts above are the only remaining inputs.

### 2.3 From `R^n` to a manifold (gluing, `c1-c3` Prop. 2)

*Proposition B.* Let `L` be an `n`-manifold, `T` closed in `L` with `dim T <= n-2`, and `W` a
connected open set of `L`. Then `W \ T` is connected.

*Proof.* (as in `c1-c3`, reproduced for completeness). Suppose `W \ T` is the disjoint union of two
non-empty open sets `A, B`. For `x` in `W`, take a chart ball `V_x ⊂ W` homeomorphic to `R^n`; then
`T ∩ V_x` is closed of dimension at most `n-2`, so by J-HW `V_x \ T` is connected and lies wholly in
`A` or wholly in `B`. Let `A*` be the set of `x` with `V_x \ T ⊂ A`, and `B*` likewise. Each `x` is
in exactly one (`T` has empty interior, so `V_x \ T != ∅`). Both are open (if `x ∈ A*` and `y ∈ V_x`,
then `V_y ∩ V_x` is open and non-empty and not inside `T`, so `V_y \ T` meets `V_x \ T ⊂ A`, and by
connectedness `V_y \ T ⊂ A`). Then `W = A* ⊔ B*` with both open non-empty, contradicting the
connectedness of `W`. QED.

This is a hand proof; the program does not check it. It is the gluing that makes J-HW available on
the launch section.

### 2.4 J-SEC

Claim. The planar reduced launch section `L` (cut by `R = S` after the rotation reduction) is a
smooth 4-manifold, and the first return map of the flow to `L` is injective, open (a local
diffeomorphism) and flux preserving on its open domain `U`.

Status. **Named `sorry`** (`j_sec_the_launch_section_and_return_map_are_regular`). This is the
standard Poincare-section construction: `R = S` is a regular level of a smooth function whose
gradient is transverse to the flow off the tangency set, so `L` is a smooth submanifold of the
reduced energy level of codimension one, of dimension `4`; the return map is a local diffeomorphism
by the implicit function theorem and preserves the symplectic flux by Liouville. It is used as a
join by `K5` and `c1-c3` (their J-SEC). I did not re-derive it here. The reason it is kept as a
`sorry` is that the regular-value transversality and the flux identity are properties of the exact
unreduced flow that the repo states but does not prove.

## 3. Package (b): the invariant subsystems, beyond the octahedral group

### 3.1 The type lemma (the step the `O_h` search missed)

Let `Gamma` be the linear symmetries of the three-body Hamiltonian: rotations and reflections in
`O(3)` together with permutations of equal masses, no time reversal. For `H <= Gamma`,
`F = Fix(H)`.

*Lemma B1.* For any `A` in `O(3)`, `Fix(A)` has dimension in `{0, 1, 2, 3}` and is `{0}`, a line, a
plane, or all of `R^3`.

*Proof.* `Fix(A) = ker(A - 1)` is the `+1`-eigenspace. On its orthogonal complement `A` preserves
the norm and has no `+1`-eigenvector, so it is a rotation by an angle `θ ∉ 2πZ` (if `det A = 1`) on
a plane, or a rotoreflection (if `det A = -1`) on a plane. Either complementary space has dimension
`0` or `2`. Hence `dim Fix(A) ∈ {1, 3}` for `det A = 1` and `{0, 2}` for `det A = -1`. QED.

So `A = 1` fixes `R^3` (`v = 3`); a reflection fixes a plane (`v = 2`); a nontrivial rotation fixes
a line (`v = 1`); `A = -1` and every rotoreflection fix only the origin (`v = 0`). This holds for
**every** angle, so it covers all of `O(3)` and not only the 48 elements of `O_h`. Nothing is
missed by the `O_h` search: an arbitrary-angle element has the same fixed-space *type* as some
element of `O_h`.

### 3.2 The case table (mechanized)

`Fix(H) = ∩_{g ∈ H} Fix(g)`. The permutation part `π(H) <= S_3` is trivial, a transposition of an
equal pair, or a 3-cycle (all masses equal). Write `K = ker π = H ∩ (O(3) × 1)`, `V = Fix(K)`, `v =
dim V`. Using `c = 2v` (trivial), `c = v` (transposition), and the residual rotation dimension `k`
computed from which rotations preserve `F` and act nontrivially, the program enumerates the abstract
cases and their reduced dimension `d = 2c - (0,2,4)[k]` (`J2`, section 3.3):

| case | π | v | A-type | c | k | d |
| --- | --- | --- | --- | --- | --- | --- |
| trivial-v3 | 1 | 3 | — | 6 | 3 | 8 |
| trivial-v2 | 1 | 2 | — | 4 | 1 | 6 |
| **trivial-v1** | 1 | 1 | — | 2 | 0 | **4** |
| swap-central | swap | 3 | `A = -1` | 3 | 3 | 2 |
| **swap-half-turn** | swap | 3 | `A = R_π` | 3 | 1 | **4** |
| **swap-reflection** | swap | 3 | `A = σ_P` | 3 | 1 | **4** |
| **swap-planar-reflect** | swap | 2 | `A|_Q` reflection | 2 | 0 | **4** |
| swap-planar-central | swap | 2 | `A|_Q = -1` | 2 | 1 | 2 |
| swap-low | swap | 1 | `A|_V` | 1 | 0 | ≤ 2 |
| three-cycle | c3 | 2 | — | 2 | 1 | 2 |

The four bold rows are the families with a 2-dimensional section:

* **(i) collinear** (`trivial-v1`): the pair moves on a fixed line;
* **(ii) planar isosceles** (`swap-planar-reflect`): the pair is mirrored in a plane through the
  third body, motion planar;
* **(iii) Sitnikov-type isosceles** (`swap-half-turn`): the pair rotates by a half-turn about the
  axis of the third body, the third body on the axis;
* **(iv) pair-axis isosceles** (`swap-reflection`): the pair lies on a fixed axis, the third body
  in the plane normal to it, the whole triangle turning about the axis.

*Proposition C.* For masses with one equal pair, the reduced-dimensionality-4 families are exactly
these four. For distinct masses only (i) occurs. With all masses equal the 3-cycle family
(equilateral) has `d = 2` and adds no fifth.

*Proof.* Read the table: the rows with `d = 4` are exactly the four bold ones
(`exactly_four_families_have_a_two_dimensional_section`). Distinct masses forbid transpositions and
the 3-cycle, leaving `trivial-v1` (`distinct_masses_leave_only_the_collinear_two_dimensional_section`).
The 3-cycle row has `d = 2` (`all_masses_equal_add_only_a_two_dimensional_family`). QED.

*Correction carried.* The lemma c2-m1-c2 lists three systems. There are four; `swap-reflection`
(pair-axis isosceles) is the missing one
(`the_pair_axis_family_is_a_fourth_and_is_not_in_the_three_item_list`), as that leaf already found.

### 3.3 J2 and J4

*J2.* The reduction count is `drop = (0, 2, 4)[k]`: reduction by a free circle action at generic
nonzero momentum drops 2, by a free `SO(3)` action drops 4, then the Poincare section drops 1 more
(the energy level drops 1). **Named `sorry`** (`j2_marsden_weinstein_reduction_count`). The program
uses the count with the exact `c, k` it derives; the count itself (Marsden-Weinstein) is not
derived here.

*J4.* `Z_delta = {Theta <= delta^2}` of `m1o-quadrupole-secular-classification` (G) equals the polar
band of notes 183 and 184. **Named `sorry`** (`j4_band_identification`); it is a hand join, and the
notes were not read here. The cone argument that the Sitnikov-type family lies in `Z_delta` is in
c2-m1-c2 section 6 and is not repeated.

### 3.4 The hit claim for the collinear subsystem

Let `rho` be the separation of the exchanged pair `{i,j}`, `M = m_i + m_j`.

*Lemma B2 (hit or unbind).* Let `rho` be `C^2` with `rho'' <= -M'/rho^2`, `M' > 0`, on an interval
where `rho <= rho_*`. Put `gamma = M'/rho_*^2`. Then `rho(t) <= rho_0 + v_0 (t-t_0) - gamma
(t-t_0)^2/2`; the right side reaches 0 within time `(v_0 + sqrt(v_0^2 + 2 gamma rho_0))/gamma`. So
the pair hits, or the solution ends in another collision, before then. If `v_0 <= 0` the bound is
the radial free-fall time `rho_0^{3/2} sqrt(2/M')`.
*Proof.* Taylor with the integral remainder. QED.

*Isosceles families (ii), (iv).* Here `r = rho n` with `n` fixed, so every outer force has a
component `<= 0` along `n`, and `rho'' = -M/rho^2 - m_k rho/d_{ik}^3 <= -M/rho^2 < 0`. The program
checks the sign and the mirror symmetry at the exact rational state bodies `(3/2,0,±4)`,
`(-3/2,0,0)`, masses `(1,1,2)` (`the_isosceles_pair_separation_is_strictly_concave`; the same state
as c2-m1-c2 section 5). So `M' = M > 0` always, and any bounded-diameter orbit of (ii) or (iv) hits
within about one free-fall time. NOHIT fails for (ii), (iv).

*Collinear family (i).* Order the bodies so `{i,j}` is nearest and the third body is beyond `j` at
distance `D >= rho`. Then `rho'' = -M/rho^2 + tau`, `tau = m_k(1/D^2 - 1/(D+rho)^2)`, and

    tau rho^2 = m_k t^3 (2+t)/(1+t)^2,   t = rho/D in (0, 1].

*Lemma B3.* `f(t) = t^3(2+t)/(1+t)^2` is strictly increasing on `(0,1]` and `f(1) = 3/4`.
*Proof.* `d/dt log f = 3/t + 1/(2+t) - 2/(1+t) >= 3 - 3/2 = 3/2 > 0` for `t in (0,1]` (the first
term is `>= 3`, the last two are `>= -3/2`). `f(1) = 3/4`. QED. Mechanized on a grid with the
exact endpoint value (`the_collinear_tide_factor_is_increasing_and_peaks_at_three_quarters`).

So while `{i,j}` is nearest, `rho'' <= (-M + (3/4)m_k)/rho^2`. If `m_k < (4/3) M`, put
`M' = M - (3/4)m_k > 0`; then `rho'' <= -M'/rho^2` and Lemma B2 gives a hit (or another collision)
within the free-fall time.

*The case `m_k >= (4/3) M` is not forced, and the claim is decided against the method.* With
`m_k = 4`, `M = 2` (`4 >= 8/3`) and the exact rational state bodies at `0, 1, 21/10` (gaps `1, 11/10,
21/10`, so `{0,1}` is nearest), the program computes `rho'' = 21278/53361 > 0`
(`a_heavy_third_body_can_make_the_collinear_pair_accelerate_apart`): the third body's tide exceeds
the pair's self-attraction at `t = 10/11`, so the pair separation is instantaneously increasing and
the concavity argument is unavailable. Hence the unconditional claim "the collinear pair hits within
one binary period" is **not** proved here for `m_k >= (4/3) M`; and it is not proved at all when
the nearest pair changes, which is node M2.

*Verdict.* (ii), (iv): NOHIT fails (any bounded orbit hits). (i): NOHIT fails while `{i,j}` is
nearest and `m_k < (4/3) M`; the complementary regimes are open. All four families are retained.

## 4. Package (c): the secular algebra

### 4.1 Legendre coefficients and the degree-4 torque

`c_l` is the coefficient of `t^l` in `(1 - 2ut + wt^2)^{-1/2}`, `u = q·N`, `w = |q|^2`. The
recurrence `(n+1) c_{n+1} = u(2n+1) c_n - w n c_{n-1}` gives, as polynomial identities in `(u,w)`,

    c_2 = (3u^2 - w)/2,  c_3 = (5u^3 - 3uw)/2,  c_4 = (35u^4 - 30u^2 w + 3w^2)/8,

and `d c_l/du = 3u, (15u^2-3w)/2, (5/2)u(7u^2-3w)`. The last gives the degree-4 torque
`T4(X,N) = (X·N)(7(X·N)^2 - 3|X|^2) X×N`, with the `l = 4` piece `(5/24) T4(q,N)/R^5`. Mechanized
(`the_legendre_coefficients_match_the_closed_forms`,
`the_legendre_gradients_match_the_degree_4_torque`).

*Multipole weights.* With `α = β = 1/2`, `κ_l = β^{l-1} - (-α)^{l-1}` is `0` for odd `l` and
`2^{2-l}` for even `l` (checked to `l = 13`); in particular `κ_3 = 0` and `κ_4 = 1 - 3ν = 1/4`
with `ν = αβ = 1/4` (`the_multipole_weights_vanish_as_claimed`). This is the exact statement that
the octupole vanishes at equal masses and the hexadecapole does not (`m1o-equal-mass-octupole-
vanishing`); the `R^{-4}` and `R^{-6}` integrand terms are absent.

### 4.2 Kepler means and Wallis averages

*Wallis.* `(1/2π) ∫_0^{2π} cos^i E sin^j E dE` is `0` unless `i, j` are both even, in which case it
is `(i-1)!! (j-1)!!/(i+j)!!` (`-1!! = 0!! = 1`). Mechanized for `i, j <= 6`
(`the_wallis_averages_are_the_double_factorial_formula`).

*Kepler moments.* Over a Kepler orbit (semi-axis 1), `x = cos E - e`, `y = s sin E`, weight
`1 - e cos E`, the means are exact polynomials in `e`:

    <x>    = -3e/2                 <x^2>  = (1+4e^2)/2
    <y^2>  = (1-e^2)/2             <x^3>  = -5e(3+4e^2)/8
    <x y^2>= -5e(1-e^2)/8          <x^4>  = 3(1+12e^2+8e^4)/8
    <x^2y^2> = (1-e^2)(1+6e^2)/8   <y^4>   = 3(1-e^2)^2/8

All with an odd power of `y` vanish. Mechanized as polynomial identities in `e`
(`the_kepler_mean_moments_match_the_table`). The trace
`<x^2> + <y^2> = 1 + 3e^2/2` equals the closed form `tr M2 = (1/2)[3(1-e^2) - |s|^2 + 5|b|^2]`
(`the_legendre_mean_m2_and_the_torque_are_consistent`). These are the moments that build `M2, M3,
M4` of `m1o-equal-mass-octupole-vanishing` section 3, whose tensor identities are proved there.

### 4.3 Poisson brackets

The averaged tide is Hamiltonian in Delaunay variables with the `so(3)` brackets `{s_i, s_j} =
ε_{ijk} s_k`, `{s_i, A_j} = ε_{ijk} A_k`, `{A_i, A_j} = ε_{ijk} s_k/(ma)`. The algebraic content is
that `ε` is a Lie bracket: it is antisymmetric and satisfies Jacobi, checked exhaustively over all
`3^4` index tuples (`the_so3_structure_constants_are_antisymmetric_and_satisfy_jacobi`). The
identification of these brackets with the Kepler problem, and the averaging that produces the
polynomial identities above, are the named join **J-KEP**
(`j_kep_delaunay_averaging_and_poisson_brackets`).

### 4.4 Bernstein and the remainder

For `rho = |q|/(2R) < 1/2`, the terms of odd degree vanish at equal masses and the even-degree
remainder is bounded by

    sum_{l >= 6} l rho^l <= rho^6 sum_{j >= 0} (6+j) 2^{-j}.

The program proves the partial-sum closed form `sum_{j=0}^N (6+j) 2^{-j} = 14 - (N+8)/2^N` (exact,
for `N = 0..11`) and the arithmetic `(4/3)(14)/64 = 7/24`, so the remainder is `(7/24) |q|^6/R^7`
(`the_bernstein_tail_arithmetic_gives_seven_twenty_fourths`). The inequality `|dP_l(cos g)/dg| <= l`
used to bound each Legendre term is **J-BOOK**: Bernstein's inequality for the degree-`l`
trigonometric polynomial `P_l(cos g)`. Standard, not read here. The term-by-term differentiation of
the Legendre series inside `|q| < R` is likewise standard and not mechanized.

### 4.5 Topology and periods

The reduced secular space for `0 < |h| < 1` is a 2-sphere with the two poles read as equilibria, and
a compact regular level component of the one degree of freedom Hamiltonian is a single periodic
orbit with period the integral of `dx/|x'|` between simple roots. **Named `sorry`** (`J-TOP`,
`j_top_compact_level_is_a_periodic_orbit_and_reduced_space_is_a_sphere`). These are the facts
`m1o-quadrupole-secular-classification` names J4, J5, J6.

## 5. What is proved, what is named

Proved (mechanized, exact):

* Package (a): the codimension/dimension count; separation exactly for `k <= 2`.
* Package (b): the four-family classification, distinct masses leaving only collinear, equal masses
  adding no fifth; the collinear tide peak `3/4` and the heavy-third-body `rho'' > 0` example.
* Package (c): Legendre coefficients and gradients, multipole weights, Wallis averages, the Kepler
  moments as polynomial identities in `e`, the `M2` trace, the `so(3)` Jacobi identity, the
  Bernstein tail arithmetic.

Named `sorry` (unproved here): **J-HW** (Alexander duality plus the cohomological-dimension bound),
**J-SEC**, **J2** (Marsden-Weinstein), **J4** (band identification), **J-KEP** (Delaunay averaging),
**J-TOP** (one-orbit period, two-sphere), and **J-BOOK** (Bernstein; stated inside J-KEP's theorem).
The J-HW reduction to Alexander duality is the one improvement over the prior leaves, which only
quoted Hurewicz-Wallman.

## 6. Checks

```
uv run chemlean three_bodies/leaves/b4-m1-margin-local-03-geometry-symmetry.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-local-03-geometry-symmetry.chem.py
```

Reported: `23 theorems; resting 6 on sorry`. The second lists the six: `j_hw_...`, `j_sec_...`,
`j2_...`, `j4_...`, `j_kep_...`, `j_top_...`. The program prints a summary on `@main`.

## 7. Residuals covered

| id | item | where |
| --- | --- | --- |
| m1-margin-r44 | J-HW, J-SEC | section 2 |
| m1-margin-r46 | symmetry classification, J2 count, J4 identification, collinear hit claim | section 3 |
| m1-margin-r48 | quadrupole/octupole secular joins | section 4 |

Nothing here closes M1. It supplies sound, exact inputs (dimension, classification, secular algebra)
to the all-time strategies, and it keeps every open item named.
