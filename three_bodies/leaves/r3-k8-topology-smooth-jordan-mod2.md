# r3-k8-topology-smooth-jordan-mod2: smooth Jordan separation on the cylinder by mod 2 intersection

Round 3 leaf of K8 (topology), kind textbook. Second, independent route to the
two-component fact proved by hand in
[r3-k8-topology-graph-separation](r3-k8-topology-graph-separation.md) (that one is for graphs).
Program: [r3-k8-topology-smooth-jordan-mod2.totum.py](r3-k8-topology-smooth-jordan-mod2.totum.py).
It checks the parity and order arithmetic only. The topology is named sorries.

**Verdict: proved-conditional, for C-infinity gamma.** Every step is written out below, on top of
standard theorems of differential topology (list D1 to D5) that I did **not** read in
this session. Nothing rests on them until read. For C^1 gamma the statement is **not
proved here** (see "C^1" below). The last clause (delta) is trivial and does not need
"homotopic" (see (e)).

## Sources and joins

- **Sources, NEITHER READ.** Guillemin and Pollack, Differential Topology (1974), ch.2
  sections 1 to 5; Milnor, Topology from the Differentiable Viewpoint, mod 2 degree.
  Chapter numbers are from memory. Both are only quoted.
- **Facts used from them (quoted, not read):**
  - **D1 (Sard).** The regular values of a C^1 map between 1-manifolds are dense. (Sard for
    C^k needs k >= max(n-m+1, 1); here n = m = 1.)
  - **D2 (transversality).** If F: X -> A is smooth, gamma in A a smooth closed
    submanifold, C a closed subset of X on which F is already transverse to gamma, there
    is F' smooth, homotopic to F, equal to F near C, and transverse to gamma. (G&P
    extension theorem; this includes: a smooth path with endpoints off gamma is homotopic
    rel endpoints to a path transverse to gamma.)
  - **D3 (compact 1-manifolds).** A compact 1-manifold with boundary is a finite union of
    circles and closed arcs. So it has an even number of boundary points.
  - **D4 (mod 2 degree).** For a smooth map g: S^1 -> S^1 and a regular value y,
    the number of points of g^{-1}(y) mod 2 is the mod 2 degree. It does not depend on y.
    It equals deg g mod 2, where deg g in Z is the winding number.
  - **D5 (tubular chart).** A smooth embedded closed curve gamma in the surface A has,
    around each of its points x, an open chart D (diffeomorphic to a disc) in which gamma
    is a diameter. D minus gamma has exactly two components, the two sides of gamma in D.
- **Joins by reading, no program checks them:** D1 to D5; plus the topological facts
  that A = R x S^1 is connected and path connected, and that a connected set disjoint
  from gamma lies in one component of A minus gamma (definition of component).
- **Joins within the proof, my own:** the passage from path to proper arc to the high end
  (part (c)), and the two-sidedness of gamma (part (b)). Both are written out below.

## Setting

A = R x S^1, coordinates (j, l), S^1 = R/Z. Let gamma: S^1 -> A be a smooth embedding,
with image Gamma = gamma(S^1), compact, connected. Write gamma = (g_j, g_l). The degree of
gamma is deg(g_l: S^1 -> S^1) in Z. Hypothesis: deg = +1 or -1. Put
M = max g_j and m = min g_j, and

- H = {j > M}, Lo = {j < m}. Both are open, connected, and disjoint from Gamma.
  (Order arithmetic: program `a_level_above_the_maximum_misses_gamma`, `..._below_...`.)
- Pick a base point b = (M+1, 0) in H and a base point b' = (m-1, 0) in Lo.

## Definition of I_2

A **path** is a smooth map a: [0,1] -> A, constant near 0 and near 1 (so paths glue to
smooth paths and loops), with a(0), a(1) not in Gamma. If a is transverse to gamma,
a^{-1}(Gamma) is a finite subset of (0,1) (a closed 0-manifold in a compact set), and
I_2(a) is its number of points mod 2. A **loop** is a path with a(0) = a(1) (and a
smooth map S^1 -> A; it is a path for the parametrisation, I use it as such, so
transversality at the base point is vacuous because a(0) is off Gamma).

By D2 every path is homotopic rel endpoints to a transverse one.

## (a) Homotopy invariance rel endpoints

**Claim.** If a0, a1 are transverse paths and F: [0,1] x [0,1] -> A is a smooth homotopy
from a0 to a1 with F(s, 0) and F(s, 1) fixed ... precisely, F(0, t) = a0(t), F(1, t) = a1(t),
F(s, 0) = a0(0), F(s, 1) = a0(1), then I_2(a0) = I_2(a1).

