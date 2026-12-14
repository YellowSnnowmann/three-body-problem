"""Micro-obligation g2199, ledger row H16-16 for consumer child h16-action-coordinate-identity
under parent H1. See m2-g2199.md.

The exact claim, from m1-extract-h16-action-coordinate-identity.md row H16-16 and from
shard-1.json at gid g2199:

    H: p > 0.
    C: p**6 / p**5 == p  and  p**7 / p**5 == p**2.
    Step: exponents: 6 - 5 = 1 and 7 - 5 = 2.

The single antecedent is `p > 0`, exactly as the ledger row states. Nothing else is assumed:
the divisibility of `p**5` is a consequence of `p > 0`, not an extra hypothesis, and neither
desired equality appears among the givens.

JOINS MADE BY READING: none. Both equalities are exact rational exponent arithmetic on one
unknown, carried out by the existing chemlean proof search (`show`) with no new rule. There is
no `sorry`, no hand join, no cited source, no integral (A06), no trigonometry (A15), no
wave-integral composition, and no float run. The theorems below do not call one another; the
final `g2199` restates the whole implication directly from the single given, so no result of
another leaf or theorem supplies a step.
"""

from chemlean import *


@theorem
def sixth_power_over_fifth_power_is_p():
    """p > 0 gives p**6 / p**5 == p.

    The exponent step 6 - 5 = 1, as a separately checked restatement. It is not called by
    `g2199`; it is an independent cross-check of the first conjunct.
    """
    p = unknown("p")
    with given(p > 0):
        return show(p**6 / p**5 == p)


@theorem
def seventh_power_over_fifth_power_is_p_squared():
    """p > 0 gives p**7 / p**5 == p**2.

    The exponent step 7 - 5 = 2, as a separately checked restatement. It is not called by
    `g2199`; it is an independent cross-check of the second conjunct.
    """
    p = unknown("p")
    with given(p > 0):
        return show(p**7 / p**5 == p**2)


@theorem
def g2199():
    """The full micro-implication: p > 0 gives p**6 / p**5 == p and p**7 / p**5 == p**2.

    Both conclusions are shown in one `given` block whose only hypothesis is `p > 0`. The
    proof search uses exact rational exponent arithmetic: 6 - 5 = 1 and 7 - 5 = 2.
    """
    p = unknown("p")
    with given(p > 0):
        return show(p**6 / p**5 == p) and show(p**7 / p**5 == p**2)


@main
def run():
    print("m2-g2199: exponent arithmetic for H16-16; checked.")
