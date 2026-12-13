"""Sparse interval normal-form checks for note 161."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_triangle_linear
from b_clock_interval import Interval

BITS = 100
T_EXACT = ((F(3), F(0)), (F(0), F(5)))
T = tuple(tuple(Interval(value, BITS) for value in row) for row in T_EXACT)


def _add(polynomial, exponent, value):
    polynomial[exponent] = polynomial.get(exponent, F(0)) + value


def _operator_source(T_matrix, vector_polynomials):
    """Build DB[diag(J,T)z]-(-2J-T)B over exact rational coefficients."""
    A = (
        (F(0), F(-1), F(0), F(0)),
        (F(1), F(0), F(0), F(0)),
        (F(0), F(0), T_matrix[0][0], T_matrix[0][1]),
        (F(0), F(0), T_matrix[1][0], T_matrix[1][1]),
    )
    V = (
        (F(0), F(2)),
        (F(-2), F(0)),
    )
    V = tuple(tuple(V[i][j] - T_matrix[i][j] for j in range(2)) for i in range(2))
    result = [{}, {}]
    for output in range(2):
        for source_component in range(2):
            for exponent, coefficient in vector_polynomials[source_component].items():
                if output == source_component:
                    for variable, power in enumerate(exponent):
                        if not power:
                            continue
                        for target_variable in range(4):
                            rate = A[variable][target_variable]
                            if not rate:
                                continue
                            target = list(exponent)
                            target[variable] -= 1
                            target[target_variable] += 1
                            _add(result[output], tuple(target), coefficient * power * rate)
                _add(
                    result[output],
                    exponent,
                    -V[output][source_component] * coefficient,
                )
    return result


def _degree_monomials(degree):
    return tuple(
        (x1, x2, w1, degree - x1 - x2 - w1)
        for x1 in range(degree + 1)
        for x2 in range(degree - x1 + 1)
        for w1 in range(degree - x1 - x2 + 1)
    )


def test_solver_recovers_a_known_sparse_homogeneous_vector():
    known = [
        {
            (2, 0, 0, 0): F(1, 3),
            (1, 0, 1, 0): F(-2, 5),
            (0, 0, 1, 1): F(1),
        },
        {
            (0, 2, 0, 0): F(-1, 7),
            (0, 1, 0, 1): F(3, 4),
            (0, 0, 0, 2): F(2, 9),
        },
    ]
    rhs = _operator_source(T_EXACT, known)
    recovered = b_triangle_linear.solve(T, rhs, 2)

    for component in range(2):
        for exponent in _degree_monomials(2):
            exact = known[component].get(exponent, F(0))
            enclosure = recovered[component].get(exponent)
            assert enclosure is not None
            assert enclosure.lo <= exact <= enclosure.hi


def test_solver_skips_shape_degree_blocks_with_absent_source():
    rhs = [{(1, 0, 1, 0): F(2, 3)}, {}]
    solution = b_triangle_linear.solve(T, rhs, 2)

    assert solution[0] and solution[1]
    assert all(exponent[2] + exponent[3] == 1 for poly in solution for exponent in poly)


def test_cubic_manufactured_solution_with_nondyadic_unequal_T_intervals():
    exact_T = ((F(1, 3), F(1, 5)), (F(2, 7), F(5, 6)))
    interval_T = tuple(tuple(Interval(value, 180) for value in row) for row in exact_T)
    assert all(value.lo < value.hi for row in interval_T for value in row)
    known = [
        {
            (3, 0, 0, 0): F(2, 5),
            (2, 0, 1, 0): F(-1, 3),
            (1, 0, 1, 1): F(4, 7),
            (0, 0, 2, 1): F(5, 9),
        },
        {
            (0, 3, 0, 0): F(-2, 7),
            (0, 2, 0, 1): F(1, 4),
            (0, 1, 0, 2): F(-3, 8),
            (0, 0, 1, 2): F(1, 5),
        },
    ]
    rhs = _operator_source(exact_T, known)
    recovered = b_triangle_linear.solve(interval_T, rhs, 3)

    for component in range(2):
        for exponent in _degree_monomials(3):
            exact = known[component].get(exponent, F(0))
            enclosure = recovered[component].get(exponent)
            assert enclosure is not None
            assert enclosure.lo <= exact <= enclosure.hi


def test_solver_reports_a_block_with_no_certified_pivot():
    minus_two_j = (
        (Interval(0, BITS), Interval(2, BITS)),
        (Interval(-2, BITS), Interval(0, BITS)),
    )
    rhs = [{(0, 0, 0, 0): F(1)}, {}]
    with pytest.raises(ZeroDivisionError, match="pivot"):
        b_triangle_linear.solve(minus_two_j, rhs, 0)
