"""Micro-obligation g2656 for R — Exclude a last outward leg with no return (see m2-g2656.md).

The claim is one order step, consumer R-E15. With R_t <= R_0 and R_0 <= S, transitivity of <= on
the reals gives R_t <= S. The single step is to apply that transitivity; the program checks it by
`show`, under exactly the two hypotheses and nothing else.

Joins made by reading: none. The whole claim is order transitivity on three real numbers. There is
no flow, no turn, no trip, no cited source, no integral (A06), no trigonometry (A15) and no wave
composition. No float run is used. The hypotheses are exactly R_t <= R_0 and R_0 <= S; the desired
conclusion R_t <= S is not among them.
"""

from chemlean import *

R_t = unknown("R_t")
R_0 = unknown("R_0")
S = unknown("S")


@theorem
def an_opening_leg_point_below_the_start_radius_is_below_S():
    """With R_t <= R_0 and R_0 <= S: R_t <= S.

    Transitivity of the order of the reals. The hypotheses are exactly the antecedents of the
    micro-implication; the single step is the order transitivity from R_t <= R_0 and R_0 <= S to
    R_t <= S. Nothing else is used and no case is dropped.
    """
    with given(R_t <= R_0, R_0 <= S):
        return show(R_t <= S)
