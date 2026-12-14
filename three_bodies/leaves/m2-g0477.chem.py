"""Leaf m2-g0477: a turn-radius bound bounds every gap.

Micro-obligation g0477, consumer R-E12 under child R of parent B ("Safe and bounded"),
in three_bodies/leaves/m1-extract-r.md (row R-E12).  The ledger entry is undefined in the
shard; the exact row text is the one quoted in the .md beside this file.

The claim is pure order.  With lengths g, R, S, d_ij, d_ik, d_jk, c and the positive
quantities P, e, the six antecedents

    g <= P/e,  R <= S,  d_ij = g,  d_ik <= R + g,  d_jk <= R + g,  c = S + P/e

give d_ij <= c, d_ik <= c, d_jk <= c.

Joins made by reading (no program checks them): J-nonneg.  Every named quantity is a
length, so g, R, S, d_ij, d_ik, d_jk, c >= 0; in particular S >= 0 is what makes
P/e <= S + P/e.  This is carried in the domains (`above=0`), exactly as in the route
theorem named below; it is the meaning of a distance, a radius and an upper bound.
Nothing else is read.  Every step is exact rational inequality reasoning on the
unknowns below.  No mathematical source is used, no float is used.
"""

from chemlean import *

# The quantities are lengths (>= 0) and the two positive scalars P, e.  Encoding
# them in the domains is the meaning of a distance, a radius, a gap and the
# positive scalar P/e; it is exactly the encoding of the cited route theorem
# `a_radius_bound_gives_a_diameter_bound` in
# three_bodies/leaves/b4-s1-excursions-k3-turn-margin.chem.py.  Nothing else is assumed.
g = unknown("g", "m", above=0)  # the least gap
R = unknown("R", "m", above=0)  # a turn radius
S = unknown("S", "m", above=0)  # an upper bound on R
d_ij = unknown("d_ij", "m", above=0)
d_ik = unknown("d_ik", "m", above=0)
d_jk = unknown("d_jk", "m", above=0)
c = unknown("c", "m", above=0)
P = unknown("P", "kg^2", above=0)  # m1 m2 + m1 m3 + m2 m3
e = unknown("e", "kg^2 m^-1", above=0)  # -E


@theorem
def a_radius_bound_gives_a_diameter_bound():
    """g <= P/e, R <= S, d_ij = g, d_ik, d_jk <= R + g, c = S + P/e give every gap <= c.

    Three order substitutions:
      d_ij = g <= P/e <= S + P/e = c        (using S >= 0),
      d_ik <= R + g <= S + P/e = c          (using R <= S and g <= P/e),
      d_jk <= R + g <= S + P/e = c.
    """
    with given(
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


# The same three conclusions drawn one at a time, with exactly the same six
# antecedents each time, so each inequality is checked on its own.
@theorem
def the_nearest_gap_is_below_the_bound():
    """d_ij = g <= P/e <= S + P/e = c, from the full antecedent set."""
    with given(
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
    """d_ik, d_jk <= R + g <= S + P/e = c, from the full antecedent set."""
    with given(
        g <= P / e,
        R <= S,
        d_ij == g,
        d_ik <= R + g,
        d_jk <= R + g,
        c == S + P / e,
    ):
        return show(d_ik <= c) and show(d_jk <= c)
