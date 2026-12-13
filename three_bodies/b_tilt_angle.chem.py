"""Exact cubic coefficients for the tilted triangle block, note 168.

The identification of these scalar factors with the tilted linear block is
a hand join in note 168. This file checks only the displayed algebra. No
outside sources are used.
"""

from chemlean import *


@theorem
def the_cubic_coefficients_reduce_using_the_squared_modes():
    alpha, alpha2, beta2, rho = (unknown(name) for name in ("alpha", "alpha2", "beta2", "rho"))
    with given(alpha2 == (rho - 1 / 2) / 2, beta2 == (rho + 1 / 2) / 2):
        scalar_coefficient = alpha * (alpha2 - 3 * beta2 + 4)
        remainder_coefficient = 3 * alpha2 - beta2 + 4
        return show(scalar_coefficient == alpha * (3 - rho)) and show(
            remainder_coefficient == 3 + rho
        )


@theorem
def the_tilted_determinant_factor_is_twice_rho_cubed():
    rho = unknown("rho")
    return show(
        (3 - rho) ** 2 * (exact("3/2") + rho) - (3 + rho) ** 2 * (exact("3/2") - rho) == 2 * rho**3
    )
