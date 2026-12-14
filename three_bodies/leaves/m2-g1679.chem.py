"""Micro-obligation g1679, ledger row H23-E18 for consumer child `h23-outer-eccentricity-drift`
under parent H2.

The exact claim (m1-extract-h23-outer-eccentricity-drift.md, obligation H23-E18):

    H: 0 < p <= 1.
    C: p^7 <= p^5.
    Step: p^7 = p^5 p^2 <= p^5.

The single step factors p^7 as p^5 * p^2; since 0 < p <= 1 gives p^2 <= 1, and p^5 >= 0, the
product p^5 * p^2 is at most p^5.  This makes an O(p^7) contribution O(p^5)-negligible.

JOINS MADE BY READING: none.  The whole claim is real arithmetic over non-negative quantities:
one exact factorization and one order comparison.  No flow, no join, no cited source, no
integral (A06), no trigonometry (A15), no wave composition, and no float is used.  No `sorry`.
The two antecedents in the `given` are exactly those of the micro-implication, `0 < p` and
`p <= 1`; nothing else is assumed and no part of the conclusion is among the givens.
"""

from chemlean import *

p = unknown("p")


@theorem
def p_seventh_factors_as_p_fifth_times_p_squared():
    """The factorization alone: p^7 = p^5 * p^2, by exponent counts 5 + 2 = 7.

    This is the first half of the single step, as an identity of powers for every real p.
    It carries no hypothesis, so it adds no antecedent to the micro-implication.
    """
    return show(p**7 == p**5 * p**2)


@theorem
def g1679_p_seventh_is_inside_p_fifth():
    """H23-E18: with 0 < p <= 1, p^7 <= p^5.

    The single step.  By the factorization p^7 = p^5 * p^2 (the previous theorem, proved, not
    assumed).  Since 0 < p <= 1 gives p^2 <= 1, and p > 0 gives p^5 >= 0, multiplying p^2 <= 1
    by the non-negative p^5 keeps the order: p^5 * p^2 <= p^5.  Hence p^7 <= p^5.  The
    non-negative certificate is p^5 * (1 - p^2), a product of p^5 >= 0 and 1 - p^2 >= 0.

    It holds for every real p in (0, 1]; the implication is universal on that interval, so
    there is one symbolic case and none is split off or dropped.
    """
    with given(p > 0, p <= 1):
        return show(p**7 <= p**5, using=[p**7 == p**5 * p**2, p**5 * (1 - p**2)])
