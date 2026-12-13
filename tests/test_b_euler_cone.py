"""Local energy test, note 67. The exit estimates are hand joins."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_euler_cone as cone
from b_euler_exit import MASSES, _vectors


def _rows(offset, speed, scale=F(1)):
    eta = cone.SHAPE_INERTIA / cone.INERTIA
    return [
        (
            m,
            (scale**2 * (x + offset * w) / 484, 0, 0),
            (0, 22 * x / scale, 22 * speed * (w - x * eta * offset) / scale),
        )
        for m, x, w in zip(MASSES, *_vectors(), strict=True)
    ]


def test_mass_metric():
    x, w = _vectors()
    assert sum(m * r**2 for m, r in zip(MASSES, x, strict=True)) == cone.INERTIA
    assert sum(m * r**2 for m, r in zip(MASSES, w, strict=True)) == cone.SHAPE_INERTIA
    assert sum(m * a * b for m, a, b in zip(MASSES, x, w, strict=True)) == 0


@pytest.mark.parametrize("scale", [F(1), F(10001, 10000), F(9999, 10000)])
@pytest.mark.parametrize("sign", [-1, 1])
def test_strict_energy_cone(scale, sign):
    h = F(1, 10**50)
    for speed in (0, h):
        rows = _rows(sign * h, speed, scale)
        data = cone._input(rows)
        x, w = cone._coordinates([r for _, r, _ in data])
        v, u = cone._coordinates([r for _, _, r in data])
        axis = cone._add(cone._cross(x, v), cone._cross(w, u), cone.SHAPE_INERTIA / cone.INERTIA)
        assert axis == (0, 0, scale)
        assert cone.compare(data) == -1
        assert cone.classify(rows) == ("escape" if sign > 0 else "hit")
        shifted = [(m, (b + 9, c - 1, a), (e + 15, f, d - 2)) for m, (a, b, c), (d, e, f) in rows]
        assert cone.classify(shifted) == cone.classify(rows)
    assert cone.classify(_rows(0, 0, scale)) == "stay"
    assert cone.classify(_rows(0, h, scale)) is None


def test_domain():
    assert cone.classify(_rows(F(1, 100), 0)) is None
    assert cone.classify(_rows(0, 0, F(2))) is None
    assert cone.classify([(m, r[:2], v[:2]) for m, r, v in _rows(0, 0)]) == "stay"
    with pytest.raises(TypeError):
        cone.classify(_rows(0.0, 0))
