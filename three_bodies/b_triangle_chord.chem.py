"""Scalar polynomial identities for the triangle chord in note 165.

The passage from these single-coordinate identities to the mass norm and
common spin is a hand join in note 165. This file checks two scalar theorems.
No external sources were used.
"""

from chemlean import *


@theorem
def weighted_chord_square_identity():
    p, x, y, z = [unknown(name) for name in ("p", "x", "y", "z")]
    q = 1 - p
    return show(
        p * (x - z) ** 2 + q * (y - z) ** 2 - (p * x + q * y - z) ** 2 == p * q * (x - y) ** 2
    )


@theorem
def difference_of_centered_squares():
    a, b, j = [unknown(name) for name in ("a", "b", "j")]
    return show((a - j) ** 2 - (b - j) ** 2 == (a - b) * (a + b - 2 * j))
