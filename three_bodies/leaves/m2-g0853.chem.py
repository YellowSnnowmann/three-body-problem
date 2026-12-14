"""Leaf m2-g0853: the inertia-floor bound `Imin >= I0/c^2`, S2CT-09.

Canonical micro-obligation g0853, consumer S2CT-09 of the child
`s2-compact-tail-omega-limit` (under parent S2, the infinite compact tail and its
omega-limit set), of LEAF_B.md.

Exact hypotheses (all of them, and nothing else):

    m > 0, b > 0, c > 0, Imin > 0, I0 > 0;
    m**2 * Imin == 1;
    b**2 * I0 == 1;
    m <= b * c.

Exact conclusion:

    Imin >= I0 / c**2.

Single step (as in the ledger row): square `m <= b*c` (all sides positive),
substitute `m**2 = 1/Imin` and `b**2 = 1/I0`, and cross-multiply by the positive
`Imin*I0`.  The constant `c = 1 + M**2/(2*L2)` of Lemma 3 is what the child uses
for `c`; this leaf carries `c` only as a positive real, since the step uses nothing
about its value beyond `c > 0`.

WHAT THIS FILE PROVES
  * `the_square_step`: from `m > 0`, `b > 0`, `c > 0` and `m <= b*c`, squaring the
    positive two sides gives `m**2 <= b**2 * c**2`.
  * `the_cross_multiplied_form`: from `m**2 * Imin == 1`, `b**2 * I0 == 1`,
    `Imin > 0`, `I0 > 0` and `m**2 <= b**2 * c**2`, multiplying by the positive
    `Imin*I0` and substituting gives `I0 <= c**2 * Imin`.
  * `the_division_step`: from `I0 <= c**2 * Imin` and `c > 0`, dividing by the
    positive `c**2` gives `Imin >= I0/c**2`.
  * `g0853`: the micro-obligation itself, under exactly the eight listed hypotheses,
    giving `Imin >= I0/c**2`.  It joins the three steps above.
  * `an_exact_instance_meets_the_hypotheses_and_conclusion`: an exact rational
    instance meeting every antecedent and the conclusion, so the antecedent set is
    not empty.

WHAT THIS PROGRAM DOES NOT CLAIM
  * It does not close the physical use of S2CT-09 in the child, nor the child
    `s2-compact-tail-omega-limit`.  S2CT-09 is its pure order-and-field fragment:
    the derivation that produces `m`, `b`, `c`, `Imin` and `I0` (the inertia floor
    of Lemma 3 and the compact-tail estimates) is dropped in the child note and is
    not touched here.
  * No `sorry`, no hand join, no cited source, no A06 (FTC2), no A15 (symbolic
    trigonometry), no composition with another leaf/obligation, and no float.  No
    desired conclusion is written as a hypothesis, and no case is dropped or
    weakened.  The conclusion is exactly the stated one.

Joins made by reading: none between checked claims.  `m`, `b`, `c`, `Imin` and `I0`
are arbitrary reals carrying only the eight stated hypotheses; `c > 0`, `Imin > 0`
and `I0 > 0` are what make the squaring and the cross-multiplication preserve the
direction of the inequality.  Reading `Imin` and `I0` as inertia constants, `m` and
`b` as inverse roots, and `c` as the Lemma 3 constant is a physical identification,
not a join between proved claims, and nothing here rests on it.
"""

from fractions import Fraction as Q

from chemlean import *

# The five real numbers of the micro-obligation.  Their signs are exactly the stated ones;
# no further sign is assumed.
m = unknown("m")
b = unknown("b")
c = unknown("c")
Imin = unknown("Imin")
I0 = unknown("I0")


@theorem
def the_square_step():
    """m > 0, b > 0, c > 0, m <= b*c  ==>  m**2 <= b**2 * c**2.

    Both sides of `m <= b*c` are positive, so squaring preserves the inequality.
    This is the squaring of the single step.
    """
    with given(m > 0, b > 0, c > 0, m <= b * c):
        return show(m**2 <= b**2 * c**2)


@theorem
def the_cross_multiplied_form():
    """m**2*Imin == 1, b**2*I0 == 1, Imin > 0, I0 > 0,
    m**2 <= b**2*c**2  ==>  I0 <= c**2 * Imin.

    Multiply `m**2 <= b**2*c**2` by the positive `Imin*I0` and use the two product
    equalities: the left side becomes `(m**2*Imin)*I0 = I0` and the right side
    becomes `(b**2*I0)*c**2*Imin = c**2*Imin`.  This is the substitution and the
    cross-multiplication of the single step, written without a division.
    """
    with given(
        m**2 * Imin == 1,
        b**2 * I0 == 1,
        Imin > 0,
        I0 > 0,
        m**2 <= b**2 * c**2,
    ):
        return show(c**2 * Imin >= I0)


@theorem
def the_division_step():
    """I0 <= c**2*Imin, c > 0  ==>  Imin >= I0/c**2.

    Divide by the positive `c**2`.  This is the last part of the single step.
    """
    with given(c**2 * Imin >= I0, c > 0):
        return show(Imin >= I0 / c**2)


@theorem
def g0853():
    """m > 0; b > 0; c > 0; Imin > 0; I0 > 0; m**2*Imin == 1; b**2*I0 == 1;
    m <= b*c  ==>  Imin >= I0/c**2.

    The exact conclusion of g0853, the order-and-field step S2CT-09.  The square step
    gives `m**2 <= b**2*c**2`; the cross-multiplied form gives `I0 <= c**2*Imin`; the
    division step gives `Imin >= I0/c**2`.
    """
    with given(
        m > 0,
        b > 0,
        c > 0,
        Imin > 0,
        I0 > 0,
        m**2 * Imin == 1,
        b**2 * I0 == 1,
        m <= b * c,
    ):
        return show(
            Imin >= I0 / c**2,
            using=[c**2 * Imin >= I0],
        )


# --- Non-vacuity: an exact instance of the hypotheses and the conclusion -----------------------
#
# m = 1, Imin = 1, so m**2 * Imin = 1.  b = 1, I0 = 1, so b**2 * I0 = 1.
# c = 2 > 0 and m = 1 <= b*c = 2.  The conclusion Imin = 1 >= I0/c**2 = 1/4 holds.
# Every antecedent is met and the conclusion is true, so the implication is not vacuous.

M, B, C, IMIN, I0V = Q(1), Q(1), Q(2), Q(1), Q(1)


@theorem
def an_exact_instance_meets_the_hypotheses_and_conclusion():
    """The exact instance m = 1, b = 1, c = 2, Imin = 1, I0 = 1 meets every antecedent."""
    return (
        M > 0
        and B > 0
        and C > 0
        and IMIN > 0
        and I0V > 0
        and M**2 * IMIN == 1
        and B**2 * I0V == 1
        and M <= B * C
        and IMIN >= I0V / C**2
    )
