"""Micro-obligation g3528 for H41C-14 (h41-averaged-closeness-c8, leaf serving H41 under H4).

The exact claim of row H41C-14 of
m1-extract-h41-averaged-closeness-c8.md, and nothing else:

    p > 0, p <= 1; n = 37, kappa = 6   ==>   p^31 * p^-3 = p^28  and  p^28 <= 1.

Joins made by reading: none. This file has no sorry, no hand join, no cited source, no A06 or A15
route, no wave-integral composition, no float, and no hidden desired conclusion. The antecedents
are exactly p > 0 and p <= 1; n = 37 and kappa = 6 are the numbers that name the exponent
31 = n - kappa = 37 - 6, not assumptions. A float run is not used.
"""

from chemlean import *


@theorem
def g3528_the_lemma_a_entry_is_at_most_one():
    """H41C-14: with n = 37, so 31 = n - kappa = 37 - 6, the Lemma A entry eps p^-3 is at most 1.

    31 - 3 = 28, and division by p^3 > 0 is cancellation, so p^31 * p^-3 = p^28. Since
    0 < p <= 1, the higher power is no larger: p^28 <= 1.
    """
    p = unknown("p")
    with given(p > 0, p <= 1):
        return show(p**31 * p**-3 == p**28) and show(p**28 <= 1)
