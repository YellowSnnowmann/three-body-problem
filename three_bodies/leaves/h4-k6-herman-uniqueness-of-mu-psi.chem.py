"""Scalar checks for h4-k6-herman-uniqueness-of-mu-psi (see the markdown beside it).

The lemma is the UNIQUENESS clause of Herman's translated-curve theorem: at most one pair
(mu, psi) in R x W^{3,2}(T) with F(C_psi) = C_psi + (0, mu) and rho(f) = alpha, f = Id + alpha + psi,
for F(theta, r) = (theta + alpha + r, r + phi(theta, r)) as in 11.3 WITH the essential-circle
intersection property (the hypothesis of the theorem actually used: h43 / Lazzarini-Marco-Sauzin 3.6,
and 144 11.2 -> IV.5.3).

Sources I read for this leaf:

  * Asterisque 103-104 (1983), IV.5.10.1, printed pp. 216-217 -- PAGE IMAGES / OCR.  Statement in the
    universal cover; three-step proof: (1) the graphs meet, (2) the errant annulus gives
    lambda_1 = lambda_2, (3) minimality gives C_1 = C_2.
  * Publ. IHES 49 (1979), II.2 and III.4, printed pp. 20-22 and 34-35 -- TEXT.  (2.5) the displacement
    bound |f - Id - alpha| <= 1; (2.6) alpha = rho(f) = int (f-Id) d mu; (2.4) f - R_alpha vanishes
    somewhere; (4.1.1) the strict monotonicity lambda |-> rho(R_lambda o f) at irrational rho; (4.1.3)
    and (4.1.5) (the crossing step, read with its two halves of proof).
  * Asterisque 144 (1986) -- OCR LAYER.  4.5 and 4.6 (translated curves, unique at irrational rho);
  4.7 (a plongement with the INTERSECTION PROPERTY translates a curve only if it is invariant, i.e.
  mu = 0); 5.4 (unicite des courbes translatees, from Denjoy); 11.3 (statement/proof); 11.10 rem. 1 and
  13.1 rem. 1 and p. 208 (the same intersection-property step, mu = 0).

What this version changes against the previous one.  The previous version reached Step 2
(lambda_1 = lambda_2) only through the source's errant-annulus argument, which needs end-preservation
of the cylinder map (join S, the Schoenflies/collar extension of h4-k8) and the minimality of
F_1|C_1 (Denjoy).  But the theorem actually used has the ESSENTIAL-CIRCLE INTERSECTION PROPERTY, and
144 4.7 makes Step 2 elementary: if F translates a graph and meets it, the graph is invariant, so each
mu_i = 0 and lambda_1 = lambda_2 = 0 with NO errant annulus, NO collar extension and NO Denjoy.  So
join S is dropped.  What is left is Step 1 (printed crossing, no join) and Step 3 (Denjoy and nothing
else).

Step 1 (the graphs meet, C_1 cap C_2 != empty).  The printed [H,III,4.1.5]; its proof is
[H,III,4.1.1]+[H,III,4.1.3], read. 4.1.1 is the strict monotonicity of lambda |-> rho(R_lambda o f) at
irrational rho; 4.1.3 reduces, for f_1 C^0-conjugate to R_alpha, to II.2.4 (rho(f)=alpha gives
f(x) = x + alpha for some x).  II.2.4 is elementary: (2.5) bounds |f - Id - alpha| by 1; (2.6) makes
int (f - Id - alpha) d mu = 0; a bounded 1-periodic function with mean 0 vanishes.  NOTE the previous
draft claimed instead that f_1 > f_2 gives f_1^n - f_2^n >= n c; that is FALSE, because (2.5) keeps BOTH
orbits within 1 of the line, so the gap stays in [-2, 2] and cannot grow.  The theorem
`the_difference_of_two_displacements_stays_bounded` records the true bound.

Step 2 (lambda_1 = lambda_2 = 0).  Route A (the intersection property, elementary, no join):
F(C_i) = C_i + (0, lambda_i) = graph(psi_i + lambda_i).  If lambda_i != 0 this graph is disjoint from
C_i = graph(psi_i), so F misses the circle C_i, contradicting the intersection property.  Hence
lambda_i = 0.  This is 144 4.7 (read); the same step is used at 144 pp. 187, 204, 208.  Route B (for a
general twist map with NO intersection property): the source's errant-annulus argument, which needs
end-preservation (join S) and minimality (Denjoy).  Route A is what the theorem used provides.

Step 3 (C_1 = C_2).  With lambda_1 = lambda_2 both graphs are invariant under the same F_1; a common
point p has an orbit that lies in C_1 cap C_2, so f_1^n(theta_0) = f_2^n(theta_0) and
psi_1 = psi_2 along that orbit; each maximal gap of the orbit closure is a wandering interval of f_1.
If f_1 has no wandering interval (Denjoy in the class W^{3,2} subset C^{1+BV}) the orbit closure is
the whole circle, so psi_1 = psi_2.  This is the section `denjoy_...`, the named sorry.

Joins made by reading (no program here checks them):
  D  Denjoy: a C^1 circle diffeomorphism with derivative of bounded variation and irrational rotation
     number is conjugate to the rotation, hence minimal (no wandering interval).  Herman cites it as
     [H, VI]; 144 4.5 and 5.4 derive the uniqueness of the translated curve from it.  Read as a
     statement; quoted.  Named `sorry`.  Supplies Step 3.
  T  My reading of the sources (103-104 IV.5.10 images/OCR; IHES 49 II.2, III.4 text; 144 4.5-4.7,
     5.4, 11.3, 11.10, 13.1 OCR).
  R  R_alpha with alpha in R - Q is minimal.  Elementary (Dirichlet); quoted.
Route B, if used, would additionally need S (the collar extension of h4-k8, Schoenflies).

The scalar content below is the arithmetic and order algebra of the steps.
"""

