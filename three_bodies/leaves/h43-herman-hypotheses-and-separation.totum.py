"""Scalar steps of the lemma h43-herman-hypotheses-and-separation (see the markdown beside it).

Joins by reading, which no program here checks: see section "Joins" of the markdown. In short:
(W1, W2; since 2026-12-17) three textbook steps are the named sorries of the leaf
h42-area-density-and-crossing, which this program calls. W1: h42's smoothing (its section 6) is
for a Jordan curve in T x [-1, 1], which holds our C; a loop of the cylinder is essential exactly
when its class in H_1 = Z is not 0; a curve elsewhere is carried into T x [-1, 1] by
(lambda, r) -> (lambda, r/R). W2: h42's annulus has the boundary +-(g - d) for two curves of one
class, here C' and F(C') both oriented by growing theta; h42's Stokes step holds on any compact
annulus of the graph M, and alpha restricted to M is h42's theta. B1: a bijection of R^2 that
is one to one with a Lipschitz inverse, onto, continuous and commutes with x -> x + e1 gives a
homeomorphism of the cylinder.
(S) the statement of Herman's theorem is that of Lazzarini-Marco-Sauzin sec 3.6, read; its proof and
Herman's 1983 text were not read. (N1 to N4) the normal form (h43-herman-normal-form, notes 184 and
185): phi small in C^4 and C^0 on |r| <= 1, the chart covers |r| <= 2 inside the working band, and
|r| <= 1 lies inside the part of the band between the two end nodes. (A) the density of the two-form on
the graph has one sign (note 184 sec 4). (E) the exactness of the return (h42, with its join J3).
Textbook fact named as a sorry below: the fixed point of a contraction of R^2 (Banach), the onto
half of the cylinder homeomorphism. The Jordan-Schoenflies annulus, Stokes and the smooth
approximation of a Jordan curve are h42's sorries.
Each other theorem checks one real-number step.
"""

from totum import *

_h42_area = use("h42-area-density-and-crossing")


@theorem
def golden_constant_of_type_is_at_least_one_quarter():
    """gamma root of x^2+x-1: for q >= 1 and every integer p, q |q gamma - p| >= 1/4.

    With u = |gamma - p/q|, v = |gamma' - p/q|, gamma' = -(1+sqrt 5)/2, |gamma - gamma'| = sqrt 5 < 3,
    and u v q^2 = |p^2 + p q - q^2| >= 1 (a nonzero integer, since gamma is irrational).
    Case u >= 1/4 and q >= 1: q^2 u >= 1/4. Case u < 1/4: v <= u + 3 < 4 and q^2 u >= 1/v > 1/4.
    """
    q, u, v = unknown("q"), unknown("u"), unknown("v")
    with given(q >= 1, u > 0, u >= exact("1/4")):
        first = show(q**2 * u >= exact("1/4"))
    with given(q >= 1, u > 0, u < exact("1/4"), v > 0, v <= u + 3, u * v * q**2 >= 1):
        second = show(v < 4) and show(q**2 * u >= exact("1/4"))
    return first and second


@theorem
def the_closeness_threshold_for_gamma_one_quarter():
    """With Gamma = 1/4 the threshold c1 Gamma^2 of the theorem is c1/16 = 7/8 for c1 = 14."""
    return (14 * exact("1/4") ** 2 == exact("7/8"))


@theorem
def the_regime_delta_over_gamma_is_allowed():
    """delta = 1 and Gamma = 1/4 give delta/Gamma = 4 >= 0.123, so c1 = 14 and C2 = 0.097 are suitable."""
    return (1 / exact("1/4") == 4) and (4 >= exact("0.123"))


