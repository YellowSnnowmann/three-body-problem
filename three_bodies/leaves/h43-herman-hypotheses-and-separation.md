# h43-herman-hypotheses-and-separation: Herman's theorem and the separating circle

Leaf of H43 in [LEAF_B.md](../../LEAF_B.md), kind textbook. It makes
precise [note 184](../notes/184-b-polar-band.md) section 4, last
paragraph. Program: [h43-herman-hypotheses-and-separation.totum.py](h43-herman-hypotheses-and-separation.totum.py).

**Verdict: proved, conditional on named joins** (adversarially rechecked: no false step found; the topology in step 3 and the Stokes step are textbook joins, not program checks). The theorem applies
as the note says, with one fix to the wording and two hypotheses that the
note leaves unsaid (E1, E2 below). Every step between the joins is
shown, by hand or by the totum file. The joins are listed next.

## Joins by reading, and sources

**Sources.**

- Lazzarini, Marco, Sauzin, arXiv:1507.02050, section 3.6: **read**; the start of
  section 3.7 (where they apply it) only skimmed (the PDF was fetched and its text extracted in this
  run). Only the statement and the three comments after it. Their proof
  that Herman's theorem applies to their own map was not studied.
- Herman, *Sur les courbes invariantes par les diffeomorphismes de
  l'anneau*, Asterisque 103-104 (1983), VII.11.3 and VII.11.11.A.1:
  **not read.** It is quoted only through the paper above. Nothing here
  rests on any claim of Herman beyond that statement.
- The proof of the theorem: **not read, not reproved.** It is the sorry S.
- Moser's twist theorem: **not read**, named only as the textbook counterpart.
  It needs a smoother map and is not used.
- [Note 184](../notes/184-b-polar-band.md) sections 3 and 4, and the leaf
  [h42](h42-exact-reduced-return.md): **read.**
- Leaves H41 and `h43-herman-normal-form`: **no markdown for either exists in
  this branch.** I read only the program `h43-herman-normal-form.totum.py`
  and note 184 section 3. So the facts H41 and the normal form must supply are
  stated below as N1 to N4, and checked against the note, not against a leaf.

**Joins no program checks.**

- **S.** Herman's theorem is true as stated in section 3.6 of the paper.
- **N1 to N4** (normal form, from note 184 sections 3 and 4): see section 2.
- **A.** The two-form has one sign on the working band (note 184, section 4).
- **E.** The return map is exact on loops of the graph (h42, with its join
  J3: the re-rotation angle has no winding on a longitude loop).
- **T.** Textbook topology: smooth approximation of a Jordan curve;
  the annulus between two disjoint essential curves; Stokes; the
  contraction mapping for the cylinder map. Since 2026-12-17 the first
  three are the named sorries of leaf
  [h42-area-density-and-crossing](h42-area-density-and-crossing.md),
  which the program calls (W1, W2).
- **W1.** h42's smoothing (its section 6) is stated for a Jordan curve in
  T x [-1, 1] of nonzero class and each eta-neighbourhood, 0 < eta < 1/4.
  Our C lies in |r| <= 1, and a curve within eta <= e of C is within e. A
  loop of the cylinder is essential exactly when its class in H_1 = Z is
  not 0 (pi_1 = Z is abelian). A curve elsewhere is carried into
  T x [-1, 1] by (lambda, r) -> (lambda, r/R), R >= max |r| on C, which
  keeps smoothness, simplicity, the class and open neighbourhoods.
- **W2.** The cylinder T x R is an open annulus. h42's annulus has the
  boundary chain +-(g - d) for two curves of one nonzero class (its
  section 5, step 2): here C' and F(C'), both oriented by growing theta.
  h42's Stokes step holds on any compact annulus of the graph M for the
  smooth one-form theta = alpha restricted to M, which is our alpha. Only
  that identity is taken from it; the zero and the sign are steps 4 to 6
  of section 3 (e), on E and A.
