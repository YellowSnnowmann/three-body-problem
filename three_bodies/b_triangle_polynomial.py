"""Small sparse polynomial operations for the triangle series in note 161.

The variable convention and use of these truncated expansions are hand joins
to note 161. Coefficients may be rational numbers or outward intervals. No
outside source is used.
"""

from fractions import Fraction as F

from b_clock_interval import Interval

_ZERO = (0, 0, 0, 0)


def _coefficient(value):
    if isinstance(value, bool) or not isinstance(value, (int, F, Interval)):
        raise TypeError("coefficients must be integers, Fractions, or Intervals")
    return value


def _clean(poly):
    try:
        items = poly.items()
    except AttributeError as error:
        raise TypeError("polynomial must be a mapping") from error
    result = {}
    for exponent, coefficient in items:
        if not isinstance(exponent, tuple) or len(exponent) != 4:
            raise ValueError("monomial exponents must be four-tuples")
        if any(type(value) is not int or value < 0 for value in exponent):
            raise ValueError("monomial exponents must be nonnegative integers")
        coefficient = _coefficient(coefficient)
        # Interval has no exact truth value; only discard rational zeroes.
        if type(coefficient) in (int, F) and coefficient == 0:
            continue
        result[exponent] = result.get(exponent, F(0)) + coefficient
    return {
        exponent: coefficient
        for exponent, coefficient in result.items()
        if not (type(coefficient) in (int, F) and coefficient == 0)
    }


def _degree(degree):
    if type(degree) is not int or degree < 0:
        raise ValueError("degree must be a nonnegative integer")
    return degree


def constant(value):
    """Return the constant polynomial with an exact scalar coefficient."""
    value = _coefficient(value)
    if type(value) in (int, F) and value == 0:
        return {}
    return {_ZERO: value}


def variable(index):
    """Return one of the variables X, Y, w1, w2 by zero-based index."""
    if type(index) is not int or not 0 <= index < 4:
        raise ValueError("variable index must be between zero and three")
    exponent = tuple(int(i == index) for i in range(4))
    return {exponent: 1}


def add(*polys):
    """Add sparse polynomials and remove rational zero coefficients."""
    result = {}
    for poly in polys:
        for exponent, coefficient in _clean(poly).items():
            result[exponent] = result.get(exponent, F(0)) + coefficient
    return _clean(result)


def scale(poly, coefficient):
    """Multiply a polynomial by one exact scalar coefficient."""
    coefficient = _coefficient(coefficient)
    result = {}
    for exponent, value in _clean(poly).items():
        product = value * coefficient
        if not (type(product) in (int, F) and product == 0):
            result[exponent] = product
    return result


def multiply(left, right, degree):
    """Multiply and retain only terms of total degree at most ``degree``."""
    degree = _degree(degree)
    left, right = _clean(left), _clean(right)
    result = {}
    for left_exp, left_value in left.items():
        for right_exp, right_value in right.items():
            exponent = tuple(a + b for a, b in zip(left_exp, right_exp, strict=True))
            if sum(exponent) > degree:
                continue
            result[exponent] = result.get(exponent, F(0)) + left_value * right_value
    return _clean(result)


def derivative(poly, index):
    """Differentiate by variable index 0 through 3."""
    if type(index) is not int or not 0 <= index < 4:
        raise ValueError("variable index must be between zero and three")
    result = {}
    for exponent, coefficient in _clean(poly).items():
        power = exponent[index]
        if not power:
            continue
        reduced = list(exponent)
        reduced[index] -= 1
        key = tuple(reduced)
        result[key] = result.get(key, F(0)) + power * coefficient
    return _clean(result)


def homogeneous(poly, degree):
    """Return the homogeneous part of one total degree."""
    degree = _degree(degree)
    return {
        exponent: coefficient
        for exponent, coefficient in _clean(poly).items()
        if sum(exponent) == degree
    }


def evaluate(poly, point):
    """Evaluate at four rational or interval values using power tables."""
    try:
        point = tuple(_coefficient(value) for value in point)
    except TypeError as error:
        raise TypeError("point must contain four exact scalar values") from error
    if len(point) != 4:
        raise ValueError("point must contain four values")
    poly = _clean(poly)
    maxima = tuple(max((exponent[index] for exponent in poly), default=0) for index in range(4))
    powers = []
    for value, maximum in zip(point, maxima, strict=True):
        table = [F(1)]
        for _ in range(maximum):
            table.append(table[-1] * value)
        powers.append(table)

    result = F(0)
    for exponent, coefficient in poly.items():
        term = coefficient
        for index, power in enumerate(exponent):
            term = term * powers[index][power]
        result = result + term
    return result


def power_series(poly, exponent, degree):
    """Return the degree-truncated binomial series ``(1+poly)**exponent``.

    The constant term of ``poly`` must be absent. ``exponent`` is an integer
    or Fraction, and coefficients may be rational numbers or intervals.
    """
    degree = _degree(degree)
    if isinstance(exponent, bool) or not isinstance(exponent, (int, F)):
        raise TypeError("exponent must be an integer or Fraction")
    poly = _clean(poly)
    if _ZERO in poly:
        raise ValueError("poly must have zero constant term")

    result = constant(1)
    term = constant(1)
    coefficient = F(1)
    for order in range(1, degree + 1):
        term = multiply(term, poly, degree)
        coefficient *= (F(exponent) - order + 1) / order
        result = add(result, scale(term, coefficient))
    return result