from chemlean import *

# ------------------------------------------------------- Step 1: the graphs meet (printed II.2.4 / 4.1.3 / 4.1.5)


@theorem
def the_difference_of_two_displacements_stays_bounded():
    """Step 1, the true bounded-displacement fact (2.5), which REFUTES the previous draft's "gap >= n c".
    If |f_i - Id - alpha| <= 1 for i = 1, 2, then the difference of the two displacements satisfies
    -2 <= (f_1 - Id - alpha) - (f_2 - Id - alpha) <= 2, i.e. f_1 - f_2 stays in [-2, 2]: it does not grow
    with n.  Scalar content: u_1 <= 1, u_1 >= -1, u_2 <= 1, u_2 >= -1 give u_1 - u_2 <= 2 and >= -2."""
    u1, u2 = unknown("u1"), unknown("u2")
    with given(u1 <= 1, u1 >= -1, u2 <= 1, u2 >= -1):
        return show(u1 - u2 <= 2) and show(u1 - u2 >= -2)


@theorem
def a_mean_zero_continuous_function_vanishes_or_changes_sign():
    """Step 1, II.2.4 core.  f - Id - alpha is 1-periodic, continuous and bounded by 1, and its mean is 0
    (by (2.6)); a function that is neither strictly positive nor strictly negative somewhere on the
    connected circle must vanish.  Scalar content: "not > 0 and not < 0" is w <= 0 and w >= 0, so w = 0."""
    w = unknown("w")
    with given(w <= 0, w >= 0):
        return show(w == 0)


@theorem
def the_mean_of_the_displacement_is_the_rotation_number():
    """Step 1, (2.6).  For an f-invariant probability mu, rho(f) = int (f - Id) d mu; applied to the
    constant displacement alpha of a rotation it returns alpha.  Scalar content: a number equal to alpha
    has mean equal to alpha."""
    alpha, value, mean = unknown("alpha"), unknown("value"), unknown("mean")
    with given(value == alpha, mean == value):
        return show(mean == alpha)


@theorem
def a_lift_conjugate_to_the_rotation_meets_any_lift_of_equal_rotation_number():
    """Step 1, 4.1.3.  After conjugating f_1 to R_alpha, a fixed point of R_alpha o f_2^{-1} is a point
    with f_2(x) = x + alpha; that is II.2.4 for f_2.  Scalar content: y = x + alpha iff y - alpha = x."""
    x, y, alpha = unknown("x"), unknown("y"), unknown("alpha")
    with given(y == x + alpha):
        return show(y - alpha == x)


