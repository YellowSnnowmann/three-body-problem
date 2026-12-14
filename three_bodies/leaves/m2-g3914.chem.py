"""Micro-obligation g3914, serving consumer R-E02 (the margin of node R under parent B).

Canonical micro-obligation g3914, serving consumer R-E02 of the R split in
`three_bodies/leaves/m1-extract-r.md` (row "R-E02. Energy split gives the margin").

Exact hypotheses:
    E = T_total - U_total;  T_total = T_pair + T_Y;  U_total = U_pair + pot;
    E_pair = T_pair - U_pair;  u = E_pair - E;  T_Y >= 0.
Exact conclusion:
    u = pot - T_Y,  and in particular  u <= pot.
Single step:
    substitute E_pair and E into u = E_pair - E; the T_pair and U_pair terms cancel; then
    T_Y >= 0 gives u <= pot.

Read as the row it serves.  u is the inner-pair energy E_pair minus the total energy E; pot is
the far body's contribution to the potential, T_Y its motion about the pair.  The equality
u = pot - T_Y is the energy split, and it says the margin is the far potential less the far
motion.  This file proves only that scalar algebra; it makes no claim that either energy is
finite, that a turn exists, or that the margin is positive.

What this program checks, exactly, under the stated assumptions:
  * `the_energy_split_is_the_far_potential_less_the_far_motion`: under the five energy
    equalities it shows u == pot - T_Y.  This is the cancellation, without the sign of T_Y.
  * `g3914`: under all six antecedents it shows both u == pot - T_Y and u <= pot.  The order
    half is the only place T_Y >= 0 is used.
  * `an_exact_instance_satisfies_the_hypotheses_and_conclusion`: one exact rational instance
    meeting every antecedent and both parts of the conclusion.

What this program does NOT claim:
  * It does not prove RETURN, a radius bound, or any dynamical fact of node R.  It is the one
    scalar implication the consumer R-E02 takes from the micro-obligation.
  * No `sorry`, no hand join, no cited source, no A06 or A15 route, no wave-integral
    composition, no float, and no hidden desired conclusion in the givens.  The antecedents are
    exactly the six equalities and inequality above, and no case is weakened or dropped.

Joins by reading: none beyond the statement of the micro-obligation.  The names E, E_pair,
T_pair, U_pair, T_total, U_total, T_Y, pot, u are the symbols of the R-E02 row; the algebra
holds for any real values of them.
"""

from fractions import Fraction as Q

from chemlean import *

# The exact antecedents as symbols.  `T_Y` carries no domain sign: `T_Y >= 0` is one of the
# six antecedents and is supplied as an explicit `given` in `g3914`, not silently by the symbol.
_energy = unknown("E")
_pair_energy = unknown("E_pair")
_pair_motion = unknown("T_pair")
_pair_pull = unknown("U_pair")
_total_motion = unknown("T_total")
_total_pull = unknown("U_total")
_far_motion = unknown("T_Y")
_far_pull = unknown("pot")
_u = unknown("u")


# --- The equality half: the cancellation, with no sign of T_Y ------------------------------------


@theorem
def the_energy_split_is_the_far_potential_less_the_far_motion():
    """E = T_total - U_total, T_total = T_pair + T_Y, U_total = U_pair + pot,
    E_pair = T_pair - U_pair, u = E_pair - E  ==>  u = pot - T_Y.

    Substitute E_pair and E, cancel T_pair and U_pair, and read off the difference.  This is
    the equality of the micro-obligation, isolated so it is clear that `T_Y >= 0` is not
    needed for it.
    """
    with given(
        _energy == _total_motion - _total_pull,
        _total_motion == _pair_motion + _far_motion,
        _total_pull == _pair_pull + _far_pull,
        _pair_energy == _pair_motion - _pair_pull,
        _u == _pair_energy - _energy,
    ):
        return show(_u == _far_pull - _far_motion)


# --- The micro-implication ----------------------------------------------------------------------


@theorem
def g3914():
    """E = T_total - U_total, T_total = T_pair + T_Y, U_total = U_pair + pot,
    E_pair = T_pair - U_pair, u = E_pair - E, T_Y >= 0  ==>  u = pot - T_Y and u <= pot.

    The equality is the cancellation above.  Since u = pot - T_Y and T_Y >= 0, the difference
    pot - u = T_Y is not below zero, hence u <= pot.  These are exactly the two conclusions of
    g3914 and exactly the six antecedents above.
    """
    with given(
        _energy == _total_motion - _total_pull,
        _total_motion == _pair_motion + _far_motion,
        _total_pull == _pair_pull + _far_pull,
        _pair_energy == _pair_motion - _pair_pull,
        _u == _pair_energy - _energy,
        _far_motion >= 0,
    ):
        return show(_u == _far_pull - _far_motion) and show(_u <= _far_pull)


# --- Non-vacuity: an exact rational instance of the hypotheses and the conclusion ---------------

E0, EP0, TP0, UP0, TT0, UT0, TY0, POT0, U0 = (
    Q(-3),
    Q(-2),
    Q(1),
    Q(3),
    Q(2),
    Q(5),
    Q(1),
    Q(2),
    Q(1),
)


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """E = -3, E_pair = -2, T_pair = 1, U_pair = 3, T_total = 2, U_total = 5, T_Y = 1,
    pot = 2, u = 1: the six antecedents hold, and u = pot - T_Y = 1 <= 2 = pot."""
    return (
        E0 == TT0 - UT0
        and TT0 == TP0 + TY0
        and UT0 == UP0 + POT0
        and EP0 == TP0 - UP0
        and U0 == EP0 - E0
        and TY0 >= 0
        and U0 == POT0 - TY0
        and U0 <= POT0
    )


@main
def show_it():
    print("g3914 checked")
