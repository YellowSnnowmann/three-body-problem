"""Scalar energy-coordinate identities used in notes 77 and 78.

I read note 77 and the chemlean language specification. The orbital
interpretation and connection to the series are hand joins. These theorems
check only the stated scalar algebra.
"""

from chemlean import *


@theorem
def the_normal_vector_has_unit_length():
    z, t, angular_momentum = [unknown(name) for name in ("z", "t", "G0")]
    square_radius = z**2 + t**2
    with given(angular_momentum > 0):
        vertical_normal = 1 - square_radius / (2 * angular_momentum)
        inclination_scale_squared = 1 / angular_momentum - square_radius / (4 * angular_momentum**2)
        return show(vertical_normal**2 + square_radius * inclination_scale_squared == 1)


@theorem
def the_eccentricity_norm_identity():
    x, y, semimajor_root = [unknown(name) for name in ("x", "y", "Lambda")]
    angular_momentum = semimajor_root - (x**2 + y**2) / 2
    with given(semimajor_root > 0):
        eccentricity_factor_squared = 1 / semimajor_root - (x**2 + y**2) / (4 * semimajor_root**2)
        return show(
            (x**2 + y**2) * eccentricity_factor_squared
            == 1 - angular_momentum**2 / semimajor_root**2
        )


@theorem
def the_velocity_components_are_orthogonal():
    speed, scale, height = [unknown(name) for name in ("w", "s", "h")]
    velocity_y = 3 * speed / 5 + 4 * scale * height / 5
    velocity_z = 4 * speed / 5 - 3 * scale * height / 5
    return show(velocity_y**2 + velocity_z**2 == speed**2 + scale**2 * height**2)