- **B1.** A map of R^2 that is one to one with a Lipschitz inverse, onto,
  continuous, and commutes with x -> x + e1 gives a homeomorphism of the
  cylinder T x R = R^2 / (x ~ x + e1). Used to put together the split of
  the contraction step (section 5, proof of (i)).

## 1. The theorem, stated exactly

Let A = T x R with T = R/Z, and A_delta = T x [-delta, delta].

> **Theorem (Herman; Lazzarini-Marco-Sauzin 3.6).** Let delta > 0, let
> gamma be real and let Gamma > 0 satisfy
> 0 < Gamma <= inf over q >= 1, p in Z of q |q gamma - p| (3.53).
> There are c1 > 0 and C2 >= 0 such that for every embedding
> F : A_delta -> A of the form
> F(theta, r) = (theta + gamma + r, r + phi(theta, r)),
> with phi in C^4(A_delta), which has the **essential circle intersection
> property**, and with
> max over 1 <= i+j <= 4 of the C^0 norm of d_r^i d_theta^j phi <= c1 Gamma^2 (3.54),
> there are psi in W^{3,2}(T) and a C^1 diffeomorphism f of the circle with
> rotation number gamma such that F(theta, psi(theta)) = (f(theta),
> psi(f(theta))), and the W^{3,2} norm of psi is at most
> C2 Gamma^{-1} times the maximum in (3.54) (3.55).
> If delta/Gamma >= 0.123, then c1 = 14 and C2 = 0.097 are suitable.

The paper's comment 1 defines the intersection property: every simple
essential curve C in A_delta (homotopic to {r = 0}) has F(C) meeting C.
Comment 2 gives (3.56): the C^0 norm of psi is at most the W^{3,2}
norm divided by 6 sqrt(210). That comment uses that f - gamma has a fixed
point, so psi vanishes somewhere.

Four things in the statement matter here.

1. The first component is **exactly** theta + gamma + r. Not a perturbation.
2. There is **no condition on the size of phi itself**, only on derivatives
   with 1 <= i+j <= 4. The image is only said to lie in A, and nothing says
   the image lies in any chart.
3. The intersection property is for curves in the **strip** A_delta, and F
   is defined only on the strip.
4. The conclusion is a graph over all of T, invariant under F. It is a
   W^{3,2} function, hence continuous. So the curve is a Jordan curve in A_delta
   *provided its values lie in [-delta, delta]*. This is not part of the
   conclusion as worded. Section 3 shows it from (3.55) and (3.56).

## 2. What H41, H42 and the normal form must supply

Let M be the invariant surface of H41 over the extended band, with the
cylinder coordinates x = (lambda, T) of note 184 section 3. Let f_h be its
base map, f_h(x) = F(x, h(x)), the return map restricted to M.

- **N1 (regularity and smallness).** In the chart (lambda, r), with
  r = lambda_+ - lambda - n - gamma_0, the map is
  (lambda, r) -> (lambda + gamma_0 + r mod 1, r + phi(lambda, r)) on |r| <= 1.
  The C^4 norm of phi on |r| <= 1, **including the C^0 norm**, tends to 0
  as p -> 0 (note 184 section 4, "The C^4 norm of phi tends to zero").
- **N2 (the chart).** The set |r| <= 2 of the chart lies in the **working
  band** of t, where the map is the true return and not the extension, and
  (lambda, T) -> (lambda, r) is a diffeomorphism of the part of the cylinder over
  it. This is the normal form leaf: slope of r in t is at least mu/p^3.
- **N3 (the number).** gamma_0 is the golden ratio modulo one, the root
  (sqrt 5 - 1)/2 of x^2 + x - 1.
- **N4 (where the circle sits).** The region |r| <= 1 lies in the band
  strictly between the two end nodes, near 5d and 2d of note 184 section 5.
  It is what H44 needs. Shown in the normal form leaf; used here only in
  the last line of section 5.

