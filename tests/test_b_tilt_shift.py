"""Exact residual and verdict checks for the mixed tilt shift in note 169.

The permutation and equal-mass reductions used here are hand joined to the
mass-weighted projection. No outside source is used.
"""

import sys
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_tilt_angle
import b_tilt_shift
from b_tilt_radical import Scalar
from b_tilt_triples import triples


def _residual_norm(masses, positions, velocities, gm, floor):
    g, raw_k, y, orientation = triples(masses, positions, velocities, gm, floor)
    value = b_tilt_shift.residual(masses, g, raw_k, y, orientation, gm, floor)
    _, _, metric, _ = b_tilt_angle.rate_geometry(masses)
    return g, raw_k, y, metric(value, value)


def test_residual_metric_norm_and_strict_verdict_survive_body_permutations():
    rows = (
        (F(1), (0, 0, 0), (0, 0, 0)),
        (F(2), (2, 0, 0), (1, 2, 3)),
        (F(3), (0, 3, 0), (-1, 1, 2)),
    )
    masses = tuple(row[0] for row in rows)
    positions = tuple(row[1] for row in rows)
    velocities = tuple(row[2] for row in rows)
    g, raw_k, y, norm = _residual_norm(masses, positions, velocities, F(1), F(1))

    assert any(g) and any(raw_k) and any(y)
    assert norm.sign() == 1
    verdicts = (
        b_tilt_shift.violation(masses, positions, velocities, 1, 1, ((F(0), F(1)),)),
        b_tilt_shift.violation(masses, positions, velocities, 1, 1, ((F(1, 10**10), F(1)),)),
    )
    assert verdicts == (True, False)

    for permutation in permutations(range(3)):
        permuted = tuple(rows[index] for index in permutation)
        pm = tuple(row[0] for row in permuted)
        pq = tuple(row[1] for row in permuted)
        pv = tuple(row[2] for row in permuted)
        _, _, _, permuted_norm = _residual_norm(pm, pq, pv, F(1), F(1))
        assert (permuted_norm - norm).sign() == 0
        assert (
            b_tilt_shift.violation(pm, pq, pv, 1, 1, ((F(0), F(1)),)),
            b_tilt_shift.violation(pm, pq, pv, 1, 1, ((F(1, 10**10), F(1)),)),
        ) == verdicts


def test_equal_mass_residual_has_independent_exact_values():
    masses = (F(1), F(1), F(1))
    g = (F(0), F(0), F(0))
    raw_k = (F(0), F(0), F(0))
    y = (F(1), F(-1), F(0))
    value = b_tilt_shift.residual(masses, g, raw_k, y, 1, 1, 1)
    _, apply_b, metric, rho2 = b_tilt_angle.rate_geometry(masses)

    assert rho2 == F(9, 4)
    assert apply_b(y) == (F(1, 2), F(-1, 2), F(0))
    expected = (F(9, 2), F(-9, 2), F(0))
    assert all((actual - exact).sign() == 0 for actual, exact in zip(value, expected, strict=True))
    assert (metric(value, value) - Scalar(F(27), rho2)).sign() == 0


def test_strict_margin_changes_sign_at_the_exact_equal_mass_threshold():
    rho2 = F(9, 4)
    rho = Scalar.root(rho2, rho2)
    residual_norm = Scalar(F(27), rho2)
    shape_norm = F(4, 3)
    threshold = F(3, 2 * 10**20)

    def margin(error):
        bound = 10**20 * (F(3, 2) + rho) * Scalar(error, rho2)
        return residual_norm - shape_norm * bound * bound

    assert margin(threshold - F(1, 2 * 10**20)).sign() == 1
    assert margin(threshold).sign() == 0
    assert margin(threshold + F(1, 2 * 10**20)).sign() == -1
