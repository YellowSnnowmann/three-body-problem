"""Scalar identities for the parabolic axis calculation in note 180.

The joins from these scalar identities to the axis geometry and the
parabolic trajectory are by hand. No external sources were used.
"""

from chemlean import *


def _entry(k, j):
    value = 1
    for i in range(j):
        value *= k + 3 * i
    return (-1) ** j * value


def _det3(rows):
    return (
        rows[0][0] * (rows[1][1] * rows[2][2] - rows[1][2] * rows[2][1])
        - rows[0][1] * (rows[1][0] * rows[2][2] - rows[1][2] * rows[2][0])
        + rows[0][2] * (rows[1][0] * rows[2][1] - rows[1][1] * rows[2][0])
    )


def _det4(rows):
    return sum(
        (-1) ** j
        * rows[0][j]
        * _det3(tuple(tuple(row[k] for k in range(4) if k != j) for row in rows[1:]))
        for j in range(4)
    )


@theorem
def the_parabolic_axis_terms_cancel():
    """For c treated as a variable, the X,D combination has the stated form."""
    W = unknown("W", above=0)
    x, rho, U, T, c = [unknown(name) for name in ("x", "rho", "U", "T", "c")]
    X = U * (1 - 2 * rho * x**2 / W**2) - 2 * T * x * c / W
    D = T * (1 - 2 * rho * x**2 / W**2) + 2 * rho * U * x * c / W
    with given(c**2 == 1 - rho * x**2 / W**2):
        return show(W * x * c * X + x**2 * D == W * U * x * c - T * x**2)


@theorem
def the_quartic_coefficient_has_the_stated_factorization():
    """Factor the displayed polynomial in x into its x^4 coefficient."""
    W = unknown("W", above=0)
    m, T, x = [unknown(name) for name in ("m", "T", "x")]
    polynomial = 3 * m / 8 * x**2 * (-2 * T * x / W) ** 2 + 3 / 2 * (-T * x**2) ** 2
    return show(polynomial == 3 * (m + W**2) * T**2 * x**4 / (2 * W**2))


@theorem
def the_odd_axis_block_has_nonzero_determinant():
    """Columns k=1,...,4 and rows j=1,3,5,7 are independent."""
    rows = tuple(tuple(_entry(k, j) for k in range(1, 5)) for j in (1, 3, 5, 7))
    return show(_det4(rows) == 13363660800) and show(13363660800 != 0)


@theorem
def the_even_axis_block_has_nonzero_determinant():
    """Columns k=1,...,4 and rows j=2,4,6,8 are independent."""
    rows = tuple(tuple(_entry(k, j) for k in range(1, 5)) for j in (2, 4, 6, 8))
    return show(_det4(rows) == 61704231321600) and show(61704231321600 != 0)