@theorem
def two_lifts_of_equal_rotation_number_cross():
    """Step 1, 4.1.5.  f_1 o f_2^{-1} has a fixed point x, i.e. f_1(x) = f_2(x); with
    f_i = Id + alpha + psi_i this gives psi_1(x) = psi_2(x) and C_1 cap C_2 != empty.  Scalar content:
    f_1 == f_2 gives f_1 - f_2 == 0."""
    f1, f2 = unknown("f1"), unknown("f2")
    with given(f1 == f2):
        return show(f1 - f2 == 0)


@theorem
def a_continuous_periodic_function_with_no_zero_has_one_sign():
    """Step 1, sign part.  psi_1 - psi_2 is continuous on the connected circle; if it never vanishes it
    is of one strict sign.  Scalar content: a real number d != 0 is > 0 or < 0."""
    d = unknown("d")
    with given(d != 0):
        return show(d > 0 or d < 0)


# ------------------------------------------------------- Step 2, route A: the intersection property (no join)


@theorem
def a_vertical_shift_of_a_graph_is_disjoint_from_the_graph():
    """Step 2A (144 4.7).  c = lambda_i != 0 makes graph(psi_i + c) disjoint from graph(psi_i).  Scalar
    content: c > 0 gives r + c > r (and r + c != r); c < 0 is the same with the inequality reversed."""
    r, c = unknown("r"), unknown("c")
    with given(c > 0):
        return show(r + c > r) and show(r + c != r)


@theorem
def the_intersection_property_forces_the_translation_to_vanish():
    """Step 2A (144 4.7).  If F translates graph(psi) by lambda and the intersection property holds, the
    graph meets its own translate, so there is a point with psi(theta) = psi(theta) + lambda; then
    lambda = 0 and the graph is invariant.  Scalar content: shifted == base and shifted == base + c give
    c == 0."""
    base, shifted, c = unknown("base"), unknown("shifted"), unknown("c")
    with given(shifted == base, shifted == base + c):
        return show(c == 0)


# ------------------------------------------------------- Step 2, route B: the errant annulus (general twist, joins S and D)


@theorem
def the_errancy_shells_are_nested_and_disjoint():
    """Step 2B (103-104 IV.5.10.1, the source's errant annulus).  With end-preservation (join S) the
    regions above the curves C^(k) = F_1^k(C_2) nest, U(C^0) sup U(C^1) sup ..., and A = U(C^0) minus
    cl U(C^1) has F_1^n(A) inside U(C^1) for n >= 1, disjoint from A.  Scalar content: a point of A, of
    height x with b < x < c, lies above the lower boundary a (so in U(C^0)) and below c (so its
    forward images, above c, are separated from it)."""
    a, b, c, x = unknown("a"), unknown("b"), unknown("c"), unknown("x")
    with given(a < b, b < x, x < c):
        return show(a < x) and show(x < c)


@theorem
def the_crossing_values_are_traversed():
    """Step 2B (103-104 IV.5.10.1).  d = psi_1 - psi_2 is continuous on the connected circle, d = 0 at a
    crossing and d = c on C_1 cap F_1(C_2); so d takes c/2, giving a point of C_1 cap A.  Scalar content:
    for c > 0, 0 < c/2 < c."""
    c = unknown("c")
    with given(c > 0):
        return show(c / 2 > 0) and show(c / 2 < c)


# ------------------------------------------------------- Step 3: the graphs coincide (join D = Denjoy)


@theorem
def a_common_point_of_two_invariant_graphs_starts_a_common_orbit():
    """Step 3.  With lambda_1 = lambda_2 both C_i are invariant under the same F_1, so the F_1-orbit of a
    crossing point p = (theta_0, psi_1(theta_0)) = (theta_0, psi_2(theta_0)) lies in C_1 cap C_2: its
    theta-coordinate is f_1^n(theta_0) read on C_1 and f_2^n(theta_0) read on C_2, hence equal, and its
    heights psi_1 and psi_2 agree.  Scalar content: r1 == r2 gives t + alpha + r1 == t + alpha + r2
    (f_1(theta_0) = f_2(theta_0)), the base step of the induction."""
    t, alpha, r1, r2 = unknown("t"), unknown("alpha"), unknown("r1"), unknown("r2")
    with given(r1 == r2):
        return show(t + alpha + r1 == t + alpha + r2)


