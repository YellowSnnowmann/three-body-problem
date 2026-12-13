"""Interval complex arithmetic for spectral projections in note 173.

The relation of these enclosures to the projected Gram matrices is a hand
join in note 173. Component operations use exact dyadic intervals from
b_clock_interval. No outside sources are used.
"""

from fractions import Fraction as F

from b_clock_interval import Interval

_DEFAULT_BITS = 128


def _interval(value, bits):
    if isinstance(value, Interval):
        return value
    if isinstance(value, bool) or not isinstance(value, (int, F)):
        raise TypeError("complex components must be intervals or exact rationals")
    return Interval(value, bits)


def _abs_upper(value):
    return max(abs(value.lo), abs(value.hi))


def _abs_lower(value):
    if value.lo > 0:
        return value.lo
    if value.hi < 0:
        return -value.hi
    return F(0)


class Complex:
    """A complex enclosure with interval-valued real and imaginary parts."""

    __slots__ = ("imag", "real")

    def __init__(self, real, imag):
        """Enclose real and imaginary components, coercing rationals exactly."""
        bits = max(
            (value.bits for value in (real, imag) if isinstance(value, Interval)),
            default=_DEFAULT_BITS,
        )
        self.real = _interval(real, bits)
        self.imag = _interval(imag, bits)

    def _coerce(self, other):
        if isinstance(other, Complex):
            return other
        if isinstance(other, bool) or not isinstance(other, (int, F)):
            return NotImplemented
        bits = max(self.real.bits, self.imag.bits)
        return Complex(Interval(other, bits), Interval(0, bits))

    def __add__(self, other):
        other = self._coerce(other)
        if other is NotImplemented:
            return NotImplemented
        return Complex(self.real + other.real, self.imag + other.imag)

    __radd__ = __add__

    def __neg__(self):
        return Complex(-self.real, -self.imag)

    def __sub__(self, other):
        other = self._coerce(other)
        if other is NotImplemented:
            return NotImplemented
        return self + -other

    def __rsub__(self, other):
        other = self._coerce(other)
        if other is NotImplemented:
            return NotImplemented
        return other - self

    def __mul__(self, other):
        other = self._coerce(other)
        if other is NotImplemented:
            return NotImplemented
        return Complex(
            self.real * other.real - self.imag * other.imag,
            self.real * other.imag + self.imag * other.real,
        )

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self._coerce(other)
        if other is NotImplemented:
            return NotImplemented
        denominator = other.real.square() + other.imag.square()
        return Complex(
            (self.real * other.real + self.imag * other.imag) / denominator,
            (self.imag * other.real - self.real * other.imag) / denominator,
        )

    def __rtruediv__(self, other):
        other = self._coerce(other)
        if other is NotImplemented:
            return NotImplemented
        return other / self

    def conjugate(self):
        """Return the complex conjugate enclosure."""
        return Complex(self.real, -self.imag)

    def bound(self):
        """Return an upper bound for the complex modulus."""
        return _abs_upper(self.real) + _abs_upper(self.imag)

    def lower(self):
        """Return a lower bound for the modulus from its component intervals."""
        return max(_abs_lower(self.real), _abs_lower(self.imag))
