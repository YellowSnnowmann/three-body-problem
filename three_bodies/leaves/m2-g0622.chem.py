"""Micro-obligation g0622 for consumer S2C-06 (child s2-switch-certificate-carry, parent S2).

Exact hypotheses: l == y*p, y < t, t < 1, p > 0.
Exact conclusion: l < p.
Single step: S2C-03 then S2C-04 then S2C-05 (the gate gives r_jk < p).

Read as a chain of strict orders: l = y*p < t*p < p.  The middle comparison uses p > 0,
and the outer one is transitivity.  The comparison y < t needs no sign condition on y,
because p > 0 is the multiplier's sign.

Joins made by reading: none.  The claim is scalar order arithmetic over the reals: one
substitution, two multiplications by a positive number, and transitivity.  There is no
flow, no hand join, no cited source, no integral (A06), no trigonometry (A15), no
wave-integral composition, and no float.  Every number is exact.
"""

from fractions import Fraction as Q

from chemlean import *

# The four quantities of the micro-obligation, shared by the step theorems.  The Python
# name is `ell`; the quantity is the `l` of the obligation.
ell, y, t, p = unknown("l"), unknown("y"), unknown("t"), unknown("p")

# The three quantities of the transitivity step (S2C-05).
a, b, c = unknown("a"), unknown("b"), unknown("c")


# --- S2C-03: substitute l = y*p, then multiply y < t by p > 0 --------------------------------


@theorem
def s2c_03_the_gate_ratio_scales_the_gap():
    """l == y*p, y < t and p > 0 give l < t*p.

    Replace l by y*p, then multiply both sides of y < t by the positive number p.
    """
    with given(ell == y * p, y < t, p > 0):
        return show(ell < t * p)


# --- S2C-04: multiply t < 1 by p > 0 --------------------------------------------------------


@theorem
def s2c_04_a_factor_below_one_shrinks_the_product():
    """t < 1 and p > 0 give t*p < p.

    Multiply both sides of t < 1 by the positive number p, and write 1*p as p.
    """
    with given(t < 1, p > 0):
        return show(t * p < p)


# --- S2C-05: transitivity of < --------------------------------------------------------------


@theorem
def s2c_05_a_chain_of_strict_orders_is_strict():
    """a < b and b < c give a < c, for every triple of reals."""
    with given(a < b, b < c):
        return show(a < c)


# --- S2C-06: the micro-implication ----------------------------------------------------------


@theorem
def g0622():
    """l == y*p, y < t, t < 1, p > 0  ==>  l < p.

    The exact antecedents are the four of the micro-implication.  The proof is the chain
    l = y*p < t*p < p: S2C-03 gives l < t*p, S2C-04 gives t*p < p, and S2C-05 joins them.
    """
    with given(ell == y * p, y < t, t < 1, p > 0):
        return show(
            ell < p,
            using=[
                s2c_03_the_gate_ratio_scales_the_gap(),
                s2c_04_a_factor_below_one_shrinks_the_product(),
            ],
        )


# --- Non-vacuity: an exact rational instance of the hypotheses and conclusion ----------------

L0, Y0, T0, P0 = Q(1, 2), Q(1, 2), Q(3, 4), Q(1)


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """l = 1/2, y = 1/2, t = 3/4, p = 1: the hypotheses hold and l = 1/2 < 1 = p."""
    return L0 == Y0 * P0 and Y0 < T0 and T0 < 1 and P0 > 0 and L0 < P0


@main
def show_it():
    print("g0622 checked")
