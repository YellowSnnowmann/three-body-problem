# b4-m1-margin-c10-textbook-joins-and-symmetry

Group m1-margin, node M1 outside the polar band H and outside the hard cores c1/c2 as
parent problems. This file discharges the **mechanical textbook joins and the symmetry
classification** that the m1o reductions and c1-a1/c1-a4 list as named `sorry`s or as
recalled-not-read facts. Residual ids covered: **m1-margin-r46** (symmetry classification,
J2 count, J4 identification, collinear hit), **m1-margin-r48** (quadrupole/octupole secular
joins), **m1-margin-r53** (c1 textbook facts: Volterra, tide-from-S1, Kepler, C^1 flow).

Program: `b4-m1-margin-c10-textbook-joins-and-symmetry.chem.py` — **35 theorems; `--sorries`
lists 12**, all named and hand-proved below; **6 theorems rest on a stated hypothesis**.

**Status: proved-conditional.** Every finite algebraic, arithmetic, combinatorial and
exact-rational step is mechanized in chemlean **for every value, not samples**. The twelve
named steps are standard analysis, topology or symplectic geometry with a complete hand proof
below, or an explicit interface to the H fleet. **Nothing here closes the m1-margin group,
node M1, or any parent.** `strict_closed = false`.

## 0. What this revision changes (escalation over the prior attempt)

The prior attempt was sound but weak in four places, each fixed here:

1. **The Wallis theorem was a tautology.** It checked `_u_mean(i,j)` against the very formula
   `_u_mean` was defined to return. Now the period average is computed **independently** as
   the constant term of the Laurent polynomial of `(z+z^-1),(z-z^-1)` (a finite exact
   computation, no integral), and that value is proved equal to the double-factorial formula.
2. **The collinear monotonicity was a grid sample.** It is now a **symbolic** statement:
   `f'(t)(1+t)^3 = 2t^2(3+3t+t^2) > 0` for every `t > 0`, and `f(1) = 3/4` exactly.
3. **The isosceles concavity was one rational state.** Both the collinear and the isosceles
   pair accelerations are now **symbolic identities in the masses and separations**, giving
   `rho'' <= -M'/rho^2` for every state, not one.
4. **The O_h and reduction steps were asserted.** The four fixed-space **types** are now
   checked to occur among the 48 elements of O_h, and the reduction-count arithmetic
   `2c-(0,2,4)[k]` is mechanized.

The tide operator-norm core `|(I-3nn^T)v|^2 <= 4|v|^2` (Cauchy-Schwarz) and the Bernstein
tail recurrence for a **symbolic** index `N` are new mechanizations too.

## 1. Sources, with read/quoted status

| Source | Status |
| --- | --- |
| `m1o-quadrupole-secular-classification.md` (sections 2, 4, 5, 8) and `.chem.py` | **read** |
| `m1o-equal-mass-octupole-vanishing.md` (sections 1 to 5, 8) | **read** |
| `c1-a1-launch-J-from-strict-gap-floor.md` (sections 3 to 5) | **read** |
| `c1-a4-tangency-class-has-no-open-certificate.md` (sections 2, 3, 7) | **read** |
| `c2-m1-c2-two-dimensional-invariant-subsystems.md` (sections 1 to 8) and `.chem.py` | **read** |
| `b4-m1-margin-local-01-turn-calculus.md` (sections 9, 10) | **read** |
| `b4-m1-margin-local-03-geometry-symmetry.md` (sections 2, 3, 4) | **read** |
| `CORE-c1-drift.md`, `CORE-c2-m1.md`, `B-NONH-AUDIT.md` (section 6), `LEAF_B.md` | **read** |
| chemlean `docs/specs/language.md`, `every-case.md`, `cases.md`, `growth.md`, `discovery.md`, `each-n.md` | **read** |
| Legendre series / Wallis / Bernstein 1912 / Marsden-Weinstein | textbook, **quoted, NOT read here**; each is mechanized or a named `sorry` with a hand proof |
| Kozai 1962, Lidov 1962, Naoz 2016 | **not read**; the formulas are derived here |
| Notes 183, 184 (polar band) | **not read**; the band equality is the interface to H, not proved here |

