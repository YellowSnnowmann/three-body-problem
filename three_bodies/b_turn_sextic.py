"""Exact sign classification for the turn sextic in note 106.

Joins by reading: the sextic expression and the interpretation of a negative
value as a breach are from note 106. This file checks the polynomial sign by
squarefree decomposition and Sturm root counts. No external sources are used.
"""

from fractions import Fraction
from itertools import pairwise


def _fraction(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
        raise TypeError(f"{name} must be an integer or Fraction")
    return Fraction(value)


def coefficients(p, a, b, d, g, r, *, t=1):
    """Return the turn sextic coefficients in ascending powers of x.

    ``t`` is the rational section parameter in ``[0, 1]`` from note 106.
    """
    p, a, b, d, g, r = (
        _fraction(value, name)
        for value, name in zip((p, a, b, d, g, r), ("p", "a", "b", "d", "g", "r"), strict=True)
    )
    t = _fraction(t, "t")
    if not 0 <= t <= 1:
        raise ValueError("t must lie in [0, 1]")
    return (
        p,
        a * t,
        b * t / 2 + g * t**2 / 2 + 3 * r * t**2 / 2,
        a / 6 + d * t / 3,
        b / 8 + g * t / 6 + 3 * r * t / 4,
        d / 10,
        g / 72 + r / 8,
    )


def _trim(poly):
    poly = list(poly)
    while poly and poly[-1] == 0:
        poly.pop()
    return tuple(poly)


def _derivative(poly):
    return _trim(tuple(i * poly[i] for i in range(1, len(poly))))


def _divmod_poly(numerator, denominator):
    numerator = list(_trim(numerator))
    denominator = _trim(denominator)
    if not denominator:
        raise ZeroDivisionError("polynomial division by zero")
    quotient = [Fraction(0)] * max(0, len(numerator) - len(denominator) + 1)
    while len(numerator) >= len(denominator) and numerator:
        offset = len(numerator) - len(denominator)
        factor = numerator[-1] / denominator[-1]
        quotient[offset] = factor
        for index, value in enumerate(denominator):
            numerator[offset + index] -= factor * value
        numerator = list(_trim(numerator))
    return _trim(quotient), tuple(numerator)


def _monic(poly):
    poly = _trim(poly)
    if not poly:
        return ()
    lead = poly[-1]
    return tuple(value / lead for value in poly)


def _gcd(left, right):
    left, right = _trim(left), _trim(right)
    while right:
        _, remainder = _divmod_poly(left, right)
        left, right = right, remainder
    return _monic(left)


def _quotient(dividend, divisor):
    quotient, remainder = _divmod_poly(dividend, divisor)
    if remainder:
        raise ArithmeticError("inexact polynomial quotient")
    return quotient


def _sturm(poly):
    sequence = [_trim(poly), _derivative(poly)]
    while sequence[-1]:
        _, remainder = _divmod_poly(sequence[-2], sequence[-1])
        if not remainder:
            break
        sequence.append(tuple(-value for value in remainder))
    return sequence


def _variations(sequence, negative_infinity):
    signs = []
    for poly in sequence:
        if not poly:
            continue
        sign = 1 if poly[-1] > 0 else -1
        if negative_infinity and (len(poly) - 1) % 2:
            sign = -sign
        signs.append(sign)
    return sum(a != b for a, b in pairwise(signs))


def _real_roots(poly):
    if len(_trim(poly)) <= 1:
        return 0
    seq = _sturm(poly)
    return _variations(seq, True) - _variations(seq, False)


def _odd_multiplicity_roots(poly):
    """Count distinct real roots whose multiplicity in poly is odd."""
    poly = _monic(poly)
    if len(poly) <= 1:
        return 0
    common = _gcd(poly, _derivative(poly))
    remaining = _quotient(poly, common)
    multiplicity = 1
    count = 0
    while len(remaining) > 1:
        shared = _gcd(remaining, common)
        exact_multiplicity = _quotient(remaining, shared)
        if multiplicity % 2:
            count += _real_roots(exact_multiplicity)
        remaining = shared
        common = _quotient(common, shared)
        multiplicity += 1
    return count


def classify(p, a, b, d, g, r, *, t=1):
    """Return ``breach``, ``clear`` or ``unresolved`` for the exact sextic.

    A strictly negative value means breach. Clear requires strict positivity
    everywhere and a nonzero degree-six leading coefficient. Repeated roots
    are handled by squarefree multiplicities before Sturm counting.
    """
    poly = _trim(coefficients(p, a, b, d, g, r, t=t))
    if not poly:
        return "unresolved"

    if _odd_multiplicity_roots(poly):
        return "breach"

    # With no odd-multiplicity real roots the sign is constant off the roots.
    squarefree = _quotient(poly, _gcd(poly, _derivative(poly)))
    roots = _real_roots(squarefree)
    if poly[-1] < 0:
        return "breach"
    if roots:
        return "unresolved"
    return "clear" if len(poly) == 7 else "unresolved"


def planar_margin(e, outer_mass):
    """Return the necessary scaled phase-corrected margin of note 106 section 8.

    The limiting direction is the minor axis, the pair is equal, and the
    total spin is fixed with zero limiting outer spin. Units are D₀/T³.
    """
    e = _fraction(e, "eccentricity")
    mu = _fraction(outer_mass, "outer mass fraction")
    if not (0 < e < 1 and 0 < mu < 1):
        raise ValueError("expected eccentricity and mass fraction strictly between zero and one")
    b = 60 * e * (1 - e)
    g = -180 * mu * e * (1 + e)
    r = 17 * e**2 + 41 * e + 12
    k = g / 72 + r / 8
    y = max(Fraction(0), -(b + g + 3 * r) / (12 * k))
    return k * y**2 * (3 + y / 2)
