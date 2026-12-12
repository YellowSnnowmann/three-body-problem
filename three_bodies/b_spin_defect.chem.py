"""Scalar identities for the spin-defect calculation in note 81.

I read notes 79 and 80 and the chemlean language specification.
The link from these identities to the spin estimates is a hand join.
"""

from chemlean import *


@theorem
def the_scaled_spin_defect_identity():
    scale, length, spin, potential = [unknown(name) for name in ("b", "x", "ell", "U")]
    inertia = length**2
    speed_squared = 2 * potential - scale
    with given(scale > 0, length > 0):
        spin_energy = scale * spin**2
        return show(
            scale * (inertia * speed_squared - spin**2) + (1 - scale * length) ** 2
            == 1 - spin_energy + 2 * scale * inertia * (potential - 1 / length)
        )


@theorem
def the_radial_potential_remainder():
    radius, comparison = unknown("r"), unknown("t")
    with given(radius > 0, comparison > 0):
        return show(
            1 / radius - 1 / comparison + (radius**2 - comparison**2) / (2 * comparison**3)
            == (radius - comparison) ** 2 * (radius + 2 * comparison) / (2 * radius * comparison**3)
        )


@theorem
def the_velocity_spin_square_rewrite():
    inertia, spin, speed_squared = [unknown(name) for name in ("I", "ell", "v2")]
    with given(inertia > 0):
        return show(
            speed_squared - 2 * (spin / inertia) * spin + (spin / inertia) ** 2 * inertia
            == (inertia * speed_squared - spin**2) / inertia
        )
