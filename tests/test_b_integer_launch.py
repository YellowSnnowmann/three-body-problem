"""Initial-state checks for notes 63 and 64. Phase and passage results are hand joins."""

import subprocess
import sys
from fractions import Fraction as F
from itertools import combinations
from math import isqrt
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1] / "three_bodies"
sys.path.insert(0, str(HERE))

from b_departure import _relative  # noqa: E402
from b_integer_launch import launch, scaled_rows  # noqa: E402


def test_integer_phase_identities():
    subprocess.run(
        [str(Path(sys.executable).parent / "chemlean"), "b_integer_phase.chem.py"],
        cwd=HERE,
        check=True,
    )


def _is_square(x):
    return isqrt(x.numerator) ** 2 == x.numerator and isqrt(x.denominator) ** 2 == x.denominator


@pytest.mark.parametrize(
    ("m", "ratio", "index"),
    [(2, F(1, 32), 1), (2, F(1, 2), 2), (5, F(1, 3), 37), (17, F(1, 101), 10**6)],
)
def test_exact_launch(m, ratio, index):
    state = launch(m, ratio, index)
    rate = 1 + F(1, 4**m)
    eps = rate**2 - 1
    assert state.epsilon == eps
    masses, pos, vel = zip(*state.rows, strict=True)
    assert masses == (1, eps, ratio * eps)
    assert state.kappa == 1 + eps and state.total == sum(masses)
    for vectors in (pos, vel):
        for axis in range(2):
            assert sum(mass * z[axis] for mass, z in zip(masses, vectors, strict=True)) == 0
    shares = (1 / state.kappa, eps / state.kappa)
    q, y = _relative(pos, 0, 1, 2, *shares)
    u, v = _relative(vel, 0, 1, 2, *shares)
    assert q == [1, 0] and u == [0, rate]
    assert y == [state.section, 0]
    assert v == [index / state.section, state.h / state.section]
    assert (v[0] ** 2 + v[1] ** 2) / 2 - state.total / state.section == 0
    spin = sum(mass * (x * vy - y * vx) for mass, (x, y), (vx, vy) in state.rows)
    assert spin == state.n + state.f * F(8, 5)
    assert all(y == 0 for _, y in pos)
    kinetic = sum(mass * (vx**2 + vy**2) / 2 for mass, _, (vx, vy) in state.rows)
    potential = sum(
        a * b / abs(x - y) for (a, (x, _), _), (b, (y, _), _) in combinations(state.rows, 2)
    )
    assert state.energy == kinetic - potential < 0
    if state.section > 1 / state.kappa:
        assert state.energy < -eps / 2
    else:
        assert state.h < 0  # The first test case starts between the two bodies.


def test_phase_coefficient_is_irrational_on_the_sample():
    for m in (2, 3, 8, 31, 100):
        state = launch(m, F(1, 20), 17)
        assert _is_square(state.kappa)
        assert not _is_square(state.epsilon)
        assert state.nu == state.epsilon / state.kappa**2
        leading_binding = state.total * state.nu * (2 * state.total) ** 3 / 4
        assert state.leading_square == state.kappa * state.total**2 / (8 * leading_binding**3)
        assert not _is_square(state.leading_square)


@pytest.mark.parametrize(("m", "ratio", "index"), [(5, F(1, 3), 37), (17, F(1, 101), 10**6)])
def test_scaled_rows(m, ratio, index):
    original = launch(m, ratio, index)
    rows = scaled_rows(m, ratio, index)
    for (a, (x, y), (vx, vy)), (b, position, velocity) in zip(rows, original.rows, strict=True):
        assert all(isinstance(z, F) for z in (a, x, y, vx, vy))
        assert a == b and (289 * x, 289 * y) == position
        assert (vx / 17, vy / 17) == velocity

    spin = sum(a * (x * vy - y * vx) for a, (x, y), (vx, vy) in rows)
    assert 17 * spin == original.n + original.f * F(8, 5)
    kinetic = sum(a * (vx**2 + vy**2) / 2 for a, _, (vx, vy) in rows)
    potential = F(0)
    for (a, (x, _), _), (b, (y, _), _) in combinations(rows, 2):
        assert abs(x - y) > F(1, 1000)
        potential += a * b / abs(x - y)
    assert kinetic - potential == 289 * original.energy < 0

    _, pos, vel = zip(*rows, strict=True)
    shares = (1 / original.kappa, original.epsilon / original.kappa)
    _, y = _relative(pos, 0, 1, 2, *shares)
    _, v = _relative(vel, 0, 1, 2, *shares)
    assert y == [original.section / 289, 0]
    assert (v[0] ** 2 + v[1] ** 2) / 2 == original.total / y[0]


def test_input_domain():
    with pytest.raises(TypeError, match="exact"):
        launch(4, 0.125, 10)
    for args in ((1, F(1, 2), 1), (3, F(1, 2), 0), (4, 0, 1), (3, F(5, 4), 1)):
        with pytest.raises(ValueError):
            launch(*args)
