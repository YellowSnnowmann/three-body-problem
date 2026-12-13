"""Sparse exact polynomials for the clock calculation in note 122.

Joins by reading: the coefficient convention and polynomial identities are
from note 122; dictionary operations below perform the exact algebra. No
external sources are used.
"""

from fractions import Fraction
from typing import TypeAlias

Monomial: TypeAlias = tuple[str, ...]
Poly: TypeAlias = dict[Monomial, Fraction]


def _fraction(value, label):
    if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
        raise TypeError(f"{label} must be an integer or Fraction")
    return Fraction(value)


def _clean(poly):
    """Validate and normalize a sparse polynomial, dropping zero terms."""
    result = {}
    for monomial, coefficient in poly.items():
        if not isinstance(monomial, tuple) or any(not isinstance(name, str) for name in monomial):
            raise TypeError("monomial keys must be tuples of variable names")
        if tuple(sorted(monomial)) != monomial:
            raise ValueError("monomial variable names must be sorted")
        coefficient = _fraction(coefficient, "coefficient")
        if coefficient:
            result[monomial] = coefficient
    return result


def constant(value):
    """Return the exact constant polynomial for an integer or Fraction."""
    value = _fraction(value, "value")
    return {(): value} if value else {}


def variable(name):
    """Return the polynomial consisting of one named variable."""
    if not isinstance(name, str):
        raise TypeError("variable name must be a string")
    return {(name,): Fraction(1)}


def add(*polys):
    """Add sparse polynomials, with no arguments denoting zero."""
    result = {}
    for poly in polys:
        for monomial, coefficient in _clean(poly).items():
            result[monomial] = result.get(monomial, Fraction(0)) + coefficient
    return {monomial: coefficient for monomial, coefficient in result.items() if coefficient}


def scale(poly, factor):
    """Multiply a sparse polynomial by an exact rational factor."""
    factor = _fraction(factor, "factor")
    return {
        monomial: coefficient * factor
        for monomial, coefficient in _clean(poly).items()
        if coefficient * factor
    }


def multiply(*polys):
    """Multiply sparse polynomials; no arguments return the constant one."""
    result = {(): Fraction(1)}
    for poly in polys:
        factor = _clean(poly)
        product = {}
        for left, a in result.items():
            for right, b in factor.items():
                monomial = tuple(sorted(left + right))
                product[monomial] = product.get(monomial, Fraction(0)) + a * b
        result = {monomial: coefficient for monomial, coefficient in product.items() if coefficient}
    return result


def derivative(poly, name):
    """Differentiate by one variable name."""
    if not isinstance(name, str):
        raise TypeError("variable name must be a string")
    result = {}
    for monomial, coefficient in _clean(poly).items():
        exponent = monomial.count(name)
        if exponent:
            remaining = list(monomial)
            remaining.remove(name)
            key = tuple(remaining)
            result[key] = result.get(key, Fraction(0)) + exponent * coefficient
    return {monomial: coefficient for monomial, coefficient in result.items() if coefficient}


def evaluate(poly, values):
    """Evaluate at a mapping of variable names to exact rational values."""
    exact_values = {name: _fraction(value, f"value for {name}") for name, value in values.items()}
    result = Fraction(0)
    for monomial, coefficient in _clean(poly).items():
        term = coefficient
        for name in monomial:
            if name not in exact_values:
                raise KeyError(f"missing value for variable {name!r}")
            term *= exact_values[name]
        result += term
    return result
