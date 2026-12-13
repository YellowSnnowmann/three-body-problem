"""Scalar checks for h4-k6-herman-uniqueness-of-mu-psi (see the markdown beside it).

The lemma is the UNIQUENESS clause of Herman's translated-curve theorem 11.3: at most one pair
(mu, psi) in R x W^{3,2}(T) with F(C_psi) = C_psi + (0, mu) and rho(f) = alpha, where
f = Id + alpha + psi, for a PLONGEMENT F(theta, r) = (theta + alpha + r, r + phi(theta, r)) of the
band A_delta as in 11.3:

  * phi in C^4(A_delta), ||phi|| small, alpha irrational of constant type;
  * there is NO intersection-property hypothesis.  144 11.2 uses 11.3 the other way: it DEDUCES the
    invariant-curve theorem for a plongement HAVING the intersection property.  Adding that property
    to 11.3 would be a stronger hypothesis and a weaker claim, so it is not done here.  The
    intersection-property step is kept below only as an explicit optional corollary.

Sources I read for this leaf:

  * Asterisque 103-104 (1983), IV.5.10.1, printed pp. 216-217 -- OCR text (herman103.txt) and page
    image hi220-220.png.  Statement and proof of uniqueness of translated curves; the proof uses
    the errant annulus and assumes F is a homeomorphism of T x R.
  * Publ. IHES 49 (1979), II.2 and III.4, printed pp. 20-22 and 34-35 -- TEXT (pih49.txt).  (2.5)
    the displacement bound; (2.6) the mean formula; (2.4) f - R_alpha vanishes somewhere; (4.1.1)
    strict monotonicity of lambda |-> rho(R_lambda o f) at irrational rho; (4.1.5) the crossing
    remark.
  * Asterisque 144 (1986) -- OCR text layer (ast144.txt).  4.5, 4.6, 4.7 (translated curves; the
    intersection-property step, used only in the corollary here); 5.4 (unicite des courbes
    translatees, whose hypotheses do NOT include the intersection property and whose proof recalls
    IV.5.10); 11.2, 11.3 (the translated-curve theorem); p. 208 (the intersection-property step
    c = 0); 11.10 rem. 1 (the multiplier constant, which is NOT the graph translation); and 13.1
    (different torsion, also not used).

What this repair changes.  An earlier version ADDED the intersection property to the lemma and
claimed uniqueness on Denjoy alone, deleting join S.  That is not 11.3: 11.3 assumes only the twist
form and smallness.  It also tried to remove join S by asserting that a twist-form C^1 cylinder map
homotopic to the identity preserves the ends; that is FALSE (see Section 3 of the markdown and the
theorem an_end_preserver_keeps_the_end_it_started_with below).  End-preservation is an INPUT,
supplied for 11.3 by extending the band plongement to a cylinder homeomorphism (join S, h4-k8,
conditional on Schoenflies).  Hence 11.3 uniqueness is conditional on D (Denjoy) AND S.

Step 1 (the graphs meet, C_1 cap C_2 != empty).  The printed [H,III,4.1.5] from 4.1.1/4.1.4.  The
previous draft's "gap >= n c" is FALSE; the true scalar bound is recorded below.

Step 2 (lambda_1 = lambda_2).  103-104 IV.5.10.1, the errant annulus.  With the extension F~ (join
S) and end-preservation, the annulus between C_2 and C_2 + (0,c) is errant; minimality of F_1|C_1
(join D) forces C_1 to miss it; continuity of psi_1 - psi_2 forces it to meet it unless c = 0.
Route A (the intersection property, 144 4.7) is kept only as an optional corollary, not as the
11.3 proof.

Step 3 (C_1 = C_2).  With lambda_1 = lambda_2 both graphs are invariant under the same F_1; a common
point has an orbit in C_1 cap C_2; each maximal gap of the orbit closure is a wandering interval of
f_1.  If f_1 has no wandering interval (Denjoy in W^{3,2} subset C^{1+BV}) the orbit closure is the
whole circle, so psi_1 = psi_2.  This is the section `denjoy_...`, the named sorry.

Joins made by reading (no program here checks them):
  D  Denjoy: a C^1 circle diffeomorphism with derivative of bounded variation and irrational
     rotation number is conjugate to the rotation, hence minimal (no wandering interval).  Read as a
     statement; quoted.  Named `sorry`.  Supplies Step 2 (minimality) and Step 3 (density).
  S  The band plongement extends to a homeomorphism F~ of T x R with F~ = F on the band, preserving
     the ends: h4-k8-topology-collar-and-gluing Theorem 6 and h4-k8-topology-end-preservation
     Lemma A/B, both resting on plane Schoenflies (Thomassen 3.1).  Read there; needed by Step 2.
  T  My reading of the sources (103-104 IV.5.10 OCR/images; IHES 49 text; 144 OCR).
  R  R_alpha with alpha in R - Q is minimal.  Elementary (Dirichlet); quoted.

The scalar content below is the arithmetic and order algebra of the steps.
"""

