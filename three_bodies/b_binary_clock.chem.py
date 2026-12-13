"""Scalar identities for the binary clock calculation in note 89.

The identifications with the binary motion, its clock angle and the floor
are hand joins to note 89. No outside sources are used.
"""

from chemlean import *


@theorem
def binary_clock_circle_identity():
    r, u, y, ell = [unknown(name) for name in ("r", "u", "y", "ell")]
    with given(r > 0, ell > 0):
        rho = ell**2
        with given(rho == 2 / r - u**2):
            x = 1 - rho * r
            z = ell * y
            spin_squared = r**2 * u**2 - y**2
            return show(x**2 + z**2 == 1 - rho * spin_squared)


@theorem
def binary_clock_angle_numerator():
    r, y, ell, ell_prime, B = [unknown(name) for name in ("r", "y", "ell", "ell_prime", "B")]
    with given(r > 0, ell > 0):
        rho = ell**2
        x = 1 - rho * r
        z = ell * y
        r_prime = y / r
        y_prime = x / r + B
        rho_prime = 2 * ell * ell_prime
        x_prime = -rho_prime * r - rho * r_prime
        z_prime = ell_prime * y + ell * y_prime
        return show(
            x * z_prime - z * x_prime
            == ell / r * (x**2 + z**2)
            + x * (ell_prime * y + ell * B)
            + z * (2 * ell * ell_prime * r)
        )


@theorem
def binary_floor_threshold_identity():
    rho, d = unknown("rho"), unknown("d")
    return show(1 - rho * d * (2 - rho * d) == (1 - rho * d) ** 2)
