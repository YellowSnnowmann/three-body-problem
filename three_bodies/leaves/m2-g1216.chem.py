"""Micro-obligation g1216 for consumer SH-06 (s1-escape-and-return-endpoint-hypotheses).

The exact claim:

    H: kappa > 0; d > 0; alo > 0; a >= alo; a2 > 0; a2 <= a + da; da >= 0.
    C: kappa * d^2 / a2 >= kappa * d^2 / a - kappa * d^2 * da / alo^2.
    Step: reciprocal monotonicity gives 1/a2 >= 1/(a + da);
          1/a - 1/(a + da) = da/(a*(a+da)) <= da/alo^2 since a >= alo and a+da >= alo;
          multiply by kappa*d^2 > 0.

JOINS MADE BY READING: none.  The whole claim is real arithmetic over positive denominators.
No flow, no join, no cited source, no integral (A06), no trigonometry (A15), no wave
composition, and no float is used.  No `sorry`.
"""

from chemlean import *


@theorem
def g1216_reciprocal_comparison():
    """The first half of the step: 1/a2 >= 1/(a + da).

    From a2 > 0, a2 <= a + da and da >= 0, the denominator a + da is positive and at least a2,
    so its reciprocal is at most that of a2.  The antecedents are exactly those of the
    micro-implication; kappa, d and alo do not enter this half.
    """
    kappa, d, alo, a, a2, da = (unknown(n) for n in ("kappa", "d", "alo", "a", "a2", "da"))
    with given(
        kappa > 0,
        d > 0,
        alo > 0,
        a >= alo,
        a2 > 0,
        a2 <= a + da,
        da >= 0,
    ):
        return show(1 / a2 >= 1 / (a + da))


@theorem
def g1216_reciprocal_difference_is_at_most_da_over_alo_squared():
    """The second half of the step: 1/a - 1/(a + da) <= da/alo^2.

    The reciprocal difference is da/(a (a + da)).  Since a >= alo > 0 and
    a + da >= a >= alo > 0, the product a (a + da) is at least alo^2, so with da >= 0 the
    quotient is at most da/alo^2.  The antecedents are exactly those of the micro-implication.
    """
    kappa, d, alo, a, a2, da = (unknown(n) for n in ("kappa", "d", "alo", "a", "a2", "da"))
    with given(
        kappa > 0,
        d > 0,
        alo > 0,
        a >= alo,
        a2 > 0,
        a2 <= a + da,
        da >= 0,
    ):
        return show(1 / a - 1 / (a + da) <= da / alo**2)


@theorem
def g1216_the_reciprocal_bound():
    """The micro-implication, from exactly its seven antecedents.

    With kappa > 0, d > 0, alo > 0, a >= alo, a2 > 0, a2 <= a + da and da >= 0:
    kappa d^2 / a2 >= kappa d^2 / a - kappa d^2 da / alo^2.

    No desired conclusion is assumed.  The two halves of the stated step are the theorems
    above; multiplying their difference bound through by kappa d^2 > 0 gives the claim.
    """
    kappa, d, alo, a, a2, da = (unknown(n) for n in ("kappa", "d", "alo", "a", "a2", "da"))
    with given(
        kappa > 0,
        d > 0,
        alo > 0,
        a >= alo,
        a2 > 0,
        a2 <= a + da,
        da >= 0,
    ):
        return show(
            kappa * d**2 / a2 >= kappa * d**2 / a - kappa * d**2 * da / alo**2,
            using=[
                g1216_reciprocal_comparison(),
                g1216_reciprocal_difference_is_at_most_da_over_alo_squared(),
            ],
        )
