"""Check the finite expansions of note 70. Convergence and physical joins are by hand."""

import sys
from dataclasses import replace
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_euler_arc as arc
import b_euler_series as series
from b_euler_exit import MASSES, _vectors
from b_euler_field import RATE
from b_euler_signature import signature
from b_euler_twins import critical


def test_chart_equations_and_conservation():
    n = 6
    state = arc._arc(n)
    for k in range(1, n + 1):
        assert arc._rhs(state, k) == tuple(-k * RATE * poly[k] for poly in state)

    # Independent pair-potential formula for the conserved energy E/I.
    _, radial, x, y, _, _ = state
    r, v, t, j = arc._velocities(state, n)

    def square(poly):
        return series.mul(poly, poly, n)

    def add(a, b):
        return series.add(a, b, n)

    energy = add(square(radial), square(j))
    energy = add(energy, series.scale(add(square(v), square(t)), arc.ETA, n))
    base, shape = _vectors()
    for i, index in ((0, 1), (0, 2), (1, 2)):
        a = base[index] - base[i]
        b = shape[index] - shape[i]
        dx = add(series.scale(r, a, n), series.scale(x, b, n))
        gap = series.root(add(square(dx), square(series.scale(y, b, n))), a, n)
        energy = add(
            energy,
            series.scale(series.inv(gap, n), -2 * MASSES[i] * MASSES[index] / arc.INERTIA, n),
        )
    assert energy == (-1,) + (0,) * n


def test_gap_and_gram_observables():
    n = 5
    data = arc.observables(n)
    area, xx, xw, ww = data[:4]
    gap = series.add(series.add(series.scale(xx, F(1, 4), n), xw, n), ww, n)
    assert gap == (F(1, 4), 1, 0, 0, 0, 0)
    gram_det = series.subtract(series.mul(xx, ww, n), series.mul(xw, xw, n), n)
    assert area == series.scale(gram_det, (1 - arc._G / 2) ** 2, n)
    assert area[:2] == (0, 0) and area[2].sign() > 0


def test_exclusion_intervals():
    equilibrium = [
        (m, (x / 484, 0), (0, 22 * x)) for m, x in zip(MASSES, _vectors()[0], strict=True)
    ]
    fixed = signature(equilibrium)
    assert arc.classify(equilibrium) == "stay"
    assert not arc.excludes(fixed, 4)
    shifted = replace(fixed, gap_12_squared=F(1, 4) + F(1, 10**30))
    assert not arc.excludes(shifted, 1)
    assert arc.excludes(shifted, 4)
    assert arc.excludes(replace(fixed, difference_area_squared=F(1, 10**150)), 4)
    for sign, outcome in ((1, "escape"), (-1, "hit")):
        data = signature(critical(sign))
        assert arc.excludes(data, 1)
        assert arc.excludes(data, 4)
        assert arc.classify(critical(sign)) == outcome
    with pytest.raises(ValueError):
        arc.excludes(replace(fixed, gap_12_squared=1), 4)
    with pytest.raises(ValueError):
        arc.classify(equilibrium, 0)
