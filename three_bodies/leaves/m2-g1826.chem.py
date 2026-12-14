"""Micro-obligation g1826 for consumer HMS-12 (child h5-hyperbolic-max-step).

Exact hypotheses:
    j >= L;  n - j >= L.
Exact conclusion:
    min(j, n - j) >= L.
Single step:
    both j and n - j are >= L, so their minimum is >= L.

Read as the row it serves.  j is a count of one side of a step and n - j the count of the
other; L is the lower bound each side is required to reach.  The conclusion says the smaller
of the two sides still reaches L.  This file proves only that scalar implication between a
pair of lower bounds and a lower bound on their minimum; it makes no claim that j, n or L are
integers, that a step exists, or that either side is positive.

What this program checks, exactly, under the stated assumptions:
  * `a_lower_bound_on_both_of_two_quantities_bounds_their_minimum`: for any two quantities a
    and b with a >= L and b >= L, it shows min(a, b) >= L.  This isolates the step, with no
    reference to j, n or how the two quantities arise.
  * `g1826`: under exactly the two antecedents it shows min(j, n - j) >= L.  This is the
    literal micro-implication.
  * `exact_instances_cover_both_orderings_and_the_tie`: three exact rational instances of the
    antecedents and the conclusion, one for j < n - j, one for j > n - j, and one for
    j == n - j, so the two branches of the minimum and their boundary are all witnessed.

What this program does NOT claim:
  * It does not prove any geometric, dynamical or counting fact of the hyperbolic max step.
    It is the one scalar implication the consumer HMS-12 takes from the micro-obligation.
  * No `sorry`, no hand join, no cited source, no A06 or A15 route, no wave-integral
    composition, no float, and no hidden desired conclusion in the givens.  The antecedents
    are exactly the two inequalities above, and no case is weakened or dropped.

Joins by reading: none beyond the statement of the micro-obligation.  The names j, n, L are
the symbols of the HMS-12 row; the inequality min(j, n - j) >= L holds for any real values of
them meeting the two hypotheses, whatever the reading of j and n - j as counts.
"""

from fractions import Fraction as Q

from chemlean import *

# The exact antecedents as symbols.  No sign, integrality or ordering is built into any
# symbol: `j >= L` and `n - j >= L` are the two antecedents, and nothing else is assumed.
_j = unknown("j")
_n = unknown("n")
_L = unknown("L")


# --- The isolated step: a lower bound on both quantities bounds their minimum ---------------


@theorem
def a_lower_bound_on_both_of_two_quantities_bounds_their_minimum():
    """a >= L, b >= L  ==>  min(a, b) >= L.

    Split on which of a and b is the smaller.  If a <= b then min(a, b) = a >= L; if b <= a
    then min(a, b) = b >= L.  Both branches give the same bound, and together they cover
    every pair of reals, including the tie a == b.  This is the step of the micro-obligation
    with the particular quantities j and n - j abstracted away.
    """
    a = unknown("a")
    b = unknown("b")
    with given(a >= _L, b >= _L):
        return show(min(a, b) >= _L)


# --- The micro-implication -------------------------------------------------------------------


@theorem
def g1826():
    """j >= L, n - j >= L  ==>  min(j, n - j) >= L.

    Apply the preceding step to the two quantities j and n - j.  Both are at least L by the
    two antecedents, so their minimum is at least L.  These are exactly the two hypotheses
    and exactly the one conclusion of g1826.
    """
    with given(_j >= _L, _n - _j >= _L):
        return show(min(_j, _n - _j) >= _L)


# --- Non-vacuity: exact instances in both branch orders and at the tie -----------------------

# (j, n, L) with j < n - j, j > n - j, and j == n - j respectively.  L is met exactly in
# the tie and strictly on the two open branches.
J_LOW, N_LOW, L_LOW = Q(3), Q(8), Q(2)
J_HIGH, N_HIGH, L_HIGH = Q(5), Q(8), Q(2)
J_TIE, N_TIE, L_TIE = Q(4), Q(8), Q(4)


@theorem
def exact_instances_cover_both_orderings_and_the_tie():
    """j = 3, n = 8, L = 2 (j < n - j); j = 5, n = 8, L = 2 (j > n - j); j = 4, n = 8,
    L = 4 (j == n - j).  In each, both antecedents hold and min(j, n - j) >= L."""
    return (
        J_LOW >= L_LOW
        and N_LOW - J_LOW >= L_LOW
        and min(J_LOW, N_LOW - J_LOW) >= L_LOW
        and J_HIGH >= L_HIGH
        and N_HIGH - J_HIGH >= L_HIGH
        and min(J_HIGH, N_HIGH - J_HIGH) >= L_HIGH
        and J_TIE >= L_TIE
        and N_TIE - J_TIE >= L_TIE
        and min(J_TIE, N_TIE - J_TIE) >= L_TIE
        and min(J_TIE, N_TIE - J_TIE) == L_TIE
    )


@main
def show_it():
    print("g1826 checked")
