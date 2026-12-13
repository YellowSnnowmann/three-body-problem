"""Exact rank tests for projected Euler frames at the origin, note 155.

The identification of the two algebraic rows with the Euler eigenspace
projections, and their use as a frame test, are hand joins to note 155. The
quartic arithmetic and rank tests here are exact. No outside source is used.
"""

from fractions import Fraction as F

from b_euler_field import Element
from b_euler_jet import _row


def _columns(values):
    try:
        columns = tuple(values)
    except TypeError as error:
        raise TypeError("columns must be a sequence of rational 6-vectors") from error
    if not 3 <= len(columns) <= 6:
        raise ValueError("columns must contain three to six vectors")

    result = []
    for column in columns:
        if not isinstance(column, (tuple, list)) or len(column) != 6:
            raise ValueError("each column must have six rational entries")
        if any(type(value) not in (int, F) for value in column):
            raise TypeError("column entries must be exact rationals")
        result.append(tuple(F(value) for value in column))
    return tuple(result)


def _rank(rows):
    matrix = [list(row) for row in rows]
    if not matrix:
        return 0
    height, width = len(matrix), len(matrix[0])
    pivot_row = 0
    for column in range(width):
        pivot = next((row for row in range(pivot_row, height) if matrix[row][column]), None)
        if pivot is None:
            continue
        matrix[pivot_row], matrix[pivot] = matrix[pivot], matrix[pivot_row]
        divisor = matrix[pivot_row][column]
        matrix[pivot_row] = [value / divisor for value in matrix[pivot_row]]
        for row in range(height):
            if row == pivot_row:
                continue
            factor = matrix[row][column]
            if factor:
                matrix[row] = [
                    value - factor * pivot
                    for value, pivot in zip(matrix[row], matrix[pivot_row], strict=True)
                ]
        pivot_row += 1
        if pivot_row == height:
            break
    return pivot_row


def _conjugate_rate(value):
    """Evaluate an element at ``-lambda`` using the even quartic relation."""
    a, b, c, d = value.coeffs
    return Element((a, -b, c, -d))


def admissible(columns):
    """Test whether rational columns form a frame with rank-two growing projection.

    ``columns`` contains three to six rational six-vectors in ``(x,y,p,q,z,k)``
    order. Return false unless they are independent over Q and their two
    horizontal projections at ``+lambda`` and ``-lambda`` have rank two over
    the Euler quartic field.
    """
    columns = _columns(columns)
    if _rank(columns) != len(columns):
        return False

    plus = [_row(column[:4]) for column in columns]
    minus = [_conjugate_rate(value) for value in plus]
    for first in range(len(columns)):
        for second in range(first + 1, len(columns)):
            if plus[first] * minus[second] - plus[second] * minus[first]:
                return True
    return False