These are the four items. The note proves N1 to N4 in section 3 and the
start of section 4, by hand. None is checked by a program except the scalar
steps in the normal form file.

## 3. The hypotheses, one by one, on |r| <= 1

Take delta = 1.

**(a) The embedding, and the form of F.** By N1 the first component is exactly
theta + gamma_0 + r, since r was *defined* so. The map is an embedding of the
strip: it is the restriction of the cylinder map f_h, which is a
homeomorphism (H41: the lift of f_h minus the identity is bounded with
derivative of norm less than one; see (e) below), composed with
diffeomorphic charts (N2). The image lies in A because by N1 the image r + phi
is a real number. It lies in |r| <= 2 when |phi| <= 1, which N1 gives for
small p (step 3 of (e) below asks for 1/2 on |r| <= 3/2). This *C^0 smallness is needed by us, not by the theorem*: we use it to
stay in the chart and in the working band (N2). The note does not say this.
**Fix 1:** add "and |phi| <= 1/2" (on the chart) to the application.

**(b) Regularity.** The theorem asks phi in C^4. By N1 the C^4 norm of phi is
small; the note's own map has far more regularity (C^7 and C^8 in the
reduction), so the hypothesis holds with room. The change of variables from
T to r does not lose derivatives: dT/dr is of order p^3 and bounded above,
so by Faa di Bruno the C^4 norm of phi is bounded by a fixed power of
p^-1 times the C^5 error of H41 (the shown scalar steps in
`h43-herman-normal-form.totum.py`). Since that error is O(p^J) for every J
(note 184 section 3, last paragraph), the product tends to 0. This is
a read join (N1), not shown.

**(c) The Diophantine number.** gamma_0 has Gamma = 1/4 admissible. Proof, shown
in the program (`golden_constant_of_type_is_at_least_one_quarter`). Write
u = |gamma_0 - p/q|, v = |gamma' - p/q| with gamma' = -(1 + sqrt 5)/2 the
other root. The product u v q^2 = |p^2 + pq - q^2| is a positive integer
(gamma_0 is irrational), so at least 1. Also v <= u + sqrt 5 < u + 3. If
u >= 1/4 then q |q gamma_0 - p| = q^2 u >= 1/4. If u < 1/4 then v < 4 and
q^2 u >= 1/v > 1/4. So 1/4 <= inf q |q gamma_0 - p|. (The true infimum is
(3 - sqrt 5)/2, about 0.382, at q = 1, p = 1; so the number 1/4 is safe.)
The note's phrase "positive lower bound by its quadratic minimum polynomial"
is exactly this argument, now with the constant 1/4.

**(d) Closeness.** Take Gamma = 1/4 and delta = 1. Then delta/Gamma = 4 >= 0.123,
so c1 = 14 and C2 = 0.097 are suitable. The threshold is c1 Gamma^2 = 14/16 =
7/8 (program: `the_closeness_threshold_for_gamma_one_quarter`). By (b) the
derivatives of phi with 1 <= i+j <= 4 tend to 0, so are below 7/8 for p small.
This is the **smallness threshold**: an absolute constant, 7/8. No
dependence on p remains. The note did not state it.

**The graph is inside the strip.** (3.55) and (3.56) give
|psi|_C0 <= C2 c1 Gamma / (6 sqrt 210). Since sqrt 210 > 14 (because 196 < 210),
the factor C2 c1 / (6 sqrt 210) is below 1.358/84 < 0.0162. With Gamma <= 1/2
the sup norm of psi is below 0.0081 < delta. The program shows this
(`the_graph_lies_inside_the_strip`). This closes item 4 of section 1. It
also means the graph sits around r = 0, far from the strip edge.
In the paper, the same step is done for their map in section 3.7.

**(e) Intersection property: the real work.** The theorem needs: every
simple essential curve C in |r| <= 1 has F(C) meeting C. Suppose not.
The steps are these.