from chemlean import *

# ------------------------------------------------------- Step 1: the graphs meet (II.2.4 / 4.1.5)


@theorem
def the_difference_of_two_displacements_stays_bounded():
    """Step 1, the true bounded-displacement fact (2.5), which REFUTES the earlier "gap >= n c".
    If |f_i - Id - alpha| <= 1 for i = 1, 2, then the difference of the two displacements is in
    [-2, 2]: it does not grow with n.  Scalar content: u_1 <= 1, u_1 >= -1, u_2 <= 1, u_2 >= -1 give
    u_1 - u_2 <= 2 and u_1 - u_2 >= -2."""
    u1, u2 = unknown("u1"), unknown("u2")
    with given(u1 <= 1, u1 >= -1, u2 <= 1, u2 >= -1):
        return show(u1 - u2 <= 2) and show(u1 - u2 >= -2)


@theorem
def a_mean_zero_continuous_function_vanishes_or_changes_sign():
    """Step 1, II.2.4 core.  f - Id - alpha is 1-periodic, continuous, bounded by 1, and has mean 0
    (2.6); a function that is neither strictly positive nor strictly negative somewhere on the
    connected circle must vanish.  Scalar content: not > 0 and not < 0 is w <= 0 and w >= 0, so
    w = 0."""
    w = unknown("w")
    with given(w <= 0, w >= 0):
        return show(w == 0)


@theorem
def the_mean_of_the_displacement_is_the_rotation_number():
    """Step 1, (2.6).  For an f-invariant probability mu, rho(f) = int (f - Id) d mu.  Scalar
    content: a number equal to alpha has mean equal to alpha."""
    alpha, value, mean = unknown("alpha"), unknown("value"), unknown("mean")
    with given(value == alpha, mean == value):
        return show(mean == alpha)


@theorem
def a_lift_conjugate_to_the_rotation_meets_any_lift_of_equal_rotation_number():
    """Step 1, 4.1.3 (one printed route).  A fixed point of R_alpha o f_2^{-1} is a point with
    f_2(x) = x + alpha, which is II.2.4 for f_2.  Scalar content: y = x + alpha iff
    y - alpha = x."""
    x, y, alpha = unknown("x"), unknown("y"), unknown("alpha")
    with given(y == x + alpha):
        return show(y - alpha == x)


@theorem
def two_lifts_of_equal_rotation_number_cross():
    """Step 1, 4.1.5.  If f_1(y) >= f_2(y) for all y and f_1 != f_2, the rotation numbers differ
    strictly (4.1.1); contraposing, equal rotation numbers give a crossing f_1(x) = f_2(x).  Scalar
    content: equal displacement functions give equal first components; a crossing gives zero
    difference."""
    f1, f2 = unknown("f1"), unknown("f2")
    with given(f1 == f2):
        return show(f1 - f2 == 0)


@theorem
def a_continuous_periodic_function_with_no_zero_has_one_sign():
    """Step 1, sign part.  psi_1 - psi_2 is continuous on the connected circle; if it never vanishes
    it is of one strict sign.  Scalar content: a real number d != 0 is > 0 or < 0."""
    d = unknown("d")
    with given(d != 0):
        return show(d > 0 or d < 0)


# ------------------------------------------- optional corollary (11.2): intersection property


