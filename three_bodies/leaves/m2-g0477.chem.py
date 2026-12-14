"""Leaf m2-g0477: a turn-radius bound bounds every gap.

Micro-obligation g0477, consumer R-E12 under child R of parent B ("Safe and bounded"),
in three_bodies/leaves/m1-extract-r.md (row R-E12).  The ledger entry is undefined in the
shard; the exact row text is the one quoted in the .md beside this file.

The claim is pure order.  The quantities are lengths, so g, R, S, d_ij, d_ik, d_jk, c
are at least 0; the scalars P and e are positive.  With the six antecedents

    g <= P/e,  R <= S,  d_ij = g,  d_ik <= R + g,  d_jk <= R + g,  c = S + P/e

they give d_ij <= c, d_ik <= c, d_jk <= c.

The length domain is not smuggled in through a domain bound: it is listed as `given` in
each theorem and checked by chemlean exactly as the six antecedents are.  Only P and e
keep a domain bound (`above=0`, i.e. > 0), because the claim itself says P > 0 and e > 0
and e must be nonzero for the term P/e to be written.

Joins made by reading: none.  Every step is exact rational inequality reasoning on the
unknowns below.  No mathematical source is used, no float is used, no `sorry` is used.
"""

from chemlean import *

# The lengths carry no `above` bound: a non-strict >= 0 is what the claim says, and
# `above=0` would mean strict > 0 and drop the zero-length cases.  Their nonnegativity is
# listed in each theorem's `given`, so chemlean checks it rather than assuming it.
g = unknown("g", "m")  # the least gap
R = unknown("R", "m")  # a turn radius
S = unknown("S", "m")  # an upper bound on R
d_ij = unknown("d_ij", "m")
d_ik = unknown("d_ik", "m")
d_jk = unknown("d_jk", "m")
c = unknown("c", "m")
# P and e are positive by the claim.  e > 0 is also what lets P/e be written at all.
P = unknown("P", "kg^2", above=0)  # m1 m2 + m1 m3 + m2 m3
e = unknown("e", "kg^2 m^-1", above=0)  # -E


@theorem
def a_radius_bound_gives_a_diameter_bound():
    """The length domain plus the six antecedents give every gap <= c.

    Three order substitutions:
      d_ij = g <= P/e <= S + P/e = c        (using S >= 0),
      d_ik <= R + g <= S + P/e = c          (using R <= S and g <= P/e),
      d_jk <= R + g <= S + P/e = c.
    """
    with given(
        g >= 0,
        R >= 0,
        S >= 0,
        d_ij >= 0,
        d_ik >= 0,
        d_jk >= 0,
        c >= 0,
        g <= P / e,
        R <= S,
        d_ij == g,
        d_ik <= R + g,
        d_jk <= R + g,
        c == S + P / e,
    ):
        a1 = show(d_ij <= c)
        a2 = show(d_ik <= c)
        a3 = show(d_jk <= c)
    return a1 and a2 and a3


# The same three conclusions drawn one at a time, with exactly the same hypotheses each
# time, so each inequality is checked on its own.
@theorem
def the_nearest_gap_is_below_the_bound():
    """d_ij = g <= P/e <= S + P/e = c, from the full hypothesis set."""
    with given(
        g >= 0,
        R >= 0,
        S >= 0,
        d_ij >= 0,
        d_ik >= 0,
        d_jk >= 0,
        c >= 0,
        g <= P / e,
        R <= S,
        d_ij == g,
        d_ik <= R + g,
        d_jk <= R + g,
        c == S + P / e,
    ):
        return show(d_ij <= c)


@theorem
def the_two_far_gaps_are_below_the_bound():
    """d_ik, d_jk <= R + g <= S + P/e = c, from the full hypothesis set."""
    with given(
        g >= 0,
        R >= 0,
        S >= 0,
        d_ij >= 0,
        d_ik >= 0,
        d_jk >= 0,
        c >= 0,
        g <= P / e,
        R <= S,
        d_ij == g,
        d_ik <= R + g,
        d_jk <= R + g,
        c == S + P / e,
    ):
        return show(d_ik <= c) and show(d_jk <= c)
