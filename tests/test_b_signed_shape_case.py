"""Exact signed near-equilateral cases for the note 133 shape test.

The connection from the signed shape inequality to a strict orbit hit is
joined by hand in note 133. This test checks the rational input and the
classifier branch that applies that inequality; no external sources are used.
"""

import sys
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))
import b_high_binding


def _rows(reflected, imaginary_sign):
    scale = 10**180
    sqrt3 = F(isqrt(3 * scale**2), scale)
    sqrt2 = F(isqrt(2 * scale**2), scale)
    radius = 1 + F(1, 10**48)
    offset = F(1, 10**56)
    shear = F(1, 2 * 10**48)
    points = ((F(0), F(0)), (radius, F(0)), (radius / 2 + offset, radius * sqrt3 / 2))
    if reflected:
        points = tuple((x, -y) for x, y in points)

    velocities = [(shear * x - y, shear * y + x) for x, y in points]
    vx, vy = velocities[2]
    velocities[2] = (vx - offset * sqrt2 / 2, vy + imaginary_sign * offset)
    return [(F(1), point, velocity) for point, velocity in zip(points, velocities, strict=True)]


@pytest.mark.parametrize("reflected", [False, True])
def test_signed_shape_case_depends_on_the_imaginary_perturbation(reflected, monkeypatch):
    hit_rows = _rows(reflected, 1)
    miss_rows = _rows(reflected, -1)
    kwargs = {"gravity": F(1, 3), "floor": F(1)}

    assert b_high_binding.classify(hit_rows, **kwargs) == "hit"
    assert b_high_binding.classify(miss_rows, **kwargs) is None

    # Both new spatial tests also detect this planar mismatch. Isolate
    # the original signed test, then remove it as a negative control.
    monkeypatch.setattr(b_high_binding, "_mixed_violation", lambda *args: False)
    monkeypatch.setattr(b_high_binding, "_local_violation", lambda *args: False)
    assert b_high_binding.classify(hit_rows, **kwargs) == "hit"
    monkeypatch.setattr(b_high_binding, "_signed_violation", lambda *args: False)
    assert b_high_binding.classify(hit_rows, **kwargs) is None
