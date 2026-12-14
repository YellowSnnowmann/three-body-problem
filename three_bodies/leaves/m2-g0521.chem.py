"""Leaf m2-g0521: the sum of the two radius bounds.

Canonical micro-obligation g0521, consumers
{"child": "M1", "id": "M1E-04"} and
{"child": "b4-m1-margin-a2-margin-iff-bounded-diameter", "id": "B4A2-04"}.
The ledger row is undefined; the exact statement below is the one supplied with the
obligation, and no row is quoted or invented.

Exact hypotheses:
    R <= P/e + B_max/u_*;   r <= P/e.
Exact conclusion:
    R + r <= 2 P/e + B_max/u_*.
Single step: add the two bounds.

Joins made by reading: none.  The claim is one addition of two order inequalities over
the reals, shown by chemlean's own search.  There is no flow, no hand join, no cited
source, no integral (A06), no trigonometry (A15) and no wave composition.  No float run
is used.

The two quotients P/e and B_max/u_* have to be defined, so the divisors are declared
`above=0`.  In this setting e = -E > 0 is the positive energy and u_* > 0 is the positive
common margin; the same encoding is used for these same quantities in the neighbouring
leaves g2241 and g1585, which declare e and u_* positive so that P/e and B_max/u_* are
real numbers.  This is not an extra antecedent of the micro-implication: an inequality
that names P/e presupposes only that the quotient exists.  The remaining quantities P,
B_max, R and r are left as arbitrary reals, so the claim below is proved under strictly
fewer assumptions than the physical setting fixes and is therefore not weakened.
"""

from chemlean import *

# The divisors: e and u_* are positive in the setting, which is exactly what makes the
# two quotients defined.  No other sign is assumed.
P = unknown("P")  # P = sum_{i<j} m_i m_j, a scalar
e = unknown("e", above=0)  # e = -E > 0
B_max = unknown("B_max")  # an upper bound on the mass combination B_k
u_star = unknown("u_star", above=0)  # the positive common margin
R = unknown("R")  # a radius
r = unknown("r")  # a nearest gap


@theorem
def g0521_the_sum_of_the_two_radius_bounds():
    """R <= P/e + B_max/u_* and r <= P/e give R + r <= 2 P/e + B_max/u_*.

    Add the two givens:
        R + r <= (P/e + B_max/u_*) + P/e = 2 P/e + B_max/u_*.
    The first inequality bounds R, the second bounds r, and their left and right sides add.
    Nothing else is used.  The two explicit givens are exactly the micro-implication's.
    """
    with given(
        R <= P / e + B_max / u_star,  # noqa: SIM300 (the antecedent is stated exactly as given)
        r <= P / e,
    ):
        return show(R + r <= 2 * P / e + B_max / u_star)


# --- Non-vacuity: an exact instance of the hypotheses and the conclusion -----------------------
#
# P = 1, e = 1, B_max = 3, u_* = 1, R = 4, r = 1.  Then
#   R = 4 <= 1 + 3 = 4,        r = 1 <= 1,
# and R + r = 5 <= 2 * 1 + 3 = 5.  Every antecedent is met and the conclusion holds, so
# the implication is not vacuous.  This is a witness for the case search, not a hypothesis.

P0, E0, BMAX0, USTAR0, R0, R0_LOW = 1, 1, 3, 1, 4, 1


@theorem
def g0521_an_exact_instance_meets_the_hypotheses_and_conclusion():
    """The exact integer instance P = 1, e = 1, B_max = 3, u_* = 1, R = 4, r = 1."""
    return (
        R0 <= P0 / E0 + BMAX0 / USTAR0
        and R0_LOW <= P0 / E0
        and R0 + R0_LOW <= 2 * P0 / E0 + BMAX0 / USTAR0
    )
