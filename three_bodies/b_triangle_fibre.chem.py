"""Scalar reflection identities for the triangle fibre in note 163.

The orthogonal decomposition and its interpretation as a fibre reflection
are hand joins to note 163. The norm and distance statements below are
cleared-denominator polynomial identities. No external sources were used.
"""

from chemlean import *


def _reflection_data():
    d, r, j, t, ell = [unknown(name) for name in ("d", "r", "j", "t", "ell")]
    denominator = d + t**2 * r
    along_r = d - t**2 * r
    along_d = -2 * t * r
    return d, r, j, t, ell, denominator, along_r, along_d


@theorem
def reflection_preserves_the_squared_norm():
    d, r, j, _, ell, denominator, along_r, along_d = _reflection_data()
    reflected_norm_numerator = r * along_r**2 + d * along_d**2 + j * ell**2 * denominator**2
    original_norm_numerator = (r + j * ell**2) * denominator**2
    return show(reflected_norm_numerator == original_norm_numerator)


@theorem
def squared_distance_from_the_original_vector():
    d, r, _, t, _, denominator, along_r, along_d = _reflection_data()
    difference_r = along_r - denominator
    distance_numerator = r * difference_r**2 + d * along_d**2
    return show(distance_numerator == 4 * t**2 * r**2 * denominator)
