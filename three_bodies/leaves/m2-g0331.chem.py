"""Leaf m2-g0331: the spin bound `s^2 >= 210` (with `s > 0`) gives `s > 14`.

Canonical micro-obligation g0331, consumer H43H-06 of
`h43-herman-hypotheses-and-separation` (a child of parent H43).
Ledger entry: OMITTED-LEDGER, exact text in shard-1.json at gid g0331.

Exact hypotheses: s > 0; s^2 >= 210.
Exact conclusion: s > 14.
Single step: if s <= 14 then s^2 <= 196 < 210, a contradiction; equivalently 14^2 = 196 < 210.

Joins made by reading (no program checks them): none.  Every step is exact rational
arithmetic on the real unknown `s` below.  No source is used, no float is used, and no other
leaf is composed in.  The two antecedents are exactly those of the micro-implication:
`s > 0` sits in the domain of `s`, and `s^2 >= 210` sits in the `given`.  Nothing else is
assumed.  The `if s <= 14` is the case split of the single step, not an extra antecedent.
"""

from chemlean import *

s = unknown("s", above=0)


@theorem
def fourteen_squared_is_below_210():
    """14^2 = 196 < 210, the number in the single step."""
    return show(14**2 < 210)


@theorem
def s_squared_at_most_196_when_s_at_most_14():
    """With s >= 0 (its domain) and s <= 14: s^2 <= 196.

    Squaring keeps the order on non-negative reals: 0 <= s <= 14 gives s*s <= 14*14.
    """
    with given(s <= 14):
        return show(s**2 <= 196)


@theorem
def g0331():
    """s > 0, s^2 >= 210  ==>  s > 14.

    Suppose s <= 14.  With s > 0, squaring keeps the order, so s^2 <= 196.  But 196 < 210
    and s^2 >= 210, a contradiction.  Hence s > 14.  This is the exact conclusion of g0331.
    """
    with given(s**2 >= 210):
        if s <= 14:
            return show(s > 14, using=[s_squared_at_most_196_when_s_at_most_14])
        return show(s > 14)
