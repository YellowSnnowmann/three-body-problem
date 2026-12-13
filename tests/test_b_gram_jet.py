"""Exact coefficient enclosures for note 174 Taylor jets."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_gram_jet import Jet

BITS = 160


def _contains(jet, powers, expected):
    coefficient = jet.coeff(*powers)
    assert coefficient.lo <= expected <= coefficient.hi


def test_bivariate_product_truncates_at_total_degree_two():
    epsilon, r = Jet.epsilon(BITS), Jet.r(BITS)
    product = (1 + epsilon + 2 * r) * (2 - epsilon + r)

    for powers, value in {
        (0, 0): 2,
        (1, 0): 1,
        (0, 1): 5,
        (2, 0): -1,
        (1, 1): -1,
        (0, 2): 2,
    }.items():
        _contains(product, powers, F(value))
    assert product.coeff(3, 0).lo == product.coeff(3, 0).hi == 0


def test_inverse_and_reflected_rational_operations_match_taylor_coefficients():
    epsilon, r = Jet.epsilon(BITS), Jet.r(BITS)
    denominator = 1 + epsilon + r
    inverse = 1 / denominator
    for powers, value in {
        (0, 0): 1,
        (1, 0): -1,
        (0, 1): -1,
        (2, 0): 1,
        (1, 1): 2,
        (0, 2): 1,
    }.items():
        _contains(inverse, powers, F(value))

    quotient = (F(2, 3) + epsilon) / 2
    _contains(quotient, (0, 0), F(1, 3))
    _contains(quotient, (1, 0), F(1, 2))
    _contains((2 - epsilon), (1, 0), F(-1))


def test_square_root_uses_the_degree_two_binomial_expansion():
    epsilon, r = Jet.epsilon(BITS), Jet.r(BITS)
    root = (4 + epsilon + 2 * r).root()

    for powers, value in {
        (0, 0): 2,
        (1, 0): F(1, 4),
        (0, 1): F(1, 2),
        (2, 0): F(-1, 64),
        (1, 1): F(-1, 16),
        (0, 2): F(-1, 16),
    }.items():
        _contains(root, powers, F(value))


def test_zero_constant_denominators_and_roots_are_rejected():
    epsilon = Jet.epsilon(BITS)
    with pytest.raises(ZeroDivisionError):
        _ = 1 / epsilon
    with pytest.raises(ValueError):
        epsilon.root()
