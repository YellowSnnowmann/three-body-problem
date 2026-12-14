"""Micro-obligation g2105 for child Q-M02 (see m2-g2105.md).

The exact claim of the micro-implication, and nothing else:

    r_ik >= R_k - a,  S >= r_ik,  a > 0   ==>   S >= R_k - a.

The single step is transitivity of order: from S >= r_ik and r_ik >= R_k - a the quantity S is
at least R_k - a, passing through the middle quantity r_ik. The antecedent a > 0 is carried
because it is one of the three antecedents of the micro-implication; the order chain does not
need it, and it is not used to weaken or to hide the conclusion.

Joins made by reading: none. This file has no sorry, no hand join, no cited source, no A06 or A15
route, no wave-integral composition, no float, and no hidden desired conclusion in the givens.
The antecedents are exactly r_ik >= R_k - a, S >= r_ik and a > 0. A float run is not used.
"""

from chemlean import *


@theorem
def g2105_order_transitivity():
    """r_ik >= R_k - a and S >= r_ik, with a > 0, give S >= R_k - a.

    Chaining the two order facts through the middle quantity r_ik:
    S >= r_ik >= R_k - a. This is the exact conclusion of g2105.
    """
    r_ik = unknown("r_ik")
    R_k = unknown("R_k")
    a = unknown("a")
    S = unknown("S")
    with given(r_ik >= R_k - a, S >= r_ik, a > 0):  # noqa: SIM300 (chemlean needs the unknown on the left)
        return show(S >= R_k - a)  # noqa: SIM300 (chemlean needs the unknown on the left)
