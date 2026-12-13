# c5-s2tail-C5-a: a rational start in the floored set, off the classical families

Serves core problem c5-s2tail, strategy C. Program:
`c5-s2tail-C5-a-rational-start-in-the-floored-set-off-the-families.chem.py`.
`uv run chemlean FILE` says "not finished (25 theorems; resting 11 on sorry, 5 on assumptions)".
`--sorries` lists 10 named `sorry`s (section 9). The 5 "assumptions" are the `given(...)` lines
that let the program divide (for example `K - E0 > 0`, true since `K >= 0 > E0`).

## Status: reduced, more sharply than in round 1. The question is not decided.

New in this round:

1. **S2' is shown, up to one textbook theorem.** Rational points are dense in the planar level
   `M = {E = E0, L = L0}` (section 3). Round 1 had this as an open `sorry`, and `r2-g9` D.4
   did not claim it for the plane. The one step not shown here is Meyer's theorem (an
   indefinite rational form in five variables has a rational zero). So the dichotomy of round 1
   now holds without the S2' hypothesis: **if `R(d, S1)` has interior in `M`, the answer is
   "contains"**.
2. **An explicit hierarchical regime and an explicit rational start `x0`** off the families, on
   its level, with the floor and size bound at time 0 (section 4, exact). So "contains" in this
   regime follows from **one Pi-1 statement**: the orbit of `x0` keeps gap `>= 1/2` and diameter
   `<= 30` for all `t >= 0`. A float run to `t = 10^5` stays inside. That is a guess.
3. **A sharper sufficient target for "contains"** (section 6): Lyapunov stability, in its level,
   of one relative equilibrium. For Lagrange's equilateral one, rational masses give a rational
   level that contains it (exact). This is a classical open problem. Herman's conjecture (quoted)
   predicts it is false.
