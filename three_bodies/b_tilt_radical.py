"""Exact quadratic-field arithmetic for note 170.

The representation of the positive tilt root and its scalar sign test are
hand joins in note 170. Radical sums use the exact sign routine from note 79;
no outside sources are used.
"""

from fractions import Fraction as F

from b_critical_energy import _fraction, _rational_sqrt
from b_radical_sign import radical_sign


def _clean(terms):
    """Combine equal square classes and remove zero terms."""
    combined = {}
    for coefficient, radicand in terms:
        coefficient = _fraction(coefficient)
        radicand = _fraction(radicand)
        if radicand < 0:
            raise ValueError("radicands must be nonnegative")
        if not coefficient or not radicand:
            continue
        square_root = _rational_sqrt(radicand)
        if square_root is not None:
            coefficient *= square_root
            radicand = F(1)
        for representative in combined:
            factor = _rational_sqrt(radicand / representative)
            if factor is not None:
                combined[representative] += coefficient * factor
                break
        else:
            combined[radicand] = coefficient
    return tuple(
        (coefficient, radicand) for radicand, coefficient in combined.items() if coefficient
    )


def _add(left, right):
    return _clean((*left, *right))


def _negate(value):
    return tuple((-coefficient, radicand) for coefficient, radicand in value)


def _scale(value, scalar):
    scalar = _fraction(scalar)
    return _clean((coefficient * scalar, radicand) for coefficient, radicand in value)


def _multiply(left, right):
    return _clean((a * b, x * y) for a, x in left for b, y in right)


def _square(value):
    return _multiply(value, value)


def _alpha_square_times(value, rho2):
    """Multiply a radical sum by alpha squared."""
    root_term = _multiply(((F(1, 2), rho2),), value)
    return _add(root_term, _scale(value, F(-1, 4)))


class Scalar:
    """An exact value p + alpha*r in one positive quadratic field."""

    __slots__ = ("_p", "_r", "rho2")

    def __init__(self, value, rho2):
        """Construct a rational scalar in the field determined by rho2."""
        self.rho2 = _fraction(rho2)
        if self.rho2 <= F(1, 4):
            raise ValueError("rho2 must be greater than 1/4")
        value = _fraction(value)
        self._p = _clean(((value, F(1)),))
        self._r = ()

    @classmethod
    def _from_parts(cls, p, r, rho2):
        value = object.__new__(cls)
        value.rho2 = rho2
        value._p = _clean(p)
        value._r = _clean(r)
        return value

    @classmethod
    def root(cls, value, rho2):
        """Return the nonnegative rational square root sqrt(value) in the field."""
        rho2 = _fraction(rho2)
        if rho2 <= F(1, 4):
            raise ValueError("rho2 must be greater than 1/4")
        value = _fraction(value)
        if value < 0:
            raise ValueError("value under the square root must be nonnegative")
        return cls._from_parts(((F(1), value),), (), rho2)

    @classmethod
    def alpha(cls, rho2):
        """Return the positive generator with alpha^2=(2*sqrt(rho2)-1)/4."""
        rho2 = _fraction(rho2)
        if rho2 <= F(1, 4):
            raise ValueError("rho2 must be greater than 1/4")
        return cls._from_parts((), ((F(1), F(1)),), rho2)

    def _coerce(self, other):
        if isinstance(other, Scalar):
            if self.rho2 != other.rho2:
                raise ValueError("cannot combine scalars from different fields")
            return other
        value = _fraction(other)
        return Scalar(value, self.rho2)

    def __add__(self, other):
        other = self._coerce(other)
        return self._from_parts(_add(self._p, other._p), _add(self._r, other._r), self.rho2)

    __radd__ = __add__

    def __neg__(self):
        return self._from_parts(_negate(self._p), _negate(self._r), self.rho2)

    def __sub__(self, other):
        return self + -self._coerce(other)

    def __rsub__(self, other):
        return self._coerce(other) - self

    def __mul__(self, other):
        other = self._coerce(other)
        rational = _add(
            _multiply(self._p, other._p),
            _alpha_square_times(_multiply(self._r, other._r), self.rho2),
        )
        alpha = _add(_multiply(self._p, other._r), _multiply(self._r, other._p))
        return self._from_parts(rational, alpha, self.rho2)

    __rmul__ = __mul__

    def sign(self):
        """Return the exact sign using radical comparison and sign-aware squaring."""
        sign_p = radical_sign(self._p)
        sign_r = radical_sign(self._r)
        if not sign_p:
            return sign_r
        if not sign_r or sign_p == sign_r:
            return sign_p
        comparison = _add(
            _square(self._p), _negate(_alpha_square_times(_square(self._r), self.rho2))
        )
        squared_sign = radical_sign(comparison)
        return squared_sign if sign_p > 0 else -squared_sign
