"""Scalar identities for the tilted-orbit argument in note 84.

The links from these identities to the vector argument in note 84 are hand joins.
No external source is used.
"""

from chemlean import *


@theorem
def laplace_sine_squared_identity():
    t = unknown("t")
    with given(t > 0):
        return show(1 / (2 * t) - t / (2 * (t**2 + 4)) == 2 / (t * (t**2 + 4)))


@theorem
def weighted_three_point_variance():
    a, b, y1, y2, y3 = [unknown(name) for name in ("a", "b", "y1", "y2", "y3")]
    c = 1 - a - b
    mean = a * y1 + b * y2 + c * y3
    variance = a * y1**2 + b * y2**2 + c * y3**2 - mean**2
    pairs = a * b * (y1 - y2) ** 2 + a * c * (y1 - y3) ** 2 + b * c * (y2 - y3) ** 2
    return show(variance == pairs)


@theorem
def kepler_eccentricity_comparison():
    ratio, W, beta = [unknown(name) for name in ("ratio", "W", "beta")]
    K = ratio * W
    delta = 1 - beta * W
    return show(K - 1 + delta**2 == W * (ratio - 2 * beta + beta**2 * W))
