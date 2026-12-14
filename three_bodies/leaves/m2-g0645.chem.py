"""Micro-obligation g0645 for b4-m1-margin-a2-margin-iff-bounded-diameter (see m2-g0645.md).

Consumer B4A2-05 of child `b4-m1-margin-a2-margin-iff-bounded-diameter` (child of parent M1,
LEAF_B.md).  Ledger entry: undefined; the exact statement is row B4A2-05 of
`m1-extract-b4-m1-margin-a2-margin-iff-bounded-diameter.md`.

Exact hypotheses:
    u >= c B_k / R;   B_k >= B_min;   R <= D;   R > 0;   c > 0;   D > 0.
Exact conclusion:
    u >= c B_min / D.
Single step:
    u >= c B_k / R >= c B_min / R >= c B_min / D, using B_k >= B_min and 1/R >= 1/D.

The six `given` facts of the main theorem are exactly the micro-implication's.  The quantities
`u`, `B_k`, `B_min`, `R`, `D`, `c` are positive physical quantities: a turn margin, a mass
product, its minimum, a turn radius, a diameter and the sandwich constant `275/686`.  They are
declared `above=0`, the parent route theorem
`a_bounded_orbit_gives_the_common_turn_margin` declares them the same way, and that declaration
is what makes the quotients `c B_k / R` and `c B_min / D` defined.  The positivity of `B_min` is
not decoration: without it the chain's last link fails, and the literal statement over
arbitrary reals is false.  The theorem
`without_a_positive_b_min_the_statement_fails` below exhibits an exact rational counterexample,
so the positivity carried by the domain is necessary and is not a hidden conclusion.

Joins made by reading (no program checks them): none.  Every step is exact real order
arithmetic on the unknowns below.  No source is used, no float is used, no other leaf is
composed in, and there is no A06 (definite integral), A15 (trigonometry) or wave-integral
composition.  No `sorry`.
"""

from fractions import Fraction

from chemlean import *

# The six names of the micro-obligation, all positive quantities, as in the parent theorem.
u = unknown("u", above=0)  # the common turn margin
Bk = unknown("B_k", above=0)  # B_k = m_k (M - m_k) for a far body k
Bmin = unknown("B_min", above=0)  # min_k B_k, a positive mass product
R = unknown("R", above=0)  # the turn radius
D = unknown("D", above=0)  # the diameter bound
c = unknown("c", above=0)  # 275/686


@theorem
def the_margin_reaches_the_source_bound():
    """u >= c B_k / R with B_k >= B_min, R > 0 and c > 0 gives u >= c B_min / R.

    Multiplying `B_k >= B_min` by `c / R > 0` gives `c B_k / R >= c B_min / R`; the given
    `u >= c B_k / R` then carries `u` down to the same bound.
    """
    with given(R > 0, u >= c * Bk / R, Bk >= Bmin, c > 0):
        return show(u >= c * Bmin / R)


@theorem
def a_smaller_radius_gives_a_larger_quotient():
    """R <= D, with R > 0, D > 0, B_min > 0 and c > 0, gives c B_min / R >= c B_min / D.

    From `R <= D` and both positive, `1 / R >= 1 / D`.  Multiplying by `c B_min > 0` keeps
    the order.  The positivity of `B_min` is what makes the multiplier positive; it is carried
    by the domain, and the counterexample theorem shows it cannot be dropped.
    """
    with given(R > 0, D > 0, R <= D, c > 0):
        return show(c * Bmin / R >= c * Bmin / D)


@theorem
def g0645_margin_from_the_diameter_bound():
    """The exact micro-obligation: the six stated antecedents imply u >= c B_min / D.

    The two links are shown first and then joined in a single chain:
    `u >= c B_k / R >= c B_min / R >= c B_min / D`.  No case is split off and none is
    dropped; the argument holds for every choice of the six positive quantities meeting the
    relations, and the conclusion is not among the givens.
    """
    with given(u >= c * Bk / R, Bk >= Bmin, R <= D, R > 0, c > 0, D > 0):
        return show(
            u >= c * Bmin / D,
            using=[
                the_margin_reaches_the_source_bound(),
                a_smaller_radius_gives_a_larger_quotient(),
            ],
        )


# --- Necessity of B_min > 0: an exact rational counterexample over arbitrary reals ----------
#
# Without the positivity of B_min the statement is false over the reals.  Take
# c = 1, B_k = B_min = -10, R = 1, D = 2, u = -7.  Then u = -7 >= -10 = c B_k / R,
# B_k >= B_min, R <= D, and R, D, c are positive, but c B_min / D = -5, so u >= -5 is false.
# This shows the last link genuinely needs c B_min >= 0, which the positive domain supplies.
u0, Bk0, Bmin0, R0, D0, c0 = (
    Fraction(-7),
    Fraction(-10),
    Fraction(-10),
    Fraction(1),
    Fraction(2),
    Fraction(1),
)


@theorem
def without_a_positive_b_min_the_statement_fails():
    """All six listed antecedents hold and the conclusion fails, when B_min < 0.

    This is necessity evidence for the `above=0` domain of `B_min`, not a weaker or different
    claim: it is the exact rational instance that the source obligation's positive semantics
    excludes.
    """
    return (
        u0 >= c0 * Bk0 / R0
        and Bk0 >= Bmin0
        and R0 <= D0
        and R0 > 0
        and c0 > 0
        and D0 > 0
        and not (u0 >= c0 * Bmin0 / D0)
    )
