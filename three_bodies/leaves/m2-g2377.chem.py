"""Micro-obligation g2377 for consumers P2-18 and P2-11 (see m2-g2377.md).

The exact claim of the micro-implication, and nothing else:

    e > 0,  L > 0   ==>   e / L > 0  and  L * (e / L) == e.

The single step is "divide by L and cancel": a positive numerator over a positive denominator is
positive, and a nonzero denominator cancels against its own product. The antecedents are exactly
`e > 0` and `L > 0`; neither desired conclusion appears among the givens, so the conclusion is
not hidden there, and `L != 0` is a consequence of `L > 0` rather than an extra hypothesis.

Joins made by reading: none. Both conclusions are exact order and field arithmetic over the reals,
carried out by the existing chemlean proof search (`show`) with no new rule. There is no `sorry`,
no hand join, no cited source, no integral (A06), no trigonometry (A15), no wave-integral
composition, no dependency on another leaf or theorem, and no float run.
"""

from chemlean import *


@theorem
def positive_over_positive_is_positive():
    """e > 0 and L > 0 give e / L > 0.

    The quotient of a positive number by a positive number is positive: the first half of the
    single "divide by L and cancel" step.
    """
    e, L = unknown("e"), unknown("L")
    with given(e > 0, L > 0):
        return show(e / L > 0)


@theorem
def a_positive_denominator_cancels_against_its_product():
    """e > 0 and L > 0 give L * (e / L) == e.

    The denominator L is nonzero because L > 0, so multiplying its quotient back by L returns e:
    the cancel half of the single step.
    """
    e, L = unknown("e"), unknown("L")
    with given(e > 0, L > 0):
        return show(L * (e / L) == e)


@theorem
def g2377():
    """The full micro-implication: e > 0 and L > 0 give both e / L > 0 and L * (e / L) == e.

    Both conclusions are shown in one `given` block whose only hypotheses are `e > 0` and
    `L > 0`. The proof search uses exact real division and cancellation; no auxiliary theorem is
    called, so no result of another leaf or theorem supplies a step.
    """
    e, L = unknown("e"), unknown("L")
    with given(e > 0, L > 0):
        return show(e / L > 0) and show(L * (e / L) == e)


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """One exact instance of the two antecedents, checking they are satisfiable.

    With e = 6 and L = 3, the hypotheses e > 0 and L > 0 hold, the quotient 6 / 3 = 2 is above
    zero, and 3 * (6 / 3) = 6. This rests on no assumption.
    """
    return show(6 > 0) and show(3 > 0) and show(6 / 3 > 0) and show(3 * (6 / 3) == 6)


@main
def run():
    print("m2-g2377: divide by L and cancel; checked.")
