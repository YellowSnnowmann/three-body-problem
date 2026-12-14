"""Micro-obligation g1015 for consumer H16-02 (child h16-action-coordinate-identity,
note 184 section 1, the Kepler action expansion).

Exact hypothesis: x >= 0.
Exact conclusion: (1+x)^2 * (1 - 2x + 3x^2) >= 1.
Single step: expand (1+x)^2 (1 - 2x + 3x^2) = 1 + 4x^3 + 3x^4; both added terms
4x^3 and 3x^4 are nonnegative on x >= 0, so the right side is at least 1.

What this program checks, exactly, under the one antecedent x >= 0:
  * the polynomial identity (1+x)^2 (1 - 2x + 3x^2) = 1 + 4x^3 + 3x^4;
  * that each added term is nonnegative: 4x^3 >= 0 and 3x^4 >= 0;
  * the micro-obligation itself, (1+x)^2 (1 - 2x + 3x^2) >= 1.
All three are decided by chemlean's exact real polynomial order rule, not a float.

What this program does NOT claim:
  * No analytic or dynamical step of the consumer.  H16-02 uses this scalar bound
    to read (1+x)^-2 <= 1 - 2x + 3x^2; that division by the positive (1+x)^2 and
    its use inside the action identity are the consumer's own rows, not this leaf.
  * No `sorry`, no hand join, no cited source, no definite integral (A06), no
    trigonometry (A15), no composition with another leaf, and no float.
  * The antecedent is exactly x >= 0; nothing else is assumed, and no `given`
    carries any part of the conclusion.

Joins by reading: none.  The identity and the two sign facts are closed
polynomial statements about the one real unknown x; the search checks them.
"""

from chemlean import *


@theorem
def expansion_identity():
    """(1+x)^2 (1 - 2x + 3x^2) = 1 + 4x^3 + 3x^4, as polynomials in x.

    Multiply out exactly: the left side is a cubic times a quadratic and the two
    sides agree at every x.  The antecedent x >= 0 is the micro-implication's, and
    the identity is checked under it as stated.
    """
    x = unknown("x")
    with given(x >= 0):
        return show((1 + x) ** 2 * (1 - 2 * x + 3 * x**2) == 1 + 4 * x**3 + 3 * x**4)


@theorem
def added_terms_are_nonnegative():
    """On x >= 0, the two added terms 4x^3 and 3x^4 are each nonnegative.

    4 > 0 and 3 > 0, and x^3, x^4 are nonnegative when x is.  These are the
    terms the single step adds to 1.
    """
    x = unknown("x")
    with given(x >= 0):
        return show(4 * x**3 >= 0) and show(3 * x**4 >= 0)


@theorem
def g1015():
    """H16-02: with x >= 0, (1+x)^2 (1 - 2x + 3x^2) >= 1.

    Expand the product to 1 + 4x^3 + 3x^4; each added term is nonnegative on
    x >= 0, so the whole is at least 1.  The two nonnegativity facts are shown
    first through `using`; no further hypothesis is introduced.
    """
    x = unknown("x")
    with given(x >= 0):
        return show(
            (1 + x) ** 2 * (1 - 2 * x + 3 * x**2) >= 1,
            using=[4 * x**3 >= 0, 3 * x**4 >= 0],
        )