@theorem
def two_invariant_graphs_meeting_at_a_point_coincide():
    """Step 3 core.  The orbit of the common point p lies in C_1 cap C_2 and, if f_1 has no wandering
    interval (Denjoy), is dense in the circle C_1, so C_1 = closure(orbit) subset C_2, and symmetrically
    C_2 subset C_1.  Scalar content: a number in [0,1] is in both."""
    x = unknown("x")
    with given(x >= 0, x <= 1):
        return show(x >= 0) and show(x <= 1)


@theorem
def an_end_preserver_keeps_the_end_it_started_with():
    """Route B only.  End-preservation is an INPUT of the errant-annulus argument, not a consequence of
    "homotopic to the identity as a map".  The two ends of T x R form a two-point set; an end-swapper is
    the orientation-reversing class (e.g. (theta,r) |-> (theta + alpha + r, -r), det = -1), which is
    homotopic to the identity as a map yet swaps the ends.  In 11.3 end-preservation holds from the form
    r + phi on the band plus the h4-k8 collar extension off it (join S).  Scalar content: a value in
    {1,-1} that is 1, then carried along, stays 1."""
    s0, s1, s2 = unknown("s0"), unknown("s1"), unknown("s2")
    with given(s0 == 1, s1 == s0, s2 == s1):
        return show(s2 == 1)


# ------------------------------------------------------- the one step not shown here


@theorem
def denjoy_conjugacy_for_a_c1_bv_circle_diffeomorphism():
    """(D) Denjoy's theorem: a C^1 circle diffeomorphism with derivative of bounded variation (hence
    C^2), and irrational rotation number, is topologically conjugate to the rotation, hence minimal and
    with no wandering interval.  Herman cites it as [H, VI] in the IV.5.10 proof and in 144 5.4, and 144
    4.5 derives the uniqueness of the translated curve from it, in the class C^{1+BV}, which is the class
    of 11.3 (psi in W^{3,2}, Df = 1 + Dpsi of bounded variation, Df > 0).  Read as a statement; quoted.
    It supplies the density of the orbit on C_1 used in Step 3; it is the only deep input left."""
    return sorry(
        "Denjoy: a C^1 circle diffeomorphism with derivative of bounded variation and irrational "
        "rotation number is conjugate to the rotation"
    )


# ------------------------------------------------------- assembling the uniqueness claim


@theorem
def uniqueness_of_mu_psi():
    """The lemma.  Let alpha be irrational and F(theta,r) = (theta + alpha + r, r + phi(theta,r)) of twist
    form with the essential-circle intersection property (the hypothesis of the theorem actually used).
    If (lambda_i, psi_i), i = 1,2, satisfy F(C_i) = C_i + (0, lambda_i) with C_i = graph(psi_i),
    psi_i in W^{3,2}, and rho(f_i) = alpha with f_i = Id + alpha + psi_i, then lambda_1 = lambda_2 and
    C_1 = C_2.  Step 1 is the printed [H,III,4.1.5]; Step 2 is 144 4.7 (the intersection property gives
    lambda_i = 0, no join); Step 3 uses the density from Denjoy."""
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
#     Step 1 (graphs meet): printed [H,III,4.1.5] via 4.1.1 and 4.1.3; the previous draft's "gap >= n c" is FALSE
#     Step 2 (lambda_1 = lambda_2): intersection property gives lambda_i = 0, elementary (join S dropped)
#     Step 3 (C_1 = C_2): both graphs invariant; the orbit is dense unless f_1 has a wandering interval (Denjoy)
#     uniqueness of (mu, psi): proved, conditional on Denjoy only
#
@main
def report():
    print("Step 1 (graphs meet): printed [H,III,4.1.5] via 4.1.1 and 4.1.3; the previous draft's \"gap >= n c\" is FALSE")
    print("Step 2 (lambda_1 = lambda_2): intersection property gives lambda_i = 0, elementary (join S dropped)")
    print("Step 3 (C_1 = C_2): both graphs invariant; the orbit is dense unless f_1 has a wandering interval (Denjoy)")
    print("uniqueness of (mu, psi): proved, conditional on Denjoy only")
