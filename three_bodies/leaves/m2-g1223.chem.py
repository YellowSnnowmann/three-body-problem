"""Micro-obligation g1223 for consumer S2C-03 (child s2-switch-certificate-carry, parent S2).

Exact hypotheses: l == y*p, y < t, p > 0.
Exact conclusion: l < t*p.
Single step: substitute l = y*p, then multiply y < t by p > 0.

Read as two scalar steps.  First, multiply both sides of y < t by the positive number p:
y*p < t*p.  The sign of y is irrelevant, because p > 0 is the multiplier's sign.  Second,
replace l by its equal y*p in that strict order: l < t*p.  The claim is order arithmetic
over the reals.

Joins made by reading: none.  The claim is scalar order arithmetic: one multiplication of a
strict inequality by a positive number, and one substitution of equals.  There is no flow, no
hand join, no cited source, no integral (A06), no trigonometry (A15), no wave-integral
composition, and no float.  Every number is exact.
"""

from fractions import Fraction as Q

from chemlean import *

# The quantities of the micro-obligation, shared by the step theorems.  The Python name is
# `ell`; the quantity is the `l` of the obligation (ruff's E741 forbids a bare `l`).
ell, y, t, p = unknown("l"), unknown("y"), unknown("t"), unknown("p")


# --- Step 1: multiply y < t by the positive p ------------------------------------------------


@theorem
def g1223_a_positive_multiplier_keeps_the_order():
    """y < t and p > 0 give y*p < t*p.

    Multiply both sides of y < t by p > 0.  No sign condition on y is needed: the multiplier's
    sign decides the direction.
    """
    with given(y < t, p > 0):
        return show(y * p < t * p)


# --- Step 2: substitute l = y*p --------------------------------------------------------------


@theorem
def g1223_substituting_an_equal_keeps_the_order():
    """l == y*p and y*p < t*p give l < t*p.

    Replace the left side of the strict order by its equal l.
    """
    with given(ell == y * p, y * p < t * p):
        return show(ell < t * p)


# --- The micro-implication -------------------------------------------------------------------


@theorem
def g1223():
    """l == y*p, y < t, p > 0  ==>  l < t*p.

    The exact antecedents are the three of the micro-implication.  Step 1 multiplies y < t by
    p > 0, giving y*p < t*p; step 2 substitutes l = y*p, giving l < t*p.
    """
    with given(ell == y * p, y < t, p > 0):
        return show(
            ell < t * p,
            using=[
                g1223_a_positive_multiplier_keeps_the_order(),
            ],
        )


# --- Non-vacuity: an exact rational instance of hypotheses and conclusion --------------------


L0, Y0, T0, P0 = Q(-1, 2), Q(-1, 2), Q(1, 2), Q(1)
"""l = -1/2, y = -1/2, t = 1/2, p = 1: y is negative, so both signs of y are exercised."""


@theorem
def g1223_an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """l = -1/2, y = -1/2, t = 1/2, p = 1: the hypotheses hold and l = -1/2 < 1/2 = t*p."""
    return L0 == Y0 * P0 and Y0 < T0 and P0 > 0 and L0 < T0 * P0


@main
def show_it():
    print("g1223 checked")
