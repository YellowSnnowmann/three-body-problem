"""Scalar components and interval enclosures for the return construction in notes 23 and 24."""

import subprocess
import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1] / "three_bodies"
sys.path.insert(0, str(HERE))

import b_flyby as flyby  # noqa: E402


def test_steering_and_clock():
    subprocess.run(
        [
            str(Path(sys.executable).parent / "chemlean"),
            "b_flight_time.chem.py",
            "b_steering.chem.py",
        ],
        cwd=HERE,
        check=True,
    )


def test_two_control_phases():
    zero, opposite = flyby.check()
    for slope, rotation, _ in (zero, opposite):
        assert slope[0] > 1
        assert rotation[0] > 1
    assert zero[2][1] < -15
    assert opposite[2][0] > 1


def test_outward_rounding():
    a, b = F(7, 13), F(19, 17)
    x, y = flyby._box(-a, b), flyby._box(a, b)
    for box, values in [
        (x * y, [-a * b, b * b]),
        (y.inverse(), [1 / b, 1 / a]),
        (x * (-3), [-3 * b, 3 * a]),
    ]:
        for v in values:
            assert box.lo <= v * flyby._UNIT <= box.hi
    root = y.root()
    assert 0 < root.lo**2 <= a * flyby._UNIT**2 <= b * flyby._UNIT**2 <= root.hi**2
    with pytest.raises(ValueError, match="positive"):
        x.inverse()


def test_parabolic_periapsis_at_zero_phase():
    # At t=0, Y=(32/25,0), V=(0,5/4), q=(1,0), u=(0,1).
    z, one = flyby._box(0, 0), flyby._box(1, 1)
    slope, apsis, inner = flyby._responses(z, one, z)
    h, r = F(8, 5), F(32, 25)
    tide = 1 / (r - 1) ** 2 - 1 / r**2
    force = -tide + 2 / r**3
    for box, value in [
        (slope, F(5, 4) * ((r - 1) ** -3 - r**-3)),
        (apsis, -h * force),
        (inner, -tide),
    ]:
        assert box.lo <= flyby._UNIT * h * r * value <= box.hi
