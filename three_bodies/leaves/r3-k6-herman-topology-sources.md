# r3-k6-herman-topology-sources: the eight topological statements, against real texts

Round 3 leaf of k6-herman. Kind: textbook. It serves the join T of
[h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md), step (e), items 1, 3 and 6,
as set out in [r2-g4-annulus-topology](r2-g4-annulus-topology.md). Program:
[r3-k6-herman-topology-sources.chem.py](r3-k6-herman-topology-sources.chem.py).

**Verdict: proved-conditional.** Round 2 quoted eight statements (JCT, ARC, COV, IFT, WS, C1M, ST, CL) and read none.
Here each one is stated with its hypotheses, set beside a real text, and judged for need. Result:

- Seven of the eight are needed, and each now has an exact reference: JCT, ARC, IFT, WS, C1M and ST, and COV.
- **COV is no longer a quoted theorem.** Its hard half has a three-line proof in section 3, from unique path lifting.
- **CL is not needed.** It is dropped. (It served only the word "annulus", which h43 does not use.)
- **JCT as round 2 wrote it was not in the text.** Hatcher gives "two components". The claim "J is the frontier of
  each" is not in Hatcher. Section 2 derives it from his Prop. 2B.1(a) in six lines.
- **WS was three theorems.** It is split into smooth approximation, Sard, and the regular level and sublevel sets.
- **No Schoenflies theorem is used**, topological or smooth. In dimension two the two do not differ (section 9).
- No statement of r2-g4-annulus-topology was found false. No hypothesis had to be weakened or strengthened.

What the program checks is bookkeeping only (section 11). The textbook theorems stay named sorries.

## Joins by reading, and sources

Texts used, and what of each was actually read. "Read" means the text was on the screen, with the quoted words.

| Source | Obtained as | What was read | Not read |
| --- | --- | --- | --- |
| Hatcher, *Algebraic Topology* (CUP 2002), author's PDF | `pi.math.cornell.edu/~hatcher/AT/AT.pdf` | Prop. 2B.1 and the paragraph after it (p. 169), the induction in its proof (pp. 169-170), Thm 1.7 (p. 29), Prop. 1.18 (p. 37), Exercise 1.1.6 (p. 37), Prop. 1.30 and 1.33 (pp. 60, 61) | proofs of 1.7 beyond its first lines; the sequel of 2B.1 (Alexander sphere) |
| Milnor, *Topology from the Differentiable Viewpoint* (UVA Press 1965), scan from Edinburgh | `maths.ed.ac.uk/~v1ranick/papers/milnortop.pdf` (OCR text) | IFT (p. 4), Sard and Corollary (pp. 10-11), Lemmas 1, 3, 4 with proofs (pp. 11-13), Lemma 5 (p. 14), the Appendix on 1-manifolds (pp. 55-57) | proof of Sard (section 3), proof of IFT (sent to Apostol, Dieudonne) |
| Lee, *Introduction to Smooth Manifolds*, 2nd ed. (GTM 218, 2013) | copy at `cs.mcgill.ca/~akroit/math/topology/` | Thm 16.11 (p. 411) and its proof, Prop. 15.24, Prop. 16.6, Prop. 5.47, Cor. 5.14, Thm 6.10 (statement), Thm 6.24 (start of proof) | proofs of 6.10, 5.47 (an exercise there) |
| Hirsch, *Differential Topology* (GTM 33, 1976) | copy at `ebooks.karbust.me` | Ch. 2: strong topology, Thm 2.6 (p. 49); Ch. 4: Thm 5.2 (p. 110), Thm 6.1 (p. 113) | the proof of Thm 2.6, Ch. 9 on surfaces |
| Willard, *General Topology* (1970) | copy at `rexresearch1.com` | 27.1, 27.4-27.6 with proofs, 31.2 with proof, 31.6 | proof of 31.5 (Hahn-Mazurkiewicz) |
| Munkres, *Elementary Differential Topology*; Moise, *Geometric Topology in Dimensions 2 and 3*; Epstein 1966 | none | **not read.** Nothing rests on them. | all |

Joins that no program checks (each is in a section below):

