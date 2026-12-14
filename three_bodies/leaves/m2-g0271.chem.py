"""Micro-obligation g0271 for SH-04 (see m2-g0271.md).

The task, stated exactly:

  Hypotheses: kappa > 0, a > 0, e >= 0, e < 1, d > 0, d <= a;
              J = kappa*a*(1 - e^2) - kappa*d*(2 - d/a);  J >= 0.
  Conclusion: a*(1 - e) - d >= J / (2*kappa).

Single step: apply SH-02 (the `d <= a` pericentre branch) to obtain
A = a*(1 - e) - d >= 0, then apply SH-03 (the exact identity
2*kappa*A - J = kappa*A*(A + 2*d)/a, whose right side is >= 0 because
A >= 0, d > 0, a > 0 and kappa > 0).

This file is self-contained: SH-02, SH-03 and the J identity (SH-01) are
re-proved here as lemmas in the same program.  Nothing is imported or
composed from another leaf.

Joins made by reading (no program checks them): none.  Every step is exact
rational algebra and order arithmetic on the unknowns below.  No source is
used, no float is used, no `sorry` stands in for a step, and there is no
A06 integral, A15 trigonometry, wave-integral composition or hidden desired
conclusion in the hypotheses.
"""

from chemlean import *


@theorem
def threshold_identity():
    """SH-01: with a > 0 and J as above, J*a = kappa*(a*(1-e)-d)*(a*(1+e)-d).

    Multiplying out J*a and using a*(d/a) = d collects the right side to
    kappa*((a-d)^2 - a^2*e^2), which is the product of the two stated factors.
    """
    kappa, a, d, e = [unknown(n) for n in ("kappa", "a", "d", "e")]
    with given(a > 0):
        J = kappa * a * (1 - e**2) - kappa * d * (2 - d / a)
        return show(J * a == kappa * (a * (1 - e) - d) * (a * (1 + e) - d))


@theorem
def pericentre_branch():
    """SH-02: from J >= 0 and d <= a, a*(1-e) - d >= 0.

    Multiplying J >= 0 by a > 0 gives J*a >= 0.  By threshold_identity
    J*a = kappa*A*(a*(1+e)-d) with A = a*(1-e)-d.  The factor
    a*(1+e)-d >= a-d >= 0 because e >= 0 and d <= a, and kappa > 0; hence
    the remaining factor A is >= 0.
    """
    kappa, a, d, e = [unknown(n) for n in ("kappa", "a", "d", "e")]
    with given(a > 0, kappa > 0, e >= 0, d <= a, d > 0):
        J = kappa * a * (1 - e**2) - kappa * d * (2 - d / a)
        with given(J >= 0):
            return show(
                a * (1 - e) >= d, using=[J * a == kappa * (a * (1 - e) - d) * (a * (1 + e) - d)]
            )


@theorem
def margin_from_J_given_pericentre():
    """SH-03: with A = a*(1-e)-d >= 0 and e < 1, A >= J/(2*kappa).

    The exact identity 2*kappa*A - J = kappa*A*(A + 2*d)/a holds.  Its right
    side is >= 0 because kappa > 0, a > 0, A >= 0 and A + 2*d >= 2*d > 0.
    Dividing 2*kappa*A - J >= 0 by 2*kappa > 0 gives A >= J/(2*kappa).
    """
    kappa, a, d, e = [unknown(n) for n in ("kappa", "a", "d", "e")]
    with given(a > 0, kappa > 0, e >= 0, e < 1, d > 0, a * (1 - e) - d >= 0):
        J = kappa * a * (1 - e**2) - kappa * d * (2 - d / a)
        A = a * (1 - e) - d
        return show(2 * kappa * A - J == kappa * A * (A + 2 * d) / a) and show(
            A >= J / (2 * kappa)  # noqa: SIM300  (the claim is stated as asked)
        )


@theorem
def g0271_pericentre_margin_from_J():
    """The micro-obligation g0271: the exact antecedents imply A >= J/(2*kappa).

    Apply SH-02 to get A >= 0, then SH-03.  The hypotheses are exactly the
    micro-implication's: kappa > 0, a > 0, e >= 0, e < 1, d > 0, d <= a,
    J defined as above, and J >= 0.
    """
    kappa, a, d, e = [unknown(n) for n in ("kappa", "a", "d", "e")]
    with given(a > 0, kappa > 0, e >= 0, e < 1, d > 0, d <= a):
        J = kappa * a * (1 - e**2) - kappa * d * (2 - d / a)
        A = a * (1 - e) - d
        with given(J >= 0):
            # A >= 0 is the conclusion of `pericentre_branch` (SH-02) above, and
            # the identity is the one proved in `margin_from_J_given_pericentre`
            # (SH-03).  `using` names those checked facts for this final step; it
            # adds no new hypothesis, and the evidence below lists only the
            # micro-implication's own antecedents.
            return show(
                A >= J / (2 * kappa),  # noqa: SIM300  (the claim is stated as asked)
                using=[
                    A >= 0,
                    2 * kappa * A - J == kappa * A * (A + 2 * d) / a,
                ],
            )
