"""Micro-obligation g0001 for consumer P2-17 (see m2-g0001.md).

The task: for arbitrary reals y and a, show

    abs(a) >= abs(y) - abs(y - a).

There are no antecedents. The single step is the reverse triangle inequality: writing
y = a + (y - a) gives abs(y) = abs(a + (y - a)) <= abs(a) + abs(y - a), and subtracting
abs(y - a) from both sides gives abs(a) >= abs(y) - abs(y - a).

This is the elementary absolute-value step used by the consumer leaf
`b4-p-parabolic-b2-computable-separation-equivalence` (node P2, consumer P2-17), where a bound
on a difference of absolute values has to be turned into a lower bound on one absolute value.

Joins made by reading: none. The whole claim is order arithmetic over the reals together with
the triangle inequality for the absolute value, which chemlean proves from its own rules. There
is no flow, no join, no cited source, no integral (A06), no trigonometry (A15) and no wave
composition. No float run is used; every step is exact.
"""

from chemlean import *

y, a = unknown("y"), unknown("a")


@theorem
def y_is_written_as_a_plus_y_minus_a():
    """For every real a and y: |y| = |a + (y - a)|, because a + (y - a) is y."""
    return show(abs(y) == abs(a + (y - a)))


@theorem
def the_triangle_inequality_for_the_two_parts():
    """For every real a and y: |a + (y - a)| <= |a| + |y - a|, the triangle inequality."""
    return show(abs(a + (y - a)) <= abs(a) + abs(y - a))


@theorem
def g0001_abs_a_is_at_least_abs_y_minus_abs_y_minus_a():
    """The micro-obligation under its exact antecedents, which are none: |a| >= |y| - |y - a|.

    The reverse triangle inequality |y| <= |a| + |y - a| is rearranged by subtracting |y - a|
    from both sides.
    """
    return show(
        abs(a) >= abs(y) - abs(y - a),
        using=[
            y_is_written_as_a_plus_y_minus_a(),
            the_triangle_inequality_for_the_two_parts(),
        ],
    )