1. Section 2: the hand derivation that J is the frontier of each component, from Hatcher 2B.1(a).
2. Section 3: the hand proof that a loop of degree k is homotopic to the standard loop of degree k, and that the
   degree is the integral of d lambda.
3. Section 4: that the open strip Z is a smooth surface in Milnor's sense (a subset of R^3), and that the lifted
   straight-line steps stay in Z.
4. Section 6: that a constant tolerance is a neighbourhood in Hirsch's strong topology.
5. Section 8: Lee's boundary orientation is the "outward normal first" of round 2.
6. All the point-set arguments of sections A to F of r2-g4-annulus-topology, which this leaf does not repeat.
   They use only the eight statements below.

## 0. The statement this serves

Z = T x (-2,2), or T x R, with omega = d lambda ^ d r. In h43 step (e) a smooth simple closed curve C is essential
(its lift runs from p to p + (k, 0), k not 0), F is a smooth embedding of the cylinder with F(C) cap C empty, and
alpha is a smooth 1-form near the curves with d alpha = a omega, a of one sign.

**Claim N** (what must come out). Let C' and D = F(C') be disjoint smooth simple closed curves in |r| <= 2, both of
degree +1, with D above C'. Then there is a compact connected smooth surface R in Z, with boundary exactly C' u D
and non-empty interior, lying in |r| <= 2, such that with the boundary orientation (outward normal first)
the boundary of R is C' - D as an oriented 1-cycle, and

    integral over R of d alpha = I(C') - I(D),     I(X) = integral of alpha over X, by growing lambda.

This is T(ii)(a, b', c) and T(iii) of round 2. With the other orientation of Z both sides change sign, giving
I(D) - I(C'), the form in the task. "The region between is an annulus" is true but is not used; see section 10.

Section 1 lists what each step of the proof of N rests on. The rest of this leaf is the eight items.

## 1. Where each item is used, and whether it is needed

The proof of N (round 2, sections A to F) has these steps and these uses.

| Step | Uses | Needed? |
| --- | --- | --- |
| F1 smoothing: signed distance, smooth g, regular value, level set | WS(a), WS(b), WS(c), C1M, ST, COV | yes |
| K collar of a smooth circle | IFT (alternatively Hirsch 5.2 or Lee 6.24) | yes, by hand or cited |
| A essential curve separates the ends | JCT (two parts), ARC, COV (lifts only) | yes |
| C three components, M connected, R | A and K, point-set only | no new item |
| B degree is plus or minus 1 | ST, COV | yes |
| D signs of the two boundary curves | ST | yes |
| E position | A | no new item |
| G the word "annulus" | JCT, CL | **no, dropped** |

Item by item:

| Item | Needed to conclude N? | Where |
| --- | --- | --- |
| JCT | yes | Lemma A step 3 (frontier is the whole curve) |
| ARC | yes | Lemma A step 1 (a properly embedded line missing C) |
| COV | yes, but only as path lifting plus a straight-line homotopy | A, B, F3, F4 |
| IFT | yes (also for WS(c), inside Milnor's proof) | K |
| WS | yes, three parts | F2, F3 |
| C1M | yes | F2 (the level set is a finite union of circles) |
| ST | yes | B, D, F3, and the last step of h43 |
| CL | **no** | G only |

## 2. JCT: Jordan curve theorem in S^2

**Statement used.** Let J be a subset of S^2 homeomorphic to S^1. Then
(a) S^2 minus J has exactly two components, both open, and
(b) J is the frontier of each of them.
(We use the sphere. A line gamma in Z lifts to a proper line g in R^2, and g with the point at infinity is such a J.
That g plus the point is homeomorphic to S^1 is the standard fact that a proper injective map R to R^2 is a closed
embedding, so it extends to S^1 to S^2. It is a hand join.)

**Source for (a).** Hatcher, Algebraic Topology, **Prop. 2B.1(b), p. 169**: for an embedding h : S^k to S^n with
k < n, the reduced homology of S^n minus h(S^k) is Z in degree n - k - 1 and 0 otherwise. With n = 2, k = 1 the
reduced H_0 is Z. His words after it: "A subspace of S^2 homeomorphic to S^1 separates S^2 into two complementary
components, or equivalently, path-components since open subsets of S^n are locally path-connected."
**Read.** Hatcher says one can use R^2 for S^2, since deleting a point from an open set of S^2 does not affect
connectedness. (That remark is the only passage on this. It is used in section G of round 2 only.)

**Source for (b): none in the text.** Hatcher's statement is only about the number of components. Round 2 wrote
"J is the boundary of each" as part of JCT. It is true, and follows from Hatcher's Prop. 2B.1(a):

> (a) For an embedding h : D^k to S^n, the reduced homology of S^n minus h(D^k) is 0 in every degree.

For k = 1, n = 2, i = 0 this says that **the complement in S^2 of a closed arc is connected** (and non-empty).

**Proof of (b) from (a).** Let U and V be the two components of S^2 minus J. Both are open, since S^2 is locally
connected. Each is closed in S^2 minus J, being a component. So the closure of U meets S^2 minus J only in U, and
the frontier of U lies in J. Suppose a point q of J is not in the frontier of U. The frontier is closed in J.
Choose an open arc W of J around q that misses it. Then A = J minus W is a closed arc, homeomorphic to [0,1], and
the frontier of U lies in A. Now U lies in S^2 minus A (U misses J). U is open. U is closed in S^2 minus A, because
its closure lies in U u frontier(U), which lies in U u A. U is non-empty. U is not all of S^2 minus A, because
V lies in S^2 minus A and misses U. So S^2 minus A is not connected. That contradicts (a). The same holds for V. QED

**Hypotheses checked.** A is an embedded arc: J minus an open arc of J is homeomorphic to a closed interval, since J
is homeomorphic to S^1. A is compact, so closed in S^2. Nothing else is used.

**Needed? Yes**, for step 3 of Lemma A: "the other component lies in the box, but its boundary is all of g_n plus
infinity". That uses (b). (It is the only place besides G.) The topological Jordan theorem is enough. A smooth
curve needs nothing more, and no Schoenflies theorem is used.

**Program:** sorries `jordan_curve_theorem_two_components` (2B.1(b)) and
`complement_of_an_arc_in_the_sphere_is_connected` (2B.1(a)). The six lines above are a hand join.

## 3. COV: degree and free homotopy of loops in T x R (shown from path lifting)

**Setting.** Z = T x R, T = R/Z, pi : R^2 to Z the quotient by Z acting by tau_j (the translation by (j, 0)). It is
a covering: it is the product of the covering R to T = R/Z and the identity of R, and a product of coverings is a
covering (hand join, evident from the evenly covered boxes). Z is path connected and locally path connected.

**Source.** Hatcher, **Prop. 1.30, p. 60** (homotopy lifting property: for a covering p, a homotopy f_t : Y to X and a
lift of f_0, there is a unique lifted homotopy); with Y a point this is unique path lifting. Also **Thm 1.7, p. 29**
(pi_1(S^1) is infinite cyclic). **Read** (statements). The proof of Prop. 1.30 is "property (c) in the proof of
Thm 1.7"; that proof was read only in its first lines.

**Definition.** For a loop gamma : [0,1] to Z, let g be a lift (it exists and is unique given g(0) = p, by 1.30).
Then pi(g(1)) = pi(g(0)), so g(1) = g(0) + (k, 0) for one integer k. The **degree** is k. It does not depend on the lift
chosen (a different lift is g + (j, 0), with the same difference). It is the integer of round 2.

**Facts, each with a proof from 1.30.**

- **(i) Degree is the integral of d lambda.** For a smooth loop, pi^*(d lambda) = d lambda~ on R^2. So the integral of
  d lambda along the loop is lambda~(g(1)) - lambda~(g(0)) = k, by the fundamental theorem of calculus (program
  `the_degree_of_a_lift_is_the_line_integral_of_d_lambda`).
- **(ii) A homotopy of loops keeps the degree.** Let gamma_t be a homotopy of loops (free, not based). Lift it by 1.30 with
  g_0 given. The lifts g_t(1) - g_t(0) = (k_t, 0) with k_t an integer and continuous in t, so it is constant. So
  freely homotopic loops have the same degree. This is the easy half of "freely homotopic iff the same degree".
- **(iii) The same degree implies freely homotopic.** Let gamma, eta be loops of degree k. First, slide the base points
  together: translate eta vertically and horizontally by the path from eta(0) to gamma(0) (Z is path connected; a
  free homotopy). So take both starting at p, with lifts g, h from p to p + (k, 0). Put

      H(s, t) = (1 - t) g(s) + t h(s)         in R^2.

  At s = 0: H = p. At s = 1: H = p + (k, 0) (program `the_straight_line_homotopy_keeps_both_ends_fixed`). A deck
  translation adds the same (j, 0) to g and h, hence to H (program
  `the_straight_line_homotopy_commutes_with_translation`). So pi o H is a well defined homotopy of loops from gamma to eta.
  This is the hard half. It does not use Exercise 1.1.6.
- **(iv) Degree 0 means null homotopic.** Take h to be the constant p (k = 0): the same formula, with end points p
  and p (program `degree_zero_means_the_lift_closes_up`). So essential (not null-homotopic) is the same as degree not 0.
- **(v) Homotopic to H_0.** The loop H_0 = {r = 0} has degree +1. By (iii) a loop of degree +1 is freely homotopic to it.

**Cross-check with Hatcher.** Exercise 1.1.6 (p. 37) says that [S^1, X], the free homotopy classes of loops, is in
bijection with the conjugacy classes of pi_1(X) when X is path connected. Z is homotopy equivalent to S^1 (Prop. 1.18,
p. 37, with the retraction to T x {0}), so pi_1(Z) = Z, which is abelian. So the classes are the integers. That agrees
with (ii) and (iii). It is an exercise there, not a theorem, so it is used only as a check.

**Needed? Yes**, but only the pieces (i) to (v), which need path lifting and nothing else. Round 2 listed COV as
a quoted theorem. It need not be.

**Hypotheses.** The loops in (iii) are continuous maps. For (iii) the two loops need not be simple or smooth. The
homotopy need not stay in the strip |r| < 2, but it stays in Z, which is all the use needs. (If a homotopy inside the
open strip T x (-2,2) were needed, it also exists: the straight line stays inside the convex strip R x (-2,2).)

**Program:** sorry `unique_path_and_homotopy_lifting_for_a_covering`; theorems for the arithmetic of (i), (ii), (iii), (iv).

## 4. IFT and the collar

**Statement used.** Milnor, **section 1, p. 4**: let f : U to R^k be smooth, U open in R^k. If df_x is nonsingular,
then f maps any sufficiently small open set U' around x diffeomorphically onto an open set f(U'). **Read** (statement).
Milnor gives Apostol p. 144 and Dieudonne p. 268 for the proof. **Not read.**

**Use.** Lemma K of round 2 (the collar of a smooth embedded circle C in Z): the map Phi(p, s) = p + s n(p), where n = J tau is
the rotated unit tangent, is a local diffeomorphism near C x {0} (its differential at s = 0 sends the basis to (tau, n),
a positive frame, by program `the_rotated_tangent_is_a_positive_normal` of round 2). By compactness and a sequence
argument it is injective on C x (-eps, eps). Here Z is flat, so p + s n(p) is read in a lift to R^2 and projected.

**Hypotheses checked.** IFT is for maps between open subsets of R^k. Phi is a map between surfaces. In charts
of C x R and of Z (the latter by pi), Phi is a map between open sets of R^2. So IFT applies. C must be a smooth
embedded circle, so that tau is smooth. The sequence argument uses that C is compact and Z is Hausdorff.

**A citation that replaces it.** Lee, **Thm 6.24** (p. 139), "every embedded submanifold of R^n has a tubular neighborhood",
whose proof begins with exactly this use of IFT (read, the first paragraph). Hirsch, **Ch. 4, Thm 5.2, p. 110**: a submanifold
M of V, with no boundary on either, has a tubular neighborhood in V (read, with its proof). Z embeds in R^3 by
(lambda, r) to (cos 2 pi lambda, sin 2 pi lambda, r), a smooth embedding as a closed subset, with the same smooth
structure. Then Lee's theorem gives a neighborhood of C in R^3, and one takes the normal line field of C in Z. The
hand collar is shorter, and rests on IFT only. Either is fine.

**Needed? Yes** (the collar gives the two sides of C, which is how r2 gets the three components and the signs).
**Program:** sorry `inverse_function_theorem_milnor`.

## 5. ARC: embedded arcs in connected open subsets

**Statement used.** Let W be a connected open subset of Z and a, b two distinct points of W. Then W contains an arc
(a subset homeomorphic to [0,1]) with end points a and b.

**Source.** Willard, General Topology, **Thm 27.5**: a connected, locally pathwise connected space is pathwise
connected (proof: the set of points reachable from a is open and closed). **Read in full.** Then **Cor. 31.6**: a
T2-space is pathwise connected iff it is arcwise connected. **Read**, with its one-line proof "by 31.5 and 31.2, every
path (its image) is arcwise connected". Thm 31.2, "Every Peano space is arcwise connected", was read with its
proof (chains of open connected sets of shrinking diameter). Thm 31.5 (Hahn-Mazurkiewicz) was **not read**.
Also a Willard remark that 31.2 "can easily be modified to show every open connected subset of a Peano space is arcwise
connected (31C.1)". Not needed here.

**Hypotheses checked.** W is open in Z, which is a manifold, so W is locally pathwise connected (each point has a
small open ball, which is path connected, inside W). W is Hausdorff. So 27.5 gives a path from a to b in W, and 31.6
gives an arc from a to b in W (the arc lies in the image of the path, so in W).

**Another source with a short proof**, found but read only as far as the statement and the outline: J. Brazas,
"Constructing arcs from paths using Zorn's lemma" (2021). Not used.

**Needed? Yes**, for step 1 of Lemma A, which turns the connectedness of W into an arc, hence a properly embedded line
of Z missing C. Polygonal paths would do too, since Z is flat, but then one must remove loops by hand. The citation is shorter.

**Program:** sorry `path_connected_open_sets_in_a_surface_and_arcs`.

## 6. WS: three theorems

Round 2's single "WS" was: smooth uniform approximation; Sard; regular level and sublevel sets. They come from
different texts, and have different hypotheses.

**Setting.** Milnor works with smooth manifolds that are subsets of R^k (so second countable). Z is one: the
embedding above. Z has no boundary, as a manifold.

**WS(a) Smooth approximation.** Hirsch, **Ch. 2, Thm 2.6, p. 49**: "Let M and N be C^s manifolds, 1 <= s <= infinity.
Then C^s(M,N) is dense in C^r_S(M,N), 0 <= r < s." Here the subscript S is the strong (fine, Whitney) topology; its basic
neighbourhoods are given by a locally finite family of charts, compact pieces K_i, and positive numbers eps_i.
**Read** (the statement and the definition of the topology (2) in section 2.1). The proof of 2.6 was **not read**.

*Hypothesis check.* We want, for f : Z to R continuous and delta > 0, a smooth g with |g - f| < delta/3 everywhere.
Take M = Z, N = R, s = infinity, r = 0. Choose a locally finite cover of Z by compact sets K_i inside chart
domains (Z is a manifold, so it exists). Let N' be the basic neighbourhood with all eps_i = delta/3 and the
identity chart of R. Every g in it satisfies |g - f| < delta/3 on each K_i, so on Z. By density N' holds a smooth g
(program `a_constant_tolerance_is_a_strong_neighbourhood_on_every_chart`). This is the whole use of the strong topology,
and it is a hand join. (Without it one would have only closeness on compact sets, and the level set could run off
to infinity, so that the strong topology matters here: F2 needs the closeness on all of Z.)

*Alternative.* On the cylinder f is 1-Lipschitz (a signed distance), and a convolution with a mollifier of radius
delta/3 is smooth and within delta/3 of f. That uses a different text (Evans, PDE, Appendix C) which was **not read**. It is not used.

**WS(b) Sard.** Milnor **p. 10** (the theorem for U open in R^m to R^n) and **p. 11, Corollary (A. B. Brown)**: the regular
values of a smooth map M to N are everywhere dense in N. **Read** (statements). Lee, **Thm 6.10** (Sard's theorem,
for smooth manifolds with countable basis): **read** (statement). Proof of Sard in Milnor section 3: **not read.**
*Hypothesis check.* The map is g : Z to R, and Z has a countable basis. The regular values are dense in R, so
there is one in (-delta/3, delta/3).

**WS(c) Regular level and sublevel sets.**
- Milnor **Lemma 1, p. 11**: for f : M to N smooth, dim M = m >= n = dim N, and y a regular value, f^{-1}(y) is a smooth
  manifold of dimension m - n. **Read, with its proof** (it uses IFT). With m = 2, n = 1: {g = c} is a smooth 1-manifold, and it is closed in Z.
  (Lee **Cor. 5.14**, p. 105: it is a properly embedded submanifold.)
- Milnor **Lemma 3, p. 12**: for M without boundary and g : M to R with 0 a regular value, {x : g(x) >= 0} is a smooth
  manifold with boundary g^{-1}(0). **Read** (statement; "the proof is just like the proof of Lemma 1"). Apply it to
  c - g to get {g <= c}, with boundary {g = c}. Lee **Prop. 5.47(a), p. 121**: a sublevel set of a regular value is a
  regular domain. **Read** (statement; the proof is an exercise there).

*Hypothesis check for F3 of round 2.* The set R^- = {g <= c, r >= -3} is not a sublevel set of one function. Take the open strip
T x (-4, 4) as M (no boundary). Near Sigma = {g = c} (inside |r| < 2) apply Lemma 3 to c - g. Near the circle r = -3,
where g < c, apply Lemma 3 to r + 3, whose regular value is 0. The two descriptions agree on the overlap and the pieces cover R^-.
So R^- is a smooth surface with boundary Sigma u H_(-3), as round 2 says. This is a hand join. The corner case does
not arise because g < c near r = -3 (round 2 gets this from g < c on {r < -2}).

**Needed? Yes**, all three, in F2 and F3.
**Program:** sorries `smooth_functions_are_dense_in_the_strong_topology`, `regular_values_are_dense_sard_brown`,
`regular_level_and_sublevel_sets`.

## 7. C1M: compact 1-manifolds

**Statement used.** A compact smooth 1-manifold without boundary is a finite disjoint union of circles.

**Source.** Milnor, **Appendix, p. 55** (Classifying 1-manifolds): "Any smooth, connected 1-dimensional manifold is
diffeomorphic either to the circle S^1 or to some interval of real numbers", where an interval is a connected subset of R,
finite or infinite, closed, open or half open; a footnote says that I can have boundary points only if M has
boundary points. The proof is by arc-length parametrizations (pp. 55-57). **Read**: the statement, the lemma on arc-length
parametrizations, and the proof of the lemma (pp. 55-56) and its start (p. 57). The last paragraph of the proof was skimmed.
Milnor states the compact case on p. 14, in the proof of Lemma 5: "the only compact 1-manifolds are finite disjoint
unions of circles and segments" (with boundary allowed).

**Derivation of the form used.** Let N be compact, boundaryless, of dimension 1. The components are open (a manifold is
locally connected) and disjoint, and they cover the compact N, so there are finitely many. Each is closed, so it is compact and
connected. By the theorem it is a circle or an interval. A compact interval is [a,b], which has boundary points, so it is not a
component of a boundaryless manifold. A circle remains. (The word "segment" in p. 14 is for manifolds with boundary.)

**Hypothesis check.** The level set Sigma = {g = c} of F2 is closed in Z and lies in the compact set {dist(., C) <= delta}.
So it is compact. It has no boundary (Lemma 1). So it is a finite union of circles.

**Needed? Yes.** F3 sums the degrees over the circles, and needs the sum to be finite and each term to be a circle.
**Program:** sorry `compact_one_manifolds_are_finite_unions_of_circles`.

## 8. ST: Stokes on a compact oriented surface with boundary

**Statement used.** Lee, **Thm 16.11, p. 411** (Stokes): let M be an oriented smooth n-manifold with boundary, and w a
compactly supported smooth (n-1)-form on M. Then the integral of dw over M is the integral of w over the boundary of M,
where the boundary has the induced orientation. **Read** (statement and the whole proof). Corollary 16.14: the integral
of a closed form over the boundary of a compact oriented manifold is 0.

**Orientation convention.** Lee **Prop. 15.24**: the boundary of an oriented manifold is orientable, and all outward-pointing
vector fields determine the same orientation, the induced (Stokes) orientation. **Read.** In its proof the orientation form of the
boundary is the restriction of (N inserted into the orientation form), with N outward. So a basis (v) of the boundary tangent
is positive exactly when (N, v) is positive in M: **outward normal first**, as in round 2.

*Check on the half plane* (program `lee_outward_normal_first_matches_the_orientation_used_in_r2`): on {y >= 0} with
omega = dx ^ dy the outward normal is (0, -1), and omega((0,-1), (1,0)) = 0 * 0 - (-1)(1) = +1, so the boundary
runs with growing x. Check of the formula (program `stokes_on_the_half_plane_for_a_dx`): d(a dx) = -a_y dx ^ dy,
so the integral over y >= 0 is the integral of a(x, 0) dx. No stray sign. This matches the side rule of round 2 (omega(n, tau)
with n = -outward).

**Hypotheses checked.** (1) R is compact, so every form on a neighbourhood of R has compact support on R. (2) R must be a smooth
manifold with boundary, with no corners. Round 2 builds R as the closure of M, equal near C' to
Phi(C' x [0, eps)) and near D to Phi(D x (-eps, 0]), so its boundary is C' u D with smooth sides. (3) Orientation:
R carries that of omega. (4) alpha is a smooth 1-form near R; its restriction is what is integrated.

**Positivity.** Lee **Prop. 16.6(c)** (p. 407): for a positively oriented orientation form, the integral is > 0. **Read.**
Used in the last step of h43: the integral of d alpha = a omega over R is at least m times the area of the non-empty open set M. It is
> 0, because |a| >= m > 0 on |r| <= 2 and a has one sign. (A form with a >= m is a positive multiple of the
orientation form omega, and then 16.6(c), plus linearity, give a positive integral. Hand join.)

**Needed? Yes.** B, D, F3, and the end of h43.
**Program:** sorry `stokes_theorem_on_an_oriented_manifold_with_boundary`.

## 9. The Schoenflies question

The task asks whether "smooth versus topological Schoenflies in dimension two" could silently break the argument.

- **Round 2 and this leaf use neither.** Lemma A uses only the Jordan curve theorem (with its frontier part). The three components
  and the surface R come from the collar. The smoothing goes through a level set. There is no appeal to "J bounds a disc".
- **In dimension two there is no gap anyway.** Hatcher says (p. 169, after Prop. 2B.1): "When n = 2 it is a classical theorem of Schoenflies
  that all embeddings S^1 to S^2 are equivalent." So the topological Schoenflies theorem holds for every Jordan
  curve, with no smoothness, and a smooth Jordan curve is a special case. That is a **quotation from a remark**: Hatcher gives no proof there.
  The reference he gives for higher dimension is Brown 1960 (generalized Schoenflies, for locally nicely embedded spheres), not read.
- **A smooth Schoenflies theorem** (a smooth Jordan curve bounds a smoothly embedded disc) is a different statement. It is true in dimension two,
  but **no text read here proves it**, and nothing here rests on it. Moise and Munkres, where it would be found, were not read.
  Round 1 used it. Round 2 removed it. This leaf does not bring it back.

## 10. CL, the word "annulus"

**Not needed.** It served T(ii)(b), "R is diffeomorphic to S^1 x [0,1]", which round 2 flagged as unused by h43. h43 needs only
T(ii)(b'): R is a compact connected oriented smooth surface with boundary C' u D and non-empty interior. The task text
says the region between C and F(C) "is an annulus". That is true (by the classification of surfaces), but the
step that uses it, Stokes with a sign, needs only (b'). **Recommendation for h43:** write "compact surface with boundary
C' u F(C')" and not "annulus". A one-sided check of the claim: the formula N holds for any such R, by section 8.

If the word is wanted, the classification of compact surfaces with boundary is in Hirsch (Ch. 9) and in Massey, **neither read**.
Hatcher's own statement of the classification (Chapter 1, section 1.2) is for closed surfaces, and so would not do. So it stays unchecked.

## 11. What the program checks

`uv run chemlean three_bodies/leaves/r3-k6-herman-topology-sources.chem.py`: 18 theorems, 10 resting on sorry, 3 on
assumptions, no errors. `--sorries` lists the ten sorries:

| Sorry | Text and number | Read? |
| --- | --- | --- |
| `jordan_curve_theorem_two_components` | Hatcher 2B.1(b), p. 169 | statement and paragraph read |
| `complement_of_an_arc_in_the_sphere_is_connected` | Hatcher 2B.1(a), p. 169 | statement, induction step read |
| `path_connected_open_sets_in_a_surface_and_arcs` | Willard 27.5, 31.6 | read; 31.5 not read |
| `unique_path_and_homotopy_lifting_for_a_covering` | Hatcher 1.30 (p. 60), 1.7 (p. 29) | statements |
| `inverse_function_theorem_milnor` | Milnor p. 4 | statement |
| `smooth_functions_are_dense_in_the_strong_topology` | Hirsch 2.2.6, p. 49 | statement, topology |
| `regular_values_are_dense_sard_brown` | Milnor pp. 10-11; Lee 6.10 | statements |
| `regular_level_and_sublevel_sets` | Milnor Lemma 1, 3 (pp. 11-12); Lee 5.47 | Lemma 1 with proof |
| `compact_one_manifolds_are_finite_unions_of_circles` | Milnor Appendix, p. 55 | statement and most of proof |
| `stokes_theorem_on_an_oriented_manifold_with_boundary` | Lee 16.11 (p. 411) | statement and proof |

The theorems that do run check these identities: the straight-line homotopy fixes both ends and commutes with
translation; degree 0 closes the lift; the degree equals the integral of d lambda; an integer in (-1, 1) is 0; the
orientation of Lee agrees with round 2 on the half plane; Stokes on the half plane has no stray sign; and a constant
closeness delta/3 plus a regular value within delta/3 gives 2 delta/3 < delta. They do not check any topology.

## 12. Ledger of what is read and what is not

| Round 2 item | Round 3 status | Rests on |
| --- | --- | --- |
| JCT | needed; split in (a), (b); (b) derived by hand | Hatcher 2B.1(a), (b) |
| ARC | needed | Willard 27.5, 31.6 |
| COV | needed in weak form; **shown** | Hatcher 1.30 (lifting) |
| IFT | needed | Milnor p. 4 (or Lee 6.24, Hirsch 4.5.2) |
| WS | needed; split in three | Hirsch 2.2.6; Milnor p. 11 Cor.; Milnor Lemma 1, 3 (Lee 5.47) |
| C1M | needed | Milnor Appendix p. 55 |
| ST | needed | Lee 16.11, Prop. 15.24, 16.6(c) |
| CL | **not needed, dropped** | none |
| (Schoenflies, topological or smooth) | not used | Hatcher's remark only; no text read proves smooth Schoenflies |

## 13. What to change in the other files

- r2-g4-annulus-topology, "Joins by reading, and sources": replace "none read" by the table above. Change JCT to "two
  components (Hatcher 2B.1(b)), and frontier (derived from 2B.1(a))". Drop COV as a sorry, and cite Hatcher 1.30.
  Drop CL. Split WS in three.
- h43 step (e): "T (textbook)" can read "rests on Hatcher 2B.1, Willard 31.6, Hatcher 1.30, Milnor (IFT, Sard, Lemmas 1 and 3, the
  1-manifold appendix), Hirsch 2.2.6 and Lee 16.11". In step 6, say "compact surface with boundary", not "annulus".
- No hypothesis of any of the eight needs to change.

## 14. What is still open

- The proofs of the textbook theorems were not read, as listed. Their statements were. The four most worth a second
  check are: Hatcher 2B.1 (the proof of (b), the Mayer-Vietoris step), Hirsch 2.2.6 (the strong topology, with
  non-compact Z), Milnor section 3 (Sard), and Willard 31.5.
- The hand joins in sections 2, 3, 4 and 6. Each is short and local. None needs more than the statement it follows.
- The point-set arguments of round 2, sections A to F, which this leaf takes as given. A sibling round 3 leaf
  (r3-k8-topology-essential-jordan-separates-cylinder) treats Lemma A again. It was not checked against this one.
