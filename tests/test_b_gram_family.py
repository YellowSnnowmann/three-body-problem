"""Rational and interval checks for notes 173 and 174.

The polynomial interpolation, field argument and all-time conclusion are
hand joins. No external sources are used.
"""

import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_clock_interval import Interval
from b_gram_family import _expansion, minor, resultant
from b_gram_field import base
from b_gram_graph import _powers
from b_gram_start import prepare
from tilt_launch import launch


def test_degree_nine_matrix_identity_on_the_simplex_grid():
    for i in range(10):
        for j in range(10 - i):
            a, b, c = map(F, (i + 1, j + 1, 10 - i - j))
            rho2 = 27 * (a * b + b * c + a * c) / (4 * (a + b + c) ** 2)
            assert _powers((a, b, c), rho2) is not None


def test_projection_determinants_and_resultant():
    m = (1, 2, 3)
    assert minor(m, (1, 0)).lo > 0
    assert minor(m, (1, 1)).hi < 0
    det = resultant(m)
    assert det is not None
    assert -6428 < det.lo * 10**39 < det.hi * 10**39 < -6427


def test_degree_two_coefficients_match_a_rational_launch():
    e, t = F(1, 10**43), F(1, 10**23)
    bits = 512
    masses, offsets = prepare(*launch(scale=e, tilt=t), bits=bits)
    jets = _expansion(masses, (F(1), F(0)), bits)
    for value, ref, measured in zip(jets, base(Interval(3, bits).root()), offsets, strict=True):
        reconstructed = sum(
            value.coeff(i, j) * e**i * t ** (2 * j) for i in range(3) for j in range(3 - i)
        )
        error = reconstructed - ref - measured
        assert max(abs(error.lo), abs(error.hi)) < F(1, 10**125)
