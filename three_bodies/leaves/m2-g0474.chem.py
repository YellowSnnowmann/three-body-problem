"""Micro-obligation g0474 for consumer P2-08 (see m2-g0474.md).

The task: with e >= 0, abs(Delta - A) <= e and A > e, show that phi = A - e satisfies

    phi > 0    and    Delta >= phi.

The single step is phi = A - e > 0 from A > e, and Delta >= A - e = phi from the absolute-value
bound abs(Delta - A) <= e, which says Delta - A >= -e, hence Delta >= A - e.

This is Step C of the decidable-separation direction of the leaf
`b4-p-parabolic-b2-computable-separation-equivalence` (consumer P2-08), where the search value
phi = |A_n| - 2^-n must be positive and no larger than |Delta|.

Joins made by reading: none. The whole claim is order arithmetic over the reals with the absolute
value, which chemlean proves with its own rules. There is no flow, no normal form, no remainder
estimate, no cited source, no hand join, no integral (A06), no trigonometry (A15) and no wave
composition. No float run is used; every step is exact.
"""

from chemlean import *


@theorem
def the_separation_value_taken_from_a_search_is_positive_and_below_delta():
    """With e >= 0, abs(Delta - A) <= e and A > e: phi = A - e has phi > 0 and Delta >= phi.

    The exact antecedents are the three of the micro-implication. The absolute-value bound
    abs(Delta - A) <= e gives Delta - A >= -e, so Delta >= A - e. The positivity comes from
    A > e, and phi is defined as A - e; it is not an extra hypothesis.
    """
    d, a, e = (unknown(name) for name in ("Delta", "A", "e"))
    with given(e >= 0, abs(d - a) <= e, a > e):
        phi = a - e
        return show(phi > 0) and show(d >= phi)
