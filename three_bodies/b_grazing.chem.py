"""Scalar algebra for the grazing and return arguments in note 87.

The mechanical and orbital connections to notes 18 and 41 are hand joins.
I read both notes; no external source is used.
"""

from chemlean import *


@theorem
def binary_spin_difference_factors():
    kappa, p, d, a = [unknown(name) for name in ("kappa", "p", "d", "a")]
    with given(a > 0):
        at_p = kappa * p * (2 - p / a)
        at_d = kappa * d * (2 - d / a)
        return show(at_p - at_d == kappa * (p - d) * (2 - (p + d) / a))


@theorem
def kepler_mean_moment_difference():
    a, e = [unknown(name) for name in ("a", "e")]
    return show(a**2 * (1 / 2 + 2 * e**2) - a**2 * (1 - e**2) / 2 == 5 * a**2 * e**2 / 2)


@theorem
def rotating_planar_product_derivative():
    x, y, h = [unknown(name) for name in ("x", "y", "h")]
    x_prime, y_prime = -h * y, h * x
    return show(x_prime * y + x * y_prime == h * (x**2 - y**2))


@theorem
def outer_specific_spin_square():
    ell, n, s, f = [unknown(name) for name in ("ell", "n", "s", "f")]
    with given(f > 0):
        h = (ell - n * s) / f
        return show(f**2 * h**2 == ell**2 - 2 * n * s * ell + n**2 * s**2)


@theorem
def return_moment_i0_at_double_speed():
    S, v = [unknown(name) for name in ("S", "v")]
    with given(S > 0):
        w = 2 * v
        i0 = w / S - v * w**2 / 2 + w**3 / 6
        return show(i0 == 2 * v / S - 2 * v**3 / 3)


@theorem
def return_moment_i1_at_double_speed():
    S, v = [unknown(name) for name in ("S", "v")]
    with given(S > 0):
        w = 2 * v
        i0 = w / S - v * w**2 / 2 + w**3 / 6
        i1 = w**2 / (2 * S) - v * w**3 / 3 + w**4 / 8
        return show(i1 == v * i0)
