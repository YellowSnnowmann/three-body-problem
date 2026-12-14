"""Micro-obligation g2517: a lower bound on R is transported to a lower bound on (c/K) S.

Consumer H71-E05 under child `H71` (row H71-E05 of
three_bodies/leaves/m1-extract-h71.md, read).  The omitted-ledger entry is `gid = g2517` in
shard-1.json; its exact text is carried by the task that built this leaf:

  hypotheses: R >= c/p^2;  c > 0;  p > 0;  p^2 * S <= K;  K > 0;  S > 0
  conclusion: R >= (c/K) * S
  step: p^2 S <= K gives 1/p^2 >= S/K; multiply by c > 0 and chain with R >= c/p^2

`R, c, p, S, K` are real scalars.  The antecedent `p^2 S <= K`, divided by the positive
`p^2` and `K`, is `S/K <= 1/p^2`; multiplying by `c > 0` gives `c S/K <= c/p^2`; and
`R >= c/p^2` finishes the chain `R >= c/p^2 >= (c/K) S`.  Every division below is by a
positive quantity named in a `given` in scope, so no case with a zero denominator arises.

Joins made by reading (no program checks them): none.  Every step is exact rational
arithmetic over the five real unknowns.  No source is used, no float is used, there is no
definite integral (A06), no trigonometry (A15), no wave-integral composition, no dependency
on another leaf or a composition rule, and no `sorry`.
"""

from fractions import Fraction as Q

from chemlean import *

# --- The first half of the single step: dividing p^2 S <= K by the positives p^2 and K ------


@theorem
def the_reciprocal_bound():
    """p > 0, S > 0, K > 0 and p^2 S <= K imply 1/p^2 >= S/K.

    Divide `p^2 S <= K` by `p^2 > 0`:  `S <= K/p^2`.  Divide that by `K > 0`:
    `S/K <= 1/p^2`.  Both denominators are positive by the hypotheses, so no division by
    zero occurs and no case is excluded.  `S > 0` is carried exactly as stated; it is not
    needed for the direction of the inequality but is part of the micro-implication and is
    kept.
    """
    p = unknown("p")
    S = unknown("S")
    K = unknown("K")
    with given(p > 0, S > 0, K > 0, p * p * S <= K):
        return show(1 / (p * p) >= S / K)


# --- The micro-obligation itself: multiply by c > 0 and chain with R >= c/p^2 ----------------


@theorem
def g2517():
    """R >= c/p^2, c > 0, p > 0, p^2 S <= K, K > 0, S > 0 imply R >= (c/K) S.

    The six givens are exactly the antecedents of the micro-implication.  The inner
    `with given` states `R >= c/p^2` after `p > 0` is in scope, so `c/p^2` is a division by
    a positive quantity; likewise `(c/K) S` divides by the positive `K`.  From
    `1/p^2 >= S/K` and `c > 0`, multiplication gives `c/p^2 >= c S/K = (c/K) S`, and
    `R >= c/p^2` chains to `R >= (c/K) S`.
    """
    R = unknown("R")
    c = unknown("c")
    p = unknown("p")
    S = unknown("S")
    K = unknown("K")
    with given(c > 0, p > 0, p * p * S <= K, K > 0, S > 0):  # noqa: SIM117
        # The inner `given` is a separate statement so `c / (p * p)` is written only after
        # `p > 0` is in scope; a combined `with` would evaluate it before any given holds.
        with given(R >= c / (p * p)):  # noqa: SIM300
            return show(R >= (c / K) * S)  # noqa: SIM300


# --- Non-vacuity: an exact rational instance at the boundary --------------------------------
#
# p = 2, p^2 = 4, S = 1, K = 4, c = 2, R = 1/2.  Then R = c/p^2 exactly and p^2 S = K
# exactly, so this is the equality (tight) case of every comparison.

p0, S0, K0, c0, R0 = Q(2), Q(1), Q(4), Q(2), Q(1, 2)


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """p=2, S=1, K=4, c=2, R=1/2 satisfy all six hypotheses and the conclusion, with equality."""
    return (
        R0 >= c0 / (p0 * p0)  # noqa: SIM300 (the obligation's direction)
        and c0 > 0
        and p0 > 0
        and p0 * p0 * S0 <= K0
        and K0 > 0
        and S0 > 0
        and R0 >= (c0 / K0) * S0  # noqa: SIM300 (the obligation's direction)
    )


@main
def show_it():
    print("g2517 checked")
