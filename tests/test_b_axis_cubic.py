"""Finite modular top-degree checks for the cubic residue in note 181.

The sum reduction is a hand join to notes 127 and 181. The listed finite
checks do not prove the coefficient formula for every prime. No outside
sources are used.
"""

from math import comb

import pytest

PRIMES = (11, 13, 17, 19, 23, 29)
MASSES = ((1, 1, 1), (1, 2, 1))


def _trim(poly):
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return poly


def _add(left, right, prime, factor=1):
    result = [0] * max(len(left), len(right))
    for i, value in enumerate(left):
        result[i] += value
    for i, value in enumerate(right):
        result[i] += factor * value
    return _trim([value % prime for value in result])


def _scale(poly, scalar, prime):
    return _trim([scalar * value % prime for value in poly])


def _multiply(left, right, prime):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] = (result[i + j] + a * b) % prime
    return _trim(result)


def _legendre_polynomials(prime):
    degree = prime - 3
    polynomials = [[1], [0, 1]]
    for index in range(1, degree):
        x_times = [0, *polynomials[index]]
        numerator = _add(
            _scale(x_times, 2 * index + 1, prime),
            _scale(polynomials[index - 1], index, prime),
            prime,
            factor=-1,
        )
        polynomials.append(_scale(numerator, pow(index + 1, -1, prime), prime))
    return polynomials


def _derivative(poly, prime):
    if len(poly) == 1:
        return [0]
    return _trim([index * poly[index] % prime for index in range(1, len(poly))])


def _e_polynomial(poly, prime, index):
    derivative = _derivative(poly, prime)
    first = _scale(_multiply(poly, poly, prime), -1, prime)
    derivative_square = _multiply(derivative, derivative, prime)
    weighted = [*derivative_square, 0, 0]
    for power, value in enumerate(derivative_square):
        weighted[power + 2] = (weighted[power + 2] - value) % prime
    weighted = _scale(weighted, pow(index * (index + 1) % prime, -1, prime), prime)
    return _add(first, weighted, prime)


def _moment(a, b, m, index, prime):
    return (
        a * pow(-b * pow(m, -1, prime) % prime, index, prime)
        + b * pow(a * pow(m, -1, prime) % prime, index, prime)
    ) % prime


def _residue_polynomial(masses, prime):
    a, b, c = masses
    a %= prime
    b %= prime
    c %= prime
    m = (a + b) % prime
    n = a * b * pow(m, -1, prime) % prime
    f = m * c * pow(m + c, -1, prime) % prime
    legendre = _legendre_polynomials(prime)
    result = [0]
    for index in range(2, prime - 2):
        product = (
            c**2
            * _moment(a, b, m, index, prime)
            * _moment(a, b, m, prime - 1 - index, prime)
            * pow(2 * n % prime, -1, prime)
        ) % prime
        result = _add(
            result,
            _scale(_e_polynomial(legendre[index], prime, index), product, prime),
            prime,
        )
    for index in range(2, prime - 4):
        product = (
            c**2
            * _moment(a, b, m, index, prime)
            * _moment(a, b, m, prime - 3 - index, prime)
            * pow(2 * f % prime, -1, prime)
        ) % prime
        result = _add(
            result,
            _scale(_e_polynomial(legendre[index + 1], prime, index + 1), product, prime),
            prime,
        )
    return _trim(result)


@pytest.mark.parametrize("prime", PRIMES)
@pytest.mark.parametrize("masses", MASSES)
def test_top_coefficient_matches_note_181_formula(prime, masses):
    a, b, c = masses
    m = a + b
    d = (prime - 1) // 2
    polynomial = _residue_polynomial(masses, prime)
    p_degree = prime - 3
    assert len(polynomial) - 1 == p_degree

    r = -b * pow(a, -1, prime) % prime
    expected = (
        c
        * m**2
        * d
        * (1 - r) ** 2
        * pow(-2 * r % prime, d - 1, prime)
        * comb(2 * d, d)
        * pow(pow(2, d, prime), -1, prime)
    ) % prime
    assert polynomial[p_degree] == expected
