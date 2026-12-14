"""Micro-obligation g1609 for consumers M1-03 and B4A2-16.

Canonical micro-obligation g1609 serves two consumers: row M1-03 of `m1-extract-m.md`
(child `M`, "M1 launch / excursion / potential arithmetic") and row B4A2-16 of
`m1-extract-b4-m1-margin-a2-margin-iff-bounded-diameter.md` (child
`b4-m1-margin-a2-margin-iff-bounded-diameter`).  The task names the ledger `undefined`, so no
shard row is quoted.  The claim is transcribed from the task text exactly; the two extract rows
above, read in this worktree, state it word for word the same.

Exact hypotheses:  J <= 2 kappa (q_0 - d);  J >= 3 j_*/4;  j_* > 0;  kappa > 0.
Exact conclusion:  q_0 - d >= 3 j_*/(8 kappa).
Single step:        3 j_*/4 <= J <= 2 kappa (q_0 - d);  divide by 2 kappa > 0.

What this program checks:
  * `the_two_bounds_meet`: from the two bounds on J, 3 j_*/4 <= 2 kappa (q_0 - d).
  * `divide_by_twice_kappa`: from a <= 2 kappa (q_0 - d) and kappa > 0, for an arbitrary
    real `a`, the quotient bound q_0 - d >= a/(2 kappa).  This is the division step.
  * `quarters_over_twice_kappa`: with kappa > 0, (3 j_*/4)/(2 kappa) = 3 j_*/(8 kappa).
    The rational identity that carries the quarter in the numerator and the two in the
    denominator into the single fraction 3 j_*/(8 kappa).
  * `g1609`: the micro-obligation itself, under exactly the four hypotheses, with the
    chain written in `using`.

What this program does not claim:
  * It does not prove that J is an excursion action, that j_* is a turns floor, or that
    kappa is a curvature.  It checks only the scalar arithmetic of the row, and it closes
    no child or parent node.
  * No `sorry`, no hand join, no cited source, no float, no definite integral (A06), no
    trigonometry (A15), and no dependency on another leaf.
  * No desired conclusion is hidden in the givens: the only antecedents of `g1609` are
    the four listed above, and the conclusion is not among them.

Joins made by reading: none.
"""

from chemlean import *

J = unknown("J")
kappa = unknown("kappa")
q_0 = unknown("q_0")
d = unknown("d")
j_star = unknown("j_ times")
a = unknown("a")


@theorem
def the_two_bounds_meet():
    """From 3 j_*/4 <= J and J <= 2 kappa (q_0 - d): 3 j_*/4 <= 2 kappa (q_0 - d).

    This is the left-to-right chain of the single step: two comparisons with J in the middle
    give one comparison between the outer terms.
    """
    with given(
        J <= 2 * kappa * (q_0 - d),  # noqa: SIM300 (the obligation states J <= ...)
        J >= 3 * j_star / 4,  # noqa: SIM300 (the obligation states J >= ...)
    ):
        return show(3 * j_star / 4 <= 2 * kappa * (q_0 - d))


@theorem
def divide_by_twice_kappa():
    """From a <= 2 kappa (q_0 - d) and kappa > 0: q_0 - d >= a/(2 kappa).

    The divisor 2 kappa is positive, so dividing both sides of the bound keeps its order:
    a/(2 kappa) <= q_0 - d.  `a` is arbitrary, so the step is about the division itself and
    not about the particular numerator 3 j_*/4.
    """
    with given(a <= 2 * kappa * (q_0 - d), kappa > 0):
        return show(q_0 - d >= a / (2 * kappa))


@theorem
def quarters_over_twice_kappa():
    """With kappa > 0: (3 j_*/4)/(2 kappa) == 3 j_*/(8 kappa).

    Dividing by a quarter is multiplying by four, and 2 * 4 = 8, so the two ways of writing
    the same quotient agree exactly.
    """
    with given(kappa > 0):
        return show((3 * j_star / 4) / (2 * kappa) == 3 * j_star / (8 * kappa))


@theorem
def g1609():
    """J <= 2 kappa (q_0 - d), J >= 3 j_*/4, j_* > 0, kappa > 0 ==> q_0 - d >= 3 j_*/(8 kappa).

    The two bounds on J meet at 3 j_*/4 <= 2 kappa (q_0 - d); dividing by the positive 2 kappa
    gives q_0 - d >= (3 j_*/4)/(2 kappa) = 3 j_*/(8 kappa).  Antecedents are exactly the four
    of the micro-implication.
    """
    with given(
        J <= 2 * kappa * (q_0 - d),  # noqa: SIM300 (the obligation states J <= ...)
        J >= 3 * j_star / 4,  # noqa: SIM300 (the obligation states J >= ...)
        j_star > 0,
        kappa > 0,
    ):
        return show(
            q_0 - d >= 3 * j_star / (8 * kappa),
            using=[
                3 * j_star / 4 <= 2 * kappa * (q_0 - d),
                (3 * j_star / 4) / (2 * kappa) == 3 * j_star / (8 * kappa),
            ],
        )
