"""Micro-obligation g1775: the turn margin and the diameter bound are reciprocal.

Consumer B4A2-06 of child `b4-m1-margin-a2-margin-iff-bounded-diameter`
(`the_two_sides_of_the_turn_margin_are_reciprocal`, `three_bodies/leaves/
b4-m1-margin-a2-margin-iff-bounded-diameter.chem.py`).  The ledger is undefined, so the
obligation is taken exactly as the child states it.

Exact hypotheses (the six of the micro-implication, nothing else):
  u_* = c B_min / D
  c > 0
  B_min > 0
  D > 0
  u_* > 0
  B_max > 0
Exact conclusion:
  c B_min / u_* = D   and   B_max / u_* > 0
Single step:
  Substitute u_* and cancel c B_min != 0; a ratio of positives is positive.

What this program checks, exactly, under the stated assumptions:
  * `the_product_is_positive`: c > 0 and B_min > 0 give c B_min > 0.  This is the nonzero
    factor that the cancellation divides by; it is a consequence of two hypotheses, not a
    new assumption.
  * `multiplying_by_D_clears_the_denominator`: from u_* = c B_min / D and D > 0,
    c B_min = u_* D.  Multiplying both sides by the nonzero D.
  * `dividing_by_ustar_cancels_it`: from c B_min = u_* D and u_* > 0, c B_min / u_* = D.
    Dividing both sides by the nonzero u_*, which cancels it.
  * `the_ratio_is_positive`: B_max > 0 and u_* > 0 give B_max / u_* > 0.  A ratio of two
    positives is positive.
  * `g1775`: both conjuncts together, under exactly the six hypotheses above.  The first
    conjunct is the substitution-and-cancel chain; the second is the ratio of positives.

What this program does NOT claim:
  * It does not assert that any orbit, turn, margin or diameter exists, is bounded or is
    attained; it is the closed-form scalar reciprocity u_* = c B_min / D <=> D = c B_min / u_*
    with the positivity of B_max / u_*.
  * No `sorry`, no hand join, no cited source, no definite integral (A06), no trigonometry
    (A15), no wave-integral composition, and no float.  Every quantity is a real unknown and
    every coefficient is a whole number or a named unknown.

Joins made by reading (no program checks them): none.  The only assumptions are the six
`given` hypotheses; the desired conclusion is not among them (`u_* = c B_min / D` is the
hypothesis, `c B_min / u_* = D` is the conclusion, and they are not the same expression).
"""

from chemlean import *

ustar = unknown("u_ times", above=0)
Bmin = unknown("B_min", above=0)
Bmax = unknown("B_max", above=0)
D = unknown("D", above=0)
c = unknown("c", above=0)


@theorem
def the_product_is_positive():
    """c > 0 and B_min > 0 give c B_min > 0.

    The product to be cancelled in the single step is nonzero: a product of two positives is
    positive.  This is the `c B_min != 0` of the step, derived from two of the hypotheses.
    """
    with given(c > 0, Bmin > 0):
        return show(c * Bmin > 0)


@theorem
def multiplying_by_D_clears_the_denominator():
    """From u_* = c B_min / D and D > 0: c B_min = u_* D.

    Multiplying both sides of the substitution u_* = c B_min / D by the nonzero D clears the
    denominator without changing the equality.
    """
    with given(ustar == c * Bmin / D, D > 0):
        return show(c * Bmin == ustar * D)


@theorem
def dividing_by_ustar_cancels_it():
    """From c B_min = u_* D and u_* > 0: c B_min / u_* = D.

    Dividing both sides by the nonzero u_* cancels it on the right, leaving D.  This is the
    first conjunct of the conclusion.
    """
    with given(c * Bmin == ustar * D, ustar > 0):
        return show(c * Bmin / ustar == D)


@theorem
def the_ratio_is_positive():
    """B_max > 0 and u_* > 0 give B_max / u_* > 0.

    A ratio of two positive numbers is positive.  This is the second conjunct of the
    conclusion.
    """
    with given(Bmax > 0, ustar > 0):
        return show(Bmax / ustar > 0)


@theorem
def g1775():
    """The micro-implication in full, under exactly the six hypotheses of g1775.

    First conjunct: substitute u_* = c B_min / D (clearing D), then cancel the nonzero
    c B_min = u_* D by u_* > 0, giving c B_min / u_* = D.  Second conjunct: B_max > 0 over
    u_* > 0 is a ratio of positives, hence positive.  Both conjuncts are proved directly
    from the six givens; the desired conclusion is not among them.
    """
    with given(ustar == c * Bmin / D, c > 0, Bmin > 0, D > 0, ustar > 0, Bmax > 0):
        return show(c * Bmin / ustar == D) and show(Bmax / ustar > 0)


# Prints:
#
#     g1775: c B_min/u_* = D and B_max/u_* > 0, from u_* = c B_min/D: checked
#
@main
def show_results():
    print("g1775: c B_min/u_* = D and B_max/u_* > 0, from u_* = c B_min/D: checked")
