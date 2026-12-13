"""Delayed floor violation checks for note 162.

The reconstruction from pair differences, analytic graph, and delayed
classifier are hand joins in note 162. Intervals only control the rational
rounding used to make test rows. No outside source is used.
"""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_high_binding
import b_triangle_graph
import b_triangle_refine
from b_clock_interval import Interval
from b_triangle_coordinates import basis
from b_triangle_polynomial import evaluate

BITS = 1000
MASSES = (F(1), F(2), F(3))
GRAVITY = F(1, 6)
FLOOR = F(1)


def _add(left, right):
    return left[0] + right[0], left[1] + right[1]


def _multiply(left, right):
    return (
        left[0] * right[0] - left[1] * right[1],
        left[0] * right[1] + left[1] * right[0],
    )


def _scale(scalar, vector):
    return scalar * vector[0], scalar * vector[1]


def _rational_midpoint(value):
    return (value.lo + value.hi) / 2


def _near_graph_rows(order, radial=F(1, 10)):
    a = F(1, 10**41)
    shape = (Interval(a / 20, BITS), Interval(0, BITS))
    perturbation = (Interval(a**order, BITS), Interval(0, BITS))
    z = (Interval(1 + a, BITS), Interval(0, BITS))
    root_radius = Interval(1 + a, BITS).root()
    y = Interval(radial * a, BITS)
    zdot = (y / root_radius, 1 / root_radius)
    _, xi, eta = basis(MASSES, 1, BITS)
    graph = b_triangle_graph._graph(MASSES, 1, BITS, order + 1)
    point = (Interval(0, BITS), y, *shape)
    p = (
        evaluate(graph[0], point) + perturbation[0],
        evaluate(graph[1], point) + perturbation[1],
    )

    pair_positions = []
    pair_velocities = []
    for axis, shape_axis in zip(xi, eta, strict=True):
        base = _add(axis, _multiply(shape_axis, shape))
        pair_positions.append(_scale(z[0], base))
        velocity = _add(
            _multiply(zdot, base),
            _scale(1 / root_radius, _multiply(shape_axis, p)),
        )
        pair_velocities.append(velocity)

    def rounded(vector):
        return tuple(_rational_midpoint(component) for component in vector)

    # Pair order is 01, 02, 12; body zero fixes translation.
    rows = (
        (MASSES[0], (F(0), F(0)), (F(0), F(0))),
        (MASSES[1], rounded(pair_positions[0]), rounded(pair_velocities[0])),
        (MASSES[2], rounded(pair_positions[1]), rounded(pair_velocities[1])),
    )
    return a, rows


@pytest.mark.parametrize("radial,earlier", [(0, "hit"), (F(1, 10), None)])
def test_delayed_graph_residual_for_orders_two_and_three(radial, earlier):
    for order in (2, 3):
        a, rows = _near_graph_rows(order, radial)
        assert b_triangle_refine.refine_rows(rows, 0, GRAVITY, FLOOR) is None
        assert b_high_binding.classify(rows, GRAVITY, FLOOR) == earlier
        assert b_triangle_refine.refine_rows(rows, 7, GRAVITY, FLOOR) is None

        residual = b_triangle_graph.residual(rows, order + 1, GRAVITY, FLOOR)
        scale = a**order
        lower, upper = residual[0]
        assert F(99, 100) * scale <= lower <= upper <= F(101, 100) * scale
        second_lower, second_upper = residual[1]
        assert max(abs(second_lower), abs(second_upper)) < scale / 100

        assert b_triangle_graph.classify(rows, order - 1, GRAVITY, FLOOR) is None
        assert b_triangle_graph.classify(rows, order, GRAVITY, FLOOR) == "hit"
