"""Scalar algebra checks for note 111's level drift and rationalization.

The joins by reading are the energy decomposition into inner radial, angular,
and outer terms; the dependence of the inner kinetic contribution on the
outer speed; and the use of conjugate factors to rationalize roots. This file
checks the scalar identities only. No outside sources are used.
"""

from chemlean import *


@theorem
def the_inner_radial_speed_recovers_the_energy_level():
    """Substitute the cleared value of n*x and the independent h^2/r^2 term."""
    n, E, U, w2, f, s2, v2, s4, h2_over_r2 = (
        unknown(name) for name in ("n", "E", "U", "w2", "f", "s2", "v2", "s4", "h2 over r2")
    )
    angular_terms = s2 * v2 + s4 * h2_over_r2
    n_x = 2 * (E + U) - n * w2 - f * angular_terms
    return show((n_x + n * w2) / 2 + f * angular_terms / 2 - U == E)


@theorem
def the_inner_kinetic_difference_tracks_the_outer_speed_change():
    """Subtract the inner kinetic contributions at v1 and v2."""
    f, s2, v1, v2 = (unknown(name) for name in ("f", "s2", "v1", "v2"))
    before = -f * s2 * v1**2 / 2
    after = -f * s2 * v2**2 / 2
    return show(after - before == -f * s2 * (v2**2 - v1**2) / 2)


@theorem
def the_four_sign_product_has_the_stated_quartic_form():
    """Pair the two signs of q and multiply the resulting conjugates."""
    A, B, C, p, q = (unknown(name) for name in ("A", "B", "C", "p", "q"))
    product = (A + B * p + C * q) * (A + B * p - C * q)
    product *= (A - B * p + C * q) * (A - B * p - C * q)
    reduced = (A**2 + B**2 * p**2 - C**2 * q**2) ** 2 - 4 * A**2 * B**2 * p**2
    return show(product == reduced)


@theorem
def conjugate_factors_rationalize_the_square_root_term():
    """Use (a+b*z)(a-b*z) to clear the radical factor."""
    a, b, z = (unknown(name) for name in ("a", "b", "z"))
    return show((a + b * z) * (a - b * z) == a**2 - b**2 * z**2)
