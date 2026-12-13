# b4-s1-excursions-isosceles-flow: the equal-pair flow, in symbols

Node **S1** of [`LEAF_B.md`](../../../LEAF_B.md) (group `s1-excursions`, residual
`s1-excursions-r30`). Kind: exact algebra plus two textbook joins.
Status: **proved-conditional** — every algebraic step is shown for all data by
`show` over unknowns (not at sample points), and the two remaining steps are
named textbook/hand `sorry`s (Picard-Lindelof uniqueness, continuation/lift).
It does not close S1 and it is not a second-agent-checked closure.

Program: `b4-s1-excursions-isosceles-flow.chem.py`. `uv run chemlean` reports
28 theorems, resting 2 on `sorry`, 21 on the stated `given` hypotheses.

## What this lemma is for

Three foundations carry every all-time statement about the isosceles family in
the tree: (1) the flow is unique away from collision; (2) the fixed set of
`Sigma = (rotation by pi about the axis) composed with (swap bodies 1,2)` is
invariant; (3) the motion reduces to two degrees of freedom in physical time,
with an exact gap floor once the energy sign is used. This file proves those in
symbols. It supersedes the sample-point checks of
[`c1-b1`](c1-b1-isosceles-subspace-invariant-and-rational.md) (its sorry
`the_machine_checks_instances_not_the_identities`) and keeps the `h <= 0`
condition that [`c1-b2`](c1-b2-isosceles-exact-gap-floor-from-integrals.md)
sections 1-5 use.

## Sources and joins by reading

| Source | Status |
| --- | --- |
| [`LEAF_B.md`](../../../LEAF_B.md), [`B-NONH-AUDIT.md`](B-NONH-AUDIT.md) sec 3 (`r29-r30`) | read. Give the node, the group and the residual. |
| [`c1-b1`](c1-b1-isosceles-subspace-invariant-and-rational.md) | read (all sections). The class, the gaps, the reduced equations, the Hill floor. Its program checks instances; this one checks identities. |
| [`c1-b2`](c1-b2-isosceles-exact-gap-floor-from-integrals.md) sec 1-5 | read. Same Hill step and two-sign test; the sign condition on `h` is kept explicit here. |
| Newton's law, Picard-Lindelof, the Routhian reduction | textbook, used without proof (named `sorry`s J3, J4 below). No paper was opened. |

Joins that no program checks (they are the honest residue):

* **J1.** Each vector identity is checked one component at a time in the frame
  `(e_rho, e_theta, e_z)`; reading a per-component identity as a vector identity
  is a join. The frame is orthonormal by section 1.
* **J2.** `d13 = d12 + d23` for the relative vectors is Newton's geometry
  (`x3 - x1 = (x2 - x1) + (x3 - x2)`), not algebra.
* **J3.** Uniqueness of `x'' = a(x)` off collisions, and continuation of a
  solution that stays in a compact subset of the collision-free domain
  (Picard-Lindelof; the field is real-analytic there). Named `sorry`.
* **J4.** The lift of a reduced `(rho, z, theta)` solution to the full
  three-body solution, and that the true motion is the one the reduction
  describes. Hand proof; named `sorry`.
* **J5.** Routhian reduction: replacing `rho^2 th'^2` by `ell^2/rho^2` with
  `ell = rho^2 th'` a constant of the reduced motion (proved here, item 4c).

## 1. The symmetry R and the polar frame

`R = diag(-1, -1, 1)` is the rotation by `pi` about the `z` axis. Write the
polar frame at angle `th` as `e_rho = (c, st, 0)`, `e_theta = (-st, c, 0)`,
`e_z = (0, 0, 1)`, with `c = cos th`, `st = sin th`.

* **1a.** `R` is an isometry: `|R v|^2 = vx^2 + vy^2 + vz^2 = |v|^2`, a polynomial
  identity (`the_rotation_by_pi_about_the_axis_is_an_isometry`).
* **1b.** `c^2 + st^2 = 1` gives `e_rho . e_rho = e_theta . e_theta = 1` and
  `e_rho . e_theta = e_rho . e_z = e_theta . e_z = 0`
  (`the_polar_frame_is_orthonormal`).
* **1c.** `R e_rho = -e_rho`, `R e_z = e_z`, and `R` keeps the lengths
  `|R e_rho| = |R e_theta| = 1`
  (`the_rotation_flips_the_pair_plane_and_fixes_the_axis`).

## 2. Equivariance of the force (needs m1 = m2)

