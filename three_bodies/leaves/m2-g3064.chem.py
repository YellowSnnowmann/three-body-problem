"""Micro-obligation g3064 for Q-M06 (see m2-g3064.md).

The claim is the one algebraic step of the consumer's inequality: with the pointwise bound
R_k'^2 <= eps1 and the angular bound j^2/R_k^2 <= eps2, adding the two inequalities termwise gives
R_k'^2 + j^2/R_k^2 <= eps1 + eps2.

Joins made by reading: none. The whole claim is the termwise addition of two real inequalities.
There is no flow, no join, no cited source, no integral (A06), no trigonometry (A15) and no wave
composition. No float run is used. The hypotheses are exactly those of the micro-implication,
including R_k > 0 (which makes j^2/R_k^2 a real number) and eps1, eps2 >= 0 (carried as stated);
the desired conclusion is not among the givens.
"""

from chemlean import *

Rk = unknown("R_k", above=0)
Rkp = unknown("R_k'")
j = unknown("j")
eps1 = unknown("eps1")
eps2 = unknown("eps2")


@theorem
def g3064_add_the_two_bounds_termwise():
    """R_k'^2 <= eps1, j^2/R_k^2 <= eps2, R_k > 0, eps1 >= 0, eps2 >= 0:
    R_k'^2 + j^2/R_k^2 <= eps1 + eps2.

    The one step: (eps1 - R_k'^2) >= 0 and (eps2 - j^2/R_k^2) >= 0 add to give
    (eps1 + eps2) - (R_k'^2 + j^2/R_k^2) >= 0, which is the conclusion. The hypotheses are exactly
    those of the micro-implication; R_k > 0 keeps the fraction well defined, and no bound is
    weakened or case dropped.
    """
    with given(Rkp**2 <= eps1, j**2 / Rk**2 <= eps2, Rk > 0, eps1 >= 0, eps2 >= 0):
        return show(Rkp**2 + j**2 / Rk**2 <= eps1 + eps2)
