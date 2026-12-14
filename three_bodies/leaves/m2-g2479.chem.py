"""Micro-obligation g2479 for H23-E15 (see m2-g2479.md).

Consumer H23-E15 of child `h23-outer-eccentricity-drift`.  The ledger text is the entry
`gid = g2479` in shard-1.json:

  hypothesis: Omega != 1
  conclusion: 1/(1 - Omega) = 1 + Omega + Omega^2/(1 - Omega)
  step: combine over 1 - Omega: (1 - Omega)(1 + Omega) + Omega^2 = 1 - Omega^2 + Omega^2 = 1

The hypothesis Omega != 1 is exactly the one antecedent.  It makes 1 - Omega nonzero, so the
quotient 1/(1 - Omega) is defined; the equality is then the polynomial identity
(1 - Omega)(1 + Omega) + Omega^2 = 1 expressed with the common denominator 1 - Omega.

Joins made by reading (no program checks them): none.  Every step is exact rational algebra on
the single real unknown Omega: one polynomial identity and one split over the nonzero
denominator.  No source is used, no float is used, there is no definite integral (A06), no
trigonometry (A15), no wave-integral composition and no composition dependency.  No `sorry`.
"""

from chemlean import *


@theorem
def the_combined_numerator_is_one():
    """(1 - Omega)(1 + Omega) + Omega^2 = 1, for every real Omega.

    This is the numerator that appears when the right side is put over the common denominator
    1 - Omega.  Expanding, (1 - Omega)(1 + Omega) = 1 - Omega^2, and adding Omega^2 gives 1.
    It is an identity, so it needs no hypothesis.
    """
    Omega = unknown("Omega")
    return show((1 - Omega) * (1 + Omega) + Omega**2 == 1)


@theorem
def g2479_split_of_one_over_one_minus_Omega():
    """With Omega != 1: 1/(1 - Omega) = 1 + Omega + Omega^2/(1 - Omega).

    The micro-obligation g2479, under exactly its antecedent.  Omega != 1 makes 1 - Omega
    nonzero, so the quotient on the left is defined.  Putting the right side over
    1 - Omega gives numerator (1 - Omega)(1 + Omega) + Omega^2, which is 1 by
    `the_combined_numerator_is_one`; so the right side is 1/(1 - Omega) too.
    """
    Omega = unknown("Omega")
    with given(Omega != 1):
        return show(
            1 / (1 - Omega) == 1 + Omega + Omega**2 / (1 - Omega),
            using=[the_combined_numerator_is_one],
        )