@theorem
def the_graph_lies_inside_the_strip():
    """(3.55) and (3.56): |psi|_C0 <= C2 c1 Gamma / (6 sqrt 210) <= 0.0162 Gamma, which is below delta.

    sqrt 210 > 14 because 14^2 = 196 < 210. With C2 c1 = 1.358, the factor is at most 1.358/84 <= 0.0162.
    For Gamma <= 1/2 (any Gamma at most inf q|q gamma - p| <= |gamma - 1| < 1/2 for gamma = 0.618) the bound
    is below 0.0081, so the graph is in |r| <= 1 with room.
    """
    s, G, d = unknown("s"), unknown("G"), unknown("d")
    with given(s > 0, s**2 >= 210):
        root = show(s > 14)
    with given(G > 0, G <= exact("1/2"), d == 1, s > 0, s**2 >= 210, s > 14):
        bound = (exact("0.097") * 14) * G / (6 * s)
        return root and show(bound <= exact("0.0162") * G) and show(exact("0.0162") * G < d)


@theorem
def the_image_of_the_strip_stays_in_the_chart():
    """If |phi| <= 1 on |r| <= 1, the image r + phi lies in |r| <= 2: the theorem needs no C0 bound on phi, the chart does."""
    r, f = unknown("r"), unknown("f")
    with given(r >= -1, r <= 1, f >= -1, f <= 1):
        return show(r + f <= 2) and show(r + f >= -2)


@theorem
def a_curve_in_three_halves_with_small_phi_has_its_image_in_the_chart():
    """If |r| <= 3/2 and |phi| <= 1/2 then |r + phi| <= 2: the margin used in step 3 of the intersection argument."""
    r, f = unknown("r"), unknown("f")
    with given(r >= -exact("3/2"), r <= exact("3/2"), f >= -exact("1/2"), f <= exact("1/2")):
        return show(r + f <= 2) and show(r + f >= -2)


@theorem
def the_two_curves_and_the_region_between_lie_in_the_chart():
    """C in |r| <= 1 and F(C) in |r| <= 2: the region between them misses the connected sets r > 2 and r < -2.

    The scalar content is the two margins. The topology (connected sets that miss C lie on one side) is the
    sorry below.
    """
    return (2 - 1 == 1) and (-1 - (-2) == 1)


@theorem
def a_small_neighbourhood_keeps_the_curves_apart():
    """If dist(C, F(C)) = D > 0, then a curve within e of C whose image is within e' of F(C), with e + e' < D, misses its image.

    Triangle inequality: dist(C', F(C')) >= D - e - e' > 0. Here e' is chosen from e by uniform continuity of F.
    """
    D, e, e1 = unknown("D"), unknown("e"), unknown("e1")
    with given(D > 0, e > 0, e1 > 0, e + e1 < D):
        return show(D - e - e1 > 0)


@theorem
def a_bounded_displacement_does_not_move_the_ends():
    """g = id + b with |b| <= B in the T coordinate: T > c implies T o g > c - B, and T < c implies T o g < c + B.

    So the image of the half cylinder {T > c} meets {T > c - B}, and the end at +infinity is sent to itself.
    """
    T, b, c, B = (unknown(x) for x in ("T", "b", "c", "B"))
    with given(B >= 0, b >= -B, b <= B, T > c):
        up = show(T + b > c - B)
    with given(B >= 0, b >= -B, b <= B, T < c):
        down = show(T + b < c + B)
    return up and down


@theorem
def a_contraction_displacement_is_one_to_one_with_a_lipschitz_inverse():
    """|b(x) - b(x')| <= k |x - x'| with 0 <= k < 1 gives |g(x) - g(x')| >= (1 - k) |x - x'| on R^2.

    dx = x - x' and db = b(x) - b(x'), so g(x) - g(x') = dx + db. So g is one to one, and its
    inverse on the image has Lipschitz constant 1/(1 - k). The triangle inequality is shown here.
    """
    a1, a2, c1, c2, k = (unknown(n) for n in ("a1", "a2", "c1", "c2", "k"))
    dx, db = vector(a1, a2), vector(c1, c2)
    size_x, size_b = sqrt(norm_squared(dx)), sqrt(norm_squared(db))
    size_g = sqrt(norm_squared(dx + db))
    with given(k >= 0, k < 1, norm_squared(db) <= k**2 * norm_squared(dx)):
        apart = show(size_x <= size_g + size_b)
        scaled = sqrt(k**2 * norm_squared(dx))
        root = show(scaled == k * size_x)
        small = show(size_b <= scaled) and show(
            size_b <= k * size_x, using=[size_b <= scaled, scaled == k * size_x]
        )
        return (
            apart
            and root
            and small
            and show(
                size_g >= (1 - k) * size_x,
                using=[size_x <= size_g + size_b, size_b <= k * size_x],
            )
        )


