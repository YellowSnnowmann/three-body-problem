"""Micro-obligation g1281 for consumer H16-05 (child h16-action-coordinate-identity,
note 184 section 1, the action expansion).

Exact hypotheses: x >= 0, I = 1+x.
Exact conclusion: with e1 = -1/(2*I^2) - x + 1/2,  -(3/2)*x^2 <= e1 <= 0.

Single step: divide H16-01 ( (1+x)^2 (1-2x) <= 1 ) and H16-02
( (1+x)^2 (1-2x+3x^2) >= 1 ) by I^2 = (1+x)^2 > 0, multiply by -1/2, and
subtract x - 1/2.

Upper bound.  H16-01 divided by I^2 > 0 gives 1 - 2x <= 1/I^2.  Multiply by
-1/2, which reverses the order:  -1/(2 I^2) <= -(1 - 2x)/2 = -1/2 + x.  Subtract
x - 1/2:  e1 = -1/(2 I^2) - x + 1/2 <= 0.

Lower bound.  H16-02 divided by I^2 > 0 gives 1 - 2x + 3x^2 >= 1/I^2.  Multiply
by -1/2:  -1/(2 I^2) >= -(1 - 2x + 3x^2)/2 = -1/2 + x - (3/2)x^2.  Subtract
x - 1/2:  e1 >= -(3/2)x^2.

What this program checks, exactly, under the one hypothesis x >= 0 with the
definition I = 1+x:
  * the two divided order facts that the step produces;
  * the two sides of the micro-obligation, -(3/2)x^2 <= e1 and e1 <= 0.
Every step is exact real arithmetic decided by chemlean's polynomial order
rule; I^2 > 0 follows from I = 1+x and x >= 0 (indeed I >= 1).  No float.

What this program does NOT claim:
  * No analytic or dynamical step of the consumer.  H16-05 is used inside (A)
    of h16-action-coordinate-identity to bound the Kepler expansion error; that
    use is the consumer's own row, not this leaf.
  * No `sorry`, no hand join, no cited source, no definite integral (A06), no
    trigonometry (A15), no composition with another leaf, and no float.
  * The antecedents are exactly x >= 0 and I = 1+x; nothing else is assumed,
    and no `given` carries any part of the conclusion.

Joins made by reading: none.  The claim is the scalar algebra of one real
unknown x with I defined to be 1+x.  The prover checks it; no sign case is
dropped, since x >= 0 is the only case this micro-implication has.
"""

from chemlean import *


@theorem
def divided_h16_01():
    """With x >= 0, dividing (1+x)^2 (1-2x) <= 1 by (1+x)^2 > 0 gives 1 - 2x <= 1/(1+x)^2.

    The denominator is at least 1 because x >= 0, so the division keeps the
    order.  This is the upper-bound half of the single step.
    """
    x = unknown("x")
    with given(x >= 0):
        return show(1 - 2 * x <= 1 / (1 + x) ** 2)


@theorem
def divided_h16_02():
    """With x >= 0, dividing (1+x)^2 (1-2x+3x^2) >= 1 by (1+x)^2 > 0 gives
    1 - 2x + 3x^2 >= 1/(1+x)^2.

    The denominator is at least 1 because x >= 0, so the division keeps the
    order.  This is the lower-bound half of the single step.
    """
    x = unknown("x")
    with given(x >= 0):
        return show(1 - 2 * x + 3 * x**2 >= 1 / (1 + x) ** 2)


@theorem
def g1281():
    """H16-05: with x >= 0 and I = 1+x, the error e1 = -1/(2 I^2) - x + 1/2 satisfies
    -(3/2)x^2 <= e1 <= 0.

    The two divided order facts above are multiplied by -1/2 (reversing the
    order) and shifted by x - 1/2.  The first gives e1 <= 0, the second gives
    -(3/2)x^2 <= e1.  I^2 > 0 since I = 1+x >= 1, so no division by zero occurs.
    The antecedents are exactly x >= 0 and I = 1+x.  The code calls I `Ip`,
    since ruff rejects a bare upper-case `I` as a look-alike name.
    """
    x = unknown("x")
    with given(x >= 0):
        Ip = 1 + x
        e1 = -1 / (2 * Ip**2) - x + 1 / 2
        return show(
            -(3 / 2) * x**2 <= e1,
            using=[divided_h16_02()],
        ) and show(e1 <= 0, using=[divided_h16_01()])
