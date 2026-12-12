"""Exact checks for note 95's forced-pair examples.

Joins by reading: note 95's comparison of the two orientations and its Kepler
eccentricity calculation. This test checks the initial data only. No external
sources are used.
"""

import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent / "three_bodies"
sys.path.insert(0, str(HERE))

import b_forced_pair as forced  # noqa: E402


def _dot(a, b):
    return sum((x * y for x, y in zip(a, b, strict=True)), Fraction(0))


def _subtract(a, b):
    return tuple(x - y for x, y in zip(a, b, strict=True))


def _cross2(a, b):
    return a[0] * b[1] - a[1] * b[0]


def _eccentricity(q, u, central_mass):
    assert all(coordinate == 0 for coordinate in q[1:])
    radius = abs(q[0])
    speed_squared = _dot(u, u)
    q_dot_u = _dot(q, u)
    return tuple(
        ((speed_squared - central_mass / radius) * coordinate - q_dot_u * speed) / central_mass
        for coordinate, speed in zip(q, u, strict=True)
    )


def _angular_momentum(rows):
    masses = [row[0] for row in rows]
    total = sum(masses)
    centre = tuple(
        sum((m * row[1][axis] for m, row in zip(masses, rows, strict=True)), Fraction(0)) / total
        for axis in range(2)
    )
    drift = tuple(
        sum((m * row[2][axis] for m, row in zip(masses, rows, strict=True)), Fraction(0)) / total
        for axis in range(2)
    )
    return sum(
        (
            m * _cross2(_subtract(row[1], centre), _subtract(row[2], drift))
            for m, row in zip(masses, rows, strict=True)
        ),
        Fraction(0),
    )


def _exact_collinear_energy(rows):
    """Barycentric energy as a rational sum for starts on the x axis."""
    for _, place, _ in rows:
        assert all(coordinate == 0 for coordinate in place[1:])
    total = sum(row[0] for row in rows)
    energy = Fraction(0)
    for i in range(len(rows)):
        for j in range(i + 1, len(rows)):
            mi, xi, vi = rows[i]
            mj, xj, vj = rows[j]
            distance = abs(xj[0] - xi[0])
            relative_speed = _subtract(vj, vi)
            energy += mi * mj * (_dot(relative_speed, relative_speed) / (2 * total) - 1 / distance)
    return energy


def _assert_gaps_exceed(rows, d):
    for i in range(len(rows)):
        for j in range(i + 1, len(rows)):
            separation = _subtract(rows[j][1], rows[i][1])
            assert _dot(separation, separation) > d**2


def _assert_resonant_eccentricities(rows, d, P, e):
    scaled = [(mass / d, tuple(x / d for x in place), velocity) for mass, place, velocity in rows]
    m1, q1, v1 = scaled[0]
    m2, q2, v2 = scaled[1]
    pair_mass = m1 + m2
    pair_centre = tuple((m1 * x + m2 * y) / pair_mass for x, y in zip(q1, q2, strict=True))
    pair_velocity = tuple((m1 * x + m2 * y) / pair_mass for x, y in zip(v1, v2, strict=True))

    q = _subtract(q2, q1)
    u = _subtract(v2, v1)
    assert _eccentricity(q, u, pair_mass) == (0, 0, 0)

    outer_q = _subtract(scaled[2][1], pair_centre)
    outer_u = _subtract(scaled[2][2], pair_velocity)
    assert _eccentricity(outer_q, outer_u, sum(row[0] for row in scaled)) == (0, e, 0)
    assert outer_q == (P, 0, 0)


def test_forced_pair_orientations_have_equal_exact_integrals_and_expected_ellipses():
    for n, d in (
        (2, Fraction(1, 1000)),
        (3, Fraction(2, 17)),
        (7, Fraction(1, 13)),
        (10**6, Fraction(1, 1000)),
    ):
        aligned = forced.family(n, True, d)
        reversed_orientation = forced.family(n, False, d)
        assert aligned["P"] == reversed_orientation["P"] == Fraction(4 * n**2, 3)
        assert aligned["e"] == reversed_orientation["e"] == Fraction(1, 2)
        assert aligned["c"] == reversed_orientation["c"] == Fraction(5, 16)
        assert aligned["D"] == reversed_orientation["D"] == 2 * aligned["c"]
        assert aligned["g"] == reversed_orientation["g"] == 1 + aligned["D"] / (2 * aligned["P"])

        energy_a = _exact_collinear_energy(aligned["rows"])
        energy_b = _exact_collinear_energy(reversed_orientation["rows"])
        assert energy_a == energy_b < 0
        momentum_a = _angular_momentum(aligned["rows"])
        momentum_b = _angular_momentum(reversed_orientation["rows"])
        assert momentum_a == momentum_b == d**2 * (Fraction(n, 3) + Fraction(3, 16) * aligned["g"])

        _assert_gaps_exceed(aligned["rows"], d)
        _assert_gaps_exceed(reversed_orientation["rows"], d)

        for state, sign in ((aligned, 1), (reversed_orientation, -1)):
            rows = state["rows"]
            scaled = [
                (mass / d, tuple(x / d for x in place), velocity) for mass, place, velocity in rows
            ]
            inner_q = _subtract(scaled[1][1], scaled[0][1])
            inner_u = _subtract(scaled[1][2], scaled[0][2])
            assert _eccentricity(inner_q, inner_u, scaled[0][0] + scaled[1][0]) == (
                0,
                sign * state["c"] / state["P"],
            )

            pair_mass = scaled[0][0] + scaled[1][0]
            pair_centre = tuple(
                (scaled[0][0] * x + scaled[1][0] * y) / pair_mass
                for x, y in zip(scaled[0][1], scaled[1][1], strict=True)
            )
            pair_velocity = tuple(
                (scaled[0][0] * x + scaled[1][0] * y) / pair_mass
                for x, y in zip(scaled[0][2], scaled[1][2], strict=True)
            )
            outer_q = _subtract(scaled[2][1], pair_centre)
            outer_u = _subtract(scaled[2][2], pair_velocity)
            assert _eccentricity(outer_q, outer_u, sum(row[0] for row in scaled)) == (
                0,
                state["e"],
            )


def test_resonant_family_is_exactly_circular_and_has_positive_gaps():
    from math import isqrt

    for n, d in (
        (2, Fraction(1, 1000)),
        (3, Fraction(2, 17)),
        (8, Fraction(1, 13)),
        (10**6, Fraction(1, 1000)),
    ):
        state = forced.resonant(n, d)
        t = Fraction(isqrt(3 * n * n) - isqrt(2 * n * n), n)
        assert state["C"] ** 2 + state["S"] ** 2 == 1
        assert abs(state["C"] ** 2 - Fraction(2, 3)) <= Fraction(4, n)
        assert state["g"] == 1 + Fraction(1, n * isqrt(n))
        assert state["C"] == (1 - t**2) / (1 + t**2)
        assert state["S"] == 2 * t / (1 + t**2)

        rows = state["rows"]
        _assert_gaps_exceed(rows, d)
        _assert_resonant_eccentricities(rows, d, state["P"], state["e"])
        assert _exact_collinear_energy(rows) < 0
