"""Micro-obligation g1678: the torque constant is 2 a0.

Consumer H23-E03, child `h23-outer-eccentricity-drift` (a leaf under parent H2, "Compute the
motion over one revolution in the band").  The ledger entry `gid = g1678` in shard-1.json
reads:

    hypotheses: a0 = 3 g/(4 s)
    conclusion: 3 g/(2 s) = 2 a0
    step: Multiply a0 = 3 g/(4 s) by two. [show; substitution. Already machine-checked:
    torque constant]

So the micro-implication has exactly one antecedent, the equation a0 = 3 g/(4 s), and the
conclusion is 3 g/(2 s) = 2 a0.  The single step doubles the equation: two times 3 g/(4 s) is
6 g/(4 s) = 3 g/(2 s), which is two times a0.

The letter `a0` is a name, not a Python variable; it is carried as an unknown real here so
that the premise is the literal equation of the micro-implication rather than a definition.

A quotient is written only where its bottom is not zero.  The equation a0 = 3 g/(4 s)
therefore presupposes `s != 0`, and both sides of the conclusion, 3 g/(2 s) and 2 a0, need
the same.  chemlean refuses a division by a name until its nonzero is given, so the program
passes `given(s != 0)` for that definedness condition.  It is what the stated premise already
presupposes, not a second mathematical hypothesis; `g` is unrestricted, as in the ledger.

Joins made by reading (no program checks them): none.  Every step is exact rational algebra
on the unknowns below.  No source is used, no float is used, there is no definite integral
(A06), no trigonometry (A15), and no wave-integral composition.  No `sorry`.
"""

from chemlean import *


@theorem
def two_times_three_over_four_s_is_three_over_two_s():
    """The arithmetic of the step alone: 2 * (3 g / (4 s)) = 3 g / (2 s).

    This is "multiply 3 g/(4 s) by two" with the unknown factor g carried through.  It holds
    as an identity of rational functions, for every g and every s != 0, and it is the only
    arithmetic used to pass from the premise to the conclusion.
    """
    g, s = (unknown(name) for name in ("g", "s"))
    with given(s != 0):
        return show(2 * (3 * g / (4 * s)) == 3 * g / (2 * s))


@theorem
def the_torque_constant_is_two_a_zero():
    """Micro-obligation g1678, exactly: if a0 = 3 g/(4 s) then 3 g/(2 s) = 2 a0.

    The one antecedent is the equation of the micro-implication, with the quotient's
    definedness condition `s != 0` that it presupposes.  Double it: two times 3 g/(4 s) is
    6 g/(4 s) = 3 g/(2 s), and two times the left side is two times a0.  So 3 g/(2 s) = 2 a0.
    `g` is unrestricted and the conclusion is not among the givens.
    """
    a0, g, s = (unknown(name) for name in ("a0", "g", "s"))
    with given(s != 0), given(a0 == 3 * g / (4 * s)):
        return show(3 * g / (2 * s) == 2 * a0)
