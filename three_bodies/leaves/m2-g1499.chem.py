"""Leaf m2-g1499: speed bound from one kinetic term, S2CT-13.

Canonical micro-obligation g1499, consumer S2CT-13 of the child
`s2-compact-tail-omega-limit` (under parent S2, the infinite compact tail and its
omega-limit set), of LEAF_B.md.  Row S2CT-13 of
m1-extract-s2-compact-tail-omega-limit.md.

Exact hypotheses (all of them, and nothing else):

    m1 > 0;
    (1/2)*m1*v1sq <= T;
    T <= Tmax.

Exact conclusion:

    v1sq <= 2*Tmax/m1.

Single step (as in the ledger row): combine the two inequalities to
`(1/2)*m1*v1sq <= Tmax`, then multiply by `2/m1 > 0`, which is positive because
`m1 > 0`.

WHAT THIS FILE PROVES
  * `the_energy_is_at_most_Tmax`: under the two inequalities, transitivity of `<=`
    gives `(1/2)*m1*v1sq <= Tmax`.  This is the combination step.
  * `the_mass_division_keeps_the_bound`: under `m1 > 0` and
    `(1/2)*m1*v1sq <= Tmax`, dividing by the positive `m1/2` gives
    `v1sq <= 2*Tmax/m1`.  This is the multiplication by `2/m1`.
  * `g1499`: the micro-obligation itself, under exactly the three listed
    hypotheses, giving `v1sq <= 2*Tmax/m1`.
  * `an_exact_instance_meets_the_hypotheses_and_conclusion`: an exact rational
    instance meeting every antecedent and the conclusion, so the antecedent set is
    not empty.

WHAT THIS PROGRAM DOES NOT CLAIM
  * It does not close the physical use of S2CT-13 in the child, nor the child
    `s2-compact-tail-omega-limit`.  S2CT-13 is its pure order-algebra fragment: the
    derivation that produces `T` and `Tmax` (the kinetic upper bound, S2CT-12, and
    the potential sum, S2CT-10 and S2CT-11) is a separate obligation and is not
    touched here.
  * No `sorry`, no hand join, no cited source, no A06 (FTC2), no A15 (symbolic
    trigonometry), no composition with another leaf/obligation, and no float.  No
    desired conclusion is written as a hypothesis, and no case is dropped or
    weakened.  The conclusion is exactly the stated one.

Joins made by reading: none between checked claims.  `m1`, `v1sq`, `T` and `Tmax`
are arbitrary reals carrying only the three stated hypotheses.  Reading `v1sq` as
the squared speed of the first body and `T` as the kinetic energy is a physical
identification, not a join between proved claims, and nothing here rests on it.
"""

from fractions import Fraction as Q

from chemlean import *

# The four real numbers of the micro-obligation.  No sign is assumed for `v1sq`, `T` or
# `Tmax`; the only positivity is the stated `m1 > 0`.
m1 = unknown("m1")
v1sq = unknown("v1sq")
T = unknown("T")
Tmax = unknown("Tmax")


@theorem
def the_energy_is_at_most_Tmax():
    """(1/2)*m1*v1sq <= T and T <= Tmax give (1/2)*m1*v1sq <= Tmax.

    Transitivity of `<=`: the bottom of the first inequality `(1/2)*m1*v1sq` is at
    most `T`, and `T` is at most `Tmax`.  This is the combination step.
    """
    with given(m1 > 0, 1 / 2 * m1 * v1sq <= T, T <= Tmax):  # noqa: SIM300
        return show(1 / 2 * m1 * v1sq <= Tmax)


@theorem
def the_mass_division_keeps_the_bound():
    """m1 > 0 and (1/2)*m1*v1sq <= Tmax give v1sq <= 2*Tmax/m1.

    Divide the inequality by the positive `m1/2`, equivalently multiply it by
    `2/m1 > 0`.  `m1 > 0` is what makes the divisor positive and the direction of
    the inequality survive.  This is the multiplication step.
    """
    with given(m1 > 0, 1 / 2 * m1 * v1sq <= Tmax):
        return show(v1sq <= 2 * Tmax / m1)


@theorem
def g1499():
    """m1 > 0; (1/2)*m1*v1sq <= T; T <= Tmax  ==>  v1sq <= 2*Tmax/m1.

    The exact conclusion of g1499, the order-algebra step S2CT-13.  The combination
    step gives `(1/2)*m1*v1sq <= Tmax`; the multiplication step, which uses
    `m1 > 0`, gives the conclusion.
    """
    with given(m1 > 0, 1 / 2 * m1 * v1sq <= T, T <= Tmax):  # noqa: SIM300
        return show(v1sq <= 2 * Tmax / m1, using=[1 / 2 * m1 * v1sq <= Tmax])


# --- Non-vacuity: an exact instance of the hypotheses and the conclusion -----------------------
#
# m1 = 2, v1sq = 1, T = 2, Tmax = 3.  Then
#   (1/2)*m1*v1sq = 1 <= T = 2,
#   T = 2 <= Tmax = 3,
#   m1 = 2 > 0,
# and the conclusion v1sq = 1 <= 2*Tmax/m1 = 3 holds.  Every antecedent is met and
# the conclusion is true, so the implication is not vacuous.

M1, V1SQ, T0, TMAX = Q(2), Q(1), Q(2), Q(3)


@theorem
def an_exact_instance_meets_the_hypotheses_and_conclusion():
    """The exact instance m1 = 2, v1sq = 1, T = 2, Tmax = 3 meets every antecedent."""
    return M1 > 0 and 1 / 2 * M1 * V1SQ <= T0 and T0 <= TMAX and V1SQ <= 2 * TMAX / M1
