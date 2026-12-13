"""Exact arithmetic in the quartic growth-rate field for note 70.

I read note 69 and the field generator in note 65. Irreducibility of the
quartic and identification of its positive root with the growth rate are
hand joins from note 65. All operations here use rational arithmetic.
"""

from dataclasses import dataclass
from fractions import Fraction as F

from b_euler_exit import MODE, _cubic

_LAMBDA2 = MODE - 2
_CONSTANT = (1 + 2 * MODE) * (MODE - 1)


def rational(value):
    """Embed an integer or Fraction into the field."""
    if type(value) not in (int, F):
        raise TypeError("integer or Fraction required")
    return Element((F(value), F(0), F(0), F(0)))


@dataclass(frozen=True, eq=False)
class Element:
    """An element of Q[lambda], with coefficients in ascending order."""

    coeffs: tuple[F, F, F, F]

    def __post_init__(self):
        if len(self.coeffs) != 4 or any(type(value) not in (int, F) for value in self.coeffs):
            raise TypeError("four exact rational coefficients required")
        object.__setattr__(self, "coeffs", tuple(F(value) for value in self.coeffs))

    @staticmethod
    def _coerce(value):
        if isinstance(value, Element):
            return value
        return rational(value)

    def __add__(self, other):
        other = self._coerce(other)
        return Element(tuple(a + b for a, b in zip(self.coeffs, other.coeffs, strict=True)))

    def __radd__(self, other):
        return self + other

    def __neg__(self):
        return Element(tuple(-value for value in self.coeffs))

    def __sub__(self, other):
        return self + -self._coerce(other)

    def __rsub__(self, other):
        return self._coerce(other) - self

    def __mul__(self, other):
        other = self._coerce(other)
        product = [F(0)] * 7
        for i, left in enumerate(self.coeffs):
            for j, right in enumerate(other.coeffs):
                product[i + j] += left * right
        for degree in range(6, 3, -1):
            coefficient = product[degree]
            product[degree] = 0
            product[degree - 2] += coefficient * _LAMBDA2
            product[degree - 4] += coefficient * _CONSTANT
        return Element(tuple(product[:4]))

    def __rmul__(self, other):
        return self * other

    def inverse(self):
        """Return the inverse by exact Gaussian elimination over Q."""
        if not any(self.coeffs):
            raise ZeroDivisionError("zero has no inverse")
        columns = [(self * Element(tuple(int(i == j) for i in range(4)))).coeffs for j in range(4)]
        matrix = [
            [columns[column][row] for column in range(4)] + [F(int(row == 0))] for row in range(4)
        ]
        for column in range(4):
            pivot = next((row for row in range(column, 4) if matrix[row][column]), None)
            if pivot is None:
                raise ZeroDivisionError("element is not invertible in this quotient")
            matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
            divisor = matrix[column][column]
            matrix[column] = [entry / divisor for entry in matrix[column]]
            for row in range(4):
                if row == column:
                    continue
                factor = matrix[row][column]
                matrix[row] = [
                    entry - factor * pivot_entry
                    for entry, pivot_entry in zip(matrix[row], matrix[column], strict=True)
                ]
        return Element(tuple(matrix[row][4] for row in range(4)))

    def __truediv__(self, other):
        return self * self._coerce(other).inverse()

    def __rtruediv__(self, other):
        return self._coerce(other) * self.inverse()

    def __pow__(self, exponent, modulo=None):
        if modulo is not None or type(exponent) is not int:
            raise TypeError("integer exponent required")
        if exponent < 0:
            return self.inverse() ** (-exponent)
        result, factor = ONE, self
        while exponent:
            if exponent & 1:
                result *= factor
            factor *= factor
            exponent >>= 1
        return result

    def sign(self):
        """Return the exact sign at the positive growth-rate root."""
        if not any(self.coeffs):
            return 0
        return _cubic(self.coeffs)[0]

    def __bool__(self):
        return any(self.coeffs)

    def __eq__(self, other):
        try:
            return self.coeffs == self._coerce(other).coeffs
        except TypeError:
            return False

    def __hash__(self):
        if not any(self.coeffs[1:]):
            return hash(self.coeffs[0])
        return hash(self.coeffs)


ZERO = rational(0)
ONE = rational(1)
RATE = Element((F(0), F(1), F(0), F(0)))
