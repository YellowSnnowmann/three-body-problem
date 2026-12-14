"""Micro-obligation g2535, ledger row T-M02 for consumer T-M02 (child T, parent D).

The exact claim (m1-extract-t.md, row T-M02):

    H: U finite;  n >= 1;  A_i, Q_i subset U;  A_i subset Q_i for every i = 1..n.
    C: (A_1 & ... & A_n) subset (Q_1 & ... & Q_n).
    Step: if x is in every A_i then x is in A_i subset Q_i for every i, hence x is in every Q_i.

How the claim is carried.  chemlean has no set type and no unbounded conjunction, so the claim is
carried pointwise, at an arbitrary point x of U, by membership indicators.  For component i write
a_i = 1 when x is in A_i and 0 otherwise, and q_i likewise for Q_i.  At that point

    A_i subset Q_i          is  a_i <= q_i,
    x in (A_1 & ... & A_n)  is  a_1 * ... * a_n = 1,
    x in (Q_1 & ... & Q_n)  is  q_1 * ... * q_n = 1,

and the conclusion for this x is a_1 * ... * a_n <= q_1 * ... * q_n.  The partial products are
built by induction on the number of components: P starts at 1 and takes the step P -> P * a, R
starts at 1 and takes the step R -> R * q.  `repeats` shows P <= R after any number of steps,
from the one componentwise step a <= q and the indicator bounds.

The bounds 0 <= a, q <= 1 (and the same for P, R) are what it means to be an indicator, not extra
hypotheses about the sets: a membership value is 0 or 1.  The only mathematical antecedent used
per component is a <= q, which is exactly A_i subset Q_i at the point x.

U need not be finite: the pointwise argument fixes an arbitrary x and counts nothing in U, so it
holds for every finite U (and for infinite ones too).  The micro-obligation's finiteness
hypothesis is therefore not weakened or replaced; it is simply not needed.  Likewise `repeats`
gives the invariant after any number of steps, so every n >= 1 is covered.

JOINS MADE BY READING: none.  Set extensionality (two sets are equal when they have the same
members) and the indicator encoding are the proof method, as in m2-g1207, not a join.  No A06
integral, no A15 trigonometry, no wave-integral composition, no cited source, no float, no
`sorry`.

The finite-universe theorem at the end is a check, not the proof: it walks every family of up to
four subset pairs over universes of up to three points.  The arbitrary-n proof is the `repeats`
theorem.
"""

from itertools import product

from chemlean import *

# At one point x of U: P is the indicator that x is in the partial A-intersection, R that it is
# in the partial Q-intersection, and a, q are the next component's membership indicators.
a, q = unknown("a"), unknown("q")
P, R = unknown("P"), unknown("R")


@theorem
def one_component_keeps_the_partial_intersections_ordered():
    """The single step, for the partial products P and R: from P <= R and a <= q, with all four
    numbers in [0, 1], the next partial products stay ordered, P * a <= R * q.

    This is exactly "x in A_i and A_i subset Q_i, so x in Q_i", component by component, written
    for membership indicators.  It also keeps the bounds 0 <= P * a and R * q <= 1 that the next
    step needs.
    """
    with given(P >= 0, P <= R, R <= 1, a >= 0, a <= q, q <= 1):
        return show(P * a >= 0) and show(P * a <= R * q) and show(R * q <= 1)


@theorem
def g2535_every_componentwise_inclusion_passes_to_the_finite_intersection():
    """T-M02: for every finite family of components, if A_i subset Q_i for every i = 1..n then
    (A_1 & ... & A_n) subset (Q_1 & ... & Q_n).

    At a point x, P is the indicator of x in A_1 & ... & A_k and R that of x in Q_1 & ... & Q_k.
    P and R start at 1 (the empty intersections are U), each step multiplies by the next
    indicators a and q, and `repeats` shows P <= R after any number of steps.  Every n >= 1 is
    one such number, so the conclusion holds for every n >= 1.

    Nothing about the desired conclusion is assumed: P <= R is the induction invariant, shown at
    the start and kept by one step.  The per-component hypothesis is the `each` fact a <= q,
    which is A_i subset Q_i at the point x; the other `each` and `keeps` bounds are the
    indicator laws.
    """
    return repeats(
        [(P, P * a), (R, R * q)],
        start=[(P, 1), (R, 1)],
        keeps=[P >= 0, P <= R, R <= 1],
        new=[a, q],
        each=[a >= 0, a <= q, q <= 1],
        example=[P == 1, R == 1, a == 0, q == 1],
    )


def _subsets(items):
    """Every subset of a finite tuple, as a list of frozensets (bit-mask enumeration)."""
    items = tuple(items)
    return [
        frozenset(items[i] for i in range(len(items)) if mask >> i & 1)
        for mask in range(1 << len(items))
    ]


def _intersection(sets):
    """The intersection of a finite list of sets; the empty intersection is the universe."""
    out = None
    for one in sets:
        out = one if out is None else out & one
    return frozenset() if out is None else out


@theorem
def the_claim_holds_on_every_small_finite_universe():
    """A check, not the proof: over a universe of 0 to 3 points, every ordered family of 1 to 4
    subset pairs (A_i, Q_i) with A_i subset Q_i has (intersection A_i) subset
    (intersection Q_i).

    The loop visits every such family.  It confirms that no finite trace of the claim is
    missing; it cannot replace the `repeats` theorem, which ranges over every n and every point
    of an arbitrary U.
    """
    for size in range(4):
        universe = frozenset(range(size))
        subsets = _subsets(universe)
        pairs = [(a_set, q_set) for a_set in subsets for q_set in subsets if a_set <= q_set]
        for n in range(1, 5):
            for family in product(pairs, repeat=n):
                a_meet = _intersection([a_set for a_set, _ in family])
                q_meet = _intersection([q_set for _, q_set in family])
                if not a_meet <= q_meet:
                    return False
    return True
