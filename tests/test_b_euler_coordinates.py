"""Exact phase and height coordinates for note 146.

The conversion between the rational launch parameters and the (X,Y,W)
coordinates is a hand join to note 146. Its certified hit/escape reading is
joined to the refinement argument in note 138. No outside source is used.
"""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_euler_coordinates
import b_euler_phase
import b_euler_phase_jet
import b_euler_refine
from b_euler_phase import INERTIA, SECOND_INERTIA


def test_exact_phase_height_coordinates_and_refined_fates():
    n = 10**60
    e = F(1, n)
    t = F(2, 3) + F(1, n + 1)
    hit_h = F(1, 1000) + F(1, n + 3)
    escape_h = F(1, 100) - F(1, n + 3)
    slope = b_euler_phase_jet.critical_slope(e)
    bits = n.bit_length() ** 2
    eta = SECOND_INERTIA / INERTIA

    cosine = (1 - t**2) / (1 + t**2)
    sine = 2 * t / (1 + t**2)
    x = e * cosine
    p = e * sine
    assert x**2 + p**2 == e**2
    assert p / (e + x) == t

    for h, fate in ((hit_h, "hit"), (escape_h, "escape")):
        a = eta * h**2 * (1 + slope**2)
        y = p * (1 - a) / (1 + a)
        w = 2 * p * h / (1 + a)

        assert x**2 + y**2 + eta * w**2 * (1 + slope**2) == e**2

        recovered_a = (p - y) / (p + y)
        recovered_h = w * (1 + recovered_a) / (2 * p)
        recovered_t = p / (e + x)
        assert recovered_a == a
        assert recovered_h == h
        assert recovered_t == t

        assert b_euler_refine.refine(e, t, h, slope, bits) == fate

        u = 2 * p * h * slope / (1 + a)
        assert b_euler_coordinates.launch(x, y, u, w) == b_euler_phase.launch(e, t, h, slope)
        assert b_euler_coordinates.classify(x, y, u, w) == fate


def test_zero_shape_launch_is_stay():
    assert b_euler_coordinates.classify(0, 0, 0, 0) == "stay"


@pytest.mark.parametrize("index", range(4))
def test_direct_coordinates_reject_float_inputs(index):
    values = [F(0), F(0), F(0), F(0)]
    values[index] = 0.0
    with pytest.raises(TypeError):
        b_euler_coordinates.launch(*values)
    with pytest.raises(TypeError):
        b_euler_coordinates.classify(*values)


def test_direct_coordinates_require_positive_common_radius():
    with pytest.raises(ValueError):
        b_euler_coordinates.launch(-1, 0, 0, 0)
