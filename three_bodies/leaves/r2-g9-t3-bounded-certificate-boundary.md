# r2-g9-t3-bounded-certificate-boundary: finite certificates for B, inside and at the edge

Serves node T3 of [LEAF_B.md](../../LEAF_B.md) (the B half). Kind: new math.
Program: [r2-g9-t3-bounded-certificate-boundary.totum.py](r2-g9-t3-bounded-certificate-boundary.totum.py)
(`uv run totum` passes. `--sorries` lists 7 named sorries, and 2 theorems rest on `given`).

## Status

**reduced.** The statement as given is ill-posed in two places (section 1). It is not proved or
refuted for the three-body flow. What is shown:

1. A finite certificate of the t2 kinds can only accept a start x that lies inside a compact,
   exactly invariant set S of bounded orbits with x in the interior of S (Proposition 2, hand proof).
   This holds for closed graphs of boxes and for vector barriers, and for the same reason.
2. A vector barrier that traps a compact set with interior forces a non-trivial Darboux
   polynomial of the field (Corollary 4, hand proof with quoted geometry).
3. So "every interior point of B has a finite certificate" does not follow from case (i). Interior
   is necessary, not sufficient. In a polynomial model the closed graph fails at every start
   (Proposition 5, single return time proved, general case a sketch).
4. For the edge: by t2 Theorem 5, a witness exists only if x is in the relative interior of B inside
   its own algebraic hull V_x, the Zariski closure of its orbit (Proposition 3, hand proof).
   If the hull is the whole shell, x must be an interior point.
5. Whether a rational bounded start with a Zariski dense orbit can sit on the edge of B is **open**.
   It is reduced to one sharp statement (K4). The Euler start is a rational bounded start with a
   one-dimensional hull and an exact finite certificate (section 6). Whether it is an edge point is
   not shown.

Nothing here closes T3. The B half of the completeness demand is not met, and is not refuted.

## Joins made by reading, and sources

Hand joins (no program checks them):

* J1. The three-body field restricted to the Euler subspace W (body 2 at the origin, body 1 at
  minus body 3, same for velocities) is the reduced field of section 6. The program checks the
  acceleration algebra. That W is invariant under the full field is the central symmetry of equal
  masses, by hand.
* J2. The flow is continuous, locally a diffeomorphism, analytic in time and in the start, on the
  open set of states with all gaps positive, and it preserves Lebesgue measure on phase space
  (Liouville). On an energy shell it preserves the induced surface measure. Textbook, **not read**.
* J3. "Hit" means some gap is at most d. I read this from "come within d" in
  `general_theorem.totum.py` (lines 203 to 212). Whether it is "at most" or "less than" is **not
  checked**. With "less than", the floor in Proposition 1 is "at least d" in place of "more than d".
  Nothing else changes.
* J4. A bounded orbit of E < 0 with all gaps above d has bounded speeds, since T = E + U and
  U <= 3 m^2 / d for unit-order masses. So a bounded, no-hit orbit lies in a compact set of phase space.
* J5. For three bodies a solution that ends in finite time must hit (Painleve). Used only to say the
  orbit exists for all t >= 0 when it is bounded and has a gap floor. **Not read.**
* J6. Real algebraic geometry used in Corollary 4: a closed set that separates a connected n-manifold
  has covering dimension at least n - 1; a semialgebraic set of dimension k inside a union of
  varieties contains a relatively open piece of one k-dimensional component; an irreducible
  polynomial with a smooth real point of full dimension generates the ideal of its zero set.
  Quoted from Hurewicz and Wallman (dimension theory) and Bochnak, Coste, Roy (real algebraic
  geometry). **Not read.**

Sources and read status.

