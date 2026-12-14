"""Micro-obligation g2538 for consumer T1-03 (child T1, see m2-g2538.md).

Canonical micro-obligation g2538, serving child T1 (its ledger row T1-03).  Exact hypotheses,
exactly those of the micro-implication:

    for all i,  A_i subset Q_i              (format soundness, sigma)
    (cap_i Q_i) subset GOOD[k]             (the assembly, alpha)

Exact conclusion:

    (cap_i A_i) subset GOOD[k]             (soundness S+)

Single step: transitivity of subset, cap_i A_i subset cap_i Q_i subset GOOD[k].

How the claim is carried.  chemlean has no set type and no quantifier.  As in the accepted
pure-set leaves m2-g1066 (row T1-02) and m2-g1200 (row T1-14), membership at an arbitrary
point x is carried by its indicator: iS is 1 when x is in S and 0 otherwise, and the Boolean
law iS * (1 - iS) == 0 is what it means for iS to be an indicator of a set.  At the point x
write

    a_i = [x in A_i],  q_i = [x in Q_i],  g = [x in GOOD[k]],   each in {0, 1}.

For a finite index set the indicator of an intersection is the product of the members'
indicators, so with

    pa = a_1 a_2 ... a_n       the indicator of x in cap_i A_i,
    pq = q_1 q_2 ... q_n       the indicator of x in cap_i Q_i,

the two antecedents read

    sigma:  a_i <= q_i for every i      (A_i subset Q_i at x)
    alpha:  pq * (1 - g) == 0           (cap_i Q_i subset GOOD[k] at x),

and the conclusion reads

    S+:     pa * (1 - g) == 0           (cap_i A_i subset GOOD[k] at x).

The single step, written as the induction `repeats` checks.  The products start at pa = pq = 1
(the empty intersection is the whole space).  Each step appends one index i: pa becomes
pa * a_i and pq becomes pq * q_i, where a_i and q_i are fresh indicators, arbitrary at each
step, and the per-index hypothesis is a_i <= q_i.  The program keeps the single polynomial

    I:  pa * (1 - g) * (1 - pq) == 0,

together with the indicator laws and nonnegativity of the running products.  I is exactly the
*failure indicator* of the micro-implication at x: on indicators it is 1 only when pa = 1,
g = 0 and pq = 0, i.e. exactly when alpha holds (pq * (1 - g) == 0) and the conclusion fails
(pa * (1 - g) != 0).  It is maintained by the per-index step alone, with no use of alpha: if
q_i = 1 the factor (1 - pq) is unchanged and pa only shrinks; if q_i = 0 then a_i = 0 by
a_i <= q_i, so pa becomes 0.  The kept claim I = 0 after any number of indices therefore says
that no point and no finite family make alpha true and the conclusion false.  That is the
micro-implication.  The empty family is the start: pa = pq = 1, so 1 - pq = 0 and I holds.

The index set is finite: the consumer T1's composites have finitely many components, and the
row itself calls T1-02 "finite intersection monotonicity".  The induction covers every finite
I, including the empty one.  The literal infinite-index reading is not encoded, because
chemlean has no quantifier over an unbounded index set; it is not claimed.

Every case, and where it is checked.  The induction ranges over every finite family and every
real indicator tuple, so every assignment of sets at every point is covered.  Three further
theorems write the logic down explicitly and are computed by the program, not joined by
reading: `the_invariant_marks_the_failure_of_the_implication` shows both directions between
I = 1 and the failure case; `alpha_and_the_invariant_give_the_conclusion` is the direct
transitivity step; `sigma_is_load_bearing` is a control showing the per-index hypothesis
cannot be dropped.  A finite check walks every family of at most three ordered pairs of
subsets of a three-point universe; it corroborates the induction and cannot replace it.

Joins made by reading (no program checks them): none beyond the indicator encoding of set
membership, the product form of a finite intersection indicator, the reading of a Boolean
product as an intersection, and the pointwise reading of `subset`.  Those are the meaning of
the hypotheses and the conclusion, not extra mathematical steps.  No `sorry`, no float, no
cited source, no A06 (definite integral), no A15 (trigonometry), no wave-integral composition,
and no other leaf is called.  No desired conclusion is hidden in a given: the per-index
hypothesis is only `a <= q`, and `pa * (1 - g) == 0` is never assumed.
"""

from chemlean import *

# The fixed indicator of the arbitrary point x in GOOD[k].
g = unknown("g")
# The running product indicators for cap_i A_i and cap_i Q_i over the indices seen so far.
pa = unknown("pa")
pq = unknown("pq")
# The fresh indicators of the next index's A_i and Q_i.
a = unknown("a")
q = unknown("q")


# ================================================================================================
# 1. Indicator sign facts.
# ================================================================================================
# The Boolean law i * (1 - i) == 0 is the encoding of "i is the indicator of a set".  An
# indicator is 0 or 1, so it is nonnegative and at most one; the induction uses both halves.