Let `Sigma(x1, x2, x3) = (R x2, R x1, R x3)`. Write the relative vectors
`d12 = x2 - x1`, `d23 = x3 - x2`, `d13 = d12 + d23 = x3 - x1` (J2), with norms
`n12, n23, n13` (J1 supplies `|R d| = |d|`, so `R` does not change them).

**Proposition 2.1.** If `m1 = m2 = m`, then `a(Sigma x) = Sigma a(x)` on every
collision-free `x`.

Proof. The Newton force on body 1 is `a_1 = G m d12/n12^3 + G m3 d13/n13^3`
(uses `m2 = m`). On `Sigma x`, the relative vectors are `Sigma x_2 - Sigma x_1
= R(x1 - x2) = -R d12` and `Sigma x_3 - Sigma x_1 = R(x3 - x2) = R d23`, so
`a_1(Sigma x) = G m (-R d12)/n12^3 + G m3 (R d23)/n23^3 = R(-G m d12/n12^3
+ G m3 d23/n23^3) = R a_2(x)`: the first slot. The same computation with the
slots swapped (uses `m1 = m` again) gives `a_2(Sigma x) = R a_1(x)`. The third
slot uses the equal pair mass twice, `a_3 = -G m d13/n13^3 - G m d23/n23^3`, and
`a_3(Sigma x) = -G m (R d23)/n23^3 - G m (R d13)/n13^3 = R a_3(x)`. QED.

Checked in symbols (`the_force_is_equivariant_under_sigma_*_slot`, one theorem
per slot). The hypothesis `m1 = m2` is needed: at the exact point
`(0,0,0), (3,4,0), (3,4,12)` (gaps `5, 13, 12`) the identity holds for
`m1 = m2` and **fails** for `m1 = 2, m2 = 3`
(`equal_pair_masses_keep_the_equivariance_at_a_generic_point`,
`unequal_pair_masses_break_the_equivariance`).

**Corollary 2.2 (invariance).** Let `x(t)` be the maximal solution with
`x(0)`, `x'(0)` fixed by `Sigma`. Then `x(t)` is fixed by `Sigma` for all `t`
in its interval of existence. Proof. `y = Sigma x` satisfies
`y'' = Sigma x'' = Sigma a(x) = a(Sigma x) = a(y)` by 2.1, with `y(0) = x(0)`
and `y'(0) = x'(0)`. The field is real-analytic off collisions, so the solution
is unique (J3). Hence `y = x`, and `x3 = R x3` means `x3` is on the axis. QED.

## 3. The isosceles geometry and its gaps

Take `x1 = (rho c, rho st, z)`, `x2 = R x1 = (-rho c, -rho st, z)`, and
`x3 = (0, 0, w)` on the axis with the centre of mass at rest: `m z + m z + m3 w = 0`,
so `w = -2 (m/m3) z = -2 alpha z`, `alpha = m/m3`. Put `kappa = 1 + 2 alpha`, so
`w - z = -kappa z`.

**Proposition 3.1.** `x2 - x1 = -2 rho e_rho`, so `d12 = 2 rho`; and
`x3 - x1 = -rho e_rho - kappa z e_z`, so `d13 = d23 = s` with
`s^2 = rho^2 + kappa^2 z^2`. Checked in symbols (`the_two_gaps_are_two_rho_and_s`).

Two gaps are always equal, so a unique nearest pair is `{1,2}` iff
`4 rho^2 < s^2` iff `3 rho^2 < kappa^2 z^2` (c1-b1 sec 7; not re-derived here).

## 4. The reduction to two degrees of freedom, in physical time

**Proposition 4.1 (the reduction).** In the configuration of section 3 the
Newton acceleration of body 1 has, in the orthonormal frame `(e_rho, e_theta, e_z)`,
the components

    a1 = ( f_rho, f_theta, f_z ) = ( -G m/(4 rho^2) - G m3 rho/s^3 , 0 , -G m3 kappa z/s^3 ).

Proof. `a_1 = G m (-2 rho e_rho)/(2 rho)^3 + G m3 (-rho e_rho - kappa z e_z)/s^3`;
dot with the frame vectors (section 1). Checked in symbols
(`the_true_acceleration_has_the_reduced_components`).

Writing the acceleration in cylindrical coordinates,
`a1 = (rho'' - rho th'^2) e_rho + (2 rho' th' + rho th'') e_theta + z'' e_z`,
Proposition 4.1 gives the two reduced second-order equations in physical time:

    (R)   rho'' = rho th'^2 - G m/(4 rho^2) - G m3 rho/s^3 = ell^2/rho^3 - G m/(4 rho^2) - G m3 rho/s^3,
    (Z)   z''   = -G m3 kappa z/s^3,
    (T)   2 rho' th' + rho th'' = 0,  i.e. ell := rho^2 th' is a constant.

