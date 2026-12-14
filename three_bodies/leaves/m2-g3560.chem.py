"""Micro-obligation g3560 for consumers P2-06/P2-07 (see m2-g3560.md).

The task: with phi > 0, abs(Delta - A) <= phi/3 and Delta >= phi, show

    A >= 2*phi/3    and    2*phi/3 > phi/2.

The single step is: abs(Delta - A) <= phi/3 gives Delta - A <= phi/3, so
A >= Delta - phi/3; with Delta >= phi, A >= phi - phi/3 = 2*phi/3; and
2*phi/3 > phi/2 because phi > 0.

This is the positive-threshold scalar step of the certification at the escape threshold in the
consumer leaf `b4-p-parabolic-b2-computable-separation-equivalence` (node P2): the search value
phi is positive, the approximate threshold A is within phi/3 of the true threshold Delta, and
the true threshold is at least phi, so A clears phi/2 and the decision "not in Z_sec" is
correct.  The same statement is the theorem
`the_threshold_half_phi_separates_zero_from_phi_when_error_is_a_third` inside that leaf.

Joins made by reading (no program checks them): none.  The whole claim is order arithmetic over
the reals with the absolute value, which chemlean proves from its own rules.  abs(t) is
chemlean's non-negative square root of t**2, not a source's function.  There is no flow, no
normal form, no remainder estimate, no cited source, no hand join, no integral (A06), no
trigonometry (A15) and no wave composition.  No float run is used; every step is exact.
"""

from chemlean import *

# Exactly the antecedents of the micro-implication: phi, Delta and A are real unknowns, with
# nothing assumed about them here.  The antecedents appear only inside `given`.
phi, Delta, A = (unknown(name) for name in ("phi", "Delta", "A"))


@theorem
def the_error_bound_puts_A_at_least_the_threshold_minus_a_third_of_phi():
    """Under abs(Delta - A) <= phi/3: A >= Delta - phi/3.

    The absolute value bounds the difference from both sides, so Delta - A <= phi/3; moving
    A and phi/3 across gives the conclusion.  This is the one-sided reading of abs.
    """
    with given(abs(Delta - A) <= phi / 3):
        return show(A >= Delta - phi / 3)  # noqa: SIM300 (the step is a lower bound on A)


@theorem
def a_threshold_at_least_phi_puts_A_above_two_thirds_of_phi():
    """Under A >= Delta - phi/3 and Delta >= phi: A >= 2*phi/3.

    Chain the two lower bounds: A >= Delta - phi/3 >= phi - phi/3 = 2*phi/3.  The middle
    equality is exact real arithmetic.
    """
    with given(A >= Delta - phi / 3, Delta >= phi):  # noqa: SIM300 (lower bound on A)
        return show(A >= 2 * phi / 3)  # noqa: SIM300 (the step is a lower bound on A)


@theorem
def a_positive_phi_puts_two_thirds_above_a_half():
    """Under phi > 0: 2*phi/3 > phi/2.

    Multiply both sides by 6/phi, which is positive: 4 > 3.  This is exact arithmetic in the
    reals and holds for every positive phi.
    """
    with given(phi > 0):
        return show(2 * phi / 3 > phi / 2)


@theorem
def g3560():
    """The micro-obligation under its exact antecedents: A >= 2*phi/3 and 2*phi/3 > phi/2.

    The first conjunct chains the one-sided error bound with Delta >= phi; the second is the
    positive-phi ordering.  Both are shown above, and the antecedents are exactly the three of
    the micro-implication, with nothing added.
    """
    with given(phi > 0, abs(Delta - A) <= phi / 3, Delta >= phi):
        return show(A >= 2 * phi / 3) and show(2 * phi / 3 > phi / 2)  # noqa: SIM300
