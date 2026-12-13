"""Exact dyadic intervals for the clock calculation in note 122.

Joins by reading: interval operations enclose the rational expressions used in
note 122; the rounding and square-root enclosures are checked here by integer
arithmetic. I read ``what_could_be_kept_map.py`` for its outward interval
convention. No external sources are used.
"""

from fractions import Fraction
from math import isqrt


def _fraction(value):
    if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
        raise TypeError("interval values must be integers or Fractions")
    return Fraction(value)


class Interval:
    """A closed rational interval with endpoints on the ``2**-bits`` grid."""

    __slots__ = ("_hi", "_lo", "bits")

    def __init__(self, value, bits):
        """Enclose one exact integer or Fraction at the requested precision."""
        value = _fraction(value)
        if isinstance(bits, bool) or not isinstance(bits, int):
            raise TypeError("bits must be an integer")
        if bits < 0:
            raise ValueError("bits must be nonnegative")
        self.bits = bits
        scale = 1 << bits
        scaled = value * scale
        self._lo = scaled.numerator // scaled.denominator
        self._hi = -((-scaled.numerator) // scaled.denominator)

    @classmethod
    def _from_scaled(cls, lo, hi, bits):
        obj = object.__new__(cls)
        obj.bits = bits
        obj._lo = lo
        obj._hi = hi
        return obj

    @property
    def lo(self):
        """Return the lower endpoint as an exact Fraction."""
        return Fraction(self._lo, 1 << self.bits)

    @property
    def hi(self):
        """Return the upper endpoint as an exact Fraction."""
        return Fraction(self._hi, 1 << self.bits)

    def _coerce(self, other, bits=None):
        bits = self.bits if bits is None else bits
        scale = 1 << bits
        if isinstance(other, Interval):
            factor = 1 << (bits - other.bits)
            return other._lo * factor, other._hi * factor
        value = _fraction(other) * scale
        return value.numerator // value.denominator, -((-value.numerator) // value.denominator)

    def _bits_with(self, other):
        return max(self.bits, other.bits) if isinstance(other, Interval) else self.bits

    def __add__(self, other):
        bits = self._bits_with(other)
        left_lo, left_hi = self._coerce(self, bits)
        right_lo, right_hi = self._coerce(other, bits)
        return self._from_scaled(left_lo + right_lo, left_hi + right_hi, bits)

    __radd__ = __add__

    def __neg__(self):
        return self._from_scaled(-self._hi, -self._lo, self.bits)

    def __sub__(self, other):
        return self + -self._as_interval(other, self.bits)

    def __rsub__(self, other):
        return self._as_interval(other, self.bits) - self

    def __mul__(self, other):
        bits = self._bits_with(other)
        scale = 1 << bits
        left_lo, left_hi = self._coerce(self, bits)
        right_lo, right_hi = self._coerce(other, bits)
        products = (
            left_lo * right_lo,
            left_lo * right_hi,
            left_hi * right_lo,
            left_hi * right_hi,
        )
        return self._from_scaled(
            min(products) // scale,
            -((-max(products)) // scale),
            bits,
        )

    __rmul__ = __mul__

    def __truediv__(self, other):
        divisor = self._as_interval(other, self.bits)
        if divisor._lo <= 0 <= divisor._hi:
            raise ZeroDivisionError("an interval containing zero has no reciprocal")
        bits = self._bits_with(divisor)
        left_lo, left_hi = self._coerce(self, bits)
        right_lo, right_hi = self._coerce(divisor, bits)
        scale = 1 << bits
        quotients = (
            Fraction(left_lo * scale, right_lo),
            Fraction(left_lo * scale, right_hi),
            Fraction(left_hi * scale, right_lo),
            Fraction(left_hi * scale, right_hi),
        )
        lo = min(quotients)
        hi = max(quotients)
        return self._from_scaled(
            lo.numerator // lo.denominator,
            -((-hi.numerator) // hi.denominator),
            bits,
        )

    def __rtruediv__(self, other):
        return self._as_interval(other, self.bits) / self

    def square(self):
        """Enclose the square, using zero as the lower bound when crossed."""
        if self._lo >= 0:
            lo, hi = self._lo**2, self._hi**2
        elif self._hi <= 0:
            lo, hi = self._hi**2, self._lo**2
        else:
            lo, hi = 0, max(self._lo**2, self._hi**2)
        scale = 1 << self.bits
        return self._from_scaled(lo // scale, -((-hi) // scale), self.bits)

    def root(self):
        """Enclose the nonnegative square root, rounding outward."""
        if self._hi < 0:
            raise ValueError("square root of an interval below zero")
        scale = 1 << self.bits

        def lower_root(numerator):
            return isqrt(numerator)

        def upper_root(numerator):
            root = isqrt(numerator)
            return root if root * root == numerator else root + 1

        # sqrt((endpoint / scale) * scale**2) is sqrt(endpoint * scale).
        lower_arg = max(0, self._lo * scale)
        upper_arg = self._hi * scale
        return self._from_scaled(lower_root(lower_arg), upper_root(upper_arg), self.bits)

    @staticmethod
    def _as_interval(value, bits):
        if isinstance(value, Interval):
            return value
        return Interval(value, bits)

    def __repr__(self):
        return f"Interval({self.lo}, {self.hi}, bits={self.bits})"
