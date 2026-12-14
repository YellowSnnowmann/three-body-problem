"""Micro-obligation g2030 for consumer B4A2-01 (see m2-g2030.md).

Consumer child: `b4-m1-margin-a2-margin-iff-bounded-diameter` (group m1-margin).
Ledger entry: undefined. Extraction row: B4A2-01.

Exact hypotheses: none.

Exact conclusion:

    1/2 - 32/343 - 2/343 = 275/686,
    1 + 2/343 = 345/343,
    275/686 > 0.

Single step: evaluate the three rational expressions over a common denominator and compare.
343 = 7^3, and 686 = 2 * 343, so 686 is a common denominator for 1/2, 32/343 and 2/343.
Over that denominator the first difference has numerator 343 - 64 - 4 = 275, the second sum
has numerator 343 + 2 = 345, and both results are compared with 0.

There are no antecedents: the three claims are closed facts of exact rational arithmetic.
Nothing here is assumed, and no unknown is introduced. Joins made by reading (no program
checks them): none. There is no cited source, no integral (A06), no trigonometry (A15), no
composition with another leaf, and no float; every number is an exact fraction.
"""

from chemlean import *

# No antecedents: no `unknown` and no `given`. The three claims are closed rational
# equalities and one order fact, checked directly by chemlean's exact arithmetic.


@theorem
def the_denominator_is_seven_cubed():
    """343 = 7^3, the power of seven carried by the two correction terms."""
    return show(7**3 == 343)


@theorem
def the_common_denominator_is_686():
    """686 = 2 * 343, so 686 is a common denominator for 1/2, 32/343 and 2/343."""
    return show(2 * 343 == 686)


@theorem
def the_terms_over_the_common_denominator():
    """Over 686 the three terms are 1/2 = 343/686, 32/343 = 64/686 and 2/343 = 4/686."""
    return show(1 / 2 == 343 / 686) and show(32 / 343 == 64 / 686) and show(2 / 343 == 4 / 686)


@theorem
def the_difference_evaluates_to_275_over_686():
    """1/2 - 32/343 - 2/343 = 275/686: over 686 the numerator is 343 - 64 - 4 = 275."""
    return show(343 - 64 - 4 == 275) and show(1 / 2 - 32 / 343 - 2 / 343 == 275 / 686)


@theorem
def the_sum_evaluates_to_345_over_343():
    """1 + 2/343 = 345/343: over 343 the numerator is 343 + 2 = 345."""
    return show(1 == 343 / 343) and show(1 + 2 / 343 == 345 / 343)


@theorem
def the_difference_is_positive():
    """275/686 > 0: a positive numerator over a positive denominator."""
    return show(275 > 0) and show(686 > 0) and show(275 / 686 > 0)