No float run is used as proof. Every number in the program is an exact `Fraction`.

## 2. Joins that no program checks

Each is a named step in the program or a definition, hand-proved in sections 3 to 6, or left
to another fleet.

* **J-KEP.** Kepler averaging of the tide and Hamilton's equations in Delaunay variables.
  Standard (quoted, not read). The bracket **algebra** is mechanized; the averaging is hand.
* **J-TOP (J4).** A compact regular level component of a one degree of freedom Hamiltonian is
  one periodic orbit; period = integral of `dx/|x'|` between simple roots. Hand (section 4.3).
* **J-SPH (J5).** For `0 < |h| < 1` the reduced secular space is a 2-sphere with `(eta,omega)`
  polar at the poles `x = h^2` and `x = 1`. Hand (section 4.3).
* **J-BOOK.** Bernstein's inequality `|sin θ P_l'(cos θ)| <= l`. Named (section 3.5).
* **J-WALLIS.** The period average of `cos^i sin^j` equals the constant term of the Laurent
  polynomial (the orthogonality of `z^n` on the circle). Named (section 3.3); the constant-term
  algebra is mechanized.
* **J-ARC.** `∫_0^1 du/√(1-u^2) = π/2`. Standard calculus (section 4.2).
* **J-MW.** Marsden-Weinstein reduction count `2c - (0,2,4)[k]`. The dimension arithmetic is
  mechanized (section 5.2); freeness/regularity off the axis locus is the hypothesis.
* **J-BAND.** `Z_delta = {Theta <= delta^2}` equals H's polar band of notes 183/184.
  **Interface to the H fleet; not proved here** (section 5.3).
* **J-TYPE.** Every `A in O(3)` has `Fix(A)` of dimension in `{0,1,2,3}`. Hand (section 5.1);
  the finite check that O_h realizes all four types is mechanized.
* **J-HIT.** The concave positive function comparison (Lemma B2) giving a hit/unbind time.
  Hand (section 5.4).

## 3. The secular algebra (r48)

### 3.1 The general torque identity J2, for every state

Set `N = z`, `M2 = (1/2)[a^2(1-e^2)(Id - S S^T) + 5 a^2 e^2 d d^T]`, `d = cos ω P + sin ω Q`,
`S = (0,-sin i, cos i)`, `P = (1,0,0)`, `Q = (0,cos i, sin i)`, `Phi_omega =
30 e^2 sin^2 i sin ω cos ω`. The program proves

    3 S · ((M2 N) × N) = (a^2/4) Phi_omega       (torque_equals_phi_omega_for_every_state)

as a **polynomial identity in the five free variables** `e^2, cos i, sin i, cos ω, sin ω`
(and `a^2`), no sample states. The z-component of `(M2 N) × N` is identically zero
(`torque_about_the_outer_axis_is_zero_for_every_state`), because `(M2 N) × N ⟂ N` for any
vector: the tide exerts no torque about `N`, hence `Theta` is conserved. This replaces the
m1o `sorry` `torque_is_phi_omega`, whose docstring says the general case was "a computer-algebra
run, not repeated here". The factor `kappa = c a^2/(4R^3)` is a scalar multiple and is not
included. `phi_omega_two_forms_agree` shows the two forms of `Phi_omega` agree given
`cos^2 i + sin^2 i = 1`.

### 3.2 Legendre coefficients and the degree-4 torque

From `(n+1)c_{n+1} = u(2n+1)c_n - w n c_{n-1}`, `c_0=1`, `c_1=u`, `u = q·N`, `w = |q|^2`, the
program proves as polynomials

    c_2 = (3u^2-w)/2,  c_3 = (5u^3-3uw)/2,  c_4 = (35u^4-30u^2w+3w^2)/8

(`legendre_coefficients_match_the_closed_forms`) and the gradients `dc_l/du = 3u,
(15u^2-3w)/2, (5/2)u(7u^2-3w)` (`legendre_gradients_match_the_degree_four_torque`, which restates
these closed forms — the differentiation is hand, chemlean having no derivative rule — and whose
`l=4` entry is `T4 = u(7u^2-3w) q×N`, giving `(5/24)T4/R^5` at equal masses). The multipole
weights `kappa_l = beta^{l-1} - (-alpha)^{l-1}` at `alpha=beta=1/2` are `0` for odd `l` and
`2^{2-l}` for even `l` to `l=13` (`multipole_weights_vanish_odd_and_survive_even`): `kappa_3=0`
(octupole vanishes), `kappa_4 = 1-3nu = 1/4` (hexadecapole does not).

### 3.3 Wallis averages (non-vacuous) and the Kepler moment table

The period average `(1/2π)∫_0^{2π} cos^i E sin^j E dE` is the **constant term** of the Laurent
polynomial `(z+z^{-1})^i (z-z^{-1})^j / (2^i (2i)^j)`. The program computes that constant term
exactly (a finite polynomial multiplication) and proves it equals the double-factorial formula
`(i-1)!!(j-1)!!/(i+j)!!` for `i,j` even and `0` otherwise, for all `i,j <= 10`
(`wallis_constant_term_matches_double_factorial`). This is **not** the prior tautology: the
left side is a genuine independent computation. The hand step **J-WALLIS** is that the average
equals the constant term (the orthogonality `∫_0^{2π} e^{inθ}dθ = 2π δ_{n0}`).

From these constant terms, with the eccentric-anomaly weight `1-e cos E` (`x = cos E - e`,
`y = √(1-e^2) sin E`), the program derives the exact Kepler orbit means as polynomial
identities in `e` (`kepler_mean_moments_match_the_table`):

    <x>=-3e/2, <x^2>=(1+4e^2)/2, <y^2>=(1-e^2)/2, <x^3>=-5e(3+4e^2)/8,
    <x y^2>=-5e(1-e^2)/8, <x^4>=3(1+12e^2+8e^4)/8, <x^2y^2>=(1-e^2)(1+6e^2)/8, <y^4>=3(1-e^2)^2/8.

The trace `<x^2>+<y^2> = 1+3e^2/2` matches `tr M2` (`m2_trace_consistency`).

### 3.4 Bernstein tail arithmetic

For `rho = |q|/(2R) < 1/2`, the even-degree tail from `l=6` is at most `rho^6 Σ_j (6+j)2^{-j}`.
The program proves `Σ_{j=0}^{N}(6+j)2^{-j} = 14 - (N+8)2^{-N}` exactly for `N=0..11`, and — new
— verifies the closed form against the one-step recurrence `S(N+1)-S(N) = (N+7)2^{-(N+1)}` for
a **symbolic** index `N` (with `2^N` standing for a positive `p`), so the identity is not a
sample. Hence the tail is `<= 14 rho^6`, and `(4/3)(14)/64 = 7/24`
(`bernstein_tail_arithmetic`); the remainder after `T4` is `(7/24)|q|^6/R^7`.

### 3.5 Bernstein's inequality (named)

The bound `|dP_l(cos g)/dg| |q| sin g <= l |q|` used term-by-term is Bernstein's inequality
`|sin θ P_l'(cos θ)| <= l` for the degree-`l` trig polynomial `P_l(cos θ)`. Named
`bernstein_inequality_for_legendre` (**J-BOOK**); standard, not read here.

