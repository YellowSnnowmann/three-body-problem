"""Micro-obligation g3354 for consumer S2CT-03 (see m2-g3354.md).

The exact claim:

    H: s > 0;  u2 = (3/4)*q/s - (3/16)*p^2/s^5.
    C: u2*s^5 = (3/4)*(s^4*q - p^2/4).
    Step: multiply by s^5 and clear; both sides coincide.

How the claim is carried.  s, q, p and u2 are four reals, with s > 0 the only order
and the only nonzero condition.  The antecedent equation is given literally, not
replaced by its right-hand side: it fixes u2 in terms of q, p and s.  The conclusion is a
different formula, so it is not hidden in the givens.  s > 0 is exactly the antecedent the
micro-obligation lists; it makes both quotients in the hypothesis (q/s and p^2/s^5) have
values, and it already implies the s != 0 that clearing the division by s^5 needs.  No
other hypothesis, and no weakening, is used.

The three theorems below.  The first multiplies the hypothesis by s^5 and clears it (the
one ledger step, in its cleared form).  The second is the pure ring identity that the
cleared left side equals the ledger's right-hand side.  The third is g3354 exactly, as
the literal implication, with the first two supplying the step.

JOINS MADE BY READING: none.  Every step is exact rational algebra on the unknowns below.
No source is used, no float is used, there is no definite integral (A06), no trigonometry
(A15), no wave-integral or other composition, and no `sorry`.
"""

from chemlean import *


@theorem
def multiplying_the_hypothesis_by_s_to_the_fifth():
    """From s > 0 and u2 = (3/4) q/s - (3/16) p^2/s^5:  u2 s^5 = (3/4) s^4 q - (3/16) p^2.

    Multiply the antecedent by s^5.  Since s > 0, s != 0, so each quotient clears:
    (q/s) s^5 = q s^4 and (p^2/s^5) s^5 = p^2.  This is the ledger's one step, cleared.
    """
    s, q, p, u2 = unknown("s"), unknown("q"), unknown("p"), unknown("u2")
    with given(s > 0), given(u2 == 3 * q / (4 * s) - 3 * p**2 / (16 * s**5)):
        return show(u2 * s**5 == (3 / 4) * s**4 * q - (3 / 16) * p**2)


@theorem
def the_cleared_form_is_the_right_hand_side():
    """(3/4) s^4 q - (3/16) p^2 = (3/4) (s^4 q - p^2/4): expanding the bracket.

    This is the arithmetic the ledger's "both sides coincide" records.  It holds for every
    real s, q and p, with no hypothesis.
    """
    s, q, p = unknown("s"), unknown("q"), unknown("p")
    return show((3 / 4) * s**4 * q - (3 / 16) * p**2 == (3 / 4) * (s**4 * q - p**2 / 4))


@theorem
def g3354():
    """g3354 exactly, as the literal implication.

    Given s > 0 and u2 = (3/4) q/s - (3/16) p^2/s^5, show
    u2 s^5 = (3/4) (s^4 q - p^2/4).

    The `using` claim u2 s^5 = (3/4) s^4 q - (3/16) p^2 is not a hypothesis: it is the
    first theorem above, the antecedent multiplied by s^5 and cleared.  The second theorem
    rewrites that cleared form as the ledger's right-hand side.  Together they are the one
    ledger step.
    """
    s, q, p, u2 = unknown("s"), unknown("q"), unknown("p"), unknown("u2")
    with given(s > 0), given(u2 == 3 * q / (4 * s) - 3 * p**2 / (16 * s**5)):
        return show(
            u2 * s**5 == (3 / 4) * (s**4 * q - p**2 / 4),
            using=[u2 * s**5 == (3 / 4) * s**4 * q - (3 / 16) * p**2],
        )