4. **Both directions are now tied to Herman-type statements, and the residue is pure
   arithmetic** (section 7): if `R` has empty interior (what Herman's conjecture predicts), the
   question is whether a specific closed nowhere dense set meets `Q^n`. The Cantor lemma shows no
   soft property decides that. I found no exact mechanism.

## Joins made by reading, and sources

| Item | Status |
| --- | --- |
| `s2-tail-sufficient-invariant.md`, Propositions 6, 7, section 5 | **read** (round 1). Setting, `R(d, S1)`, the named KAM `sorry`s. |
| `c5-s2tail-C3-...md` sections 1 to 3 | **read** (round 1). Families and dimensions. |
| `r2-g9-t3-rational-points-on-thin-sets.md`, part D | **read** (round 1). D.1: rational energy forces rational distances. D.4: density not claimed in the plane. Section 3 below supplies it. |
| Meyer's theorem / Hasse-Minkowski (Serre, *A Course in Arithmetic*, ch. IV) | **textbook, from memory, not re-read.** One named `sorry`. S2' rests on it. |
| Xiang Yu, "On the stability of Lagrange relative equilibrium in the planar three-body problem", arXiv 1911.12269 | **abstract and search excerpts read; the paper not read.** Says: KAM stability in measure for `beta < 1/27` except six resonant values; Lyapunov (orbital) stability solved only in the restricted problem. Used only to call the target of section 6 open. Nothing proved rests on it. |
| Schmah-Stoica 2006 (J. Phys. A 39) | **excerpt read.** Gascheau's condition `beta < 1/27`; energy-momentum method fails (index 2). Background only. |
| Herman, ICM 1998 | **quoted, not read.** "Non-wandering set nowhere dense" conjecture. Used to say statements are open. |
| Arnold 1963, Fejoz 2004/2013 | **quoted, not read** (round 1). Positive measure of tori. Nothing rests on it. |
| Euler, Lagrange (central configurations) | **textbook, not read.** J2. |
| Pila-Wilkie 2006 | **from memory, not read.** Remark only. |

Hand joins, no program checks them:

* **J1.** Uniqueness of solutions: each family is invariant in both time directions.
* **J2.** The only non-collinear central configuration of three bodies is equilateral; finitely
  many shapes.
* **J5.** Subadditivity of Lebesgue measure.
* **J6.** Projection from a rational point of a real ellipsoid gives rational points dense in it
  (section 3, step 4). The algebra is checked; the topology is by hand.
* **J7.** Rational half-angle tangents and Pythagorean rotations are dense; the implicit
  function theorem (section 3, steps 1 and 2).
* **J8.** A Lyapunov stable compact invariant set inside the open floored region gives `R`
  interior (section 6).

Float runs (guesses, not proofs): section 4 only. Script in the scratchpad, not in the repo.

## 1. Setting

Planar, `G = 1`, rational masses, rational `E0 < 0` and `L0`, centre of mass at 0, momentum 0.
`M = {E = E0, L = L0}` is a 6-manifold. `R = R(d, S1)` is the set of points of `M` whose forward
orbit keeps every gap `>= d` and the diameter `<= S1`. `R` is compact and forward invariant
(`s2-tail-sufficient-invariant`, Proposition 6). `Fam` is the union of the classical families
(collinear, isosceles mirror data with two equal masses, homographic including relative
equilibria). `M(Q)`: points of `M` with rational positions and velocities.

**C5-a.** Is `R(Q) \ Fam` non-empty?

`general_theorem.chem.py` does not fix numbers for `d` and `S1` (I grepped it). Section 4 picks
`d = 1/2`, `S1 = 30`. Everything else holds for any `d`, `S1`.

## 2. The families (round 1, kept)

* **Lemma 1 (program).** Collinear data and mirror data have `L = 0`. So for `L0 != 0` only the
  homographic family meets `M`.
* **Lemma 2 (J1).** Entering a family after a finite time is being in it. So "enters, after a
  finite certified time, a classical family" in strategy C4 should read "is in a family".
* **Lemma 3 (J2).** For `L0 != 0`, `Fam ∩ M` has dimension at most 2 in the 6-manifold `M`. It
  is closed with empty interior.

## 3. S2': rational points are dense in the planar level

**Theorem A.** For rational masses, rational `E0 < 0` and rational `L0`, `M(Q)` is dense in `M`.
The proof uses Meyer's theorem, which is a named `sorry`.

*Notation.* For a centred configuration `q` let `V` be the 4-dimensional space of velocities with
zero momentum, `K(v) = (1/2) sum m_i |v_i|^2` (positive definite on `V`), and
`ell_q(v) = sum m_i q_i x v_i` (linear in `v`). Put
`G_q(v) = L0 (K(v) - E0) - U(q) ell_q(v)`.
If `(q, v)` is in `M`, then `U(q) = K(v) - E0` and `ell_q(v) = L0`, so `G_q(v) = 0`.

**Step 0 (reduce to good points).** Call `(q*, v*)` in `M` *good* if `q*` is not collinear and the
gradient of `G_{q*}` on `V` at `v*` is not 0. The bad points have empty interior in `M`:
collinear configurations are a proper analytic subset; and for each `q`, `G_q` is a quadratic
with positive definite part, so its gradient vanishes at exactly one `v`. That is at most a
4-dimensional set in the 6-manifold. So it is enough to approximate good points.

**Step 1 (rational-distance shapes are dense; J7, identities in the program).** Take
`u = tan(A/2)`, `w = tan(B/2)` rational. Then `sin A, cos A, sin B, cos B, sin C` are rational,
and the triangle `P1 = (0, 0)`, `P2 = (sin C, 0)`, `P3 = (sin B cos A, sin B sin A)` has sides
`sin C`, `sin B`, `sin A`: rational coordinates and rational sides (program:
`a_triangle_from_rational_half_angle_tangents_has_rational_sides`). Rational `u`, `w` are dense,
so these shapes are dense. Scale by a rational factor; rotate by a Pythagorean rotation
(rational entries, dense in `SO(2)`; program checks it is a rotation); reflect `(x, y) -> (x, -y)`
if needed; subtract the centre of mass, which is rational. So the centred configurations with
rational coordinates and rational distances are dense among non-collinear ones.
(Conversely each rational triangle with rational sides arises: `cos A` is rational by the cosine
rule and `sin A = 2 area / (b c)` is rational, so `tan(A/2) = sin A / (1 + cos A)` is rational.)

**Step 2 (a real zero near `v*`; J7).** Let `(q*, v*)` be good and take a rational-distance
`q_hat` near `q*`. `G_q` depends continuously on `q`, and `G_{q*}(v*) = 0` with non-zero gradient.
By the implicit function theorem `G_{q_hat}` has a zero `v_r` near `v*`, with non-zero gradient.
Write `G_{q_hat}(v) = L0 K(v - c) - Delta` (complete the square; `L0 > 0` here; for `L0 < 0`
multiply by `-1`; `L0 = 0` below). A real zero with non-zero gradient forces `Delta > 0`. Then
the homogeneous form in five rational variables
`F(v, z) = L0 K(v) - U(q_hat) ell(v) z - L0 E0 z^2`
is non-degenerate of signature `(4, 1)`. Its real zero set, at `z = 1`, is the ellipsoid
`E_hat = {G_{q_hat} = 0}`, and it has no real zero with `z = 0` (that needs `K(v) = 0`, so `v = 0`).

**Step 3 (one rational point; Meyer, `sorry`).** `F` is an indefinite non-degenerate rational form
in five variables, so it has a non-zero rational zero `(v0, z0)`. By the last remark `z0 != 0`, so
`p0 = v0 / z0` is a rational point of `E_hat`.

**Step 4 (rational points are dense on `E_hat`; J6, identity in the program).** For a rational
`y` in `V`, the line `p0 + s (y - p0)` meets `E_hat` at `s = 0` and at
`s1 = -2 B(p0, y - p0) / K(y - p0)`, with `B` the polarised form plus the linear part. This is
rational, and the denominator is positive for `y != p0` because `K` is positive definite
(program: `the_second_point_of_a_rational_line_on_a_quadric_is_rational`). The second point
depends continuously on `y`. At `y = v_r` it is `v_r` itself (`s1 = 1`). So rational `y` near
`v_r` give rational points of `E_hat` near `v_r`.

**Step 5 (land exactly on the level; program).** For a rational `v` on `E_hat`, put
`lambda = U(q_hat) / (K(v) - E0)`, rational and positive, and `q = lambda q_hat`. Then
`E(q, v) = K(v) - U(q_hat)/lambda = E0` and `L(q, v) = lambda ell(v) = L0` exactly (program:
`a_zero_of_the_five_variable_form_rescales_onto_the_level`). Distances of `q` are rational. As
`q_hat -> q*` and `v -> v*`, `lambda -> U(q*) / (K(v*) - E0) = 1`, so `(q, v) -> (q*, v*)`.

**Case `L0 = 0`.** Then `G_q = 0` means `ell_q(v) = 0`, a rational hyperplane of `V` (`ell_q` is
not the zero functional for non-collinear `q`: the rigid rotation `v_i = J q_i` gives
`sum m_i |q_i|^2 > 0`). Rational points are dense in it, and step 5 applies with any `lambda`. []

**An instance checked exactly.** In the regime of section 4 (same masses, `E0`, `L0`), take the
shape with sides `1, 84/13, 85/13`, not similar to that of `x0`. The program computes the form
`F` and checks: the kinetic block is positive definite (leading minors), the Schur complement is
negative (about `-0.533`). So `F` is non-degenerate and indefinite, and Meyer gives rational
points of `M` with this second shape. I did not find such a point explicitly: the coefficients
have 26-digit heights and a naive search for a square discriminant found nothing.

So the dichotomy of round 1 loses its hypothesis:

**Theorem 4 (now unconditional up to Meyer, J1, J2).** (a) `int_M R != empty` implies
`R(Q) \ Fam != empty`. (b) `R(Q) \ Fam = empty` implies `int_M R = empty`. *Proof.* `int R \ Fam`
is open and non-empty (Lemma 3), and Theorem A gives a rational point in it. []

## 4. An explicit hierarchical regime and an explicit rational start

Masses `m = (1, 1/2, 1/10)`. Before centring: `P1 = (0, 0)`, `P2 = (0, 1)`, `P3 = (220/21, 0)`.
The Pythagorean triple `21, 220, 221` gives distances `1`, `220/21`, `221/21`. Inner relative
velocity `(-11/9, 0)` (near circular: `11/9` against `sqrt(3/2) ~ 1.2247`). Outer velocity
relative to the inner centre of mass `(1/80, 39/100)` (near circular, slightly eccentric).
After centring, exactly:

* `q = ((-55/84, -5/16), (-55/84, 11/16), (275/28, -5/16))`,
* `v = ((14053/34560, -39/1600), (-28187/34560, -39/1600), (3/256, 117/320))`,
* `E0 = -1561808861761/6049105920000 ~ -0.2582`, `L0 = 382637/483840 ~ 0.7908`.

The program checks: centre of mass 0, momentum 0, the three distances, `E0 = K - U`, `L0`
(`the_explicit_start_lies_on_its_rational_level`). Off the families: `L0 != 0`, the triangle has
non-zero area and three different sides, so it is not a central configuration (J2), hence not
homographic (`the_explicit_start_is_off_the_classical_families`). With `d = 1/2`, `S1 = 30`: gap
`1 >= d`, diameter `221/21 <= S1`, outer over inner distance `220/21 > 10` (hierarchical).

**Corollary B.** In this regime, "contains" follows from the single statement
**P(x0): for all `t >= 0`, every gap `>= 1/2` and the diameter `<= 30`.** (Named `sorry`
`the_explicit_start_keeps_the_floor_for_all_time`.)

P(x0) is Pi-1: if false, a validated integration finds the violation in finite time (before it,
gaps are `>= d > 0`, the flow is analytic, and interval enclosures converge). If true, no finite
computation shows it, and by C4 (as stated by the task; not re-proved) no class-K certificate does.

**Float run (a guess).** DOP853, `rtol = atol = 1e-12`, `max_step = 0.05`, numpy/scipy.
To `t = 2 x 10^4`: least gap `0.9919`, largest distance `11.147`, energy drift `6e-13`.
To `t = 10^5`: least gap `0.9919`, largest distance `11.153`, energy drift `3e-12`.
The inner period is about 5, the outer about 170. This says the orbit looks like a quiet
circumbinary orbit. It does not show P(x0); it cannot exclude a slow drift (Arnold diffusion in
three degrees of freedom).

## 5. Why measure and topology cannot close the empty-interior case (round 1, kept)

**Theorem 5 (program, J5).** In a closed cube `B`, remove an open cube of volume
`vol(B) 2^-(k+1)` round the `k`-th rational point. The rest `K` is closed, has measure
`>= vol(B)/2`, has no interior and no rational point.

So "closed, invariant, nowhere dense, positive measure" never gives a rational point. A finite
check of an open condition near `x0` cannot prove `x0` is on a nowhere dense set (Theorem R of the
earlier leaf, seen from the rational side).

## 6. A sharper target for "contains": a Lyapunov stable relative equilibrium

**Lemma C (J8).** Let `Lambda` be a compact invariant subset of `M` inside the open set
`O = {gmin > d, diam < S1}`, and Lyapunov stable in `M` for forward time. Then `int_M R != empty`.

*Proof.* `Lambda` is compact and `O` open, so some `eps`-neighbourhood of `Lambda` in `M` lies in
`O`. Stability gives `delta > 0` such that each start within `delta` of `Lambda` stays within
`eps` for all `t >= 0`, hence in `O`, hence in `R`. So the `delta`-neighbourhood lies in `R`. []

With Theorem 4(a): **a Lyapunov stable relative equilibrium (as a set, the circle of its
rotations) in a rational level gives "contains"**, as long as its gaps exceed `d` and its size is
below `S1`.

**The level can be rational (program).** For the Lagrange equilateral relative equilibrium with
side `a = M s^2`, `s` rational: `omega = 1 / (M s^3)`, `L = sigma s`,
`E = -sigma / (2 M s^2)`, all rational (`sigma = m1 m2 + m1 m3 + m2 m3`, `M = m1 + m2 + m3`).
For masses `(1, 1/100, 1/1000)`, `beta = sigma / M^2 < 1/27` (Gascheau-Routh linear stability)
and `beta` is none of the six resonant values listed by Xiang Yu (quoted). Checked exactly.

**Target T1'.** *For some rational Routh-stable masses, the circle of Lagrange relative equilibria
is Lyapunov stable in its level.* (Named `sorry`.) Status, from the excerpts of Xiang Yu (not
read in full): KAM stability in measure is shown for these masses; Lyapunov (orbital) stability is
solved only for the restricted problem, which has two degrees of freedom. The reduced full planar
problem has three, where KAM tori do not separate and Arnold diffusion may occur. Note also that
T1' would give an open set of bounded orbits, hence (Poincare recurrence) an open set of
non-wandering points in the level. Herman's conjecture (quoted) says the opposite on energy
surfaces. So T1' is open and expected false. It is a precise, strictly smaller sufficient
condition, not a likely route.

The relative equilibrium itself is in `Fam`; the rational points come from its neighbourhood,
which is off `Fam` except for a set of dimension 2.

## 7. Where the question now stands

Write `Int` for `int_M R != empty`.

* `Int` implies "contains" (Theorem 4, up to Meyer). `Int` would answer Herman's question for
  this slice the unexpected way. Sufficient for `Int`: T1', or any Lyapunov stable compact
  invariant set in `O`.
* "Misses" implies `not Int` (Theorem 4(b)): the slice form of Herman's conjecture. Open. So
  "misses" cannot be proved today.
* If `not Int` (the expected case), the question is whether a specific closed nowhere dense set,
  of positive measure if KAM applies (quoted), meets `Q^n`. Theorem 5 shows no soft property
  decides it. Every exact mechanism I checked puts `x0` near, not on, the set: symmetric (reversible)
  tori, symmetric periodic orbits (one transcendental equation in the rational symmetric
  section), KAM tori (frequency at a rational point not controlled), stable manifolds of the Euler
  relative equilibrium. On the last: Euler's quintic is linear in the masses, so for rational
  distance ratio `rho` one can choose rational masses, and `E L^2 = -U_tilde^2/2` is rational
  (`U_tilde = sqrt(I) U`); so rational levels with an Euler relative equilibrium exist. But its
  stable set in `M` is a 2-dimensional analytic surface in the 6-manifold, and nothing puts a
  rational point on it. Pila-Wilkie (from memory) bounds rational points of height `<= H` on a
  transcendental analytic set by `H^eps` and never excludes them.
* For the explicit start of section 4: "contains" follows from P(x0). "Misses" in this regime
  implies not P(x0), that is, a finite time at which `x0` loses its floor or leaves the ball.

Logical form (by hand). `R(Q) \ Fam` has a semi-decidable complement in `M(Q)` (a violation is
found in finite time; `Fam` is decidable for rational points: central configuration test plus
velocity test). So "contains" is a Sigma-2 statement (there is `x` with a Pi-1 property) and
"misses" is Pi-2 (each `x` fails in finite time). "Misses" would make a search for the failure of
each rational start end, with no computable bound claimed.

**For strategy C.** Under C4, class K settles only rational starts in `Fam`. Whether that is a
real obstruction (some rational start in `R \ Fam` exists) is equivalent, in the expected
empty-interior case, to the arithmetic question above, and in the regime of section 4 it is
implied by the single Pi-1 statement P(x0).

## 8. Corrected statements and targets

* **C5-a (corrected).** Rational masses, rational `E0 < 0`, `L0 != 0`, rational `d`, `S1`: is there
  `x0` in `M(Q) ∩ R(d, S1)` that is not homographic? ("Enters after a finite time" dropped.)
* **T0 (done up to Meyer).** S2': `M(Q)` is dense in `M`.
* **T1.** `int_M R(d, S1) != empty`. Implies "contains". **T1'** (Lagrange relative equilibrium
  Lyapunov stable in its level) implies T1.
