"""Leaf m2-g2732: the growth of `r` is exactly the change of `omega`.

Consumers: H4 (micro-obligation H4-49) and h43-herman-normal-form (H43NF-02).

The micro-obligation g2732 is one real-number identity. With `w1, w2, n, g` real and
`r = w - n - g` at both ends, the increment of `r` is the increment of `w`:

    (w2 - n - g) - (w1 - n - g) = w2 - w1.

The single step is expand: the `- n` and `- g` in the first bracket cancel the `- n`
and `- g` in the second, leaving `w2 - w1`. This holds for every choice of the four
reals, so there is no case to split and none is dropped.

Joins made by reading (no program checks them): none. The program checks the whole
identity by exact rational algebra. No source is used, no float is used, and nothing
is composed with another leaf. Explicit antecedents are exactly the four real
unknowns; no positivity or other side condition is assumed, because the identity
needs none.
"""

from chemlean import *

# The four reals. Nothing else is assumed: the identity holds for every w1, w2, n, g.
w1 = unknown("w1")
w2 = unknown("w2")
n = unknown("n")
g = unknown("g")


@theorem
def the_growth_of_r_is_exactly_the_change_of_omega():
    """(w2 - n - g) - (w1 - n - g) = w2 - w1.

    Quantified over every w1, w2, n, g (all real, no side condition). Each bracket is
    r at one end, namely r = w - n - g. Expanding both brackets, the `- n` and `- g`
    terms cancel pairwise, so the difference is w2 - w1.
    """
    return show((w2 - n - g) - (w1 - n - g) == w2 - w1)


# The same identity with the two brackets named as the increments they stand for.
# This is a cross-check on the encoding, not a different claim.
@theorem
def the_named_increments_agree():
    """With r1 = w1 - n - g and r2 = w2 - n - g, r2 - r1 = w2 - w1."""
    r1 = w1 - n - g
    r2 = w2 - n - g
    return show(r2 - r1 == w2 - w1)
