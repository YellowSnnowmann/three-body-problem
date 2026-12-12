"""Arithmetic and level selection for note 42. The motion is a hand join."""

import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1] / "three_bodies"
sys.path.insert(0, str(HERE))

import any_start_map  # noqa: E402
import b_match_level as match  # noqa: E402


def test_345_triangle_at_rest():
    rows = [
        (F(1, 8), (0, 0), (0, 0)),
        (F(1, 8), (3, 0), (0, 0)),
        (F(3, 4), (0, 4), (0, 0)),
    ]
    first = match.levels(rows, expected_l2=0)[0]
    assert first.pair == (0, 1)
    assert first.c == F(3, 4) and first.f_over_n == 3
    w = F(1, 64 * 3) + F(3, 32 * 4) + F(3, 32 * 5)
    b = F(1, 64) / (2 * w)
    assert first.b.lo <= b <= first.b.hi
    assert first.h_min.lo <= F(17, 120) <= first.h_min.hi
    assert not first.qualifies()


def test_retrograde_pair_on_an_exact_negative_energy_level():
    rows = [
        (F(1, 2), (-F(49, 99), 0), (0, F(49, 99))),
        (F(49, 100), (F(50, 99), 0), (0, -F(50, 99))),
        (F(1, 100), (100, 0), (0, F(1, 2))),
    ]
    # Binary centre at rest. Outer speed 1/2 is relative to that centre.
    n, f = F(49, 198), F(99, 10000)
    spin = 50 * f - n
    energy = (
        n / 2
        - F(49, 200)
        + f / 8
        - F(1, 200) / (100 + F(49, 99))
        - F(49, 10000) / (100 - F(50, 99))
    )
    assert spin == F(4901, 19800)
    assert energy == -F(46616654005379, 388070694000000)
    first = match.levels(rows, expected_l2=spin**2)[0]
    assert first.qualifies() and first.f_over_n == f / n
    assert first.b.lo <= -F(49, 200) / (2 * energy) <= first.b.hi
    assert F(45900, 1000) < first.h_min.lo <= first.h_min.hi < F(45901, 1000)


def test_centre_motion_rotation_and_newton_scaling():
    rows = any_start_map.draw("litmas", 1772)
    original = match.levels(rows)[1]
    transformed = [(m, (2, 9 * x - 1, 9 * y), (1, u / 3, v / 3 + 1)) for m, (x, y), (u, v) in rows]
    scaled = match.levels(transformed)[1]
    assert scaled.pair == original.pair == (0, 2)
    assert scaled.b.lo <= 9 * original.b.hi and scaled.b.hi >= 9 * original.b.lo
    assert scaled.h_min.lo <= original.h_min.hi and scaled.h_min.hi >= original.h_min.lo
    assert F(35080, 1000) < scaled.h_min.lo <= scaled.h_min.hi < F(35081, 1000)
    assert scaled.qualifies(min_spin=35)
    assert not scaled.qualifies(min_spin=36)
    assert not scaled.qualifies(min_spin=35, max_ratio=F(1, 20))


def test_independent_spin_and_qualifying_pairs_on_the_sample():
    results = match.scan()
    accepted = {n: [x.pair for x in pairs] for n, (_, pairs) in results.items() if pairs}
    assert len(results) == 195
    assert accepted == {
        300: [(0, 2)],
        421: [(0, 2)],
        595: [(0, 2)],
        689: [(0, 2)],
        912: [(1, 2)],
        939: [(0, 2)],
        1126: [(1, 2)],
        1149: [(0, 1)],
        1292: [(0, 2)],
        1319: [(0, 1)],
        1329: [(1, 2)],
        1557: [(1, 2)],
        1564: [(1, 2)],
        1641: [(1, 2)],
        1694: [(0, 2)],
        1721: [(0, 1)],
        1772: [(0, 2)],
        1799: [(1, 2)],
        1903: [(1, 2)],
        1916: [(1, 2)],
    }
    assert Counter(results[n][0] for n in accepted) == dict(hit=3, leaves=7, late=7, waiting=3)


def test_fail_closed_on_inexact_or_inconsistent_data():
    rows = any_start_map.draw("litmas", 1557)
    m, p, u = rows[0]
    with pytest.raises(TypeError):
        match.levels([(m, [float(x) for x in p], u), *rows[1:]])
    with pytest.raises(ValueError):
        match.levels([(m + 1, p, u), *rows[1:]])
    with pytest.raises(ValueError):
        match.levels([(m, p, [10**6] * len(p)), *rows[1:]])
    with pytest.raises(ArithmeticError):
        match.levels(rows, expected_l2=0)
    with pytest.raises(TypeError):
        match.levels(rows)[0].qualifies(35.0)


def test_the_euler_pair_flip_keeps_the_level():
    import b_radial_flip

    original, changed = b_radial_flip.twins()
    assert original != changed
    assert match.angular_momentum_squared(original) == match.angular_momentum_squared(changed)
    assert match.kept.energy(original).hi == match.kept.energy(changed).hi
