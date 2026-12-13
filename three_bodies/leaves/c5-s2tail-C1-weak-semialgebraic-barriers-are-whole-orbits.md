# c5-s2tail-C1: weak semialgebraic barriers with interior are whole orbits

Serves core problem c5-s2tail, strategy C. Program:
`c5-s2tail-C1-weak-semialgebraic-barriers-are-whole-orbits.chem.py` (21 theorems; 9 exact checks
pass, 12 rest on 6 named `sorry`s, one of which is the open classification C3*).

**Status: proved conditionally, and refuted in the general form.**

* As a statement about volume-preserving polynomial flows in general, the lemma is **false**.
  A polynomial Hamiltonian flow in the plane (Duffing double well) has a compact, forward invariant,
  semialgebraic set with interior that is not backward invariant (section 2, checked exactly).
  So no proof can use only "Liouville + semialgebraic + interior". The earlier attempt saw this gap
  and could not close or open it. This leaf opens it.
* For the planar three-body flow the lemma **holds as stated** (whole A, not only cl int A),
  if the open classification C3* of leaf `c5-s2tail-C3` holds, plus the textbook joins J1 to J3,
  J6, J7. The new idea: the lower-dimensional piece of A lies in a proper invariant algebraic
  subvariety; under C3* it lies in the classical families; and **the classical families carry no
  trap** inside `{gmin >= d}`, proved here with no open input (section 5, exact checks).
* What is unconditional (up to J1 to J3, J6): parts (a) to (d) for A' = cl int A, as in the earlier
  attempt, with the analytic hand join of (d) replaced by a linear ODE argument.

## Joins made by reading, and sources

| Item | Status |
| --- | --- |
| `s2-tail-sufficient-invariant.md` Theorem 2 (steps 1 to 6) and the remark after it | **read** in the earlier round of this leaf (as the task says). Step 3 (Liouville) is redone here for a general set. Step 6 is used as a black box (J3). |
| `m0-tail-spin-floor.md` Theorem B | statement **read** only. Not used. |
| Leaf `c5-s2tail-C3` (sections 3 to 6: Step Z, the statement C3*, symmetric fixed sets) | **read.** Step Z (Hilbert basis + linear ODE) is reused in section 4. C3* is the open input J5. |
| Leaf `c5-s2tail-C2` (sections 1, 2, Theorems A and B, the statement Q-C2) | **read** in part (top, sections 1 and 2, statements of A, B). Used only for context in section 7. |
| J1. Liouville: the flow keeps a volume mu on the regular level M, finite on compacts, positive on open sets | **hand join**, textbook. Named `sorry`. |
| J2. Semialgebraic facts: closure, interior and frontier of semialgebraic sets are semialgebraic; a semialgebraic set with empty interior in M has dim < dim M; a set of codimension 2 does not separate a ball; dim of the Zariski closure equals dim | **textbook (Bochnak, Coste, Roy), not read.** Named `sorry`. |
| J3. No component of M is compact off collisions (Theorem 2 step 6 of `s2-tail-sufficient-invariant`) | read there; it rests on that leaf's joins. Named `sorry`. |
| J4. M is semialgebraic in the extended variables (q, v, w_ab = 1/r_ab); X is a polynomial field | **hand join**; checked as identities in leaf C2 (P1 to P3), not re-checked here. |
| J5. C3*: every proper irreducible invariant algebraic subvariety of the fibre M lies in collinear U isosceles U homographic | **open.** Stated in leaf C3, section 4. Named `sorry`. |
| J6. Solutions of a polynomial ODE are real-analytic in t | **textbook**, not read. Named `sorry`. |
| J7. A homographic orbit with E0 < 0, L0 != 0 is a Kepler ellipse, so periodic; with L0 = 0 it is homothetic and ends in total collision | **classical** (homographic solutions move each body on a Kepler conic), not read. Named `sorry`. |
| Toy hand steps (sign of p on the lower branch; uniqueness at the saddle) | **hand join**, two lines each, section 2. |

No float run is used. No web search was made. Nothing rests on a paper that was only quoted.

## 1. Setting

Extended variables: positions q, velocities v, and w_ab = 1/r_ab (J4). The vector field X is a
polynomial in them. M = {E = E0, L = L0, centre of mass at rest}, E0 < 0, a regular level of
(E, L): a smooth 6-manifold off collisions. (L0 = 0 is allowed: relative equilibria, the only
critical points of (E, L), have L != 0.) phi_t is the flow. gmin is the least mutual distance,
d > 0.

A is a subset of M: compact, forward invariant, inside {gmin >= d}, semialgebraic, with non-empty
interior. Since A is compact in {gmin >= d} and forward invariant, phi_t is defined on a
neighbourhood of A for every t >= 0, and is a diffeomorphism there onto an open set.

## 2. The general form is false: the Duffing toy

