"""Micro-obligation g2714 for M2FR-05 (child m2-frozen-reduces-to-M1).

The exact claim, and nothing else:

    r > 0   ==>   2 T - a/r = 2 (T - a/r) + a/r.

Joins made by reading: none. This file has no sorry, no hand join, no cited source, no A06 or A15
route, no wave-integral composition, no float, and no hidden desired conclusion. The only explicit
antecedent is r > 0; T and a are free real unknowns, not hypotheses. The one step is: expand the
right side, 2 (T - a/r) + a/r = 2 T - 2 a/r + a/r, and cancel -2 a/r + a/r to -a/r. Division by r
is defined because r > 0. A float run is not used.
"""

from chemlean import *


@theorem
def g2714_frozen_reduction_field_identity():
    """g2714: for r > 0, 2 T - a/r = 2 (T - a/r) + a/r.

    The right side expands to 2 T - 2 a/r + a/r, and -2 a/r + a/r cancels to -a/r. Since r > 0 the
    quotient a/r is defined, so the identity holds for every real T and a. One case family; no case
    is dropped.
    """
    T = unknown("T")
    a = unknown("a")
    r = unknown("r")
    with given(r > 0):
        return show(2 * T - a / r == 2 * (T - a / r) + a / r)
