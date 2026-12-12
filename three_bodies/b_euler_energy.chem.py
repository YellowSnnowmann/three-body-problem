"""Scalar identities for the Euler energy calculations in note 67.

I read the rotating shape coordinates in b_euler_exit. The moving frame,
energy expansion and use of the conserved form are hand joins in note 67.
"""

from chemlean import *


@theorem
def the_spin_energy_remainder():
    x, y, t, v, u, eta = [unknown(name) for name in ("x", "y", "t", "v", "u", "eta")]
    radius = 1 + u
    k = eta * (x * t - y * v)
    with given(radius > 0, eta > 0):
        spin = (1 - k) / radius
        remainder = (-4 * u**3 - 3 * u**4 + 2 * k * (2 * u + u**2) + k**2) / radius**2
        return show(spin**2 == 1 - 2 * u + 3 * u**2 - 2 * k + remainder)


@theorem
def the_velocity_energy_rewrite():
    x, y, t, v, mode = [unknown(name) for name in ("x", "y", "t", "v", "D")]
    return show(
        v**2 + t**2 - 2 * (x * t - y * v) - 2 * mode * x**2 + mode * y**2
        == (v + y) ** 2 + (t - x) ** 2 - (1 + 2 * mode) * x**2 + (mode - 1) * y**2
    )


@theorem
def the_shape_quadratic_is_invariant():
    x, y, p, q, mode = [unknown(name) for name in ("x", "y", "p", "q", "D")]
    derivative = (
        2 * p * ((1 + 2 * mode) * x + 2 * q)
        + 2 * q * ((1 - mode) * y - 2 * p)
        - 2 * (1 + 2 * mode) * x * p
        + 2 * (mode - 1) * y * q
    )
    return show(derivative == 0)
