"""Direct exact bounds for the tilt floor factor in note 171."""

import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_clock_interval import Interval
from b_tilt_shift import floor_factor


def _enclosure(terms, bits):
    return sum(coefficient * Interval(radicand, bits).root() for coefficient, radicand in terms)


def _analytic_lower_bound(delta, spin_product, variance, bits=1024):
    error = _enclosure(delta, bits)
    spin = _enclosure(spin_product, bits)
    width = Interval(1, bits) - spin + variance
    value = Interval(1, bits) / (Interval(1, bits) - error) - 16 * width.root()
    return max(F(1), value.lo)


def _check_bound(delta, spin_product, variance):
    result = floor_factor(delta, spin_product, variance)
    assert F(1) <= result <= _analytic_lower_bound(delta, spin_product, variance)
    return result


def test_floor_factor_obeys_analytic_bound_and_tiny_defect_gain():
    delta = [(F(1, 10**43), F(1))]
    spin_product = [(F(1), F(1))]
    variance = F(1, 10**144)
    result = _check_bound(delta, spin_product, variance)

    assert variance <= F(1, 10**52) * F(1, 10**43) ** 2
    assert result >= 1 + F(1, 2 * 10**43)


def test_floor_factor_handles_irrational_high_precision_cancellation():
    delta = [(F(1), F(2)), (F(-1), F(2)), (F(1, 10**90), F(1))]
    spin_product = [(F(1), F(1))]
    variance = F(1, 10**240)
    result = _check_bound(delta, spin_product, variance)

    assert result >= 1 + F(1, 2 * 10**90)
    assert variance <= F(1, 10**52) * F(1, 10**90) ** 2


def test_floor_factor_uses_one_when_the_analytic_bound_is_below_one():
    delta = [(F(1, 10**44), F(1))]
    spin_product = [(F(1), F(1))]
    variance = F(1, 10**40)

    assert _check_bound(delta, spin_product, variance) == 1
