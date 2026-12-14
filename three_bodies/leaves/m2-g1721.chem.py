"""Micro-obligation g1721: a positive lower bound makes Delta nonzero.

Canonical micro-obligation g1721, serving consumers P2-10, P2-08, P2-11 and P2-09 under the
children `P2 — Certify equality at the escape threshold` (leaf
b4-p-parabolic-b2-computable-separation-equivalence) and `P` under parent Q (sub-nodes P1, P2,
P3).  Ledger entry: undefined.

Exact hypotheses:

    e >= 0,   Delta - A <= e,   A - Delta <= e,   A > e.

Exact conclusion:

    Delta != 0.

Single step:  Delta >= A - e > 0, so Delta != 0.

The bound `A - Delta <= e` rearranges to `Delta >= A - e`, and `A > e` gives `A - e > 0`, so
`Delta` is above a positive number and cannot be zero.  The remaining two antecedents,
`e >= 0` and `Delta - A <= e`, are part of the stated hypotheses and are carried as givens
even though the single step does not need them.

Joins made by reading (no program checks them): none.  Every step is exact order arithmetic
over the reals.  No source is used, no float is used, there is no definite integral (A06), no
trigonometry (A15), and no wave-integral composition.  No `sorry`.
"""

from chemlean import *

# The three unknowns of the micro-implication.  `e`, `A` and `Delta` are names, not values;
# nothing is assumed about them outside the four antecedents of the obligation.
e = unknown("e")
A = unknown("A")
Delta = unknown("Delta")


@theorem
def the_lower_bound_on_delta():
    """From A - Delta <= e: Delta >= A - e.

    This is the rearrangement in the single step: `A - Delta <= e` gives `-Delta <= e - A`,
    that is `Delta >= A - e`.
    """
    with given(A - Delta <= e):
        return show(Delta >= A - e)


@theorem
def A_minus_e_is_above_zero():
    """From A > e: A - e > 0.

    This is the second half of the single step: `A > e` means `A - e` is positive.
    """
    with given(A > e):  # noqa: SIM300 -- the antecedent is written as stated
        return show(A - e > 0)


@theorem
def g1721_delta_is_nonzero():
    """The micro-obligation, with exactly its four antecedents: Delta != 0.

    The antecedents are `e >= 0`, `Delta - A <= e`, `A - Delta <= e` and `A > e`, and nothing
    else.  From `A - Delta <= e` come `Delta >= A - e`; from `A > e` comes `A - e > 0`; so
    `Delta >= A - e > 0` and `Delta` is not zero.  The two supporting theorems are used by
    name; each was given a hypothesis that follows from the givens here.
    """
    with (
        given(e >= 0),
        given(Delta - A <= e, A - Delta <= e),
        given(
            A > e  # noqa: SIM300 -- the antecedent is written as stated
        ),
    ):
        return show(
            Delta != 0,
            using=[the_lower_bound_on_delta(), A_minus_e_is_above_zero()],
        )
