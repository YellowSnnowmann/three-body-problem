"""Two exits at higher normalized energy, using the hand estimates of note 72."""

import sys
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_euler_cone as cone
import b_euler_exit as plane
import b_euler_jet as jet
import b_euler_space as space


def _rows(sign, spatial=False):
    h = F(1, 10**110)
    d = plane.MODE
    square = 9 * d**2 - 8 * d
    den = 10**220
    root = F(isqrt(int(square * den**2)) + sign, den)
    p = 4 * (d - 1) / (3 * d - 4 + root)
    rows = []
    for m, x, w in zip(plane.MASSES, *plane._vectors(), strict=True):
        y = h * (10 * sign * x + w)
        r = (x / 484, y / 484)
        v = (22 * (p * h * w - y), 22 * x)
        if spatial:
            r += (h**2 * w / 484,)
            v += (0,)
        rows.append((m, r, v))
    return rows


@pytest.mark.parametrize("sign,expected", [(1, "escape"), (-1, "hit")])
@pytest.mark.parametrize("spatial", [False, True])
def test_bending_changes_the_linear_sign(sign, expected, spatial):
    rows = _rows(sign, spatial)
    _, shape = plane._modes([(m, r[:2], v[:2]) for m, r, v in rows])
    assert jet._row(shape).sign() == -sign
    assert cone.compare(cone._input(rows)) == 1
    assert cone.classify(rows) is None
    assert (space if spatial else plane).classify(rows) is None
    assert jet.classify(rows) == expected


def test_jet_scope():
    start = [
        (m, (x / 484, 0), (0, 22 * x))
        for m, x in zip(plane.MASSES, plane._vectors()[0], strict=True)
    ]
    assert jet.classify(start) == "stay"
    start[0] = (plane.MASSES[0], (0, 0), (0, 1))
    assert jet.classify(start) is None
    with pytest.raises(TypeError):
        jet.classify([(plane.MASSES[0], (0.0, 0), (0, 0)), *start[1:]])