| Source | Status |
| --- | --- |
| LEAF_B.md (tree, T3 row, B to encounter, P and O tables) | read |
| leaves/README.md (round 1 index) | read |
| leaves/t2-finite-checkability-of-witnesses.md, sections 0 to 5 up to Theorem 8 (Theorems 1 to 5, D1 to D4', formats F_B, F_P, F_O) | read |
| leaves/t2 program header, lines 359 to 460 (first integrals, Darboux identity, contracting rule) | read |
| leaves/m0-recurrence-excludes-nothing.md header and .totum.py (the rational Euler start) | read |
| leaves/r7-soft-exclusion-impossible.md header and section 1 (countable sets and null sets) | read, not re-audited |
| Baire category theorem, Poincare recurrence, Liouville theorem | textbook, **not read**. Used as stated. |
| Moulton and later work on the instability of the Euler solutions | **named only, not read.** Used in one remark, nothing rests on it. |
| KAM theory (Arnold, Fejoz on the planar three-body problem), Arnold diffusion | **named only, not read.** Used in remarks, nothing rests on it. |
| Chazy, Alekseev, Marchal and Saari on final motions | **named only, not read.** |

A float run is not used. The program is exact (prover or `sorry`).

## 1. The statement, corrected

Phase space P: positions and velocities of three bodies, centre of mass at rest at the origin, all gaps
positive. Flow Phi_t. Write g(y, t) for the smallest gap and D(y, t) for the diameter along Phi_t(y).

* **B** is the set of starts y with E < 0 whose orbit exists for all t >= 0, has g > d for all t
  (no hit), and has sup_t D < infinity. By J5 existence is automatic. B = {exists n, for all t: ...}
  with a decidable matrix, so B is Sigma_2 and no more is claimed.
* **int B** is the interior in P. **int_M B** is the interior inside the shell M = {E = e, and the
  other exact integrals}. A start in int B is in int_M B. The converse is not claimed.

Two corrections to the task.

**C1.** t2 Theorem 5(b) gives an interior **relative to an invariant variety V0**, and V0 may be the
whole shell. Open sets of P are not what it gives. So case (i) must be read inside the shell:
x in int_M B. That is weaker than x in int B, so the proofs below cover both readings.

**C2.** The task asks to show that in case (i) there is a finite certificate. That does not follow
from x in int B, and I believe it is false for flows of this kind. Interior gives an invariant
compact set (Proposition 2). A finite certificate needs the boundary of that set to be compatible with the
certificate format (boxes, or a polynomial). Sections 4 and 5 say why that is not automatic.

## 2. Interior points: a uniform bound on a dense open part

Let U be open in the shell (or in P) with U inside B. For n >= 1 put
F_n = {y in U : D(y, t) <= n and g(y, t) >= d for all t >= 0}.

**Proposition 1.** F_n is closed in U, and the union of F_n over n is U. So the union of the interiors
of the F_n is open and dense in U (Baire). On each interior of F_n the orbits have diameter at most n
and gaps at least d, for all t >= 0.

Proof. Take y_k in F_n converging in U to y. For fixed t, Phi_t(y_k) converges to Phi_t(y), because Phi_t
is continuous on the open set where the orbit exists and y is in B (J2). The two inequalities pass to
the limit. So F_n is closed in U. Each y in U has a finite sup D, so it is in some F_n. U is an open
subset of a manifold, so it is a Baire space. A countable union of closed sets that covers it has a dense
open union of interiors. QED (hand proof, named sorry
`a_bounded_open_set_has_a_dense_open_part_with_a_uniform_bound`).

**What is not obtained.**

* **K1.** The set N = U minus the union of the interiors is closed and nowhere dense. A point of N has
  neighbours that are all bounded, with no common bound on any neighbourhood. I cannot exclude that a
  rational start is in N. No finite certificate of any kind accepts such a start (Proposition 2).
* **K3.** A strict margin g >= d + delta with delta > 0 is not obtained. A gap can approach d only as
  t grows without limit. If it is reached at a finite time t0, then in the interior of B it is
  excluded: shrink one gap at time t0 by a small move, and pull back by Phi_{-t0}. That gives a start
  in U that hits. The asymptotic case is not excluded, because the room for the move shrinks with t0.
  A closed graph or barrier needs a strict margin (t2 Theorem 4 uses strict interval inequalities).

## 3. A robust certificate gives an invariant core

**Proposition 2.** Let a witness of t2 format D4 (closed graph) or D3 (vector barrier) accept x, and let
K be the compact forward invariant set it traps:

* D4: K = the closure of the union over t >= 0 of Phi_t(Z), Z the union of the boxes.
* D3: K = {g_i >= 0 for all i}, assumed bounded and inside the region of positive gaps.

If x is in the interior of K, then S = closure of the interior of K is compact, Phi_t(S) = S for every
real t, x is in the interior of S, and S is inside B with a uniform bound n and a margin delta > 0.

Proof. (Bounds.) For D4 the tubes have strict gap floor and diameter bound, over finitely many tubes, so K
has a floor d + delta and diameter at most R_max. A limit of points with these bounds has them, so K is
inside B (J4, J5). For D3 the set K is bounded, and a barrier keeps every g_i >= 0 for all t >= 0
(t2 Theorem 3), so it is forward invariant. The margin follows from compactness of K and strictness of
the gap inequalities that define K.

(Invariance.) For t >= 0 the map Phi_t is injective and continuous on an open set that contains K, so it is
open (invariance of domain). Hence Phi_t of the interior of K is an open subset of K, so it is inside the
interior of K. By continuity Phi_t(S) is inside S. Phi_t(S) is compact and has the same measure as S
(Liouville, J2), and S has finite measure. Put D = S minus Phi_t(S). Then D is open in S and has measure
zero. If D has a point p, a neighbourhood O of p has O meets S inside D. Since p is in the closure of the
interior of K, O contains a nonempty open set of K, which is open in P and in D. It has positive measure.
That is a contradiction. So Phi_t(S) = S for t >= 0, and then for all t. QED
(hand proof, named sorry `a_robust_certificate_gives_a_compact_invariant_set_with_interior`).

On a shell the same proof works with the surface measure. The same proof works inside any invariant
variety V0 with a finite invariant measure, which is what t2 Theorem 5(b) needs.

**Corollary 2.1 (necessary conditions).** If a closed graph or vector barrier accepts x, then x is in
the interior of B^u(n, delta) = {y : D <= n and g >= d + delta for all t >= 0} for some n and delta > 0.
In particular x is not in the set N of K1, and K3 does not occur at x.

This is the exact form of the t2 remark "a robust witness makes the accepted set open". It adds
that the open set is a trapping core, and it names the uniform data n and delta.

## 4. Which sets have finite certificates (Theorems 3 and 4 of t2)

Read from t2, sections 3 and 4.

* **Exact first integrals and Darboux polynomials (D2).** A polynomial identity L g = kappa g. The set
  {g = 0} is invariant. This gives a finite proof for every point of an invariant variety V0.
* **Vector barrier (Theorem 3, D3).** A forward invariant semialgebraic set {g_i >= 0}, given by a
  Metzler-type identity with sum-of-squares certificates.
* **Closed graph of boxes (Theorem 4, D4).** A finite union Z of boxes with a validated chain from each
  box that ends inside Z. The set it traps is the saturation of Z.
* **Contracting rule (D4').** A one-parameter family with one polynomial inequality. It serves O, not B,
  because a finite closed graph cannot carry unbounded peaks (t2 Proposition 4.1).

By Proposition 2 every robust member of these classes accepts only starts in the interior of a
compact invariant core. Conversely, for a given invariant core S with x in its interior, a certificate
exists only if S has the right boundary:

* For D4, S must be the closure of a saturation of a finite union of boxes. The boundary of S is made
  of pieces of tubes. That is a strong property of S (Proposition 5 shows it can fail).
* For D3, the boundary of S is inside the zero set of polynomials (Corollary 4).

**Corollary 4 (barrier needs a Darboux polynomial).** Suppose a D3 barrier traps a compact K with x in
its interior, S as in Proposition 2, and S is not all of its connected component of P (P is connected
and not compact, so this holds). Then some irreducible polynomial h, whose real zero set has a piece of
dimension dim P - 1 inside the boundary of S, satisfies L h = kappa h for a polynomial kappa. So the
lifted field has a Darboux polynomial h that is not constant.

Proof. S is semialgebraic: it is the closure of the interior of a semialgebraic set. Its boundary
is a compact invariant semialgebraic set (Proposition 2). It separates P, because P minus the boundary
is the union of the interior of S and the outside, both open and nonempty. So the boundary has
dimension at least dim P - 1 (J6). The boundary is inside the union of the zero sets of g_i, so it has
a relatively open piece O of a component W of dimension dim P - 1 of some zero set. For a generic y in O
the orbit stays in the boundary, hence in the finite union of zero sets, for small time. It can leave W
only through the lower dimensional intersections with other components. So for generic y in O the field
is tangent to W, and L h vanishes on an open piece of W, where h is the irreducible factor of g_i that
defines W. By J6, h generates the ideal of W, so h divides L h. QED (hand proof with J6, named sorry
`a_barrier_with_a_bounded_region_needs_a_darboux_polynomial`).

**Not shown.** That h cannot be one of the known integrals: E - e, the angular momentum minus its value,
the lift constraint s_ij^2 r_ij^2 - 1. A compact S whose boundary lay only in those level sets would
be a union of connected components of a slab of them. I expect that is impossible because the slab
has non-compact components (the far body can be moved out along the shell), but I did not prove it.
Whether the lifted three-body field has any other Darboux polynomial that carries a bounded region is
**not known to me**. The result of Bruns and Poincare that there are no new algebraic integrals
(quoted, **not read**) is about integrals, that is kappa = 0. It does not settle this.

## 5. Does every interior point of B lie in such a set?

**Answer: not shown, and the natural route fails. Reduced.**

What the two ends say:

* For x in int_M B, Proposition 1 puts x in the closure of the good part. It need not put x in the
  good part (K1), and it does not give a margin (K3).
* For x in the good part, Proposition 2's core S exists. So there is always a compact invariant set with x
  inside. A finite certificate exists if and only if there is a core S' whose boundary is compatible with
  the format. Such an S' is **not** produced by any argument I have. In particular a core with a nice
  boundary is a strong property: it says there are invariant surfaces of an algebraic or box-like kind
  around x.

Why I expect the compatible core to be rare, in the three-body problem. The bounded set B is made,
where it has interior, of orbits that are regular (invariant tori of KAM type, and the stable layers
between them) or that are bounded by hyperbolic structures. The boundary of an invariant region of
bounded orbits is itself an invariant set of bounded orbits. For a box-like or algebraic boundary,
the flow would have to be tangent to the facets or to a polynomial surface. For a generic analytic
Hamiltonian flow that does not happen. KAM and Arnold diffusion were **not read**, so this is a
heuristic. It is not used in any proof.

**Proposition 5 (a model where the closed graph fails everywhere).** Model M1:
x' = -(1 + x^2 + y^2) y, y' = (1 + x^2 + y^2) x on the plane. It is polynomial, every orbit is a
circle of radius r traversed at angular speed 1 + r^2, and every start is bounded. So B is the whole
plane and every point is interior. The polynomial r^2 is a first integral
(`the_model_has_the_polynomial_first_integral_r_squared`), so the barrier format certifies every start.

*Single return time.* Suppose a closed graph Z (finite union of full boxes) has one time tau for all
boxes, with Phi_tau(Z) inside Z. Then there is no such Z.

Proof. Phi_tau is injective and preserves area, and Z is the closure of its interior, so as in
Proposition 2 the set Z minus Phi_tau(Z) is open in Z and null, hence empty. So Phi_tau(Z) = Z, and
Phi_tau maps the boundary of Z onto itself. Take a connected component of the boundary of Z. It is a
closed polygon, so it is not inside one circle, and its radii fill an interval I of positive length. For
r in I the set F_r = (boundary of Z) meets (circle of radius r) is finite, with at most 2 times the number of
edges points, and nonempty. Phi_tau preserves each circle and acts there as the rotation by
theta(r) = (1 + r^2) tau. It maps F_r onto itself, so theta(r) is a rational multiple of 2 pi with
denominator at most |F_r|. That gives finitely many values. But theta is strictly increasing on I
(`the_turn_angle_per_unit_time_is_strictly_increasing_in_the_radius`), so it takes uncountably many. QED.

*Several return times.* I expect the same conclusion. Sketch: at the radius of a farthest corner of
Z, the corner arcs have a fixed length. Each step turns the point by a fixed angle plus a residual of
order (distance to the corner radius) times tau, always in the same direction. The corner arcs cannot
absorb this drift for the number of steps that the orbit takes to leave. This is **not written out**
(named sorry `a_closed_graph_with_many_return_times_cannot_trap_in_the_rotation_model`).

What this shows: "x is in the interior of B" does not imply "a closed graph of boxes certifies x".
For M1 the barrier works because an exact algebraic invariant exists. For the three-body field,
no such extra integral exists (Bruns, Poincare, quoted), so the barrier needs a non-trivial Darboux
polynomial (Corollary 4). M1 is a model. It is not a three-body statement.

**Whether int B is empty for the three-body shells** is not decided here. If int_M B is empty for the shell
of x, case (i) is vacuous, and by Proposition 3 below every certified x needs a proper algebraic hull.
Positive-measure sets of bounded orbits exist (KAM, quoted, **not read**), and they are not open.

## 6. The edge: starts of B outside the interior

Let x be in B and not in int_M B.

**Proposition 3 (the algebraic hull).** For a start x let I_x be the ideal of real polynomials f in the
lifted variables with f(Phi_t x) = 0 for all t where the orbit exists, and V_x its zero set. Then:

(a) L I_x is inside I_x;
(b) V_x is flow invariant, contains the orbit of x, and
(c) every invariant real algebraic variety V0 through x contains V_x.

Proof. (a) Differentiate f(Phi_t x) = 0. (b) Take y in V_x and f in I_x. All of f, L f, L^2 f, ... are in I_x
by (a), so they vanish at y. The function t -> f(Phi_t y) is real analytic on its interval of existence
(the flow of a polynomial field is analytic, J2). All its derivatives at t = 0 vanish, so it is zero. So
Phi_t y is in the zero set of every f in I_x, that is in V_x. The orbit of x is in V_x by definition of I_x.
(c) V0 is invariant and contains x, so it contains the orbit. A polynomial vanishing on V0
vanishes on the orbit, so it is in I_x. So V_x is inside V0. QED (hand proof, named sorry
`the_zariski_hull_of_an_orbit_is_the_smallest_invariant_variety`).

**Corollary 3.1 (what t2 Theorem 5 says at the edge).** If a witness of the kinds of t2 Theorem 5 accepts
x, then x is in the relative interior of B inside V_x. Proof. Theorem 5(b) gives an invariant variety V0
and a neighbourhood of x in V0 that is in B. By (c) the part of the neighbourhood in V_x is in B.
QED.

So the smallest variety is the best one to try. With V_x equal to the whole shell M, Theorem 5 forces
x into int_M B. With V_x a proper subvariety, x needs only be inside B relative to V_x. Then the
whole of section 3 repeats on V_x: a compact invariant core of V_x, in the relative interior of which x lies.

**An exact example with a proper hull: the Euler start.** Equal masses 1, G = 1. Body 2 at the origin at
rest, body 3 at (5, 0) with velocity (0, 1/2), body 1 at (-5, 0) with velocity (0, -1/2). This is the
scale 1 start of the [m0 leaf](m0-recurrence-excludes-nothing.totum.py). It is rational. The rigid rotation
at angular speed 1/10 solves the equations: the pull on body 3 is 1/25 + 1/100 = 1/20, and omega^2 times
5 is 1/20. The program shows, by the prover, for the reduced field on W (body 3 at (a, b) with velocity (c, d),
s = 1/|q3|):

* the four polynomials g1 = c + b/10, g2 = d - a/10, g3 = a^2 + b^2 - 25, g4 = s - 1/5 have Lie
  derivatives that are combinations of g1 to g4 (`the_ideal_of_the_orbit_is_closed_under_the_field`).
  So V0 = {g1 = g2 = g3 = g4 = 0} is an invariant real algebraic curve;
* on V0 the gaps are 5, 5, 10, and the energy is -1/4
  (`on_the_orbit_curve_the_gaps_are_5_5_10_and_the_energy_is_minus_one_quarter`);
* the start is on V0 (`the_euler_start_lies_on_the_orbit_curve`).

The orbit is the whole circle, so V_x = V0 (the hull is this curve). With a hit distance d < 5 this is
a finite proof that x is in B: V0 is invariant, the gaps on it are fixed at 5, 5, 10, and the diameter is 10.
It rests on J1 and Proposition 3(b). It is an exact **finite certificate for a start that has a
proper hull**, with no box around x.

Whether this start is in int_M B is **not shown**. The Euler solutions are linearly unstable (Moulton,
quoted, **not read**). Instability gives nearby orbits that move away. It does not by itself give
nearby orbits that hit or escape. If the start is an edge point, the certificate above is of the
"variety" kind of Theorem 5 and a box around x could not be used. If the start is an interior point, it
may be that both kinds exist. Either way the example shows that Theorem 5 does not forbid certificates
at edge points. It forbids them only when the hull is too large.

**The question asked: can a rational bounded start of type (ii) lie outside every such variety?**
By Proposition 3 and Corollary 3.1, the exact form is:

> **K4.** Is there a rational x in B with x not in int of B relative to V_x?

If yes, then no witness of the Theorem 5 kind accepts x. That includes every x with V_x = M that is on
the edge of B, for instance a rational point on the stable manifold of a hyperbolic periodic orbit or of
a hyperbolic invariant set whose unstable manifold reaches an escape or a hit.

What I can and cannot say:

* **Stable manifolds are on the edge when their unstable side leaves.** If x lies on W^s(gamma) with gamma a
  hyperbolic periodic orbit, x is in B (it converges to gamma, so it is bounded, and it is
  without hits if gamma is). A neighbour that follows the unstable manifold of gamma
  stays near it for a long time, then does whatever that branch does. If a branch reaches a hit, an
  escape, or an unbounded return (an O start), then x is in the edge of B. That an unstable branch of
  that kind exists for some hyperbolic periodic orbit of the three-body problem is plausible
  (the O and P leaves have the same structure). It is **not shown here**.
* **A Lagrange-stable chaotic orbit** with O or P neighbours is on the edge by definition of edge. The
  same question applies to its rational points.
* **Rational points on such sets: no argument either way.** The rational starts are countable and dense. The
  edge pieces are analytic submanifolds, countable unions of them. A countable set can lie in, or miss,
  a null set. So measure arguments say nothing (the r7 leaf says this for P). A Diophantine
  argument would be needed. I have none, so I cannot exclude and cannot show that a rational edge start
  with a Zariski dense orbit exists. K4 is open.
* **If K4 is false** then every rational bounded start with V_x = M is an interior point, and every other
  rational bounded start has an edge position that the algebraic hull explains. That would be a
  strong theorem about rational points. I do not see a route to it.
* **If K4 is true** then T3 fails for B, for all formats of the kind in t2 Theorem 5, for the same reason
  that t2 gives for P (its sublemma L5').

## 7. Reduction to strictly smaller statements

* **K1.** For the three-body flow, is N = int_M B minus the good part empty? (Local uniform bound.)
* **K2.** Is int_M B non-empty for the shells with rational data? If it is empty, case (i) is vacuous.
* **K3.** At an interior point, is the gap margin delta positive? Only an asymptotic approach of a gap to d
  is open.
* **K5.** For x in the good part, is there a core S' with a boundary that a closed graph or a
  barrier can have? By Corollary 4 the barrier version asks for a Darboux polynomial of the lifted
  three-body field with a real hypersurface piece bounding a compact region. By the model it can
  fail for graphs.
* **K4.** Rational edge starts with a Zariski dense orbit.

K1 to K3 and K5 are statements about the three-body flow that are not shown. K4 is the sharp
form of the question in the task.

## 8. What this leaf does not do

* It does not prove that B has a finite certificate for every rational bounded start, and it does not
  refute it. It shows what the certificate must look like, and what its absence would need.
* It does not prove the three-body flow has Proposition 5's behaviour. Proposition 5 is a model.
* It does not run the full tests, ruff, or `--sorries` on `general_theorem.totum.py`.
* No file is edited except these two.

## Sorries listed by the program

1. `a_bounded_open_set_has_a_dense_open_part_with_a_uniform_bound` (Proposition 1, hand proof above)
2. `a_robust_certificate_gives_a_compact_invariant_set_with_interior` (Proposition 2, hand proof above)
3. `the_zariski_hull_of_an_orbit_is_the_smallest_invariant_variety` (Proposition 3, hand proof above)
4. `a_barrier_with_a_bounded_region_needs_a_darboux_polynomial` (Corollary 4, hand proof with J6)
5. `a_closed_graph_with_many_return_times_cannot_trap_in_the_rotation_model` (sketch)
6. `the_locally_uniform_bound_holds_at_every_interior_point` (K1, open)
7. `no_rational_start_in_the_boundary_with_a_zariski_dense_orbit` (K4, open)
