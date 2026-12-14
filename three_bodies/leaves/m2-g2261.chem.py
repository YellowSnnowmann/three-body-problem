"""Micro-obligation g2261 for consumers S2C-16 and S2C-17 of child
s2-switch-certificate-carry (under parent S2).

Exact hypotheses: c > 0;  N * c >= e.
Exact conclusion: e - N * c <= 0.

Single step: subtract.  From N * c >= e, subtract N * c from both sides: 0 >= e - N * c,
which is the conclusion e - N * c <= 0.

The two antecedents are written inside `given`, so they are exactly the antecedents of the
micro-implication and nothing more.  The conclusion is not among them: the givens bound
N * c below by e, while the conclusion says the excess e - N * c is at most zero.  No sign
is assumed for e; `c > 0` is carried as the micro-implication states it, even though the
subtraction step itself needs no sign in either variable.

Joins made by reading (no program checks them): none.  The whole claim is one subtraction
of two reals in an order inequality, which chemlean proves from its own rules.  There is
no flow, no hand join, no remainder estimate, no cited source, no integral (A06), no
trigonometry (A15) and no wave-integral composition.  No float run is used: every symbol
is an exact real unknown and the instance below is exact.
"""

from chemlean import *

# The two antecedent variables and the margin.  No sign is assumed for e; c > 0 is the
# micro-implication's own hypothesis and is carried in `given`, not as a declaration.
N = unknown("N")
c = unknown("c")
e = unknown("e")


@theorem
def g2261_the_excess_over_the_switch_budget_is_nonpositive():
    """c > 0 and N * c >= e  ==>  e - N * c <= 0.

    The givens are exactly the two antecedents.  Subtracting N * c from both sides of
    N * c >= e gives 0 >= e - N * c, that is e - N * c <= 0.  It holds for every real e
    and every real product N * c under the stated lower bound; the sign of c is not used
    by the step, and no case is split off or dropped.
    """
    with given(c > 0, N * c >= e):
        return show(e - N * c <= 0)


# --- Non-vacuity: one exact instance of the hypotheses and the conclusion --------------------

N0, C0, E0 = 3, 1, 2  # N = 3, c = 1, e = 2


@theorem
def g2261_an_exact_instance_meets_the_hypotheses_and_conclusion():
    """N = 3, c = 1, e = 2: every antecedent holds and e - N * c = -1 <= 0."""
    return C0 > 0 and N0 * C0 >= E0 and E0 - N0 * C0 <= 0


@main
def run():
    print("m2-g2261: c > 0, N*c >= e  ==>  e - N*c <= 0")
    print(
        "the excess of the margin over the switch budget is at most zero; checked for "
        "every real e and every real N*c under c > 0 and N*c >= e."
    )
