"""Micro-obligation g3627 for M2FR-09 (child m2-frozen-reduces-to-M1).

The exact claim of the micro-implication, and nothing else:

    v > 0, X > 0, M > 0, v^2 X > 4 M   ==>   v - M / ((v/2) X) > v/2.

The single step is the denominator rewrite M / ((v/2) X) = 2 M / (v X), after which the conclusion
is equivalent, on multiplying by v X > 0, to v^2 X > 4 M, which is the last hypothesis.

Joins made by reading: none. This file has no sorry, no hand join, no cited source, no A06 or A15
route, no wave-integral composition, no float, and no hidden desired conclusion in the givens. The
antecedents are exactly v > 0, X > 0, M > 0, v^2 X > 4 M. A float run is not used.
"""

from chemlean import *


@theorem
def g3627_denominator_rewrite():
    """M / ((v/2) X) = 2 M / (v X) for v > 0 and X > 0.

    (v/2) X = v X / 2, so dividing M by it inverts the factor 2 into a numerator 2.
    """
    v, X, M = unknown("v"), unknown("X"), unknown("M")
    with given(v > 0, X > 0, M > 0, v**2 * X > 4 * M):
        return show(M / ((v / 2) * X) == 2 * M / (v * X))


@theorem
def g3627_frozen_row_gap_exceeds_half_v():
    """v > 0, X > 0, M > 0, v^2 X > 4 M gives v - M / ((v/2) X) > v/2.

    By the rewrite the left gap is v - 2 M / (v X). Multiplying the desired inequality
    v - 2 M / (v X) > v/2 by v X > 0 gives v^2 X > 4 M, the fourth hypothesis.
    """
    v, X, M = unknown("v"), unknown("X"), unknown("M")
    with given(v > 0, X > 0, M > 0, v**2 * X > 4 * M):
        return show(v - M / ((v / 2) * X) > v / 2)