1. *Reduction to smooth curves.* If C is a Jordan curve with F(C) disjoint
   from C, then dist(C, F(C)) = D > 0 since both are compact. By uniform
   continuity of F choose e, e1 with e + e1 < D such that a curve within e
   of C has image within e1 of F(C). Then the program shows
   `a_small_neighbourhood_keeps_the_curves_apart`: D - e - e1 > 0, so
   any curve C' within e of C has F(C') disjoint from C'. By T, there is a
   smooth simple essential C' within e of C. **Caveat.** C' may leave
   |r| <= 1 if C touches the edge. It stays in |r| <= 3/2 for e <= 1/2,
   inside the chart of N2 (which covers |r| <= 2). The argument below
   needs only C' in |r| <= 3/2, so take e <= 1/2. Fix 2: the note says
   "every simple essential curve of a smaller band"; read it as
   "every simple essential curve in |r| <= 1, and the argument is done in
   |r| <= 3/2."
2. *The curve F(C') is essential and homologous to C'.* F lifts to the
   strip of R^2 with first component theta~ + gamma_0 + r, so a loop that
   winds once in theta has image that winds once. F is injective, so F(C')
   is simple. Both are oriented by growing theta.
3. *The region between them lies in the chart.* C' lies in |r| <= 3/2.
   Suppose |phi| <= 1/2 on |r| <= 3/2 (N1 is read to hold on the whole chart
   |r| <= 2, where the real map is used; Herman's F is only the part on
   |r| <= 1). Then F(C') lies in |r| <= 2. The sets {r > 2} and {r < -2} (in the
   target cylinder A = T x R, where r is global) are
   connected, miss both curves, and each contains one end of the cylinder. So
   each lies in the component of the complement of each curve that holds that
   end. The compact annulus R between C' and F(C') misses both end components,
   so R is inside |r| <= 2 (T, a join). The program checks only the margins
   (`a_curve_in_three_halves_with_small_phi_has_its_image_in_the_chart`,
   `the_two_curves_and_the_region_between_lie_in_the_chart`), not the topology.
4. *Exactness.* By E, applied to loops of M, the integral of alpha over
   F(C') equals the integral over C'. Here alpha is the primitive
   u.dq + rho V.dY of note 184 section 4, restricted to M. This is the
   statement of h42, last section. It rests on J3 (no winding of the
   re-rotation angle on the loop of lambda), which h42 says is not shown for
   every choice of g. **This is a join, and it is the one most likely to
   fail.**
5. *The density.* By A the restriction of d(alpha) to M is a(lambda, r)
   d lambda ^ d r with a of one sign, and |a| >= m > 0 on |r| <= 2. In
   (lambda, T), by note 184 section 4, the density at the approximate
   graph is 2 pi p^2 (1 + o(1)). On the exact graph, the extra terms
   come from the slope of h, which is O(p^J). The step from T to r
   multiplies by dT/dr > 0 of fixed sign (Omega_0' of fixed sign). This is
   read, not shown.
6. *Stokes gives the contradiction.* By T, R is a compact annulus
   with boundary C' and F(C'), and the integral of d(alpha) over R is plus or
   minus the difference of the two boundary integrals, which is 0 by step
   4. But R contains an open set (C' and F(C') are disjoint, so R has
   interior), so its area is positive, and the integral is at least m
   times that area, so nonzero (program: `a_positive_density_gives_...`).
   Contradiction. Hence F(C') meets C', and so the supposition fails:
   F(C) meets C for every simple essential Jordan C in |r| <= 1.

Note that the Jordan curve C of the theorem is only continuous, and only
in the strip; steps 1 and 3 deal with that.

**Conclusion of the check.** All five hypotheses of the theorem hold on
|r| <= 1, with delta = 1, Gamma = 1/4, c1 = 14, under N1 to N4, A and E.

## 4. The conclusion of the theorem: an essential invariant graph

By the theorem there is psi in W^{3,2}(T), a continuous function, with
C = {(theta, psi(theta))} invariant: F(C) = C. Since F(theta, psi(theta)) =
(f(theta), psi(f(theta))) and f is a circle homeomorphism (a diffeomorphism
of C^1 class), f maps T onto T, so F(C) = C exactly and not only into
itself. By section 3, "The graph is inside the strip", C lies in |r| <= 0.0081.

C is a Jordan curve (the graph of a continuous function over T) and is
**essential**: it meets every vertical line {theta = const} once, so it
is not null-homotopic in the cylinder; it is homotopic to {r = 0}.
In (lambda, T) coordinates, C is the image of this graph under the chart
diffeomorphism (N2), still an essential Jordan curve of the cylinder over
the working band, and it is invariant under f_h.

## 5. Separation on the extended cylinder

Let Z = T x R be the extended cylinder with coordinates x = (lambda, T)
and let f = f_h be the extended base map. The statement is this.

> **Separation.** (i) f is a homeomorphism of Z and preserves each end of
> Z. (ii) Z minus C has exactly two components U_- and U_+, where U_+ contains
> {T > T_1} and U_- contains {T < T_0} for numbers T_0 < T_1 depending only on
> where C lies. (iii) f(U_+) = U_+ and f(U_-) = U_-. (iv) So if x and f^n(x)
> (any n >= 0) lie in U_- and U_+ respectively, or the reverse, this is
> impossible.

**Proof of (i).** Note 184 section 3: the lift of f minus the identity is a
bounded function b, periodic in lambda, with derivative of norm less than
one (the Lipschitz constant k < 1). Then for a given y the map x -> y - b(x)
is a contraction of R^2, so id + b is a bijection with Lipschitz inverse
(Banach; textbook, `a_contraction_displacement_gives_an_invertible_map`. Since
2026-12-17 the program shows that id + b is one to one with inverse Lipschitz
constant 1/(1 - k) and commutes with lambda -> lambda + 1; that each point has a
preimage is the narrower sorry `each_point_has_a_preimage_by_the_banach_fixed_point`;
join B1 of the program puts them together).
It commutes with lambda -> lambda + 1, so descends to a homeomorphism
of Z. Moreover |b| <= B in the T component, for some B. Then T > c implies
T o f > c - B, and T < c implies T o f < c + B (program:
`a_bounded_displacement_does_not_move_the_ends`). So f sends neighbourhoods
of the end T -> +infinity into neighbourhoods of it, and likewise at the other
end. That is "the extended base map preserves both ends". The note's wording is
right, but it does **not** mean f preserves every level of T: only the base
before the exact error does that. **Fix 4.** The note says the base map "preserves
the two ends" and this is correct only in the sense of the bounded displacement
B, which is what is shown here.

The bound B is not small relative to the strip in general; it need not be.
Only the end behaviour matters for the topology, not the size of B.

**Proof of (ii).** C is an essential Jordan curve of Z, so by T
(Jordan-Schoenflies on the sphere Z plus two points) Z minus C has exactly two
components. Let T_0 < T_1 be the least and the greatest T over the points of
C (they exist as C is compact). The sets {T > T_1} and {T < T_0} are
connected, miss C, and are not in the same component: a path joining
them across in Z would give a path from one end to the other missing C, but
C separates the ends (it is essential, so the two ends lie in different
components). So the first lies in U_+ and the second in U_-, naming the components
by their end.

**Proof of (iii).** f is a homeomorphism with f(C) = C, so it permutes
the two components of Z minus C. It sends {T > T_1 + B} into {T > T_1}, which
is in U_+. So f(U_+) meets U_+, hence f(U_+) = U_+, and f(U_-) = U_-.

**(iv)** follows from (iii) by induction: f^n(U_+) = U_+.

**What H44 is given.** For H44 the circle is C, and the orbit of the
finite traverse starts below it (T near 2d, hence below T_0 by N4) and ends
above it (T near 5d, above T_1 by N4). By (iv) the orbit, which is an orbit of
the exact map f_h up to the error handled in note 184 section 5, cannot do
this. **What is not given:** H44 compares the *actual* map to f_h, and that
comparison is not made here. The orbit in H44 is an orbit of the actual
base map, which differs from f_h by O(p^4) after the exponentially decaying
envelope. This leaf gives the separation for f_h only.

**The two sides of the circle in r.** C lies in |r| <= 0.0081, so
T_0 and T_1 lie inside the T-window of |r| <= 0.0081 around T*; by N4 this
window is strictly inside the band (2d, 5d).

## 6. The statement that was asked for, and corrections

*What the note says*: Herman's theorem applies on |r| <= 1 and gives an
invariant essential graph, which blocks passage between the two sides of the
band, since the extended base map preserves the two ends.

*What is true, as proved above*: under N1 to N4, A, E and the theorem S,

1. the hypotheses of the theorem hold on |r| <= 1 with Gamma = 1/4,
   delta = 1, c1 = 14, C2 = 0.097, with the threshold on derivatives of order
   1 to 4 of phi being 7/8, not small;
2. the application needs also |phi| <= 1/2 on |r| <= 3/2 (our need,
   not the theorem's);
3. the graph is continuous (W^{3,2}), essential, invariant (F(C) = C), and
   inside |r| <= 0.0081;
4. the extended cylinder map is a homeomorphism that moves T by at most B, so
   C separates the two ends and f preserves each side.

**The note's wording that must change.**

- Fix 1 and 3: |phi| <= 1/2 on |r| <= 3/2 (C^0 smallness is a hypothesis of
  ours).
- Fix 2: the intersection property must be shown for curves in |r| <= 1
  and the Stokes argument done in |r| <= 3/2 (smoothing may leave the strip).
- Fix 4: "preserves the two ends" means bounded displacement, not
  preservation of levels of T.
- Not in the note and added: Gamma = 1/4 and the threshold 7/8; the graph is
  inside |r| <= 0.0081.
- Honest status: the *first component* of F being exactly theta + gamma + r
  holds only in the chart where r is defined by the next longitude. This is
  by construction (N1), and it is what makes the twist coefficient exactly one,
  not just near it.

## 7. What is left, listed as sorries

Run:

    uv run totum three_bodies/leaves/h43-herman-hypotheses-and-separation.totum.py
    uv run totum --sorries three_bodies/leaves/h43-herman-hypotheses-and-separation.totum.py

The first reports no false claim (it ends "not finished", because of the
sorries). The second lists five sorries (the summary line says "5 on sorry": the
theorems of this program that rest on them):

1. the fixed point of a contraction of R^2 (Banach, textbook): the onto half of
   the contraction mapping step, split on 2026-12-17 (one to one, the Lipschitz
   inverse and the turn are shown);
2. smooth approximation of an essential Jordan curve (textbook): since
   2026-12-17 this is h42-area-density-and-crossing's sorry at its line 114 (W1);
3. the annulus between two disjoint essential curves, and Stokes (textbook):
   h42's sorries at its lines 100 and 106 (W2);
4. **Herman's theorem itself** (S), proof not read.

Items 2 and 3 were sorries of this program until 2026-12-17. They were
the same textbook steps as h42's, so the program now calls h42's.

Joins that are not sorries in the file but are in the list at the top:
N1 to N4, A and E (the dynamical parts), each read in note 184 or h42, none
rechecked here. The sharpest is E, through J3 of h42, and A, the sign of the
density on the exact graph. I did not run `--sorries` on
`general_theorem.totum.py`; no file there was touched.

**Status.** *Proved, conditional* on S, N1 to N4, A, E and the textbook
items. *Not* "proved": S rests on a statement read second hand, and E and A
are hand estimates from notes 184 and h42 that no machine checks.