Plane (q, p), H = p^2/2 - q^2/2 + q^4/4, X = (p, q - q^3). X H = 0 (checked as a polynomial
identity). The flow keeps area, so Liouville holds. The origin is a saddle; {H = 0} is a figure
eight made of the saddle and two homoclinic loops.

* **The well.** A' = {H <= -1/8, q >= 0}. On q = 0, H = p^2/2 >= 0, so A' does not reach q = 0.
  So A' is a whole connected component of {H <= -1/8}: compact (H is coercive) and invariant both
  ways. It contains the centre (1, 0), H = -1/4, so it has interior.
* **The trap.** S = {H = 0, 0 <= q <= 4/3, p <= 0}. On H = 0, p^2 = q^2 (1 - q^2/2), and for
  0 < q <= 4/3, 1 - q^2/2 >= 1/9 > 0, so p != 0 there. A point of S with q > 0 has p < 0
  (lower branch), so q' = p < 0: q falls. p cannot reach 0 while 0 < q <= 4/3, so the orbit stays
  on the lower branch, and it cannot reach the saddle in finite time (uniqueness; the saddle is a
  fixed point). So S is forward invariant. At the end point (4/3, -4/9), which is rational and on
  {H = 0}, q' = -4/9 < 0, so backward in time q > 4/3: **S is not backward invariant.**
* A = A' U S is compact, semialgebraic, forward invariant, has interior, and is not invariant
  both ways. Its frontier is the frontier of A' together with S, and S is not a union of orbits.

So the task statement is not a fact of measure-preserving semialgebraic dynamics. The part that
holds in general is about A' = cl int A (section 3). The rest (section 5) must use the three-body
flow itself. The toy also shows what must be excluded: an **invariant algebraic subvariety of
lower dimension that carries a compact semialgebraic trap** (here the separatrix curve).

## 3. What holds in general: the regular closed part

**Lemma T (abstract Liouville step).** Let T be compact with phi_t(T) in T for t >= 0. Let nu be
a measure with nu(phi_t(E)) = nu(E) for Borel E in T, nu(T) finite, and nu(U) > 0 for every
non-empty relatively open U in T. Then phi_t(T) = T for t >= 0, and T is invariant both ways.

*Proof.* B = T \ phi_t(T) is relatively open in T, since phi_t(T) is compact. nu(B) = nu(T) -
nu(phi_t T) = 0, so B is empty. For x in T and t > 0, x = phi_t(y) with y in T; by uniqueness
y = phi_{-t}(x). So the backward orbit is defined and stays in T. []

**(a)** A' = cl int A is compact, semialgebraic (J2), non-empty, inside A. It is forward invariant:
phi_t(int A) is open and in A, so in int A; take closures. Liouville mu (J1) is positive on
relatively open subsets of A', because each meets int A'. Lemma T gives: **A' is invariant both
ways.**

**(b)** The frontier Z = A' \ int A' is mapped onto itself by every phi_t (phi_t is a homeomorphism
near A' mapping A' onto A', so it maps interior to interior). So **Z is a union of whole orbits**,
compact and semialgebraic (J2). Z is non-empty, else A' is open and closed, a compact component of
M (excluded by J3). dim Z = dim M - 1: dim Z < dim M (J2); if dim Z <= dim M - 2, a small ball B
around z in Z would have B \ Z connected (J2), but B \ Z splits into the non-empty open sets
B cap int A' and B \ A'. So Z is an invariant hypersurface in the sense of dimension (corners allowed).

**(c)** Let A be cut out by sign conditions on a finite family P of polynomials. If no p in P
vanishes at x, the sign vector is locally constant, so x is interior or exterior. So every frontier
point lies on some {p = 0}. Z_p = Z cap {p = 0} are finitely many closed sets covering Z, so the
union of their relative interiors (in Z) is dense in Z. On a relatively open U in Z with p = 0 on U,
the orbit of z in U stays in U for small |t|, so p(phi_t z) = 0 and **X(p) = 0 on int_Z(Z_p)**, hence
on its closure, and these closures cover Z. At a corner X(p) need not vanish; this is not claimed.

**(d) Lemma Z (Zariski closure).** Let T be any set with phi_t(T) in T for t >= 0. Then the ideal
I(T) of polynomials vanishing on T is X-stable, and its zero set V(T) is invariant both ways where
the flow is defined. *Proof.* For f in I(T) and x in T, f(phi_t x) = 0 for t >= 0; the right
derivative at 0 gives (Xf)(x) = 0. Take generators f_1, ..., f_k (Hilbert). X f_i = sum c_ij f_j
with polynomial c_ij. For y in V(T), u_i(t) = f_i(phi_t y) solve a linear system with u(0) = 0, so
u = 0 for all t. [] (This replaces the uniform-radius hand join of the earlier attempt; it is the
Step Z of leaf C3, with the one-sided derivative added.) Applied to T = Z: the Zariski closure of
Z is an invariant algebraic set, of dimension dim M - 1 (J2).

**Components.** Each irreducible component V_i of V(T) is invariant. For x in V_i off the other
components, near x V(T) = V_i, so for f in I(V_i), g(t) = f(phi_t x) vanishes for small |t|; g is
real-analytic (J6), so g = 0 on its whole interval. Points off the other components are dense in
V_i, and V_i is closed, so phi_t(V_i) is in V_i. []

**Remark (adversarial check; the conditional is close to vacuous).** C3* is much stronger than
this lemma needs. Fam has dimension at most 4 in the 6-dimensional M (leaf C3, table in section 2),
so under C3* the Zariski closure of Z, which is an invariant algebraic set of dimension dim M - 1 = 5
by (d), cannot lie in Fam. Hence under C3* **no A with non-empty interior exists**, and the
full-dimensional part of the task statement holds vacuously. Only the lower-dimensional part (Theorem
3) has content under C3*, and C3* itself contains open problems (Saari's conjecture for n = 3, per
leaf C3). The proof above is correct as a conditional, but it is not evidence for the statement.

## 4. The lower piece and the no-trap statement N

**Lemma P (peeling).** A \ A' is forward invariant, and T := cl(A \ A') is compact, semialgebraic,
forward invariant, of dimension < dim M.