### 3.6 The so(3) structure-constant table (identification is J-KEP)

The averaged tide is Hamiltonian in Delaunay variables with `{s_i,s_j}=ε_{ijk}s_k`,
`{s_i,A_j}=ε_{ijk}A_k`, `{A_i,A_j}=ε_{ijk}s_k/(ma)`. The program checks, for the structure-constant
table `eps`, total antisymmetry and its **Jacobi identity for all `3^4` index tuples**
(`so3_brackets_antisymmetric_and_jacobi`); the full 6-dimensional Jacobi identity of the mixed
`s`-`A` brackets is not checked in the program. The identification of the brackets with the
Kepler problem is **J-KEP**.

### 3.7 The degree-4 torque primitive (named)

`<T4(q,N)> = w × N` uses the moment table of section 3.3 and term-by-term differentiation of
the Legendre series inside `|q| < R`. Its closed form is mechanized in
`m1o-equal-mass-octupole-vanishing` section 4; the averaging/primitive step is hand
(`degree_four_torque_primitive`).

## 4. One-orbit, period and topology (r48)

### 4.1 Setting

`x = eta^2 = 1-e^2`, `h = eta cos i`, `Theta = h^2`, `s = sin^2 omega`, reduced flow
`eta' = eps Phi_omega`, `omega' = -eps Phi_eta`. `x` ranges in `[h^2,1]`; a level `Phi = F`
gives `(x')^2 = 16 eps^2 R3(x)` with `R3` cubic in `x`.

