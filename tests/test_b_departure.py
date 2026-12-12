"""Tests of the sufficient escape and no-hit criterion for a single state box."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "three_bodies"))

import any_start_map
import b_departure
import b_excursion_map


def _rows(v, transverse=0):
    return [
        (1, (F(-3, 4), 0), (0, F(-3, 2))),
        (3, (F(1, 4), 0), (0, F(1, 2))),
        (2, (100, 0), (v, transverse)),
    ]


def _box(rows, width=0):
    return tuple([[(z - width, z + width) for z in row[k]] for row in rows] for k in (1, 2))


def test_sluggish_escape_with_no_hit():
    rows = _rows(F(347, 1000))
    # Even using the initial gap 1 in the old shifted point-mass bound
    # gives negative speed squared. Note 15 is also inconclusive.
    assert rows[2][2][0] ** 2 < F(12, 99)
    assert b_excursion_map.outward_trip(rows, (0, 1)) is None
    result = b_departure.departure(rows, *_box(rows, F(1, 10**9)))
    assert result.leaver == 2
    assert result.speed > F(1, 50)
    assert F(97, 100) < result.pair_min <= 1 <= result.pair_max < F(103, 100)
    assert result.far_min > 99
    assert 0 < result.spin_loss < F(1, 2000)


def test_transverse_motion_can_guarantee_escape():
    rows = _rows(F(1, 5), F(7, 20))
    assert rows[2][2][0] ** 2 < F(12, 100)
    result = b_departure.departure(rows, *_box(rows))
    assert result.leaver == 2
    assert F(19, 100) < result.speed <= F(1, 5)


def test_spatial_draw_with_drift_and_permutation():
    rows = any_start_map.draw("litmas", 14)
    assert len(rows[0][1]) == 3
    got = b_departure.departure(rows, *_box(rows))
    assert got.leaver == 0
    assert got.speed > F(4, 5)
    other = [(m, [z + 5 for z in p], [z - 7 for z in v]) for m, p, v in reversed(rows)]
    moved = b_departure.departure(other, *_box(other))
    assert moved.leaver == 2
    assert moved.speed > F(4, 5)
    assert moved.pair_min > F(1, 20)


def test_return_inward_motion_and_insufficient_spin_are_inconclusive():
    for v in (F(3, 10), -1):
        rows = _rows(v)
        assert b_departure.departure(rows, *_box(rows)) is None
    radial = _rows(1)
    radial[:2] = [(m, p, (0, 0)) for m, p, _ in radial[:2]]
    assert b_departure.departure(radial, *_box(radial)) is None
    rows = _rows(1)
    assert b_departure.departure(rows, *_box(rows), d=1) is None


def test_wide_and_invalid_boxes():
    rows = _rows(1)
    assert b_departure.departure(rows, *_box(rows, 1)) is None
    x, v = _box(rows)
    v[2][0] = (0.0, 1)
    with pytest.raises(TypeError, match="fractions"):
        b_departure.departure(rows, x, v)
    with pytest.raises(ValueError, match="three bodies"):
        b_departure.departure(rows, x[:2], v)
