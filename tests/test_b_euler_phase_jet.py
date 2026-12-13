"""Exact constants, phase examples and resolvent residual in note 114."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_euler_phase_jet as jet
from b_euler_exit import MODE
from b_euler_field import RATE
from b_euler_phase import quick_exit


def test_exact_differential_identity_on_a_quadratic_basis():
    # Test all diagonal and mixed coefficients by polarization.
    for i, j in jet._PAIRS:
        u = tuple(int(k == i) + int(k == j) for k in range(6))
        du = tuple(sum(x * y for x, y in zip(row, u, strict=True)) for row in jet._MATRIX)
        plus = tuple(a + b for a, b in zip(u, du, strict=True))
        derivative = jet._quadratic(plus) - jet._quadratic(u) - jet._quadratic(du)
        assert RATE * jet._quadratic(u) - derivative == jet._forcing(u)


def test_mixed_coefficients_and_norm():
    weights = jet._weights()
    assert (sum(w.sign() * w for w in weights) - 100).sign() == -1
    assert all(not w for (_, j), w in zip(jet._PAIRS, weights, strict=True) if j < 2)
    critical = -2 * RATE / (RATE**2 + MODE - 1)
    shape = (0, 0, 2 * critical, 2)
    square = jet._quadratic((0, 0, *shape))
    cosine = jet._quadratic((-1, 0, *shape)) - square
    sine = jet._quadratic((0, 1, *shape)) - square
    assert (1000 * cosine - 258).sign() == 1
    assert (1000 * cosine - 259).sign() == -1
    assert (1000 * sine + 116).sign() == 1
    assert (1000 * sine + 115).sign() == -1


def test_same_slope_reverses_the_exit_with_phase():
    e = F(1, 10**60)
    s = jet.critical_slope(e)
    difference = -2 * RATE / (RATE**2 + MODE - 1) - s
    assert difference.sign() == 1 and (difference - e**2).sign() == -1
    for h in (F(1, 10**12), F(1, 10**1000)):
        for t, answer in ((F(1, 2), "escape"), (F(1), "hit")):
            assert quick_exit(e, t, h, s) is None
            assert jet.quadratic_exit(e, t, h, s) == answer


def test_domain_and_exactness():
    with pytest.raises(TypeError):
        jet.margin(F(1, 10**60), 0.5, F(1, 100), 1)
    with pytest.raises(ValueError):
        jet.margin(F(1, 10**39), 1, F(1, 100), 1)
    with pytest.raises(ValueError):
        jet.critical_slope(F(1, 10**59))


def test_shape_square_and_fixed_phase_reversal():
    critical = -2 * RATE / (RATE**2 + MODE - 1)
    square = jet._quadratic((0, 0, 0, 0, 2 * critical, 2))
    assert (1000 * square - 927).sign() == 1
    assert (1000 * square - 928).sign() == -1

    for e in (F(1, 10**60), F(1, 10**90)):
        t = F(2, 3)
        s = jet.critical_slope(e)
        for h, answer in ((F(1, 1000), "hit"), (F(1, 100), "escape")):
            assert quick_exit(e, t, h, s) is None
            assert jet.quadratic_exit(e, t, h, s) == answer
