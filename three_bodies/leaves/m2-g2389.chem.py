"""Leaf m2-g2389: five times a square is at least zero.

Canonical micro-obligation g2389, consumer {"child": "O1", "id": "O1-06"}.
Ledger: undefined (the task gives the row inline; nothing is drawn from a ledger file).

Exact hypotheses: S1 real; c = 5*S1^2.
Exact conclusion: c >= 0.
Single step: S1^2 >= 0 and 5 > 0, so c = 5*S1^2 >= 0.

Joins made by reading (no program checks them): none.  Every step is exact arithmetic
in the ordered field.  `S1^2 >= 0` is the ordered-field fact that a square is
nonnegative; `5 > 0` is the exact rational constant; and the product of two
nonnegative factors is nonnegative, so `5*S1^2 >= 0`.  With the defining equation
`c = 5*S1^2`, `c >= 0`.  There is no sign assumed of `S1` -- the square removes it --
no flow, no join, no cited source, no integral (A06), no trigonometry (A15) and no wave
composition.  No float is used.  The antecedents are exactly those of the
micro-implication: `S1` real (carried by the unknown `S1`, which is a real symbol) and
the defining equation for `c`, with no `given` added and no case dropped.  The desired
conclusion `c >= 0` is not among the givens: the only given is the product equation
`c = 5*S1^2`, not the sign of `c`.
"""

from chemlean import *

S1 = unknown("S1")
c = unknown("c")


@theorem
def g2389():
    """c = 5*S1^2 gives c >= 0, for real S1 and c.

    A square is nonnegative, so S1^2 >= 0.  The constant 5 is positive, so the
    product 5*S1^2 of a positive and a nonnegative factor is nonnegative.  The
    equation c = 5*S1^2 then gives c >= 0.  No sign of S1 is used, so the claim holds
    for every real S1, positive, zero or negative.
    """
    with given(c == 5 * S1**2):
        return show(c >= 0)
