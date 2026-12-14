"""Leaf m2-g2583: `a = P/e + 1`, `e > 0` give `a > P/e`.

Canonical micro-obligation g2583, consumer CB-13 of
`m0-confinement-bound` (under parent M0).
Ledger entry: OMITTED-LEDGER, exact text in shard-1.json at gid g2583.

Exact hypotheses: a = P/e + 1; e > 0.
Exact conclusion: a > P/e.
Single step: add 1 > 0 to P/e.

Joins made by reading (no program checks them): none.  Every step is exact rational
arithmetic on the real unknowns below.  The division `P/e` is defined because `e > 0`.  No
source is used, no float is used, and no other leaf is composed in.  The two antecedents are
exactly those of the micro-implication: `a = P/e + 1` and `e > 0` both sit in the `given`,
and nothing else is assumed.  The desired conclusion `a > P/e` is not among the givens and is
not restated as one.
"""

from fractions import Fraction as Q

from chemlean import *

a, P = unknown("a"), unknown("P")
e = unknown("e")


@theorem
def one_plus_a_quotient_exceeds_it():
    """e > 0 gives P/e + 1 > P/e.

    Adding the positive number 1 to P/e raises it strictly; equivalently the difference
    (P/e + 1) - P/e is 1 > 0.  This is the single step's arithmetic, carried out on the
    quotient itself without naming `a`.
    """
    with given(e > 0):
        return show(P / e + 1 > P / e)


@theorem
def g2583():
    """a = P/e + 1, e > 0  ==>  a > P/e.

    Substitute a = P/e + 1 in the conclusion; adding 1 to the quotient P/e strictly raises
    it.  This is the exact conclusion of g2583 from its exact antecedents.
    """
    with given(e > 0), given(a == P / e + 1):
        return show(a > P / e, using=[one_plus_a_quotient_exceeds_it])


# --- Non-vacuity: one exact rational instance of the hypotheses and conclusion -----------------

P0, e0 = Q(3), Q(2)
a0 = P0 / e0 + 1  # 5/2


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """P = 3, e = 2, a = 5/2: a = P/e + 1, e > 0 and a > P/e all hold."""
    return a0 == P0 / e0 + 1 and e0 > 0 and a0 > P0 / e0


@main
def show_it():
    print("g2583 checked")
