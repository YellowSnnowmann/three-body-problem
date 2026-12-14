"""Leaf m2-g1364: the potential-sum bound U <= M/d0 (micro-obligation g1364).

Canonical micro-obligation g1364, serving consumer child
`s2-compact-tail-omega-limit under parent S2 (the infinite compact tail and its
omega-limit set)`, obligation S2CT-11 in the ledger
`three_bodies/leaves/m1-extract-s2-compact-tail-omega-limit.md`.

Exact hypotheses (all of them, and nothing else):

    d0 > 0;
    U = u12 + u13 + u23;
    u12 <= M12/d0,  u13 <= M13/d0,  u23 <= M23/d0;
    M = M12 + M13 + M23.

Exact conclusion:

    U <= M/d0.

Single step (as in the ledger): add the three inequalities and substitute U and M,

    u12 + u13 + u23 <= M12/d0 + M13/d0 + M23/d0 = (M12 + M13 + M23)/d0 = M/d0,

so U <= M/d0.  No case is split off; the three paired inequalities hold for every
value of the six numerators, and adding them is a single order step.

Joins made by reading: none.  This is order arithmetic on real numbers under the
four stated groups of hypotheses.  There is no flow, no pair geometry, no cited
source, no integral (A06), no trigonometry (A15), no wave-integral composition and
no composition with another leaf.  No `sorry` is used, no desired conclusion is put
into the givens, and no number is a float: the worked example uses exact rationals.
"""

from chemlean import *


@theorem
def g1364_potential_sum_bound():
    """d0 > 0, U = u12 + u13 + u23, u12 <= M12/d0, u13 <= M13/d0, u23 <= M23/d0 and
    M = M12 + M13 + M23 give U <= M/d0.

    Add the three termwise inequalities,

        u12 + u13 + u23 <= M12/d0 + M13/d0 + M23/d0,

    combine the right side over the common positive denominator d0,

        M12/d0 + M13/d0 + M23/d0 = (M12 + M13 + M23)/d0,

    and put in U = u12 + u13 + u23 and M = M12 + M13 + M23.  The example
    d0 = 1, u12 = u13 = u23 = 1, M12 = M13 = M23 = 1, U = 3, M = 3 meets every
    hypothesis (each 1 <= 1/1 holds with equality, 1 + 1 + 1 = 3 on both sides).
    """
    d0 = unknown("d0")
    U = unknown("U")
    M = unknown("M")
    u12 = unknown("u12")
    u13 = unknown("u13")
    u23 = unknown("u23")
    M12 = unknown("M12")
    M13 = unknown("M13")
    M23 = unknown("M23")
    with (
        given(d0 > 0),
        given(
            u12 + u13 + u23 == U,
            u12 <= M12 / d0,
            u13 <= M13 / d0,
            u23 <= M23 / d0,
            M12 + M13 + M23 == M,
            example=[
                d0 == 1,
                U == 3,
                M == 3,
                u12 == 1,
                u13 == 1,
                u23 == 1,
                M12 == 1,
                M13 == 1,
                M23 == 1,
            ],
        ),
    ):
        return show(M / d0 >= U)


# Prints the statement the file proves, for the leaf record.
@main
def report():
    print("g1364: d0 > 0, U = u12 + u13 + u23, u_ij <= M_ij/d0, M = M12 + M13 + M23")
    print("implies U <= M/d0")
