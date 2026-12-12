"""Quadratic correction checks for the local Euler graph."""

import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_euler_jet as jet
import b_euler_space as space
from b_euler_field import ONE, RATE, ZERO


def test_stable_shape_matches_note_68_curvature():
    slope = -jet._SLOPE
    stable = (ONE, slope, -RATE, -RATE * slope)
    beta = space.BETA
    projected = jet._row((ZERO, ZERO, ONE, ZERO))
    expected = beta * projected * (-3 + 9 * slope**2 / 2) / (3 * RATE)
    state = ((ZERO,) * 4, stable, (ZERO,) * 4)
    assert jet._row(stable) == ZERO
    assert jet._correction(state) == expected


def test_vertical_only_matches_note_66_integral():
    a, b, z, u = map(F, (1, -2, 3, 4))
    vertical = (a, b, z, u)
    state = ((ZERO,) * 4, (ZERO,) * 4, vertical)
    d = jet.MODE
    t = RATE**2
    l1 = (t + d + 1) ** 2 - 4 * d
    l2 = RATE * (t + 4 * d)
    cross = RATE * ((t + d + 1) * a * z + 2 * b * u) + (t + d - 1) * a * u + (t + 1 - d) * b * z
    square = (t + 2 * d) * z**2 + 2 * RATE * z * u + 2 * u**2
    expected = jet._row((ZERO, ZERO, ONE, ZERO)) * (
        3 * d * cross / l1 + F(3, 2) * space.BETA * square / l2
    )
    assert jet._correction(state) == expected


def test_nongrowing_transport_identity():
    raw = (RATE + 1, F(2), RATE**2, F(-3))
    amplitude = jet._row(raw)
    shape = tuple(
        value - amplitude * vector for value, vector in zip(raw, jet._GROWING, strict=True)
    )
    assert jet._row(shape) == ZERO
    state = (
        (F(1), F(-2), F(3), F(4)),
        shape,
        (F(-1), F(2), F(1, 2), F(3, 2)),
    )
    image = jet._linear(state)
    q_state = jet._correction(state)
    derivative = jet._correction(jet._add(state, image)) - q_state - jet._correction(image)
    assert RATE * q_state - derivative == jet._forcing(state)
