"""Micro-obligation g2055 for consumers H4-67 and H43H-16 (see m2-g2055.md).

The exact claim of the micro-implication, and nothing else:

    m > 0,  A > 0,  I >= m A   ==>   I > 0.

The single step is a positive lower bound on a quantity that is nonnegative: from m > 0 and
A > 0 the product m A is above zero, and I is at or above m A, so I is above m A > 0. The
antecedents are exactly m > 0, A > 0 and I >= m A; none is the desired conclusion, so the
conclusion is not hidden in the givens.

Joins made by reading: none. This file has no sorry, no hand join, no cited source, no A06 or A15
route, no wave-integral composition, no float, and no hidden desired conclusion. Every step is
exact order arithmetic over the reals.

The program binds the mathematical unknown I as `ival`, because ruff rejects a bare `I` (E741).
"""

from chemlean import *

m = unknown("m")
A = unknown("A")
ival = unknown("I")


@theorem
def positive_times_positive_is_positive():
    """m > 0 and A > 0 give m A > 0: the positive lower bound in the claim."""
    with given(m > 0, A > 0):
        return show(m * A > 0)


@theorem
def g2055_a_positive_lower_bound_makes_I_positive():
    """m > 0, A > 0 and I >= m A give I > 0.

    Chaining the strict positivity of the product with the given lower bound:
    I >= m A > 0.
    """
    with given(m > 0, A > 0, ival >= m * A):
        return show(ival > 0, using=[m * A > 0])


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """One exact instance of the three antecedents, checking they are satisfiable.

    With m = 2, A = 3 and I = 7, the hypotheses m > 0, A > 0 and I >= m A hold
    (7 >= 6) and the conclusion I > 0 holds. This rests on no assumption.
    """
    return show(2 > 0) and show(3 > 0) and show(7 >= 2 * 3) and show(7 > 0)