**Proof.** By D2 with C = the four sides (F is already transverse there: on the sides
t = 0, 1 the image is off Gamma; on s = 0, 1 the maps a0, a1 are transverse), replace F
by a homotopy F' transverse to gamma and equal to F near the boundary. Then
F'^{-1}(Gamma) is a closed 1-submanifold of the square, compact because Gamma is closed
and the square compact, and it misses the sides t = 0, 1 (as F'(s, 0), F'(s, 1) are off
Gamma). It meets the sides s = 0 and s = 1 in exactly the sets a0^{-1}(Gamma) and
a1^{-1}(Gamma). By D3 its boundary has even size, and the boundary is exactly those two
sets. So |a0^{-1}(Gamma)| + |a1^{-1}(Gamma)| is even. QED.

The same proof, with the t-direction wrapped to a circle, gives the free homotopy
invariance of I_2 for loops: the 1-manifold lives in [0,1] x S^1 and the same count holds.

## (b) I_2 of every loop is 0

Let c be a loop in A, t in S^1. Its class in pi_1(A) = Z is its degree d.
Let c_d be the loop t -> (M+1, d t) (the l-circle at height M+1, traversed d times).
Then c is freely homotopic to c_d. (A deformation retracts to the circle {j = M+1}
by (j, l, s) -> (j + s(M+1-j), l); standard.) c_d lies in H, off Gamma, so its
preimage of Gamma is empty and it is vacuously transverse: I_2(c_d) = 0.
By (a) (loop version), I_2(c) = 0 for any transverse loop c.

(The retraction homotopy is a free homotopy of loops; the loop version of (a)
uses the loop domain S^1 x [0,1] and C = empty, so transversality of the homotopy
is arranged by D2 with the endpoint maps already transverse.)

## (c) The parity function f on A minus Gamma

For p in A minus Gamma choose a transverse path from p to b (exists: A is path
connected and smooth paths suffice; use D2). Put f(p) = I_2(a) in Z/2.

