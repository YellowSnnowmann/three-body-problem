"""Scalar coefficient checks for the tilted grazing family in note 140.

The normalization, case split, and dynamical estimates are hand joins in
note 140. Chemlean checks only these polynomial identities. No outside
sources are used.
"""

from chemlean import *


@theorem
def the_x_zero_j6_coefficient_has_the_stated_endpoint_form():
    """Set y=1 in the normalized J6 coefficient and expand exactly."""
    e, mu, y = (unknown(name) for name in ("e", "mu", "y"))
    D = -2 * (1 - e) * (e + 4) + y * (1 + e) * (5 * (3 * e + 4) - 20 * mu * e)
    at_unit = 20 * (1 - mu) * e * (1 + e) + 12 + 18 * e + 3 * e * (1 - e)
    with given(y == 1):
        return show(at_unit == D)


@theorem
def the_x_zero_j7_coefficient_has_the_stated_multiple():
    """Check the denominator-cleared J7 coefficient identity."""
    e, mu = (unknown(name) for name in ("e", "mu"))
    E7 = 70 * (1 + e) * (3 * e + 4) - 225 * mu * e * (1 + e)
    return show((1 + e) * (280 - 15 * e + 225 * (1 - mu) * e) == E7)


@theorem
def the_y_zero_polynomial_expands():
    """Check the Y1=0 polynomial in x=X squared."""
    e, x = (unknown(name) for name in ("e", "x"))
    P = x * (1 - e**2) * (6 - 24 * x) + (6 + 24 * e**2) * x * (1 - x)
    simplified = x * (12 + 18 * e**2 - 30 * x)
    return show(simplified == P)


@theorem
def the_y_zero_t_coefficient_expands():
    """Check the denominator-cleared T identity for the Y1=0 branch."""
    e, x = (unknown(name) for name in ("e", "x"))
    T_left = 4 * (24 + 36 * e**2 - 120 * x) - (-48 * (1 - e**2) * x + (6 + 24 * e**2) * (1 - 2 * x))
    T_right = 90 + 120 * e**2 - 420 * x
    return show(T_right == T_left)


@theorem
def eliminate_the_major_axis_linear_term():
    """Clear 14 from the substitution into the sixth coefficient in note 140."""
    e, x = unknown("e"), unknown("x")
    return show(
        14 * (20 + 30 * e**2 - 50 * x) - (225 + 300 * e**2 - 1050 * x) == 55 + 120 * e**2 + 350 * x
    )


@theorem
def the_major_axis_factor_above_one():
    """Factor the excess over 70e at the conjugate."""
    e = unknown("e")
    return show(21 * e**2 + 53 * e - 4 - 70 * e == (e - 1) * (21 * e + 4))


@theorem
def the_minor_axis_octupole_factor():
    """Use 5g² y = b₀ in the second rotation coefficient."""
    e = unknown("e")
    b = 4 + 3 * e**2
    return show(b - 15 * (1 - e**2) + 3 * b == 1 + 27 * e**2)


@theorem
def the_pole_eighth_coefficient():
    """Check the cancellation after replacing Q₁/D by 3M₀ in note 140."""
    e, mu = unknown("e"), unknown("mu")
    b = 4 + 3 * e**2
    m = 2 * (1 - e) * (e + 4)
    ell = 5 * (1 + e) * (3 * e + 4)
    torque = -7 * 15 * mu * e * (1 + e) * b
    octupole = 6 * m * (b - 5 * (1 - e**2))
    phase = 8 * ell * b - 6 * m * b
    return show(
        torque + octupole + phase == (8 * ell - 105 * mu * e * (1 + e)) * b - 30 * (1 - e**2) * m
    )