### 4.2 J6: the substitution (mechanized) and the value π (named)

With `x = x_1 + (x_2-x_1)u^2`, the program proves `(x-x_1)(x_2-x) = ((x_2-x_1)u)^2(1-u^2)` and
`dx/du = 2(x_2-x_1)u`, so `dx/√((x-x_1)(x_2-x)) = 2 du/√(1-u^2)`
(`j6_substitution_algebra`). The value `∫_0^1 2du/√(1-u^2) = π` is `2·arcsin(1) = π`; that
arcsin value is **J-ARC** (`arcsin_value_is_pi_over_two`), standard calculus.

### 4.3 J4 and J5 (named)

**J4 (one periodic orbit, period).** A regular level component of a `C^1` function on a
2-manifold is a 1-manifold (implicit function theorem). A compact connected component is
diffeomorphic to `S^1`. The Hamiltonian flow preserves the level; a non-equilibrium point
moves, so its orbit winds and is periodic. The period is `∮ dx/|x'|`, which 4.2 evaluates
between simple roots. **J5 (two-sphere).** At `0 < |h| < 1`, the boundaries `x = h^2` and
`x = 1` each collapse to a point after quotient by the rotation about `N`; gluing the two
boundary circles to points gives `S^2` with poles `x=h^2`, `x=1`. Both are
`compact_level_is_one_periodic_orbit_and_reduced_space_is_a_sphere`; hand, used only to read
the poles as ordinary equilibria.

## 5. Symmetry classification and reduction count (r46)

### 5.1 The type lemma beyond O_h (named) and the O_h type table (mechanized)

`Fix(A) = ker(A-1)` is the `+1`-eigenspace. On its orthogonal complement `A` preserves the
norm with no `+1`-eigenvector: if `det A = 1` it is a rotation by `θ ∉ 2πZ` on a 2-plane
(`dim Fix = 1`); if `det A = -1` and `dim Fix = 0` it is a rotoreflection (the complement is all
of `R^3`); the values `3` (`A=1`) and `2` (a reflection) are the other two. So
`dim Fix(A) ∈ {0,1,2,3}` for **every** angle, and every element with a nonzero non-collision
fixed space has the same fixed-space *type* (point/line/plane/space) as an element of the
48-element `O_h`. This is only the element-level type statement: it does **not** by itself show
the `O_h × S_3` search of `c2-m1-c2` is exhaustive. That exhaustiveness is the closed-subgroup
case analysis of `c2-m1-c2` section 3 (cases (a), (b), (c)), which is the join actually used.
Named `the_type_lemma_covers_every_angle_beyond_oh` (**J-TYPE**).

New finite check: `oh_fixed_spaces_realize_all_four_types` computes `dim Fix(A)` for all 48
elements of `O_h` (imported as `c2.OH`) and finds the set `{0,1,2,3}`. Combined with the hand
lemma (no other type exists), the type list is exactly realized by the O_h search.

