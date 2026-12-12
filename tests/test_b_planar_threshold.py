"""Exact arithmetic for note 59. The descent and travel estimates are by hand."""

import subprocess
import sys
from fractions import Fraction as F
from itertools import product
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1] / "three_bodies"
sys.path.insert(0, str(HERE))

from b_excursion_map import outward_trip  # noqa: E402
from b_planar_threshold import threshold  # noqa: E402


def test_threshold_identities():
    subprocess.run(
        [str(Path(sys.executable).parent / "chemlean"), "b_planar_threshold.chem.py"],
        cwd=HERE,
        check=True,
    )


def test_local_obstruction():
    for a, b in product(range(9), repeat=2):
        if a % 3 == b % 3 == 0:
            continue
        num = 5 * (2 * a**2 - b**2)
        den = 2 * (a**2 + b**2) * (3 * a**2 - 2 * b**2)
        if b % 3 == 0:
            assert num % 3 and den % 3 == 0 and den % 9
        else:
            assert num * den % 3 == 2


@pytest.mark.parametrize(
    ("q", "u", "ray", "fate"),
    [
        ((1, 0), (0, F(5, 2)), (1, 0), "return"),
        ((1, 0), (0, F(5, 2)), (0, 1), "escape"),
        ((1, 1), (0, 2), (1, 0), "escape"),
        ((1, 1), (0, 2), (0, 1), "return"),
        ((1, 1), (0, 2), (F(3, 5), F(4, 5)), "escape"),
    ],
)
def test_decisions_against_the_exterior_comparison(q, u, ray, fate):
    result = threshold((1, 3, 2), q, u, ray)
    assert result.shape_lower > 0
    n = 10**5
    s = 12 * n**2
    assert result.radius <= s
    assert result.clears_band(s, 100 * n)
    ray2 = (F(60, 61) * ray[0] - F(11, 61) * ray[1], F(11, 61) * ray[0] + F(60, 61) * ray[1])
    for speed, direction, expected in [
        (F(1, n), ray, fate),
        (F(1, n), ray2, fate),
        (F(99, 100 * n), ray, "return"),
        (F(101, 100 * n), ray, "escape"),
    ]:
        velocity = tuple(speed * x for x in direction)
        assert result.first_trip(s, velocity) == expected
        rows = [
            (1, tuple(-3 * F(x, 4) for x in q), tuple(-3 * F(x, 4) for x in u)),
            (3, tuple(F(x, 4) for x in q), tuple(F(x, 4) for x in u)),
            (2, tuple(s * x for x in ray), velocity),
        ]
        assert outward_trip(rows, (0, 1))["kind"] == expected


def test_respect_the_limits_of_the_result():
    args = (1, 3, 2), (1, 0), (0, 2), (1, 0)
    bound = threshold(*args)
    with pytest.raises(ValueError, match="distance"):
        bound.first_trip(1, (1, 0))
    n = 10**6
    s = 12 * n**2
    with pytest.raises(ValueError, match="critical band"):
        bound.first_trip(s, (F(1, n) + F(1, n**9), 0))
    with pytest.raises(ValueError, match="spin too large"):
        bound.first_trip(s, (F(3, 5 * n), F(4, 5 * n)))
    with pytest.raises(TypeError):
        bound.first_trip(s, (1.0, 0))
    with pytest.raises(ValueError, match="elliptic"):
        threshold((1, 3, 2), (1, 0), (1, 0), (1, 0))
