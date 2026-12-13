"""Lemma r2-g4-stokes-intersection: the real-number steps (see the markdown beside it).

Joins by reading, which no program here checks: see the top of the markdown. In short: Jordan
curve theorem and Schoenflies on the cylinder, the region between two disjoint essential curves
is a compact annulus with C^1 boundary, Green-Stokes for a C^1 one-form on it, and the winding
number of F(C). Each theorem below checks one scalar step; the topology is a named sorry.
"""

from chemlean import *


@theorem
def the_image_stays_in_the_working_band():
    """|r| <= 3/2 and |phi| <= 1/2 give |r + phi| <= 2, so F(C) lies in Omega = T x [-2, 2]."""
    r, phi = unknown("r"), unknown("phi")
    with given(r <= exact("3/2"), r >= -exact("3/2"), phi <= exact("1/2"), phi >= -exact("1/2")):
        return show(r + phi <= 2) and show(r + phi >= -2)


@theorem
def a_pointwise_positive_density_has_positive_integral_on_a_set_of_positive_area():
    """Only a > 0 is used, with a bound m on the compact R: integral >= m * area > 0.

    On the compact R the continuous a > 0 has a minimum m_R > 0, so m from the statement is a
    convenience and not needed.
    """
    m, A, I = unknown("m"), unknown("A"), unknown("I")
    with given(m > 0, A > 0, I >= m * A):
        return show(I > 0)


@theorem
def the_negative_density_case_is_the_same_by_a_sign():
    """If a <= -m < 0 then the integral I <= -m A < 0, so again I != 0."""
    m, A, I = unknown("m"), unknown("A"), unknown("I")
    with given(m > 0, A > 0, I <= -(m * A)):
        return show(I < 0)


@theorem
def equal_boundary_integrals_leave_no_room_for_a_nonzero_area_integral():
    """Stokes: I = s (J_F - J_C) with s = +1 or -1; (b) says J_F = J_C; so I = 0, not > 0."""
    s, jf, jc, i = unknown("s"), unknown("jf"), unknown("jc"), unknown("i")
    with given(s * s == 1, jf == jc, i == s * (jf - jc)):
        return show(i == 0)


@theorem
def the_integral_cannot_be_both_zero_and_positive():
    """The contradiction itself: i == 0 and i > 0 cannot hold together."""
    i = unknown("i")
    with given(i == 0):
        return show(not (i > 0))


@theorem
def disjoint_essential_curves_bound_a_compact_annulus_in_the_band():
    return sorry(
        "Jordan-Schoenflies on T x R: two disjoint simple essential C^1 curves bound a compact "
        "annulus R whose interior is nonempty, R misses {r > 2} and {r < -2}, and Green-Stokes holds on R "
        "for a C^1 one-form with continuous d(alpha)"
    )


@theorem
def the_image_curve_is_simple_and_winds_once():
    return sorry(
        "F(C) is a simple C^1 closed curve (F is an embedding) and its lambda-winding is that of C, "
        "because F's first component minus lambda is the single-valued function gamma + r on the cylinder"
    )


@theorem
def stokes_intersection_lemma():
    return (
        the_image_stays_in_the_working_band()
        and a_pointwise_positive_density_has_positive_integral_on_a_set_of_positive_area()
        and the_negative_density_case_is_the_same_by_a_sign()
        and equal_boundary_integrals_leave_no_room_for_a_nonzero_area_integral()
        and the_integral_cannot_be_both_zero_and_positive()
        and disjoint_essential_curves_bound_a_compact_annulus_in_the_band()
        and the_image_curve_is_simple_and_winds_once()
    )
