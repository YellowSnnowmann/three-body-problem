"""Exact grazing inputs for the large-distance classifier; outcome joins are by hand."""

import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_grazing import classify

N = 10**12
S = N**2
MASSES = (F(1, 8), F(1, 8), F(3, 4))
INNER_Q = (F(-8, 5), F(0), F(0))
INNER_U = (F(0), F(-1, 4), F(0))
SPATIAL_MASSES = (F(1, 12), F(1, 6), F(3, 4))


def _cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def _subtract(a, b):
    return tuple(x - y for x, y in zip(a, b, strict=True))


def _rows(direction, floor, *, h=0, radial_scale=1, outer_factor=1):
    dx, dy, dz = direction
    jd = (-dy, dx, F(0))
    q1 = tuple(-x / 2 for x in INNER_Q)
    q2 = tuple(x / 2 for x in INNER_Q)
    u1 = tuple(-x / 2 for x in INNER_U)
    u2 = tuple(x / 2 for x in INNER_U)
    outer_distance = outer_factor * S
    outer_q = (outer_distance * dx, outer_distance * dy, outer_distance * dz)
    outer_v = tuple(
        radial_scale * x / N + h * jd[i] / outer_distance for i, x in enumerate(direction)
    )
    rows = (
        (MASSES[0], q1, u1),
        (MASSES[1], q2, u2),
        (MASSES[2], outer_q, outer_v),
    )
    assert _subtract(q2, q1) == INNER_Q
    assert _subtract(u2, u1) == INNER_U
    assert all(
        sum(x * x for x in _subtract(rows[i][1], rows[j][1])) > floor**2
        for i, j in ((0, 1), (0, 2), (1, 2))
    )
    return rows


def _centered_invariants(rows):
    total = sum(mass for mass, _, _ in rows)
    centre = tuple(sum(mass * position[k] for mass, position, _ in rows) / total for k in range(3))
    drift = tuple(sum(mass * velocity[k] for mass, _, velocity in rows) / total for k in range(3))
    q = tuple(_subtract(position, centre) for _, position, _ in rows)
    v = tuple(_subtract(velocity, drift) for _, _, velocity in rows)
    kinetic = sum(
        mass * sum(x * x for x in velocity) / 2
        for (mass, _, _), velocity in zip(rows, v, strict=True)
    )
    angular = tuple(
        sum(
            mass * _cross(position, velocity)[axis]
            for (mass, _, _), position, velocity in zip(rows, q, v, strict=True)
        )
        for axis in range(3)
    )
    pair_signature = tuple(
        sorted(
            (
                rows[i][0] * rows[j][0],
                sum(x * x for x in _subtract(rows[i][1], rows[j][1])),
            )
            for i, j in ((0, 1), (0, 2), (1, 2))
        )
    )
    return kinetic, angular, pair_signature


def _unequal_spatial_rows(direction, floor):
    q1 = tuple(-F(2, 3) * x for x in INNER_Q)
    q2 = tuple(F(1, 3) * x for x in INNER_Q)
    u1 = tuple(-F(2, 3) * x for x in INNER_U)
    u2 = tuple(F(1, 3) * x for x in INNER_U)
    outer_q = tuple(S * x for x in direction)
    outer_v = tuple(F(3, 2) * x / N for x in direction)
    rows = (
        (SPATIAL_MASSES[0], q1, u1),
        (SPATIAL_MASSES[1], q2, u2),
        (SPATIAL_MASSES[2], outer_q, outer_v),
    )
    assert _subtract(q2, q1) == INNER_Q
    assert _subtract(u2, u1) == INNER_U
    assert all(
        sum(x * x for x in _subtract(rows[i][1], rows[j][1])) > floor**2
        for i, j in ((0, 1), (0, 2), (1, 2))
    )
    for axis in range(3):
        assert sum(SPATIAL_MASSES[i] * rows[i][1][axis] for i in range(2)) == 0
        assert sum(SPATIAL_MASSES[i] * rows[i][2][axis] for i in range(2)) == 0
    return rows


def _rescale(rows, floor):
    length_factor = F(1, 9)
    velocity_factor = F(3)
    scaled = tuple(
        (
            mass,
            tuple(length_factor * x for x in position),
            tuple(velocity_factor * x for x in velocity),
        )
        for mass, position, velocity in rows
    )
    return scaled, length_factor * floor


