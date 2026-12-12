"""Tests of `kam_b2_krawczyk`: what it proves, and that it refuses what is false.

CI does not run them; run them by hand (about half a minute, most of it the one disc):

    uv run pytest three_bodies/test_kam_b2_krawczyk.py
"""

import sys
from dataclasses import replace
from fractions import Fraction
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))

import kam_b2_krawczyk as kr
import kam_b2_taylor as tm


@pytest.fixture(scope="module")
def p() -> kr.Return:
    """The return map near the middle, from one disc."""
    return kr.middle_return()


def box(cx: str, cy: str, r: str) -> kr.Box:
    """A box round (cx, cy) with half-width r."""
    c, d, h = Fraction(cx), Fraction(cy), Fraction(r)
    return kr.Iv(c - h, c + h), kr.Iv(d - h, d + h)


def test_the_middle_is_the_one_elliptic_fixed_point_of_its_box(p: kr.Return) -> None:
    """The middle is the one elliptic fixed point of its box, with no low resonance."""
    orbit = kr.prove_orbit(p, box("0", "0", "1/100"), 1)
    assert orbit.kappa < Fraction(1, 10)
    assert orbit.inside[0].contains(0) and orbit.inside[1].contains(0)
    assert Fraction(52, 100) < orbit.trace.lo < orbit.trace.hi < Fraction(53, 100)
    assert Fraction(999, 1000) < orbit.det.lo < orbit.det.hi < Fraction(1001, 1000)
    assert orbit.cos_gap > Fraction(1, 10)


def test_refuses_a_box_with_no_fixed_point(p: kr.Return) -> None:
    """Refuses boxes that miss the fixed point, and one that holds it on its edge."""
    for wrong in (
        box("1/40", "0", "1/400"),
        box("0", "-1/30", "1/400"),
        box("1/100", "0", "1/100"),
    ):
        with pytest.raises(kr.Refused, match="map the box into itself"):
            kr.prove_orbit(p, wrong, 1)


def test_refuses_a_box_that_is_too_wide(p: kr.Return) -> None:
    """Refuses a box that reaches the edge of the disc, or goes past it."""
    with pytest.raises(kr.Refused, match="edge of the disc"):
        kr.prove_orbit(p, box("0", "0", "1/20"), 1)
    with pytest.raises(kr.Refused, match="not inside the disc"):
        kr.prove_orbit(p, box("0", "0", "1/10"), 1)


@pytest.mark.parametrize("q", [2, 3, 4])
def test_refuses_a_wrong_period(p: kr.Return, q: int) -> None:
    """P^q has just one zero in the box, but it comes back after one return, so q is wrong."""
    r = Fraction(1, 100)
    found, _ = kr.krawczyk(p, (kr.Iv(-r, r), kr.Iv(-r, r)), q)  # the zero is there, and unique
    assert found[0].contains(0)
    with pytest.raises(kr.Refused, match="its period is not"):
        kr.prove_orbit(p, (kr.Iv(-r, r), kr.Iv(-r, r)), q)


def test_refuses_a_zero_period(p: kr.Return) -> None:
    """Refuses period 0."""
    with pytest.raises(kr.Refused, match="at least 1"):
        kr.krawczyk(p, box("0", "0", "1/100"), 0)


def test_refuses_a_model_that_has_moved_the_fixed_point(p: kr.Return) -> None:
    """A model whose constant is off by 1/1000 puts its fixed point near 0.0008, not in 1/10^4."""
    c = list(p.x.c)
    c[0] += tm.ONE // 1000
    moved = replace(p, x=tm.Model(p.x.s, tuple(c), p.x.e))
    with pytest.raises(kr.Refused, match="map the box into itself"):
        kr.prove_orbit(moved, box("0", "0", "1/10000"), 1)


def test_refuses_a_model_with_a_rest_that_is_too_wide(p: kr.Return) -> None:
    """A rest of 1/50 hides the fixed point: the test refuses and does not guess."""
    wide = replace(p, x=tm.Model(p.x.s, p.x.c, tm.ONE // 50))
    with pytest.raises(kr.Refused):
        kr.prove_orbit(wide, box("0", "0", "1/100"), 1)


def test_refuses_an_orbit_whose_turn_is_a_low_resonance(p: kr.Return) -> None:
    """Take the linear part to a turn of 1/4 (trace 0): the test sees a resonance."""
    s = p.x.s
    c_x, c_y = [0] * s.size, [0] * s.size
    c_x[s.place[(0, 1, 0)]] = -(tm.ONE // 2)  # x' = -Y / 2 ... a rotation by 1/4 with area 1/4
    c_y[s.place[(1, 0, 0)]] = tm.ONE * 2  # Y' = 2 x
    quarter = kr.Return(p.centre, p.radius, tm.Model(s, tuple(c_x), 0), tm.Model(s, tuple(c_y), 0))
    with pytest.raises(kr.Refused, match="denominator 1 to 4"):
        kr.prove_orbit(quarter, box("0", "0", "1/100"), 1)


def test_refuses_eigenvalues_that_may_be_real(p: kr.Return) -> None:
    """A stretch by 3 in x and 1/3 in Y has real eigenvalues: not elliptic."""
    s = p.x.s
    c_x, c_y = [0] * s.size, [0] * s.size
    c_x[s.place[(1, 0, 0)]] = tm.ONE * 3
    c_y[s.place[(0, 1, 0)]] = tm.ONE // 3
    stretch = kr.Return(p.centre, p.radius, tm.Model(s, tuple(c_x), 0), tm.Model(s, tuple(c_y), 0))
    with pytest.raises(kr.Refused, match="may be real"):
        kr.prove_orbit(stretch, box("0", "0", "1/100"), 1)
