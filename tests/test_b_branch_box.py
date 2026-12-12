"""Check the Euler branch boxes and a translating collinear solution.

I read b_euler_exit and b_departure. The unstable mode argument, the
ellipsoid implementation and the join to permanent departure are by hand.
"""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_branch_box as branch
from b_euler_exit import MASSES, branch_box


def test_escape_from_entire_positive_branch_box():
    floor = F(484, 1000)
    result = branch.propagate(MASSES, *branch_box(), 49, floor=floor)
    assert result.time == 49 and result.steps == 60
    assert result.minimum > F(498, 1000)
    assert result.energy_upper < -F(96, 1000)
    for box in (result.positions, result.velocities):
        assert all(0 < hi - lo < F(2, 10**14) for row in box for lo, hi in row)
    escape = result.departure
    assert escape.leaver == 2
    assert escape.speed > F(344, 1000)
    assert escape.pair_min > F(902, 1000)
    assert escape.far_min > F(97, 10)


def test_negative_branch_crosses_the_larger_floor():
    p, v = branch_box(-F(1, 10**24))
    result = branch.propagate(MASSES, p, v, 33)
    assert result.time == 33 and result.steps == 35
    assert result.minimum > F(35, 100)
    assert result.energy_upper < -F(96, 1000)
    assert branch._squared_upper(*result.positions[1:]) < F(36, 100) ** 2
    with pytest.raises(ArithmeticError, match="separation"):
        branch.propagate(MASSES, p, v, 33, floor=F(484, 1000))


def _line(x_error=0, v_error=0):
    # Each end mass feels acceleration one. The exact rigid bar rotates
    # once per 2π time with the central mass stationary in its plane.
    light = F(1, 10**6)
    masses = light, 1 - light / 4, light
    p = [[(x, x), (0, 0), (-x_error, x_error)] for x in (-1, 0, 1)]
    v = [[(0, 0), (x, x), (-v_error, v_error)] for x in (-1, 0, 1)]
    return masses, p, v


def test_whole_centre_of_mass_interval_at_nondyadic_time():
    a, b, t = F(7, 10**18), F(3, 10**18), F(7, 3)
    result = branch.propagate(*_line(a, b), t)
    assert result.time == t and result.minimum > F(99, 100)
    # Translating all three equally in z leaves this solution unchanged
    # in x,y. The box includes every such translation and boost.
    for positions, velocities in zip(result.positions, result.velocities, strict=True):
        assert positions[2][0] <= -a - t * b <= a + t * b <= positions[2][1]
        assert velocities[2][0] <= -b <= b <= velocities[2][1]
    assert result.energy_upper > -F(1, 10**6)


@pytest.mark.parametrize("vary_velocity", [False, True])
def test_anisotropic_box_contains_both_extreme_trajectories(vary_velocity):
    masses, p, v = _line()
    width = F(1, 10**15)
    row = (v if vary_velocity else p)[0]
    row[2] = (-width, width)
    result = branch.propagate(masses, p, v, F(1, 7), bits=112)
    for offset in (-width, width):
        row[2] = (offset, offset)
        point = branch.propagate(masses, p, v, F(1, 7), bits=192)
        assert result.energy_upper >= point.energy_upper
        for large, small in (
            (result.positions, point.positions),
            (result.velocities, point.velocities),
        ):
            for a, b in zip(large, small, strict=True):
                for (lo, hi), (x, y) in zip(a, b, strict=True):
                    assert lo <= x <= y <= hi


def test_preconditions():
    masses, p, v = _line()
    with pytest.raises(ArithmeticError, match="initial"):
        branch.propagate(masses, p, v, 1, floor=1)
    with pytest.raises(ValueError, match="positive"):
        branch.propagate(masses, p, v, 0)
    with pytest.raises(ValueError, match="bits"):
        branch.propagate(masses, p, v, 1, bits=63)
    p[0][0] = (1, -1)
    with pytest.raises(ValueError, match="ordered"):
        branch.propagate(masses, p, v, 1)
    p[0][0] = (-1.0, -1)
    with pytest.raises(TypeError, match="fractions"):
        branch.propagate(masses, p, v, 1)
