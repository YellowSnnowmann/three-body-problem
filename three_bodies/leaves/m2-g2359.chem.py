"""Leaf m2-g2359: an absolute-value bound on g divided by r.

Micro-obligation g2359, for consumer H72-09 (child H72).  The ledger entry for this
obligation is undefined in this worktree; the exact hypotheses and conclusion are the
ones the task states, and are recorded in the docstring of the obligation theorem below.

Exact hypotheses, exactly those of the micro-implication:

    0 < r_min,   r_min <= r,   R > 0,   |g| <= C R^(-3).

Exact conclusion:

    |g / r| <= (C / r_min) R^(-3).

Single step, the one the task states ("Use 1/r <= 1/r_min and multiply; r > 0"):

    |g / r| = |g| / r                          (r > 0)
            <= (C R^(-3)) / r                  (multiply |g| <= C R^(-3) by 1/r > 0)
            <= (C R^(-3)) / r_min              (multiply C R^(-3) >= 0 by 1/r <= 1/r_min)
             = (C / r_min) R^(-3).

The factor C R^(-3) is at least zero because it dominates |g| >= 0; this is not an extra
hypothesis but follows from the stated bound, and the proof derives it where it is used.
The division by R is written only after R > 0 is in scope, so the expression is defined;
the division by r and by r_min is guarded the same way by r_min > 0 <= r.

There are no cases to split: the claim is one implication over five real unknowns, and
its antecedents are the four inequalities above.  No case is dropped, no bound is
widened, and the conclusion is not among the givens (the closest given is the bound on
|g|, with no division by r).

Joins made by reading (no program here checks them): none.  Every name is a real scalar
under exact rational arithmetic; no float is used, no source is cited, there is no
definite integral (A06), no trigonometry (A15), no wave-integral composition, and this
file does not lean on another leaf or on a composition rule.  The helper theorems below
are lemmas of this same file, and their antecedents are checked to follow from the
obligation's givens when they are used.  No `sorry`.
"""

from chemlean import *

r_min = unknown("r_min")
r = unknown("r")
R = unknown("R")
C = unknown("C")
g = unknown("g")


@theorem
def the_absolute_value_of_the_quotient():
    """r > 0 gives |g / r| = |g| / r.

    The absolute value of a quotient is the quotient of the absolute values, and |r| = r
    because r > 0.  This turns the conclusion's left side into |g| divided by r.
    """
    with given(r > 0):
        return show(abs(g / r) == abs(g) / r)


@theorem
def the_bound_factor_is_not_below_zero():
    """R > 0 and |g| <= C R^(-3) give C R^(-3) >= 0.

    |g| is at least zero, and C R^(-3) is at least |g|, so C R^(-3) is at least zero by
    transitivity.  This lets the reciprocal bound be multiplied by the bound factor.  It
    is a consequence of the stated hypotheses, not an added one: R^(-3) > 0 because
    R > 0, so the sign of the factor is the sign of C.
    """
    with given(R > 0), given(abs(g) <= C * R ** (-3)):
        return show(C * R ** (-3) >= 0)


@theorem
def the_reciprocal_bound():
    """0 < r_min and r_min <= r give 1 / r <= 1 / r_min.

    Dividing r_min <= r by the positive product r_min * r preserves the order and gives
    1 / r <= 1 / r_min.  Both denominators are positive, so no division by zero occurs.
    """
    with given(r_min > 0, r_min <= r):
        return show(1 / r <= 1 / r_min)


@theorem
def the_quotient_bound():
    """R > 0, |g| <= C R^(-3) and r > 0 give |g| / r <= (C R^(-3)) / r.

    Multiply |g| <= C R^(-3) by the positive 1 / r.  Written with r in the hypothesis so
    the fraction on the right is a division by a positive quantity.
    """
    with given(R > 0), given(abs(g) <= C * R ** (-3), r > 0):
        return show(abs(g) / r <= (C * R ** (-3)) / r)


@theorem
def the_bound_multiplied_by_the_reciprocal():
    """0 < r_min <= r, R > 0 and |g| <= C R^(-3) give (C R^(-3)) / r <= (C R^(-3)) / r_min.

    Multiply the non-negative factor C R^(-3) by 1 / r <= 1 / r_min.  The factor is
    non-negative by `the_bound_factor_is_not_below_zero`, so the product with the smaller
    reciprocal is no larger.
    """
    with given(r_min > 0, r_min <= r), given(R > 0), given(abs(g) <= C * R ** (-3)):
        return show((C * R ** (-3)) / r <= (C * R ** (-3)) / r_min)


@theorem
def g2359():
    """0 < r_min <= r, R > 0 and |g| <= C R^(-3) give |g / r| <= (C / r_min) R^(-3).

    The four givens are exactly the antecedents of the micro-implication: 0 < r_min and
    r_min <= r (together 0 < r_min <= r), R > 0, and |g| <= C R^(-3).  The conclusion is
    not among them.  The single step is the chain
    |g / r| = |g| / r <= (C R^(-3)) / r <= (C R^(-3)) / r_min = (C / r_min) R^(-3),
    assembled from the five lemmas above, each of which is checked to have antecedents
    that follow from these four givens.
    """
    with (
        given(r_min > 0, r_min <= r),
        given(R > 0),
        given(abs(g) <= C * R ** (-3)),
    ):
        return show(
            abs(g / r) <= (C / r_min) * R ** (-3),
            using=[
                the_absolute_value_of_the_quotient,
                the_bound_factor_is_not_below_zero,
                the_reciprocal_bound,
                the_quotient_bound,
                the_bound_multiplied_by_the_reciprocal,
            ],
        )


# --- Non-vacuity: an exact rational instance at both tight edges ------------------------------
#
# r_min = r = 2, R = 2, C = 8, g = 1.  Then C R^(-3) = 1 = |g| exactly, so the |g| bound is
# tight; and r = r_min, so the reciprocal bound is tight too.

r_min0, r0, R0, C0, g0 = 2, 2, 2, 8, 1


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """r_min=r=2, R=2, C=8, g=1 satisfy all four hypotheses and the conclusion, both tight."""
    return (
        r_min0 > 0
        and r_min0 <= r0
        and R0 > 0
        and abs(g0) <= C0 * R0 ** (-3)
        and abs(g0 / r0) <= (C0 / r_min0) * R0 ** (-3)
    )


@main
def run():
    print("m2-g2359: |g/r| <= (C/r_min) R^-3 from 0 < r_min <= r, R > 0, |g| <= C R^-3; checked.")
