"""Scalar checks for note 96's forced diameter calculation.

The joins by reading are the identification of the three samples with points
spaced by angle theta and the relation for their dot products, plus the
quadrupole field and its identification with the forced diameter. No outside
sources are used.
"""

from chemlean import *


@theorem
def adjacent_differences_equal_the_second_difference():
    """Use z0+z2=2*c*z1 to combine the two adjacent differences."""
    z0, z1, z2, c = (unknown(name) for name in ("z0", "z1", "z2", "c"))
    with given(z0 + z2 == 2 * c * z1):
        return show((z1 - z0) + (z1 - z2) == 2 * (1 - c) * z1)


@theorem
def the_quadrupole_component_has_the_stated_primitive():
    """Differentiate the planar primitive under q'=u and u'=-q."""
    q, u, x = (unknown(name) for name in ("q", "u", "x"))
    primitive = (1 - 3 * x**2) * q - x**2 * q**3
    field = (1 - 3 * x**2) * u - 3 * x**2 * q**2 * u
    return show(change(primitive, [(q, u), (u, -q)]) == field)
