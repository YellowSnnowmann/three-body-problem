"""Micro-obligation g2376 for Q-M01 (see m2-g2376.md).

The claim is the finiteness-flag partition of the Q-M01 decision child: with
sup = "limsup S finite?" and inf = "liminf S finite?", the feasible pairs are (f,f), (i,f), (i,i)
(liminf <= limsup excludes (f,i)), and on each of them exactly one of

    B = [sup = f],  O = [sup = i and inf = f],  P = [inf = i]

holds. The single step is finite enumeration: the indicator sum
[sup=f] + [sup=i and inf=f] + [inf=i] is 1 on each feasible pair.

Joins made by reading: one. The pair (f,i) (limsup finite, liminf infinite) is not in the
hypothesis because liminf <= limsup forbids it; this order fact is the reading that the given
feasible-pair list already records. No program step needs it, because the program enumerates
exactly the listed feasible pairs. There is no flow, no normal form, no remainder estimate, no
cited paper, no integral (A06), no trigonometry (A15) and no wave composition. No float run is
used; every value is a truth flag.
"""

from chemlean import *


def feasible(sup_finite, inf_finite):
    """The pair is feasible when it is not the case that sup is finite and inf is infinite.

    liminf <= limsup rules out (f, i); the remaining pairs are (f, f), (i, f) and (i, i).
    """
    return not (sup_finite and not inf_finite)


def indicators(sup_finite, inf_finite):
    """The indicator triple (B, O, P) of a finiteness-flag pair.

    B = [sup = f], O = [sup = i and inf = f], P = [inf = i]. Each entry is a Python truth value,
    so it is 0 or 1, and their sum counts how many of B, O, P hold.
    """
    return [
        sup_finite,
        (not sup_finite) and inf_finite,
        not inf_finite,
    ]


@theorem
def the_feasible_finiteness_pairs_are_the_three_listed():
    """Enumerating the four (sup, inf) truth pairs leaves exactly (f,f), (i,f), (i,i).

    The filter is liminf <= limsup, which excludes only (f,i). This records that the three pairs
    of the hypothesis are all of them.
    """
    feasible_pairs = [
        (sup_finite, inf_finite)
        for sup_finite in (True, False)
        for inf_finite in (True, False)
        if feasible(sup_finite, inf_finite)
    ]
    return feasible_pairs == [(True, True), (False, True), (False, False)]


@theorem
def each_feasible_finiteness_pair_has_indicator_sum_one():
    """On each feasible pair the indicator sum [sup=f] + [sup=i and inf=f] + [inf=i] is 1.

    Finite enumeration of the three patterns:
      (f, f): B = 1, O = 0, P = 0, sum = 1;
      (i, f): B = 0, O = 1, P = 0, sum = 1;
      (i, i): B = 0, O = 0, P = 1, sum = 1.
    Each indicator is 0 or 1, so a sum of 1 means exactly one of B, O, P holds.
    """
    return all(
        sum(indicators(sup_finite, inf_finite)) == 1
        for sup_finite in (True, False)
        for inf_finite in (True, False)
        if feasible(sup_finite, inf_finite)
    )
