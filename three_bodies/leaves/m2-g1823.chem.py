"""Micro-obligation g1823, ledger row H43H-07 for consumer child H43H-07 under h43.

The exact claim (m1-extract-h43-herman-hypotheses-and-separation.md, row H43H-07, group C):

    H: s > 14;  G > 0.
    C: (1.358 * G) / (6 * s) <= 0.0162 * G.
    Step: s > 14 gives 1/(6 s) < 1/84; 1.358/84 < 0.0162 (as 679 * 5000 <= 81 * 42000);
    multiply by G > 0.

This is one scalar step of `the_graph_lies_inside_the_strip` in
h43-herman-hypotheses-and-separation.chem.py, the (3.55)/(3.56) bound that sends the graph of
psi into the strip.  The consumer writes the same line with the factor grouped as
(0.097 * 14) * G / (6 * s); 0.097 * 14 = 1.358, so this file states the row exactly as the ledger
records it and proves nothing about the dynamical meaning of s or G.

Exact numbers.  chemlean rejects float literals, so the decimals are written with `exact("...")`,
which is their exact decimal value, not an approximation:

    1.358   = 679/500
    0.0162  = 81/5000
    1/84    = 1/84

The constants are the row's constants.  Nothing here is a measured or float quantity.

JOINS MADE BY READING: none.  The whole argument is exact rational algebra on two real unknowns:
a reciprocal bound from s > 14, one exact constant comparison, and one multiplication by G > 0.
No normal form, Herman input, H0/Zariski hypothesis, A06 integral, A15 trigonometry, wave-integral
composition, cited source, or float run is used.  No `sorry`.

The last theorem is an exact instance, a non-vacuity check that the hypotheses can be met; it is
labelled as a check, not the proof.  The universal theorem is the proof.
"""

from fractions import Fraction as Q

from chemlean import *

# --------------------------------------------------------------------------------------------
# The pieces of the single step
# --------------------------------------------------------------------------------------------


@theorem
def six_s_is_above_eighty_four():
    """s > 14 gives 6 s > 84, the comparison behind 1/(6 s) < 1/84.

    Multiplying s - 14 > 0 by 6 > 0 gives 6 s - 84 > 0.  This is the only use of the
    hypothesis s > 14 besides the reciprocal bound itself.
    """
    s = unknown("s")
    with given(s > 14):
        return show(6 * s > 84)


@theorem
def the_cross_multiplication_holds():
    """679 * 5000 <= 81 * 42000, the exact integers behind 1.358/84 < 0.0162.

    Left side 3,395,000 and right side 3,402,000; the gap is 7,000.  This is whole-number
    arithmetic with no hypothesis.
    """
    return show(679 * 5000 <= 81 * 42000)


@theorem
def the_constant_ratio_is_below_the_target():
    """The exact decimal ratio 1.358/84 is below the exact decimal 0.0162.

    1.358/84 = 679/42000 and 0.0162 = 81/5000, and 679 * 5000 < 81 * 42000.  No hypothesis.
    """
    return show(exact("1.358") / 84 < exact("0.0162"))


@theorem
def the_constant_ratio_as_the_ledger_states_it():
    """The two constants written as the ledger's fractions: 1.358/84 = 679/42000, 0.0162 = 81/5000.

    This names the numerators and denominators used in the cross-multiplication so that the
    integer comparison above is seen to be the same claim, not a different one.
    """
    return show(exact("1.358") / 84 == Q(679, 42000)) and show(exact("0.0162") == Q(81, 5000))


@theorem
def the_reciprocal_is_below_one_over_eighty_four():
    """s > 14 gives 1/(6 s) < 1/84.

    From 6 s > 84 > 0, both sides are positive and reciprocal reverses the order.  The proof is
    the quotient comparison 1/(6 s) < 1/84: the tops are equal (both 1) and the bottom 6 s is
    above the bottom 84, with both bottoms above zero.
    """
    s = unknown("s")
    with given(s > 14):
        return show(1 / (6 * s) < 1 / 84)


# --------------------------------------------------------------------------------------------
# The micro-implication, with antecedents exactly s > 14 and G > 0
# --------------------------------------------------------------------------------------------


@theorem
def g1823():
    """s > 14 and G > 0 imply (1.358 * G)/(6 s) <= 0.0162 * G.

    The single step: 1/(6 s) < 1/84 and 1.358 > 0 multiply with G > 0 to give
    1.358 G/(6 s) < (1.358/84) G; the constant comparison 1.358/84 < 0.0162 multiplies by
    G > 0 to give (1.358/84) G < 0.0162 G; the chain is strict, hence the weak conclusion.

    The two antecedents are exactly the row's.  No desired conclusion is assumed: the claim
    (1.358 G)/(6 s) <= 0.0162 G is not among the givens, and the proof uses only s > 14 and
    G > 0 together with the exact constants.
    """
    s, G = unknown("s"), unknown("G")
    with given(s > 14, G > 0):
        return show(
            (exact("1.358") * G) / (6 * s) <= exact("0.0162") * G,
            using=[1 / (6 * s) < 1 / 84, exact("1.358") / 84 < exact("0.0162")],
        )


# --------------------------------------------------------------------------------------------
# Non-vacuity: one exact instance of the hypotheses and the conclusion
# --------------------------------------------------------------------------------------------

S0, G0 = Q(15), Q(2)  # 15 > 14 and 2 > 0


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """s = 15, G = 2 meets s > 14 and G > 0 and satisfies the conclusion.

    (1.358 * 2)/(6 * 15) = (679/250)/90 = 679/22500, and 0.0162 * 2 = 81/2500.  Cross
    multiplying, 679 * 2500 = 1,697,500 <= 1,822,500 = 81 * 22500.  A check, not the proof.
    """
    return S0 > 14 and G0 > 0 and (exact("1.358") * G0) / (6 * S0) <= exact("0.0162") * G0


@main
def show_it():
    print("g1823 checked")
