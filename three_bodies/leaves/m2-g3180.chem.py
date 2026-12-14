"""Leaf m2-g3180: the escape-threshold product stays below r.

Canonical micro-obligation g3180.  Consumers: P2-20 (child
`b4-p-parabolic-b2-computable-separation-equivalence`) and P2-10 (child P under parent Q).
Ledger entry: undefined; the exact text is carried below, not in a shard.

Exact hypotheses (all of them, and nothing else):

    u, r, f real;
    u > 0;
    u < r;
    f > 0;
    f <= 1/2.

Exact conclusion:

    u * f < r.

Single step: because u > 0 and f <= 1/2,

    u * f <= u/2 < u < r.

JOINS MADE BY READING: none.  Every step is exact algebra on the reals below.  No source is
used, no float is used, no other leaf is composed in, and no `sorry` is left.  The four
inequalities in the `given` are exactly the antecedents of the micro-implication; `u`, `r`
and `f` are plain real unknowns, so no positivity or nonvanishing is baked into a domain and
no other side condition is added.  The conclusion is not any single given: the givens bound
`f` by one half and `u` by `r`, but none of them mentions the product `u * f`.  No definite
integral (A06), no trigonometry (A15), no wave-integral composition and no float appears here.
"""

from chemlean import *

# Three plain real unknowns: the micro-obligation's "u, r, f real".
u = unknown("u")
r = unknown("r")
f = unknown("f")


@theorem
def g3180():
    """Under 0 < u < r and 0 < f <= 1/2, the product u*f is below r.

    Since f > 0, multiplying f <= 1/2 by u > 0 gives u*f <= u/2.  Since u > 0, u/2 < u.
    The hypothesis u < r closes the chain:

        u*f <= u/2 < u < r.

    Hence u*f < r.  This is the exact conclusion of g3180, for every real u, r, f meeting
    the four hypotheses.
    """
    with given(u > 0, u < r, f > 0, f <= 1 / 2):
        return show(u * f < r)
