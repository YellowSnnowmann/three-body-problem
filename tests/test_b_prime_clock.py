"""Finite modular checks for the prime-order Legendre and moment identities.

The passage from these congruences to the hand argument in note 124 is joined
by reading; this file checks only the stated finite exact identities.
"""

from fractions import Fraction as F
from math import isqrt


def _primes(lo, hi):
    return tuple(
        value
        for value in range(lo, hi + 1)
        if all(value % divisor for divisor in range(2, isqrt(value) + 1))
    )


def _legendre_mod(prime):
    """Return P_0 through P_(p-1), as low-to-high coefficients mod p."""
    previous, current = (1,), (0, 1)
    values = [previous, current]
    for degree in range(1, prime - 1):
        shifted = [0, *current]
        width = max(len(shifted), len(previous))
        numerator = [0] * width
        for index in range(width):
            x_term = shifted[index] if index < len(shifted) else 0
            old_term = previous[index] if index < len(previous) else 0
            numerator[index] = ((2 * degree + 1) * x_term - degree * old_term) % prime
        inverse = pow(degree + 1, -1, prime)
        following = tuple((coefficient * inverse) % prime for coefficient in numerator)
        while len(following) > 1 and following[-1] == 0:
            following = following[:-1]
        values.append(following)
        previous, current = current, following
    return values


def _mod_fraction(value, prime):
    value = F(value)
    if value.denominator % prime == 0:
        raise ValueError("fraction denominator must be invertible modulo p")
    return value.numerator * pow(value.denominator, -1, prime) % prime


def test_legendre_recurrence_identities_for_every_prime_through_101():
    for prime in _primes(5, 101):
        legendre = _legendre_mod(prime)
        assert legendre[prime - 1] == (1,)
        assert legendre[prime - 2] == (0, 1)


def test_prime_moment_congruence_for_integer_and_rational_parameters():
    examples = (
        (F(1), F(2)),
        (F(2), F(3)),
        (F(3, 2), F(5, 3)),
        (F(7, 5), F(11, 4)),
    )
    for prime in _primes(5, 101):
        for a, b in examples:
            try:
                am, bm = _mod_fraction(a, prime), _mod_fraction(b, prime)
            except ValueError:
                continue
            total = (am + bm) % prime
            if not am or not bm or not total:
                continue
            moment = am * pow(-bm * pow(total, -1, prime), prime - 2, prime)
            moment += bm * pow(am * pow(total, -1, prime), prime - 2, prime)
            moment %= prime
            right = (bm - am) * total**2 * pow(am * bm % prime, -1, prime)
            assert moment == right % prime
