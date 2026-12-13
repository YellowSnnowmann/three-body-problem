"""Finite checks linking elliptic traces to note 127 polynomials.

The character-sum interpretation is a hand join to note 179. Enumeration is
limited to the listed small primes and proves no general trace formula.
"""

from math import comb

import pytest

PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)


def _coefficients(prime):
    degree = (prime - 1) // 2
    return tuple(
        (comb(2 * k, k) * pow(pow(4, k, prime), -1, prime)) ** 2 % prime for k in range(degree + 1)
    )


def _trace(prime, y):
    degree = (prime - 1) // 2
    character_sum = 0
    for u in range(prime):
        value = u * (u - 1) * (u - y) % prime
        if value:
            character_sum += 1 if pow(value, degree, prime) == 1 else -1
    return -character_sum % prime


def _poly_identity(prime):
    f = _coefficients(prime)
    degree = len(f) - 1
    derivative = tuple((k + 1) * f[k + 1] % prime for k in range(degree))
    a = tuple((1 + 2 * k) * f[k] % prime for k in range(degree + 1))
    derivative_a = tuple((k + 1) * a[k + 1] % prime for k in range(degree))

    for power in range(degree + 1):
        a_prime = derivative_a[power] if power < degree else 0
        previous_a_prime = derivative_a[power - 1] if 0 < power <= degree else 0
        left = (a_prime - previous_a_prime) % prime
        f_prime = derivative[power] if power < degree else 0
        y_f_prime = power * f[power] if power else 0
        right = (f_prime + y_f_prime + f[power] * pow(2, -1, prime)) % prime
        assert left == right


@pytest.mark.parametrize("prime", PRIMES)
def test_legendre_trace_matches_finite_field_hypergeometric_polynomial(prime):
    degree = (prime - 1) // 2
    coefficients = _coefficients(prime)
    for y in range(2, prime):
        polynomial = sum(
            coefficient * pow(y, k, prime) for k, coefficient in enumerate(coefficients)
        )
        assert _trace(prime, y) == ((-1) ** degree * polynomial) % prime


@pytest.mark.parametrize("prime", PRIMES)
def test_polynomial_differential_identity(prime):
    _poly_identity(prime)