**Well defined.** Let a, a' be two transverse paths from p to b. The concatenation
a . a'^{-1} (run a, then a' backwards) is a smooth loop (paths are constant near
their ends) transverse to gamma. Its crossings are those of a together with those of a'
(the join point is off Gamma). So I_2(a) + I_2(a') = I_2(loop) = 0 by (b).
(Program: `parity_is_well_defined_and_locally_constant`.)

**Locally constant.** Gamma is closed, so a point p has a ball B around it missing
Gamma. For p' in B, extend a path a from p by a straight segment in B from p' to p.
The segment misses Gamma, so f(p') = f(p) (the concatenated path is transverse; a
slight smoothing at the join, away from Gamma, changes nothing). So f is locally
constant, hence constant on each connected component of A minus Gamma.

**The high set.** f = 0 on H: H is path connected, contains b, and a path inside H
from p to b has no crossing. So H lies in one component, call it U_hi, and f(U_hi) = 0.

**Path to the high end.** If w: [0, inf) -> A is a smooth proper arc from p whose
j-coordinate goes to +inf, transverse to gamma, then from some time t0 on w stays in
H. The crossings of w are those of w|[0,t0], and w(t0) is joined to b inside H without
crossing. So f(p) = I_2(w|[0,t0]) = the parity of crossings of w. The same
holds for any transverse proper arc, so the claim "the components are
distinguished by the parity of I_2 of any proper arc from the point to the high end"
is f. Parity for the low end is f(p) + 1 (after (d)).

## (d) The low set has parity 1

Choose a regular value l0 of the map h = g_l: S^1 -> S^1 (D1). Let V be the vertical
line {l = l0}. V is transverse to Gamma at every point of Gamma on it:
the tangent of V is the j-direction, and gamma'(t) has nonzero l-component at each t
with g_l(t) = l0, since l0 is a regular value of g_l. By D4 the number of
points of Gamma on V is |h^{-1}(l0)| = deg(h) mod 2 = 1, since the degree is +-1.
(Program: `the_low_point_has_odd_parity`.)

Let a be the path from b' = (m-1, 0) to b = (M+1, 0): first along l from 0 to l0 inside
Lo (j = m-1, off Gamma), then along V from (m-1, l0) to (M+1, l0), then along l back to 0 at
height M+1 inside H. (Smooth the corners and make it constant near the ends.)
The first and last parts are off Gamma. The V-part crosses Gamma transversally at the
points of Gamma on V; their number is odd. So I_2(a) = 1, f(b') = 1, and f = 1 on the
connected set Lo (path connected, same argument as for H, using (c)).

So Lo lies in one component U_lo, and U_lo is different from U_hi
(f takes different values). **At least two components.**

## (e) At most two components, and the set of components

**Every component touches Gamma.** Let U be a component of A minus Gamma. A is
connected and U is open (A minus Gamma is open in a locally connected space). If
the closure of U missed Gamma, U would be closed in A minus Gamma and also in A
(closure of U in A is inside A minus Gamma, and is the union of U with limit points,
which lie in A minus Gamma, and a limit point of a component of a locally connected
space belongs to it). Then U is open and closed in A, so U = A, contradicting
Gamma nonempty. So the closure of U contains some x in Gamma.

**Two sides along Gamma.** Gamma is two-sided: the normal bundle of gamma in A is a
line bundle over S^1 in the oriented surface A, and it is trivial because the tangent
bundle of S^1 is trivial and oriented, so the normal bundle is oriented
(orientation of A = orientation of tangent plus orientation of normal) and an
oriented line bundle is trivial. Let nu be a smooth unit normal field along gamma
(the j-direction after fixing the sign by pushing the component at one point; any
smooth nonvanishing section works). For x = gamma(t), the chart D of D5 can be taken so
that its two sides are D+ = the side into which nu points and D-. For t' near t, the
charts overlap (D_t meets D_t' near the points of gamma between t and t'), and the "plus"
side of one meets the "plus" side of the other, because nu varies continuously.

**Define the side map.** For each component U and each t in S^1 with gamma(t) in the
closure of U: U is open and meets D_t minus Gamma, so it contains one of the two sides
(a side is connected, so it lies in one component, and U meets it, so equals the
component containing it). Define

- P(t) = the component containing the plus side of D_t,
- N(t) = the component containing the minus side of D_t.

By the overlap remark above, P and N are locally constant functions of t in the set of components
(a discrete set), hence constant, as S^1 is connected. Write U_P, U_N.
Every component U has gamma(t) in its closure for some t, so U contains a side of D_t,
so U is U_P or U_N. **At most two components.** With (d), exactly two:
U_hi and U_lo, and {U_P, U_N} = {U_hi, U_lo}. (Program: `at_most_two_components`
names the tubular chart and two-sidedness as sorries.)

**Conclusion (Jordan separation, smooth case).** A minus Gamma has exactly two components,
U_hi containing {j > M} and U_lo containing {j < m}. A point p is in U_hi iff
f(p) = 0, i.e. iff some (any) transverse path from p to b crosses Gamma an even number
of times. Nothing here used a Schoenflies or topological Jordan theorem.

## (f) The delta clause

Statement as given: a smooth curve delta disjoint from gamma and homotopic to it
lies in one component. This is **trivial and true without the homotopy hypothesis**:
delta is the continuous image of a connected space S^1 (or of an interval), disjoint
from Gamma, so it lies in a single component of A minus Gamma by the definition of
component. The homotopy hypothesis is not used. What the proof gives beyond this:

- f(delta) = I_2(path from delta(0) to b) is a well defined parity, and by (b),
  I_2(delta, gamma) = 0 for the closed curve itself, which says only that delta
  has no net crossing with gamma. That is consistent, not extra.
- A loop in A minus Gamma of degree +-1 exists in each component: the l-circles at heights
  M+1 (in U_hi) and m-1 (in U_lo). So both components contain essential curves.
  A given essential delta disjoint from gamma lies in U_hi or in U_lo, and which one
  is decided by f(delta(0)).

What T (smooth approximation of h43) must therefore preserve, in this route:
(1) the smooth curve is embedded (not only immersed) and of degree +-1, and
(2) the sets H and Lo (the ends) are as before: a curve C^0-close to the original
curve lying in the compact range |j| <= R keeps b and b' off it. Disjointness from
the image curve is **not** needed for the separation itself. It is needed only to say
in which component the approximating curve sits, and f answers that from the
crossing count with the approximating curve, with no use of the original.

## Corrected statement (what is true)

For a C-infinity embedded circle gamma in A of degree +-1: A minus Gamma has exactly two
components; they are distinguished by the parity of I_2 of any transverse path from the
point to the high end; they contain {j > max g_j} and {j < min g_j}. For any
curve delta (not necessarily smooth, not necessarily homotopic to gamma) disjoint from
Gamma, delta lies in one component.

The wording "paths ... to the ends" asks for arcs that are proper; in (c) only the
tail beyond the last crossing matters. The only change: "I_2 of a path to the low end" is
f(p) + 1 and not f(p).

## C^1

Not proved. Two places use smoothness of gamma: D2 (the transversality extension
theorem is proved in G&P for smooth Z, by a tubular neighbourhood and Sard
for the smooth submersion to the normal fibre) and D5 (a C^1 chart straightening gamma
exists by the inverse function theorem but is only C^1, and G&P's argument is
for smooth manifolds). Sard in dimension 1 holds for C^1, so (d) is fine as it
stands. A reduction I did not carry out: smooth gamma by a C^1 small embedding
gamma_eps (embeddings are open in C^1), apply the above to gamma_eps, and show
the components for gamma are the limits. That needs a stability argument and is not
claimed. **The C^1 case is a sorry, `smooth_approximation_of_a_C1_embedded_circle`
(not in the program).**

## What is left as joins (nothing shown by program)

1. D1 to D5 (quoted, not read).
2. The retraction of A onto the l-circle at height M+1, used in (b) (elementary; formula given).
3. Orientability and triviality of the normal bundle, (e). Written in words above.
   An alternative that avoids it: a closed curve embedded in A whose normal bundle was
   the Moebius band would give a one-sided curve; the argument "oriented plus oriented
   gives trivial normal" is what I rely on.
4. C^1 (not done).
