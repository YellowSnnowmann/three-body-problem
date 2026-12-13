"""Cleared energy identities for the triangle trap, note 166.

The projection of physical energy and spin to these scalar variables is a
hand join in note 166. This file checks only the resulting exact algebra.
No outside sources are used.
"""

from chemlean import *


@theorem
def the_cleared_energy_and_projected_spin_identity():
    x, ell, b, U = (unknown(name) for name in ("x", "ell", "b", "U"))
    speed_squared = 2 * U - b
    return show(
        b * (x**2 * speed_squared - ell**2) + (1 - b * x) ** 2
        == 1 - b * ell**2 + 2 * b * x**2 * U - 2 * b * x
    )


@theorem
def the_equilateral_radius_identity():
    r, v, w = (unknown(name) for name in ("r", "v", "w"))
    with given(r > 0):
        b = 2 / r - v**2 - w
        ell = r * v
        return show(1 - b * ell**2 == (1 - r * v**2) ** 2 + r**2 * v**2 * w)
