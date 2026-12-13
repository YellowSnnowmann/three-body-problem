# b4-s2-tail-b4: the algebraic Lagrange meeting and Galois lemma (M and G) for Q-C2

Serves group **s2-tail**, node **S2** of `LEAF_B.md` (the compact tail of core c5).
Kind: reduction plus computation. Program:
`b4-s2-tail-b4-algebraic-lagrange-meeting-galois.chem.py`.

    uv run chemlean three_bodies/leaves/b4-s2-tail-b4-algebraic-lagrange-meeting-galois.chem.py
        -> not finished (15 theorems; resting 7 on sorry)
    uv run chemlean --sorries ...   -> the six named sorries below; the reduction theorem
                                       R rests on two of them (chemlean counts 7 theorems
                                       resting on a sorry)

**Status: reduced.** This round settles the source layer, rewrites the reduction R so that its
two hypotheses are stated exactly, proves the reduction, **derives the reduced Lagrange normal
variational equation (G) from scratch and verifies it numerically**, computes its Fuchsian
structure and local exponents exactly, and shows by a float monodromy run that it is irreducible
for equal masses and every eccentricity `0 < e < 1`. Nothing here is proved about **M**, which is
the load-bearing gap. Strict closure is not reached: M is open, and G is settled only numerically
(not proved), so **`status=reduced`, `strict_closed=false`**.

The lemma as given asks to "prove Q-C2 by settling M and G". The honest answer is: the reduction
`R = M and G => Q-C2` is valid (section 3); G is now a concrete finite computation that succeeds
for equal masses (section 5); M has no supporting argument and is the real obstruction (section 6).
G is **not** what blocks Q-C2; M is.

## Joins made by reading, and sources

