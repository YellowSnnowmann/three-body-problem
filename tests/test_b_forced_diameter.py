"""Exact checks for the forced-pair diameter constants in notes 96 and 102.

Joins by reading: both notes' definitions of the dimensionless constants and
the conditional diameter and obstruction theorems. The hand proofs and hit
classification are not checked here. No outside sources are used.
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


def test_circuit_bounds_uses_its_own_exact_boundary_and_powers():
    masses = (3, 2, 1)
    gravity, cutoff = Fraction(2, 3), Fraction(3, 5)
    boundary = 10**1000
    P = Fraction(boundary**2) + Fraction(1, 2)
    result = forced.circuit_bounds(
        masses, gravity, cutoff, _input_for_P(masses, gravity, cutoff, P)
    )
    eta = Fraction(1, 10**120 * boundary**3)

    assert result == {
        "P": P,
        "H": boundary,
        "C": Fraction(10),
        "eta": eta,
        "threshold": gravity * 6 / cutoff * (Fraction(1, 2) - eta),
        "diameter": cutoff * (10**125 * boundary**3 + 4),
        "minimum_outer_binding": gravity * 5 / cutoff * eta,
    }
    below = Fraction((boundary - 1) ** 2) + Fraction(1, 2)
    assert (
        forced.circuit_bounds(masses, gravity, cutoff, _input_for_P(masses, gravity, cutoff, below))
        is None
    )
    assert (
        forced.circuit_bounds(
            (3, 3, 1), gravity, cutoff, _input_for_P((3, 3, 1), gravity, cutoff, P)
        )
        is None
    )


def _circuit_rows(n, *, eta_factor=Fraction(1, 2), parabolic_outer=False):
    """The exact note 102 state, with optional incorrect g or a parabolic outer orbit."""
    cutoff = Fraction(5)
    P = Fraction(6, 5) * n**2
    H = isqrt(P.numerator // P.denominator)
    eta = Fraction(1, 10**120 * H**3)
    t = Fraction(0) if parabolic_outer else Fraction(5, 16 * P)
    g = 1 + t + eta_factor * eta
    q = cutoff * g**2
    u = 1 / g
    outer_x = -Fraction(1, n) if parabolic_outer else -Fraction(1, 2 * n)
    positions = (-Fraction(2, 5) * q, Fraction(3, 5) * q, cutoff * P)
    velocities = (
        (Fraction(0), -Fraction(2, 5) * u),
        (Fraction(0), Fraction(3, 5) * u),
        (outer_x, Fraction(1, n)),
    )
    rows = [
        (mass, (x, Fraction(0)), velocity)
        for mass, x, velocity in zip((3, 2, 1), positions, velocities, strict=True)
    ]
    return rows, eta


def test_circuit_diameter_uses_outer_binding_and_rejects_old_and_wrong_states():
    n = 10**1001
    cutoff = Fraction(5)
    rows, eta = _circuit_rows(n)
    P = Fraction(6, 5) * n**2
    H = isqrt(P.numerator // P.denominator)
    expected = cutoff * (10**125 * H**3 + 4)

    assert forced.diameter_until_breach(rows, gravity=1, cutoff=cutoff) is None
    assert forced.circuit_diameter_until_breach(rows, gravity=1, cutoff=cutoff) == expected
    wrong_g_rows, _ = _circuit_rows(n, eta_factor=2)
    assert forced.circuit_diameter_until_breach(wrong_g_rows, gravity=1, cutoff=cutoff) is None

    parabolic_rows, _ = _circuit_rows(n, parabolic_outer=True)
    energy_magnitude = -_collinear_energy(parabolic_rows)
    threshold = Fraction(6, 5) * (Fraction(1, 2) - eta)
    assert energy_magnitude > threshold
    assert forced.circuit_diameter_until_breach(parabolic_rows, gravity=1, cutoff=cutoff) is None


def _circuit_obstruction_rows(n, *, outer_binding=None):
    rows, eta = _circuit_rows(n, parabolic_outer=True)
    if outer_binding == "hit":
        vx = -(1 - n**2 * eta / 2) / n
        rows[2] = (rows[2][0], rows[2][1], (vx, Fraction(1, n)))
    elif outer_binding == "too_strong":
        rows, eta = _circuit_rows(n)
    return rows, eta


def _outer_specific_binding(rows, gravity=Fraction(1)):
    total_mass = sum(row[0] for row in rows)
    pair_mass = rows[0][0] + rows[1][0]
    pair_centre = tuple(
        (rows[0][0] * x + rows[1][0] * y) / pair_mass
        for x, y in zip(rows[0][1], rows[1][1], strict=True)
    )
    pair_velocity = tuple(
        (rows[0][0] * x + rows[1][0] * y) / pair_mass
        for x, y in zip(rows[0][2], rows[1][2], strict=True)
    )
    outer_position = tuple(x - y for x, y in zip(rows[2][1], pair_centre, strict=True))
    outer_velocity = tuple(x - y for x, y in zip(rows[2][2], pair_velocity, strict=True))
    assert all(coordinate == 0 for coordinate in outer_position[1:])
    radius = abs(outer_position[0])
    speed_squared = sum(coordinate**2 for coordinate in outer_velocity)
    return speed_squared / 2 - gravity * total_mass / radius


def test_circuit_obstruction_classifies_hit_band_and_invariant_inputs():
    n = 10**1001
    cutoff = Fraction(5)
    hit_rows, eta = _circuit_obstruction_rows(n, outer_binding="hit")
    binding = _outer_specific_binding(hit_rows)
    assert binding == -eta / 2 + n**2 * eta**2 / 8
    assert -eta < binding < -eta / 4

    P = Fraction(6, 5) * n**2
    h_squared = (5 * P / n) ** 2
    circuit = forced.circuit_bounds((3, 2, 1), 1, cutoff, h_squared)
    old = forced.forced_bounds((3, 2, 1), 1, cutoff, h_squared)
    energy_magnitude = -_collinear_energy(hit_rows)
    assert circuit is not None and old is not None
    assert energy_magnitude > circuit["threshold"]
    assert energy_magnitude < old["threshold"]

    assert forced.circuit_obstruction(hit_rows, gravity=1, cutoff=cutoff) == "hit"
    shifted_shuffled = _with_3d_drift(hit_rows[2:] + hit_rows[:2])
    assert forced.circuit_obstruction(shifted_shuffled, gravity=1, cutoff=cutoff) == "hit"

    parabolic_rows, _ = _circuit_obstruction_rows(n)
    assert _outer_specific_binding(parabolic_rows) == 0
    assert forced.circuit_obstruction(parabolic_rows, gravity=1, cutoff=cutoff) == "hit_or_escape"

    too_strong_rows, _ = _circuit_obstruction_rows(n, outer_binding="too_strong")
    assert _outer_specific_binding(too_strong_rows) < -eta
    assert forced.circuit_obstruction(too_strong_rows, gravity=1, cutoff=cutoff) is None
