"""Finite-field checks for the quadratic action and obstruction in note 154.

The modular obstruction's characteristic-zero interpretation is a hand join
by reading to note 154.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_euler_vertical


def _evaluate(coefficients, point, prime):
    u, v = point
    monomials = (u * u % prime, u * v % prime, v * v % prime)
    return [
        sum(coefficients[3 * output + index] * monomial for index, monomial in enumerate(monomials))
        % prime
        for output in range(4)
    ]


def _direct_action(coefficients, A, B, point, prime):
    u, v = point
    values = _evaluate(coefficients, point, prime)
    direction = [sum(B[i][j] * point[j] for j in range(2)) % prime for i in range(2)]
    derivative = []
    for output in range(4):
        a, b, c = coefficients[3 * output : 3 * output + 3]
        du = (2 * a * u + b * v) % prime
        dv = (b * u + 2 * c * v) % prime
        derivative.append((du * direction[0] + dv * direction[1]) % prime)
    return [(sum(A[i][j] * values[j] for j in range(4)) - derivative[i]) % prime for i in range(4)]


def _matrix_action(matrix, coefficients, point, prime):
    output_coefficients = [
        sum(matrix[row][column] * coefficients[column] for column in range(12)) % prime
        for row in range(12)
    ]
    return _evaluate(output_coefficients, point, prime)


def test_quadratic_action_matches_direct_evaluations():
    prime = 101
    A = [[2, -1, 3, 5], [4, 0, -2, 1], [7, 6, 1, -3], [-4, 2, 8, 3]]
    B = [[3, -2], [5, 7]]
    operator = b_euler_vertical.action(A, B, prime)

    for basis_index in range(12):
        coefficients = [int(index == basis_index) for index in range(12)]
        for point in ((2, 3), (7, 11), (13, 5)):
            assert _matrix_action(operator, coefficients, point, prime) == _direct_action(
                coefficients, A, B, point, prime
            )


def test_obstruction_at_two_working_primes():
    assert b_euler_vertical.obstruction(181, 19, 28) == [
        102,
        166,
        0,
        150,
        39,
        0,
        114,
        39,
        42,
        162,
        136,
        71,
    ]
    assert b_euler_vertical.obstruction(193, 81, 14) == [
        30,
        97,
        0,
        168,
        136,
        0,
        64,
        162,
        99,
        131,
        60,
        125,
    ]
