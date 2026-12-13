"""Exact coefficient and modular solve checks for note 151.

The relation between this quadratic operator and the pole argument is a hand
join in note 151. No outside source is used.
"""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_euler_tensor

PRIME = 101
PAIRS = tuple((i, j) for i in range(4) for j in range(i, 4))


def _direct_action(A, coefficients, point, prime):
    """Evaluate A H(v) - DH(v)[A v] directly from ordinary coefficients."""
    values = [value % prime for value in point]
    av = [sum(A[i][j] * values[j] for j in range(4)) % prime for i in range(4)]
    h = []
    derivative = []
    for output in range(4):
        coeffs = coefficients[output * 10 : (output + 1) * 10]
        h_value = 0
        derivative_value = 0
        for coefficient, (i, j) in zip(coeffs, PAIRS, strict=True):
            coefficient %= prime
            h_value += coefficient * values[i] * values[j]
            if i == j:
                derivative_value += 2 * coefficient * values[i] * av[i]
            else:
                derivative_value += coefficient * (values[j] * av[i] + values[i] * av[j])
        h.append(h_value % prime)
        derivative.append(derivative_value % prime)
    ah = [sum(A[i][j] * h[j] for j in range(4)) % prime for i in range(4)]
    return [(ah[i] - derivative[i]) % prime for i in range(4)]


def _evaluate_coefficients(coefficients, point, prime):
    values = [value % prime for value in point]
    return [
        sum(
            coefficient * values[i] * values[j]
            for coefficient, (i, j) in zip(
                coefficients[output * 10 : (output + 1) * 10], PAIRS, strict=True
            )
        )
        % prime
        for output in range(4)
    ]


def test_action_matches_direct_dense_evaluation_including_diagonal_terms():
    A = (
        (2, -3, 5, 7),
        (11, 13, -17, 19),
        (-23, 29, 31, -37),
        (41, -43, 47, 53),
    )
    matrix = b_euler_tensor.action(A, PRIME)
    assert b_euler_tensor.PAIRS == PAIRS
    assert len(matrix) == 40 and all(len(row) == 40 for row in matrix)

    coefficients = [index + 1 for index in range(40)]
    # Ensure the diagonal monomials have nonzero coefficients as well.
    assert all(coefficients[output * 10 + pair] for output in range(4) for pair in (0, 4, 7, 9))
    transformed = [
        sum(matrix[row][column] * coefficients[column] for column in range(40)) % PRIME
        for row in range(40)
    ]

    for point in ((2, 3, 5, 7), (11, 17, 23, 31), (1, 4, 9, 16)):
        actual = _evaluate_coefficients(transformed, point, PRIME)
        expected = _direct_action(A, coefficients, point, PRIME)
        assert actual == expected


def _satisfies(matrix, rhs, solution, prime):
    return all(
        sum(coefficient * value for coefficient, value in zip(row, solution, strict=True)) % prime
        == target % prime
        for row, target in zip(matrix, rhs, strict=True)
    )


def test_rectangular_solver_returns_solutions_for_consistent_systems():
    matrix = [[1, 2, 3], [0, 1, 4], [2, 5, 10], [3, 1, 2]]
    expected = [17, 29, 43]
    rhs = [sum(a * b for a, b in zip(row, expected, strict=True)) % PRIME for row in matrix]
    solution = b_euler_tensor.solve(matrix, rhs, PRIME)

    assert solution is not None
    assert len(solution) == 3
    assert _satisfies(matrix, rhs, solution, PRIME)

    underdetermined = [[1, 2, 3], [2, 4, 6]]
    underdetermined_rhs = [7, 14]
    solution = b_euler_tensor.solve(underdetermined, underdetermined_rhs, PRIME)
    assert solution is not None
    assert _satisfies(underdetermined, underdetermined_rhs, solution, PRIME)


def test_rectangular_solver_returns_none_for_inconsistent_systems():
    assert b_euler_tensor.solve([[1, 2], [2, 4]], [3, 7], PRIME) is None


def test_action_and_solver_reject_invalid_moduli():
    A = [[int(i == j) for j in range(4)] for i in range(4)]
    with pytest.raises(ValueError):
        b_euler_tensor.action(A, 1)
    with pytest.raises(ValueError):
        b_euler_tensor.solve([[1]], [1], 1)