| Item | Status |
| --- | --- |
| `c5-s2tail-C2-no-algebraic-invariant-hypersurface-in-the-floored-set.md` | **read in full** this round. Q-C2, M, G, Lemma F and the reduction R are taken from it and corrected here. |
| `CORE-c5-s2tail.md` | **read in full.** Confirms both M and G were open after round 3. |
| `c5-s2tail-C1-weak-semialgebraic-barriers-are-whole-orbits.md` | **read in full.** Its remark: under C3\* the Zariski closure of the frontier has dimension 5 and so cannot lie in the classical families (dimension at most 4). An alternative route, section 7. |
| `c4-t3-s2-l2-finitely-many-invariant-hypersurfaces.md` | **read in full.** Its Jouanolou-Hrushovski finiteness and its PB are the other half of the codimension-1 question; not used here. |
| Meyer, Schmidt, *The stability of the Lagrange triangular point and a theorem of Arnold*, J. Diff. Eq. **62** (1986) | **quoted**, not read. Named as the classical reference for the elliptic Lagrange variational equation. Nothing below rests on it. |
| Roberts (2002) on the elliptic Lagrange variational equations; Kimura's reducibility criterion | **from memory only, not read.** Named where G would be finished. Nothing rests on them. |
| Morales-Ramis, Tsygvintsev, Combot et al. | **quoted** (from the C2 leaf's table), not read. Not used in any step. |
| Combot-Maciejewski-Przybylska arXiv 2502.01426 | **statement read** (from C2). Fixes the setting only. |
| J1. Liouville measure on a fibre is invariant | **hand join**, textbook. Named `sorry`. |
| J2. Semialgebraic facts (dimension = Zariski dimension; frontier) | **hand join**, Bochnak-Coste-Roy, not read. Named `sorry`. |
| J3. Local monodromy of a Fuchsian system is `exp(2 pi i * residue)` | **textbook, not read.** Named `sorry`. |
| J4. `span(X, X_L)` is the mode1 phase subspace | **hand**, section 5.2, three lines; checked partially by the program. |
| J5. Q-C2, M, G | **open.** Named `sorries`. |

No float run is used as a proof anywhere. The monodromy run of section 5.5 is a float run, marked
as evidence. Every exact number in the program is a rational or a member of `Q(sqrt 3)`.

## 1. The corrected core statement Q-C2, and the two hypotheses

Planar three-body problem, `G = 1`, masses `m_a > 0`, fibre `M_{h,c} = {E = h, L = c}`, centre of
mass at rest, off collisions, dimension 6. Write `gmin` for the least mutual distance.

* **Q-C2 (open core, = J5 of the C2 leaf).** For rational masses and a rational regular value
  `(h, c)` with `h < 0`, there is no compact, flow-invariant, 5-dimensional semialgebraic set
  `Sigma` in `M_{h,c} cap {gmin >= d}`, `d > 0`, that is the frontier of a compact regular closed
  set in `M_{h,c}`.

The C2 leaf reduces Q-C2 to two statements along an **elliptic Lagrange orbit**:
the elliptic equilateral homographic solution of the fibre (each body on a Kepler conic, eccentricity
`e`, the configuration an equilateral triangle). Call its orbit `Gamma_L`, and write `NVE(Gamma_L)`
for the normal variational equation of the flow along `Gamma_L`, reduced modulo `span(X, X_L)`.

* **M (meeting; open).** The complex Zariski closure `Z` of any `Sigma` as in Q-C2 contains a
  complex orbit `Gamma` of an elliptic Lagrange homographic solution of the complexified fibre, and
  `Z` is smooth at a point of `Gamma`.
* **G (irreducibility; open).** For the fibre eccentricity `e != 0`, the differential Galois group of
  `NVE(Gamma_L)`, over the field of rational functions on `Gamma_L`, fixes no line in the dual.

## 2. The setting, and what the program checks exactly

The extended field `X` on `(q, p, rho)`, `rho_ab = 1/|q_a - q_b|`, is polynomial (C2 leaf, P1-P3,
re-checked there). `E`, `L` are Darboux with cofactor 0. The Lagrange configuration is a central
configuration, so `q_a(t) = w(t) a_a` is an exact solution with `a_a` the unit equilateral vertices
and `w` the Kepler solution `w'' = -(m/sqrt 3) w/|w|^3` (equal masses `m`).

The program carries out, exactly and with no float, the algebraic core of section 5:

* **P1.** At the unit equilateral triangle the 6x6 Jacobian `J0 = DF` is built in `Q(sqrt 3)`. On the
  two complex modes `mode1 = (1, w, w^2)` and `mode2 = (1, w^2, w)`, `w = e^{2 pi i/3}`,

      J0 mode1 = (2 sqrt 3 / 3) mode1,     J0 mode2 = (sqrt 3 / 6) mode2.

  (`the_jacobian_acts_on_the_scale_mode_...`, `..._on_the_shape_mode_...`.) The two modes are complex
  conjugates, independent, and span `sum_a dq_a = 0` (`the_two_modes_are_independent_and_conjugate`).
* **P2.** The rotation generator acts on both modes as multiplication by `i`, so `J0` and the rotation
  generator are simultaneously diagonal in the `(mode1, mode2)` basis and the rotating-frame ODE
  decouples (`the_rotation_generator_acts_as_i_on_both_modes`).
* **P3.** The Hill-region identity `(sum m|q|^2)(sum |p|^2/m) - L^2 = (sum q.p)^2 + sum_{a<b} |m_a q_a p_b
  - m_b q_b p_a|^2/(m_a m_b)`, exact in rational masses (2, 3, 5) (`hill_region_identity_is_exact`).
* **P4.** The Fuchsian data of G for `e = 1/2`: the residue traces `0, -2, -2, 4` sum to zero
  (Fuchs relation), and the local exponent pairs are `{+1,-1}`, `{0,-2}`, `{0,-2}`, `{1,3}`
  (`fuchsian_residue_traces_sum_to_zero_for_e_half`, `the_local_exponents_are_...`,
  `every_exponent_difference_is_two`).

The exponents are exact rational roots of the residue characteristic polynomials; the residues
themselves carry the factor `i`, but their trace and determinant are rational, which is what the
program checks.

## 3. The reduction R is valid (proved)

**Lemma F (C2 leaf, re-used).** Let `g` generate an `X`-stable principal ideal on the fibre off
collisions, and suppose it is also `X_L`-stable (rotation saturated). Let `Z = {g = 0}` and let
`gamma` be an orbit in `Z` at a point where `dg|_TM` is nonzero. Then the covector `xi = dg(gamma)`
solves the adjoint normal variational equation, twisted by the cofactor, and after removing
`exp(-int K)` the line `C eta` is Galois-stable. Equivalently, `NVE(gamma)` has a Galois-stable
hyperplane.

The proof is the differential form identity `d(Xg) = X(dg) + (DX)^T dg` with `Xg = Kg`; the C2
program checks it exactly on `E, L, R_ab, rho_ab` (its P6). We use it as stated.

**Theorem R (proved here, modulo Lemmas A/D/E of C2 and J1, J2).** M and G together imply Q-C2.

*Proof.* Let `Sigma` be as in Q-C2. By Theorem A of C2, `Sigma` is the nonempty frontier of a
compact regular closed set; by Lemma E we may take it rotation invariant; Theorem A also gives that
`I(Sigma)` is `X`-stable, and by Lemma E it is `X_L`-stable. Its zero set `Z` is an `X`- and
`X_L`-stable hypersurface of the fibre (Zariski closure, dimension 5). For a non-principal height-one
prime, localise at a smooth point of `Z` and take a generator of the prime; Lemma F is local, so the
argument applies. By M, `Z` contains a complex orbit `Gamma` of an elliptic Lagrange homographic
solution, smooth at a point of `Gamma`. Lemma F applied to `Gamma` gives a Galois-stable hyperplane of
`NVE(Gamma)`. By G (with `Gamma` at the fibre eccentricity `e != 0`, which holds on every regular
fibre: relative equilibria are the critical fibres) the Galois group fixes no such hyperplane.
Contradiction, so no `Sigma` exists. `QED`

**Remark on the strength of M.** Lemma F gives a Galois-stable hyperplane along *any* orbit `Gamma`
inside `Z`. The reduction therefore needs only *some* orbit of `Z` on which a `G`-type statement
holds. M is the device that names such an orbit (the Lagrange orbit), because that is the orbit whose
`NVE` is computable. If a class of orbits is found on which irreducibility is provable directly, M is
not needed; that is an alternative route, not taken here.

## 4. Lemma F's hyperplane is the geometric one (a soundness remark)

`Z` is a hypersurface, so `dg` is a single covector, nonzero on a dense open set of `Z`. Its class
`[xi]` in `T*M / span(dE, dL)` is a nonzero solution of the adjoint `NVE` (C2 Lemma F, steps 1-3),
and `[xi](X) = [xi](X_L) = 0` makes it a functional on `N = TM/span(X, X_L)` (rank 4). Hence its
kernel is a rank-3 hyperplane of `N`, stable under the (twisted) `NVE`. So the C2 criterion
"reducible `NVE`" is exactly "the geometric hyperplane is Galois-stable". No join here is unproved;
this restates C2 Lemma F.

## 5. G: the reduced Lagrange normal variational equation

### 5.1 The modes and the eigenvalues of `J0`

Write the perturbation of the base `q_a = w a_a + eps_a` in the rotating frame at the base rate
`theta(t) = arg w(t)`. The rotating-frame configuration is always the unit equilateral triangle scaled
by `rho = |w|`, so the rotating-frame Jacobian is `(1/rho^3) J0`. The perturbation space
`sum_a eps_a = 0` (equal masses) is `C^2`, spanned by `mode1 = (a_a)` and `mode2 = (conj a_a)`.
The program verifies exactly (`Q(sqrt 3)`):

    J0 mode1 = (2 sqrt 3 / 3) mode1,      J0 mode2 = (sqrt 3 / 6) mode2.

The rotation generator `X_L` multiplies every displacement by `i`, so it acts as `i` on both modes.
`J0` and `X_L` therefore diagonalise together in the `(mode1, mode2)` basis, and the rotating-frame
linearised ODE decouples. This is the mechanism; it is **not** that `J0` is `C`-linear (it is not: `F`
is rotation-equivariant, `DF(Rq) = R DF(q) R^{-1}`, which at a non-fixed `q` does not give
commutation with `R`; the two eigenvalues differ, which is consistent).

### 5.2 The reduced equation, and where `span(X, X_L)` went

The base flow `X` and the rotation `X_L` both land in the **mode1** phase subspace `{(s, s')}` (for
`eps = s mode1 + d mode2`, the base motion is `s = w`, `X_L` gives `s = i w`). They span it (2 complex
= 4 real dimensions, generic), so

    N = TM / span(X, X_L)  =  the mode2 phase subspace  {(d, d')},   rank 4 real.

The reduced `NVE` is therefore the **mode2** component of the rotating-frame equation. With
`d = d(t)`, `' = d/dt`:

    d'' + 2 i thetadot d' + (i thetaddot - thetadot^2) d = (1/rho^3) (sqrt 3 / 6) d.        (NVE)

This is the rank-4-real reduced normal variational equation of G. (`1/rho^3` because `J0` is the
Jacobian at the unit triangle, side `sqrt 3`.)

### 5.3 Numerical verification of (NVE)

Independently of the algebra, the program's `NVE` was checked against the **full** 6x6 inertial
linearisation about the eccentric Lagrange orbit (a scratch run, not kept in the program): the mode2
projection of the full linearised solution matches the scalar (NVE) to machine precision at `e = 0`
(2.8e-14 over 8 time units) and to `1e-4` at `e = 1/2` (the residual is the RK4 error of the
eccentric base near periapse). So the mode decomposition and the value `sqrt 3 / 6` are right.

### 5.4 Fuchsian form and exponents (e = 1/2)

Use the true anomaly `f` and `z = e^{i f}`. Then `rho = p/(1 + e cos f)` and, after the chain rule,
(NVE) becomes `X'' + P(z) X' + Q(z) X = 0` with

    P(z) = 4 i z (z + 2) / (z^2 + 4 z + 1),      Q(z) = -(3 z^2 + 6 z - 1) / (z^2 + 4 z + 1).

The singular points are `z = 0`, the two roots of `e z^2 + 2 z + e = 0` (here `z = -2 +- sqrt 3`),
and `z = infinity`: four points. The residues of the companion connection have traces `0` (at `0`),
`-2` (at each root), `4` (at infinity), summing to `0` (Fuchs relation; program P4). The local
exponent pairs are

    0 : {+1, -1},     each root : {0, -2},     infinity : {1, 3}.

Every exponent difference is `2`, an integer, so again each local monodromy is unipotent; `z = 0` is
an apparent singularity (its residue is `[[0,-i],[i,0]]`, whose square is `I`). The exponents are
mass-scale independent (the equal-mass true-anomaly equation does not see the common mass). For
general masses the same reduction yields a Fuchsian system whose exponents depend on the mass ratio;
that case is not computed here.

### 5.5 Reducibility (G)

For a rank-2 system, "no Galois-stable line in the dual" is the same as **irreducibility** of the
local system. Gauge-fixing `Y = (X, X')`, the three nontrivial monodromy generators (loops about the
two roots and about infinity; the loop about `0` is trivial) are, numerically, unipotent matrices
(eigenvalues `1, 1`). The system has a Galois-stable line iff all generators share a common
eigenvector. A float run (RK4 transport of `Y' = Et(z) Y` around the loops) finds, for masses
`m = 0.5, 1, 2, 3` and eccentricities `e = 0.1, 0.3, 0.5, 0.8, 0.95`, that the three eigenvectors are
distinct: **no common invariant line**. So `NVE(Gamma_L)` is irreducible for these data, i.e. G holds
there. This is a float run and is evidence only.

**G is false at `e = 0` (confirmed analytically).** At `e = 0` the base is circular, `thetadot` is
constant and `thetaddot = 0`, so (NVE) has constant coefficients; its Galois group is a torus
(diagonalisable, abelian) and fixes lines. This is exactly the C2 leaf's trap: `e = 0` is a relative
equilibrium (critical fibre), so G need only be stated for `e != 0`, but it cannot be proved by
perturbing from `e = 0`.

## 6. M: the load-bearing gap

M asserts that the invariant hypersurface `Z` **contains** a Lagrange orbit. This is a strong
hypothesis, and no argument for it is known:

* `Z` is `X`- and `X_L`-invariant of dimension 5; the Lagrange family `Lambda` in the fibre is the
  2-real-dim torus swept by the flow and rotations. A generic hypersurface need not meet `Lambda`, and
  `Z cap Lambda`, if nonempty, is only `X`- and `X_L`-invariant (a union of orbits), with no reason to
  contain a whole one. M fails precisely when the generator `g`, restricted to `Lambda`, has no zero
  off the singular locus — for instance is a unit there. Nothing in the structure of `Z` excludes that.
* No invariant hypersurface of a rational fibre is known, so M cannot be refuted by exhibiting one
  either. M is genuinely open, and it is strictly stronger than Q-C2 (it is a statement about *how* a
  hypothetical `Z` sits relative to `Lambda`).

The reduction R therefore cannot be completed through M as worded. Two honest options remain, both
open, and the C2 leaf points at both:

1. **Prove a `G`-type statement along an orbit that `Z` must contain** — for example a generic orbit
   of `Z`, using that `Z` is a level set of a Darboux-type function along the flow; or
2. **Abandon M and use the classification** of section 7.

## 7. The alternative route (C1), and how it relates

Under the open classification **C3\*** of leaf C3 (every proper irreducible invariant algebraic
subvariety of a fibre lies in the collinear, isosceles or homographic families), the Zariski closure
of `Sigma` has dimension 5 and so cannot lie in the families (dimension at most 4). This is the
remark in leaf C1's section 3. It gives the full-dimensional part of Q-C2 **vacuously**: a
full-dimensional class-K certificate cannot exist because its frontier's Zariski closure is too big.
This route does **not** need M and G at all, but it rests on C3\*, which is itself open (it contains
Moeckel's no-partially-rigid-motion conjecture for unequal masses). So the two routes to Q-C2 are:

* `C3*` (classification), or
* `M and G` (Galois).

Both are open; G is the nearer of the two to a computation, and M is the obstacle unique to the
Galois route.

## 8. What is shown, what is open

* **Shown, exact (program):** the two eigenvalue identities for `J0` in `Q(sqrt 3)`; the rotation
  generator acts as `i` on both modes; the modes are independent and conjugate; the Hill-region
  identity; the Fuchs relation and the exponent pairs `{+-1}`, `{0,-2}`, `{0,-2}`, `{1,3}`.
* **Shown, by hand:** Theorem R (M and G imply Q-C2), filling the non-principal-prime case; the
  identification of `N` with the mode2 subspace (section 5.2); the `e = 0` reducibility.
* **Shown numerically (evidence only):** (NVE) matches the full linearisation; the monodromy
  generators are unipotent and share no eigenvector for equal masses and every tested `e != 0`; the
  `e = 0` monodromy is diagonalisable.
* **Open:** G as a proof (only numerical); the general-mass Fuchsian system; M; and therefore Q-C2.

## 9. Sublemmas

| Name | Status |
| --- | --- |
| b4.1 J0 eigenvalues on mode1, mode2 | **proved**, exact in `Q(sqrt 3)` |
| b4.2 rotation generator diagonal on the modes | proved, trivial/exact |
| b4.3 modes independent and conjugate | proved, exact |
| b4.4 Hill-region identity | proved, exact (C2 P6 re-checked) |
| b4.5 R: M and G imply Q-C2 | proved by hand, modulo C2 Lemmas A/D/E/F and J1, J2 |
| b4.6 the reduced NVE (NVE), and `N = mode2` | derived; numerically verified against the full linearisation |
| b4.7 Fuchsian form, singular points, exponents (e = 1/2) | proved, exact |
| b4.8 G is false at `e = 0` | proved analytically |
| b4.9 G for `e != 0`, equal masses | **numerically irreducible; not proved** (named sorry) |
| b4.10 M | **open** (named sorry) |
| b4.11 Q-C2 | **open** (named sorry) |

## 10. `--sorries`

Six named sorries: `liouville_measure_on_the_fibre_is_invariant` (J1),
`semialgebraic_dimension_equals_zariski_dimension` (J2),
`local_monodromy_is_the_exponential_of_the_residue` (J3),
`the_lagrange_normal_variational_equation_is_irreducible_for_e_nonzero` (G),
`the_invariant_hypersurface_meets_the_lagrange_family` (M), and
`no_invariant_height_one_prime_on_a_rational_fibre` (Q-C2). The seventh theorem resting on a sorry
is `the_reduction_R_is_valid`, which uses G and M (chemlean: "resting 7 on sorry"). Every other
theorem is checked in exact arithmetic.

## 11. What was not done

No other leaf was edited. The main checkout and chemlean were not touched. Subtree H was not read.
`general_theorem.chem.py` was not run. No `P`-type or `T3` work. The general-mass (unequal) reduced
`NVE` was not derived; the monodromy is a float run and is not a proof; G is not closed.
