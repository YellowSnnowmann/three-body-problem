"""Scalar checks for the logarithmic axis argument in note 177.

The determinant calculations and differential identities are exact algebra.
Their interpretation as axis modes and as a transverse three-body solution
joins by hand to note 177. No external sources were used.
"""

from chemlean import *


def _det3(rows):
    return (
        rows[0][0] * (rows[1][1] * rows[2][2] - rows[1][2] * rows[2][1])
        - rows[0][1] * (rows[1][0] * rows[2][2] - rows[1][2] * rows[2][0])
        + rows[0][2] * (rows[1][0] * rows[2][1] - rows[1][1] * rows[2][0])
    )


def _entry(k, j):
    value = 1
    for i in range(j):
        value *= k + 3 * i
    return (-1) ** j * value


@theorem
def the_odd_axis_columns_have_nonzero_determinant():
    """The columns k=1,2,3 and rows j=1,3,5 are independent."""
    rows = tuple(tuple(_entry(k, j) for k in (1, 2, 3)) for j in (1, 3, 5))
    return show(_det3(rows) == -44640) and show(-44640 != 0)


@theorem
def the_even_axis_columns_have_nonzero_determinant():
    """The columns k=1,2,3 and rows j=2,4,6 are independent."""
    rows = tuple(tuple(_entry(k, j) for k in (1, 2, 3)) for j in (2, 4, 6))
    return show(_det3(rows) == 14549760) and show(14549760 != 0)


@theorem
def the_parabolic_transverse_solution_satisfies_the_scalar_ode():
    """For w>0 and x=R^-1/2, the proposed y solves y''=-K y/R^3."""
    w, x = unknown("w", above=0), unknown("x", above=0)
    x_rate = -w * x**4 / 2
    y = 2 / w * (1 / x**2 - 1 / x)
    y_rate = change(y, [(x, x_rate)])
    K = w**2 / 2
    return show(y_rate == 2 * x - x**2) and show(change(y_rate, [(x, x_rate)]) == -K * y * x**6)


@theorem
def the_parabolic_initial_transverse_velocity_is_one():
    """At R=1, equivalently x=1, the proposed transverse velocity is 1."""
    x = unknown("x")
    with given(x == 1):
        return show(2 * x - x**2 == 1)
