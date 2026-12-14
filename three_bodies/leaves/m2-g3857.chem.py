"""Micro-obligation g3857 for consumer M1O-P3 (see m2-g3857.md).

Canonical micro-obligation g3857, serving consumer M1O-P3 of the mechanical micro-ledger
`three_bodies/leaves/m1-extract-m1o-outside-band-lyapunov.md` (child
`m1o-outside-band-lyapunov`, parent M1 in LEAF_B.md).  Its route name in that ledger is the
positivity of the floor and budget step `x := m/(2e) > 0`.

Exact hypotheses (both of them, and nothing else):

    e > 0,
    m > 0.

Exact conclusion:

    x := m/(2e) > 0.

Single step: numerator and denominator positive.  The numerator `m` is positive by hypothesis;
the denominator `2e` is positive because `e > 0` and `2 > 0`; a positive number divided by a
positive number is positive, so `x = m/(2e) > 0`.

Read as the row it serves.  In the ledger `x = m/(2e)` and `N0 = floor(x) + 1` are the only
floors used in the eligible budget rows M1O-A4..A11, and the antecedent `x > 0` is what gives
`floor(x) >= 0`, hence `N0 >= 1` (row M1O-A6).  This file proves only that scalar positivity;
it makes no claim about any floor, any trip, any orbit, or any dynamical fact of the child.

What this program checks, exactly, under the stated assumptions:
  * `the_denominator_two_e_is_positive`: e > 0  ==>  2 e > 0.  The denominator half of the
    single step, with the one antecedent `e > 0`.
  * `g3857_x_is_positive`: e > 0, m > 0, x := m/(2e)  ==>  x > 0.  The micro-obligation itself,
    under exactly its two antecedents and exactly its conclusion, with `x` defined by the
    quotient and not assumed anywhere.
  * `g3857_in_domain_form`: the same claim written with the two antecedents as domains
    (`above=0`), a cross-check on the encoding, not a different claim.
  * `an_exact_instance_meets_the_hypotheses_and_conclusion`: one exact rational instance
    (e = 1/2, m = 3/4, x = 3/4) meeting both antecedents, the definition of x, and the
    conclusion, so the antecedent set is not empty and the implication is not vacuously true.

What this program does NOT claim:
  * It does not prove that any floor exists, that any trip exists, or any dynamical fact of the
    child `m1o-outside-band-lyapunov`.  It is the one positivity step M1O-P3 takes from the
    micro-obligation.
  * No `sorry`, no hand join, no cited source, no A06 (FTC2), no A15 (symbolic trigonometry),
    no wave-integral composition, no float, and no desired conclusion hidden in the givens: the
    only antecedents are `e > 0` and `m > 0`, and `x` is defined as `m/(2e)`, never given.
  * No case is dropped or weakened: the claim is a single implication between real terms, and
    every real `e > 0`, `m > 0` is covered by the same exact arithmetic.

Joins by reading: none beyond the statement of the micro-obligation.  The symbols `e`, `m`, `x`
are the symbols of row M1O-P3; the sign arithmetic holds for any real values meeting the two
antecedents.
"""

from fractions import Fraction as Q

from chemlean import *

# --- The denominator half of the single step ---------------------------------------------------


@theorem
def the_denominator_two_e_is_positive():
    """e > 0  ==>  2 e > 0.

    The denominator `2 e` of `m/(2e)` is positive: `2 > 0` and `e > 0`, and a product of two
    positive numbers is positive.  The one antecedent is `e > 0`.
    """
    e = unknown("e")
    with given(e > 0):
        return show(2 * e > 0)


# --- The micro-implication ----------------------------------------------------------------------


@theorem
def g3857_x_is_positive():
    """e > 0, m > 0, x := m/(2e)  ==>  x > 0.

    The exact conclusion of g3857, the positivity of the floor argument of row M1O-P3.  The
    numerator `m` is positive and the denominator `2 e` is positive (the previous theorem), so
    their quotient `x` is positive.  These are exactly the two antecedents `e > 0` and `m > 0`,
    and exactly the conclusion `x = m/(2e) > 0`; `x` is defined here, not assumed.
    """
    e = unknown("e")
    m = unknown("m")
    with given(e > 0, m > 0):
        x = m / (2 * e)
        return show(x > 0, using=[the_denominator_two_e_is_positive()])


# --- The same claim in domain form (cross-check on the encoding) --------------------------------


@theorem
def g3857_in_domain_form():
    """With `e` and `m` above 0 as domains: x = m/(2e)  ==>  x > 0.

    The same claim as `g3857_x_is_positive`, with the two antecedents encoded as `above=0`
    domains rather than a `given` block.  This checks that both encodings of the same
    micro-implication agree; it is not a stronger or weaker statement.
    """
    e = unknown("e_d", above=0)
    m = unknown("m_d", above=0)
    x = m / (2 * e)
    return show(x > 0)


# --- Non-vacuity: an exact rational instance of the hypotheses and the conclusion ---------------


E0, M0 = Q(1, 2), Q(3, 4)
X0 = M0 / (2 * E0)


@theorem
def an_exact_instance_meets_the_hypotheses_and_conclusion():
    """e = 1/2, m = 3/4, so x = m/(2e) = 3/4: both antecedents and the conclusion hold.

    Check: 1/2 > 0; 3/4 > 0; x = (3/4)/(2 * 1/2) = (3/4)/1 = 3/4 > 0.  The return value
    verifies each of them exactly in rational arithmetic, so the antecedent set is not empty
    and the implication is not vacuously true.
    """
    return E0 > 0 and M0 > 0 and X0 == M0 / (2 * E0) and X0 > 0


@main
def show_it():
    print("g3857: e > 0, m > 0, x := m/(2e)  ==>  x > 0")
    print("checked for every real e > 0, m > 0; x is defined as m/(2e), never assumed.")
