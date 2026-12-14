"""Micro-obligation g1066 for consumer T1 (row T1-02 of m1-extract-t1.md).

Exact hypotheses:  for all i in I, A_i is inside Q_i.
Exact conclusion:  the intersection of the A_i is inside the intersection of the Q_i.
Single step: element chase.  A point x in the left is in every A_i, hence in every Q_i.

How the claim is carried.  chemlean has no set type and no quantifier.  As in the accepted
pure-set leaves m2-g0952, m2-g3202 and m2-g3942, membership at a point x is carried by its
indicator: iS is 1 when x is in S and 0 otherwise, and the Boolean law iS * (1 - iS) = 0 is
what it means for iS to be an indicator of a set.  At a fixed point x write

    a_i = [x in A_i],   q_i = [x in Q_i],   both in {0, 1}.

For a finite index set the indicator of the intersection is the product of the members'
indicators, so

    x in cap_i A_i   is   pa = a_1 a_2 ... a_n = 1,
    x in cap_i Q_i   is   pq = q_1 q_2 ... q_n = 1,

and the inclusion `cap_i A_i is inside cap_i Q_i` is the polynomial statement

    pa * (1 - pq) = 0,

which says: not (pa = 1 and pq = 0), i.e. no point lies in every A_i and in no Q_i.  The
row T1-02 itself calls this "finite intersection monotonicity", and the consumer T1 has
finitely many components, so the index set I is finite; the induction below covers every
finite I, including the empty one.

The single step, written as the induction `repeats` checks.  The products start at
pa = pq = 1 (the empty intersection is the whole space).  Each step appends one index i:
pa becomes pa * a_i and pq becomes pq * q_i, where a_i and q_i are fresh indicators, arbitrary
at each step, and the per-index hypothesis is a_i <= q_i.  The program keeps

    pa * (1 - pq) = 0,   pa <= pq,
    pa * (1 - pa) = 0,   pq * (1 - pq) = 0,   pa >= 0,   pq >= 0.

The first is exactly the inclusion for the indices seen so far; the second is the same
statement in the order form the polynomial step uses; the rest say the running products are
again indicators, hence nonnegative.  All are kept by every step, so they hold after any
number of indices.  This is the element chase: at every appended index the pair (a_i, q_i)
satisfies a_i <= q_i, and the product cannot be 1 on the A side and 0 on the Q side.  The
nonnegative parts are not extra assumptions about the sets: an indicator is 0 or 1, so it is
nonnegative, and they are stated because the polynomial step uses them.

The per-index step is also proved on its own (`the_element_chase_at_one_index`): from a_i = 1
and a_i <= q_i, q_i = 1.  The two-component case is proved as T1-01
(`the_two_component_instance`).  A concrete finite check walks every family of at most three
ordered pairs of subsets of a three-point universe.

Joins made by reading: none beyond the indicator encoding of a set at a point, the product
form of a finite intersection indicator (the same definition m2-g3942 uses for union and
intersection), and the fact that the row's "for all i in I" is over the finite index set
that the row itself and the consumer's composites use.  The literal infinite-index reading
is not encoded: chemlean has no quantifier over an unbounded index set, and it is not
claimed.  No flow, no normal form, no cited source, no A06 integral, no A15 trigonometry,
no wave-integral composition, and no float.  No `sorry` is used.  No desired conclusion is
hidden in a given: the per-index hypothesis is only a_i <= q_i, and the kept product claim
is different from it and is shown by induction.
"""

from chemlean import *

# Running products of the A-indicators and the Q-indicators, and the next pair of indicators.
pa = unknown("pa")
pq = unknown("pq")
a = unknown("a")
q = unknown("q")


@theorem
def the_element_chase_at_one_index():
    """At one index: a = 1 and a <= q give q = 1.

    a and q are indicators of one set each at the point x.  `a = 1` is `x in A_i`, the given
    `a <= q` is `A_i is inside Q_i` at x, and `q = 1` is `x in Q_i`.  This is the innermost
    move of the element chase, with the indicator laws of both sets stated.
    """
    with given(a * (1 - a) == 0, q * (1 - q) == 0, a <= q, a == 1):
        return show(q == 1)


