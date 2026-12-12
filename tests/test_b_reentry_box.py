"""Checks for note 51. The joins to Newton's equations are by hand."""

import json
import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_reentry_box as box
from b_reentry_box import PI, Iv


def _point(*values):
    return tuple(Iv(x) for x in values)


def _contains(vector, expected):
    for x, value in zip(vector, expected, strict=True):
        assert x.lo <= value <= x.hi
        assert x.hi - x.lo < F(1, 10**12)


@pytest.mark.parametrize("sign", [-1, 1])
def test_kepler_quarter_with_whole_revolutions(sign):
    # Semimajor axis 1, eccentricity 3/5, launch at pericentre.
    turns = 100000 + sign * (PI / 2 - F(3, 5)) / (2 * PI)
    q0, u0 = _point(F(2, 5), 0, 0), _point(0, 2, 0)
    parts = list(box._inner(q0, u0, F(1), turns, Iv(1), 0, 0, 4))
    q, u = (box._hull(vecs) for vecs in zip(*parts, strict=True))
    _contains(q, (-F(3, 5), sign * F(4, 5), 0))
    _contains(u, (-sign, 0, 0))


@pytest.mark.parametrize("transverse", [0, F(1, 2)])
def test_outer_kepler_return_including_radial(transverse):
    y0, v0 = _point(2, 0, 0), _point(F(1, 2), transverse, 0)
    binding = Iv(F(3, 8) - transverse**2 / 2)
    y, v = box._outer(y0, v0, Iv(2), F(1), binding, 0, 0)
    _contains(y, (0, 2, 0) if transverse else (2, 0, 0))
    _contains(v, (-F(1, 2), -transverse, 0))


def test_reject_ambiguous_branches():
    with pytest.raises(ArithmeticError, match="extremum"):
        box._anomaly(Iv(F(49, 100), F(51, 100)), Iv(F(1, 2)))
    with pytest.raises(ArithmeticError, match="transverse"):
        box._outer(_point(2, 0, 0), _point(0, 0, 0), Iv(2), F(1), Iv(F(1, 2)), 0, 0)
    with pytest.raises(ValueError, match="slice"):
        box.reentry({}, slices=0)


def test_tide_signs_against_direct_newton_formula():
    alpha, beta = F(1, 3), F(2, 3)
    q, u, y = _point(2, 3, 0), _point(-1, 2, 1), _point(7, 0, 0)
    a = box._linear(1, y, -alpha, q)
    b = box._linear(1, y, beta, q)
    inv_a, inv_b = 1 / box._norm(a), 1 / box._norm(b)
    diff = box._linear(inv_a * inv_a.square(), a, -inv_b * inv_b.square(), b)
    direct = (
        alpha * inv_b + beta * inv_a - F(1, 7),
        box.kept._dot(u, diff),
        box.kept._dot(box._cross(q, u), box._cross(q, diff)),
    )
    assert "?" not in box._signs(direct)
    assert box._signs(box._tides(q, u, y, Iv(7), alpha, beta)) == box._signs(direct)


def test_all_eight_return_boxes():
    expected = {
        (380, 20480): (18015, 36254, 5715, 4, "---", "-++"),
        (554, 20032): (76275, 40135, 40106, 105, "+-+", "+++"),
        (554, 28672): (243334, 173894, 25278, 12, "+++", "--+"),
        (1181, 20480): (168549, 185516, 44964, 22, "+++", "-++"),
        (1625, 20480): (16617, 476748, 1367, 8, "---", "+++"),
        (1867, 20480): (59941, 383617, 9369, 18, "--+", "-?+"),
        (1922, 20480): (88187, 69447, 38794, 11, "+++", "+--"),
        (1965, 20480): (26344, 66580, 4902, 4, "--+", "--+"),
    }
    for row in json.loads(box.sample.DATA.read_text()):
        result = box.reentry(row)
        *bounds, launch, final = expected.pop((row["number"], row["steps"]))
        vectors = result.q, result.u, result.y, result.v
        for vec, limit in zip(vectors, bounds, strict=True):
            assert sum((x.hi - x.lo) ** 2 for x in vec) <= F(limit, 10**6) ** 2
        assert result.launch_signs == launch and result.return_signs == final
        assert box.kept._dot(result.y, result.v).hi < 0
        assert box._norm(result.q).lo > box.sample.D

        masses = [F(r[0]) for r in box.any_start_map.draw("litmas", row["number"])]
        k = result.far
        i, j = (t for t in range(3) if t != k)
        m = masses[i] + masses[j]
        for states, first, second in (
            (result.position, result.q, result.y),
            (result.velocity, result.u, result.v),
        ):
            for coords in zip(*states, strict=True):
                centre = box.kept._dot(coords, masses)
                assert centre.lo <= 0 <= centre.hi
            q, y = box._relative(states, i, j, k, masses[i] / m, masses[j] / m)
            for a, b in zip(q + y, first + second, strict=True):
                assert a.lo <= b.lo <= b.hi <= a.hi
    assert not expected
