"""Micro-obligation g1514: the two far distances inherit the S1 bound.

Consumer CB-16 of child `m0-confinement-bound` (under parent M0, LEAF_B row
M0).  Ledger entry: the `gid = g1514` row of shard-1.json, extracted in
three_bodies/leaves/m1-extract-m0-confinement-bound.md (Group B, CB-16).

Exact hypotheses: d_ik <= g + R; d_jk <= g + R; R <= S1.
Exact conclusion: d_ik <= g + S1 and d_jk <= g + S1.
Single step: R <= S1 gives g + R <= g + S1; substitute.

Joins made by reading (no program checks them): none.  Every step is exact
linear arithmetic on the six real unknowns below: one translation step and
one substitution under `<=`.  No source is used, no float is used, and no
other leaf is composed in.  The three antecedents written in the `given`
are exactly those of the micro-implication; nothing else is assumed.
"""

from chemlean import *


@theorem
def the_offset_inherits_the_radius_bound():
    """The single named step: R <= S1 gives g + R <= g + S1.

    For all reals g, R, S1: adding the fixed g to both sides of R <= S1
    preserves the order.  This is the translation half of the obligation,
    stated on its own so the substitution below rests on a checked step.
    """
    g = unknown("g")
    R = unknown("R")
    S1 = unknown("S1")

    with given(R <= S1):
        return show(g + R <= g + S1)


@theorem
def the_two_far_distances_are_within_g_plus_S1():
    """The micro-obligation g1514, exactly.

    For all reals g, R, S1, d_ik, d_jk:

        d_ik <= g + R,  d_jk <= g + R,  R <= S1
        implies
        d_ik <= g + S1 and d_jk <= g + S1.

    From R <= S1 the translation step gives g + R <= g + S1; then
    d_ik <= g + R <= g + S1 and d_jk <= g + R <= g + S1 by transitivity of
    <=.  No sign, positivity or nondegeneracy condition is used: g, R, S1
    are arbitrary reals, so all sign cases are covered and none is dropped.
    """
    g = unknown("g")
    R = unknown("R")
    S1 = unknown("S1")
    d_ik = unknown("d_ik")
    d_jk = unknown("d_jk")

    with given(d_ik <= g + R, d_jk <= g + R, R <= S1):
        return show(d_ik <= g + S1) and show(d_jk <= g + S1)
