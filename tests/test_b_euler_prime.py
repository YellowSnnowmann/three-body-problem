"""Exact prime support checks for the Euler quartic in note 150.

The reduction from note 65's quartic to modular roots and its use in the
arithmetic argument are hand joins in note 150. No outside source is used.
"""

import sys
from math import isqrt
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_euler_prime

_D_NUMERATOR = 60224
_D_DENOMINATOR = 27675


def _primes_through(limit):
    for value in range(2, limit + 1):
        if all(value % divisor for divisor in range(2, isqrt(value) + 1)):
            yield value


def _brute_root(prime):
    d = _D_NUMERATOR * pow(_D_DENOMINATOR, -1, prime) % prime
    quadratic = (2 - d) % prime
    constant = (1 + 2 * d) * (1 - d) % prime
    return any(
        (pow(root, 4, prime) + quadratic * pow(root, 2, prime) + constant) % prime == 0
        for root in range(prime)
    )


def test_has_root_matches_brute_force_for_primes_through_500():
    for prime in _primes_through(500):
        if _D_DENOMINATOR % prime:
            assert b_euler_prime.has_root(prime) == _brute_root(prime)


def test_supported_part_keeps_full_powers_of_only_supported_listed_primes():
    number = 2**3 * 3 * 5**2 * 7**2 * 11 * 13**2 * 19**3 * 41
    primes = (2, 2, 3, 5, 7, 11, 13, 19, 41)

    assert b_euler_prime.supported_part(number, primes) == 2**3 * 11 * 19**3
    assert b_euler_prime.supported_part(number, (7, 13, 7)) == 1
    assert b_euler_prime.supported_part(number, ()) == 1


@pytest.mark.parametrize("prime", (0, 1, 3, 5, 41))
def test_has_root_rejects_out_of_domain_or_denominator_primes(prime):
    with pytest.raises(ValueError):
        b_euler_prime.has_root(prime)


def test_supported_part_ignores_denominator_factor_candidates():
    assert b_euler_prime.supported_part(15, (3, 5, 3)) == 1
