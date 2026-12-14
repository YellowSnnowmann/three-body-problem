"""Micro-obligation g3800 for consumer T1-01 (child T1, under parent T).

Exact hypotheses: A_1 subset Q_1; A_2 subset Q_2.
Exact conclusion: A_1 cap A_2 subset Q_1 cap Q_2.
Single step: x in A_1 cap A_2 gives x in A_1 subset Q_1 and x in A_2 subset Q_2, hence
x in Q_1 cap Q_2.

Ledger.  The task names the ledger entry "undefined".  The consumer's own extraction,
three_bodies/leaves/m1-extract-t1.md, carries row T1-01 with exactly this wording (section 1,
first eligible obligation after T1-00), marked CHECKABLE as the two-component instance of
T1-02.  This file serves that row; nothing is invented or moved.

How the claim is carried.  chemlean has no set type and no quantifier, so a set S at a point x
is carried by its indicator iS(x) in {0, 1}: 1 if x is in S, 0 otherwise.  The Boolean law
iS * (1 - iS) == 0 is what it means for iS to be the indicator of a set; it is the encoding of
"set", not an extra hypothesis about A_1, A_2, Q_1 or Q_2.  At one arbitrary point x write

    iA1 = [x in A_1],   iQ1 = [x in Q_1],   iA2 = [x in A_2],   iQ2 = [x in Q_2],

all in {0, 1}.  Then

    A_1 subset Q_1        at x is   iA1 <= iQ1,
    A_2 subset Q_2        at x is   iA2 <= iQ2,
    x in A_1 cap A_2      is       iA1 * iA2 == 1,
    x in Q_1 cap Q_2      is       iQ1 * iQ2 == 1,
    A_1 cap A_2 subset Q_1 cap Q_2  at x is   iA1 * iA2 <= iQ1 * iQ2.

The product is the indicator of the intersection (both factors are 1 exactly when x is in both
sets).  A subset statement is the pointwise inequality at every x; the theorems below prove its
instance at one arbitrary x, which is the meaning of a universal statement and the step the
obligation names.  No desired conclusion sits in the givens: the inequality
iA1 * iA2 <= iQ1 * iQ2 is not assumed; it is derived from the two inclusion inequalities and
the indicator laws.

What this program checks, exactly:
  * `the_pointwise_subset_statement`: the whole conclusion pointwise.  For every point x of
    arbitrary sets A_1, A_2, Q_1, Q_2 whose indicators satisfy the two inclusions, the
    intersection indicator of A_1 cap A_2 is at most that of Q_1 cap Q_2.
  * `the_single_step_in_membership_form`: the named single step.  For a point x known to lie
    in A_1 and in A_2 (so in A_1 cap A_2), the two inclusions transfer it into Q_1 and into Q_2,
    and the program shows both memberships and membership in Q_1 cap Q_2.
  * `every_boolean_pattern_holds`: the sixteen Boolean patterns for (iA1, iQ1, iA2, iQ2), with
    the nine that satisfy both inclusions checked one by one.
  * `every_finite_universe_case_holds`: a check, not the proof.  Every A_1 subset Q_1 and
    A_2 subset Q_2 among the subsets of a four-point universe, 6,561 ordered pairs of pairs,
    with A_1 cap A_2 subset Q_1 cap Q_2 verified by actual set intersection.
  * `dropping_the_first_inclusion_breaks_it`, `dropping_the_second_inclusion_breaks_it`:
    controls showing each inclusion is load bearing.

What this program does NOT claim:
  * No `sorry`, no cited source, no A06 definite integral, no A15 trigonometry, no wave-integral
    composition, no float, and no other leaf is called.
  * It does not close child T1 or any parent node; T1-01 is the set-theoretic engine row, not
    the child's soundness claim.
  * It does not claim strict closure; an independent reviewer must check it.

Joins made by reading: none beyond the definitions that carry the claim in chemlean: a set at a
point is its 0/1 indicator, the intersection indicator is the product, and a subset statement is
its pointwise indicator inequality at an arbitrary point.  These are the meaning of
"membership", "intersection" and "subset", not extra mathematical steps about the sets; every
inequality the conclusion asserts is computed by a theorem below.  No float, no `sorry`, no
cited source, no A06/A15/composition dependency.
"""

from chemlean import *


@theorem
def the_pointwise_subset_statement():
    """At an arbitrary point x: inclusions iA1 <= iQ1 and iA2 <= iQ2, indicators in {0, 1},
    imply iA1 * iA2 <= iQ1 * iQ2, i.e. x in A_1 cap A_2 implies x in Q_1 cap Q_2.

    The only mathematical antecedents are the two inclusions at x; the four indicator laws are
    the encoding of the four sets.  The conclusion is not among them.
    """
    iA1, iQ1, iA2, iQ2 = (unknown(s) for s in ("iA1", "iQ1", "iA2", "iQ2"))
    with given(
        iA1 * (1 - iA1) == 0,
        iQ1 * (1 - iQ1) == 0,
        iA2 * (1 - iA2) == 0,
        iQ2 * (1 - iQ2) == 0,
        iA1 <= iQ1,
        iA2 <= iQ2,
        example=[iA1 == 0, iQ1 == 1, iA2 == 0, iQ2 == 1],
    ):
        return show(iA1 * iA2 <= iQ1 * iQ2)


