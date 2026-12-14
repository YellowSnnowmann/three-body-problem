"""Micro-obligation g1378, serving consumer CB-06 (child m0-confinement-bound under M0).

Canonical micro-obligation g1378, serving consumer CB-06 of the micro-ledger in
`three_bodies/leaves/m1-extract-m0-confinement-bound.md` (row "CB-06").  The obligation
belongs to Group A of that ledger, part (a) `g < a` at every time.

Exact hypotheses:
    T >= 0;  U = T + e.
Exact conclusion:
    e <= U.
Single step:
    add e to T >= 0:  e <= T + e = U.

Read as the row it serves.  e = -E is the energy magnitude, U the potential sum, and T the
kinetic energy in the centre frame.  The energy split `U = T + e` with `T >= 0` is the read
join D-CB-01 of the ledger; it enters only as the two antecedents here and is not derived.
This file proves only the scalar implication; it makes no claim that T is actually
nonnegative, that the split holds for a real motion, or that any bound on g follows.

What this program checks, exactly, under the stated assumptions:
  * `adding_e_to_a_nonnegative_does_not_decrease_it`: under `T >= 0` it shows
    `e <= T + e`.  This is the one step with the equality not yet substituted.
  * `g1378`: under `T >= 0` and `U = T + e` it shows both `e <= T + e` and `e <= U`.  The
    second is the literal conclusion, obtained by substituting the equality into the first.
  * `an_exact_instance_satisfies_the_hypotheses_and_conclusion`: one exact rational instance
    meeting both antecedents and the conclusion, so the antecedents are consistent.

What this program does NOT claim:
  * It does not prove part (a), the child m0-confinement-bound, or node M0, and it closes no
    node.  It is the one scalar implication the consumer CB-06 takes from the ledger.
  * No `sorry`, no hand join, no cited source, no A06 or A15 route, no wave-integral
    composition, no float, and no hidden desired conclusion in the givens.  The antecedents
    are exactly `T >= 0` and `U = T + e`, and no case is weakened or dropped.

Joins by reading: the reading of T, U, e as the kinetic energy, potential sum and energy
magnitude is not checked; the algebra holds for any real values of them.  The equality
`U = T + e` is the ledger's D-CB-01 join, supplied as an antecedent and never derived here.
"""

from fractions import Fraction as Q

from chemlean import *

# The exact antecedents as symbols.  Neither `T >= 0` nor `U = T + e` is carried by a symbol
# bound or definition: both are supplied as explicit `given` facts in the theorems below.
T = unknown("T")
U = unknown("U")
e = unknown("e")


# --- The one step, before substituting the equality ---------------------------------------


@theorem
def adding_e_to_a_nonnegative_does_not_decrease_it():
    """T >= 0  ==>  e <= T + e.

    `T >= 0` is the difference `(T + e) - e`, so adding `e` to `T >= 0` gives `e <= T + e`.
    This is the one step of CB-06 with the equality still to be substituted.
    """
    with given(T >= 0):
        return show(e <= T + e)


# --- The micro-implication ----------------------------------------------------------------


@theorem
def g1378():
    """T >= 0, U = T + e  ==>  e <= T + e and e <= U.

    The first claim is the step above.  The second substitutes `U = T + e` into it, which is
    exactly the conclusion `e <= U`.  These are exactly the two antecedents of CB-06.
    """
    with given(T >= 0, U == T + e):  # noqa: SIM300 (the obligation states U = T + e)
        return show(e <= T + e) and show(e <= U)


# --- Non-vacuity: an exact rational instance of the antecedents and the conclusion --------


T0, e0, U0 = Q(1), Q(2), Q(3)


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """T = 1, e = 2, U = 3: T >= 0 and U = T + e, and e = 2 <= 3 = U."""
    return T0 >= 0 and U0 == T0 + e0 and e0 <= U0  # noqa: SIM300 (the row states U = T + e)


@main
def show_it():
    print("g1378 checked")
