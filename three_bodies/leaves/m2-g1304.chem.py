"""Micro-obligation g1304 for child h43-herman-hypotheses-and-separation (consumer H43H-13).

Canonical micro-obligation g1304, serving the child h43-herman-hypotheses-and-separation
(a leaf under parent H43 in LEAF_B.md).  Ledger: OMITTED-LEDGER, exact text in shard-1.json
at gid g1304; the hypotheses, conclusion and single step below are its text.

Exact hypotheses:
  * B >= 0,
  * -B <= b,
  * b <= B,
  * T > c.
Exact conclusion: T + b > c - B.
Single step: b >= -B; add to T > c.

This file checks only that scalar step.  It says nothing about the separation of the ends
or any other geometric or dynamical fact of H43; those are the child's own obligations.

Joins made by reading (no program checks them): none.  Every step is exact rational
arithmetic on the four unknowns below.  No source is used, no float is used, no other leaf
is composed in, and no A06/A15/composition dependency is used.  The four antecedents in the
`given` are exactly those of the micro-implication; nothing else is assumed.
"""

from chemlean import *


@theorem
def adding_the_lower_end_bound_is_the_single_step():
    """With no assumption: (T + b) - (c - B) = (T - c) + (b + B).

    This is the algebra of "add b >= -B to T > c": the gap on the left is the sum of the
    gap T - c and the nonnegative quantity b + B.
    """
    T = unknown("T")
    c = unknown("c")
    b = unknown("b")
    B = unknown("B")
    return show((T + b) - (c - B) == (T - c) + (b + B))


@theorem
def g1304():
    """B >= 0, -B <= b, b <= B, T > c  ==>  T + b > c - B.

    From -B <= b we have b + B >= 0, and T > c gives T - c > 0.  Their sum is positive:
    (T - c) + (b + B) > 0, and by the identity above this is (T + b) - (c - B), so
    T + b > c - B.  This is the exact conclusion of g1304.  It holds for every choice of
    the four reals under these bounds; no case is split off and none is dropped.
    """
    T = unknown("T")
    c = unknown("c")
    b = unknown("b")
    B = unknown("B")
    with given(B >= 0, -B <= b, b <= B, T > c):  # noqa: SIM300 (chemlean needs the unknown on the left)
        return show(T + b > c - B)


@theorem
def g1304_in_domains():
    """The same implication with the lower bounds carried as domains.

    A cross-check on the encoding, not a different or weaker claim.  `B` is declared
    `above=0`, so `B >= 0` lives in its domain; `-B <= b` cannot be a domain and stays in
    the `given` together with `b <= B` and `T > c`.  The conclusion and the remaining
    antecedents are unchanged.
    """
    T_ = unknown("T_")
    c_ = unknown("c_")
    b_ = unknown("b_")
    B_ = unknown("B_", above=0)
    with given(-B_ <= b_, b_ <= B_, T_ > c_):  # noqa: SIM300 (chemlean needs the unknown on the left)
        return show(T_ + b_ > c_ - B_)
