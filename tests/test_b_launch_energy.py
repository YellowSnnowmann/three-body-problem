"""Checks on the series, independent circular moments and finite launches of note 77."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_launch_decision as decision
import b_launch_energy as energy


def _at(coefficients, n):
    value = F(0)
    for a in reversed(coefficients):
        value = value / n + a
    return value


def test_circular_moments():
    coeff = energy.speed_series(8)
    assert coeff[:4] == (2, 0, F(-1, 64), 0)
    assert coeff[4] == -(F(69, 800) + F(1, 8192)) / 2
    assert coeff[5] == coeff[7] == 0
    for j in range(1, 9):
        square = sum(coeff[k] * coeff[j - k] for k in range(j + 1))
        target = {
            2: -F(1, 16),
            4: 4 * decision._NU * decision._SECOND,
            8: 4 * decision._NU * (1 - 3 * decision._NU) * decision._FOURTH,
        }.get(j, 0)
        assert square == target


def test_close_speeds_at_fixed_spin():
    n = 10**18
    centre = _at(energy.speed_series(8), n)
    assert decision.first_trip(n, centre) is None
    for sign, outcome in ((-1, "return"), (1, "escape")):
        w = centre + F(sign, n**8)
        assert w**2 + F(1, 16 * n**2) < 4
        assert decision.first_trip(n, w) == outcome


def test_limits():
    with pytest.raises(TypeError):
        decision.first_trip(1000, 2.0)
    with pytest.raises(ValueError):
        decision.first_trip(999, 2)
    with pytest.raises(ValueError):
        decision.first_trip(1000, 3)
    with pytest.raises(ValueError):
        energy.speed_series(-1)


def test_prime_denominator_survives_the_composed_series():
    # Isolate the angular derivative from the order 2p+10 launch energy.
    from b_prime_harmonic import modulo_p

    prime = 7
    coeff = energy.speed_series(2 * prime + 8)
    assert coeff[:13] == energy.speed_series(12)
    expected = -F(81, 8000)
    assert modulo_p(prime * coeff[-1], prime) == modulo_p(expected, prime) == 4


def test_forward_transform_removes_the_inner_phase():
    series, _ = energy._average(15)
    assert all(not key[11] for poly in series.values() for key in poly)
