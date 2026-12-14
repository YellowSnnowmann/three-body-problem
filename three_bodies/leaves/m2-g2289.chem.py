"""Leaf m2-g2289: the turn radius from the margin and the gap bound.

Canonical micro-obligation g2289, consumer
{"child": "b4-m1-margin-a2-margin-iff-bounded-diameter", "id": "B4A2-03"}.
The ledger row is undefined; the exact statement below is the one supplied with the
obligation, and no row is quoted or invented.

Exact hypotheses:
    R - r <= B_max/u_*;   r <= P/e;   u_* > 0.
Exact conclusion:
    R <= P/e + B_max/u_*.
Single step: write R = (R - r) + r and add the two upper bounds.

Joins made by reading: none.  The claim is one addition of two order inequalities over
the reals, shown by chemlean's own search.  There is no flow, no hand join, no cited
source, no integral (A06), no trigonometry (A15) and no wave composition.  No float run
is used.

The quotient P/e has to be defined, so the only definedness condition e != 0 is supplied as
a given; e is otherwise an arbitrary real, as are P, B_max, R and r.  e is not assumed
positive: the addition step is sign-independent, so the theorem covers every real e != 0,
including e < 0.  (The physical setting reads e = -E > 0, but that typing is not an
antecedent of the obligation and is not assumed here.)  The divisor u_* is guarded by the
stated antecedent u_* > 0, which is both what makes B_max/u_* defined and the third
hypothesis of the micro-implication.  The remaining quantities P, B_max, R and r are left
as arbitrary reals, with no sign assumed; that is strictly fewer assumptions than the
physical setting fixes (P > 0, B_max > 0, R, r >= 0), so the claim is not weakened.
"""

from chemlean import *

# e != 0 is the definedness condition of the quotient P/e; e itself is an arbitrary real.
# No sign is assumed for P, e, B_max, R, r.
P = unknown("P")  # P = sum_{i<j} m_i m_j, a scalar
e = unknown("e")  # e != 0 is required so that P/e is defined
B_max = unknown("B_max")  # an upper bound on the mass combination B_k
u_star = unknown("u_star")  # the common turn margin; u_* > 0 is an antecedent
R = unknown("R")  # a far-body radius
r = unknown("r")  # a nearest gap


@theorem
def g2289_the_turn_radius_from_the_margin_and_the_gap_bound():
    """R - r <= B_max/u_*, r <= P/e and u_* > 0 give R <= P/e + B_max/u_*.

    Write R = (R - r) + r.  The first given bounds R - r by B_max/u_*, the second bounds
    r by P/e.  Adding the two left sides and the two right sides of two valid inequalities
    gives

        R = (R - r) + r <= B_max/u_* + P/e = P/e + B_max/u_*.

    Nothing else is used.  The four explicit givens are the micro-implication's three
    hypotheses plus the definedness condition e != 0 of the quotient P/e; u_* > 0 also
    makes the quotient B_max/u_* defined.  The conclusion is not among them.  No sign is
    assumed for e, so the theorem covers e < 0 as well.
    """
    with (
        given(u_star > 0),
        given(e != 0),
        given(
            R - r <= B_max / u_star,
            r <= P / e,
        ),
    ):
        return show(R <= P / e + B_max / u_star)  # noqa: SIM300 (conclusion as stated)


# --- Non-vacuity: an exact instance of the hypotheses and the conclusion -----------------------
#
# P = 1, e = 1, B_max = 3, u_* = 1, R = 4, r = 1.  Then
#   R - r = 3 <= 1 * 3 = 3,    r = 1 <= 1,
# and R = 4 <= 1 + 3 = 4.  Every antecedent is met and the conclusion holds, so the
# implication is not vacuous.  This is a witness for the case search, not a hypothesis.

P0, E0, BMAX0, USTAR0, R0, R0_LOW = 1, 1, 3, 1, 4, 1


@theorem
def g2289_an_exact_instance_meets_the_hypotheses_and_conclusion():
    """The exact integer instance P = 1, e = 1, B_max = 3, u_* = 1, R = 4, r = 1."""
    return (
        R0 - R0_LOW <= BMAX0 / USTAR0
        and R0_LOW <= P0 / E0
        and USTAR0 > 0
        and R0 <= P0 / E0 + BMAX0 / USTAR0
    )


@main
def run():
    print("m2-g2289: R - r <= B_max/u_*, r <= P/e, u_* > 0  ==>  R <= P/e + B_max/u_*")
    print("checked for every real P, e != 0, B_max, u_* > 0, R, r (both signs of e).")