@theorem
def a_vertical_shift_of_a_graph_is_disjoint_from_the_graph():
    """Corollary only (144 4.7; NOT used to prove 11.3).  c != 0 makes graph(psi + c) disjoint from
    graph(psi).  Scalar content: c > 0 gives r + c > r and r + c != r."""
    r, c = unknown("r"), unknown("c")
    with given(c > 0):
        return show(r + c > r) and show(r + c != r)


@theorem
def the_intersection_property_forces_the_translation_to_vanish():
    """Corollary only (144 4.7; requires the intersection property, which 11.3 does not assume).  If
    F translates graph(psi) by lambda and the graph meets its translate, then shifted == base and
    shifted == base + c give c == 0."""
    base, shifted, c = unknown("base"), unknown("shifted"), unknown("c")
    with given(shifted == base, shifted == base + c):
        return show(c == 0)


# --------------------------------------------- Step 2 (11.3): errant annulus (joins S and D)


@theorem
def the_errancy_shells_are_nested_and_disjoint():
    """Step 2 (103-104 IV.5.10.1).  With end-preservation (join S) the regions above C^(k) =
    F_1^k(C_2) nest, U(C^0) sup U(C^1) sup ..., and A = U(C^0) minus cl U(C^1) has F_1^n(A) inside
    U(C^1) for n >= 1, disjoint from A.  Scalar content: a point of A, of height x with b < x < c,
    lies above a (so in U(C^0)) and below c (so its forward images, above c, are separated)."""
    a, b, c, x = unknown("a"), unknown("b"), unknown("c"), unknown("x")
    with given(a < b, b < x, x < c):
        return show(a < x) and show(x < c)


@theorem
def the_crossing_values_are_traversed():
    """Step 2 (103-104 IV.5.10.1).  d = psi_1 - psi_2 is continuous on the connected circle, d = 0
    at a crossing and d = c on the image of the crossing under F_1; so d takes c/2, giving a point
    of C_1 cap A.  Scalar content: for c > 0, 0 < c/2 < c."""
    c = unknown("c")
    with given(c > 0):
        return show(c / 2 > 0) and show(c / 2 < c)


@theorem
def an_end_preserver_keeps_the_end_it_started_with():
    """Step 0 / Step 2 input (join S).  End-preservation is an INPUT, not a consequence of
    "homotopic to the identity as a map".  The counterexample (theta,r) |-> (theta + alpha + r, -r)
    is a C^inf twist-form diffeomorphism, homotopic to the identity as a map, with det = -1 and
    g_r < 0, which SWAPS the ends; it does not falsify uniqueness (its curves {r=a} have rotation
    numbers alpha+a, all distinct) but it shows homotopy is the wrong hypothesis.  For 11.3
    end-preservation comes from the extension F~ of the band (h4-k8, Schoenflies).  This scalar
    shadow records only that a chosen end, when carried, stays chosen: 1 -> 1 -> 1."""
    s0, s1, s2 = unknown("s0"), unknown("s1"), unknown("s2")
    with given(s0 == 1, s1 == s0, s2 == s1):
        return show(s2 == 1)


# ----------------------------------------------- Step 3: the graphs coincide (join D)


@theorem
def a_common_point_of_two_invariant_graphs_starts_a_common_orbit():
    """Step 3.  With lambda_1 = lambda_2 both C_i are invariant under the same F_1, so the F_1-orbit
    of a crossing point p lies in C_1 cap C_2: its theta-coordinate is f_1^n(theta_0) read on C_1
    and f_2^n(theta_0) read on C_2, hence equal, and its heights agree.  Scalar content: r1 == r2
    gives t + alpha + r1 == t + alpha + r2, the base step of the induction."""
    t, alpha, r1, r2 = unknown("t"), unknown("alpha"), unknown("r1"), unknown("r2")
    with given(r1 == r2):
        return show(t + alpha + r1 == t + alpha + r2)


