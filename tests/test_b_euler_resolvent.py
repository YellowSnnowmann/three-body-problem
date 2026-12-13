"""Exact checks for the quadratic Euler resolvent in note 114."""

import sys
from fractions import Fraction as F
from itertools import combinations_with_replacement
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_euler_field as field
import b_euler_resolvent as resolvent


def _evaluate_quadratic(coefficients, vector):
    return sum(
        (
            coefficient * vector[i] * vector[j]
            for coefficient, (i, j) in zip(
                coefficients, combinations_with_replacement(range(len(vector)), 2), strict=True
            )
        ),
        field.ZERO,
    )


def _matvec(matrix, vector):
    return tuple(
        sum((entry * value for entry, value in zip(row, vector, strict=True)), F(0))
        for row in matrix
    )


def test_non_diagonal_rational_resolvent_satisfies_exact_residual():
    matrix = ((F(2), F(1)), (F(3), F(4)))
    forcing = (F(1), F(2), F(3))
    solution = resolvent.solve(matrix, forcing)
    monomials = tuple(combinations_with_replacement(range(2), 2))
    assert len(solution) == len(monomials) == 3
    assert all(isinstance(value, field.Element) for value in solution)

    for vector in ((F(0), F(0)), (F(1), F(0)), (F(0), F(1)), (F(1), F(2)), (F(-2), F(3))):
        image = _matvec(matrix, vector)
        value = _evaluate_quadratic(solution, vector)
        derivative = sum(
            (
                coefficient * (image[i] * vector[j] + vector[i] * image[j])
                for coefficient, (i, j) in zip(solution, monomials, strict=True)
            ),
            field.ZERO,
        )
        rhs = _evaluate_quadratic(tuple(field.rational(value) for value in forcing), vector)
        assert field.RATE * value - derivative == rhs


def test_diagonal_derivative_counts_both_identical_factors():
    # For W=c*z^2 and A z = (RATE/2)z, DW[Az]=2c*z*(RATE/2)z
    # equals RATE*W. The quadratic resolvent is therefore singular.
    with pytest.raises(ValueError, match="singular"):
        resolvent.solve(((field.RATE / 2,),), (1,))


def test_rejects_singular_malformed_and_inexact_systems():
    with pytest.raises(ValueError):
        resolvent.solve((), ())
    with pytest.raises(ValueError):
        resolvent.solve(((1, 2), (3,)), (1, 2, 3))
    with pytest.raises(ValueError):
        resolvent.solve(((1, 0), (0, 1)), (1, 2))
    with pytest.raises(TypeError):
        resolvent.solve(((1.0,),), (1,))
    with pytest.raises(TypeError):
        resolvent.solve(((1,),), (0.5,))
