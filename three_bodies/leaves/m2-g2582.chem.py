"""Leaf m2-g2582: `a = 2P/e`, `P > 0`, `e > 0` give `a > P/e`.

Canonical micro-obligation g2582, consumer CB-12 of
`m0-confinement-bound` (under parent M0).
Ledger entry: OMITTED-LEDGER, exact text in shard-1.json at gid g2582.

Exact hypotheses: a = 2P/e; P > 0; e > 0.
Exact conclusion: a > P/e.
Single step: P/e > 0, so 2(P/e) > P/e; substitute a.

Joins made by reading (no program checks them): none.  Every step is exact rational
arithmetic on the real unknowns below.  The division `P/e` is exact, and `e > 0` makes it
defined.  No source is used, no float is used, and no other leaf is composed in.  The three
antecedents are exactly those of the micro-implication: `P > 0` and `e > 0` sit in the
`given`, as does `a = 2P/e`; nothing else is assumed.  The desired conclusion `a > P/e` is
not among the givens and is not restated as one.
"""

from fractions import Fraction as Q

from chemlean import *

a, P = unknown("a"), unknown("P")
e = unknown("e")


@theorem
def twice_a_positive_quotient_exceeds_it():
    """P > 0 and e > 0 give 2(P/e) > P/e.

    P/e is positive because P and e are both positive, and twice a positive number is
    strictly larger than itself.  This is the single step's arithmetic, carried out on the
    quotient itself without naming `a`.
    """
    with given(P > 0, e > 0):
        return show(2 * (P / e) > P / e)


@theorem
def g2582():
    """a = 2P/e, P > 0, e > 0  ==>  a > P/e.

    Substitute a = 2P/e in the conclusion; the quotient P/e is positive, so twice it
    exceeds it once.  This is the exact conclusion of g2582 from its exact antecedents.
    """
    with given(P > 0), given(e > 0), given(a == 2 * P / e):
        return show(a > P / e, using=[twice_a_positive_quotient_exceeds_it])


# --- Non-vacuity: one exact rational instance of the hypotheses and conclusion -----------------

P0, e0 = Q(3), Q(2)
a0 = 2 * P0 / e0  # 3


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """P = 3, e = 2, a = 3: a = 2P/e, P > 0, e > 0 and a > P/e all hold."""
    return a0 == 2 * P0 / e0 and P0 > 0 and e0 > 0 and a0 > P0 / e0


@main
def show_it():
    print("g2582 checked")
