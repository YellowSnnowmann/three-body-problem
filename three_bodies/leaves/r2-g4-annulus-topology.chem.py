"""Scalar and bookkeeping steps of the lemma r2-g4-annulus-topology (see the markdown beside it).

Round 2, second attack. The topology is now reduced to smaller textbook statements than in the first
attempt: the Jordan curve theorem (not Schoenflies), arcs in open sets, the degree of loops on the cylinder,
the inverse function theorem (for the collar, which is built by hand), smooth approximation with Sard and
the regular value theorem, compact 1-manifolds, Stokes, and (only for the word "annulus", which h43 does not
use) the classification of surfaces. Each is a sorry below. None was read in this round.

Joins by reading, which no program here checks: those sorries, and the point-set arguments of the markdown
(sections A to G) that turn pictures into the integers and inequalities checked here.

Orientation of the cylinder Z = T x R: omega = d lambda ^ d r, so omega(u, v) = u_lambda v_r - u_r v_lambda.
Boundary orientation: outward normal first. J rotates (a, b) to (-b, a).
"""

from chemlean import *

# ---------------------------------------------------------------- section A: separation of the ends


@theorem
def a_point_is_left_of_far_translates_and_right_of_far_back_ones():
    """Strip argument. gamma_n lies in |lambda - n| <= K. The point p has lambda = x.

    For n > x + K, p is in the far-left half plane lambda < n - K of gamma_n; for n < x - K, in the far-right one.
    So the set of n with p in Right_n is non-empty and bounded above, and has a largest element m.
    """
    x, n, K = unknown("x"), unknown("n"), unknown("K")
    with given(K >= 0, n > x + K):
        left = show(x < n - K)
    with given(K >= 0, n < x - K):
        return left and show(x > n + K)


@theorem
def the_translate_of_p_by_the_degree_is_right_of_gamma_m_plus_one():
    """p + k lies in Right_(m + k), and Right_(m + k) is inside Right_(m + 1) when m + k >= m + 1, that is k >= 1."""
    m, k = unknown("m"), unknown("k")
    with given(k >= 1):
        return show(m + k >= m + 1)


# ---------------------------------------------------------------- the collar and the side rule


@theorem
def the_rotated_tangent_is_a_positive_normal():
    """tau = (a, b) unit, n = J tau = (-b, a). Then omega(tau, n) = a^2 + b^2 = 1 and omega(n, tau) = -1.

    So the frame (tau, n) is positive, and the collar map (p, s) -> p + s n(p) has invertible differential at s = 0.
    """
    a, b = unknown("a"), unknown("b")
    with given(a**2 + b**2 == 1):
        return show(a * a - b * (-b) == 1) and show((-b) * b - a * a == -1)


@theorem
def a_region_on_the_plus_normal_side_gives_sign_plus():
    """If R lies on the +n side of a boundary curve, the outward normal is -n and omega(-n, tau) = +1: sign +1.

    If R lies on the -n side, the outward normal is +n and omega(n, tau) = -1: sign -1.
    """
    a, b = unknown("a"), unknown("b")
    with given(a**2 + b**2 == 1):
        return show(b * b - (-a) * a == 1) and show((-b) * b - a * a == -1)


# ---------------------------------------------------------------- section B: caps and degree


@theorem
def the_horizontal_top_cap_has_sign_minus():
    """Top circle r = L of a region below it: outward normal u = (0, 1), tangent v = (a, 0): omega(u, v) = -a.

    Positive exactly when a < 0: as a boundary the top circle runs against growing lambda, sign -1.
    """
    a = unknown("a")
    return show(0 * 0 - 1 * a == -a)


@theorem
def the_horizontal_bottom_cap_has_sign_plus():
    """Bottom circle r = -L of a region above it: outward normal u = (0, -1), tangent v = (a, 0): omega(u, v) = a.

    Positive exactly when a > 0: the bottom circle runs with growing lambda, sign +1.
    """
    a = unknown("a")
    return show(0 * 0 - (-1) * a == a)