* **T2.** P(x0) for the explicit `x0` of section 4. Implies "contains" in that regime.
* **T3.** Slice-Herman (`int R = empty`) plus an arithmetic reason that no rational point lies in
  `R \ Fam`. Needed for "misses".

## 9. Sub-lemmas (program names)

Checked by the program (exact):

1. `mirror_data_with_two_equal_masses_has_zero_spin`, `collinear_data_has_zero_spin`.
2. `the_level_is_bigger_than_a_homographic_family`.
3. `a_triangle_from_rational_half_angle_tangents_has_rational_sides`.
4. `a_pythagorean_rotation_keeps_lengths_and_rational_points`.
5. `a_zero_of_the_five_variable_form_rescales_onto_the_level` (with `Uh > 0`, `K - E0 > 0`).
6. `the_second_point_of_a_rational_line_on_a_quadric_is_rational`.
7. `a_second_shape_in_the_same_level_gives_an_indefinite_nondegenerate_form`.
8. `the_explicit_start_lies_on_its_rational_level`.
9. `the_explicit_start_has_the_floor_and_the_size_bound_at_time_zero`.
10. `the_cover_sizes_leave_half_of_the_measure`.
11. `interior_plus_density_gives_a_rational_point_and_nothing_else_follows`.
12. `the_lagrange_level_is_rational_for_rational_masses`.
13. `a_rational_routh_stable_mass_choice_off_the_resonances`.