@theorem
def an_indicator_is_not_below_zero():
    """Under the indicator law i * (1 - i) == 0, the indicator satisfies 0 <= i.

    Expanding gives i = i * i, a square, which is never below zero.
    """
    i = unknown("i")
    with given(i * (1 - i) == 0):
        return show(i >= 0)


@theorem
def an_indicator_is_at_most_one():
    """Under the indicator law i * (1 - i) == 0, the indicator satisfies i <= 1.

    From i * (1 - i) = 0 and i >= 0, the value i can only be 0 or 1, so it is at most one.
    """
    i = unknown("i")
    with given(i * (1 - i) == 0):
        return show(i <= 1)


# ================================================================================================
# 2. The maintained invariant is the failure indicator of the micro-implication.
# ================================================================================================


@theorem
def a_nonnegative_below_an_indicator_is_zero_off_it():
    """a <= q, with a and q indicators and a >= 0, gives a * (1 - q) == 0.

    If a = 1 then a <= q forces q = 1; in polynomial form a * q >= a * a = a and a <= q give
    a * q = a, so a * (1 - q) = 0.  This is the per-index fact that the step's case q = 0
    makes a = 0.
    """
    with given(a * (1 - a) == 0, q * (1 - q) == 0, a <= q, a >= 0, q >= 0):
        return show(a * (1 - q) == 0)


@theorem
def the_next_invariant_vanishes():
    """One step of the maintained invariant.

    Given I = pa * (1 - g) * (1 - pq) == 0 and the per-index fact a * (1 - q) == 0, the next
    invariant pa * a * (1 - g) * (1 - pq * q) is zero.  Indeed
    (1 - pq * q) = (1 - pq) + pq * (1 - q), so the next expression is
    a * I + pa * pq * (1 - g) * a * (1 - q), and both terms vanish.
    """
    with given(pa * (1 - g) * (1 - pq) == 0, a * (1 - q) == 0):
        return show(pa * a * (1 - g) * (1 - pq * q) == 0)


@theorem
def a_product_of_indicators_one_means_each_one():
    """If pa and 1 - g are indicators and pa * (1 - g) == 1, then pa == 1 and g == 0.

    The factors are at most one and not below zero, so a product of one forces each factor to
    be one.
    """
    with given(pa * (1 - pa) == 0, g * (1 - g) == 0, pa * (1 - g) == 1):
        left = show(pa == 1)
        right = show(g == 0)
    return left and right


@theorem
def the_invariant_is_an_indicator():
    """I = pa * (1 - g) * (1 - pq) is 0 or 1 when pa, pq and g are indicators.

    A product of indicators is again an indicator, so I * (1 - I) == 0.  This is what lets
    "I = 0" mean "the failure case does not happen", once Section 2 identifies I = 1 with the
    failure case.
    """
    with given(pa * (1 - pa) == 0, pq * (1 - pq) == 0, g * (1 - g) == 0):
        total = pa * (1 - g) * (1 - pq)
        return show(total * (1 - total) == 0)


@theorem
def the_invariant_marks_the_failure_of_the_implication():
    """I = 1 exactly when alpha holds and the conclusion fails, on indicators.

    I = pa * (1 - g) * (1 - pq) is a product of indicators, hence 0 or 1.  The failure of
    "alpha implies S+" at x is: alpha holds (pq * (1 - g) == 0) and S+ fails
    (pa * (1 - g) != 0).  On indicators S+ fails exactly when pa = 1 and g = 0, and then alpha
    holds exactly when pq = 0.  So the failure case is pa = 1, g = 0, pq = 0, which is exactly
    I = 1.  Both directions are shown by the search below.
    """
    with given(
        pa * (1 - pa) == 0,
        pq * (1 - pq) == 0,
        g * (1 - g) == 0,
        pa * (1 - g) * (1 - pq) == 1,
    ):
        failure = show(pa * (1 - g) != 0) and show(pq * (1 - g) == 0)
    with given(
        pa * (1 - pa) == 0,
        pq * (1 - pq) == 0,
        g * (1 - g) == 0,
        pa * (1 - g) != 0,
        pq * (1 - g) == 0,
    ):
        marker = show(
            pa * (1 - g) * (1 - pq) == 1,
            using=[
                pa * (1 - g) == 1,
                pa == 1,
                g == 0,
                pq == 0,
            ],
        )
    return failure and marker


@theorem
def alpha_and_the_invariant_give_the_conclusion():
    """The direct transitivity step: alpha and I = 0 give S+.

    alpha is pq * (1 - g) == 0 (cap_i Q_i subset GOOD[k]); I is
    pa * (1 - g) * (1 - pq) == 0 (no point is in every A_i, outside GOOD[k], and in no Q_i).
    Then pa * (1 - g) = pa * (1 - g) * pq + pa * (1 - g) * (1 - pq) = pa * alpha + 0 = 0.
    This is cap_i A_i subset cap_i Q_i subset GOOD[k] at x, with the middle inclusion supplied
    by sigma through the invariant.
    """
    with given(
        pq * (1 - g) == 0,
        pa * (1 - g) * (1 - pq) == 0,
        pa * (1 - pa) == 0,
        pq * (1 - pq) == 0,
        g * (1 - g) == 0,
    ):
        return show(pa * (1 - g) == 0)


