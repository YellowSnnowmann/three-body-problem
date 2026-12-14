"""Micro-obligation g2782 for Q-M04 (see m2-g2782.md).

The task: from E_pair = E - h + c, h >= 0, c >= 0, W = -E, W > 0 and c <= W/2, show
E_pair <= -W/2 and E_pair < 0. The single step substitutes W = -E and E_pair = E - h + c to read
E_pair = -W - h + c, uses h >= 0 so -h <= 0 and c <= W/2, and adds:
E_pair <= -W + W/2 = -W/2 < 0 because W > 0.

Joins made by reading: none. The whole claim is order arithmetic over the reals from the six
stated hypotheses. There is no flow, no join, no cited source, no integral (A06), no trigonometry
(A15) and no wave composition. No float run is used; every step is exact.
"""

from chemlean import *


@theorem
def pair_energy_reduces_to_minus_W_minus_h_plus_c():
    """With E_pair = E - h + c and W = -E: E_pair = -W - h + c.

    Substituting E = -W in the definition of E_pair.
    """
    E_pair, E, W, h, c = (unknown(name) for name in ("E_pair", "E", "W", "h", "c"))
    with given(E_pair == E - h + c, W == -E):
        return show(E_pair == -W - h + c)


@theorem
def pair_energy_is_at_most_minus_half_W():
    """Under all six hypotheses: E_pair <= -W/2.

    E_pair = -W - h + c; h >= 0 gives -h <= 0 and c <= W/2 gives c <= W/2, so
    E_pair <= -W + 0 + W/2 = -W/2.
    """
    E_pair, E, W, h, c = (unknown(name) for name in ("E_pair", "E", "W", "h", "c"))
    with given(E_pair == E - h + c, h >= 0, c >= 0, W == -E, W > 0, c <= W / 2):
        return show(E_pair <= -W / 2)


@theorem
def g2782_pair_energy_is_at_most_minus_half_W_and_negative():
    """Under all six hypotheses: E_pair <= -W/2 and E_pair < 0.

    The micro-implication's antecedents exactly. The upper bound is the auxiliary theorem, and
    W > 0 makes -W/2 < 0, so E_pair < 0.
    """
    E_pair, E, W, h, c = (unknown(name) for name in ("E_pair", "E", "W", "h", "c"))
    with given(E_pair == E - h + c, h >= 0, c >= 0, W == -E, W > 0, c <= W / 2):
        return show(E_pair <= -W / 2) and show(E_pair < 0)
