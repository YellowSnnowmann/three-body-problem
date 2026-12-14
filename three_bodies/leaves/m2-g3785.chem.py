"""Micro-obligation g3785: the two real parts of the order-six pole pair split into two
real products.

Consumer H77R-01 of child `h77-degenerate-apsidal-cases`.  The ledger row is H77R-01 in
`m1-extract-h77-degenerate-apsidal-cases.md`: the order-six pole pair of C08, whose two
real parts are

    L+ = (n^2 - l^2) a - 2 n l b,
    L- = (n^2 - l^2) a + 2 n l b,

splits into the two real products below.

The exact hypotheses are: n, l, a, b real, and L+ and L- defined by the two equations above.
The exact conclusion is

    L+ + L- = 2 (n^2 - l^2) a     and     L- - L+ = 4 n l b.

The single step: expand the two definitions and collect like terms.  In the sum the term
-2 n l b cancels +2 n l b, leaving twice the common part 2 (n^2 - l^2) a; in the difference
the common part (n^2 - l^2) a cancels, leaving 2 n l b - (-2 n l b) = 4 n l b.  Both hold
for every real choice of n, l, a, b; no case is split off and none is dropped.

Joins made by reading (no program checks them): none.  Every step is exact rational algebra
on the four unknowns below.  No source is used, no float is used, there is no definite
integral (A06), no trigonometry (A15), and no wave-integral composition.  No `sorry`.
"""

from chemlean import *


@theorem
def g3785_the_substitution_form():
    """With L+ and L- written out as the two defining expressions:

        L+ + L- = 2 (n^2 - l^2) a   and   L- - L+ = 4 n l b,

    for all reals n, l, a, b.

    The symbol `l` of the obligation is written `ell` in Python so that ruff's ambiguous-name
    rule (E741) stays quiet; the chemlean unknown it binds is still named `l`.
    """
    n, ell, a, b = (unknown(s) for s in ("n", "l", "a", "b"))
    L_plus = (n**2 - ell**2) * a - 2 * n * ell * b
    L_minus = (n**2 - ell**2) * a + 2 * n * ell * b
    return show(L_plus + L_minus == 2 * (n**2 - ell**2) * a) and show(
        L_minus - L_plus == 4 * n * ell * b
    )


# The same claim as the literal implication: n, l, a, b and the two numbers L_plus,
# L_minus are arbitrary reals, and the two defining equations are the antecedents.  This
# states the micro-implication with its exact hypotheses; nothing else is assumed.
n_ = unknown("n_")
ell_ = unknown("l_")
a_ = unknown("a_")
b_ = unknown("b_")
L_plus_ = unknown("L_plus_")
L_minus_ = unknown("L_minus_")


@theorem
def g3785_under_the_stated_hypotheses():
    """n, l, a, b, L+, L- real, L+ = (n^2 - l^2) a - 2 n l b, L- = (n^2 - l^2) a + 2 n l b

    imply
        L+ + L- = 2 (n^2 - l^2) a   and   L- - L+ = 4 n l b.
    """
    with given(
        L_plus_ == (n_**2 - ell_**2) * a_ - 2 * n_ * ell_ * b_,
        L_minus_ == (n_**2 - ell_**2) * a_ + 2 * n_ * ell_ * b_,
    ):
        return show(L_plus_ + L_minus_ == 2 * (n_**2 - ell_**2) * a_) and show(
            L_minus_ - L_plus_ == 4 * n_ * ell_ * b_
        )
