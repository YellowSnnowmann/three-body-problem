"""Micro-obligation g2650, row WLO-05 for what_is_left_is_open (see m2-g2650.md).

The claim is the E = 0 kinetic/potential algebra step of the ledger
m1-extract-what-is-left-is-open.md, row WLO-05: with E = T - U and E = 0, substituting E = 0 in
E = T - U and adding U to both sides gives T = U.

Joins made by reading: none. The whole claim is two substitutions and one addition on the reals.
There is no flow, no join, no cited source, no integral (A06), no trigonometry (A15) and no wave
composition. No float run is used. The hypotheses are exactly E = T - U and E = 0; the desired
conclusion T = U is not among them.
"""

from chemlean import *

E = unknown("E")
T = unknown("T")
U = unknown("U")


@theorem
def substituting_zero_energy_gives_T_minus_U_zero():
    """With E = T - U and E = 0: T - U = 0.

    Substitute the given E = 0 into the given E = T - U. This is the first half of the one step;
    the hypotheses are exactly those of the micro-implication.
    """
    with given(E == T - U, E == 0):
        return show(T - U == 0)


@theorem
def g2650_zero_energy_gives_kinetic_equals_potential():
    """With E = T - U and E = 0: T = U.

    Substituting E = 0 in E = T - U gives T - U = 0; adding U to both sides gives T = U. The
    hypotheses are exactly those of the micro-implication; no step needs anything else.
    """
    with given(E == T - U, E == 0):
        return show(T == U)
