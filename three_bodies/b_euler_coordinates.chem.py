"""Scalar identities for the Euler coordinates in note 146.

The connection from these coordinates to the planar Euler solution and its
geometric use is joined by hand in note 146. No external sources were used.
"""

from chemlean import *


def _coordinate_numerators():
    eta, h, s, t, e = [unknown(name) for name in ("eta", "h", "s", "t", "e")]
    a = eta * h**2 * (1 + s**2)
    denominator_t = 1 + t**2
    denominator_a = 1 + a
    numerator_x = e * (1 - t**2)
    numerator_p = 2 * e * t
    numerator_y = numerator_p * (1 - a)
    numerator_w = 2 * numerator_p * h
    return (
        eta,
        h,
        s,
        t,
        e,
        denominator_t,
        denominator_a,
        numerator_x,
        numerator_p,
        numerator_y,
        numerator_w,
    )


@theorem
def the_energy_coordinate_identity():
    eta, _, s, _, e, denominator_t, denominator_a, numerator_x, _, numerator_y, numerator_w = (
        _coordinate_numerators()
    )
    return show(
        numerator_x**2 * denominator_a**2 + numerator_y**2 + eta * numerator_w**2 * (1 + s**2)
        == e**2 * denominator_t**2 * denominator_a**2
    )


@theorem
def the_w_coordinate_identity():
    _, h, _, _, _, _, denominator_a, _, numerator_p, numerator_y, numerator_w = (
        _coordinate_numerators()
    )
    return show(numerator_w == h * (numerator_p * denominator_a + numerator_y))


@theorem
def the_pole_coordinate_identity():
    _, _, _, t, e, denominator_t, _, numerator_x, numerator_p, _, _ = _coordinate_numerators()
    return show(t * (e * denominator_t + numerator_x) == numerator_p)