@theorem
def the_two_component_instance():
    """T1-01: a1 <= q1 and a2 <= q2 give a1 a2 * (1 - q1 q2) = 0.

    This is `A_1 cap A_2 is inside Q_1 cap Q_2` at the point x.  The left indicator is
    a1 * a2 and the right indicator is q1 * q2; the claim says the left is never 1 while the
    right is 0.  It is the two-component instance of T1-02, proved directly so the instance
    is visible on its own.
    """
    a1, a2, q1, q2 = (unknown(name) for name in ("a1", "a2", "q1", "q2"))
    with given(
        a1 * (1 - a1) == 0,
        q1 * (1 - q1) == 0,
        a2 * (1 - a2) == 0,
        q2 * (1 - q2) == 0,
        a1 <= q1,
        a2 <= q2,
    ):
        return show(a1 * a2 * (1 - q1 * q2) == 0)


@theorem
def g1066_finite_intersection_monotonicity():
    """For every finite index set, if A_i is inside Q_i for every i then cap A_i is inside cap Q_i.

    The proof is the induction `repeats` checks.  The products pa and pq start at 1 for the
    empty family.  Each step appends one index, replacing pa by pa * a and pq by pq * q, where
    a and q are fresh indicators and the per-index hypothesis is a <= q.  The kept claims are

        pa * (1 - pq) = 0   (the inclusion so far),
        pa <= pq            (the same, in the order form the step uses),
        pa * (1 - pa) = 0   (pa is an indicator),
        pq * (1 - pq) = 0   (pq is an indicator),
        pa >= 0, pq >= 0    (indicators are nonnegative).

    Each is true at the start and kept by every step, so each holds after any finite number of
    indices.  The first is the exact conclusion in product form: no point is in every A_i and
    in no Q_i.  The index set may be empty; then both products are 1 and the claim is vacuous.
    No case is dropped and the conclusion is not among the givens.
    """
    return repeats(
        [(pa, pa * a), (pq, pq * q)],
        start=[(pa, 1), (pq, 1)],
        keeps=[
            pa * (1 - pq) == 0,
            pa <= pq,
            pa * (1 - pa) == 0,
            pq * (1 - pq) == 0,
            pa >= 0,
            pq >= 0,
        ],
        new=[a, q],
        each=[
            a * (1 - a) == 0,
            q * (1 - q) == 0,
            a <= q,
            a >= 0,
            q >= 0,
        ],
        example=[pa == 1, pq == 1, a == 1, q == 1],
    )


@theorem
def dropping_the_per_index_inclusion_breaks_the_step():
    """Control: the per-index hypothesis a <= q is load bearing.

    With a = 1 and q = 0 both are indicators and a = 1 holds, but a <= q fails and
    a * (1 - q) = 1, so the inclusion fails at this index.  Without a <= q the step is false.
    """
    return 1 * (1 - 1) == 0 and 0 * (1 - 0) == 0 and 1 > 0 and 1 * (1 - 0) != 0


@theorem
def every_small_family_meets_the_claim():
    """A check, not the proof: every family of at most three pairs A_i inside Q_i over a
    three-point universe has cap A_i inside cap Q_i.

    Each pair (A, Q) is an ordered pair of subsets of {0, 1, 2} with A inside Q.  The check
    walks 1 + 27 + 729 + 19683 = 20440 families of size 0, 1, 2 and 3, computes both
    intersections as sets, and confirms the inclusion.  A finite universe cannot replace the
    induction above, which covers every finite index set; this loop only confirms that no
    finite trace of the statement is missing, including the empty family.
    """
    universe = frozenset(range(3))
    subsets = tuple(frozenset(i for i in universe if (mask >> i) & 1) for mask in range(1 << 3))
    pairs = tuple((a_set, q_set) for a_set in subsets for q_set in subsets if a_set <= q_set)
    families = [()]
    seen = 0
    for size in range(4):
        if size:
            families = [(*family, pair) for family in families for pair in pairs]
        for family in families:
            seen += 1
            inter_a = universe
            inter_q = universe
            for a_set, q_set in family:
                inter_a &= a_set
                inter_q &= q_set
            if not inter_a <= inter_q:
                return False
    return seen == 1 + 27 + 729 + 19683


# Prints:
#
#     g1066 checked
#
@main
def show_it():
    print("g1066 checked")
