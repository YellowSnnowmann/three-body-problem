"""Leaf m2-g3237: from d_ij = g, g < a and S1 > 0, conclude d_ij < S1 + a.

Canonical micro-obligation g3237, consumer
{"child": "m0-confinement-bound (under parent M0)", "id": "CB-19"}.
Ledger: OMITTED-LEDGER: exact text in shard-1.json at gid g3237.

Exact hypotheses: d_ij = g; g < a; S1 > 0.
Exact conclusion: d_ij < S1 + a.
Single step: g < a < a + S1 = S1 + a.

Joins made by reading (no program checks them): none.  Every step is exact order
arithmetic over the four real unknowns `d_ij`, `g`, `a` and `S1`.  The equality
`d_ij = g` is substituted; `g < a` is the middle link of the chain; `S1 > 0` is
exactly what makes `a < a + S1` strict; and `a + S1 = S1 + a` is commutativity of
addition.  There is no flow, no join, no cited source, no integral (A06), no
trigonometry (A15) and no wave-integral composition.  No float is used: the four
quantities are symbolic and every step is exact.  The antecedents are exactly those
of the micro-implication, and the desired conclusion `d_ij < S1 + a` is not among
the givens.
"""

from chemlean import *

d_ij = unknown("d_ij")
g = unknown("g")
a = unknown("a")
S1 = unknown("S1")


@theorem
def the_equality_moves_d_ij_to_g():
    """d_ij = g, g < a give d_ij < a."""
    with given(d_ij == g, g < a):
        return show(d_ij < a)


@theorem
def the_positive_step_puts_a_below_its_sum_with_s1():
    """S1 > 0 gives a < a + S1, and a + S1 = S1 + a."""
    with given(S1 > 0):
        return show(a < a + S1) and show(a + S1 == S1 + a)


@theorem
def g3237():
    """d_ij = g, g < a, S1 > 0 give d_ij < S1 + a.

    The chain is g < a < a + S1 = S1 + a, with d_ij = g at the left end.  The
    middle link is strict because S1 > 0.  This is the exact conclusion of g3237.
    """
    with given(d_ij == g, g < a, S1 > 0):
        return show(
            d_ij < S1 + a,
            using=[
                the_equality_moves_d_ij_to_g,
                the_positive_step_puts_a_below_its_sum_with_s1,
            ],
        )
