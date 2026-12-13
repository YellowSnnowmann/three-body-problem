"""Exact sign and arithmetic checks for note 170."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_tilt_radical import Scalar


def test_alpha_square_and_sign_aware_cancellation():
    alpha = Scalar.alpha(F(1))
    assert alpha.sign() == 1
    assert (alpha * alpha - Scalar(F(1, 4), F(1))).sign() == 0

    # Here p and alpha*r have opposite signs, so sign() must compare squares.
    assert (Scalar.root(2, 1) - alpha * Scalar.root(8, 1)).sign() == 0
    assert (Scalar.root(2, 1) - alpha * Scalar.root(2, 1)).sign() == 1
    assert (alpha * Scalar.root(2, 1) - Scalar.root(2, 1)).sign() == -1


def test_radical_products_and_rational_operations():
    root2 = Scalar.root(2, F(1))
    root3 = Scalar.root(3, F(1))
    root6 = Scalar.root(6, F(1))
    assert (root2 * root3 - root6).sign() == 0
    assert (Scalar.root(8, 1) - 2 * root2).sign() == 0
    assert (3 - root2).sign() == 1

    alpha = Scalar.alpha(F(1))
    assert ((2 + alpha) * (2 - alpha) - Scalar(F(15, 4), 1)).sign() == 0


def test_field_and_domain_validation():
    first = Scalar.alpha(F(1))
    other_field = Scalar.alpha(F(2))
    with pytest.raises(ValueError, match="different fields"):
        _ = first + other_field
    with pytest.raises(ValueError, match="different fields"):
        _ = first * other_field
    with pytest.raises(ValueError):
        Scalar.alpha(F(1, 4))
    with pytest.raises(ValueError):
        Scalar.root(-1, 1)
    with pytest.raises(TypeError):
        Scalar(0.5, 1)
    with pytest.raises(TypeError):
        Scalar.root(1, 1.0)
