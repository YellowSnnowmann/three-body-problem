"""Sparse exact Fourier-Taylor algebra for the launch series in note 77.

The connection of these formal operations to the launch dynamics is a hand
join. Coefficients are exact Fractions throughout.
"""

from collections import defaultdict
from fractions import Fraction as F

Key = tuple[int, int, int, int, int, int, int, int, int, int, int, int, int]
Polynomial = dict[Key, F]
_ZERO_KEY: Key = (0,) * 13


def _fraction(value):
    if type(value) not in (int, F):
        raise TypeError("integer or Fraction coefficients required")
    return F(value)


def _weight(key):
    return 6 * sum(key[:5]) + 3 * sum(key[5:8]) + sum(key[8:11])


def _imaginary_power(key, exponent):
    """Multiply a key's i power by i**exponent, returning sign and bit."""
    total = (key[12] + exponent) % 4
    return (-1 if total >= 2 else 1), total % 2


def constant(value):
    """Return the constant polynomial with the given rational coefficient."""
    coefficient = _fraction(value)
    return {} if not coefficient else {_ZERO_KEY: coefficient}


def variable(index):
    """Return Taylor variable ``index`` for indices 0 through 10."""
    if type(index) is not int or not 0 <= index <= 10:
        raise ValueError("Taylor variable index must be between 0 and 10")
    key = [0] * 13
    key[index] = 1
    return {tuple(key): F(1)}


def harmonic(frequency, imag=0):
    """Return ``i**imag * exp(i*frequency*theta)``."""
    if type(frequency) is not int or type(imag) is not int or imag not in (0, 1):
        raise ValueError("integer frequency and imaginary bit 0 or 1 required")
    key = [0] * 13
    key[11], key[12] = frequency, imag
    return {tuple(key): F(1)}


def add(*polynomials):
    """Add sparse polynomials and remove zero coefficients."""
    result = defaultdict(F)
    for polynomial in polynomials:
        for key, value in polynomial.items():
            result[key] += value
    return {key: value for key, value in result.items() if value}


def scale(polynomial, coefficient):
    """Scale a polynomial by an exact rational."""
    coefficient = _fraction(coefficient)
    if not coefficient:
        return {}
    return {key: coefficient * value for key, value in polynomial.items() if coefficient * value}


def trim(polynomial, limit):
    """Keep terms whose Taylor weight is at most ``limit``."""
    if type(limit) is not int:
        raise TypeError("integer weight limit required")
    return {key: value for key, value in polynomial.items() if _weight(key) <= limit}


def mul(left, right, limit):
    """Multiply sparse polynomials, pruning above the requested weight."""
    if type(limit) is not int:
        raise TypeError("integer weight limit required")
    left_terms = defaultdict(list)
    right_terms = defaultdict(list)
    for key, value in left.items():
        weight = _weight(key)
        if weight <= limit:
            left_terms[weight].append((key, value))
    for key, value in right.items():
        weight = _weight(key)
        if weight <= limit:
            right_terms[weight].append((key, value))

    result = defaultdict(F)
    right_weights = sorted(right_terms)
    for left_weight, left_group in left_terms.items():
        for right_weight in right_weights:
            if left_weight + right_weight > limit:
                break
            for left_key, left_value in left_group:
                for right_key, right_value in right_terms[right_weight]:
                    powers = tuple(
                        a + b for a, b in zip(left_key[:11], right_key[:11], strict=True)
                    )
                    frequency = left_key[11] + right_key[11]
                    imag_sign, imag_bit = _imaginary_power(left_key, right_key[12])
                    key = (*powers, frequency, imag_bit)
                    result[key] += left_value * right_value * imag_sign
    return {key: value for key, value in result.items() if value}


def deriv(polynomial, index):
    """Differentiate by Taylor variable 0..10 or Fourier angle 11."""
    if type(index) is not int or not 0 <= index <= 11:
        raise ValueError("derivative index must be between 0 and 11")
    result = defaultdict(F)
    for key, value in polynomial.items():
        if index < 11:
            power = key[index]
            if not power:
                continue
            derived_key = list(key)
            derived_key[index] -= 1
            result[tuple(derived_key)] += value * power
        else:
            frequency = key[11]
            if not frequency:
                continue
            sign, imag_bit = _imaginary_power(key, 1)
            derived_key = (*key[:12], imag_bit)
            result[derived_key] += value * frequency * sign
    return {key: value for key, value in result.items() if value}


def mean(polynomial):
    """Keep the zero Fourier-frequency part of a polynomial."""
    return {key: value for key, value in polynomial.items() if key[11] == 0}


def primitive(polynomial):
    """Take the zero-mean Fourier primitive, dropping the zero mode."""
    result = {}
    for key, value in polynomial.items():
        frequency = key[11]
        if not frequency:
            continue
        sign, imag_bit = _imaginary_power(key, 3)
        primitive_key = (*key[:12], imag_bit)
        result[primitive_key] = value * sign / frequency
    return {key: value for key, value in result.items() if value}


def evaluate(polynomial):
    """Evaluate at all Taylor variables zero and theta zero, requiring real output."""
    real, imaginary = F(0), F(0)
    for key, value in polynomial.items():
        if any(key[:11]):
            continue
        if key[12]:
            imaginary += value
        else:
            real += value
    if imaginary:
        raise ValueError("evaluation has a nonzero imaginary sum")
    return real
