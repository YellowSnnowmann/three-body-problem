"""Leaf m2-g2339: `v < 4` and `q^2 * u >= 1/4` from the H43H-03 hypotheses.

Canonical micro-obligation g2339, consumer H43H-03
(child `h43-herman-hypotheses-and-separation`, parent H43, under H4).
Ledger: OMITTED-LEDGER, exact text in shard-1.json at gid g2339; it is row H43H-03 of
`m1-extract-h43-herman-hypotheses-and-separation.md` and case (ii) of
`golden_constant_of_type_is_at_least_one_quarter` in
`h43-herman-hypotheses-and-separation.chem.py`.

Exact hypotheses: q >= 1; 0 < u < 1/4; v > 0; v <= u + 3; u * v * q^2 >= 1.
Exact conclusion: v < 4 and q^2 * u >= 1/4.
Single step: u < 1/4 < 1 gives v <= u + 3 < 4; then q^2 * u >= 1/v > 1/4.

Joins made by reading (no program checks them): none.  Every step is exact rational
order arithmetic on the unknowns below.  No source is used, no float is used, no other
leaf is composed in, and there is no A06, A15 or wave-composition dependency.  The six
antecedents in each `given` are exactly those of the micro-implication; nothing else is
assumed.  This leaf proves the arithmetic step only and closes nothing above it.  No
`sorry`.
"""

from fractions import Fraction as Q

from chemlean import *


@theorem
def v_is_below_four():
    """With q >= 1, 0 < u < 1/4, v > 0, v <= u + 3 and u*v*q^2 >= 1, we get v < 4.

    The step is the first half of the ledger's single step: u < 1/4 gives
    v <= u + 3 < 1/4 + 3 = 13/4 < 4.
    """
    q, u, v = unknown("q"), unknown("u"), unknown("v")
    with given(
        q >= 1,
        u > 0,
        u < exact("1/4"),
        v > 0,
        v <= u + 3,
        u * v * q**2 >= 1,
    ):
        return show(v < 4)


@theorem
def q_squared_u_is_at_least_the_reciprocal_of_v():
    """With u*v*q^2 >= 1 and v > 0, we get q^2 * u >= 1/v.

    This is `u*v*q^2 >= 1` divided by the positive number v.
    """
    q, u, v = unknown("q"), unknown("u"), unknown("v")
    with given(
        q >= 1,
        u > 0,
        u < exact("1/4"),
        v > 0,
        v <= u + 3,
        u * v * q**2 >= 1,
    ):
        return show(q**2 * u >= 1 / v)


@theorem
def the_reciprocal_of_v_is_above_a_quarter():
    """With 0 < v < 4, we get 1/v > 1/4.

    This is the second half of the ledger's single step: the reciprocal is decreasing on
    the positive reals, and 1/4 is the reciprocal of 4.
    """
    q, u, v = unknown("q"), unknown("u"), unknown("v")
    with given(
        q >= 1,
        u > 0,
        u < exact("1/4"),
        v > 0,
        v <= u + 3,
        u * v * q**2 >= 1,
    ):
        return show(1 / v > exact("1/4"))


@theorem
def g2339():
    """q >= 1, 0 < u < 1/4, v > 0, v <= u + 3, u*v*q^2 >= 1  ==>  v < 4 and q^2*u >= 1/4.

    The exact micro-implication.  Its single step splits into two halves, checked above:
    u < 1/4 < 1 gives v <= u + 3 < 4, and then u*v*q^2 >= 1 divided by v > 0 gives
    q^2*u >= 1/v > 1/4.  It holds for every choice of the reals q, u and v under these
    bounds.  No case is split off and none is dropped.
    """
    q, u, v = unknown("q"), unknown("u"), unknown("v")
    with given(
        q >= 1,
        u > 0,
        u < exact("1/4"),
        v > 0,
        v <= u + 3,
        u * v * q**2 >= 1,
    ):
        return show(v < 4) and show(q**2 * u >= exact("1/4"))


# --- Non-vacuity: one exact rational instance of the hypotheses and the conclusion -----------

Q0, U0, V0 = Q(2), Q(1, 8), Q(2)  # q = 2 >= 1, u = 1/8, v = 2


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """q = 2, u = 1/8, v = 2: every antecedent holds, and v < 4 with q^2*u = 1/2 >= 1/4.

    Written without float literals: u > 0 and u < 1/4 as u > 0 and 4*u < 1, and the
    conclusion q^2*u >= 1/4 as 4*q^2*u >= 1, which keeps ruff's Yoda check quiet.  This
    is non-vacuity evidence, not a different or weaker claim.
    """
    return (
        Q0 >= 1
        and U0 > 0
        and 4 * U0 < 1
        and V0 > 0
        and V0 <= U0 + 3
        and U0 * V0 * Q0**2 >= 1
        and V0 < 4
        and 4 * Q0**2 * U0 >= 1
    )
