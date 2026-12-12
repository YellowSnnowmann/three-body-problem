"""Radial acceleration bounds for a body outside a close pair.

Joins by reading: the offsets of the two bodies in the pair from their barycentre
have weighted sum zero; their squared offsets are at most R^2 / 16. The radial
projection and the acceleration use the same distance D_i and offset convention.
This file proves only the algebra after those geometric facts are supplied.
"""

from chemlean import *


@theorem
def projection_is_at_least_fifteen_sixteenths():
    """For p <= 1/16, (1+t^2-p)/(2t) is at least 15/16 for t > 0."""
    t, p = unknown("t", above=0), unknown("p")
    with given(p >= 0, p <= 1 / 16):
        # The numerator after clearing 2t is nonnegative by a completed square.
        return show(1 + t**2 - p >= 15 * t / 8, using=[(t - 15 / 16) ** 2 >= 0])


@theorem
def projection_over_t_squared_bound():
    """The radial factor divided by t^2 is at least 15/16 times (2-t^2)."""
    t, p = unknown("t", above=0), unknown("p")
    with given(p >= 0, p <= 1 / 16):
        cosine = (1 + t**2 - p) / (2 * t)
        return show(cosine / t**2 >= 15 * (2 - t**2) / 16, using=[(t**2 - 1) ** 2 >= 0])


@theorem
def radial_factor_from_second_moment():
    """A weighted t^2 mean at most 17/16 gives a radial factor at least 225/256."""
    mean_t_squared = unknown("weighted mean of t^2")
    with given(mean_t_squared <= 17 / 16):
        return show(15 * (2 - mean_t_squared) / 16 >= 225 / 256)


@theorem
def barycentre_cancellation_bounds_weighted_t_squared():
    """t_i^2=1+p_i+2u_i and zero weighted u give mean t^2 <= 17/16."""
    mean_p = unknown("weighted mean of p")
    mean_u = unknown("weighted mean of u")
    mean_t_squared = unknown("weighted mean of t^2")
    with given(
        mean_p >= 0, mean_p <= 1 / 16, mean_u == 0, mean_t_squared == 1 + mean_p + 2 * mean_u
    ):
        return show(mean_t_squared <= 17 / 16)


@theorem
def lower_radial_factor_is_at_least_seven_eighths():
    """225/256 is at least the convenient lower bound 7/8."""
    return show(225 / 256 >= 7 / 8)


@theorem
def upper_radial_factor_is_at_most_two():
    """If t >= 3/4 and cosine <= 1, cosine/t^2 is at most 16/9, hence 2."""
    t, cosine = unknown("t", above=0), unknown("cosine")
    with given(t >= 3 / 4, cosine <= 1):
        return show(cosine / t**2 <= 16 / 9) and show(16 / 9 <= 2)


@theorem
def radial_acceleration_bounds():
    """With h^2 <= 3KR/8, radial acceleration lies between -2K/R^2 and -K/(2R^2)."""
    h = unknown("h")
    K, R, g = (unknown(name, above=0) for name in ("K", "R", "g"))
    with given(h**2 <= 3 * K * R / 8, 8 * g * R**2 >= 7 * K, g * R**2 <= 2 * K):
        return show(h**2 / R**3 - g >= -2 * K / R**2) and show(h**2 / R**3 - g <= -K / (2 * R**2))
