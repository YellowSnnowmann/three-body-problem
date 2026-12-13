"""Spatial exit checks for note 66. The flight to each input box is a hand join."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1] / "three_bodies"
sys.path.insert(0, str(HERE))

import b_branch_box as branch  # noqa: E402
import b_euler_exit as plane  # noqa: E402
import b_euler_space as space  # noqa: E402


def test_spatial_branches():
    pos = branch.propagate(plane.MASSES, *space.spatial_box(1), 49, floor=F(484, 1000))
    assert pos.steps == 60 and pos.minimum > F(498, 1000)
    assert pos.departure.leaver == 2 and pos.departure.speed > F(344, 1000)
    assert pos.departure.pair_min > F(902, 1000) and pos.departure.far_min > F(97, 10)
    neg = branch.propagate(plane.MASSES, *space.spatial_box(-1), 33)
    assert neg.steps == 35 and neg.minimum > F(35, 100)
    assert branch._squared_upper(*neg.positions[1:]) < F(36, 100) ** 2


def test_vertical_forcing():
    x, w = plane._vectors()
    g = w[1] - w[0]
    pulls = [
        sum(
            plane.MASSES[j] * (x[i] - x[j]) * (w[i] - w[j]) ** 2 / abs(x[i] - x[j]) ** 5
            for j in range(3)
            if j != i
        )
        for i in range(3)
    ]
    a, b, c = pulls
    assert (c - b - (b - a) / 2) / (1 - g / 2) == space.BETA > 0


def test_quartic_reductions():
    d, mul = plane.MODE, space._product
    l1 = ((d - 1) ** 2, 0, 2 * (d + 1), 0, 1)
    n = 18 * d**2 - 7 * d + 1
    r = tuple(3 * d * c / n for c in (3 * (d - 1) ** 2, 0, 3 * d + 1))
    assert mul(r, (4 * d, 0, 1)) == mul(l1)
    factor = 3 * d / ((2 * d + 1) * n)
    h = (12 * d**3 + 19 * d**2 - 10 * d + 3, 0, 12 * d**2 - d + 1)
    k = (3 * d**2 + 14 * d - 5, 0, 3 * d - 3)
    assert mul((2 * d, 0, 1), r) == mul((0, 0, factor), h)
    assert mul(r) == mul((0, 0, factor), k)
    assert h[0] - (d + 1) * h[2] == 2 * (4 * d - 1) * (d - 1)
    assert h[2] - (6 * d - 2) * (2 * d + 1) == -(3 * d - 3)


def _rows(vertical, horizontal=0):
    t = F(1, 10**60)
    a, b, z, u = vertical
    return [
        (
            m,
            (x / 484, 0, t * (a * x + z * w) / 484),
            (t * horizontal * w * 22, x * 22, t * (b * x + u * w) * 22),
        )
        for m, x, w in zip(plane.MASSES, *plane._vectors(), strict=True)
    ]


@pytest.mark.parametrize(
    ("direction", "expected"),
    [
        ((0, 0, 1, 0), "escape"),
        ((-1, 0, 1, 0), "hit"),
        ((0, -1, 0, 1), "hit"),
        ((0, 0, 0, 1), "escape"),
        ((-3, 0, 0, 1), "hit"),
        ((1, 1, 0, 0), "stay"),
    ],
)
def test_vertical_lines(direction, expected):
    for sign in (1, -1):
        vertical = [sign * x for x in direction]
        rows = _rows(vertical)
        assert space._vertical(rows) == tuple(F(x, 10**60) for x in vertical)
        assert space.classify(rows) == expected
        assert space.classify(_rows(vertical, 1)) == "escape"
        assert space.classify(_rows(vertical, -1)) == "hit"