# ================================================================================================
# 3. The induction over every finite index family.
# ================================================================================================


@theorem
def g2538():
    """g2538 (row T1-03): for every finite family, sigma and alpha give S+.

    At an arbitrary point x: pa and pq are the product indicators of cap_i A_i and cap_i Q_i.
    The induction `repeats` appends one index at each step, with fresh indicators a and q and
    the per-index hypothesis a <= q (sigma at that index).  It keeps I = pa * (1 - g) *
    (1 - pq) == 0, the indicator laws of pa and pq, and their nonnegativity.  I is true at the
    start (pq = 1) and is kept by every step, so it holds after any finite number of indices.

    I = 0 after the full family is exactly the micro-implication at x: Section 2 shows I = 1
    is the failure case "alpha holds and the conclusion fails", so I = 0 is "alpha implies S+".
    Because x is arbitrary, this is the set inclusion for every point.  No case is dropped:
    the start covers the empty family, each step covers every next index, and the induction
    covers every finite family.  The conclusion is not among the givens: the only per-index
    given is a <= q, and alpha is never assumed, because I is the implication itself.
    """
    with given(g * (1 - g) == 0):
        return repeats(
            [(pa, pa * a), (pq, pq * q)],
            start=[(pa, 1), (pq, 1)],
            keeps=[
                pa * (1 - g) * (1 - pq) == 0,
                pa * (1 - pa) == 0,
                pq * (1 - pq) == 0,
                pa >= 0,
                pq >= 0,
            ],
            new=[a, q],
            using=[
                a_nonnegative_below_an_indicator_is_zero_off_it,
            ],
            each=[
                a * (1 - a) == 0,
                q * (1 - q) == 0,
                a <= q,
                a >= 0,
                q >= 0,
            ],
            example=[pa == 1, pq == 1, a == 1, q == 1, g == 1],
        )


# ================================================================================================
# 4. Controls: the per-index hypothesis sigma is load bearing.
# ================================================================================================


@theorem
def sigma_is_load_bearing():
    """Without a <= q the invariant can fail.

    Take the single index with a = 1, q = 0 and g = 0: both are indicators, but a <= q fails.
    Then pa = a = 1, pq = q = 0 and I = 1 * 1 * 1 = 1, so the failure marker is on.  So the
    per-index hypothesis A_i subset Q_i is used, not decorative.
    """
    return (
        1 * (1 - 1) == 0
        and 0 * (1 - 0) == 0
        and 0 * (1 - 0) == 0  # g = 0 is an indicator
        and not (1 <= 0)
        and 1 * (1 - 0) * (1 - 0) == 1
    )


@theorem
def alpha_is_load_bearing():
    """Without alpha the conclusion can fail even when sigma holds.

    Take the single index with a = q = 1 and g = 0: both are indicators and sigma holds
    (1 <= 1), but alpha fails (pq * (1 - g) = 1) and the conclusion fails
    (pa * (1 - g) = 1).  So the assembly hypothesis (cap_i Q_i) subset GOOD[k] is used.
    """
    return (
        1 * (1 - 1) == 0
        and 1 * (1 - 1) == 0
        and 0 * (1 - 0) == 0  # g = 0 is an indicator
        and 1 <= 1
        and 1 * (1 - 0) != 0
        and 1 * (1 - 0) != 0
    )


# ================================================================================================
# 5. A finite check, not the proof.
# ================================================================================================
# The induction ranges over every real indicator tuple; this loop only walks families of at
# most three ordered pairs of subsets of a three-point universe.  It corroborates the
# induction and cannot replace it.


@theorem
def every_small_family_meets_the_micro_implication():
    """Every family of at most three pairs A_i subset Q_i over a three-point universe.

    For each family and each good set, if cap_i Q_i is inside the good set then cap_i A_i is
    inside it.  The check walks 27 admissible pairs and families of size 0, 1, 2 and 3, and
    every one of the eight good sets: no antecedent configuration has a failing conclusion.
    """
    universe = frozenset(range(3))
    subsets = tuple(frozenset(i for i in universe if (mask >> i) & 1) for mask in range(1 << 3))
    pairs = tuple((a_set, q_set) for a_set in subsets for q_set in subsets if a_set <= q_set)
    goods = subsets
    families = [()]
    seen = 0
    for size in range(4):
        if size:
            families = [(*family, pair) for family in families for pair in pairs]
        for family in families:
            seen += 1
            inter_a, inter_q = universe, universe
            for a_set, q_set in family:
                inter_a &= a_set
                inter_q &= q_set
            for good in goods:
                if inter_q <= good and not inter_a <= good:
                    return False
    return seen == 1 + 27 + 729 + 19683


# Prints:
#
#     g2538 checked
#
@main
def show_it():
    print("g2538 checked")
