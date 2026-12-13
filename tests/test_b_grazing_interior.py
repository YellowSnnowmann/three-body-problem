"""A strict hit before a safe maximum. The orbit estimates are hand joins in note 87."""

import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_grazing import classify


def test_grazing_between_crossing_and_turn():
    n = 10**12
    t = -F(1, 6 * n)
    x, y = (1 - t**2) / (1 + t**2), 2 * t / (1 + t**2)
    assert x**2 + y**2 == 1
    radius = n**2
    floor = F(2, 5) - F(1, 10 * n**4)
    rows = (
        (F(1, 8), (F(4, 5), 0), (0, F(1, 8))),
        (F(1, 8), (-F(4, 5), 0), (0, -F(1, 8))),
        (F(3, 4), (radius * x, radius * y), (x / n - y / radius, y / n + x / radius)),
    )
    assert classify(rows, floor) == "hit"

    def scaled_margin(z):
        i0 = z - z**2 / 2 + z**3 / 6
        i1 = z**2 / 2 - z**3 / 3 + z**4 / 8
        start = n**4 * (F(4, 25) - floor * (2 - floor) / 4)
        return start + F(81, 50) * (n * x * y * i0 + (x**2 - y**2) * i1)

    error = F(10**8, n)
    assert scaled_margin(F(0)) > error
    assert scaled_margin(F(1, 3)) < -error
    assert scaled_margin(F(1)) > error
    assert scaled_margin(F(2)) > error
