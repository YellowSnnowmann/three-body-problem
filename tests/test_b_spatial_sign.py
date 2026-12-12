"""Tests of note 60. The asymptotic argument and the hand joins are separate.

The irrational-radius example came from the simultaneous-zero search.
I read the contraction and primitive in b_trip_clock. The eight-point
quadrature checks degree up to five by summing Fourier harmonics.
"""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1] / "three_bodies"
sys.path.insert(0, str(HERE))

from b_planar_threshold import threshold  # noqa: E402
from b_spatial_sign import LeadingTerm, _Quad, _terms, first_trip  # noqa: E402
from b_trip_clock import Iv, _frame, _launch_boundary, _mean, dot  # noqa: E402

M = F(10200, 7)
Q = (F(11), F(10), F(17))
U = (F(3), F(-10), F(1))
D = (F(1), F(0), F(0))


@pytest.mark.parametrize("a,b,d,sign", [(2, -1, 4, 0), (-2, 1, 5, 1), (-2, 1, 3, -1), (0, 0, 2, 0)])
def test_quadratic_sign(a, b, d, sign):
    value = _Quad(F(a), F(b), F(d))
    assert value.sign() == sign
    assert (-value).sign() == -sign


@pytest.mark.parametrize(
    ("q", "u", "ray"),
    [
        ((1, 0), (0, F(5, 2)), (1, 0)),
        ((1, 0), (0, 2), (0, 1)),
        ((1, 1), (0, 2), (1, 0)),
        ((1, 1), (0, 2), (0, 1)),
    ],
)
def test_against_the_planar_test(q, u, ray):
    masses = (1, 3, 2)
    planar = threshold(masses, q, u, ray)
    result = first_trip(masses, (*q, 0), (*u, 0), (*ray, 0), (*ray, 0))
    assert result.order == 3 and result.sign == -planar.sign
    assert result.fate == ("return" if planar.sign > 0 else "escape")


def test_quadrupole_vanishes_on_actual_spatial_data():
    for fraction, sign in [(F(1, 4), 1), (F(3, 4), -1)]:
        masses = (fraction * M, (1 - fraction) * M, 1)
        assert first_trip(masses, Q, U, D, D) == LeadingTerm(4, sign)
    equal = (M / 2, M / 2, 1)
    assert first_trip(equal, Q, U, D, D) == LeadingTerm(F(9, 2), 1)
    assert first_trip(equal, Q, tuple(-x for x in U), D, D) == LeadingTerm(F(9, 2), -1)


def _enclosed(value, box):
    assert (value - box.lo).sign() >= 0 and (value - box.hi).sign() <= 0
    assert box.hi - box.lo < F(1, 10**15)


@pytest.mark.parametrize("direction", [D, (F(60, 61), F(11, 61), F(0))])
def test_coefficients_against_pericentre_axes(direction):
    skew, nu = F(-1, 2), F(3, 16)
    terms = dict(_terms(Q, U, D, direction, M, skew, nu))
    frame = _frame(list(map(Iv, Q)), list(map(Iv, U)), M)
    ray = list(map(Iv, D))
    assert terms[3].sign() == 0
    _enclosed(terms[3], _mean(frame, ray, Iv(1), 0))
    _enclosed(terms[4], _mean(frame, ray, Iv(1), skew))
    boundary = _launch_boundary(frame, ray, list(map(Iv, direction)), Iv(1), M)
    _enclosed(terms[F(9, 2)], boundary)


def test_quartic_by_integrating_the_ellipse():
    # Check this coefficient separately. No physical launch with three
    # preceding cancellations is inferred from this calculation.
    terms = dict(_terms(Q, U, D, D, M, F(0), F(1, 4)))
    assert terms[3].sign() == terms[4].sign() == 0
    assert terms[5].sign() == -1
    x, z, centre, e = _frame(list(map(Iv, Q)), list(map(Iv, U)), M)[:4]
    half = Iv(F(1, 2)).root()
    # Eight equally spaced angles integrate every harmonic below order eight.
    total = Iv(0)
    for cs, sn in [(Iv(1), Iv(0)), (half, half)]:
        for _ in range(4):
            q = [a * cs + b * sn - c for a, b, c in zip(x, z, centre, strict=True)]
            axial2, r2 = q[0].square(), dot(q, q)
            fourth = (35 * axial2.square() - 30 * axial2 * r2 + 3 * r2.square()) / 8
            total += (1 - e * cs) * fourth
            cs, sn = -sn, cs
    _enclosed(terms[5], (1 - 3 * F(1, 4)) * total / 8)


def test_reject_unproved_inputs():
    masses = (1, 3, 2)
    q, u = (1, 0, 0), (0, 2, 0)
    with pytest.raises(TypeError):
        first_trip(masses, q, u, D, (1.0, 0, 0))
    with pytest.raises(ValueError, match="unit"):
        first_trip(masses, q, u, D, (2, 0, 0))
    with pytest.raises(ValueError, match="outward"):
        first_trip(masses, q, u, D, (-1, 0, 0))
    with pytest.raises(ValueError, match="transverse"):
        first_trip(masses, q, u, D, (F(4, 5), F(3, 5), 0))
    with pytest.raises(ValueError, match="elliptic"):
        first_trip(masses, q, (0, 3, 0), D, D)
    with pytest.raises(ValueError, match="spin"):
        first_trip(masses, q, u, D, D, floor=F(1, 2))
    with pytest.raises(ValueError, match="spin"):
        first_trip(masses, q, q, D, D)