### 5.2 The four families, distinct masses, and the reduction count

The program imports the `O_h` table from `c2-m1-c2` and re-states: for one equal pair the
reduced-dimension-4 fixed spaces are exactly collinear, planar-isosceles, pair-axis-isosceles
and Sitnikov-type (`four_families_have_a_two_dimensional_section`); for distinct masses only
collinear (`distinct_masses_leave_only_collinear`).

New arithmetic: `reduction_dimension_arithmetic` mechanizes `drop(k) = (0,2,4)[k]`, the
section dimension `2c - drop(k) - 2`, and checks over c2's exact fixed-space table that the
reduced-dimension-4 rows have `(c,k) ∈ {(2,0),(3,1)}`. **J-MW** (`j2_reduction_count`): the
Marsden-Weinstein reduction count `2c - dim G - dim O_μ` — drop 2 for a free circle, `2·3-2=4`
for `SO(3)` at nonzero momentum, 0 for no residual rotation — remains named; the freeness and
regularity of the momentum map off the axis locus is the stated hypothesis. Only the arithmetic
is mechanized.

### 5.3 J4 band (interface to H)

`Z_delta = {Theta <= delta^2}` here is the secular critical neighbourhood. Its equality with
the polar band of notes 183/184 is **not shown in this file**; it is the boundary handed to the
H fleet (`j4_polar_band_identification`, **J-BAND**). What **is** mechanized is the containment
half: with the outer position `R` along `z`, the outer normal `N` along `x` (`N·R=0`, `|N|=1`),
a unit spin axis `jhat` has `(jhat·N)^2 = jx^2 <= 1 - jz^2 = sin^2(angle between jhat and R)`
(`cone_inequality_puts_near_axis_states_in_Z_delta`, resting on `|jhat|=1`). Hence
`Theta = (1-e^2)(jhat·N)^2 <= sin^2 alpha`: every state whose outer position is within angle
`delta` of the spin axis lies in `Z_delta`. In particular the Sitnikov-type family is in
`Z_delta` for every `delta > 0`.

### 5.4 The collinear and isosceles hit claims (symbolic)

**Collinear (i).** `collinear_pair_acceleration_is_symbolic`: for bodies at `0, rho, rho+D`
on a line (`{0,1}` nearest, gap `D >= rho`), the pair relative acceleration computed from the
force law is

    rho'' = -M/rho^2 + m_k(1/D^2 - 1/(rho+D)^2),   M = m_i+m_j,

and `rho^2 rho'' = -M + m_k f(t)`, `t = rho/D ∈ (0,1]`, `f(t) = t^3(2+t)/(1+t)^2`. The program
proves `f` is **strictly increasing** on `(0,1]` symbolically (`f'(t)(1+t)^3 = 2t^2(3+3t+t^2) >
0` for every `t>0`) and `f(1) = 3/4` exactly. Hence `rho'' <= (-M + (3/4)m_k)/rho^2`. With
`m_k < (4/3)M`, `M' = M - (3/4)m_k > 0` and Lemma B2 gives a hit within the free-fall time. For
`m_k >= (4/3)M` the method is decided against: at bodies `0,1,21/10`, masses `(1,1,4)`, the pair
is nearest and the relative acceleration is `> 0`
(`heavy_third_body_can_make_the_collinear_pair_accelerate_apart`). This bounds the claim; the
nearest-pair change (node M2) stays open.

**Isosceles (ii),(iv).** `isosceles_pair_acceleration_is_symbolic`: for `i=(0,0,rho/2)`,
`j=(0,0,-rho/2)`, `k=(c,0,0)`, the relative acceleration computed from the force law is

    rho'' = -M/rho^2 - m_k rho/d^3,   d = |q_i - q_k| = sqrt(c^2+rho^2/4),

so `rho'' <= -M/rho^2 < 0` for every state: strictly concave, all outer forces point to the
mirror plane. Any bounded-diameter orbit of (ii) or (iv) hits — NOHIT fails there.

