"""Micro-obligation g0397 for S2CT-06 under parent S2 (the infinite compact tail).

Exact hypotheses:  L2 > 0;  k = 3*L2/8;  k > 0;  a^2 = (9/16)*b*M^2.
Exact conclusion:  a^2/(3*k) = b*M^2/(2*L2).
Single step: substitute k and cancel the common factor 9/8 (dip constant).

The ledger entry for this obligation is OMITTED; the exact text is the gid g0397 row of
shard-1.json, and the hypotheses and conclusion above are copied from it.  The claim is the
scalar reduction of the dip constant: with k = 3*L2/8, the denominator 3*k is 9*L2/8, so

    a^2/(3*k) = a^2 * 8/(9*L2) = (9/16)*b*M^2 * 8/(9*L2) = (1/2)*b*M^2/L2 = b*M^2/(2*L2),

using a^2 = (9/16)*b*M^2 and cancelling the common factor 9/8.

Joins made by reading: none.  Every step is exact rational algebra on the unknowns below; the
only constants are the exact rationals 3/8, 9/16, 8/9, 1/2 and 2.  There is no flow, no join, no
cited source, no integral (A06), no trigonometry (A15), no wave composition and no composition
lemma.  No float run is used, and no `sorry`.
"""

from chemlean import *

# The four antecedents are stated as givens on the unknowns; they are exactly the hypotheses
# of the micro-implication.  L2 > 0 and k > 0 are what make the two divisions defined.
L2 = unknown("L2")
k = unknown("k")
a = unknown("a")
b = unknown("b")
M = unknown("M")


@theorem
def three_k_is_nine_L2_over_eight():
    """Under k = 3*L2/8:  3*k = 9*L2/8.

    The substitution of k into the denominator.  This isolates the factor 9/8 being cancelled.
    """
    with given(L2 > 0, k == 3 * L2 / 8, k > 0):
        return show(3 * k == 9 * L2 / 8)


@theorem
def a_squared_over_three_k_is_a_squared_times_eight_over_nine_L2():
    """Under L2 > 0 and k = 3*L2/8:  a^2/(3*k) = a^2 * 8/(9*L2).

    Dividing by 3*k = 9*L2/8 is multiplying by 8/(9*L2); the division is defined because L2 > 0.
    """
    with given(L2 > 0, k == 3 * L2 / 8, k > 0):
        return show(a**2 / (3 * k) == a**2 * 8 / (9 * L2))


@theorem
def nine_sixteenths_times_eight_over_nine_is_one_half():
    """(9/16) * (8/9) = 1/2:  the common factor 9/8 cancels to 1/2.

    Pure exact rational arithmetic; no unknown enters, so this is the constant heart of the
    cancellation step.
    """
    return show((9 / 16) * (8 / 9) == 1 / 2)


@theorem
def g0397_dip_constant_reduction():
    """Under L2 > 0, k = 3*L2/8, k > 0, a^2 = (9/16)*b*M^2:  a^2/(3*k) = b*M^2/(2*L2).

    Substitute k: 3*k = 9*L2/8, so a^2/(3*k) = a^2 * 8/(9*L2).  Substitute a^2 = (9/16)*b*M^2
    and cancel 9/8: (9/16)*8/9 = 1/2, leaving b*M^2/(2*L2).  These are exactly the hypotheses of
    the micro-implication, and the conclusion is stated unchanged.
    """
    with given(L2 > 0, k == 3 * L2 / 8, k > 0, a**2 == (9 / 16) * b * M**2):
        return show(a**2 / (3 * k) == b * M**2 / (2 * L2))
