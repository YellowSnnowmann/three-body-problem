"""Scalar identities for the high-binding calculation in note 79.

The deficit, derivative and spin identities are checked here. Their
connection to the motions in notes 79 and 80 is a hand join.
"""

from chemlean import *


@theorem
def the_binding_deficit_factors():
    p, t, delta = [unknown(name) for name in ("p", "t", "delta")]
    with given(p > 0, t >= 1, delta >= 0, delta < p):
        y = p * (t**2 - 1)
        return show(p**2 * (t - 1) ** 2 - delta * y == p * (t - 1) * ((p - delta) * t - p - delta))


@theorem
def the_binding_speed_increase():
    p, delta = unknown("p"), unknown("delta")
    with given(p > 0, delta >= 0, delta < p):
        ratio = (p + delta) / (p - delta)
        return show(p * ratio**2 - p == 4 * p**2 * delta / (p - delta) ** 2)


@theorem
def the_derivative_surrogate():
    p, t = unknown("p"), unknown("t")
    with given(p > 0, t >= 1):
        return show(2 * p**2 * (t - 1) / (2 * p * t) == p * (1 - 1 / t))


@theorem
def the_spin_normalization_bound():
    delta = unknown("delta")
    return show((1 - delta) * (1 + delta) == 1 - delta**2)