@theorem
def the_single_step_in_membership_form():
    """The named single step: x in A_1 and x in A_2, with the two inclusions, gives x in Q_1,
    x in Q_2, and x in Q_1 cap Q_2.

    The premises `iA1 == 1` and `iA2 == 1` are `x in A_1` and `x in A_2`, the two memberships
    that make up `x in A_1 cap A_2`; they are the start of the element chase, not extra
    antecedents of the set implication.  The two inclusions are the micro-obligation's exact
    hypotheses.  The conclusion `iQ1 == 1`, `iQ2 == 1`, `iQ1 * iQ2 == 1` is derived, not
    assumed.
    """
    iA1, iQ1, iA2, iQ2 = (unknown(s) for s in ("iA1", "iQ1", "iA2", "iQ2"))
    with given(
        iA1 * (1 - iA1) == 0,
        iQ1 * (1 - iQ1) == 0,
        iA2 * (1 - iA2) == 0,
        iQ2 * (1 - iQ2) == 0,
        iA1 == 1,
        iA2 == 1,
        iA1 <= iQ1,
        iA2 <= iQ2,
        example=[iA1 == 1, iQ1 == 1, iA2 == 1, iQ2 == 1],
    ):
        return show(iQ1 == 1) and show(iQ2 == 1) and show(iQ1 * iQ2 == 1)


@theorem
def every_boolean_pattern_holds():
    """The sixteen Boolean patterns of (iA1, iQ1, iA2, iQ2).

    For each of the nine patterns that satisfy both inclusions, the intersection inequality
    holds.  This is a truth-table check of the encoding, not the general proof; the general
    proof is `the_pointwise_subset_statement`.
    """
    seen = 0
    for a1 in (0, 1):
        for q1 in (0, 1):
            for a2 in (0, 1):
                for q2 in (0, 1):
                    if a1 <= q1 and a2 <= q2:
                        if not ((a1 and a2) <= (q1 and q2)):
                            return False
                        seen += 1
    return seen == 9


@theorem
def every_finite_universe_case_holds():
    """A check, not the proof: every A_1 subset Q_1 and A_2 subset Q_2 among subsets of
    {0, 1, 2, 3} satisfies A_1 cap A_2 subset Q_1 cap Q_2.

    There are 3^4 = 81 ordered pairs (A_i, Q_i) with A_i subset Q_i, hence 81 * 81 = 6,561
    ordered pairs of pairs.  For each, the program computes the two intersections as actual
    frozensets and checks the subset relation.  The pointwise theorem is what proves the
    arbitrary-universe case; this loop only confirms the set statement on a finite grid.
    """
    universe = frozenset(range(4))
    subsets = tuple(frozenset(i for i in universe if (mask >> i) & 1) for mask in range(1 << 4))
    seen = 0
    for a1 in subsets:
        for q1 in subsets:
            if not a1 <= q1:
                continue
            for a2 in subsets:
                for q2 in subsets:
                    if not a2 <= q2:
                        continue
                    if not (a1 & a2) <= (q1 & q2):
                        return False
                    seen += 1
    return seen == 81 * 81


@theorem
def dropping_the_first_inclusion_breaks_it():
    """Control: without A_1 subset Q_1 the conclusion fails.

    Take iA1 = 1, iQ1 = 0, iA2 = 1, iQ2 = 1.  All four indicators are Boolean and the second
    inclusion holds, yet iA1 * iA2 = 1 is not at most iQ1 * iQ2 = 0.  So the first inclusion is
    load bearing.
    """
    a1, q1, a2, q2 = 1, 0, 1, 1
    return (
        all(x * (1 - x) == 0 for x in (a1, q1, a2, q2))
        and a2 <= q2
        and not ((a1 and a2) <= (q1 and q2))
    )


@theorem
def dropping_the_second_inclusion_breaks_it():
    """Control: without A_2 subset Q_2 the conclusion fails.

    Take iA1 = 1, iQ1 = 1, iA2 = 1, iQ2 = 0.  All four indicators are Boolean and the first
    inclusion holds, yet iA1 * iA2 = 1 is not at most iQ1 * iQ2 = 0.  So the second inclusion is
    load bearing.
    """
    a1, q1, a2, q2 = 1, 1, 1, 0
    return (
        all(x * (1 - x) == 0 for x in (a1, q1, a2, q2))
        and a1 <= q1
        and not ((a1 and a2) <= (q1 and q2))
    )


# Prints:
#
#     g3800 checked: A_1 cap A_2 subset Q_1 cap Q_2
#
@main
def show_it():
    """Print the checked obligation."""
    print("g3800 checked: A_1 cap A_2 subset Q_1 cap Q_2")