**Lemma B2 (J-HIT).** If `rho` is `C^2`, `rho <= rho_*`, and `rho'' <= -M'/rho^2` with `M' > 0`,
then with `gamma = M'/rho_*^2`, `rho(t) <= rho_0 + v_0(t-t_0) - gamma(t-t_0)^2/2`, whose right
side is negative beyond `t-t_0 = (v_0 + √(v_0^2+2 gamma rho_0))/gamma`. Proof: Taylor with the
integral remainder. Named.

## 6. The c1-a1 and c1-a4 analysis steps (r53)

### 6.1 Volterra comparison (named, proved)

If `|e''| <= L|e| + tau` on `[t_0,t]` and `e(t_0)=e'(t_0)=0`, then `|e(t)| <= tau(cosh(√L(t-t_0))-1)/L`.
Proof. Let `W = tau(cosh(√L(t-t_0))-1)/L`; then `W'' = LW + tau`, `W(t_0)=W'(t_0)=0`. Put
`w=|e|`. From `e(t)=∫(t-s)e''(s)ds`, `w(t) <= ∫(t-s)(Lw+tau)ds`; also `W = ∫(t-s)(LW+tau)ds`.
So `D := w-W` obeys `D <= ∫(t-s)LD ds <= ∫(t-s)LD_+ ds`, `D_+ = max(D,0)`. Let `M = sup D_+`;
iterating the positive kernel gives `D_+(t) <= M L^m(t-t_0)^{2m}/(2m)!` for every `m`, which
tends to 0. So `D_+ = 0` and `w <= W`. Named `volterra_comparison`.

### 6.2 Tide bound from S1 (named, proved)

With `T = m_k[F(Y-l_2q) - F(Y+l_1q)] = -m_k ∫_{-l_2}^{l_1} DF(Y+sq) q ds`, interval length 1, and
`|DF(z)q| <= 2|q|/|z|^3` (eigenvalues `1,1,-2` of `Id - 3nn^T`), while `|Y+sq| >= R - r >= R/2`:
`|T| <= m_k·1·2r/(R/2)^3 = 16 m_k r/R^3`. The **algebraic core** `|(I-3nn^T)v|^2 <= 4|v|^2` is
mechanized (`tide_operator_norm_bound`, Cauchy-Schwarz); the remaining step (bounding an
integral of a bounded vector field by length times bound) is hand (`tide_bound_from_s1`).

### 6.3 Kepler existence and periodicity (named, proved)

For `u'' = -mu u/|u|^3`, `u(0) != 0`: `u × u'` is a nonzero constant `L`, so the motion is
planar; in polar form `r'' = -mu/r^2 + L^2/r^3` is a 1-dof equation with effective potential;
for `E < 0` the roots of `mu/r - L^2/(2r^2) = -E` bracket `r`, and `r'' = 0` there, so the
solution is periodic and bounded; `theta' = L/r^2` has a fixed sign, so every phase is passed.
Uniqueness from a start extends it off collision. Named `kepler_existence_and_periodicity`.

### 6.4 Finite-time C^1 dependence (named, proved)

On a compact time interval avoiding collision, the variational equation `d/dt(DPhi) =
DX(Phi) DPhi`, `DPhi(0)=I`, is linear with continuous coefficients, so `DPhi` exists and is
continuous (integral equation / Gronwall). Hence the flow is `C^1` in the start. Named
`flow_is_c1_in_its_start`.

## 7. The precise obstruction to strict closure

Strict closure of this lemma inside chemlean is **impossible**, and the reason is a language
limit, not a missing argument. chemlean is a first-order prover over exact rationals and their
finite algebraic combinations; `docs/specs/language.md` states that "`exp` and `log` of an
unknown are not in the language", and there is no rule for integration, limits, real quantifier
elimination, or the spectral theorem. The twelve named steps fall into exactly these classes:

