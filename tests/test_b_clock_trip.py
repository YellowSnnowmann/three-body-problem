"""Exact algebra and first-leg examples for note 122.

The drift and sign arguments connecting the calculations to the physical
trajectories are by hand in note 122. No outside source is used.
"""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))
from b_clock_poly import add, multiply, scale, variable
from b_clock_trip import certify, comparison
from b_eccentric_clock import Clock


def test_arbitrary_ellipse_algebra():
    clock = Clock(1, 2, 5, F(5, 3))
    poly = multiply(*(variable(key) for key in ("r", "q1", "P0", "q2", "P2")))
    mean, primitive = clock.split(poly)
    assert clock.bracket({0: mean}, clock.hamiltonian(0), 0) == {}
    assert clock.bracket({0: primitive}, clock.hamiltonian(0), 0) == {0: add(poly, scale(mean, -1))}
    for dimension in (2, 3):
        clock = Clock(1, 2, 5, 1, dimension)
        energy = clock.energy(9)
        assert set(energy) == {2, 4, 6, 8, 9}
        assert clock.bracket(energy, clock.hamiltonian(9), 9) == {}
        assert clock.energy(6) == {k: p for k, p in energy.items() if k <= 6}


@pytest.mark.parametrize(
    ("direction", "value", "answer"),
    [
        ((1, 2, 2), F(4, 75), "escape"),
        ((2, 1, 2), -F(4, 225), "return"),
    ],
)
def test_two_spatial_launches(direction, value, answer):
    N = 10**60
    args = (
        (1, 2, 5),
        (1, 0, 0),
        (0, 1, 0),
        tuple(F(N * N * x, 3) for x in direction),
        tuple(F(4 * x, 3 * N) for x in direction),
        F(1, 1000),
    )
    coarse = comparison(*args, order=8, bits=1600)
    assert coarse and coarse.outcome is None
    fine = comparison(*args, order=9, bits=1600)
    assert fine and fine.outcome == answer
    assert fine.error * N**6 < F(1, 10**33)
    assert value - F(1, 10**90) < fine.low * N**6 <= fine.high * N**6 < value + F(1, 10**90)
    assert comparison(*args, order=9, bits=32) is None

    assert certify(*args, max_order=8) is None
    certificate = certify(*args, max_order=9)
    assert certificate is not None
    assert certificate.order == 9
    assert type(certificate.bits) is int and certificate.bits >= 8
    assert certificate.outcome == answer
    assert type(certificate.radius_bound) is F
    assert certificate.radius_bound >= N**2
    assert type(certificate.time_bound) is F and certificate.time_bound > 0
    if direction == (1, 2, 2):
        default = certify(*args)
        assert default is not None and default.outcome == answer


def test_domain():
    args = ((1, 2, 5), (1, 0), (0, 1), (100, 0), (F(1, 4), 0), F(1, 1000))
    assert comparison(*args) is None
    with pytest.raises(TypeError):
        comparison(*args[:-1], 0.001)
    with pytest.raises(ValueError):
        comparison(*args, order=3)
    with pytest.raises(ValueError):
        comparison(*args[:3], (0, 0, 1), *args[4:])

    assert certify(*args) is None
    for invalid in (4, 4.0, F(9), True, "9"):
        with pytest.raises(ValueError):
            certify(*args, max_order=invalid)
