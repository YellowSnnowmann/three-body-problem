"""Cleared polynomial identities for the mixed tilt shift, note 169.

The use of these identities in the scalar projection is a hand join in note
169. Denominators are cleared under the stated positive-radius condition.
No outside sources are used.
"""

from chemlean import *


@theorem
def the_first_mixed_tilt_identity_after_clearing_denominators():
    r = unknown("r")
    d = exact("3/2") + r
    t = r - exact("1/2")
    with given(r > 0):
        C = 3 * (r**2 + 12) / (2 * r**2)
        return show(
            2 * (3 + r) * (27 + 9 * r - 3 * r**2) + 3 * r**2 * (t * (3 + r) + (4 - r) * d)
            == 2 * r**2 * d * (3 * C)
        )


@theorem
def the_second_mixed_tilt_identity_after_clearing_denominators():
    r = unknown("r")
    d = exact("3/2") + r
    t = r - exact("1/2")
    with given(r > 0):
        return show(-2 * (3 + r) ** 2 - t * r**2 == -(r**2 + 12) * d)


@theorem
def the_mixed_tilt_cubic_factor_identity():
    r = unknown("r")
    d = exact("3/2") + r
    return show((3 + 2 * r) * r**3 == 2 * r**3 * d)
