"""Tests of notes 60 and 61. The dynamical estimates and joins are by hand.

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

import b_spatial_sign as spatial  # noqa: E402
from b_excursion_map import outward_trip  # noqa: E402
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


@pytest.mark.parametrize(
    ("q", "ray", "cutoff", "kind"),
    [
        ((1, 1, 0), D, 2150, "escape"),
        ((1, 1, 0), (0, 1, 0), 1067, "return"),
        ((1, 0, 0), (0, 0, 1), 1205, "escape"),
    ],
)
def test_threshold_against_exterior_comparison(q, ray, cutoff, kind):
    args = (1, 3, 2), q, (0, 2, 0), ray, ray
    number = spatial.threshold(*args)
    assert number == cutoff
    assert first_trip(*args).fate == kind
    s = 12 * number**2
    rows = [
        (1, tuple(-F(3 * x, 4) for x in q), (0, -F(3, 2), 0)),
        (3, tuple(F(x, 4) for x in q), (0, F(1, 2), 0)),
        (2, tuple(s * x for x in ray), tuple(F(x, number) for x in ray)),
    ]
    assert outward_trip(rows, (0, 1))["kind"] == kind


@pytest.mark.parametrize(
    ("share", "direction", "cutoff", "kind"),
    [
        (F(1, 4), D, 4897, "escape"),
        (F(3, 4), D, 4897, "return"),
        (F(1, 2), D, 799295, "escape"),
        (F(1, 2), (F(60, 61), F(11, 61), F(0)), 645258, "escape"),
    ],
)
def test_threshold_after_cancellation(share, direction, cutoff, kind):
    masses = share * M, (1 - share) * M, F(1)
    args = masses, Q, U, D, direction
    number = spatial.threshold(*args)
    assert number == cutoff
    assert first_trip(*args).fate == kind
    radius, axis = spatial._exterior(masses, Q, U, F(1, 1000))
    assert axis == F(16956480, 51313)
    terms = tuple(t for _, t in spatial._coefficients(*args))
    assert terms[0].sign() == 0
    assert not spatial._dominates(terms, axis, M + 1, M, number - 1)
    for n in (number, number + 1, 10**50):
        s = 2 * (M + 1) * n**2
        assert s >= radius
        assert spatial._dominates(terms, axis, M + 1, M, n)
        # Enclose the signed sum times S^5 separately from the margin comparison.
        cubic, boundary, quartic = [x.a + x.b * Iv(x.d).root() for x in terms[1:]]
        scaled = -(s * cubic + (s / n) * boundary + quartic)
        error = 10**9 * (M + 1) / M * axis**4 * (1 + axis) / Iv(s).root()
        assert scaled.lo > error.hi if kind == "escape" else scaled.hi < -error.hi


def test_synthetic_last_term_strict_comparison():
    # A scalar comparison, without assuming this cancellation occurs on a launch.
    zero = _Quad(F(2), F(-1), F(4))
    coeffs = (zero, zero, zero, zero + 1)
    assert not spatial._dominates(coeffs, F(1), F(2), F(1), 2 * 10**9)
    assert spatial._dominates(coeffs, F(1), F(2), F(1), 2 * 10**9 + 1)
    with pytest.raises(ValueError, match="unit"):
        spatial.threshold((1, 3, 2), Q, U, D, (2, 0, 0))
