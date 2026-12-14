"""Leaf m2-g3061: the difference L3 - L1 of two pole coefficients is 2 y (a2 - c2).

Canonical micro-obligation g3061, consumer H773-06 of the child
`h773-fifth-pole-determinant-independence` (parent H773, from `LEAF_B.md`).  Ledger entry:
undefined; the exact statement is row H773-06 of
`m1-extract-h773-fifth-pole-determinant-independence.md`, which was read in full.

Exact hypotheses:

    none.

Exact conclusion:

    (x*a1 + y*a2 + x*c1 - y*c2) - (x*a1 - y*a2 + x*c1 + y*c2) = 2*y*(a2 - c2).

Single step: subtract the two linear forms term by term.  The x*a1 terms cancel,
x*a1 - x*a1 = 0; the x*c1 terms cancel, x*c1 - x*c1 = 0; the a2 terms double,
y*a2 - (-y*a2) = 2*y*a2; the c2 terms double with a minus sign, -y*c2 - y*c2 = -2*y*c2;
collect 2*y*a2 - 2*y*c2 = 2*y*(a2 - c2).

WHAT THIS PROGRAM PROVES (all exact, no `sorry`)
  * `the_x_a1_terms_cancel`: x*a1 - x*a1 = 0.
  * `the_x_c1_terms_cancel`: x*c1 - x*c1 = 0.
  * `the_a2_terms_double`: y*a2 - (-y*a2) = 2*y*a2.
  * `the_c2_terms_double`: -y*c2 - y*c2 = -2*y*c2.
  * `the_collected_difference`: the expanded difference 2*y*a2 - 2*y*c2 equals 2*y*(a2 - c2).
  * `g3061`: the exact conclusion for all real x, y, a1, a2, c1, c2, with no hypothesis.
  * Three exact instances, at general, zero, and negative choices of y, that meet the
    identity; these are evidence for the universal theorem, not a replacement for it.

The claim is a polynomial identity over the reals.  It holds for every value of the six
symbols, so there is no case split, no sign or order split, and no region left out.  There is
no source, no `sorry`, no hand join, no A06/A15 step, no composition, and no float.  The
desired conclusion is not written as a `given`; the only antecedent of `g3061` is none, as
the micro-implication states.

Joins made by reading (no program checks them):
  J1  L1 is the linear form x*a1 - y*a2 + x*c1 + y*c2 and L3 is x*a1 + y*a2 + x*c1 - y*c2,
      the real parts of the pole coefficients Q(-i) and Q(i) of the child.  This is the naming
      that identifies the two bracketed expressions with L3 and L1; the algebra below holds
      for any two such forms.
  J2  The single step is the term-by-term subtraction named above.  The program checks the
      equality directly; the reading of which term becomes which is the join.

No other join.  Every line below is exact real algebra checked by chemlean.
"""

from chemlean import *

# The six real symbols of the two linear forms.  No positivity and no ordering is assumed:
# the identity is an algebraic identity for all real values.
x = unknown("x")
y = unknown("y")
a1 = unknown("a1")
a2 = unknown("a2")
c1 = unknown("c1")
c2 = unknown("c2")


def l1(x, y, a1, a2, c1, c2):
    """L1 = x*a1 - y*a2 + x*c1 + y*c2, the real part of Q(-i) of the child."""
    return x * a1 - y * a2 + x * c1 + y * c2


def l3(x, y, a1, a2, c1, c2):
    """L3 = x*a1 + y*a2 + x*c1 - y*c2, the real part of Q(i) of the child."""
    return x * a1 + y * a2 + x * c1 - y * c2


@theorem
def the_x_a1_terms_cancel():
    """x*a1 - x*a1 = 0: the first term cancels when L1 is subtracted from L3."""
    return show(x * a1 - x * a1 == 0)


@theorem
def the_x_c1_terms_cancel():
    """x*c1 - x*c1 = 0: the third term cancels when L1 is subtracted from L3."""
    return show(x * c1 - x * c1 == 0)


@theorem
def the_a2_terms_double():
    """y*a2 - (-y*a2) = 2*y*a2: L3 has +y*a2 and L1 has -y*a2, so subtracting doubles it."""
    return show(y * a2 - (-y * a2) == 2 * y * a2)


@theorem
def the_c2_terms_double():
    """-y*c2 - y*c2 = -2*y*c2: L3 has -y*c2 and L1 has +y*c2, so subtracting doubles it."""
    return show(-y * c2 - y * c2 == -2 * y * c2)


@theorem
def the_collected_difference():
    """2*y*a2 - 2*y*c2 = 2*y*(a2 - c2): collect the doubled a2 and c2 terms."""
    return show(2 * y * a2 - 2 * y * c2 == 2 * y * (a2 - c2))


@theorem
def g3061():
    """For all real x, y, a1, a2, c1, c2, with no hypothesis:

        (x*a1 + y*a2 + x*c1 - y*c2) - (x*a1 - y*a2 + x*c1 + y*c2) = 2*y*(a2 - c2).

    This is H773-06: L3 - L1 = 2 y (a2 - c2).  The single step is the term-by-term
    subtraction; the x*a1 and x*c1 terms cancel, the a2 terms double, and the c2 terms
    double with a minus sign.
    """
    return show(
        (x * a1 + y * a2 + x * c1 - y * c2) - (x * a1 - y * a2 + x * c1 + y * c2)
        == 2 * y * (a2 - c2)
    )


@theorem
def g3061_in_the_two_linear_forms():
    """l3 - l1 = 2*y*(a2 - c2): the same identity stated through the named forms L3 and L1."""
    return show(l3(x, y, a1, a2, c1, c2) - l1(x, y, a1, a2, c1, c2) == 2 * y * (a2 - c2))


@theorem
def an_exact_general_instance():
    """x=3, y=2, a1=5, a2=7, c1=11, c2=13: both sides are -24."""
    lhs = (3 * 5 + 2 * 7 + 3 * 11 - 2 * 13) - (3 * 5 - 2 * 7 + 3 * 11 + 2 * 13)
    rhs = 2 * 2 * (7 - 13)
    return lhs == -24 and rhs == -24 and lhs == rhs


@theorem
def an_exact_instance_with_y_zero():
    """x=4, y=0, a1=2, a2=3, c1=5, c2=7: both sides are 0, the collapsed-y case."""
    lhs = (4 * 2 + 0 * 3 + 4 * 5 - 0 * 7) - (4 * 2 - 0 * 3 + 4 * 5 + 0 * 7)
    rhs = 2 * 0 * (3 - 7)
    return lhs == 0 and rhs == 0 and lhs == rhs


@theorem
def an_exact_instance_with_negative_y():
    """x=1, y=-3, a1=2, a2=5, c1=7, c2=11: both sides are 36, the negative-y case."""
    lhs = (1 * 2 + (-3) * 5 + 1 * 7 - (-3) * 11) - (1 * 2 - (-3) * 5 + 1 * 7 + (-3) * 11)
    rhs = 2 * (-3) * (5 - 11)
    return lhs == 36 and rhs == 36 and lhs == rhs


# Prints:
#
#     L3 - L1 = 2*y*(a2 - c2) for all real x, y, a1, a2, c1, c2
#
@main
def show_the_difference_identity():
    """Print the identity proved for every real value of the six symbols."""
    print("L3 - L1 = 2*y*(a2 - c2) for all real x, y, a1, a2, c1, c2")
