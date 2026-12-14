"""Micro-obligation g2240, row WLO-06 for what_is_left_is_open (see m2-g2240.md).

The claim is the E = 0 kinetic/potential algebra step of the ledger
m1-extract-what-is-left-is-open.md, row WLO-06: with T = U and U > 0, substituting T = U into
U > 0 gives T > 0.

Joins made by reading: none. The whole claim is one substitution of an equality given into a strict
positivity given. There is no flow, no join, no cited source, no integral (A06), no trigonometry
(A15) and no wave composition. No float run is used.
"""

from chemlean import *


@theorem
def g2240_kinetic_energy_is_positive_when_it_equals_a_positive_potential():
    """With T = U and U > 0: T > 0.

    Substitute the given T = U into the given U > 0. The hypotheses are exactly those of the
    micro-implication; no step needs anything else.
    """
    T = unknown("T")
    U = unknown("U")
    with given(T == U, U > 0):
        return show(T > 0)
