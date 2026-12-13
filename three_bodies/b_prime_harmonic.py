"""Exact cosine coefficients for prime-order multipoles, note 74.

I read AGENTS.md. The multipole interpretation and the congruence reduction
are hand joins; this module performs the stated rational and modular
arithmetic. No external sources are used.
"""

from fractions import Fraction as F
from math import comb


def _prime(p):
    if type(p) is not int or p < 7 or p % 2 == 0:
        raise ValueError("an odd prime at least 7 is required")
    divisor = 3
    while divisor * divisor <= p:
        if p % divisor == 0:
            raise ValueError("an odd prime at least 7 is required")
        divisor += 2
    return p


def _fraction(alpha):
    if type(alpha) not in (int, F):
        raise TypeError("an integer or Fraction alpha is required")
    alpha = F(alpha)
    if not 0 < alpha < 1:
        raise ValueError("alpha must lie strictly between zero and one")
    return alpha


def degree_p_coefficient(p, alpha):
    """Return the signed degree-p cosine coefficient for mass fraction alpha."""
    p = _prime(p)
    alpha = _fraction(alpha)
    gamma = 1 - alpha
    nu = alpha * gamma
    return F(2 * comb(2 * p, p), 4**p) * nu * (alpha ** (p - 1) - gamma ** (p - 1))


def degree_p_plus_two_coefficient(p, alpha):
    """Return the signed degree-(p+2), cos(p theta) coefficient."""
    p = _prime(p)
    alpha = _fraction(alpha)
    gamma = 1 - alpha
    nu = alpha * gamma
    return F(comb(2 * p + 2, p + 1), 4 ** (p + 1)) * nu * (alpha ** (p + 1) - gamma ** (p + 1))


def modulo_p(value, p):
    """Reduce a rational modulo p, requiring its denominator to be a unit."""
    p = _prime(p)
    if type(value) not in (int, F):
        raise TypeError("an integer or Fraction value is required")
    value = F(value)
    if value.denominator % p == 0:
        raise ValueError("rational denominator is not a unit modulo p")
    return value.numerator * pow(value.denominator, -1, p) % p
