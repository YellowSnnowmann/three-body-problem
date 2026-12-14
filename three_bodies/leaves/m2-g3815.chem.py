"""Leaf m2-g3815: the return endpoint is past the departure point.

Canonical micro-obligation g3815, consumer SH-12
(child `s1-escape-and-return-endpoint-hypotheses`, parent S1, LEAF_B row S1).
Ledger entry: undefined; nothing here is drawn from a ledger row.

Exact hypotheses: m > 0; p >= d + m; r >= p.
Exact conclusion: r > d.
Single step: chain r >= p >= d + m > d.

The three antecedents written in the `given` are exactly those of the
micro-implication: `m > 0`, `p >= d + m`, and `r >= p`.  Nothing else is
assumed, and the conclusion `r > d` is not among the givens.

Joins made by reading (no program checks them): none.  Every step is exact
order arithmetic on the four real unknowns below.  No source is used, no float
is used, and no other leaf is composed in.  In particular there is no use of
A06, A15, any wave-composition dependency, or any hand join.
"""

from chemlean import *


@theorem
def the_return_endpoint_reaches_the_shifted_departure():
    """Given r >= p and p >= d + m, then r >= d + m.

    This is the first two links of the chain, joined by transitivity of `>=`.
    The middle quantity is `p`.  All three antecedents are carried in the
    `given` exactly as stated, even though `m > 0` is not needed for this link.
    """
    m = unknown("m")
    p = unknown("p")
    d = unknown("d")
    r = unknown("r")

    with given(m > 0, p >= d + m, r >= p):
        return show(r >= d + m)


@theorem
def the_shifted_departure_is_past_the_departure():
    """Given m > 0, then d + m > d.

    The last link of the chain.  It holds for every real `d` and `m` with
    `m > 0`; no case is split off and none is dropped.
    """
    m = unknown("m_")
    d = unknown("d_")

    with given(m > 0):
        return show(d + m > d)


@theorem
def g3815_the_return_endpoint_is_past_the_departure():
    """Given m > 0, p >= d + m and r >= p, then r > d.

    The single step of the obligation: `r >= p` and `p >= d + m` give
    `r >= d + m` by transitivity, and `m > 0` gives `d + m > d`, so
    `r >= d + m > d` and hence `r > d`.  It holds for every choice of the four
    reals under these bounds; no case is split off and none is dropped.
    """
    m = unknown("m__")
    p = unknown("p__")
    d = unknown("d__")
    r = unknown("r__")

    with given(m > 0, p >= d + m, r >= p):
        return show(r > d, using=[r >= d + m, d + m > d])
