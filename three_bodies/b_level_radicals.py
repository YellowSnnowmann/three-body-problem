"""Which number fields can meet the distant motions of note 42?

This checks the elementary rational inequalities of note 45. The field
degree argument, geometry of the assigned distances, and the all-time
bounds for the new motions are hand joins. I read b_match_level and
any_start_map. The latter uses floats only to choose the original fractions.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import permutations
from math import isqrt

import any_start_map
import b_match_level
from what_could_be_kept_map import PAIRS


def _square(x):
    return (
        x >= 0
        and isqrt(x.numerator) ** 2 == x.numerator
        and isqrt(x.denominator) ** 2 == x.denominator
    )


def rank(squares):
    """Dimension of the generated subgroup of positive rational square classes."""
    products = [F(1)]
    dimension = 0
    for x in squares:
        if type(x) not in (int, F) or x <= 0:
            raise ValueError("expected positive rational squared distances")
        if not any(_square(x * y) for y in products):
            products += [x * y for y in products]
            dimension += 1
    return dimension


def shapes(squares, weights, planar):
    """Necessary ordered squared distances at rational states in the rank-three case."""
    if len(squares) != 3 or rank(squares) != 3:
        raise ValueError("three independent square classes required")
    if len(weights) != 3 or any(type(x) not in (int, F) or x <= 0 for x in weights):
        raise ValueError("three positive rational pair weights required")
    candidates = set()
    for perm in permutations(range(3)):
        d = tuple(squares[j] * (F(weights[i]) / weights[j]) ** 2 for i, j in enumerate(perm))
        area16 = sum(d) ** 2 - 2 * sum(y**2 for y in d)
        if area16 > 0 and (not planar or _square(area16)):
            candidates.add(d)
    return candidates


def audit():
    """Check the sample and return ranks, shape counts and field-degree divisors."""
    ranks, counts, divisors = {}, {}, {}
    for number, (_, pairs) in b_match_level.scan().items():
        rows = any_start_map.draw("litmas", number)
        m, p, _ = zip(*rows, strict=True)
        squared = [sum((x - y) ** 2 for x, y in zip(p[i], p[j], strict=True)) for i, j in PAIRS]
        weights = [m[i] * m[j] for i, j in PAIRS]
        ranks[number] = rank(squared)
        if ranks[number] == 3:
            possible = shapes(squared, weights, len(p[0]) == 2)
            if tuple(squared) not in possible:
                raise ArithmeticError("missing original shape")
            counts[number] = len(possible)
        for level in pairs:
            gap = level.b.lo * (level.h_min.lo**2 / F(2002, 1000) - F(154, 100))
            outer = level.c * (1 - level.c)
            if gap <= 0 or not all(
                (outer / gap) ** 2 * d < w**2 for d, w in zip(squared, weights, strict=True)
            ):
                raise ArithmeticError(f"insufficient gap on {number}")
            divisors[number, level.pair] = 2 ** (ranks[number] - 1)
    return ranks, counts, divisors


if __name__ == "__main__":
    ranks, counts, divisors = audit()
    print("Square class ranks", Counter(ranks.values()))
    print("Remaining shapes at rank three", Counter(counts.values()))
    print("Required degree divisors on the constructed motions", Counter(divisors.values()))
