"""Signed radical sums shared by the high-binding tests of notes 79 and 117.

The linear independence of distinct rational square classes is a hand join
as in note 79. I read the original comparison in b_high_binding. No external
sources are used.
"""

from math import isqrt

from b_critical_energy import _rational_sqrt


def radical_sign(terms):
    """Compare a sum of rational multiples of nonnegative square roots with zero."""
    """Sign of a sum of coefficients times positive square roots."""
    combined = {}
    for a, x in terms:
        if not a or not x:
            continue
        for rep in combined:
            factor = _rational_sqrt(x / rep)
            if factor is not None:
                combined[rep] += a * factor
                break
        else:
            combined[x] = a
    terms = [(a, x) for x, a in combined.items() if a]
    if not terms:
        return 0
    bits = 16
    while True:
        value = sum(a * isqrt((x.numerator << (2 * bits)) // x.denominator) for a, x in terms)
        if abs(value) > sum(abs(a) for a, _ in terms):
            return 1 if value > 0 else -1
        bits *= 2