Named `sorry`s (what `--sorries` lists):

1. `meyer_indefinite_forms_in_five_variables_have_a_rational_zero` (textbook, from memory).
2. In `rational_points_of_the_planar_level_are_dense`: J6, J7 (hand, section 3).
3. In `the_explicit_start_is_off_the_classical_families`: J2 (textbook).
4. `the_explicit_start_keeps_the_floor_for_all_time` (open, Pi-1; T2).
5. In `a_closed_nowhere_dense_set_...`: J5 (textbook).
6. `the_families_are_invariant_both_ways` (J1, hand).
7. `a_lyapunov_stable_invariant_set_in_the_open_floored_region_gives_interior` (J8, hand).
8. `the_lagrange_relative_equilibrium_is_lyapunov_stable_in_its_level` (open; T1').
9. `the_floored_set_of_the_slice_has_empty_interior` (open; slice-Herman).
10. `a_rational_point_on_a_kam_torus` (open; no mechanism).

Round 1 had `a_posteriori_kam_for_three_degrees_of_freedom` here too. It is not needed for this
leaf's reduction and stays a `sorry` of `s2-tail-sufficient-invariant`.

## 10. Not done

* No `--sorries` run on `general_theorem.chem.py`, no full tests, no ruff (as instructed).
* No explicit rational point of the second shape (section 3): Meyer gives one, a naive search did
  not.
* No validated (interval) integration of `x0`; only the float run.
* Xiang Yu's paper and Herman's ICM text were not read in full.
