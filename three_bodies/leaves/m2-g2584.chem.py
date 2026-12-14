"""Micro-obligation g2584: the two far distances are below S1 + a.

Consumer CB-18 of child `m0-confinement-bound` (under parent M0, LEAF_B row
M0).  Ledger entry: the `gid = g2584` row of shard-1.json, extracted in
three_bodies/leaves/m1-extract-m0-confinement-bound.md (Group B, CB-18).

Exact hypotheses: d_ik <= S1 + g; d_jk <= S1 + g; S1 + g < S1 + a.
Exact conclusion: d_ik < S1 + a and d_jk < S1 + a.
Single step: transitivity of <= then <.

Joins made by reading (no program checks them): none.  Every step is exact
order arithmetic on the five real unknowns below: a non-strict bound composed
with a strict one under a common right-hand term.  No source is used, no float
is used, and no other leaf is composed in.  The three antecedents written in
the `given` are exactly those of the micro-implication; nothing else is
assumed, and neither conclusion appears among the givens.
"""

from chemlean import *


@theorem
def a_non_strict_bound_below_a_strict_one_is_strict():
    """The single named step: d <= X and X < Y imply d < Y.

    For all reals d, X, Y: if d <= X and X < Y then d < Y.  This is
    transitivity of <= followed by <, stated on its own on three arbitrary
    reals so the conclusion below rests on a checked step rather than on a
    reading of the order.
    """
    d = unknown("d")
    X = unknown("X")
    Y = unknown("Y")

    with given(d <= X, X < Y):
        return show(d < Y)


@theorem
def g2584():
    """The micro-obligation g2584, exactly.

    For all reals S1, g, a, d_ik, d_jk:

        d_ik <= S1 + g,  d_jk <= S1 + g,  S1 + g < S1 + a
        implies
        d_ik < S1 + a and d_jk < S1 + a.

    The common middle term S1 + g sits between each distance and S1 + a: the
    distance is at most S1 + g, and S1 + g is strictly below S1 + a, so each
    distance is strictly below S1 + a by transitivity of <= then <.  No sign,
    positivity or nondegeneracy condition is used: S1, g, a, d_ik, d_jk are
    arbitrary reals, so all sign cases are covered and none is dropped.
    """
    S1 = unknown("S1")
    g = unknown("g")
    a = unknown("a")
    d_ik = unknown("d_ik")
    d_jk = unknown("d_jk")

    with given(d_ik <= S1 + g, d_jk <= S1 + g, S1 + g < S1 + a):
        return show(d_ik < S1 + a) and show(d_jk < S1 + a)
