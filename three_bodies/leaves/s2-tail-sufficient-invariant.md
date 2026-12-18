# s2-tail-sufficient-invariant: what a finite check of an invariant set can be

Serves node S2 of `LEAF_B.md` (the infinite compact tail), part (b2) of the omega-limit leaf.
Kind: new math. Program: `s2-tail-sufficient-invariant.totum.py`
(`uv run totum FILE`, then `--sorries`; 10 theorems, 7 rest on a named `sorry`).

**Status: reduced, and the statement as asked is ill-posed.** The task offers (i) or (ii) as the
two ways out. They are not alternatives, and (ii) does not say what the task wants it to say.
Section 1 gives the corrected statements. Section 3 proves, up to named joins, that no
robust finite certificate (a strict barrier) can certify any start. Sections 4 and 5 say what
is left: a start exactly on a lower-dimensional invariant set, which is an arithmetic
question, or an invariant hypersurface, which is Herman's open question.

## Joins made by reading, and sources

| Item | Status |
| --- | --- |
| `r2-g3-s2-tail-floor-invariant.md` (whole) | read. Proposition 1 (floor iff precompact), Proposition 5 (barrier), N1, and the open spin floor are taken from it. Its J2 is re-proved here in section 3. |
| `notes/9-kam-for-leaf-b-on-b2.md` (first 80 lines) | read in part. It states Theorem 2.5 of Figueras, Haro, Luque as a one-dimensional map result, quotes Herman (ICM 1998, section 7), and says the paper was read by the note's author, not by me. |
| `tree_what_is_left.totum.py` (the text near `a_reading_of_one_start_is_a_reading_of_those_near_it`, lines 40 to 75 and 705 to 722) | read. Used for the reading argument, which section 2 corrects. |
| `the_end_state.totum.py` (the text on J and `FAMILIES`, lines 60 to 110 and 265 to 300) | read. The 195 starts have no symmetry, so none is in `FAMILIES`. |
| `notes/9-kam-for-the-195.md` | **not read.** Only its existence was checked. Nothing rests on it. |
| Arnold 1963, Fejoz 2004 (KAM for the planetary problem) | **not read, not quoted beyond the name.** Only used in the remark that KAM gives tori for a positive-measure set (section 5). Nothing rests on it. |
| Herman, ICM 1998, section 7 | **quoted** by note 9. Not read. Used in section 4 as the name of an open question. |
| J1. Invariant volume on a regular level of (E, L) | **hand join.** Standard: the flow keeps Liouville volume, E and L, so it keeps the quotient volume on a regular level. Not written out. |
| J2. Central configurations of three bodies | **textbook, not read** (Euler, Lagrange, Moulton). Named `sorry`. |
| J3. Components of a sublevel set of an analytic function are path connected | **textbook, not read** (Lojasiewicz). Named `sorry`. |
| J4. Lift of a path of shapes in the Hill region to a path in the level | **hand join,** sketched in section 3, step 6. |
| J5. Mirror symmetry of the potential on the shape sphere | **hand join,** one line. |
| J6. The three-angle a posteriori KAM step is the one of [`b4-r-return-certificate-obstructions-w-torus-wall`](b4-r-return-certificate-obstructions-w-torus-wall.md) | **read** (2026-12-18): its `an_a_posteriori_kam_theorem_for_the_flow_with_three_angles` states the flow form with a Diophantine `(gamma, tau)` in dimension 3, non-degeneracy after Arnold's change of variables and checked constants, which is section 5's first bullet. `a_posteriori_kam_for_three_degrees_of_freedom` calls it; the sorry is that program's own. |
| J7. The rational point that Q-torus needs is the anchor of the same torus-wall leaf | **read** (2026-12-18): its `the_prescribed_rational_point_lies_on_a_true_invariant_torus` puts the given exact rational start on a true invariant torus, which is section 1's Q-torus point for one exact rational start and, by existence, the answer `a_rational_point_on_a_kam_torus` asks for. That theorem calls it; the sorry is that program's own. The anchor is stronger: a rational point on some torus would not close this. |

