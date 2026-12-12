"""Exact checks for the forced-pair diameter constants in note 96.

Joins by reading: note 96's definitions of the dimensionless constants and
the conditional diameter theorem. The conditional theorem is not checked
here. No outside sources are used.
"""

import sys
from fractions import Fraction
from math import isqrt
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1] / "three_bodies"
sys.path.insert(0, str(HERE))

import b_diameter  # noqa: E402
import b_forced_diameter as forced  # noqa: E402


def _input_for_P(masses, gravity, cutoff, P):
    return P * gravity * sum(masses) * cutoff


def test_fractional_P_uses_floor_sqrt_and_exact_constants_at_boundary():
    masses = (3, 2, 1)
    gravity, cutoff = Fraction(2, 3), Fraction(3, 5)
    C = 10
    boundary = C**160
    P = Fraction(boundary**2) + Fraction(1, 2)
    result = forced.forced_bounds(masses, gravity, cutoff, _input_for_P(masses, gravity, cutoff, P))

    assert result == {
        "P": P,
        "H": boundary,
        "C": Fraction(C),
        "eta": Fraction(1, C**70 * boundary**5),
        "threshold": gravity * 3 * 2 / cutoff * (Fraction(1, 2) - Fraction(1, C**70 * boundary**5)),
        "diameter": cutoff * (C**75 * boundary**5 + 4),
        "maximum_initial_radius": 3 * P * cutoff,
    }
    assert (
        forced.forced_bounds(
            masses,
            gravity,
            cutoff,
            _input_for_P(masses, gravity, cutoff, Fraction((boundary - 1) ** 2) + Fraction(1, 2)),
        )
        is None
    )
    fractional_above = P + Fraction(1, 4)
    above = forced.forced_bounds(
        masses, gravity, cutoff, _input_for_P(masses, gravity, cutoff, fractional_above)
    )
    assert above is not None
    assert above["H"] == boundary
    assert above["P"] == fractional_above


def test_forced_threshold_is_stronger_than_old_diameter_bound_at_same_scale():
    masses = (3, 2, 1)
    gravity = cutoff = Fraction(1)
    H = 10**160
    P = H**2
    initial_diameter = P + 4
    h_squared = _input_for_P(masses, gravity, cutoff, P)

    result = forced.forced_bounds(masses, gravity, cutoff, h_squared)
    old = b_diameter.diameter_bounds(masses, gravity, cutoff, initial_diameter)

    assert result is not None
    assert result["H"] == H
    assert result["P"] == P
    assert result["maximum_initial_radius"] == 3 * P
    assert result["threshold"] < old["threshold"]
    assert result["threshold"] == 6 * (Fraction(1, 2) - Fraction(1, 10**870))


def test_equal_pair_masses_and_invalid_inputs_are_refused():
    large = 10**400
    assert forced.forced_bounds((3, 3, 1), 1, 1, large) is None

    with pytest.raises(ValueError):
        forced.forced_bounds((1, 2), 1, 1, 1)
    with pytest.raises(ValueError):
        forced.forced_bounds((1, 2, 3), 0, 1, 1)
    with pytest.raises(ValueError):
        forced.forced_bounds((1, 2, 3), 1, 1, 0)
    with pytest.raises(TypeError):
        forced.forced_bounds((1, 2.0, 3), 1, 1, 1)
    with pytest.raises(TypeError):
        forced.forced_bounds((1, 2, 3), 1, 1, 1.0)
    with pytest.raises(TypeError):
        forced.forced_bounds((1, 2, 3), 1, True, 1)


def _forced_initial_rows(n, *, eta_factor=Fraction(1, 2)):
    """The collinear exact state from note 96, with q=position2-position1."""
    cutoff = Fraction(5)
    P = Fraction(6, 5) * n**2
    H = isqrt(P.numerator // P.denominator)
    eta = Fraction(1, 10**70 * H**5)
    t = Fraction(5, 16 * P)
    g = 1 + t + Fraction(3, 2) * t**2 + eta_factor * eta
    q = cutoff * g**2
    u = 1 / g
    positions = (-Fraction(2, 5) * q, Fraction(3, 5) * q, cutoff * P)
    velocities = (
        (Fraction(0), -Fraction(2, 5) * u),
        (Fraction(0), Fraction(3, 5) * u),
        (-Fraction(1, 2 * n), Fraction(1, n)),
    )
    return [
        (mass, (x, Fraction(0)), velocity)
        for mass, x, velocity in zip((3, 2, 1), positions, velocities, strict=True)
    ]


def _collinear_energy(rows, gravity=Fraction(1)):
    """Exact centre-frame energy for rows on the x axis."""
    masses = [row[0] for row in rows]
    total = sum(masses)
    energy = Fraction(0)
    for _, place, _ in rows:
        assert all(coordinate == 0 for coordinate in place[1:])
    for i in range(len(rows)):
        for j in range(i + 1, len(rows)):
            mi, xi, vi = rows[i]
            mj, xj, vj = rows[j]
            distance = abs(xj[0] - xi[0])
            speed_squared = sum((b - a) ** 2 for a, b in zip(vi, vj, strict=True))
            energy += mi * mj * (speed_squared / (2 * total) - gravity / distance)
    return energy


def _with_3d_drift(rows):
    """Rotate the line by a rational orthogonal map, then add common shifts."""
    position_shift = (Fraction(7), Fraction(-3), Fraction(2))
    velocity_shift = (Fraction(2, 7), Fraction(-1, 4), Fraction(3, 5))
    lifted = []
    for mass, (x, y), (vx, vy) in rows:
        place = (
            Fraction(3, 5) * x + position_shift[0],
            y + position_shift[1],
            Fraction(4, 5) * x + position_shift[2],
        )
        velocity = (
            Fraction(3, 5) * vx + velocity_shift[0],
            vy + velocity_shift[1],
            Fraction(4, 5) * vx + velocity_shift[2],
        )
        lifted.append((mass, place, velocity))
    return lifted


def test_diameter_until_breach_accepts_exact_state_order_and_3d_drift():
    n = 10**161
    cutoff = Fraction(5)
    rows = _forced_initial_rows(n)
    result = forced.diameter_until_breach(rows, gravity=1, cutoff=cutoff)

    P = Fraction(6, 5) * n**2
    H = isqrt(P.numerator // P.denominator)
    eta = Fraction(1, 10**70 * H**5)
    expected = cutoff * (10**75 * H**5 + 4)
    assert result == expected
    assert forced.diameter_until_breach(rows[2:] + rows[:2], gravity=1, cutoff=cutoff) == expected
    assert forced.diameter_until_breach(_with_3d_drift(rows), gravity=1, cutoff=cutoff) == expected

    energy_magnitude = -_collinear_energy(rows)
    initial_diameter = max(
        abs(rows[i][1][0] - rows[j][1][0]) for i in range(3) for j in range(i + 1, 3)
    )
    old = b_diameter.diameter_bounds((3, 2, 1), 1, cutoff, initial_diameter)
    new_threshold = Fraction(6, 5) * (Fraction(1, 2) - eta)
    assert old["threshold"] > energy_magnitude > new_threshold

    wrong_g_rows = _forced_initial_rows(n, eta_factor=2)
    assert forced.diameter_until_breach(wrong_g_rows, gravity=1, cutoff=cutoff) is None
