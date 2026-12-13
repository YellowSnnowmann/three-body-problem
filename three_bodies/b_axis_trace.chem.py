"""Scalar algebra for note 179.

The joins from these identities to the axis trace argument are by hand.
No external sources were used.
"""

from chemlean import *


@theorem
def the_axis_derivative_identity_follows_from_the_ode():
    """Use y(1-y)F2=(2y-1)F1+F/4 and A=F+2yF1."""
    y, F, F1, F2 = [unknown(name) for name in ("y", "F", "F1", "F2")]
    A1 = 3 * F1 + 2 * y * F2
    with given(y * (1 - y) * F2 == (2 * y - 1) * F1 + F / 4):
        return show((1 - y) * A1 == (1 + y) * F1 + F / 2)


@theorem
def the_axis_value_is_recovered_from_a_and_its_derivative():
    """For A=F+2yF1 and the stated A1, recover F."""
    y, F, F1, F2 = [unknown(name) for name in ("y", "F", "F1", "F2")]
    A = F + 2 * y * F1
    A1 = 3 * F1 + 2 * y * F2
    with given(y * (1 - y) * F2 == (2 * y - 1) * F1 + F / 4):
        return show((1 + y) * A - 2 * y * (1 - y) * A1 == F)


@theorem
def a_two_by_two_matrix_obeys_the_trace_determinant_identity():
    """For every 2x2 matrix M, tr(M^2)=tr(M)^2-2 det(M)."""
    a, b, c, d = [unknown(name) for name in ("a", "b", "c", "d")]
    trace = a + d
    determinant = a * d - b * c
    trace_square = a**2 + 2 * b * c + d**2
    return show(trace_square == trace**2 - 2 * determinant)
