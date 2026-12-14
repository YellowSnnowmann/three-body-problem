"""Micro-obligation g0888, serving consumer H21R-10 (child `h21-return-map-differentiated`).

Canonical micro-obligation g0888, serving consumer H21R-10 of the H21 return-map split in
`three_bodies/leaves/m1-extract-h21-return-map-differentiated.md` (row
"H21R-10. The `p^12` costs in the chart").

Exact hypotheses:
    p > 0.
Exact conclusion:
    p^12 / p^3 = p^9,   p * p^12 / p^3 = p^10,   p^9 / p^2 = p^7.
Single step:
    exponent arithmetic; cancel the powers of p > 0.

Read as the row it serves.  p is the small chart parameter of the slow return map; the three
equalities are the per-unit-time power counts that the chart keeps track of.  This file proves
only that scalar exponent arithmetic; it makes no claim that any chart exists, that a return map
is smooth, or that any coefficient is bounded.

What this program checks, exactly, under the stated assumption:
  * `twelve_over_three_is_nine`: under p > 0 it shows p^12 / p^3 == p^9.
  * `times_p_is_ten`: under p > 0 it shows p * p^12 / p^3 == p^10.
  * `nine_over_two_is_seven`: under p > 0 it shows p^9 / p^2 == p^7.
  * `g0888`: under exactly p > 0 it shows all three conclusions together.  This is the literal
    micro-implication.
  * `an_exact_instance_satisfies_the_hypotheses_and_conclusion`: one exact rational instance
    meeting the antecedent and all three conclusions.

What this program does NOT claim:
  * It does not prove the child, the return map, any smoothness, or any `p^12` chart cost.  It
    is the one scalar power-arithmetic implication the consumer H21R-10 takes from the
    micro-obligation.
  * No `sorry`, no hand join, no cited source, no A06 or A15 route, no wave-integral
    composition, no float, and no hidden desired conclusion in the givens.  The antecedent is
    exactly `p > 0`, and no case is weakened or dropped.

Joins by reading: none beyond the statement of the micro-obligation.  The three equalities are
the row H21R-10 of `m1-extract-h21-return-map-differentiated.md`, unchanged.
"""

from fractions import Fraction as Q

from chemlean import *

# The exact antecedent as a symbol.  `p` carries no domain sign: `p > 0` is the one antecedent
# and is supplied as an explicit `given` in the theorems below, not silently by the symbol.
_p = unknown("p")


# --- The three per-unit-time power counts -------------------------------------------------------


@theorem
def twelve_over_three_is_nine():
    """Under p > 0:  p^12 / p^3 = p^9.

    Cancel the common factor p^3 = p^3; what is left is p^(12-3) = p^9.  This is the first
    conclusion of g0888.
    """
    with given(_p > 0):
        return show(_p**12 / _p**3 == _p**9)


@theorem
def times_p_is_ten():
    """Under p > 0:  p * p^12 / p^3 = p^10.

    The factor p raises the exponent by one: p^(1+12-3) = p^10.  This is the second conclusion
    of g0888.
    """
    with given(_p > 0):
        return show(_p * _p**12 / _p**3 == _p**10)


@theorem
def nine_over_two_is_seven():
    """Under p > 0:  p^9 / p^2 = p^7.

    Cancel the common factor p^2; what is left is p^(9-2) = p^7.  This is the third conclusion
    of g0888.
    """
    with given(_p > 0):
        return show(_p**9 / _p**2 == _p**7)


# --- The micro-implication ----------------------------------------------------------------------


@theorem
def g0888():
    """p > 0  ==>  p^12 / p^3 = p^9 and p * p^12 / p^3 = p^10 and p^9 / p^2 = p^7.

    The three exponent counts above, which hold for the one antecedent p > 0.  These are exactly
    the three conclusions of g0888 and exactly the one antecedent of the micro-implication.
    """
    with given(_p > 0):
        return (
            show(_p**12 / _p**3 == _p**9)
            and show(_p * _p**12 / _p**3 == _p**10)
            and show(_p**9 / _p**2 == _p**7)
        )


# --- Non-vacuity: an exact rational instance of the hypotheses and the conclusions --------------


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """p = 2:  p > 0 and all three conclusions hold.

    One exact rational value meeting the antecedent and each equality, so the hypotheses are
    satisfiable together.  This is not a proof for all p; `g0888` is.
    """
    P = Q(2)
    return (
        show(P > 0)
        and show(P**12 / P**3 == P**9)
        and show(P * P**12 / P**3 == P**10)
        and show(P**9 / P**2 == P**7)
    )
