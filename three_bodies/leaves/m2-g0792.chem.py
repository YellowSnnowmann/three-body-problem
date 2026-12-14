"""Leaf m2-g0792: the difference of the reduced radial coordinates is p^-3 times the
difference of the W coordinates.

Micro-obligation g0792, serving consumer H43NF-12 of the child `h43-herman-normal-form`.
It supplies step C11: phi = p^-3 (W_+ - W), the one factor p^-3 that the chart's normal
form pays once.

The exact hypotheses are

    p > 0,  W1 = p^3 omega1,  W2 = p^3 omega2,
    r1 = omega1 - n - g,  r2 = omega2 - n - g,

and the exact conclusion is

    r2 - r1 = p^-3 (W2 - W1).

The single step: subtract the two r definitions, substitute omega = W / p^3, divide by
p^3 > 0.

Joins made by reading (no program checks them): none.  Every step is exact rational
algebra on the unknowns below.  No source is used, no float is used, there is no definite
integral (A06), no trigonometry (A15), and no wave-integral composition.  No `sorry`.
"""

from chemlean import *

# The antecedents as domains and givens.  p > 0 is carried in the domain here; the four
# defining equations are the givens.  Nothing else is assumed.
p = unknown("p", above=0)
omega1 = unknown("omega1")
omega2 = unknown("omega2")
n = unknown("n")
g = unknown("g")
r1 = unknown("r1")
r2 = unknown("r2")
W1 = unknown("W1")
W2 = unknown("W2")


@theorem
def the_radial_difference_is_p_inverse_cubed_times_the_W_difference():
    """r2 - r1 = p^-3 (W2 - W1) under the five stated hypotheses.

    Quantified over every p > 0 and every omega1, omega2, n, g, r1, r2, W1, W2 obeying
    W1 = p^3 omega1, W2 = p^3 omega2, r1 = omega1 - n - g, r2 = omega2 - n - g.

    Subtract the r definitions: r2 - r1 = omega2 - omega1 (the -n - g cancels).
    Substitute W = p^3 omega on the right: W2 - W1 = p^3 (omega2 - omega1), so
    p^-3 (W2 - W1) = omega2 - omega1.  The two sides agree.  The division by p^3 is
    allowed because p > 0.
    """
    with given(
        W1 == p**3 * omega1,  # noqa: SIM300 (chemlean needs the unknown on the left)
        W2 == p**3 * omega2,  # noqa: SIM300 (chemlean needs the unknown on the left)
        r1 == omega1 - n - g,
        r2 == omega2 - n - g,
    ):
        return show(r2 - r1 == p**-3 * (W2 - W1))


# The same claim as the literal implication: every antecedent, including p > 0, sits in a
# `given`.  This is a cross-check on the encoding, not a different or weaker claim.
p_ = unknown("p_")
omega1_ = unknown("omega1_")
omega2_ = unknown("omega2_")
n_ = unknown("n_")
g_ = unknown("g_")
r1_ = unknown("r1_")
r2_ = unknown("r2_")
W1_ = unknown("W1_")
W2_ = unknown("W2_")


@theorem
def the_radial_difference_under_the_stated_hypotheses():
    """The same conclusion as an implication, with all five antecedents in `given`."""
    with given(
        p_ > 0,
        W1_ == p_**3 * omega1_,  # noqa: SIM300 (chemlean needs the unknown on the left)
        W2_ == p_**3 * omega2_,  # noqa: SIM300 (chemlean needs the unknown on the left)
        r1_ == omega1_ - n_ - g_,
        r2_ == omega2_ - n_ - g_,
    ):
        return show(r2_ - r1_ == p_**-3 * (W2_ - W1_))


# The claim with W1, W2, r1, r2 written as the expressions the hypotheses define them to
# be.  This is the substitution form of the same single step: the definitions are unfolded
# rather than carried as givens.
p__ = unknown("p__", above=0)
omega1__ = unknown("omega1__")
omega2__ = unknown("omega2__")
n__ = unknown("n__")
g__ = unknown("g__")


@theorem
def the_substitution_form():
    """With W = p^3 omega and r = omega - n - g, r2 - r1 = p^-3 (W2 - W1)."""
    W1__ = p__**3 * omega1__
    W2__ = p__**3 * omega2__
    r1__ = omega1__ - n__ - g__
    r2__ = omega2__ - n__ - g__
    return show(r2__ - r1__ == p__**-3 * (W2__ - W1__))
