"""Micro-obligation g1748 for consumer S2C-02 (child s2-switch-certificate-carry, parent S2).

Exact hypotheses: h >= 1, g > 0.
Exact conclusion: g <= h*g.
Single step: multiply 1 <= h by g > 0 (so p = min(r_ij,r_ik) = r_ik).

Ledger: OMITTED-LEDGER.  The task says the exact text is in `shard-1.json` at gid `g1748`;
the hypotheses and conclusion below are transcribed from the shard task exactly, and the
ledger row S2C-02 in `m1-extract-s2-switch-certificate-carry.md` was read and agrees with it.
Nothing is drawn from memory.

Read as one multiplication: from 1 <= h, multiply both sides by the positive number g > 0.
The left side 1*g is written g, and the right side h*g is kept, giving g <= h*g.  The
parenthetical in the step is the consumer's use of this scalar fact (it supplies
p = min(r_ij, r_ik) = r_ik); it is not part of this micro-implication and is not assumed.

Joins made by reading: none.  The claim is scalar order arithmetic over the reals: one
multiplication by a positive number, with no sign or domain condition beyond the two
hypotheses.  There is no flow, no hand join, no cited source, no integral (A06), no
trigonometry (A15), no wave-integral composition, and no float.  Every number is exact.
"""

from fractions import Fraction as Q

from chemlean import *

# The two quantities of the micro-obligation, shared by the step theorem and the implication.
h, g = unknown("h"), unknown("g")


# --- S2C-02 step: multiply 1 <= h by the positive g -----------------------------------------


@theorem
def multiplying_one_below_h_by_positive_g_keeps_g_below_the_product():
    """1 <= h and g > 0 give 1*g <= h*g.

    Multiply both sides of 1 <= h by the positive number g.  Multiplication by a positive
    number is monotone for <=, so the direction of the order is preserved.
    """
    with given(h >= 1, g > 0):
        return show(1 * g <= h * g)


# --- g1748: the micro-implication -----------------------------------------------------------


@theorem
def g1748():
    """h >= 1 and g > 0  ==>  g <= h*g.

    The exact antecedents are the two of the micro-implication.  The step theorem multiplies
    1 <= h by the positive g to get 1*g <= h*g; writing 1*g as g gives g <= h*g.
    """
    with given(h >= 1, g > 0):
        return show(
            g <= h * g,
            using=[multiplying_one_below_h_by_positive_g_keeps_g_below_the_product()],
        )


# --- Non-vacuity: an exact rational instance of the hypotheses and conclusion ----------------


H0, G0 = Q(3, 2), Q(1, 2)


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """h = 3/2, g = 1/2: the hypotheses hold and g = 1/2 <= 3/4 = h*g."""
    return H0 >= 1 and G0 > 0 and G0 <= H0 * G0


@main
def show_it():
    print("g1748 checked")
