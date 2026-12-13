"""Exact quadratic resolvent for the Euler linearization in note 114.

I read the exact field operations in ``b_euler_field.py``. The invertibility
of the operator, its dynamical meaning and the forcing terms are hand joins
in note 114. No external sources are used.
"""

from fractions import Fraction as F
from itertools import combinations_with_replacement

import b_euler_field as field


def _element(value):
    if isinstance(value, field.Element):
        return value
    if type(value) not in (int, F):
        raise TypeError("matrix and forcing entries must be exact rationals or field elements")
    return field.rational(value)


def solve(matrix, forcing):
    """Solve ``RATE*W - DW[A z] = forcing`` over the exact rate field.

    The returned tuple lists coefficients of ``z_i*z_j`` in
    ``combinations_with_replacement(range(n), 2)`` order.
    """
    try:
        matrix = tuple(tuple(row) for row in matrix)
        forcing = tuple(forcing)
    except TypeError as exc:
        raise ValueError("matrix and forcing must be finite sequences") from exc
    n = len(matrix)
    if n < 1 or any(len(row) != n for row in matrix):
        raise ValueError("matrix must be a nonempty square matrix")
    monomials = tuple(combinations_with_replacement(range(n), 2))
    if len(forcing) != len(monomials):
        raise ValueError("forcing must have one coefficient per quadratic monomial")

    matrix = tuple(tuple(_element(value) for value in row) for row in matrix)
    forcing = tuple(_element(value) for value in forcing)
    operator = [[field.ZERO for _ in monomials] for _ in monomials]
    index = {monomial: position for position, monomial in enumerate(monomials)}

    for column, (i, j) in enumerate(monomials):
        operator[index[i, j]][column] += field.RATE
        for k in range(n):
            operator[index[min(j, k), max(j, k)]][column] -= matrix[i][k]
            operator[index[min(i, k), max(i, k)]][column] -= matrix[j][k]

    augmented = [[*row, value] for row, value in zip(operator, forcing, strict=True)]
    size = len(monomials)
    for column in range(size):
        pivot = next((row for row in range(column, size) if augmented[row][column]), None)
        if pivot is None:
            raise ValueError("quadratic resolvent is singular")
        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
        divisor = augmented[column][column]
        augmented[column] = [entry / divisor for entry in augmented[column]]
        for row in range(size):
            if row == column:
                continue
            factor = augmented[row][column]
            if factor:
                augmented[row] = [
                    entry - factor * pivot_entry
                    for entry, pivot_entry in zip(augmented[row], augmented[column], strict=True)
                ]
    return tuple(augmented[row][-1] for row in range(size))