No float run is used. The program holds exact arithmetic on grids, plus polynomial
identities that are checked at the grid points and proved by expanding.

## 1. The statement, and what is wrong with it

Setting. G = 1, planar, rational masses, E < 0, a start x0 on the level
M = {E = E0, L = L0} with centre of mass at rest, no collision for t >= 0, diameter at most S1.
`gmin(t)` is the least gap. K(x0) is asked to be closed, forward invariant,
inside {R <= S1, gmin >= d'}, to contain the orbit of x0, and to be certified by a finite check.

Three things are wrong.

1. **Without the finite check the condition is empty.** Take K to be the closure of the forward
   orbit. It is closed and forward invariant, and it lies in {gmin >= d'} exactly when the
   floor holds (Proposition 1 of the earlier leaf: a floor and the diameter bound make the orbit
   closure compact inside the non-collision space; conversely a compact closure inside it has a
   positive minimum gap). So "there is K" is equivalent to the floor itself. All content is in
   the words "certified by a finite check", and the task does not say which checks count.
2. **(i) and (ii) are not exclusive and not exhaustive.** (ii) is about open
   neighbourhoods of x0. (i) is about one orbit. A start on a KAM torus can have
   leavers in every neighbourhood and still stay forever. So (ii) cannot show that an
   invariant-set route fails for a rational start. This is section 2.
3. **"K is a union of whole orbits"** is not forced by Liouville for every K. It is forced
   for a K that has interior (section 3). A torus has no interior and is a union of orbits for
   a different reason.

**Corrected statements.**

* **Q-robust (proved up to joins, section 3).** No set A cut out by finitely many smooth
  inequalities with a strict inward flow on its boundary exists in a regular level M, with
  E < 0, planar, other than a compact union of components of M, and there is none of these.
  So the barrier certificate of Proposition 5 of the earlier leaf **never applies**.
* **Q-torus (open, section 5).** For one exact rational start, produce a proved invariant
  torus through it, in a three-degree-of-freedom Hamiltonian, with the floor read from the torus.
  Two things are missing: an a posteriori KAM theorem with checked constants for the flow with
  three angles, and a rational point on the torus.
* **Q-wall (open, section 4).** An invariant compact hypersurface of M inside {gmin >= d'} (or a
  union of whole orbits with interior). This is Herman's question for the floored set.

## 2. Why (ii) says less than it seems to

The tree says (in `tree_what_is_left`): a method that reads finitely many digits of an exact
real x asks for x to a precision p and stops; it says the same of every y within p; so it cannot
say "stays" if leavers come as near to x as you like.

**This is about methods given an oracle for a real number. A rational start is a finite
object.** A procedure reads all of it and may use its arithmetic: it may check that x0 lies
exactly on a symmetric family, or on a torus given by an exact identity. The reading argument does
not stop that. It stops only methods whose verdict is an **open** condition, one that holds on a
whole box around x0. That is the content of section 3 and it is true without Herman. What (ii)
adds is: no open set of starts has the floor. That is the next statement.

**Proposition 6 (what (ii) is).** Fix E0 < 0, L0, S1, d. Let R = R(d, S1) be the set of
points of M whose forward orbit keeps gmin >= d and diameter <= S1. Then R is closed.
It is compact in M (gaps at least d and diameter at most S1 bound the potential, hence the
velocities) and forward invariant. The following are equivalent.

* (ii) for this d: every exact rational neighbourhood of every rational start meets a leaver, that
  is, has a point outside R.
* The interior of R in M is empty.

*Proof.* Rational points are dense in M's coordinates. A rational neighbourhood is a rational box.
If the interior of R is non-empty it contains a rational box, which meets no leaver; conversely a
box of a rational start inside R is an open set in R. []

**Proposition 7.** If the interior W of R is non-empty, then W lies in the non-wandering set
Omega of the flow on M.

*Proof.* R is compact, phi_1 maps R into R, is injective and keeps mu (J1), and mu(R) is finite.
By Poincare recurrence for such a map, almost every point of R returns as near to itself as one
likes. These points are non-wandering. Almost every point of the open set W is one of them, so they
are dense in W, and Omega is closed. So W lies in Omega. []

Hence **if Omega has empty interior in M, then (ii) holds for every d and S1.** That is
Herman's question (ICM 1998, section 7, quoted by note 9, not read; note 9 calls it wide open, and
says so for the full problem with n >= 3). In the other direction, (ii) for all d does not give
Herman: Omega also contains orbits with no floor.

**What is therefore true.** (ii) is a consequence of Herman's conjecture for M. It is not
proved here. Its negation (an open set of starts with a uniform floor) would answer
Herman's question in the negative for M. Either way it does not decide whether a rational
start has a certificate.

## 3. Theorem 2: no strict barrier (the part that is shown)

Let P be the phase space minus collisions, planar, and M the part of {E = E0, L = L0, centre of mass
at rest} in P. Assume (E0, L0) is a regular value (no relative equilibrium on M). M is a
smooth 6-manifold and the flow keeps a volume mu on it (J1).

**Barrier set.** A = {x in M : p_a(x) >= 0 for a = 1..m}, p_a smooth, A compact, and

 (B) at every x in A with some p_a(x) = 0, the derivative of that p_a along the flow is > 0.

This is exactly the barrier certificate of Proposition 5 of the earlier leaf. It is the only
kind of finite check that leaf found.

**Theorem 2.** E0 < 0, planar. No barrier set A exists with A non-empty.

*Proof.* In six steps.

1. **A is forward invariant** (Proposition 5 of the earlier leaf, hand proof there; the first-exit
   argument is the one in its section 5). So phi_t(A) lies in A for t >= 0.
2. **A is the closure of its interior.** Let x in A. For a with p_a(x) = 0, (B) gives
   p_a(phi_s x) > 0 for small s > 0. For the others p_a(x) > 0 and continuity keeps it positive.
   So phi_s(x) lies in {all p_a > 0}, which is open in M and inside A. And phi_s(x) goes to x as
   s goes to 0. So x is in the closure of the interior. The check in the program,
   `a_strict_inward_step_leaves_the_set_behind`, is the scalar toy of this step and nothing more.
3. **A is invariant both ways.** mu(A) is finite (A is compact). The map phi_t keeps mu, so
   mu(phi_t(A)) = mu(A). With phi_t(A) in A, A minus phi_t(A) is null. It is relatively open in A,
   since phi_t(A) is compact. If it were non-empty it would be a non-empty relatively open
   set of A; by step 2 such a set meets the interior of A in a non-empty open set of M, which has
   positive volume. So it is empty: phi_t(A) = A for t >= 0. (This is the Liouville step. It is the
   sorry `a_set_that_is_closed_..._invariant_both_ways`, which holds J1.)
4. **No p_a vanishes on A.** Suppose x in A has p_a(x) = 0. By (B), p_a(phi_{-s} x) < 0 for small
   s > 0, so phi_{-s}(x) is not in A. But phi_s(A) = A, so x = phi_s(y) with y in A, that is
   y = phi_{-s}(x) in A. Contradiction. Hence A = {all p_a > 0} is open in M.
5. **A is open and closed in M.** It is closed (compact). So A is a union of connected components
   of M, each compact in P.
6. **No component of M is compact in P, for E0 < 0.** Let x0 be a point of M and q0 its
   configuration. Write I for the moment of inertia, U for the force function (positive, tends to
   infinity at a collision). The kinetic energy at fixed configuration and fixed L is at least
   L0^2 / (2 I). So the configurations on M are those with
   F(q) = E0 + U(q) - L0^2 / (2 I(q)) >= 0 (the Hill region). Scale q to a shape s with I = 1 and
   a size lambda, U = U_s / lambda. With x = 1 / lambda, F = E0 + U_s x - L0^2 x^2 / 2, whose
   maximum over x is E0 + U_s^2 / (2 L0^2) (identity checked in the program, theorem
   `the_best_scale_on_a_ray_is_u_over_l_squared`). So the shape of q0 lies in
   {s : U_s >= c}, c = sqrt(-2 E0) |L0|. (For L0 = 0, F >= 0 reads U >= -E0 and the ray
   contains the arbitrarily small scales, so M reaches a triple collision at once and this step
   is finished.) Let C0 be the component of {U_s >= c} containing the shape of q0, in the shape
   sphere minus the three collision points. **C0 is not compact.** If it were, U_s has a maximum
   on C0 at a point p. If U_s(p) > c, p is inside C0 (a neighbourhood has U_s > c) and is a
   local maximum of U_s. If U_s(p) = c, U_s is constant on C0 and every point of C0 is a
   local maximum (a smaller nearby value would put a neighbour outside, and a bigger one inside C0
   would contradict the maximum). In all cases U_s has a local maximum. But **U_s has none**:
   * its critical points are the central configurations: the Lagrange triangle (two points on the
     sphere, mirror images) and one collinear point on each of the three arcs of the
     collinear circle (Euler, Lagrange, Moulton; named `sorry` J2, not read);
   * the Lagrange triangle is the global minimum of U_s: tangent bound 1/r >= 3/(2 rho)
     - r^2/(2 rho^3) from (r - rho)^2 (r + 2 rho) >= 0 (program, theorem
     `equal_distances_minimise_the_potential_at_fixed_inertia`), summed with weights m_i m_j,
     gives U >= sum w / rho with equality iff all three distances are equal. It is not a
     local maximum since U_s is not constant;
   * a collinear critical point p is the minimum of U_s along its arc: U_s goes to infinity at both
     ends of the arc, so it has a minimum on the arc; by the mirror symmetry of the sphere in the
     collinear circle (J5) the gradient at a point of the arc is tangent to the arc, so a critical point of
     U_s restricted to the arc is a critical point of U_s; Moulton's uniqueness says it is the
     Euler point. So the Euler point is a strict minimum along its arc and cannot be a local
     maximum on the sphere.
   So C0 is not compact: it comes as close as one likes to a collision point of the sphere,
   where U_s is as large as one likes, so a gap is as small as one likes. The shape of the
   component is path connected (J3), and a path of shapes in {U_s >= c} lifts to a path of
   phase points in M: at each configuration take a velocity of the rigid rotation with spin L0
   plus a vector in the three-dimensional space of velocities of zero spin, of the length that
   energy asks, in a direction chosen continuously along the path (J4: the path is contractible, so
   a continuous unit section exists; the length is zero where F = 0). So the component of x0 in M has points with
   gmin below every d, and is not compact in P.

Steps 5 and 6 contradict each other. So there is no non-empty A. []

**What Theorem 2 rests on.** J1, J2, J3, J4, J5 above. The regular value hypothesis
is only used for the volume. For the relative equilibria (the Lagrange rotating triangles with E < 0
and Euler lines) the start is in `FAMILIES` and was never the target of this leaf.
Spatial case: not treated. The Hill step uses the planar L (a number).

**Remark (a corollary the task needs).** Every compact forward invariant set K in M with non-empty
interior is invariant both ways (step 3 applies, since step 3 used only A = closure of interior and
compactness; the closure-of-interior step is replaced by "take the interior"). Its boundary,
if any, is a union of whole orbits. Strictness at the boundary is therefore **never** available
for a set with interior. What a certificate can use at the boundary is exact tangency:
a function p with its derivative along the flow equal to zero on {p = 0}, which is an invariant
hypersurface of M. That is the Q-wall of section 4.

## 4. What is left of K with interior (Q-wall)

A weak barrier (derivative at least 0 on the boundary, with the tangent cone condition) is the
other candidate. By the remark, an invariant set with non-empty interior and a non-empty boundary
needs the boundary to be built of whole orbits, in M of dimension 5 once rotation is removed. Such a boundary
is a compact invariant hypersurface in the 5-dimensional level of a 3-degree-of-freedom reduced
system. In two degrees of freedom, an invariant circle of the return map bounds a disk, which is what
`for_ever_fence_named` uses for B2, and this is why mirror families can be closed. With three degrees
of freedom invariant tori of dimension 3 do not separate a 5-dimensional level, and nothing in
this repo shows that a separating compact invariant hypersurface exists inside {gmin >= d'}.
Whether there is such a one, or an open set of starts with a floor, is Herman's question for
M (section 2, Proposition 7). **Open.** Not claimed either way.

## 5. What is left of K without interior (Q-torus)

K a finite union of invariant tori (dimension 3 in the 5-dimensional level, dimension 4 in the
reduced one, for the planar problem). Two things must be shown, and neither is.

* **An a posteriori KAM theorem for the flow with three angles, with checked constants.**
  Note 9 treats the one-dimensional map (Theorem 2.5 of Figueras, Haro, Luque, as the note read
  it). The flow on a 3-torus in a 3-degree-of-freedom Hamiltonian has a frequency vector
  with a Diophantine condition on a vector, a non-degeneracy condition on the frequency map
  (the Hessian of the averaged Hamiltonian in the actions), and the three-body problem has
  degeneracies (Arnold's planetary problem needs a change of variables to remove them;
  not read). The program's `a_posteriori_kam_for_three_degrees_of_freedom` holds this; since
  2026-12-18 it calls the same step in the torus-wall leaf (J6), whose `sorry` it is.
* **A rational point on such a torus.** Even if KAM gives tori filling a set T of positive
  measure, the rational points are countable and T is a closed set that may be disjoint from all of
  them. `LEAF_B.md` makes the same remark (T3: exceptional sets of zero measure can contain every
  rational point; here it is the other direction, an invariant set of measure zero that can miss
  every rational point). The program's `a_rational_point_on_a_kam_torus`; since 2026-12-18 it
  calls the torus-wall leaf's anchor for the given start (J7), whose `sorry` it is. In a symmetric family
  the point is exact by construction (the mirror, the half turn) and this is why `FAMILIES`
  can close those starts. For the 195 starts with no symmetry there is no known
  construction, and no argument that one cannot exist.

So (i), as written, asks for both missing things. It is not refuted.

## 6. Where this leaves S2

* The task statement is replaced by the three corrected statements of section 1.
* **Proved up to named joins (Theorem 2):** the finite check of Proposition 5 of the earlier leaf,
  a strict barrier of finitely many smooth inequalities, certifies no start of M with E0 < 0.
  The earlier leaf's remark that "A must use at least the pair spin" is made stronger: no
  strict barrier set exists at all.
* **Shown (Proposition 6):** (ii) is the statement that R(d, S1) has empty interior.
  It follows from Herman's conjecture for M (not proved) and, taken alone, does not rule out a
  certificate for a start on a torus or a symmetric family.
* **Shown (section 2):** the reading argument of the tree applies to open conditions only.
  A rational start is not an oracle real, and a non-robust (exact) certificate is not excluded by it.
* **Open, named:** Q-wall (Herman), Q-torus (a posteriori KAM in three degrees of freedom, and a
  rational point on the torus). The spin floor of the earlier leaf is the same question as Q-torus
  and Q-wall together, now with the robust half removed.
* Proposition 7 needs J1 and Poincare recurrence. Theorem 2 does not use it.

## 7. Sub-lemmas

1. `the_best_scale_on_a_ray_is_u_over_l_squared` (program, exact grid and identity).
2. `equal_distances_minimise_the_potential_at_fixed_inertia` (program, exact grid and identity).
3. `a_strict_inward_step_leaves_the_set_behind` (program, scalar toy).
4. `a_set_that_is_closed_forward_invariant_and_has_a_strict_barrier_is_invariant_both_ways`
   (sorry J1; hand proof section 3 step 3).
5. `no_local_maximum_of_the_potential_on_the_shape_sphere` (sorry J2, J5).
6. `the_hill_component_of_any_start_reaches_a_vanishing_gap` (sorry J3, J4).
7. `no_strict_barrier_certifies_any_regular_start` (sorry: assembly).
8. `a_rational_point_on_a_kam_torus` (open; a call to the torus-wall leaf's anchor, J7).
9. `a_posteriori_kam_for_three_degrees_of_freedom` (open; a call to the torus-wall leaf's
   `sorry`, J6).
10. `the_floored_set_has_empty_interior_in_every_level` (sorry, open: Herman).
