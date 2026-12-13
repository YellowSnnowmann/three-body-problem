"""Enclosures and denominator gaps on the asymmetric levels of note 164.

The analytic graph, interval Newton argument, survivor count and rational
family count are hand joins to notes 161-164. No outside source is used.
"""

import sys
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_triangle_coordinates import coordinates
from b_triangle_level import invariants
from b_triangle_log import log_bounds
from b_triangle_rational import obstruction
from b_triangle_roots import _box, candidates
from test_b_triangle_delayed import GRAVITY, _near_graph_rows

A = F(1, 10**41)
SCALE = 10**46


def _level():
    def truncate(x):
        return F(x * SCALE // 1, SCALE)

    z = F(isqrt(3 * SCALE**2), 2 * SCALE)
    tau = 1 - A / 2
    return (
        (1, (0, 0), (0, 0)),
        (2, (1 + A, 0), (A / 10, tau)),
        (
            3,
            ((1 + A) / 2, truncate((1 + A) * z)),
            (truncate(A / 20 - tau * z), truncate(tau / 2 + A * z / 10)),
        ),
    )


def _roots(rows, order):
    return candidates(rows, 9 * A / 100, 11 * A / 100, order, GRAVITY, 1)


def test_entire_level_excluded_with_either_component_of_small_denominator():
    rows = _level()
    _, h, x, _, w, p = coordinates(rows, GRAVITY, 1, 512)
    assert max(abs(x.lo), abs(x.hi)) < A / 1000
    assert max(abs(t - 1 - A) for t in (h.square().lo, h.square().hi)) < A / 1000
    for vector in (w, p):
        assert sum(max(abs(z.lo), abs(z.hi)) for z in vector) < A / 1000

    # The spin hyperplane cuts a small sphere out of the speed sphere.
    _, scale2, spin, speed2, _ = invariants(rows, GRAVITY, 1)
    assert scale2 == 1
    moment = sum(
        F(rows[i][0] * rows[j][0], 11) * sum((rows[i][1][k] - rows[j][1][k]) ** 2 for k in range(2))
        for i, j in ((0, 1), (0, 2), (1, 2))
    )
    assert 0 < speed2 - spin**2 / moment < (11 * A / 100) ** 2
    assert F(1001, 1000) * log_bounds(162 * 10**150)[1] / F(68, 100) < 520

    coarse = _roots(rows, 3)
    fine = _roots(rows, 5)
    assert len(fine) == 2
    for branch, outer in zip(fine, coarse, strict=True):
        for (lo, hi), (a, b) in zip(branch, outer, strict=True):
            assert a < lo <= hi < b
            assert hi - lo < F(1, 10**186)
            left, right = obstruction(lo, hi, 10**93)
            assert min(lo - left, right - hi) > F(1, 10**188)


def test_whole_reflection_circle_excluded():
    rows = _level()
    v, w = rows[1][2], rows[2][2]
    c, d = 12 * v[0], 72 * w[1] - 36 * v[1]
    assert abs(c) + abs(d) < 8 * A
    for pair in _roots(rows, 3):
        x, y = (_box(lo, hi, 512) - t for (lo, hi), t in zip(pair, v, strict=True))
        ellipse = 36 * x.square() + 612 * y.square() + 6 * c * x + 6 * d * y
        assert ellipse.lo > 7 * A**2 / 10**5
    assert F(1001, 1000) * log_bounds(162 * 10**10)[1] / F(68, 100) < 43


def test_rational_reflections_on_the_same_level():
    rows = _level()
    expected = invariants(rows, GRAVITY, 1)
    v, w = rows[1][2], rows[2][2]
    for t in (0, 1, 10**22):
        x, y = (3, 3 * t), (2, 10 * t)

        def dot(a, b):
            return a[0] * b[0] + a[1] * b[1]

        def sub(a, b):
            return a[0] - b[0], a[1] - b[1]

        inner = 2 * dot(x, v) + 3 * dot(y, w) + 6 * dot(sub(y, x), sub(w, v))
        factor = 2 * inner / (36 + 612 * t**2)
        reflected = [rows[0]]
        for (mass, position, velocity), line in zip(rows[1:], (x, y), strict=True):
            new = sub(velocity, (factor * line[0], factor * line[1]))
            assert all(z.denominator <= 10**93 for z in new)
            reflected.append((mass, position, new))
        assert invariants(reflected, GRAVITY, 1) == expected


def test_first_example_and_reflection():
    _, rows = _near_graph_rows(3)
    reflected = [(m, (x, -y), (u, -v)) for m, (x, y), (u, v) in rows]
    roots = _roots(rows, 3)
    for ((a, b), (c, d)), mirror in zip(roots, _roots(reflected, 3), strict=True):
        assert mirror == ((a, b), (-d, -c))
        assert obstruction(a, b, 10**60) is not None
        assert obstruction(c, d, 10**60) is not None
    assert candidates(rows, A / 2, A, 2, GRAVITY, 1) is None
    with pytest.raises(ValueError, match="bracket"):
        candidates(rows, 0, A, 2, GRAVITY, 1)
    with pytest.raises(ValueError, match="order"):
        _roots(rows, 0)
