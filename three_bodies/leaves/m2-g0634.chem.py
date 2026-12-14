"""Micro-obligation g0634 for r3-grid-approximation (see m2-g0634.md).

Consumer R3G-01 of child `r3-grid-approximation` (child under parent R, LEAF_B.md).
Ledger entry: undefined; the exact statement is row R3G-01 of
`m1-extract-r3-grid-approximation.md`.

Exact hypotheses:
    Q > 0;   e = x - p/Q;   -1/2 <= Q e <= 1/2.
Exact conclusion:
    -1 <= 2 Q e <= 1;   hence |e| <= 1/(2 Q).
Single step:
    multiply both given bounds by 2, then divide by 2 Q > 0.

`Q`, `x`, `p` and `e` are free reals.  The only facts about them inside the main theorem are the
three antecedents; `Q > 0` is given in its own `with` block so that the quotient `p / Q` is
well defined when the equality `e == x - p / Q` is written.  The equality is carried because the
micro-implication states it; no step of the proof needs it, since both bounds are already about
`Q e`, and nothing restates the conclusion among the givens.

Joins made by reading (no program checks them): none.  Every step is exact real order arithmetic
on the unknowns below.  No source is used, no float is used, no other leaf is composed in, and
there is no A06 (definite integral), A15 (trigonometry) or wave-integral composition.  No `sorry`.
"""

from fractions import Fraction

from chemlean import *

# The four names of the micro-obligation.  Q is the grid size, p an integer numerator, e the
# coordinate error.  None carries a bound of its own: every antecedent is a `given` fact.
Q = unknown("Q")
x = unknown("x")
p = unknown("p")
e = unknown("e")


@theorem
def doubling_the_two_given_bounds():
    """From -1/2 <= Q e <= 1/2: -1 <= 2 Q e <= 1.

    Multiplying both bounds by the positive number 2 keeps the order.  No other hypothesis
    is needed, and no ordering of Q or e is assumed.
    """
    with given(Q * e <= exact("1/2"), Q * e >= -exact("1/2")):
        up = show(2 * Q * e <= 1)
        dn = show(2 * Q * e >= -1)
        return up and dn


@theorem
def dividing_the_interval_by_two_q():
    """From Q > 0 and -1 <= 2 Q e <= 1: |e| <= 1/(2 Q).

    Dividing the two bounds by the positive number 2 Q gives -1/(2 Q) <= e <= 1/(2 Q), which
    is the same as the absolute-value bound.  Q > 0 is exactly what makes the divisor positive
    and nonzero.
    """
    with given(Q > 0, 2 * Q * e >= -1, 2 * Q * e <= 1):
        return show(abs(e) <= 1 / (2 * Q))


@theorem
def g0634():
    """Q > 0, e = x - p/Q, -1/2 <= Q e <= 1/2  ==>  -1 <= 2 Q e <= 1 and |e| <= 1/(2 Q).

    The exact micro-implication.  Both bounds are doubled, then the interval is divided by
    2 Q > 0 to bound |e|.  The antecedents are exactly the three stated; the equality
    e = x - p/Q is carried to match them and is not used, because the two bounds already
    speak of Q e.  No case is split off and none is dropped: the argument holds for every
    real Q > 0 and every real e, x and p meeting the bounds.
    """
    with given(Q > 0):  # noqa: SIM117 (Q > 0 must be assumed before p / Q is written)
        with given(e == x - p / Q, Q * e <= exact("1/2"), Q * e >= -exact("1/2")):
            dn = show(2 * Q * e >= -1)
            up = show(2 * Q * e <= 1)
            return dn and up and show(abs(e) <= 1 / (2 * Q))


# --- Non-vacuity: one exact instance, at the equality case of both bounds ---------------------
#
# Q = 2, x = 1/4, p = 0 give e = 1/4, so Q e = 1/2 and 2 Q e = 1; the absolute-value bound is
# |e| = 1/4 = 1/(2 Q).  Every antecedent and every part of the conclusion hold.
Q0, x0, p0, e0 = Fraction(2), Fraction(1, 4), Fraction(0), Fraction(1, 4)


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """Q = 2, x = 1/4, p = 0, e = 1/4: all antecedents and the conclusion hold exactly.

    This is non-vacuity evidence, not a different or weaker claim.
    """
    return (
        e0 == x0 - p0 / Q0
        and Q0 * e0 <= Fraction(1, 2)
        and Q0 * e0 >= Fraction(-1, 2)
        and 2 * Q0 * e0 >= -1
        and 2 * Q0 * e0 <= 1
        and abs(e0) <= Fraction(1) / (2 * Q0)
    )
