"""Leaf m2-g2680: the SH-01 J identity for the escape-and-return endpoints.

Consumer: SH-01 (parent S1, LEAF_B.md row S1, "An admitted exterior launch").
Ledger entry: undefined.

The micro-obligation g2680, exactly:

  Hypotheses: scalars kappa, a, d, e with a != 0, and
              J = kappa*a*(1 - e^2) - kappa*d*(2 - d/a).
  Conclusion: J*a = kappa*(a*(1 - e) - d)*(a*(1 + e) - d).

The single step: multiply out J*a, use a*(d/a) = d, collect to
kappa*((a - d)^2 - a^2*e^2), then factor as a difference of squares.

Joins made by reading (no program checks them): none.  Every step is exact
rational algebra on the unknowns below.  No source is used, no float is used,
no `sorry` stands in for a step, and nothing is composed with another leaf.
There is no A06 integral, no A15 trigonometry, and no wave-integral
dependency.  The one given, a != 0, is exactly the antecedent that makes d/a
defined; it is not the desired conclusion.
"""

from chemlean import *

# The four scalars of the micro-implication, with no domain beyond a != 0.
kappa = unknown("kappa")
a = unknown("a")
d = unknown("d")
e = unknown("e")


@theorem
def the_J_identity():
    """J*a = kappa*(a*(1-e)-d)*(a*(1+e)-d), for a != 0 and J as stated.

    Multiplying out J*a gives
        kappa*a^2*(1 - e^2) - kappa*a*d*(2 - d/a).
    The step a*(d/a) = d, which uses a != 0, turns the second term into
        -2*kappa*a*d + kappa*d^2, so the sum collects to
        kappa*(a^2 - 2*a*d + d^2 - a^2*e^2) = kappa*((a-d)^2 - a^2*e^2).
    The difference of squares (a-d)^2 - (a*e)^2 factors as
        (a*(1-e) - d)*(a*(1+e) - d),
    and multiplying by kappa gives the conclusion.
    """
    with given(a != 0):
        J = kappa * a * (1 - e**2) - kappa * d * (2 - d / a)
        return show(J * a == kappa * (a * (1 - e) - d) * (a * (1 + e) - d))


@theorem
def the_J_identity_through_the_two_named_forms():
    """The same implication, checked in the two stages the step names.

    First J*a is collected to kappa*((a-d)^2 - a^2*e^2); then that is
    factored as a difference of squares.  This is a cross-check on the
    single-step theorem, not a different or weaker claim: both stages are
    stated over exactly the same one antecedent, a != 0.
    """
    with given(a != 0):
        J = kappa * a * (1 - e**2) - kappa * d * (2 - d / a)
        return show(J * a == kappa * ((a - d) ** 2 - a**2 * e**2)) and show(
            kappa * ((a - d) ** 2 - a**2 * e**2) == kappa * (a * (1 - e) - d) * (a * (1 + e) - d)
        )
