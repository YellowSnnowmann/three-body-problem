"""Micro-obligation g1984 for consumer O1 (row O1-03).

Canonical micro-obligation g1984.  Exact hypotheses: r > 0, r^2 = q.
Exact conclusion: (1/r)^2 = 1/q.  Single step: square O1-02,
(r/q)^2 = r^2/q^2 = q/q^2 = 1/q.

The hypothesis r > 0 makes r nonzero, and r^2 = q makes q = r^2 strictly
positive, so both reciprocals 1/r and 1/q are defined.  Squaring the reciprocal
and substituting r^2 = q for the denominator gives

    (1/r)^2 = 1/r^2 = 1/q.

What this program checks, exactly, under the stated assumptions:
  * `the_square_of_a_reciprocal_is_the_reciprocal_of_the_square`: under r > 0,
    (1/r)^2 = 1/(r*r).  This is the algebra of the squaring step on its own,
    with no use of the equation r^2 = q.
  * `g1984`: under exactly r > 0 and r*r == q, (1/r)^2 = 1/q.  The obligation.
  * `an_exact_instance_satisfies_the_hypotheses_and_conclusion`: one exact
    rational instance, r = 2, q = 4, meets both antecedents and the conclusion.

What this program does NOT claim:
  * It proves only this finite rational-algebra identity.  It makes no claim
    about the potential, the flow, a level, or any dynamical fact of the
    three-body problem, and it closes neither consumer O1 nor row O1-03.
  * No `sorry`, no hand join, no cited source, no A06, no A15, no wave-integral
    composition, no composition dependency between theorems, and no float.  The
    explicit antecedents are exactly r > 0 and r^2 = q.  No case is weakened or
    dropped.

Joins by reading: none.  The identity holds for every real r > 0 and q = r^2.
"""

from fractions import Fraction as Q

from chemlean import *

r = unknown("r")
q = unknown("q")


@theorem
def the_square_of_a_reciprocal_is_the_reciprocal_of_the_square():
    """r > 0  ==>  (1/r)^2 = 1/(r*r).

    The squaring step alone: with r > 0 the reciprocal 1/r exists, and squaring
    it gives 1/r^2 = 1/(r*r).  This uses no hypothesis about q.  It is the left
    half of the single step, (1/r)^2 = 1/r^2.
    """
    with given(r > 0):
        return show((1 / r) ** 2 == 1 / (r * r))


@theorem
def the_single_step_squares_to_one_over_q():
    """r > 0, r^2 = q  ==>  (r/q)^2 = 1/q.

    This is the single step as the row states it, in the row's own expression
    r/q: (r/q)^2 = r^2/q^2 = q/q^2 = 1/q.  q = r^2 > 0, so r/q is defined.
    It is proved here directly from the antecedents; O1-02's theorem is not
    called, so there is no composition dependency.  Its square is the same
    number as (1/r)^2 by O1-02, and `g1984` proves the conclusion in that form.
    """
    with given(r > 0, r * r == q):
        return show((r / q) ** 2 == 1 / q)


@theorem
def g1984():
    """r > 0, r^2 = q  ==>  (1/r)^2 = 1/q.

    r > 0 makes 1/r exist.  Squaring gives (1/r)^2 = 1/r^2, and r^2 = q
    substitutes q for the denominator, so (1/r)^2 = 1/q.  Since q = r^2 > 0,
    1/q exists as well.  This is the whole micro-implication.
    """
    with given(r > 0, r * r == q):
        return show((1 / r) ** 2 == 1 / q)


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """r = 2, q = 4: r > 0, r^2 = q, and (1/2)^2 = 1/4 = 1/q.

    One exact rational instance meeting both antecedents and the conclusion, so
    the hypotheses are satisfiable together and the claim is non-vacuous.
    """
    r0, q0 = Q(2), Q(4)
    return show(r0 > 0) and show(r0 * r0 == q0) and show((1 / r0) ** 2 == 1 / q0)


@main
def show_it():
    print("g1984 checked")