Checked in symbols (`the_cylindrical_acceleration_matches_the_reduced_equations`).

**Proposition 4.2 (spin).** By (T), `d/dt (rho^2 th') = 0`
(`the_pair_spin_is_kept`). So the pair spin equals `ell`, exactly, with no tide
estimate: the third body's torque about the axis is zero by the symmetry.

**Proposition 4.3 (energy).** With `s' = (rho rho' + kappa^2 z z')/s`,
`E := m (rho'^2 + rho^2 th'^2) + m kappa z'^2 - G m^2/(2 rho) - 2 G m m3/s`
has `dE/dt = 0` on (R), (Z), (T) (`the_energy_is_kept`). This is the physical
total energy: the terms `m rho'^2`, `m rho^2 th'^2`, `m kappa z'^2` are the
kinetic energy of the three bodies, and the last two terms are the potential.

**Proposition 4.4 (Hamiltonian).** Put `p_rho = 2 m rho'`, `p_z = 2 m kappa z'`.
Then

    H = p_rho^2/(4m) + p_z^2/(4 m kappa) + m ell^2/rho^2 - G m^2/(2 rho) - 2 G m m3/s

equals `E`, and Hamilton's equation `-dH/d rho = 2 m rho''` reproduces (R)
(`the_reduced_system_is_hamiltonian_and_h_equals_the_energy`). So the reduced
motion is a genuine two-degree-of-freedom Hamiltonian system in physical time.

## 5. The canonical dictionary to form (1.1), with sqrt(kappa) algebraic

Form (1.1) of c1-b1 has a vertical mass one. Set `q = sqrt(kappa) z`,
`p_q = p_z/sqrt(kappa)`, and carry `sqk := sqrt(kappa)` as an exact algebraic
parameter with `sqk^2 = kappa` (the rational parameter is `kappa`, not `sqk`).

* **5a.** `p_z^2/(2 kappa) = p_q^2/2`: the vertical kinetic term has unit mass in
  `q` (`the_vertical_kinetic_term_becomes_p_q_squared_over_two`).
* **5b.** `kappa^2 z^2 = kappa q^2 = (1 + 2 alpha) q^2`, the third-body term of
  form (1.1) (`the_third_body_distance_uses_kappa_q_squared`).
* **5c.** The map `(z, p_z) -> (q, p_q)` has unit Jacobian, so it is canonical:
  `dp_q ^ dq = dp_z ^ dz` (`the_canonical_map_has_unit_jacobian`).

This is exactly why c1-b1's Correction 1 matters: `q` is irrational unless
`kappa` is a rational square, so the rational statement must be written in `z`
with the vertical mass `kappa`, and `sqk` is a named algebraic irrational.

## 6. The floor chain from E and the spin, with h <= 0 kept

Let `A = G m (m/2 + 2 m3)` and `B = m ell^2` (both positive for `ell != 0`).

**Proposition 6.1 (Hill quadratic).** At every time, `E >= m ell^2/rho^2 - A/rho`.
Proof. `T = m rho'^2 + m ell^2/rho^2 + m kappa z'^2 >= m ell^2/rho^2` since
`rho'^2, z'^2 >= 0` (`kinetic_energy_dominates_the_spin_term`). And `s >= rho`
gives `U = -G m^2/(2 rho) - 2 G m m3/s >= -A/rho`, because
`U + A/rho = 2 G m m3 (s - rho)/(rho s) >= 0`
(`potential_is_bounded_below_by_minus_A_over_rho`). Adding, `E = T + U >=
m ell^2/rho^2 - A/rho`. Clearing rho^2 > 0:
`q(rho) := E rho^2 + A rho - B >= 0` (`the_hill_quadratic_is_nonnegative`). QED.

**Proposition 6.2 (root).** With `D = sqrt(A^2 + 4 E B)` and
`r_- = 2B/(A + D)`, `q(r_-) = 0` (`the_root_formula_solves_the_hill_quadratic`).
`r_-` is the smaller positive root: `q(0) = -B < 0` and, for `E < 0`,
`2E < 0` makes `(-A + D)/(2E)` the larger root.

**Proposition 6.3 (the h <= 0 condition).** For `E <= 0`, `D = sqrt(A^2 + 4 E B)
<= A`, so `r_- = 2B/(A + D) >= B/A` (`h_nonpositive_gives_the_clean_floor`). The
condition is necessary: for `E > 0` the discriminant alone gives no floor `B/A`.
This is the sign condition on the energy that the floor chain must carry.

