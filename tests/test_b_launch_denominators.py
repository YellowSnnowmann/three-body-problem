"""Finite arithmetic checks for notes 26 to 28 and 40."""

import subprocess
import sys
from fractions import Fraction as F
from itertools import combinations
from math import floor
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1] / "three_bodies"
sys.path.insert(0, str(HERE))

import b_launch as launch  # noqa: E402
import b_launch_denominators as den  # noqa: E402


def test_uniform_phase_estimates():
    subprocess.run(
        [str(Path(sys.executable).parent / "chemlean"), "b_uniform_twist.chem.py"],
        cwd=HERE,
        check=True,
    )


def test_simplest_is_strict_and_minimal():
    points = sorted({F(n, q) for q in range(1, 10) for n in range(3 * q + 1)})
    for a, b in combinations(points, 2):
        t = den.simplest_inside(a, b)
        assert a < t < b
        assert all(F(floor(q * a) + 1, q) >= b for q in range(1, t.denominator))
    big = 10**200
    assert den.simplest_inside(0, F(1, big)) == F(1, big + 1)
    assert den.simplest_inside(big, big + 1) == F(2 * big + 1, 2)


def test_select_on_physical_launch_band():
    args = F(1, 10**6), F(1, 10**6), 10**4
    start = launch.launch(*args)
    beta = 2 * start.b
    bounds = launch.bracket_b_band(*args, beta)
    t = den.simplest_inside(*bounds.interval)
    selected = launch.launch(*args, t)
    assert beta < selected.b < 2 * beta
    assert selected.energy == start.energy
    assert selected.angular_momentum == start.angular_momentum


def test_count_bound_on_exact_families():
    for n in (5, 80, 800):
        w = F(1, n**2)
        span = 3 * n * w
        dens = [den.simplest_inside(i * 3 * w, (3 * i + 2) * w).denominator for i in range(n)]
        for q in (2, n, 4 * n, n**2):
            assert den.guaranteed_hits(n, w, span, q) <= sum(x <= q for x in dens)
        q = den.denominator_for_majority(n, w, span)
        assert 2 * sum(x <= q for x in dens) >= n


def test_denominator_scaling_for_large_symbols():
    # Illustrative constants for the arithmetic lemma alone.
    for n in (20, 40, 80):
        count = 2 ** (3 * n)
        w = F(1, 2 ** (5 * n + 2))
        limit = den.denominator_for_majority(count, w, F(1, 4**n))
        assert limit <= 16 * 2 ** (5 * n // 2)


def test_rejects_bad_inputs():
    with pytest.raises(ValueError):
        den.simplest_inside(1, 1)
    with pytest.raises(TypeError):
        den.simplest_inside(0, 0.25)
    with pytest.raises(ValueError):
        den.guaranteed_hits(4, 1, 3, 10)
    with pytest.raises(ValueError):
        den.denominator_for_majority(0, 1, 10)


def test_isolate_threshold_candidate_with_strict_endpoints():
    for limit in range(1, 18):
        lattice = {F(n, q) for q in range(1, limit + 1) for n in range(2 * q + 1)}
        for j in range(2 * limit**2):
            lo, hi = F(j, limit**2), F(j + 1, limit**2)
            inside = [x for x in lattice if lo < x < hi]
            assert len(inside) <= 1
            assert den.possible_threshold(lo, hi, limit) == (inside[0] if inside else None)
    q = 10**100 + 1
    candidate = F(1, q)
    radius = F(1, 2 * q**2)
    assert den.possible_threshold(candidate - radius, candidate + radius, q) == candidate
    assert den.possible_threshold(candidate - radius, candidate + radius, q - 1) is None
    with pytest.raises(ValueError, match="width"):
        den.possible_threshold(0, 1, 2)
    with pytest.raises(ValueError, match="positive integer"):
        den.possible_threshold(0, 1, False)


def test_clustered_hits_against_least_denominators():
    w = F(1, 2**20)
    centres = [F(i, 16) + j * 2 * w for i in range(1, 16) for j in range(100)]
    covers = [(1, 1), (15, 198 * w), (len(centres), 0)]
    dens = [den.simplest_inside(x - w, x + w).denominator for x in centres]
    for q in (1, 16, 100, 500, 5000, 10**4, 10**5, 2**20, 2**20 + 1):
        hits = den.clustered_hits(len(centres), w, covers, q)
        assert hits <= sum(d <= q for d in dens)
    assert den.clustered_hits(len(centres), w, covers, 2**20 + 1) == len(centres)


def test_product_of_radius_bands_in_any_order():
    # Synthetic trees with unit constants, not physical launch data.
    for word in [(5, 6, 7), (7, 6, 5), (0, 0, 18), (12, 16, 20, 30)]:
        covers = []
        s = 0
        for n in word:
            covers.append((2 ** (3 * s), F(1, 2 ** (5 * s + 2 * n))))
            s += n
        count, width = 2 ** (3 * s), F(1, 2 ** (5 * s + 1))
        limit = 1024 * 2 ** (5 * s // 2)
        assert den.clustered_hits(count, width, covers, limit) >= count // 2
        if word[0] != max(word):
            assert den.clustered_hits(count, width, covers[:1], limit) == 0


def test_invalid_midpoint_covers():
    for covers in ([], [(1, -1)], [(0, 10)], [(3, 0)], [(False, 1)]):
        with pytest.raises(ValueError):
            den.clustered_hits(4, F(1, 10), covers, 1)
    with pytest.raises(TypeError):
        den.clustered_hits(1, 1, [(1, 0.5)], 1)
    with pytest.raises(ValueError):
        den.clustered_hits(1, 0, [(1, 1)], 1)
    with pytest.raises(ValueError):
        den.clustered_hits(1, 1, [(1, 1)], 0)
