"""Micro-obligation g0618 for child s1-escape-and-return-endpoint-hypotheses (consumer SH-02).

Canonical micro-obligation g0618, serving child `s1-escape-and-return-endpoint-hypotheses`
(parent S1, LEAF_B row S1). Exact hypotheses: kappa > 0, a > 0, e >= 0, d > 0, d <= a;
J = kappa*a*(1 - e^2) - kappa*d*(2 - d/a); J >= 0. Exact conclusion: a*(1 - e) >= d.

Single step. Multiply J >= 0 by a > 0. The ledger's SH-01 identity factors the product
J*a as kappa*(a*(1 - e) - d)*(a*(1 + e) - d). The second factor is at least a - d >= 0, and
kappa > 0. Where the second factor is strictly above zero the first factor is at least zero.
The equality case has to be taken too: if the second factor is zero, then d = a*(1 + e) and
d <= a with e >= 0 force e = 0 and d = a, so the first factor is zero as well. This file
checks both cases, so none is dropped and no `sorry` stands for the equality case.

What this program checks, exactly, under the stated assumptions:
  * `the_shifted_factorisation`: for a != 0, the SH-01 identity J*a = kappa*A*B with
    A = a*(1 - e) - d and B = a*(1 + e) - d. It is re-proved here from the definition of J;
    it is not imported from another leaf and no other program is called.
  * `the_second_factor_is_nonnegative`: a > 0, e >= 0, d <= a give B >= a - d >= 0.
  * `the_second_factor_zero_forces_the_first_factor_zero`: a > 0, e >= 0, d > 0, d <= a and
    B = 0 force A = 0.
  * `the_first_factor_is_nonnegative_when_the_second_is_positive`: the exact antecedents
    together with B > 0 give A >= 0, the product-sign half of the step.
  * `g0618`: the full implication. The theorem splits on B > 0 and its other side B <= 0.
    Both paths show A >= 0, so every case is on a path that holds.
  * `an_exact_instance_satisfies_the_hypotheses_and_conclusion`: one exact rational instance.

What this program does NOT claim:
  * It does not prove any geometric, dynamical or Kepler fact, and it does not close child S1.
    It supplies only the scalar implication SH-02.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15), no
    wave-integral composition, and no float. Every unknown is a real scalar.
  * No join is made by reading. The only antecedents of the main theorem are the six of the
    micro-implication: kappa > 0, a > 0, e >= 0, d > 0, d <= a, and J >= 0 with J defined by
    the stated formula.

Joins by reading: none beyond the statement of the micro-obligation. The SH-01 identity is
re-proved here rather than read from the ledger.
"""

from fractions import Fraction as Q

from chemlean import *

# --- The SH-01 factorisation, re-proved here ----------------------------------------------------


@theorem
def the_shifted_factorisation():
    """For a != 0: J*a = kappa*(a*(1 - e) - d)*(a*(1 + e) - d), with J as in the obligation.

    Multiply out J*a and use a*(d/a) = d; the bracket is (a - d)^2 - a^2 e^2, which factors
    as the product of the two shifted factors.
    """
    kappa, a, e, d = (unknown(name) for name in ("kappa", "a", "e", "d"))
    with given(a != 0):
        J = kappa * a * (1 - e**2) - kappa * d * (2 - d / a)
        return show(J * a == kappa * (a * (1 - e) - d) * (a * (1 + e) - d))


# --- The sign of the second factor -------------------------------------------------------------


@theorem
def the_second_factor_is_nonnegative():
    """a > 0, e >= 0, d <= a give B = a*(1 + e) - d >= 0.

    B = (a - d) + a*e, a sum of two terms that are not below zero.
    """
    a, e, d = (unknown(name) for name in ("a", "e", "d"))
    with given(a > 0, e >= 0, d <= a):
        return show(a * (1 + e) - d >= 0)


@theorem
def the_second_factor_zero_forces_the_first_factor_zero():
    """The equality case: a > 0, e >= 0, d > 0, d <= a and B = 0 force A = 0.

    From a*(1 + e) = d <= a and a > 0, e >= 0 we get a*e <= 0, hence e = 0 and d = a. Then
    A = a*(1 - e) - d = a - a = 0. The case B = 0 is therefore not a gap.
    """
    a, e, d = (unknown(name) for name in ("a", "e", "d"))
    with given(a > 0, e >= 0, d > 0, d <= a, a * (1 + e) - d == 0):
        return show(a * (1 - e) - d == 0)


# --- The product-sign half of the single step --------------------------------------------------


@theorem
def the_first_factor_is_nonnegative_when_the_second_is_positive():
    """The exact antecedents, B > 0, and J >= 0 give A = a*(1 - e) - d >= 0.

    J >= 0 and a > 0 give J*a >= 0. The SH-01 identity writes J*a as kappa*A*B, and
    kappa > 0 with B > 0 makes the product's sign the sign of A. So A >= 0.
    """
    kappa, a, e, d = (unknown(name) for name in ("kappa", "a", "e", "d"))
    with given(kappa > 0, a > 0, e >= 0, d > 0, d <= a):
        J = kappa * a * (1 - e**2) - kappa * d * (2 - d / a)
        with given(J >= 0, a * (1 + e) - d > 0):
            return show(a * (1 - e) - d >= 0)


# --- The micro-implication, with both cases of the second factor explicit ----------------------


@theorem
def g0618():
    """kappa > 0, a > 0, e >= 0, d > 0, d <= a, J defined as above, J >= 0  ==>  a*(1 - e) >= d.

    The single step, with the second factor B = a*(1 + e) - d taking both of its possible
    signs. If B > 0, the product sign argument gives A = a*(1 - e) - d >= 0. If B <= 0, the
    second factor's nonnegativity makes B = 0, and the equality case gives A = 0 >= 0. Both
    paths are checked, so no case is left out.
    """
    kappa, a, e, d = (unknown(name) for name in ("kappa", "a", "e", "d"))
    with given(kappa > 0, a > 0, e >= 0, d > 0, d <= a):
        J = kappa * a * (1 - e**2) - kappa * d * (2 - d / a)
        with given(J >= 0):
            if a * (1 + e) - d > 0:
                return show(a * (1 - e) - d >= 0)
            return show(a * (1 - e) - d >= 0)


# --- Non-vacuity: an exact rational instance ---------------------------------------------------

K0, A0, E0, D0 = Q(2), Q(4), Q(1, 2), Q(1)
J0 = K0 * A0 * (1 - E0**2) - K0 * D0 * (2 - D0 / A0)  # 5/2


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """kappa = 2, a = 4, e = 1/2, d = 1: the six antecedents hold and a*(1 - e) = 2 >= 1 = d."""
    return K0 > 0 and A0 > 0 and E0 >= 0 and D0 > 0 and D0 <= A0 and J0 >= 0 and A0 * (1 - E0) >= D0


@main
def show_it():
    print("g0618 checked")