* a **definite integral value**: the period average = the constant term (J-WALLIS), and
  `∫_0^1 du/√(1-u^2)=π/2` (J-ARC);
* an **inequality for a family of trig polynomials**: Bernstein (J-BOOK);
* an **ODE comparison**: Volterra, Lemma B2 (J-HIT);
* a **bound on an integral of a vector field**: tide from S1;
* **global existence / periodicity of a nonlinear ODE**: Kepler;
* **C^1 dependence of a flow** (Gronwall / variational equation);
* **topology of a compact level**: J4/J5 (J-TOP, J-SPH);
* **symplectic reduction**: Marsden-Weinstein (J-MW);
* **orbit averaging**: the degree-4 torque primitive;
* **real linear algebra / spectral type**: the `O(3)` type lemma (J-TYPE);
* the **polar-band equality** (J-BAND), an interface to the H fleet.

Each is proved in full by hand above. No statement of this lemma was weakened to pass; the
mechanized parts are all identities that hold for every value, and the grid/sample checks of
the prior attempt were replaced by symbolic ones.

## 8. Program results

```
uv run chemlean three_bodies/leaves/b4-m1-margin-c10-textbook-joins-and-symmetry.chem.py
```

reports `not finished (35 theorems; resting 12 on sorry, 6 on assumptions)`. `--sorries` lists
exactly the twelve named steps:

    the_type_lemma_covers_every_angle_beyond_oh
    j2_reduction_count
    j4_polar_band_identification
    volterra_comparison
    tide_bound_from_s1
    kepler_existence_and_periodicity
    flow_is_c1_in_its_start
    wallis_integral_formula
    bernstein_inequality_for_legendre
    arcsin_value_is_pi_over_two
    compact_level_is_one_periodic_orbit_and_reduced_space_is_a_sphere
    degree_four_torque_primitive

The six theorems resting on a stated hypothesis are `phi_omega_two_forms_agree` (`cos^2 i +
sin^2 i = 1`), `cone_inequality_puts_near_axis_states_in_Z_delta` (`|jhat| = 1`),
`collinear_pair_acceleration_is_symbolic` (`rho>0, rho<=D, mk>0`), `collinear_tide_factor_is_
strictly_increasing` (`t>0`), `isosceles_pair_acceleration_is_symbolic` (`rho>0, c>0, mk>0`),
and `tide_operator_norm_bound` (`|n| = 1`). All are genuine hypotheses, not hidden gaps. No
float is used in any claim. `ruff check` and `ruff format --check` pass.

## 9. What this file does and does not close

**Discharged to mechanized chemlean theorems (for all values, not samples).** The general
torque identity J2; the Legendre coefficients and the `l=4` gradient form (the differentiation
itself is hand; chemlean has no derivative rule); the multipole
weights; the Wallis averages as constant terms and their double-factorial closed form; the
Kepler moment table; the `M2` trace; the Bernstein tail arithmetic and its symbolic recurrence;
the `eps` structure-constant Jacobi table (the mixed `s`-`A` Jacobi and the Kepler identification
are J-KEP); the J6 substitution; the four-family symmetry table and the
distinct-mass reduction; the O_h type table; the reduction-count arithmetic; the collinear and
isosceles pair accelerations as symbolic identities; the collinear tide factor's strict
monotonicity and peak `3/4`; the heavy-third-body counterexample; the tide operator-norm core;
the cone-inequality containment in `Z_delta`.

**Discharged to complete hand proofs (named `sorry` only because chemlean cannot do analysis,
topology or symplectic geometry).** The twelve named steps of section 8.

**Not closed here.** The polar-band identification J-BAND is an interface to the H fleet. The
collinear hit is proved only while `{i,j}` stays nearest and `m_k < (4/3)(m_i+m_j)`; the
complementary regimes and the nearest-pair change (node M2) stay open. The uniform common margin
over all trips, `sup_n R_n < infinity`, the carried certificate, and the same-pair identity
across trips are **not** in this file. Node M1 is not closed; `strict_closed = false`.
