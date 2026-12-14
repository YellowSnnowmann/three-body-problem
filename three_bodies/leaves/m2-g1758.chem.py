"""Leaf m2-g1758: kinetic upper bound, S2CT-12.

Canonical micro-obligation g1758, consumer S2CT-12 of the child
`s2-compact-tail-omega-limit` (under parent S2, the infinite compact tail and its
omega-limit set), of LEAF_B.md.  Row S2CT-12 of
m1-extract-s2-compact-tail-omega-limit.md.

Exact hypotheses (all of them, and nothing else):

    E = T - U;
    U <= Umax.

Exact conclusion:

    T <= E + Umax.

Single step (as in the ledger row): from `E = T - U` get `T = E + U`; add the
inequality `U <= Umax` to `E` on both sides, giving `T = E + U <= E + Umax`.

WHAT THIS FILE PROVES
  * `kinetic_is_energy_plus_potential`: under `E = T - U`, rearranging gives
    `T = E + U`.  This is the substitution step.
  * `adding_energy_keeps_the_bound`: under `U <= Umax`, adding the same real `E`
    to both sides gives `E + U <= E + Umax`.  This is the addition step.
  * `g1758`: the micro-obligation itself, under exactly the two listed
    hypotheses, giving `T <= E + Umax`.
  * `an_exact_instance_meets_the_hypotheses_and_conclusion`: an exact rational
    instance meeting every antecedent and the conclusion, so the antecedent set is
    not empty.

WHAT THIS PROGRAM DOES NOT CLAIM
  * It does not close the physical use of S2CT-12 in the child, nor the child
    `s2-compact-tail-omega-limit`.  S2CT-12 is its pure algebra/order fragment:
    the derivation that produces `T` and `Umax` from the compact set (S2CT-10,
    S2CT-11) is a separate obligation and is not touched here.
  * No `sorry`, no hand join, no cited source, no A06 (FTC2), no A15 (symbolic
    trigonometry), no composition with another leaf/obligation, and no float.  No
    desired conclusion is written as a hypothesis, and no case is dropped or
    weakened.  The conclusion is exactly the stated one.

Joins made by reading: none between checked claims.  `E`, `T`, `U` and `Umax`
are arbitrary reals carrying only the two stated hypotheses.  The equality
`E = T - U` is an explicit antecedent of the micro-implication, not a hidden
desired conclusion; the program rearranges it to `T = E + U` before adding.
Reading `E` as total energy, `T` as kinetic energy and `U` as potential energy is
a physical identification, not a join between proved claims, and nothing here
rests on it.
"""

from fractions import Fraction as Q

from chemlean import *

# The four real numbers of the micro-obligation.  No sign is assumed for any of
# them; the only order fact is the stated `U <= Umax`.
E = unknown("E")
T = unknown("T")
U = unknown("U")
Umax = unknown("Umax")


@theorem
def kinetic_is_energy_plus_potential():
    """E = T - U gives T = E + U.

    Add `U` to both sides of the defining equality `E = T - U`.  This is the
    substitution step named in the ledger row.
    """
    with given(E == T - U):
        return show(T == E + U)


@theorem
def adding_energy_keeps_the_bound():
    """U <= Umax gives E + U <= E + Umax.

    Adding the same real `E` to both sides of an order inequality preserves it.
    This is the addition step named in the ledger row.
    """
    with given(U <= Umax):  # noqa: SIM300
        return show(E + U <= E + Umax)  # noqa: SIM300


@theorem
def g1758():
    """E = T - U; U <= Umax  ==>  T <= E + Umax.

    The exact conclusion of g1758, the algebra/order step S2CT-12.  The
    substitution step gives `T = E + U`; the addition step gives
    `E + U <= E + Umax`; hence `T <= E + Umax`.
    """
    with given(E == T - U, U <= Umax):  # noqa: SIM300
        return show(T <= E + Umax, using=[T == E + U, E + U <= E + Umax])  # noqa: SIM300


# --- Non-vacuity: an exact instance of the hypotheses and the conclusion -----------------------
#
# E = 1, T = 4, U = 3, Umax = 5.  Then
#   E = T - U = 4 - 3 = 1,
#   U = 3 <= Umax = 5,
# and the conclusion T = 4 <= E + Umax = 6 holds.  Every antecedent is met and
# the conclusion is true, so the implication is not vacuous.

E0, T0, U0, UMAX = Q(1), Q(4), Q(3), Q(5)


@theorem
def an_exact_instance_meets_the_hypotheses_and_conclusion():
    """The exact instance E = 1, T = 4, U = 3, Umax = 5 meets every antecedent."""
    return E0 == T0 - U0 and U0 <= UMAX and T0 <= E0 + UMAX
