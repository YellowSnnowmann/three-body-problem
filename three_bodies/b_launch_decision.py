"""Exact first-trip comparison on the example of note 75 at h=1/4.

I read the phase correction and the error bound of notes 60 and 61 and
the launch of note 75. Projecting the circular moments, the size and
spin inequalities, and the interpretation of the two signs at floor
1/1000 are hand joins in note 77. No formal tail is used as a bound.
"""

from fractions import Fraction as F

_B = F(3, 5)
_NU = F(3, 16)
_A = F(16, 3)
_ERROR = 10**9 * 4 * _NU * _A**4 * (1 + _A)
_SECOND = (3 * _B**2 - 2) / 4
_FOURTH = (105 * _B**4 / 8 - 15 * _B**2 + 3) / 8


def comparison(n, w):
    """Return rational launch energy and error, divided by s², s=1/n."""
    if type(n) is not int or type(w) not in (int, F):
        raise TypeError("integer index and rational speed required")
    if n < 1000 or w <= 0 or w**2 + F(1, 16 * n**2) > 8:
        raise ValueError("launch outside the exterior bounds")
    point_mass = (F(w) ** 2 + F(1, 16 * n**2) - 4) / 2
    tide = 2 * _NU * (_SECOND / n**4 + (1 - 3 * _NU) * _FOURTH / n**8)
    return point_mass - tide, _ERROR / n**9


def first_trip(n, w):
    """Return 'escape', 'return', or None when the estimates overlap."""
    value, error = comparison(n, w)
    if value > error:
        return "escape"
    if value < -error:
        return "return"
    return None
