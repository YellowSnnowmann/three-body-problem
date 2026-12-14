"""Leaf m2-g2214: `q^2 * u >= 1/4` from `q >= 1`, `u > 0`, `u >= 1/4`.

Canonical micro-obligation g2214, consumer H43H-02
(child `h43-herman-hypotheses-and-separation`, parent H43, under H4).
Ledger: OMITTED-LEDGER, exact text in shard-1.json at gid g2214; it is row H43H-02 of
`m1-extract-h43-herman-hypotheses-and-separation.md` and case (i) of
`golden_constant_of_type_is_at_least_one_quarter` in
`h43-herman-hypotheses-and-separation.chem.py`.

Exact hypotheses: q >= 1; u > 0; u >= 1/4.
Exact conclusion: q^2 * u >= 1/4.
Single step: multiply u >= 1/4 by q^2 >= 1.

Joins made by reading (no program checks them): none.  Every step is exact rational
order arithmetic on the unknowns below.  No source is used, no float is used, no other
leaf is composed in, and there is no A06, A15 or wave-composition dependency.  The three
antecedents in the `given` are exactly those of the micro-implication; nothing else is
assumed.  This leaf proves the arithmetic step only and closes nothing above it.
"""

from fractions import Fraction as Q

from chemlean import *


@theorem
def q_squared_is_at_least_one():
    """With q >= 1, the square q^2 is at least 1: the multiplier of the single step."""
    q = unknown("q")
    with given(q >= 1):
        return show(q**2 >= 1)


@theorem
def g2214():
    """q >= 1, u > 0, u >= 1/4  ==>  q^2 * u >= 1/4.

    The exact micro-implication.  Since q >= 1, its square is at least 1; since u >= 1/4
    (and u > 0), multiplying that lower bound by the factor q^2 >= 1 keeps it:
    q^2 * u >= u >= 1/4.  It holds for every choice of the reals q and u under these
    bounds.  No case is split off and none is dropped.
    """
    q, u = unknown("q"), unknown("u")
    with given(q >= 1, u > 0, u >= exact("1/4")):
        return show(q**2 * u >= exact("1/4"))


# --- Non-vacuity: one exact rational instance of the hypotheses and the conclusion -----------

Q0, U0 = Q(2), Q(1, 4)  # q = 2 >= 1, u = 1/4 > 0 and u >= 1/4


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """q = 2, u = 1/4: every antecedent holds and q^2 * u = 1 >= 1/4."""
    # Written without Fractions in the comparisons: u >= 1/4 as 4*u >= 1, and likewise
    # for the conclusion q^2*u >= 1/4 as 4*q^2*u >= 1, which keeps ruff's Yoda check quiet.
    return Q0 >= 1 and U0 > 0 and 4 * U0 >= 1 and 4 * Q0**2 * U0 >= 1
