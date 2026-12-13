"""Degree-two bivariate Taylor jets with interval coefficients, note 174.

The polynomial truncation and its spectral-projection use are hand joins in
note 174. Every coefficient operation is outward-rounded by
b_clock_interval.Interval. No outside sources are used.
"""

from fractions import Fraction as F

from b_clock_interval import Interval

_EXPONENTS = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))


def _scalar(value):
    if isinstance(value, bool) or not isinstance(value, (int, F)):
        raise TypeError("jet constants must be integers or Fractions")
    return F(value)


class Jet:
    """A bivariate Taylor polynomial in epsilon and r through total degree 2."""

    __slots__ = ("_coefficients", "bits")

    def __init__(self, value, bits):
        """Construct a constant jet at the requested interval precision."""
        value = _scalar(value)
        interval = Interval(value, bits)
        self._coefficients = {(0, 0): interval}
        self.bits = interval.bits

    @classmethod
    def _from_coefficients(cls, coefficients, bits):
        value = object.__new__(cls)
        value._coefficients = {
            exponent: coefficient
            for exponent, coefficient in coefficients.items()
            if exponent in _EXPONENTS
        }
        value.bits = max(
            (coefficient.bits for coefficient in value._coefficients.values()),
            default=bits,
        )
        return value

    @classmethod
    def epsilon(cls, bits):
        """Return the jet for the epsilon variable."""
        return cls._from_coefficients({(1, 0): Interval(1, bits)}, bits)

    @classmethod
    def r(cls, bits):
        """Return the jet for the r variable."""
        return cls._from_coefficients({(0, 1): Interval(1, bits)}, bits)

    def coeff(self, i, j):
        """Return the enclosure of the epsilon^i r^j coefficient."""
        if type(i) is not int or type(j) is not int or i < 0 or j < 0:
            raise ValueError("coefficient powers must be nonnegative integers")
        if i + j > 2:
            return Interval(0, self.bits)
        return self._coefficients.get((i, j), Interval(0, self.bits))

    def _coerce(self, other):
        if isinstance(other, Jet):
            return other
        value = _scalar(other)
        return Jet(value, self.bits)

    def __add__(self, other):
        other = self._coerce(other)
        bits = max(self.bits, other.bits)
        coefficients = {
            exponent: self.coeff(*exponent) + other.coeff(*exponent) for exponent in _EXPONENTS
        }
        return self._from_coefficients(coefficients, bits)

    __radd__ = __add__

    def __neg__(self):
        return self._from_coefficients(
            {exponent: -self.coeff(*exponent) for exponent in _EXPONENTS},
            self.bits,
        )

    def __sub__(self, other):
        return self + -self._coerce(other)

    def __rsub__(self, other):
        return self._coerce(other) - self

    def __mul__(self, other):
        other = self._coerce(other)
        bits = max(self.bits, other.bits)
        coefficients = {}
        for i, j in _EXPONENTS:
            total = Interval(0, bits)
            for a in _EXPONENTS:
                for b in _EXPONENTS:
                    if a[0] + b[0] == i and a[1] + b[1] == j:
                        total = total + self.coeff(*a) * other.coeff(*b)
            coefficients[(i, j)] = total
        return self._from_coefficients(coefficients, bits)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self._coerce(other)
        constant = other.coeff(0, 0)
        if constant.lo <= 0 <= constant.hi:
            raise ZeroDivisionError("jet denominator has zero in its constant interval")
        bits = max(self.bits, other.bits)
        base = self._from_coefficients({(0, 0): constant}, bits)
        inverse_base = self._from_coefficients({(0, 0): 1 / constant}, bits)
        displacement = (other - base) * inverse_base
        inverse = (1 - displacement + displacement * displacement) * inverse_base
        return self * inverse

    def __rtruediv__(self, other):
        return self._coerce(other) / self

    def root(self):
        """Return the degree-two binomial Taylor jet for a positive constant term."""
        constant = self.coeff(0, 0)
        if constant.lo <= 0:
            raise ValueError("jet square root requires a positive constant interval")
        bits = self.bits
        base = self._from_coefficients({(0, 0): constant}, bits)
        inverse_base = self._from_coefficients({(0, 0): 1 / constant}, bits)
        displacement = (self - base) * inverse_base
        expansion = 1 + displacement / 2 - displacement * displacement / 8
        root_constant = self._from_coefficients({(0, 0): constant.root()}, bits)
        return root_constant * expansion