**Proposition 6.4 (the exact decision test).** Let `d > 0`. On the whole level
set `{E, ell}` one has `NOHIT(d)` for all time iff `r_- > 2d`, and

    r_- > 2d  iff  q(2d) < 0 and q'(2d) > 0,
    q(2d) = E(2d)^2 + A(2d) - B = -(B - 2d(A + 2 E d)),   q'(2d) = A + 4 E d.

Both are single signs of an element of the field of `E`; no root is formed.
Proof. `q(0) = -B < 0`. If `E >= 0`, `q` is increasing on `rho > 0`, so
`q(2d) < 0` iff `2d < r_-`, and `q'(2d) > 0` holds automatically. If `E < 0`,
`q` rises then falls; `r_- <=` the vertex, and `q(2d) < 0` with `q'(2d) > 0`
forces `2d` below the vertex and below `r_-`; conversely `2d < r_-` gives both.
Checked in symbols (`the_two_sign_test_decides_nohit`) and on a rational grid of
more than 100 exact cases (`the_two_sign_test_agrees_with_the_root_on_a_rational_grid`);
the grid is evidence, not proof.

**Proposition 6.5 (sharpness).** The state `z = 0, z' = 0, rho = r_-, rho' = 0`
has the same `(E, ell)`; there `T = B/r_-^2`, `U = -A/r_-`, `T + U = E` since
`q(r_-) = 0`, and the plane `z = 0` is invariant, the motion turning at
`rho = r_-`. So the infimum of the pair separation over the level set is exactly
`r_-`: `(E, ell)` cannot certify more
(`sharpness_the_turning_state_attains_the_floor`).

**An exact instance** (`an_exact_instance_of_the_floor_chain`): `G = 1`, pair
mass `m = 1`, third mass `M = 2` (`A = 9/2`), spin `ell = 1/2` (`B = 1/4`),
energy `E = -1`. Then `D^2 = A^2 + 4 E B = 77/4`, so `D = sqrt(77)/2` is not
rational; the decision is made by the exact square comparison
`(2B - 2d A)^2 > 4 d^2 D^2` with `2B - 2d A > 0`. Verdict: `NOHIT` holds for
`d = 1/50` and fails for `d = 1/10`. Every sign is exact; no root is taken.

## 7. Continuation and lift

**Proposition 7.1.** Assume the floor of Proposition 6.3 holds, `rho >= r_- > 0`,
for all time. Then the momenta are bounded (`T = E - U <= E + A/r_-`) and
`rho, z` grow at most linearly, so the reduced solution stays in a compact subset
of the collision-free domain and is defined for all time; lifting
`x1 = (rho c, rho st, z)`, `x2 = R x1`, `x3 = (0, 0, -2 alpha z)` gives a global
three-body solution. Hand proof (J4); named `sorry`
(`continuation_and_lift_of_a_reduced_solution`).

The uniqueness it uses is J3 (`picard_lindelof_uniqueness_off_collisions`), also
named. Both are standard; neither is proved by the program.

## 8. What is shown, and what is not

Shown in symbols, for all data:

1. `R` is an isometry; the polar frame is orthonormal (section 1).
2. `a(Sigma x) = Sigma a(x)` when `m1 = m2`, and it fails otherwise (section 2).
3. The gaps `d12 = 2 rho`, `d13 = d23 = s` (section 3).
4. The reduction (R), (Z), (T); conservation of the pair spin and of the energy;
   the Hamiltonian form with `H = E` (section 4).
5. The canonical dictionary with `sqk^2 = kappa` (section 5).
6. The floor chain: the Hill quadratic is nonnegative, its smaller root, the
   clean bound `r_- >= B/A` under `h <= 0`, the exact two-sign test, sharpness
   (section 6).

Named `sorry`s (textbook or hand):

* `picard_lindelof_uniqueness_off_collisions` (J3);
* `continuation_and_lift_of_a_reduced_solution` (J4).

Not shown: that the class has an open set of starts (it is measure zero); that a
return map on a section exists; the KAM/invariant-circle step; any statement for
`ell = 0` or unequal inner masses; and D. The joins J1-J5 are reading steps.

## 9. Checks

    uv run chemlean three_bodies/leaves/b4-s1-excursions-isosceles-flow.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-isosceles-flow.chem.py

The first runs 28 theorems (`not finished`, for the two `sorry`s). The second
lists `picard_lindelof_uniqueness_off_collisions` and
`continuation_and_lift_of_a_reduced_solution`. No float is used anywhere in the
program; the two exact counterexamples/instances use `fractions.Fraction`.
