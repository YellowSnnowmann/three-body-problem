"""Exact rational logarithm bounds for the triangle series in note 162.

The use of these bounds in the triangle argument is a hand join to note 162.
The atanh series and its geometric tail are rational arithmetic only. No
outside source is used.
"""

from fractions import Fraction as F

_TERMS = 16
_BITS = 80


def _atanh_log(value):
    """Bound log(value) for rational 1 <= value <= 2."""
    t = (value - 1) / (value + 1)
    square = t * t
    power = t
    total = F(0)
    for index in range(_TERMS):
        total += 2 * power / (2 * index + 1)
        power *= square
    tail = 2 * power / ((2 * _TERMS + 1) * (1 - square))
    return total, total + tail


def _round_outward(value):
    scale = 1 << _BITS
    scaled = value * scale
    lower = scaled.numerator // scaled.denominator
    upper = -((-scaled.numerator) // scaled.denominator)
    return F(lower, scale), F(upper, scale)


def _log2_bounds():
    return _atanh_log(F(2))


def log_bounds(x):
    """Return rational lower and upper bounds for ``ln(x)``, for rational x>=1."""
    if isinstance(x, bool) or not isinstance(x, (int, F)):
        raise TypeError("x must be an integer or Fraction")
    x = F(x)
    if x < 1:
        raise ValueError("x must be at least one")

    power = x.numerator.bit_length() - x.denominator.bit_length()
    while x < 1 << power:
        power -= 1
    while x >= 1 << (power + 1):
        power += 1
    reduced = x / (1 << power)
    lower_y, upper_y = _round_outward(reduced)

    lower_log_y, _ = _atanh_log(lower_y)
    _, upper_log_y = _atanh_log(upper_y)
    lower_log_two, upper_log_two = _log2_bounds()
    return (
        power * lower_log_two + lower_log_y,
        power * upper_log_two + upper_log_y,
    )