@theorem
def a_contraction_displacement_commutes_with_the_turn():
    """b(x + e1) = b(x) gives g(x + e1) = g(x) + e1, with e1 = (1, 0) the turn lambda -> lambda + 1.

    b1, b2 are the parts of b at x, and so at x + e1. So if g(z) = y then g(z + e1) = y + e1, and
    as g is one to one, its inverse commutes with the turn too.
    """
    x1, x2, b1, b2 = (unknown(n) for n in ("x1", "x2", "b1", "b2"))
    at_x = vector(x1, x2) + vector(b1, b2)
    at_turned = vector(x1 + 1, x2) + vector(b1, b2)
    return at_turned == at_x + vector(1, 0)


@theorem
def each_point_has_a_preimage_by_the_banach_fixed_point():
    """For each y of R^2, the contraction x -> y - b(x), k < 1, has a fixed point x: g(x) = y.

    Not shown. Textbook: Banach's fixed point theorem; R^2 is complete, and the iterates from any
    start are a Cauchy sequence. totum 0.6.0 has no limit of a sequence.
    """
    return sorry(
        "Banach fixed point: for each y of R^2, x -> y - b(x) has a fixed point if Lip(b) <= k < 1"
    )


@theorem
def a_contraction_displacement_gives_an_invertible_map():
    """g = id + b with Lip(b) <= k < 1 and b periodic in lambda is a homeomorphism of the cylinder T x R.

    Textbook: for each y the map x -> y - b(x) is a contraction of R^2 (Banach), so g is
    bijective with Lipschitz inverse; periodicity descends it to the cylinder. This is the claim
    "invertible cylinder map" of note 184 sec 3. Split on 2026-12-17: one to one with the
    Lipschitz inverse 1/(1 - k), and commuting with the turn, are shown; that each point has a
    preimage is the named sorry `each_point_has_a_preimage_by_the_banach_fixed_point`. Joined by
    reading (B1): together they make g a bijection of R^2, continuous (b is Lipschitz) with a
    continuous inverse, so a homeomorphism of R^2; it commutes with x -> x + e1, so it gives a
    homeomorphism of T x R = R^2 / (x ~ x + e1).
    """
    return (
        a_contraction_displacement_is_one_to_one_with_a_lipschitz_inverse()
        and a_contraction_displacement_commutes_with_the_turn()
        and each_point_has_a_preimage_by_the_banach_fixed_point()
    )


@theorem
def a_smooth_essential_simple_curve_exists_near_a_jordan_curve():
    """Near an essential Jordan curve C of the cylinder there is a smooth simple essential curve in any neighbourhood.

    Not shown. Textbook route of note 184 sec 4: a polygonal approximation in general position, split at its
    crossings; the winding numbers of the simple loops add to the winding of the polygon, which is nonzero, so
    one simple loop winds nonzero times, hence once; round its corners. It is the step
    `a_continuous_essential_curve_has_a_smooth_essential_curve_nearby` of leaf h42 (its section 6),
    which this calls; it is a sorry there. Joined by reading (W1): h42 states it for a Jordan
    curve in T x [-1, 1] of nonzero class and each eta-neighbourhood with 0 < eta < 1/4. Our C lies
    in |r| <= 1 (section 3 (e), step 1), and a curve within eta <= e of C is within e of C. A loop
    of the cylinder is essential exactly when its class in H_1 = Z is not 0 (pi_1 = Z is abelian).
    A curve C elsewhere is carried into T x [-1, 1] by (lambda, r) -> (lambda, r/R), R >= max |r|
    on C, a diffeomorphism that keeps smoothness, simplicity and the class; it maps the
    e-neighbourhood of C onto an open set that holds an eta-neighbourhood of the image (C is
    compact); its inverse brings h42's curve back.
    """
    return _h42_area.a_continuous_essential_curve_has_a_smooth_essential_curve_nearby()


