"""Leaf r2-g3-exact-return-on-graph-loops: the scalar steps.

Joins by reading, not checked here (listed in the .md file): the Theorem of
h42-exact-reduced-return (Phi*theta - theta = dF on U), J1, J2, J4, J5, J7 of that
leaf, the slice bound |c| <= 1/2 along segments (leaf r2-g3-slice-not-parallel-to-L-
along-segments, read in review; holds for p <= p1), and that the working band lies in U.
Differential forms are not in chemlean, so Stokes and the fundamental theorem of
calculus on a piecewise C^1 loop are named `sorry`. Checked below: the slice is
not parallel to L when |c| <= 1/2, and the telescoping of F over the pieces of a loop.
"""

from chemlean import *


@theorem
def slice_has_a_perpendicular_part_when_c_is_at_most_one_half():
    """|s x L|^2 = rho^2 (S2 H2 - d^2) with S2 = |s|^2, H2 = |h|^2, d = s.h.

    c = d / (|s||h|), so c^2 <= 1/4 means 4 d^2 <= S2 H2. Then the perpendicular part
    has |s x L|^2 >= (3/4) rho^2 S2 H2 > 0 (J6 of h42-exact-reduced-return).
    """
    S2, H2, d, rho = (unknown(n) for n in ("S2", "H2", "d", "rho"))
    with given(S2 > 0, H2 > 0, rho > 0, 4 * d * d <= S2 * H2):
        return show(rho * rho * (S2 * H2 - d * d) >= (3 / 4) * rho * rho * S2 * H2) and show(
            rho * rho * (S2 * H2 - d * d) > 0
        )


@theorem
def a_closed_loop_of_three_pieces_has_zero_period_of_an_exact_form():
    """Pieces p0 -> p1 -> p2 -> p0. Each piece integrates dF to F(end) - F(start); the sum telescopes to 0."""
    F0, F1, F2 = (unknown(n) for n in ("F0", "F1", "F2"))
    return show((F1 - F0) + (F2 - F1) + (F0 - F2) == 0)


@theorem
def the_lifted_angle_has_the_same_value_at_both_ends_of_a_loop():
    """psi^ is a function of the point of U. A loop starts and ends at one point, so psi^(end) - psi^(start) = 0.

    The winding of psi = psi^ mod 2 pi is that difference over 2 pi, so it is 0
    (the old J3 of h42-exact-reduced-return and of h42-area-density-and-crossing).
    """
    a, b, pi = unknown("a"), unknown("b"), unknown("pi")
    with given(a == b, pi > 0):
        return show((b - a) / (2 * pi) == 0)


@theorem
def the_period_of_the_primitive_over_the_image_equals_that_over_the_loop():
    """int_{Phi gamma} theta - int_gamma theta = int_gamma dF = F(end) - F(start) = 0 for a closed loop."""
    return sorry(
        "chain rule for a piecewise C^1 loop, int over Phi o gamma of theta = int over gamma of Phi*theta, "
        "and the fundamental theorem of calculus for F on a piecewise C^1 loop; proved in words in the .md, section 2"
    )


@theorem
def the_differential_of_the_restricted_primitive_is_the_restricted_form():
    """d(iota* alpha) = iota* d alpha for the inclusion iota of S (naturality of d)."""
    return sorry("naturality of the exterior derivative; proved in words in the .md, section 3")


@theorem
def equal_periods_give_equal_signed_areas_of_the_bounded_discs():
    """Stokes on a disc of M with piecewise C^1 Jordan boundary, and Phi maps the disc onto the disc bounded by the image."""
    return sorry("Stokes on a surface with piecewise C^1 boundary and Jordan-Schoenflies on the annulus; proved in words in the .md, section 4")