@theorem
def the_degree_of_an_essential_smooth_simple_curve_is_plus_or_minus_one():
    """Region between C (degree k in some orientation, boundary sign e) and the top cap (degree 1, sign -1).

    Stokes for the closed form d lambda: e k - 1 = 0, so k = e, hence k = +1 or -1.
    """
    k, e = unknown("k"), unknown("e")
    with given(e**2 == 1, e * k - 1 == 0):
        return show(k == e) and show(k**2 == 1)


@theorem
def a_curve_of_degree_one_has_sign_plus_below_the_cap():
    """With k = 1: e * 1 - 1 = 0 gives e = +1. So the region above C lies on the +n side of C (side rule)."""
    e = unknown("e")
    with given(e * 1 + (-1) * 1 == 0):
        return show(e == 1)


# ---------------------------------------------------------------- section D: the signs on R


@theorem
def the_two_boundary_signs_are_opposite():
    """Stokes for d lambda on R, both curves of degree 1: e1 + e2 = 0. So e1 e2 = -1."""
    e1, e2 = unknown("e1"), unknown("e2")
    with given(e1**2 == 1, e2**2 == 1, e1 * 1 + e2 * 1 == 0):
        return show(e1 + e2 == 0) and show(e1 * e2 == -1)


@theorem
def the_two_signs_cannot_be_equal():
    """If e1 = e2 = e with e^2 = 1, then e + e = 2 e, which is 2 or -2, not 0."""
    e = unknown("e")
    with given(e**2 == 1):
        return show(e * 1 + e * 1 == 2 * e) and show((2 * e) ** 2 == 4)


@theorem
def the_side_rule_and_stokes_agree():
    """Side rule: R is on the +n side of the lower curve C' (e = +1) and on the -n side of the upper D (e = -1).

    These satisfy the Stokes relation e_C' + e_D = 0, as they must.
    """
    eC, eD = unknown("eC"), unknown("eD")
    with given(eC == 1, eD == -1):
        return show(eC + eD == 0)


@theorem
def exactness_gives_zero_with_opposite_signs():
    """With e_C' = +1, e_D = -1 and equal integrals I of alpha on the two curves: the boundary integral is 0."""
    I = unknown("I")
    return show(1 * I + (-1) * I == 0)


@theorem
def exactness_with_equal_signs_would_give_twice_the_integral():
    """The pattern e_C' = e_D = +1, which never occurs, would give 2 I."""
    I = unknown("I")
    return show(1 * I + 1 * I == 2 * I)


@theorem
def the_area_identity_has_the_stated_sign_on_two_horizontal_circles():
    """C: r = a below, D: r = b above. int_{dR} r d lambda = a - b = -Area(R), as d(r d lambda) = -omega."""
    a, b = unknown("a"), unknown("b")
    with given(a < b):
        return show(1 * a * 1 + (-1) * b * 1 == -(b - a)) and show(b - a > 0)


@theorem
def the_formula_of_the_task_differs_by_one_global_sign():
    """Ours: I_C' - I_D (D above C'). The task's I_D - I_C' is s (I_D - I_C') with s = -1. Both vanish together."""
    ID, IC, s = unknown("ID"), unknown("IC"), unknown("s")
    with given(s**2 == 1):
        return show(IC - ID == (-1) * (ID - IC)) and show((s * (ID - IC)) ** 2 == (ID - IC) ** 2)


# ---------------------------------------------------------------- section E: position


@theorem
def margins_of_the_chart_statement():
    """(iii): both curves in |r| <= 2 put R in |r| <= 2. The task's C' in |r| <= 3/2 is the special case 3/2 <= 2."""
    x = unknown("x")
    with given(x <= exact("3/2")):
        return show(x <= 2)


# ---------------------------------------------------------------- section F: smoothing


@theorem
def the_smooth_function_is_above_the_level_at_the_top_end():
    """On r > 2: f = dist(x, C) >= 1, |g - f| < delta / 3, |c| < delta / 3, delta <= 1/2. Then g > c."""
    f, g, c, d = unknown("f"), unknown("g"), unknown("c"), unknown("delta")
    with given(d > 0, d <= exact("1/2"), f >= 1, f - g < d / 3, c < d / 3):
        return show(g > c)


