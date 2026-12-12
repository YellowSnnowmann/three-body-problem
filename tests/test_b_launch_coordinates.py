"""Exact launch-coordinate checks at circular, eccentric and tilted inputs."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_launch_algebra as algebra
import b_launch_coordinates as launch


def _circle():
    positive, negative = algebra.harmonic(1), algebra.harmonic(-1)
    cosine = algebra.scale(algebra.add(positive, negative), F(1, 2))
    sine = algebra.scale(
        algebra.add(
            algebra.harmonic(-1, 1),
            algebra.scale(algebra.harmonic(1, 1), -1),
        ),
        F(1, 2),
    )
    return cosine, sine


def _first_order_expected(limit):
    cosine, sine = _circle()
    semimajor, x, y, z, t = (algebra.variable(index) for index in range(5))
    anomaly = algebra.trim(
        algebra.add(
            algebra.scale(algebra.mul(y, cosine, limit), -1),
            algebra.mul(x, sine, limit),
        ),
        limit,
    )
    first = algebra.add(
        cosine,
        algebra.scale(algebra.mul(sine, anomaly, limit), -1),
        algebra.scale(x, -1),
        algebra.scale(algebra.mul(semimajor, cosine, limit), 2),
    )
    second = algebra.add(
        sine,
        algebra.mul(cosine, anomaly, limit),
        algebra.scale(y, -1),
        algebra.scale(algebra.mul(semimajor, sine, limit), 2),
    )
    third = algebra.add(
        algebra.mul(z, sine, limit),
        algebra.scale(algebra.mul(t, cosine, limit), -1),
    )
    return tuple(algebra.trim(value, limit) for value in (first, second, third))


def test_circular_reference():
    positions = launch.position(12)
    cosine, sine = _circle()
    assert tuple(algebra.trim(value, 0) for value in positions) == (cosine, sine, {})
    assert tuple(algebra.evaluate(value) for value in positions) == (1, 0, 0)


def test_eccentric_first_order_and_tilt():
    limit = 6
    actual = tuple(algebra.trim(value, limit) for value in launch.position(limit))
    assert actual == _first_order_expected(limit)


def test_weight_truncation_and_domain():
    limit = 15
    positions = launch.position(limit)
    assert all(
        6 * sum(key[:5]) + 3 * sum(key[5:11]) <= limit
        for polynomial in positions
        for key in polynomial
    )
    with pytest.raises(ValueError):
        launch.position(-1)
