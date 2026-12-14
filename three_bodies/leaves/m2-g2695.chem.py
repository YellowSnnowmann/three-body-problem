"""Micro-obligation g2695 for consumer R3G-11 (see m2-g2695.md).

Exact hypotheses: a' = a + t; |t| <= d; |a| <= B; d >= 0.
Exact conclusion: |a'^2 - a^2| <= d(2B + d).
Single step: a'^2 - a^2 = t(2a + t); |t| <= d and |2a + t| <= 2B + d.

Joins made by reading: none.  Every step is exact order algebra on the real unknowns
a, a', t, d and the bound B.  No source is used, no float is used, and there is no integral
(A06), trigonometry (A15) or composition with another leaf.
"""

from chemlean import *

a = unknown("a")
a1 = unknown("a1")
t = unknown("t")
d = unknown("d")
B = unknown("B")


@theorem
def the_square_difference_is_the_shift_product():
    """From a' = a + t: |a'^2 - a^2| == |t (2a + t)|."""
    with given(a1 == a + t):
        return show(abs(a1**2 - a**2) == abs(t * (2 * a + t)))


@theorem
def the_absolute_value_of_a_product_is_the_product_of_absolute_values():
    """|t (2a + t)| == |t| |2a + t|, for every real t and a."""
    return show(abs(t * (2 * a + t)) == abs(t) * abs(2 * a + t))


@theorem
def the_shifted_coordinate_is_bounded():
    """From |a| <= B and |t| <= d: |2a + t| <= 2B + d."""
    with given(abs(a) <= B, abs(t) <= d):
        return show(
            abs(2 * a + t) <= 2 * B + d,
            using=[abs(2 * a + t) <= abs(2 * a) + abs(t), abs(2 * a) == 2 * abs(a)],
        )


@theorem
def the_two_bounds_multiply():
    """From |t| <= d, |2a + t| <= 2B + d and B, d >= 0: |t| |2a + t| <= d (2B + d)."""
    with given(abs(t) <= d, abs(2 * a + t) <= 2 * B + d, B >= 0, d >= 0):
        return show(abs(t) * abs(2 * a + t) <= d * (2 * B + d))


@theorem
def g2695():
    """The micro-implication: the four stated hypotheses give |a'^2 - a^2| <= d(2B + d)."""
    with given(a1 == a + t, abs(t) <= d, abs(a) <= B, d >= 0):
        return show(
            abs(a1**2 - a**2) <= d * (2 * B + d),
            using=[
                the_square_difference_is_the_shift_product.where([]),
                the_absolute_value_of_a_product_is_the_product_of_absolute_values.where([]),
                the_shifted_coordinate_is_bounded.where([]),
                the_two_bounds_multiply.where([]),
            ],
        )
