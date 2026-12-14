"""Micro-obligation g2649 for what_is_left_is_open (see m2-g2649.md).

The exact claim, and nothing else:

    E = T - U  and  E <= 0   ==>   T <= U.

The step is to add U to both sides of T - U <= 0. Since E = T - U and E <= 0, the difference
T - U is at most zero; adding U to both sides leaves T <= U.

Joins made by reading: none. The claim is one linear implication over the reals, shown directly
by chemlean's prover. There is no flow, no join, no cited source, no integral (A06), no
trigonometry (A15) and no wave composition. No float run is used, and the desired conclusion is
not placed among the givens: the only antecedents are E = T - U and E <= 0.
"""

from chemlean import *

_E = unknown("E")
_T = unknown("T")
_U = unknown("U")


@theorem
def g2649_energy_nonpositive_gives_kinetic_at_most_potential():
    """E = T - U and E <= 0: T - U is at most zero, and adding U gives T <= U."""
    with given(_E == _T - _U, _E <= 0):
        return show(_T - _U <= 0) and show(_T <= _U)
