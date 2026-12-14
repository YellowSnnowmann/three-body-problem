"""Micro-obligation g0457, serving consumer H72-02 under child H72.

Canonical micro-obligation g0457.  Exact hypotheses: R > 0, l = 5.
Exact conclusion: R^(-(l+1)/2) = R^(-3) = R^(-2) * R^(-1).
Single step: the exponents add, -2 + (-1) = -3.

At l = 5 the left exponent is -(5 + 1)/2 = -6/2 = -3, so R^(-(l+1)/2) and R^(-3)
are the same power of R.  Multiplying two negative powers of one nonzero base adds
their exponents, and -2 + (-1) = -3 gives R^(-2) * R^(-1) = R^(-3).  The hypothesis
R > 0 supplies R != 0, which is exactly what makes the negative powers legal.

What this program checks, exactly, under the stated assumptions:
  * `g0457`: under R > 0 it shows R^(-(l+1)/2) = R^(-3) at l = 5, written as the
    whole-number exponent -(5 + 1) // 2 = -3, and R^(-3) = R^(-2) * R^(-1).
  * `the_exponent_for_l_equal_five_is_minus_three`: the exact rational bookkeeping of
    the row with no assumption: (5 + 1)/2 = 3, -(5 + 1)/2 = -3, and -2 + (-1) = -3.
  * `an_exact_instance_satisfies_the_conclusion`: one exact rational instance, R = 2.

What this program does NOT claim:
  * It proves only this scalar exponent identity.  It makes no claim about the flow,
    a normal form, a remainder bound, or any dynamical fact of node H72, and it closes
    neither child H72 nor consumer H72-02.
  * No `sorry`, no hand join, no cited source, no A06, no A15, no wave-integral
    composition, and no float.  The antecedents are exactly R > 0 and l = 5, and no
    case is weakened or dropped.

Joins by reading: none beyond the statement of the micro-obligation.  R is the positive
base and l the integer parameter fixed at 5; the exponent algebra holds for any real
R != 0.
"""

from chemlean import *

R = unknown("R")


@theorem
def g0457():
    """R > 0, l = 5  ==>  R^(-(l+1)/2) = R^(-3) = R^(-2) * R^(-1).

    At l = 5 the exponent -(l+1)/2 is -(5 + 1)/2 = -3, so the first two expressions
    are the same power of R.  The second equality is the exponent law: multiplying
    R^-2 and R^-1 adds the exponents, and -2 + (-1) = -3.  R > 0 makes R nonzero, so
    the negative powers are legal.  This is exactly the conclusion of g0457 under
    exactly its two antecedents.
    """
    with given(R > 0):
        return show(R ** (-(5 + 1) // 2) == R**-3) and show(R**-3 == R**-2 * R**-1)


@theorem
def the_exponent_for_l_equal_five_is_minus_three():
    """l = 5 gives (l+1)/2 = 3 and -(l+1)/2 = -3; and the single step is -2 + (-1) = -3.

    Exact rational arithmetic only, no assumption.  It records that the whole-number
    exponent -(5 + 1) // 2 in `g0457` is the exact value of -(l+1)/2 at l = 5, and
    pins the exponent addition of the single step.
    """
    return show((5 + 1) / 2 == 3) and show(-(5 + 1) / 2 == -3) and show(-2 + (-1) == -3)


@theorem
def an_exact_instance_satisfies_the_conclusion():
    """R = 2: R > 0, and 2^-3 = 2^-2 * 2^-1 = 1/8.

    One exact rational instance meeting the antecedents and the conclusion, so the
    hypotheses are satisfiable together and the claim is non-vacuous.
    """
    return show(2**-3 == 2**-2 * 2**-1) and show(2**-3 == 1 / 8)


@main
def show_it():
    print("g0457 checked")
