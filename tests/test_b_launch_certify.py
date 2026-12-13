"""Close launches in note 78. The variable-order drift estimate is a hand join."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_launch_certify as cert
import b_launch_decision as decision
import b_launch_energy as energy


def test_resolution_beyond_the_four_moments():
    n = 10**100
    centre = sum(x / n**k for k, x in enumerate(energy.speed_series(16)))
    assert cert.first_trip(n, centre, 24) is None
    for sign, outcome in ((-1, "return"), (1, "escape")):
        w = centre + F(sign, n**16)
        assert w**2 + F(1, 16 * n**2) < 4
        assert decision.first_trip(n, w) is None
        assert cert.first_trip(n, w, 24) == outcome
        value, error = cert.comparison(n, w, 24)
        assert 1 < sign * value * n**16 < 3
        assert error * n**16 < F(1, 10**20)


def test_launch_error_domain():
    with pytest.raises(TypeError):
        cert.comparison(10**100, 2.0, 12)
    with pytest.raises(ValueError):
        cert.comparison(10**100, 2, 7)
    with pytest.raises(ValueError):
        cert.comparison(10**10, 2, 12)
    with pytest.raises(ValueError):
        cert.comparison(10**100, 1, 12)