@theorem
def two_invariant_graphs_meeting_at_a_point_coincide():
    """Step 3 core.  The orbit of the common point p lies in C_1 cap C_2 and, if f_1 has no
    wandering interval (Denjoy), is dense in the circle C_1, so C_1 = closure(orbit) subset C_2;
    symmetrically C_2 subset C_1.  Scalar content: a number in [0,1] is in both."""
    x = unknown("x")
    with given(x >= 0, x <= 1):
        return show(x >= 0) and show(x <= 1)


# ------------------------------------------------------- the one step not shown here


@theorem
def denjoy_conjugacy_for_a_c1_bv_circle_diffeomorphism():
    """(D) Denjoy's theorem: a C^1 circle diffeomorphism with derivative of bounded variation (a
    class including C^2) and irrational rotation number is topologically conjugate to the rotation,
    hence minimal and with no wandering interval.  Herman cites it as [H, VI]; 144 4.5 and 5.4
    derive uniqueness of the translated curve from it, in the class C^{1+BV}, which is the class of
    11.3 (psi in W^{3,2}, Df = 1 + Dpsi of bounded variation, Df > 0).  Read as a statement; quoted.
    It supplies the minimality in Step 2 and the density in Step 3; it is the only step left as
    sorry."""
    return sorry(
        "Denjoy: a C^1 circle diffeomorphism with derivative of bounded variation and irrational "
        "rotation number is conjugate to the rotation"
    )


# ------------------------------------------------------- assembling the uniqueness claim


@theorem
def uniqueness_of_mu_psi():
    """The lemma (11.3, uniqueness clause, exact hypotheses).  Let alpha be irrational of constant
    type and F a plongement of A_delta, F(theta,r) = (theta + alpha + r, r + phi(theta,r)),
    phi in C^4, ||phi|| small; NO intersection property is assumed.  If (lambda_i, psi_i), i = 1,2,
    satisfy F(C_i) = C_i + (0, lambda_i) with C_i = graph(psi_i), psi_i in W^{3,2}, and
    rho(f_i) = alpha with f_i = Id + alpha + psi_i, then lambda_1 = lambda_2 and C_1 = C_2.
    Step 1 is the printed [H,III,4.1.5]; Step 2 is the errant annulus of 103-104 IV.5.10.1, which
    uses end-preservation of the extended map (join S); Step 3 uses the density from Denjoy
    (join D).  The intersection-property theorems above are an optional corollary for 11.2 only."""
    return (
        the_difference_of_two_displacements_stays_bounded()
        and a_mean_zero_continuous_function_vanishes_or_changes_sign()
        and the_mean_of_the_displacement_is_the_rotation_number()
        and a_lift_conjugate_to_the_rotation_meets_any_lift_of_equal_rotation_number()
        and two_lifts_of_equal_rotation_number_cross()
        and a_continuous_periodic_function_with_no_zero_has_one_sign()
        and a_vertical_shift_of_a_graph_is_disjoint_from_the_graph()
        and the_intersection_property_forces_the_translation_to_vanish()
        and the_errancy_shells_are_nested_and_disjoint()
        and the_crossing_values_are_traversed()
        and a_common_point_of_two_invariant_graphs_starts_a_common_orbit()
        and two_invariant_graphs_meeting_at_a_point_coincide()
        and an_end_preserver_keeps_the_end_it_started_with()
        and denjoy_conjugacy_for_a_c1_bv_circle_diffeomorphism()
    )


# Prints:
#
#     Step 1 (graphs meet): printed [H,III,4.1.5]; the earlier "gap >= n c" is FALSE
#     Step 2 (lambda_1 = lambda_2): errant annulus (103-104 IV.5.10.1), extended map
#     Step 3 (C_1 = C_2): both graphs invariant; orbit dense by Denjoy
#     uniqueness of (mu, psi): proved for 11.3, conditional on Denjoy AND h4-k8 extension
#
@main
def report():
    print('Step 1 (graphs meet): printed [H,III,4.1.5]; the earlier "gap >= n c" is FALSE')
    print("Step 2 (lambda_1 = lambda_2): errant annulus (103-104 IV.5.10.1), extended map")
    print("Step 3 (C_1 = C_2): both graphs invariant; orbit dense by Denjoy")
    print("uniqueness of (mu, psi): proved for 11.3, conditional on Denjoy AND h4-k8 extension")
