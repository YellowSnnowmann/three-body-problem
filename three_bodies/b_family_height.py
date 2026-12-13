"""Primitive Plücker height of a rational row space in note 134.

Clearing denominators, taking the gcd, and the link from this height to the
family argument are hand joins. This helper uses only exact arithmetic.
"""

from fractions import Fraction as F
from itertools import combinations, permutations
from math import gcd, lcm


def _determinant(matrix):
    size = len(matrix)
    total = F(0)
    for order in permutations(range(size)):
        inversions = sum(order[i] > order[j] for i in range(size) for j in range(i + 1, size))
        term = F(-1 if inversions % 2 else 1)
        for row, column in enumerate(order):
            term *= matrix[row][column]
        total += term
    return total


def plucker_height(rows):
    """Return the max absolute primitive maximal minor for one to four rational rows."""
    try:
        rows = tuple(tuple(row) for row in rows)
    except TypeError as exc:
        raise TypeError("rows must be an iterable of row vectors") from exc
    if not 1 <= len(rows) <= 4 or any(len(row) != 8 for row in rows):
        raise ValueError("expected one to four rows of length eight")
    if any(type(value) not in (int, F) for row in rows for value in row):
        raise TypeError("row entries must be integers or Fractions")

    rational_rows = tuple(tuple(F(value) for value in row) for row in rows)
    minors = tuple(
        _determinant(tuple(tuple(row[column] for column in columns) for row in rational_rows))
        for columns in combinations(range(8), len(rows))
    )
    nonzero = tuple(minor for minor in minors if minor)
    if not nonzero:
        raise ValueError("rows must be linearly independent")

    denominator = lcm(*(minor.denominator for minor in nonzero))
    integers = tuple(int(minor * denominator) for minor in nonzero)
    content = 0
    for value in integers:
        content = gcd(content, abs(value))
    return max(abs(value // content) for value in integers)
