"""Quadratic radial versus constant-frame identities for note 114.

The vector and frame equations are joined by reading in notes 67 and 72. The
Taylor expansion and the estimates used to control its remainder are hand
joins; this file checks the polynomial degree expansion only. No outside
sources are used.
"""

from chemlean import *


@theorem
def the_radial_frame_equations_split_into_linear_and_quadratic_parts():
    """Scale all four state variables by z and collect degrees one and two."""
    z, d, D, beta, x, y, p, q = (
        unknown(name) for name in ("z", "d", "D", "beta", "x", "y", "p", "q")
    )
    omega_delta = -2 * z * d
    X, Y, P, Q = z * x, z * y, z * p, z * q
    force_x = 2 * D * z * x + z**2 * (-6 * D * d * x + beta * (-3 * x**2 + 3 * y**2 / 2))
    force_y = -D * z * y + z**2 * (3 * D * d * y + 3 * beta * x * y)

    actual_x = P + omega_delta * Y
    actual_y = Q - omega_delta * X
    actual_p = force_x + X + 2 * Q + omega_delta * Q
    actual_q = force_y + Y - 2 * P - omega_delta * P

    linear_x, linear_y = p, q
    linear_p = (2 * D + 1) * x + 2 * q
    linear_q = (1 - D) * y - 2 * p
    quadratic_x = -2 * d * y
    quadratic_y = 2 * d * x
    quadratic_p = -6 * D * d * x + beta * (-3 * x**2 + 3 * y**2 / 2) - 2 * d * q
    quadratic_q = 3 * D * d * y + 3 * beta * x * y + 2 * d * p

    return (
        show(actual_x == z * linear_x + z**2 * quadratic_x)
        and show(actual_y == z * linear_y + z**2 * quadratic_y)
        and show(actual_p == z * linear_p + z**2 * quadratic_p)
        and show(actual_q == z * linear_q + z**2 * quadratic_q)
    )
