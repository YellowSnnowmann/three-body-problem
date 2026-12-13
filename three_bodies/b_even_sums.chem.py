"""Scalar checks for the even-sum reductions and parabolic chart in notes 127 and 128.

The joins from these identities to the even-sum polynomial and to the
Newtonian parabolic orbit are by hand. This file checks only the polynomial
and cleared-denominator calculations. No outside sources are used.
"""

from chemlean import *


@theorem
def the_even_sums_identity_holds_after_clearing_denominators():
    """Use m*L and (m+1)*H to clear the two denominators."""
    m, x, P, D = (unknown(name) for name in ("m", "x", "P_m(x)", "P_prime"))
    U = (1 - x**2) * D
    mL = m * x * P + U
    mp1H = (m + 1) * x * P - U
    LD = x * D - m * P
    HD = x * D + (m + 1) * P
    return show(-mL * mp1H + (1 - x**2) * LD * HD == -m * (m + 1) * P**2 + (1 - x**2) * D**2)


@theorem
def the_weighted_angular_expression_simplifies():
    """Collect the S0 and v^2 terms in the stated angular identity."""
    c, S0, m, x, v = (unknown(name) for name in ("c", "S0", "m", "x", "v"))
    expression = (
        c * S0 + (m + c) * ((1 + 3 * x**2) / 2 - S0) + (3 * v**2 - (m + c) * (3 * x**2 + 1)) / 2
    )
    return show(expression == -m * S0 + 3 * v**2 / 2)


@theorem
def the_parabolic_parametrization_satisfies_kepler_identities():
    """Check radius, acceleration and speed after clearing the time denominators."""
    a, b, t = (unknown(name) for name in ("a", "b", "t"))
    denominator = 1 + t**2
    R = b * denominator
    X = b * (1 - t**2)
    Y = 2 * b * t
    K = 2 * a**2 * b**3

    vx_num, vy_num = -2 * a * b * t, 2 * a * b
    vx_num_t = change(vx_num, [(t, 1)])
    vy_num_t = change(vy_num, [(t, 1)])
    denominator_t = change(denominator, [(t, 1)])
    vx_derivative_numerator = vx_num_t * denominator - vx_num * denominator_t
    vy_derivative_numerator = vy_num_t * denominator - vy_num * denominator_t
    x_acceleration_numerator = a * vx_derivative_numerator
    y_acceleration_numerator = a * vy_derivative_numerator

    return (
        show(X**2 + Y**2 == R**2)
        and show(vx_derivative_numerator == -2 * a * b * (1 - t**2))
        and show(vy_derivative_numerator == -4 * a * b * t)
        and show(b**3 * x_acceleration_numerator == -K * X)
        and show(b**3 * y_acceleration_numerator == -K * Y)
        and show(b * (vx_num**2 + vy_num**2) == 2 * K * denominator)
    )
