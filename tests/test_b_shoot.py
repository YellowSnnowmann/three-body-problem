"""Tests of rational transition bracketing and the analytic example bounds."""

import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent / "three_bodies"
sys.path.insert(0, str(HERE))

import b_shoot  # noqa: E402


def test_analytic_bracket_has_strict_signed_work_endpoints() -> None:
    for S in (Fraction(100), Fraction(1000)):
        low, high = b_shoot.analytic_bracket(S)
        b = Fraction(400, 3) / S**2
        assert Fraction(0) < low < high
        assert S * low**2 / 12 - 1 < -Fraction(17, 6) * b
        assert S * high**2 / 12 - 1 > Fraction(17, 6) * b


def test_trisection_does_not_stall_when_a_sample_is_the_threshold() -> None:
    threshold = Fraction(1, 3)
    visited = []

    def sample(speed, budget):
        visited.append((speed, budget))
        if speed == threshold:
            return None
        return "return" if speed < threshold else "escape"

    low, high = b_shoot.bracket_threshold(Fraction(0), Fraction(1), sample, max_budget=2**12)
    assert low < threshold < high
    assert high - low < Fraction(1, 20)
    assert (threshold, 1) in visited
    assert all(
        budget in {1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096} for _, budget in visited
    )


def test_budget_cap_returns_the_current_certified_interval() -> None:
    calls = []

    def undecided(speed, budget):
        calls.append((speed, budget))
        return None

    interval = b_shoot.bracket_threshold(Fraction(1, 4), Fraction(3, 4), undecided, max_budget=8)
    assert interval == (Fraction(1, 4), Fraction(3, 4))
    assert [budget for _, budget in calls] == [1, 1, 2, 2, 4, 4, 8, 8]


def test_two_escape_samples_keep_the_tighter_left_upper_bound() -> None:
    interval = b_shoot.bracket_threshold(
        Fraction(0), Fraction(1), lambda _speed, _budget: "escape", max_budget=1
    )
    assert interval == (Fraction(0), Fraction(1, 3))
