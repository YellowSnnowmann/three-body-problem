"""Exact elliptic Euler-level starts from notes 65 and 67, section 1."""

import sys
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1] / "three_bodies"
sys.path.insert(0, str(HERE))

import b_euler_exit  # noqa: E402
import b_euler_phase as phase  # noqa: E402

INERTIA = F(32549, 168100)


def _sqrt_fraction(value):
    numerator = isqrt(value.numerator)
    denominator = isqrt(value.denominator)
    assert numerator**2 == value.numerator
    assert denominator**2 == value.denominator
    return F(numerator, denominator)


def _invariants(rows):
    masses = [row[0] for row in rows]
    centre = [
        sum((m * row[1][axis] for m, row in zip(masses, rows, strict=True)), F(0))
        for axis in range(2)
    ]
    momentum = [
        sum((m * row[2][axis] for m, row in zip(masses, rows, strict=True)), F(0))
        for axis in range(2)
    ]
    kinetic = sum(
        (m * sum(v * v for v in velocity) / 2 for m, _, velocity in rows),
        F(0),
    )
    potential = F(0)
    angular = F(0)
    for i, (mi, xi, vi) in enumerate(rows):
        angular += mi * (xi[0] * vi[1] - xi[1] * vi[0])
        for mj, xj, _ in rows[i + 1 :]:
            separation = tuple(a - b for a, b in zip(xi, xj, strict=True))
            radius = _sqrt_fraction(sum(component**2 for component in separation))
            potential += mi * mj / radius
    return centre, momentum, kinetic - potential, angular


@pytest.mark.parametrize(
    ("t", "h", "s"),
    [
        (F(1, 2), F(1, 10**40), -1),
        (F(1, 2), F(1, 10**40), 1),
        (F(1, 2), F(1, 10**100), -1),
        (F(1, 2), F(1, 10**100), 1),
        (F(1), F(1, 10**40), -1),
        (F(1), F(1, 10**40), 1),
        (F(1), F(1, 10**100), -1),
        (F(1), F(1, 10**100), 1),
    ],
)
def test_elliptic_launch_has_exact_common_invariants_and_clearance(t, h, s):
    e = F(1, 10**60)
    rows = phase.launch(e, t, h, s)

    assert tuple(row[0] for row in rows) == b_euler_exit.MASSES
    assert all(
        isinstance(value, F)
        for mass, position, velocity in rows
        for value in (mass, *position, *velocity)
    )
    centre, momentum, energy, angular = _invariants(rows)
    assert centre == [0, 0]
    assert momentum == [0, 0]
    assert energy == 484 * INERTIA * (e**2 - 1) / 2
    assert angular == INERTIA / 22
    gaps = [
        _sqrt_fraction(sum((a - b) ** 2 for a, b in zip(rows[i][1], rows[j][1], strict=True)))
        for i in range(3)
        for j in range(i + 1, 3)
    ]
    assert min(gaps) > F(1, 1000)


def test_launch_rejects_floats_and_out_of_domain_parameters():
    good = (F(1, 10), F(1, 2), F(1, 10), 0)
    for index in range(4):
        args = list(good)
        args[index] = 0.1
        with pytest.raises(TypeError):
            phase.launch(*args)
    for args in (
        (F(0), F(1, 2), F(1, 10), 0),
        (F(1), F(1, 2), F(1, 10), 0),
        (F(1, 10), F(0), F(1, 10), 0),
        (F(1, 10), F(1, 2), F(0), 0),
    ):
        with pytest.raises(ValueError):
            phase.launch(*args)


@pytest.mark.parametrize("t", (F(1, 2), F(1)))
@pytest.mark.parametrize("h", (F(1, 10**1000), F(1, 100)))
@pytest.mark.parametrize(("s", "expected"), ((-1, "hit"), (1, "escape")))
def test_quick_exit_on_both_sides_of_the_critical_phase(t, h, s, expected):
    assert phase.quick_exit(F(1, 10**60), t, h, s) == expected


def _critical_phase_rational():
    D = F(60224, 27675)

    def characteristic(lam):
        return lam**4 + (2 - D) * lam**2 + (1 + 2 * D) * (1 - D)

    low, high = F(3, 2), F(7, 4)
    assert characteristic(low) < 0 < characteristic(high)
    while high - low > F(1, 10**80):
        middle = (low + high) / 2
        if characteristic(middle) < 0:
            low = middle
        else:
            high = middle

    def f(lam):
        return -2 * lam / (lam**2 + D - 1)

    # f is increasing on this interval, so this midpoint is within 10^-80
    # of f0 and therefore well inside the 10^16 e = 10^-44 critical window.
    return (f(low) + f(high)) / 2


def test_quick_exit_leaves_the_critical_window_unclassified():
    critical = _critical_phase_rational()
    assert F(-2) <= critical <= F(2)
    assert phase.quick_exit(F(1, 10**60), F(1, 2), F(1, 10**1000), critical) is None


def test_quick_exit_rejects_parameters_outside_its_exact_domain():
    good = [F(1, 10**60), F(1, 2), F(1, 100), F(1)]
    for index, invalid in (
        (0, F(0)),
        (0, F(1, 10**39)),
        (1, F(1, 3)),
        (1, F(2)),
        (2, F(0)),
        (2, F(1, 100) + F(1, 10**10)),
        (3, F(3)),
        (3, F(-3)),
    ):
        args = [*good]
        args[index] = invalid
        with pytest.raises(ValueError):
            phase.quick_exit(*args)

    for index in range(4):
        args = [*good]
        args[index] = 0.1
        with pytest.raises(TypeError):
            phase.quick_exit(*args)