@theorem
def the_smooth_function_is_below_the_level_at_the_bottom_end():
    """On r < -2: f = -dist(x, C) <= -1, so g < c."""
    f, g, c, d = unknown("f"), unknown("g"), unknown("c"), unknown("delta")
    with given(d > 0, d <= exact("1/2"), f <= -1, g - f < d / 3, c > -d / 3):
        return show(g < c)


@theorem
def the_level_set_lies_within_two_thirds_delta_of_the_curve():
    """On the level set g = c: |f| <= |f - g| + |c| < 2 delta / 3 < delta <= e. Written one side at a time."""
    f, c, d, e = unknown("f"), unknown("c"), unknown("delta"), unknown("e")
    g = c
    with given(d > 0, d <= e, f - g < d / 3, g - f < d / 3, c < d / 3, c > -d / 3):
        return show(f < 2 * d / 3) and show(f > -2 * d / 3) and show(2 * d / 3 < e)


@theorem
def the_level_set_has_total_degree_minus_one():
    """Stokes for d lambda on R_- = {g <= c, r >= -3}: boundary = level set (total degree S) and the bottom cap (+1).

    S + 1 = 0, so S = -1, and some component has non-zero degree. With three components, two of degree 0:
    the third has degree -1.
    """
    S, k1, k2, k3 = unknown("S"), unknown("k1"), unknown("k2"), unknown("k3")
    with given(S + 1 == 0):
        total = show(S == -1)
    with given(k1 + k2 + k3 == -1, k1 == 0, k2 == 0):
        return total and show(k3 == -1)


# ---------------------------------------------------------------- the named textbook statements (sorries)


@theorem
def jordan_curve_theorem():
    """Sorry JCT: a Jordan curve J in S^2 has a complement with exactly two components, and J is the boundary of each."""
    return sorry("Jordan curve theorem in S^2, separation and boundary parts: quoted, not read")


@theorem
def embedded_arcs_in_open_sets():
    """Sorry ARC: two points of a connected open subset of a surface are joined by an embedded arc inside it."""
    return sorry("arc-connectedness of connected open subsets of a surface: quoted, not read")


@theorem
def degree_classifies_loops_on_the_cylinder():
    """Sorry COV: loops in T x R are freely homotopic iff they have the same degree (the lift goes from p to p + (k, 0)).

    For a smooth loop the degree is the integral of d lambda. Covering space theory.
    """
    return sorry("free homotopy classes of loops in T x R are the degrees; degree = integral of d lambda: quoted, not read")


@theorem
def inverse_function_theorem():
    """Sorry IFT: a smooth map with invertible differential at a point is a diffeomorphism near it."""
    return sorry("inverse function theorem: quoted, not read")


@theorem
def smooth_approximation_sard_and_regular_sublevel_sets():
    """Sorry WS: a continuous function on a manifold has a smooth uniform approximation; regular values are dense;

    for a regular value c, {g = c} is a closed smooth curve and {g <= c} is a smooth surface with boundary {g = c}.
    """
    return sorry("C^0 smooth approximation, Sard, regular value theorem with boundary: quoted, not read")


@theorem
def compact_one_manifolds_are_circles():
    """Sorry C1M: a compact smooth 1-manifold without boundary is a finite disjoint union of embedded circles."""
    return sorry("classification of compact 1-manifolds: quoted, not read")


@theorem
def stokes_on_a_compact_oriented_surface_with_boundary():
    """Sorry ST: Stokes' theorem on a compact oriented smooth surface with boundary, outward normal first."""
    return sorry("Stokes' theorem: quoted, not read")


@theorem
def classification_of_planar_surfaces_with_two_boundary_circles():
    """Sorry CL (only for the word 'annulus', not used by h43): a compact connected orientable smooth surface with

    two boundary circles, in whose interior every smoothly embedded circle separates, is S^1 x [0, 1].
    """
    return sorry("classification of compact surfaces, genus 0 with two boundary circles: quoted, not read")
