"""`two_come_back` against a float run of Newton's equations. CI does not run it; run it by hand:

    uv run pytest three_bodies/test_two_come_back.py

The float run is in the time of the bodies and in r and h, so it shares neither the clock nor the
coordinates of the program. It is a guess, and only a check from outside.
"""

import sys
from fractions import Fraction
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))

import two_come_back as back

SPIN = 2.2


def _rates(state: list[float]) -> list[float]:
    r, out, h, up = state
    d = (r * r / 4 + h * h) ** 0.5
    return [out, SPIN**2 / r**3 - 2 / r**2 - r / (10 * d**3), up, -2.1 * h / d**3]


def _nearest_r(h: float, up: float) -> float:
    """The smaller r with this energy and r' = 0, by halving."""

    def left(r: float) -> float:
        d = (r * r / 4 + h * h) ** 0.5
        return SPIN**2 / (4 * r * r) + up**2 / 21 - 1 / r - 1 / (5 * d) + 187 / 1050

    low, high = 0.8, 1.3
    for _ in range(60):
        middle = (low + high) / 2
        low, high = (middle, high) if left(middle) > 0 else (low, middle)
    return low


def _next_nearest(h: float, up: float, step: float = 0.002) -> tuple[float, float]:
    """The time until r is least again, and the largest |h| on the way, by Runge and Kutta."""
    state, time, highest, was = [_nearest_r(h, up), 0.0, h, up], 0.0, abs(h), 0.0
    while True:
        k1 = _rates(state)
        k2 = _rates([x + step / 2 * k for x, k in zip(state, k1, strict=True)])
        k3 = _rates([x + step / 2 * k for x, k in zip(state, k2, strict=True)])
        k4 = _rates([x + step * k for x, k in zip(state, k3, strict=True)])
        state = [
            x + step / 6 * (a + 2 * b + 2 * c + d)
            for x, a, b, c, d in zip(state, k1, k2, k3, k4, strict=True)
        ]
        time += step
        highest = max(highest, abs(state[2]))
        if time > 1 and was < 0 <= state[1]:
            return time - step * state[1] / (state[1] - was), highest
        was = state[1]


@pytest.mark.parametrize(
    ("h", "up"),
    [(Fraction(0), Fraction(1, 2)), (Fraction(1, 5), Fraction(13, 20)), (Fraction(-1, 10), 0)],
)
def test_the_return_of_a_point_is_within_what_its_box_shows(h: Fraction, up: Fraction) -> None:
    centre = (2 * back.SCALE * h / back.L**2, back.L * up / (2 * back.SCALE))
    seen = back.follow(centre, Fraction(1, 500))
    time, highest = _next_nearest(float(h), float(up))
    assert float(seen.soonest) - 1e-4 <= time <= float(seen.latest) + 1e-4
    assert highest <= float(seen.highest) + 1e-4
    assert float(seen.highest) - highest < 0.1


def test_the_squares_cover_the_region() -> None:
    assert back.covered()
