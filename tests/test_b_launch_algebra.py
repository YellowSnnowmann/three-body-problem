"""Exact sparse Fourier-Taylor algebra checks for note 77."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_launch_algebra as algebra


def test_constants_variables_and_weights():
    assert algebra.constant(F(3, 5)) == {(0,) * 13: F(3, 5)}
    assert algebra.variable(0) == {(1, *([0] * 12)): F(1)}
    assert algebra.variable(10) == {(*([0] * 10), 1, 0, 0): F(1)}
    assert algebra.trim(algebra.variable(0), 5) == {}
    assert algebra.trim(algebra.variable(0), 6) == algebra.variable(0)
    assert algebra.trim(algebra.variable(10), 1) == algebra.variable(10)
    assert algebra.trim(algebra.variable(8), 0) == {}
    assert algebra.trim(algebra.variable(8), 1) == algebra.variable(8)
    assert algebra.mul(algebra.variable(0), algebra.variable(10), 6) == {}
    assert algebra.mul(algebra.variable(0), algebra.variable(10), 7) == {
        (1, *([0] * 9), 1, 0, 0): F(1)
    }


def test_sparse_add_scale_and_fourier_multiplication():
    positive_i = algebra.harmonic(2, 1)
    negative_i = algebra.harmonic(-1, 1)
    product = algebra.mul(positive_i, negative_i, 0)
    assert product == {(*([0] * 11), 1, 0): F(-1)}
    assert algebra.add(positive_i, algebra.scale(positive_i, -1)) == {}
    assert algebra.scale(algebra.constant(2), F(3, 4)) == algebra.constant(F(3, 2))
    assert algebra.mul(algebra.harmonic(3), algebra.harmonic(-5), 0) == algebra.harmonic(-2)


def test_derivatives_mean_and_fourier_primitive():
    variable = algebra.variable(4)
    mode = algebra.harmonic(2, 1)
    term = algebra.mul(algebra.scale(variable, F(3, 2)), mode, 10)
    assert algebra.deriv(term, 4) == algebra.scale(mode, F(3, 2))
    assert algebra.deriv(mode, 11) == algebra.scale(algebra.harmonic(2), -2)

    polynomial = algebra.add(
        algebra.harmonic(0),
        algebra.harmonic(3),
        algebra.harmonic(-2, 1),
        algebra.scale(algebra.harmonic(4, 1), 2),
    )
    assert algebra.mean(polynomial) == algebra.harmonic(0)
    assert algebra.deriv(algebra.primitive(polynomial), 11) == algebra.add(
        polynomial, algebra.scale(algebra.mean(polynomial), -1)
    )
    assert all(key[11] != 0 for key in algebra.primitive(polynomial))


def test_evaluation_and_exact_input_checks():
    polynomial = algebra.add(
        algebra.constant(4),
        algebra.harmonic(5),
        algebra.scale(algebra.harmonic(2, 1), 3),
        algebra.scale(algebra.harmonic(-1, 1), -3),
        algebra.variable(0),
    )
    assert algebra.evaluate(polynomial) == 5
    with pytest.raises(ValueError, match="imaginary sum"):
        algebra.evaluate(algebra.harmonic(1, 1))
    with pytest.raises(TypeError, match="Fraction"):
        algebra.constant(0.5)
    with pytest.raises(ValueError, match="index"):
        algebra.variable(11)