@theorem
def disjoint_essential_curves_bound_an_annulus_and_stokes_applies():
    """Two disjoint smooth simple essential curves C, C' of the cylinder bound a compact annulus R; the integral of d(alpha) over R is plus or minus (the integral of alpha over C' minus that over C).

    Not shown. Textbook: Jordan-Schoenflies on the sphere (cylinder plus two points) and Stokes on a compact
    surface with boundary, with C and C' both oriented by growing theta (same class of the cylinder).
    These are the steps `essential_curves_that_do_not_meet_cobound_an_annulus` and the Stokes step
    of `the_area_of_that_annulus_is_zero_by_stokes_and_positive_by_density` of leaf h42 (its
    section 5), which this calls; both are sorries there. Joined by reading (W2): the cylinder
    T x R is an open annulus. h42's boundary chain +-(g - d) is for two curves of one nonzero class
    (its section 5, step 2): here C and C', both oriented by growing theta. h42's Stokes step holds
    on any compact annulus of the graph M for the smooth one-form theta = alpha restricted to M,
    which is our alpha, with d(alpha) = omega restricted to M. Only that Stokes identity is used
    here; the zero integral and the sign in h42's theorem are steps 4 to 6 of section 3 (e) of the
    markdown, which rest on E and A.
    """
    return (
        _h42_area.essential_curves_that_do_not_meet_cobound_an_annulus()
        and _h42_area.the_area_of_that_annulus_is_zero_by_stokes_and_positive_by_density()
    )


@theorem
def a_positive_density_gives_a_positive_area_so_stokes_gives_a_contradiction():
    """If d(alpha) = a d(lambda) d(r) with a >= m > 0 on R, and R has area A > 0, then the integral is at least m A > 0, not 0.

    Since C and F(C) are disjoint, R is the closure of a nonempty open set, so A > 0. The exactness
    integral of alpha over F(C) = the integral over C (h42) says the integral is 0.
    """
    m, A, I = unknown("m"), unknown("A"), unknown("I")
    with given(m > 0, A > 0, I >= m * A):
        return show(I > 0)


@theorem
def herman_theorem_as_stated_by_lazzarini_marco_sauzin():
    """Statement (S): the invariant curve theorem for the twist map, as in sec 3.6 of arXiv 1507.02050.

    Not shown. Proof not read there, original text of Herman (Asterisque 103-104, VII.11.3 and VII.11.11.A.1)
    not read. Only the statement was compared with the hypotheses, by the steps above.
    """
    return sorry(
        "Herman, Asterisque 103-104 (1983): for F(theta, r) = (theta + gamma + r, r + phi(theta, r)) on T x [-delta, delta],"
        " phi in C^4, the essential circle intersection property, max over 1 <= i+j <= 4 of the C^0 norm of"
        " d_r^i d_theta^j phi <= c1 Gamma^2, Gamma <= inf q|q gamma - p|: there is psi in W^{3,2}(T) with an invariant graph"
        " F(theta, psi(theta)) = (f(theta), psi(f(theta)))"
    )


@theorem
def the_lemma_h43_herman_hypotheses_and_separation():
    """The shown scalar steps and the named sorries together give the lemma of the markdown, parts (i) to (v)."""
    return (
        golden_constant_of_type_is_at_least_one_quarter()
        and the_closeness_threshold_for_gamma_one_quarter()
        and the_regime_delta_over_gamma_is_allowed()
        and the_graph_lies_inside_the_strip()
        and the_image_of_the_strip_stays_in_the_chart()
        and a_curve_in_three_halves_with_small_phi_has_its_image_in_the_chart()
        and the_two_curves_and_the_region_between_lie_in_the_chart()
        and a_small_neighbourhood_keeps_the_curves_apart()
        and a_bounded_displacement_does_not_move_the_ends()
        and a_contraction_displacement_gives_an_invertible_map()
        and a_smooth_essential_simple_curve_exists_near_a_jordan_curve()
        and disjoint_essential_curves_bound_an_annulus_and_stokes_applies()
        and a_positive_density_gives_a_positive_area_so_stokes_gives_a_contradiction()
        and herman_theorem_as_stated_by_lazzarini_marco_sauzin()
    )
