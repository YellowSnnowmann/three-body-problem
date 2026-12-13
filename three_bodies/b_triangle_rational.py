"""Farey-gap certificates for rational intervals in note 164.

The use of these gaps in the triangle argument is a hand join to note 164.
This module checks each returned certificate with exact integer arithmetic;
no outside source is used.
"""

from fractions import Fraction as F


def _fraction(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, F)):
        raise TypeError(f"{name} must be an integer or Fraction")
    return F(value)


def _neighbor(candidate, bound, direction):
    """Return the furthest Farey neighbor toward direction under denominator bound."""
    numerator, denominator = candidate.numerator, candidate.denominator
    if denominator == 1:
        neighbor_denominator = bound
    else:
        inverse = pow(numerator % denominator, -1, denominator)
        residue = (-inverse if direction > 0 else inverse) % denominator
        if residue == 0:
            neighbor_denominator = bound - bound % denominator
        else:
            neighbor_denominator = residue + (bound - residue) // denominator * denominator
    if direction > 0:
        neighbor_numerator = (numerator * neighbor_denominator + 1) // denominator
    else:
        neighbor_numerator = (numerator * neighbor_denominator - 1) // denominator
    return F(neighbor_numerator, neighbor_denominator)


def _verify_gap(left, right, lo, hi, bound):
    return (
        left < lo <= hi < right
        and left.denominator <= bound
        and right.denominator <= bound
        and right.numerator * left.denominator - left.numerator * right.denominator == 1
        and left.denominator + right.denominator > bound
    )


def obstruction(lo, hi, B):
    """Return a checked Farey gap, or ``None`` if the midpoint candidate is inside.

    The candidate is ``midpoint.limit_denominator(B)``. A returned pair
    ``(left, right)`` strictly encloses ``[lo, hi]``; its determinant is one,
    each denominator is at most ``B``, and their sum exceeds ``B``.
    """
    lo, hi = _fraction(lo, "lo"), _fraction(hi, "hi")
    if lo > hi:
        raise ValueError("lo must not exceed hi")
    if type(B) is not int or B <= 0:
        raise ValueError("B must be a positive integer")

    candidate = ((lo + hi) / 2).limit_denominator(B)
    if lo <= candidate <= hi:
        return None

    if candidate < lo:
        left = candidate
        right = _neighbor(candidate, B, 1)
    else:
        left = _neighbor(candidate, B, -1)
        right = candidate
    if not _verify_gap(left, right, lo, hi, B):
        raise ArithmeticError("failed to construct a Farey gap certificate")
    return left, right