*Proof.* If x is in A \ A' and phi_t(x) were in A', then x = phi_{-t}(phi_t x) would be in A',
since A' is invariant both ways. So A \ A' is forward invariant; by continuity so is its closure.
A \ A' has empty interior in M (an open set in A lies in int A, which is in A'), so dim T < dim M
(J2). []

**Lemma P'.** A is invariant both ways if and only if T is backward invariant.
*Proof.* If T is backward invariant: x in A' is handled by (a); x in A \ A' is in T, and its
backward orbit stays in T, which is in A. Conversely, if A is invariant both ways, so is A \ A'
(by (a)), and then so is its closure T. []

**Statement N (no semialgebraic trap).** Every compact, forward invariant, semialgebraic set
T in M cap {gmin >= d} with empty interior in M is invariant both ways.

**Theorem 1.** N implies the task statement in full: A is invariant both ways, and its frontier
Z U (T \ A') is a semialgebraic union of whole orbits of dimension dim M - 1. On the relative
interior of each piece {p = 0} of this frontier, X(p) = 0 (argument of (c), which uses only that the
frontier is a union of orbits). *Proof.* Lemma P, Lemma P', N, then (b) and (c). []

The Duffing toy is a failure of N for a polynomial Hamiltonian flow. So N is the exact content of
the task statement beyond (a) to (d).

## 5. The classical families carry no trap (new, unconditional up to J7)

The families of C3*: **collinear** (all positions and all velocities on one line through the centre
of mass); **isosceles** (two equal masses, say m1 = m2 = m; the fixed sets of "mirror in a line l
plus swap of bodies 1, 2", and of "point mirror plus swap"); **homographic** (the shape is a central
configuration; each body on a Kepler conic). Each is invariant (leaf C3, section 5).

**Theorem 2.** Let F be the union of the families and K a compact, forward invariant subset of
M cap {gmin >= d} cap F. If L0 = 0, K is empty. If L0 != 0, K is a union of whole periodic
homographic orbits; in particular K is invariant both ways.

*Proof.* Take x in K. Its forward orbit stays in K and in the family of x.

1. **Spin.** In the collinear family q_a = x_a e, v_a = y_a e, so L = 0. A mirror reverses the
   sign of L, so the mirror-isosceles fixed set has L = 0. (Exact checks.) So for L0 != 0 these two
   families do not meet M.
2. **Collinear, L0 = 0.** Order the bodies on the line. Exactly,
   r13'' = -(m1 + m3)/r13^2 - m2/r12^2 - m2/r23^2 (checked against Newton's forces at exact
   states, masses 2, 3, 5). On compact K, r13 <= D, so r13'' <= -(m1 + m3)/D^2 < 0 for all t >= 0,
   and r13(t) <= r13(0) + r13'(0) t - (m1 + m3) t^2 / (2 D^2) becomes negative. But r13 >= d.
   Contradiction: no x of K is collinear.
3. **Mirror isosceles, L0 = 0.** Let a be the distance of body 1 from the fixed axis l. Both other
   bodies pull body 1 toward l: a'' = -m/(4 a^2) - m3 a / r13^3 <= -m/(4 D^2) < 0 (checked at an
   exact state). As in 2, a becomes negative, but a >= d/2. Contradiction.
4. **Point-mirror isosceles** (x1 = -x2, x3 = 0, v likewise). Body 3 feels no force and body 1
   feels -(m/4 + m3) x1/|x1|^3 (checked exactly): a Kepler problem, i.e. the symmetric Euler
   homographic motion. It is part of the homographic family.
5. **Homographic.** If L0 = 0 the motion is homothetic and ends in total collision (J7), against
   gmin >= d. If L0 != 0 the orbit is a Kepler ellipse in shape-scale, so periodic (J7; E0 < 0 rules
   out parabolas and hyperbolas; the regular level rules out relative equilibria, though these would
   be periodic too).
6. So for L0 = 0 no x exists. For L0 != 0 every x of K lies on a periodic orbit O. Its forward
   orbit is all of O, so O is in K. Hence K is a union of whole orbits. []

**Theorem 3.** C3* implies N. Hence (Theorem 1) C3* implies the task statement, as written.

*Proof.* Let T be as in N. By Lemma Z its Zariski closure V is invariant; it lies in the fibre M
(M is algebraic, J4) and has dimension dim T < dim M (J2). Its irreducible components are invariant
(section 3) and proper. By C3*, each component (off collisions) lies in F; since T is in
{gmin >= d}, T is in F. T is compact and forward invariant, so Theorem 2 applies with K = T:
T is empty (L0 = 0) or a union of whole orbits (L0 != 0). Either way T is invariant both ways. []

**What C3* is used for, exactly.** Only for the components of Zariski closures of compact forward
invariant sets in {gmin >= d}. A weaker classification suffices: "every proper invariant algebraic
subvariety of M that contains a compact forward invariant set in {gmin >= d} contains it in F".

## 6. What the task asked, item by item

| Claim of the task | Status here |
| --- | --- |
| A is invariant both ways | **true given C3*** (Theorem 3); **false** for polynomial Hamiltonian flows in general (Duffing). Unconditional for A' = cl int A (a). |
| Its boundary is a semialgebraic union of whole orbits | same as above. For A' unconditional (b). In the toy, S is in the frontier and is not a union of orbits. |
| It is an invariant hypersurface of M | dimension exactly dim M - 1 (b); its Zariski closure is an invariant algebraic set of dimension dim M - 1 (d). Corners allowed. |
| X(p) = 0 on the boundary pieces | **corrected:** on the relative interior of each piece Z cap {p = 0}, hence on its closure; these closures cover the frontier. Not at every point of {p = 0} cap Z (corners). |
| No strictness assumed | right; none is used. |

## 7. What strategy C gains

* **The full-dimensional part of class K** is exactly: a compact invariant set A' bounded by a
  compact invariant hypersurface Z, whose Zariski closure is an invariant algebraic hypersurface of
  M. Leaf C2 (Q-C2) asks whether such a hypersurface exists. If Q-C2 holds, no A' exists and the
  task statement is empty.
* **The lower-dimensional part** is no longer a separate unknown. Under C3* it is: empty when
  L0 = 0; finitely many periodic homographic tori when L0 != 0 (Theorem 2). So, under C3*, a class-K
  certificate with no interior settles only starts on homographic orbits, and none when L0 = 0.
  This is the "classical invariant family" target of strategy C, now with collinear and isosceles
  **ruled out** as hosts of a compact tail: their orbits cannot stay in a compact part of
  {gmin >= d} for all t >= 0 (Theorem 2, steps 2 and 3; unconditional).
* **The toy** pins what any proof of N must exclude: an algebraic invariant subvariety on which the
  flow is not conservative near a compact semialgebraic set (like a separatrix through a saddle).
  For the three-body flow on a regular level there are no fixed points, but there are hyperbolic
  periodic orbits; an algebraic stable manifold of one would break N. C3* says it does not exist.

## 8. What is shown, and what is not

* **Shown here, exactly:** the Duffing identities and the rational trap point; spin 0 of the
  collinear and mirror families and the sign flip under a mirror; the second derivative of the
  outer gap (collinear) and of the half gap (mirror isosceles) against Newton's forces; the point
  mirror family is a Kepler problem. A finite toy of Lemma T.
* **Shown here by hand** (up to J1 to J4, J6, J7): Lemma T, (a) to (d), Lemma Z without the radius
  join, invariance of components, Lemmas P and P', Theorems 1, 2, 3.
* **Open:** C3* (J5), equivalently for this leaf the weaker no-trap statement N. Not shown and not
  refuted. Q-C2 (leaf C2) decides whether A' exists at all.
* **Program:** `uv run chemlean` runs clean (21 theorems, 12 resting on sorry). `--sorries` lists
  six: J1 `liouville_volume_on_the_level`, J2 `semialgebraic_dimension_facts`,
  J3 `no_compact_component_of_the_level`, J6 `solutions_are_analytic_in_time`,
  J7 `homographic_orbits_are_periodic_on_the_level`, and J5 `c3_star_classification` (open).
  The final theorem `task_statement_holds_given_c3_star` rests on all six.
