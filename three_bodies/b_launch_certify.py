"""Finite error comparison with variable order for note 78, at h=1/4.

I read the finite transformation and arithmetic of notes 74 and 77 and
the physical estimates of note 61. The size restrictions, truncation
budget, drift and joins from the two strict signs to the motion at floor
1/1000 are by hand. No equality is inferred at overlap.
"""

from fractions import Fraction as F
from functools import lru_cache

from b_launch_energy import DIRECTION, TANGENT, _energy, _launch


@lru_cache(maxsize=2)
def _polynomial(m):
    return _launch(_energy(m))


def comparison(n, w, order):
    """Enclose the corrected energy divided by s² with the trip and launch errors."""
    if type(n) is not int or type(w) not in (int, F) or type(order) is not int:
        raise TypeError("integer index and order, rational scaled speed required")
    if order < 8:
        raise ValueError("energy order must be at least eight")
    inverse_radius = 10**12 * order**2
    if n < 2 * inverse_radius or n * abs(w - 2) > 1:
        raise ValueError("launch outside the variable-order bounds")

    s = F(1, n)
    a, b, c = ((w - 2) * d + s * t / 4 for d, t in zip(DIRECTION, TANGENT, strict=True))
    value = sum(
        coefficient * s**j * a**x * b**y * c**z
        for (j, x, y, z), coefficient in _polynomial(order).items()
    )
    bracket = 10**10 * order**2
    error = F(10**6 * bracket * inverse_radius ** (order - 1), n ** (order - 4))
    return value, error


def first_trip(n, w, order):
    """Prove a return or clear escape on the first leg, or return None."""
    value, error = comparison(n, w, order)
    if value > error:
        return "escape"
    if value < -error:
        return "return"
    return None
