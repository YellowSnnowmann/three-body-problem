"""Scalar checks for the level-wall coordinates in note 120.

Read note 33. The null-coordinate representation of the wall and its metric
identification are hand joins; this file checks the displayed scalar algebra.
No outside sources are used.
"""

from chemlean import *


@theorem
def the_rotated_velocity_coordinates_give_the_two_identities():
    """Expand x=s*v+t*Jv and its determinant-like and projected forms."""
    s, t, v1, v2, P1, P2 = (unknown(name) for name in ("s", "t", "v1", "v2", "P1", "P2"))
    c = v1**2 + v2**2
    x1, x2 = s * v1 - t * v2, s * v2 + t * v1
    a = x1**2 + x2**2
    b = x1 * v1 + x2 * v2
    p = x1 * P1 + x2 * P2
    q = v1 * P1 + v2 * P2
    Jv_dot_P = -v2 * P1 + v1 * P2
    return show(a * c - b**2 == c**2 * t**2) and show(
        b * p - a * q == c * t * (s * Jv_dot_P - t * q)
    )


@theorem
def the_null_coordinate_spin_form_reduces_to_the_scale_difference():
    """Substitute the two scaled offset pairs into the metric spin form."""
    a, b, c, z, w, h, k, s, t = (
        unknown(name) for name in ("a", "b", "c", "z", "w", "h", "k", "s", "t")
    )
    u, v = s * z, t * w
    p, q = t * h, s * k
    spin_form = a * (u * w - v * z) + b * (u * k - v * h + p * w - q * z) + c * (p * k - q * h)
    return show(spin_form == (s - t) * (a * z * w - c * h * k))
