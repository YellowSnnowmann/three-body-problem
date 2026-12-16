"""Exact pole and phase checks for note 144.

The complex pole interpretation is joined by reading to note 144. Its
connection to the finite-time fate bounds is joined by reading to note 138.
No outside source is used.
"""

import sys
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_euler_phase_jet
import b_euler_refine


def test_fixed_phase_fates_at_the_critical_slope():
    e = F(1, 10**60)
    slope = b_euler_phase_jet.critical_slope(e)
    bits = e.denominator.bit_length() ** 2

    expected = {
        (F(1, 2), F(1, 1000)): "escape",
        (F(1, 2), F(1, 100)): "escape",
        (F(2, 3), F(1, 1000)): "hit",
        (F(2, 3), F(1, 100)): "escape",
        (F(1), F(1, 1000)): "hit",
        (F(1), F(1, 100)): "hit",
    }
    for (t, h), fate in expected.items():
        assert b_euler_refine.refine(e, t, h, slope, bits) == fate


def test_exact_complex_pair_at_the_pole_parameter():
    # Represent a + ib by the rational pair (a, b). At t=1, z=i.
    t = F(1)
    numerator = (F(1), t)
    denominator = (F(1), -t)
    denominator_norm = denominator[0] ** 2 + denominator[1] ** 2
    z = (
        (numerator[0] * denominator[0] + numerator[1] * denominator[1]) / denominator_norm,
        (numerator[1] * denominator[0] - numerator[0] * denominator[1]) / denominator_norm,
    )
    inverse = (z[0], -z[1])
    square = (z[0] ** 2 - z[1] ** 2, 2 * z[0] * z[1])

    assert z == (F(0), F(1))
    assert z != (F(1), F(0)) and z != (F(-1), F(0))
    assert inverse != z
    assert (F(1) + square[0], square[1]) == (F(0), F(0))


def test_coalesced_pole_indicial_discriminants_and_frequency_are_irrational():
    # The indicial equation rho(rho-1)=2H has discriminant 1+8H.
    # This exact calculation is the hand join to the coalesced-pole argument
    # in note 145.
    d = F(60224, 27675)
    h1 = 1 + 2 * d
    h2 = 1 - d
    real_discriminant = 1 + 8 * h1
    imaginary_discriminant = 1 + 8 * h2

    assert h1 == F(148123, 27675)
    assert h2 == F(-32549, 27675)
    assert real_discriminant == F(1212659, 27675) > 0
    assert imaginary_discriminant == F(-232717, 27675) < 0
    numerator_root = isqrt(real_discriminant.numerator)
    denominator_root = isqrt(real_discriminant.denominator)
    assert numerator_root**2 != real_discriminant.numerator
    assert denominator_root**2 != real_discriminant.denominator

    # In w=omega^2, the quartic in b_euler_pole.totum.py becomes
    # w^2 + (D-2)w + (1+2D)(1-D)=0. A rational omega would
    # make its discriminant a rational square.
    omega_discriminant = 9 * d**2 - 8 * d
    assert omega_discriminant == F(2145419776, 85100625) > 0
    assert isqrt(omega_discriminant.numerator) ** 2 != omega_discriminant.numerator
    assert isqrt(omega_discriminant.denominator) ** 2 == omega_discriminant.denominator
