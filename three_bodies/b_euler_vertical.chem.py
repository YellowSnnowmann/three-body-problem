"""Scalar certificates for the vertical Laplace correction in note 66.

I read note 66 and the chemlean language specification. The oscillator
solutions, Laplace integration, identification with the projected force, and
the joins to the dynamics are by hand.
"""

from chemlean import *


@theorem
def the_mixed_oscillator_resolvent():
    rate, mode = unknown("lambda"), unknown("D")
    t, v, z, u = [unknown(name) for name in ("T", "T_prime", "Z", "Z_prime")]
    square = rate**2
    denominator = (square + mode + 1) ** 2 - 4 * mode
    numerator = (
        rate * ((square + mode + 1) * t * z + 2 * v * u)
        + (square + mode - 1) * t * u
        + (square + 1 - mode) * v * z
    )
    derivative = (
        rate * ((square + mode + 1) * (v * z + t * u) + 2 * (-t * u - mode * v * z))
        + (square + mode - 1) * (v * u - mode * t * z)
        + (square + 1 - mode) * (-t * z + v * u)
    )
    return show(rate * numerator - derivative == denominator * t * z)


@theorem
def the_vertical_square_resolvent():
    rate, mode = unknown("lambda"), unknown("D")
    z, u = unknown("Z"), unknown("Z_prime")
    square = rate**2
    denominator = rate * (square + 4 * mode)
    numerator = (square + 2 * mode) * z**2 + 2 * rate * z * u + 2 * u**2
    derivative = (
        (square + 2 * mode) * 2 * z * u + 2 * rate * (u**2 - mode * z**2) + 4 * u * (-mode * z)
    )
    return show(rate * numerator - derivative == denominator * z**2)


@theorem
def the_vertical_force_coefficient():
    a, b, c = exact("1657/2050"), exact("4193/18450"), exact("1/100")
    g = exact("-1107/17879") - exact("171913/29625503")
    d = exact("1/2")
    first = -b * g**2 - c * (1 + g) ** 2 / (1 + d) ** 4
    second = a * g**2 - c / d**4
    last = a * (1 + g) ** 2 / (1 + d) ** 4 + b / d**4
    return show(
        (last - second - d * (second - first)) / (1 - d * g) == exact("10133399396/2613876075")
    )