def test_radial_grazing_return_hit_and_escape_pairs():
    plus = (F(3, 5), F(4, 5), F(0))
    minus = (F(3, 5), F(-4, 5), F(0))
    near_floor = F(2, 5) - F(1, N**3)
    fast_floor = near_floor

    plus_rows = _rows(plus, near_floor)
    minus_rows = _rows(minus, near_floor)
    for plus_value, minus_value in zip(
        _centered_invariants(plus_rows), _centered_invariants(minus_rows), strict=True
    ):
        assert plus_value == minus_value
    assert classify(plus_rows, near_floor) == "clear return"
    assert classify(minus_rows, near_floor) == "hit"

    fast_plus = _rows(plus, fast_floor, radial_scale=F(3, 2))
    fast_minus = _rows(minus, fast_floor, radial_scale=F(3, 2))
    for plus_value, minus_value in zip(
        _centered_invariants(fast_plus), _centered_invariants(fast_minus), strict=True
    ):
        assert plus_value == minus_value
    assert classify(fast_plus, fast_floor) == "clear escape"
    assert classify(fast_minus, fast_floor) == "hit"


def test_transverse_grazing_return_hit_pair():
    floor = F(2, 5) - F(1, N**4)
    x_axis = (F(1), F(0), F(0))
    y_axis = (F(0), F(1), F(0))
    x_rows = _rows(x_axis, floor, h=1)
    y_rows = _rows(y_axis, floor, h=1)
    assert _centered_invariants(x_rows)[1] == _centered_invariants(y_rows)[1]
    assert classify(x_rows, floor) == "clear return"
    assert classify(y_rows, floor) == "hit"


def test_unequal_mass_spatial_escape_hit_and_newtonian_rescaling():
    floor = F(2, 5) - F(1, 2 * N**3)
    plus = (F(2, 3), F(2, 3), F(1, 3))
    minus = (F(2, 3), F(-2, 3), F(1, 3))
    plus_rows = _unequal_spatial_rows(plus, floor)
    minus_rows = _unequal_spatial_rows(minus, floor)

    assert _centered_invariants(plus_rows) == _centered_invariants(minus_rows)
    outer = _subtract(plus_rows[2][1], plus_rows[0][1])
    assert sum(x * y for x, y in zip(_cross(INNER_Q, outer), INNER_U, strict=True)) != 0
    assert classify(plus_rows, floor) == "clear escape"
    assert classify(minus_rows, floor) == "hit"

    scaled_plus, scaled_floor = _rescale(plus_rows, floor)
    scaled_minus, _ = _rescale(minus_rows, floor)
    assert _centered_invariants(scaled_plus) == _centered_invariants(scaled_minus)
    assert classify(scaled_plus, scaled_floor) == "clear escape"
    assert classify(scaled_minus, scaled_floor) == "hit"


def test_exact_threshold_directions():
    floor = F(2, 5) - F(1, 4 * N**3)
    distance = 2 * S
    for positive, negative, outcomes in (
        (
            (F(3, 5), F(4, 5), F(0)),
            (F(3, 5), F(-4, 5), F(0)),
            ("clear return", "hit"),
        ),
        (
            (F(5, 13), F(12, 13), F(0)),
            (F(5, 13), F(-12, 13), F(0)),
            ("clear escape", "hit"),
        ),
    ):
        plus = _rows(positive, floor, outer_factor=2)
        minus = _rows(negative, floor, outer_factor=2)
        assert _centered_invariants(plus) == _centered_invariants(minus)
        assert sum(x * x for x in plus[2][2]) == F(2, distance)
        assert classify(plus, floor) == outcomes[0]
        assert classify(minus, floor) == outcomes[1]


def test_hit_inside_the_uncertain_corrected_energy_strip():
    floor = F(2, 5) - F(1, 4 * N**3)
    nu = F(1, 4)
    mean_term = F(49, 125)
    stretch = 1 + nu * mean_term / (16 * N**4)
    corrected = (stretch**2 - 1) / (2 * N**2) - nu * mean_term / (2 * (2 * S) ** 3)
    assert 0 < corrected < 120000 * nu / (2 * S) ** 4
    for sign, result in ((1, None), (-1, "hit")):
        direction = (F(3, 5), sign * F(4, 5), F(0))
        rows = _rows(direction, floor, radial_scale=stretch, outer_factor=2)
        assert classify(rows, floor) == result
