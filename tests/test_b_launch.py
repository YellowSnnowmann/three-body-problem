"""Exact invariants and parameter brackets for b_launch."""

import sys
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent / "three_bodies"
sys.path.insert(0, str(HERE))

import b_launch  # noqa: E402


def test_rational_arc_keeps_energy_momentum_and_angular_momentum() -> None:
    epsilon, lam, m = F(1, 10**6), F(1, 10**6), 10**4
    launches = [b_launch.launch(epsilon, lam, m, F(t, 10)) for t in range(5)]

    assert all(item.safe for item in launches)
    assert all(item.energy == launches[0].energy for item in launches)
    assert all(item.momentum == (0, 0) for item in launches)
    assert all(item.angular_momentum == launches[0].angular_momentum for item in launches)
    outer_mass = (1 + epsilon) * lam * epsilon / (1 + epsilon + lam * epsilon)
    assert launches[0].angular_momentum == F(epsilon, 1 + epsilon) + outer_mass * F(8, 5)


def test_b_start_and_rational_parameter_brackets() -> None:
    epsilon, lam, m = F(1, 10**6), F(1, 10**6), 10**4
    start = b_launch.launch(epsilon, lam, m)
    assert start.b == (1 + lam) / start.S

    beta = 2 * start.b
    band = b_launch.bracket_b_band(epsilon, lam, m, beta, bits=48)
    beta_lo, beta_hi = band.beta_bracket
    twice_lo, twice_hi = band.twice_beta_bracket
    assert beta_lo < beta_hi < twice_lo < twice_hi
    assert b_launch.launch(epsilon, lam, m, beta_lo).b <= beta
    assert b_launch.launch(epsilon, lam, m, beta_hi).b >= beta
    assert b_launch.launch(epsilon, lam, m, twice_lo).b <= 2 * beta
    assert b_launch.launch(epsilon, lam, m, twice_hi).b >= 2 * beta
    assert all(b_launch.launch(epsilon, lam, m, t).safe for t in band.interval)


def test_launch_rejects_nonoutward_and_unreached_bands() -> None:
    epsilon, lam, m = F(1, 10**6), F(1, 10**6), 10**4
    ratio = lam * (1 + epsilon) ** 2 / (1 + epsilon + lam * epsilon)
    try:
        b_launch.launch(epsilon, lam, m, 1 / ratio)
    except ValueError:
        pass
    else:
        raise AssertionError("the nonoutward branch must be excluded")

    start = b_launch.launch(epsilon, lam, m)
    try:
        b_launch.bracket_b_band(epsilon, lam, m, start.b)
    except ValueError:
        pass
    else:
        raise AssertionError("the target band must start above b(0)")


def test_band_close_to_zero_outward_speed():
    args = F(1, 10), F(110, 111), 2
    assert b_launch.launch(*args, F(1, 2)).b < 2
    bracket = b_launch.bracket_b_band(*args, 1)
    assert b_launch.launch(*args, bracket.twice_beta_bracket[1]).b >= 2
