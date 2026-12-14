"""Leaf m2-g2581: `g e <= P` and `a e > P`, with `e > 0`, give `g < a`.

Canonical micro-obligation g2581, consumers CB-10 of
`m0-confinement-bound` (under parent M0) and M0-E7 of `M0`.
Ledger entry: OMITTED-LEDGER, exact text in shard-1.json at gid g2581.

Exact hypotheses: g e <= P; a e > P; e > 0.
Exact conclusion: g < a.
Single step: g e <= P < a e, so g e < a e; divide by e > 0.

Joins made by reading (no program checks them): none.  Every step is exact rational
arithmetic on the real unknowns below.  No source is used, no float is used, and no other
leaf is composed in.  The three antecedents are exactly those of the micro-implication:
`e > 0`, and `g e <= P`, `a e > P` sit together in the `given`.  Nothing else is assumed.
The desired conclusion `g < a` is not among the givens.
"""

from chemlean import *

g, a, P, e = (unknown(name) for name in ["g", "a", "P", "e"])


@theorem
def the_cross_bound_is_strict():
    """g e <= P and a e > P together give g e < a e.

    The chain is g e <= P < a e; a value at most P and a value above P are strictly
    ordered, so the two cross products are strictly ordered.
    """
    with given(g * e <= P, a * e > P):
        return show(g * e < a * e)


@theorem
def dividing_by_a_positive_keeps_the_strict_order():
    """With e > 0 and g e < a e, the factors satisfy g < a.

    The difference (g - a) e is negative while e is positive, so the other factor g - a is
    negative; equivalently dividing g e < a e by the positive number e keeps the order.
    """
    with given(e > 0, g * e < a * e):
        return show(g < a)


@theorem
def g2581():
    """g e <= P, a e > P, e > 0  ==>  g < a.

    By the first auxiliary, g e <= P < a e gives g e < a e.  Dividing that strict
    inequality by the positive number e keeps its direction, so g < a.  This is the exact
    conclusion of g2581.
    """
    with given(e > 0, g * e <= P, a * e > P):
        return show(
            g < a,
            using=[
                the_cross_bound_is_strict,
                dividing_by_a_positive_keeps_the_strict_order,
            ],
        )
