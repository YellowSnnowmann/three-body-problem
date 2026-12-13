"""Exact height separation thresholds for note 163.

The relation between this squared velocity separation and the delayed
triangle obstruction is a hand join in note 163. This module implements only
the rational threshold and its strict order bound. No outside sources are
used.
"""

from fractions import Fraction as F

from b_critical_energy import _fraction


def _inputs(height, gravity, floor, total_mass):
    if type(height) is not int:
        raise TypeError("height must be a positive integer")
    if height <= 0:
        raise ValueError("height must be a positive integer")
    gravity, floor, total_mass = (_fraction(value) for value in (gravity, floor, total_mass))
    if min(gravity, floor, total_mass) <= 0:
        raise ValueError("gravity, floor and total mass must be positive")
    return height, gravity, floor, total_mass


def threshold(height, gravity, floor, total_mass):
    """Return the reduced squared velocity separation threshold."""
    height, gravity, floor, total_mass = _inputs(height, gravity, floor, total_mass)
    return min(F(1), floor / (gravity * total_mass * height**4)) / 10**6


def order(height, gravity, floor, total_mass):
    """Return the least positive n with ``3*10**(-25-5*n) < threshold``."""
    target = threshold(height, gravity, floor, total_mass)

    def below(n):
        return F(3, 10 ** (25 + 5 * n)) < target

    lo, hi = 0, 1
    while not below(hi):
        lo, hi = hi, 2 * hi
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if below(mid):
            hi = mid
        else:
            lo = mid
    return hi
