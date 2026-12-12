"""Tests of the integrator of `j_trip_map`. CI does not run them; run them by hand:

    uv run pytest tests/test_j_trip_map.py

They take a few seconds.
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "three_bodies"))

import j_trip_map as jt


def _kepler(h, steps):
    m = [1.0, 1e-9, 1e-9]
    x = [[0.0, 0.0, 0.0], [1.0, 0.0, 0.0], [50.0, 0.0, 0.0]]
    v = [[0.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 0.14]]
    for _ in range(steps):
        jt.step(m, x, v, h)
    return x[1]


def test_step_is_of_order_eight_on_a_circular_orbit():
    """Halving the step cuts the error by about 2^8: the weights of Yoshida are right."""
    t = 2.0
    exact = [math.cos(t), math.sin(t), 0.0]
    err = [math.dist(_kepler(t / n, n), exact) for n in (4, 8)]
    assert 2**7 < err[0] / err[1] < 2**9


def test_the_pair_the_far_body_and_the_tide_add_up_to_the_energy():
    """E_pair + E_far + Phi is E, with Phi small for a far third."""
    m, x, v = jt.hierarchical((0.5, 0.3, 0.2), 1.0, 0.3, 8.0, 0.3, 0.7)
    _, e, e_pair, e_far, phi = jt.parts(m, x, v, (0, 1))
    assert abs(e - (e_pair + e_far + phi)) < 1e-15
    assert e < 0
    assert abs(phi) < 1e-2


def test_a_run_keeps_the_energy_and_finds_turns():
    """Three turns are found, the energy holds, and the tide is under its bound at each."""
    rows, drift, _, _ = jt.run_case("h6", 3, 64)
    assert len(rows) == 3 and drift < 1e-7
    assert all(abs(r["phi"]) <= r["tide_bound"] for r in rows)
