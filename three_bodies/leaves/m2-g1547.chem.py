"""Micro-obligation g1547 for consumer H16-19 (child h16-action-coordinate-identity).

Canonical micro-obligation g1547.  Exact hypotheses:
    d > 0, C > 0, -C*p^2 <= e <= C*p^2, C*p^2 <= d/4.
Exact conclusion:
    -d/4 <= e <= d/4.
Single step: transitivity of order.

The middle quantity of the chain is C*p^2.  The hypothesis -C*p^2 <= e <= C*p^2
says e lies between -C*p^2 and C*p^2, and C*p^2 <= d/4 puts that band inside
[-d/4, d/4]:

  upper half:  e <= C*p^2 <= d/4                       (transitivity),
  lower half:  -d/4 <= -C*p^2 <= e                     (negate C*p^2 <= d/4, then chain).

No sign of C*p^2 is needed for the chain: both links are pure order facts.  The
hypotheses d > 0 and C > 0 are retained because they are the antecedents of the
micro-implication, not because the transitivity needs them.

What this program checks, exactly, under the stated assumptions:
  * `upper_half_by_transitivity`: e <= C*p^2 and C*p^2 <= d/4 give e <= d/4.
  * `lower_half_by_transitivity`: -C*p^2 <= e and C*p^2 <= d/4 give -d/4 <= e.
  * `g1547_order_transitivity`: the literal micro-implication, all five antecedents
    giving both halves at once.
  * `an_exact_instance_satisfies_the_hypotheses_and_conclusion`: one exact rational
    instance (d = 1, C = 1/4, p = 1, e = 1/8) meeting every antecedent and the
    conclusion, so the hypotheses are consistent.

What this program does NOT claim:
  * No analytic, geometric or dynamical step of the consumer H16-19.  That row uses
    the smallness of e inside (B) of h16-action-coordinate-identity; the use is the
    consumer's own row, not this leaf.
  * No `sorry`, no hand join, no cited source, no A06 or A15 route, no wave-integral
    composition, no float, and no hidden desired conclusion in the givens.  The
    antecedents are exactly d > 0, C > 0, -C*p^2 <= e, e <= C*p^2 and C*p^2 <= d/4.
  * No case is weakened or dropped.  The implication is universal over the reals and
    its conclusion is a conjunction of two order facts, each checked on its own.

Joins made by reading: none beyond the statement of the micro-obligation.  Every
step is exact rational order arithmetic decided by chemlean's polynomial order rule.
"""

from fractions import Fraction as Q

from chemlean import *

# --- The two halves of the conclusion, each one transitivity through C*p^2 -----------------------


@theorem
def upper_half_by_transitivity():
    """e <= C*p^2 and C*p^2 <= d/4 give e <= d/4, by transitivity through C*p^2."""
    d, C, p, e = (unknown(n) for n in ("d", "C", "p", "e"))
    with given(e <= C * p**2, C * p**2 <= d / 4):
        return show(e <= d / 4)


@theorem
def lower_half_by_transitivity():
    """-C*p^2 <= e and C*p^2 <= d/4 give -d/4 <= e.

    Negating C*p^2 <= d/4 reverses the order to -d/4 <= -C*p^2; chaining the
    lower link -C*p^2 <= e through C*p^2 gives -d/4 <= e.
    """
    d, C, p, e = (unknown(n) for n in ("d", "C", "p", "e"))
    with given(-C * p**2 <= e, C * p**2 <= d / 4):
        return show(-d / 4 <= e)


# --- The literal micro-implication ---------------------------------------------------------------


@theorem
def g1547_order_transitivity():
    """d > 0, C > 0, -C*p^2 <= e, e <= C*p^2, C*p^2 <= d/4  ==>  -d/4 <= e <= d/4.

    Both first-order links pass through the middle quantity C*p^2: the upper
    link e <= C*p^2 with C*p^2 <= d/4 gives e <= d/4; the lower link
    -C*p^2 <= e with (the negation of) C*p^2 <= d/4 gives -d/4 <= e.
    """
    d, C, p, e = (unknown(n) for n in ("d", "C", "p", "e"))
    with given(
        d > 0,
        C > 0,
        -C * p**2 <= e,
        e <= C * p**2,
        C * p**2 <= d / 4,
    ):
        return show(-d / 4 <= e) and show(e <= d / 4)


# --- Non-vacuity: an exact rational instance of the hypotheses and conclusion ---------------------

D0, C0, P0, E0 = Q(1), Q(1, 4), Q(1), Q(1, 8)


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """d = 1, C = 1/4, p = 1, e = 1/8: the hypotheses hold and -1/4 <= 1/8 <= 1/4."""
    return (
        D0 > 0
        and C0 > 0
        and -C0 * P0**2 <= E0
        and E0 <= C0 * P0**2
        and C0 * P0**2 <= D0 / 4
        and -D0 / 4 <= E0
        and E0 <= D0 / 4
    )


@main
def show_it():
    print("g1547 checked")
