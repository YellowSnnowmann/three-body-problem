"""Micro-obligation g3892 for consumer H23-E10 (`h23-outer-eccentricity-drift`).

Canonical micro-obligation g3892, serving consumer H23-E10 in the child
h23-outer-eccentricity-drift (a leaf under H23 in LEAF_B.md).  Exact hypotheses:
0 < p <= 1; dC = -2 a0 p^3 W x y (1 + eps); |eps| <= M p^2.  Stated exact
conclusion: dC = -2 a0 p^3 W x y + r with |r| <= |2 a0| M p^5.  Single step:
r = -2 a0 p^3 W x y eps, so |r| <= |2 a0| |W| |x| |y| M p^5 since p^3 * p^2 = p^5.

Read the row as the obligation states it.  Row H23-E10 of
m1-extract-h23-outer-eccentricity-drift.md says the O(p^2) relative factor eps
puts the remainder of dC/dtheta within O(p^5).  The arithmetic is: subtract the
leading term, get r = -2 a0 p^3 W x y eps, and bound it by multiplying
|eps| <= M p^2 by the nonnegative |2 a0| p^3 |W| |x| |y|, giving
|r| <= |2 a0| |W| |x| |y| M p^5.

There is a discrepancy in the stated row, and this file records it rather than
hiding it.  The single step given in the row produces the bound with the factor
|W| |x| |y|; the stated conclusion drops that factor.  Dropping it needs
|W x y| <= 1, which is not among the exact hypotheses.  So the literal
conclusion |r| <= |2 a0| M p^5 is false for some choices that satisfy every
stated hypothesis.  This program:

  * proves the bound the single step actually gives, with |W| |x| |y| kept,
    under exactly the three stated hypotheses (theorem
    `the_single_step_bound_with_the_weight`);
  * exhibits one exact rational case that satisfies all three hypotheses and
    violates the literal stated conclusion (theorem
    `the_literal_conclusion_fails_for_an_exact_case`);
  * shows that the literal conclusion does follow once the missing bound
    |W x y| <= 1 is added (theorem `the_literal_bound_follows_with_the_weight_
    bounded`).  That theorem is a repair; it is not the micro-obligation, and
    the added antecedent is named as the missing one.

What this program does NOT claim: it does not prove that W, x, y are bounded,
nor any analytic or dynamical fact of the child.  Those are the read-only joins
of the child, and none is used here.

Joins by reading: none beyond the statement of the row.  No `sorry`, no cited
source, no definite integral (A06), no trigonometry (A15), no wave-integral
composition, and no float.  Every quantity is an exact real.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# The single step, with the weight factor kept.
# ---------------------------------------------------------------------------


@theorem
def the_single_step_bound_with_the_weight():
    """Under exactly the three stated hypotheses the single step gives
    |r| <= |2 a0| |W| |x| |y| M p^5, where r = dC - (-2 a0 p^3 W x y).

    The hypotheses are exactly 0 < p <= 1, dC = -2 a0 p^3 W x y (1 + eps) and
    |eps| <= M p^2.  Nothing else is assumed: no bound on W, x or y is added.
    The step is r = -2 a0 p^3 W x y eps, so
    |r| = |2 a0| p^3 |W| |x| |y| |eps| <= |2 a0| p^3 |W| |x| |y| M p^2
    = |2 a0| |W| |x| |y| M p^5, using p^3 * p^2 = p^5.
    """
    p = unknown("p")
    a0 = unknown("a0")
    W = unknown("W")
    x = unknown("x")
    y = unknown("y")
    M = unknown("M")
    eps = unknown("eps")
    dC = unknown("dC")
    with given(
        p > 0,
        p <= 1,
        dC == -2 * a0 * p**3 * W * x * y * (1 + eps),
        abs(eps) <= M * p**2,
    ):
        r = dC - (-2 * a0 * p**3 * W * x * y)
        return (
            show(r == -2 * a0 * p**3 * W * x * y * eps)
            and show(abs(r) <= abs(2 * a0) * abs(W) * abs(x) * abs(y) * M * p**5)
        )


# ---------------------------------------------------------------------------
# The literal stated conclusion is false: one exact counterexample.
# ---------------------------------------------------------------------------


@theorem
def the_literal_conclusion_fails_for_an_exact_case():
    """One exact rational case satisfies all three hypotheses and violates
    |r| <= |2 a0| M p^5.

    Take a0 = 1, p = 1/2, W = 2, x = 1, y = 1, M = 1, eps = 1/4, and dC the value
    forced by the equality.  Then:
      * 0 < 1/2 <= 1;
      * |1/4| = 1/4 <= 1 * (1/2)^2 = 1/4;
      * dC = -2 * 1 * (1/2)^3 * 2 * 1 * 1 * (1 + 1/4) = -5/8.
    The remainder is r = dC - (-2 * 1 * (1/2)^3 * 2 * 1 * 1) = -5/8 + 1/2 = -1/8,
    so |r| = 1/8, while |2 a0| M p^5 = 2 * 1 * (1/2)^5 = 1/16.  Since
    1/8 > 1/16 the literal conclusion fails.
    """
    p = 1 / 2
    a0 = 1
    W = 2
    x = 1
    y = 1
    M = 1
    eps = 1 / 4
    dC = -2 * a0 * p**3 * W * x * y * (1 + eps)
    r = dC - (-2 * a0 * p**3 * W * x * y)
    return (
        (p > 0)
        and (p <= 1)
        and (abs(eps) <= M * p**2)
        and (dC == -2 * a0 * p**3 * W * x * y * (1 + eps))
        and (abs(r) > abs(2 * a0) * M * p**5)
    )


# ---------------------------------------------------------------------------
# The repair: adding the missing bound |W x y| <= 1 recovers the literal bound.
# ---------------------------------------------------------------------------


@theorem
def the_literal_bound_follows_with_the_weight_bounded():
    """Repair, not the micro-obligation: if in addition |W x y| <= 1 then the
    literal conclusion |r| <= |2 a0| M p^5 holds.

    The extra antecedent |W x y| <= 1 is exactly what the stated row leaves
    implicit when it drops the factor |W| |x| |y|.  It is not among the three
    exact hypotheses of g3892, so this theorem is a conditional repair and is
    not offered as the proof of the micro-obligation.
    """
    p = unknown("p")
    a0 = unknown("a0")
    W = unknown("W")
    x = unknown("x")
    y = unknown("y")
    M = unknown("M")
    eps = unknown("eps")
    dC = unknown("dC")
    with given(
        p > 0,
        p <= 1,
        dC == -2 * a0 * p**3 * W * x * y * (1 + eps),
        abs(eps) <= M * p**2,
        abs(W) * abs(x) * abs(y) <= 1,
        M >= 0,
    ):
        r = dC - (-2 * a0 * p**3 * W * x * y)
        return (
            show(abs(r) <= abs(2 * a0) * abs(W) * abs(x) * abs(y) * M * p**5)
            and show(
                abs(2 * a0) * abs(W) * abs(x) * abs(y) * M * p**5
                <= abs(2 * a0) * M * p**5
            )
            and show(abs(r) <= abs(2 * a0) * M * p**5)
        )
