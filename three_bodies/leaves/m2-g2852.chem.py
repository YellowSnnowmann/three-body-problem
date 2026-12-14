"""Micro-obligation g2852, serving CB-11 (child m0-confinement-bound, under parent M0).

Exact hypotheses named by the task:

    g e <= P;   e > 0.

Exact conclusion named by the task:

    g <= P / e   (sharper, non-strict form).

Single step named by the task:

    divide g e <= P by e > 0.

This is row CB-11 of m1-extract-m0-confinement-bound.md, under parent M0 in LEAF_B.md.  The
whole claim is order arithmetic on real scalars: an order `g e <= P` divided by a strictly
positive divisor `e > 0` keeps its direction and gives `(g e) / e <= P / e`, and `(g e) / e = g`
for `e != 0`.  Both facts are computed symbolically by chemlean for every real choice of the
three scalars meeting the two antecedents.

Joins made by reading: none.  There is no flow, no pair geometry, no remainder estimate, no
cited source, no integral (A06), no trigonometry (A15), no wave-integral composition, no float
run and no `sorry`.  The only reading is the language meaning of division by a nonzero real as
exact rational division, which chemlean implements exactly; the positivity hypothesis `e > 0`
is what licenses it.  No antecedent beyond the two named is used, and the conclusion is the
exact non-strict form, not a weakened or widened one.
"""

from fractions import Fraction as Q

from chemlean import *

# --- The implication, with exactly the two antecedents of the micro-obligation ----------------


@theorem
def g2852_gap_is_at_most_potential_over_energy():
    """CB-11: from `g e <= P` and `e > 0`, conclude `g <= P / e`.

    The one step, stage by stage:
      * `e > 0` is the strictly positive divisor that licenses dividing the order;
      * dividing `g e <= P` by `e > 0` keeps its direction: `(g e) / e <= P / e`;
      * `(g e) / e = g` because `e != 0`, so the divided order is `g <= P / e`.

    The hypothesis `g e <= P` is written `g * e <= P`.  Order and the product are symmetric in
    their factors, so no antecedent is changed.  `g e <= P` is not written as `P >= g * e`
    because the task states it on the left, and it is not a Yoda condition either way.
    """
    g = unknown("g")
    e = unknown("e")
    P = unknown("P")
    with given(g * e <= P, e > 0):
        return show(g * e / e <= P / e) and show(g * e / e == g) and show(g <= P / e)


# --- Non-vacuity: an exact rational instance of the hypotheses and conclusion ------------------

G0, E0, P0 = Q(3), Q(2), Q(7)  # g e = 6 <= 7 = P, and g = 3 <= 7/2 = P/e


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """g=3, e=2, P=7: both antecedents hold and the conclusion holds.

    Here g e = 6 <= 7 = P, e = 2 > 0, and g = 3 <= 7/2 = P/e.  This records that the two
    antecedents are satisfiable together, so the implication is not vacuous.  It rests on
    nothing but its own numbers; it carries no `given`.
    """
    return G0 * E0 <= P0 and E0 > 0 and G0 <= P0 / E0
