"""Finite modular check of the polar sum in note 177, using note 127.

The conversion of Legendre values to the residue sums is a finite modular
calculation. Its relation to the polar expansion in note 127 is a hand join;
these checks establish only the tested primes and masses, not the conjecture
for all primes or all orbits. No external sources are used.
"""

from math import isqrt

from b_critical_energy import _fraction


def _prime(p):
    if p < 2 or p % 2 == 0:
        return p == 2
    return all(p % divisor for divisor in range(3, isqrt(p) + 1, 2))


def _modular(value, prime):
    value = _fraction(value)
    denominator = value.denominator % prime
    if denominator == 0:
        raise ValueError("prime divides an input denominator")
    return value.numerator * pow(denominator, -1, prime) % prime


def _parameters(a, b, c, prime):
    if type(prime) is not int or prime < 11 or not _prime(prime):
        raise ValueError("a prime p >= 11 is required")
    exact = tuple(_fraction(value) for value in (a, b, c))
    if any(value <= 0 for value in exact):
        raise ValueError("masses must be positive")
    a, b, c = (_modular(value, prime) for value in exact)
    m = (a + b) % prime
    if not a or not b or not c or not m:
        raise ValueError("prime is bad for the mass parameters")
    if not (m + c) % prime:
        raise ValueError("prime is bad for m+c")
    n = b * a * pow(m, -1, prime) % prime
    f = m * c * pow(m + c, -1, prime) % prime
    if not n or not f:
        raise ValueError("prime is bad for n or f")
    return a, b, c, m, n, f


def legendre_values(prime):
    """Return ``E_j(0)`` modulo prime for j=0 through p-1."""
    if type(prime) is not int or prime < 11 or not _prime(prime):
        raise ValueError("a prime p >= 11 is required")
    values = [0] * prime
    derivatives = [0] * prime
    values[0] = 1
    if prime > 1:
        values[1] = 0
        derivatives[1] = 1
    for j in range(1, prime - 1):
        inverse = pow(j + 1, -1, prime)
        values[j + 1] = -j * values[j - 1] * inverse % prime
        derivatives[j + 1] = ((2 * j + 1) * values[j] - j * derivatives[j - 1]) * inverse % prime

    result = [prime - 1] * prime
    for j in range(1, prime - 1):
        denominator = j * (j + 1) % prime
        result[j] = (-(values[j] ** 2) + derivatives[j] ** 2 * pow(denominator, -1, prime)) % prime
    return tuple(result)


def _moment(a, b, m, degree, prime):
    return (
        a * pow(-b * pow(m, -1, prime) % prime, degree, prime)
        + b * pow(a * pow(m, -1, prime) % prime, degree, prime)
    ) % prime


def residue(a, b, c, prime):
    """Evaluate the three-contribution residue ``U_p`` modulo a good prime."""
    a, b, c, m, n, f = _parameters(a, b, c, prime)
    e = legendre_values(prime)
    first = -c * _moment(a, b, m, prime - 3, prime) * (m + c) * pow(2, -1, prime)
    inner = sum(
        _moment(a, b, m, ell, prime) * _moment(a, b, m, prime - 1 - ell, prime) * e[ell]
        for ell in range(2, prime - 2)
    )
    outer = sum(
        _moment(a, b, m, ell, prime) * _moment(a, b, m, prime - 3 - ell, prime) * e[ell + 1]
        for ell in range(2, prime - 4)
    )
    return (
        first
        + c**2 * inner * pow(2 * n % prime, -1, prime)
        + c**2 * outer * pow(2 * f % prime, -1, prime)
    ) % prime


def conjectured_residue(a, b, c, prime):
    """Evaluate the proposed closed residue formula modulo a good prime."""
    a, b, c, m, _, _ = _parameters(a, b, c, prime)
    e = legendre_values(prime)
    ratio = -b * pow(a, -1, prime) % prime
    series = sum(pow(ratio, i, prime) * e[i] for i in range(prime)) % prime
    bracket = (m**2 * pow(a * b % prime, -1, prime) + series) % prime
    return (-c * m**2 * bracket) % prime
