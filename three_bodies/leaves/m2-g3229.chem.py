"""Canonical micro-obligation g3229 for consumer R7-E12.

Consumer: child r7-soft-exclusion-impossible (child of parent R).  Ledger:
undefined.  Row R7-E12 of
m1-extract-r7-soft-exclusion-impossible.md.

Exact hypotheses: integer N >= 1; S_{N+1} = S_N + 2^(-(N+1)); S_N = 1 - 2^(-N).
Exact conclusion: S_{N+1} = 1 - 2^(-(N+1)).
Single step: substitute S_N; use 2^(-N) - 2^(-(N+1)) = 2^(-(N+1)) from
2 * 2^(-(N+1)) = 2^(-N).

chemlean raises a name only to a whole-number power, so the two values of the
powers are carried as the real p and p/2:

    p    stands for 2^(-N),
    p/2  stands for 2^(-(N+1)).

Writing the second value as p/2 is the exponent law 2 * 2^(-(N+1)) = 2^(-N)
named in the single step.  It is a definition of the notation, not a further
hypothesis: the only `given`s in the main theorem are the three antecedents of
the obligation.

Joins made by reading (no program checks them): none.  Every step is exact
linear arithmetic on the unknowns below.  No source is used, no float is used,
no A06/A15 and no composition with another leaf.

What this program does not claim: it does not close the child
r7-soft-exclusion-impossible, and it makes no measure-theoretic or dynamical
claim.  It checks the one arithmetic step of row R7-E12 and nothing else.
"""

from chemlean import *

# N is the index of the obligation.  Whether N is a whole number is not used by
# the algebra, and chemlean has no whole-number type for an unknown, so the
# antecedent is carried as N >= 1 exactly as stated.  The identity below holds
# for every real N too, so no case of the integer antecedent is dropped.
N = unknown("N")

# p stands for 2^(-N).  No positivity is assumed: it is true for every real N,
# but it is not an antecedent of this micro-implication, and both the givens and
# the conclusion are equalities, so no sign is needed.
p = unknown("p")


@theorem
def the_exponent_law_in_the_notation():
    """2 * (p / 2) == p: the law 2 * 2^(-(N+1)) = 2^(-N) with p = 2^(-N).

    Exact arithmetic with no hypothesis.  It records what writing the second
    power as p / 2 means: multiplying it by 2 gives back the first power.
    """
    return show(2 * (p / 2) == p)


@theorem
def g3229_substitute_the_closed_form():
    """Under N >= 1, S_{N+1} = S_N + p/2 and S_N = 1 - p:  S_{N+1} = 1 - p/2.

    Substitute S_N = 1 - p into S_{N+1} = S_N + p/2.  Then
    1 - p + p/2 = 1 - p/2, which is exactly
    2^(-N) - 2^(-(N+1)) = 2^(-(N+1)).
    """
    S_N = unknown("S_N")
    S_next = unknown("S_next")
    with given(N >= 1, S_next == S_N + p / 2, S_N + p == 1):
        return show(S_next == 1 - p / 2)


# The same claim with the second power named q = p/2, so a reader sees the
# conclusion in the form 1 - q.  This is a cross-check on the encoding, not a
# different or weaker claim.
q = p / 2

S_N_ = unknown("S_N_")
S_next_ = unknown("S_next_")


@theorem
def g3229_with_the_second_power_named():
    """Under N >= 1, S_{N+1} = S_N + q and S_N = 1 - p:  S_{N+1} = 1 - q."""
    with given(N >= 1, S_next_ == S_N_ + q, S_N_ + p == 1):
        return show(S_next_ == 1 - q)
