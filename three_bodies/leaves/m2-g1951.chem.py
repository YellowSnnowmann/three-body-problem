"""Micro-obligation g1951 for child h43-herman-normal-form (consumer H43NF-08).

Canonical micro-obligation g1951.  Exact hypotheses: p > 0, mu > 0, -11/10 <= rstar <= 11/10,
gain = (mu/p^3)(4 p^3/mu), rend <= rstar - gain.  Exact conclusion: gain = 4, rend <= -29/10,
rend < -2.  Single step: cancel mu and p^3 in gain; subtract 11/10 + 4.

This is the scalar strip-edge step on the lower side, the other side of H43NF-07.  It is the
same scalar computation as `the_strip_edges_are_reached_inside_the_window` in
h43-herman-normal-form.chem.py, isolated as its own micro-obligation and serving the H43NF-08
row of that child.  The route is that theorem: the strip edges are reached inside the window.

Joins made by reading (no program checks them): none.  Every step is exact rational
arithmetic over the four real unknowns below, from the stated antecedents.  The `gain`
binding is the definition of the expression, not an extra hypothesis.  No source is used,
no float is used, no definite integral (A06), no trigonometry (A15), and no other leaf is
composed in.
"""

from chemlean import *


@theorem
def the_gain_cancels_to_four():
    """With p > 0 and mu > 0: (mu / p^3) * (4 p^3 / mu) = 4.

    The mu and the p^3 in the two factors cancel.  p > 0 makes p^3 nonzero and mu > 0 makes
    mu nonzero, so both divisions are defined.
    """
    p, mu = unknown("p"), unknown("mu")
    with given(p > 0, mu > 0):
        return show((mu / p**3) * (4 * p**3 / mu) == 4)


@theorem
def the_upper_edge_minus_four_is_at_most_minus_29_over_10():
    """With rstar <= 11/10: rstar - 4 <= -29/10, and rstar - 4 < -2.

    Subtracting 4 from both sides of rstar <= 11/10 gives rstar - 4 <= 11/10 - 4 = -29/10.
    Since -29/10 < -2, the same quantity is strictly below -2.
    """
    rstar = unknown("rstar")
    with given(rstar <= exact("11/10")):
        return show(rstar - 4 <= exact("-29/10")) and show(rstar - 4 < -2)


@theorem
def g1951_the_strip_lower_edge_is_reached_in_the_window():
    """Given p > 0, mu > 0, -11/10 <= rstar <= 11/10, gain = (mu/p^3)(4 p^3/mu) and
    rend <= rstar - gain: gain = 4, rend <= -29/10, and rend < -2.

    The micro-obligation's antecedents exactly.  `the_gain_cancels_to_four` gives gain = 4.
    Then rend <= rstar - gain <= 11/10 - 4 = -29/10, and -29/10 < -2.  It holds for every
    choice of the four reals under these bounds; no case is split off and none is dropped.
    """
    rstar, rend, p, mu = (unknown(x) for x in ("rstar", "rend", "p", "mu"))
    with given(p > 0, mu > 0, rstar <= exact("11/10"), rstar >= -exact("11/10")):
        gain = (mu / p**3) * (4 * p**3 / mu)
        with given(rend <= rstar - gain):
            return show(gain == 4) and show(rend <= exact("-29/10")) and show(rend < -2)
