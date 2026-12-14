"""Leaf m2-g3161: two vanishing apsidal combinations force both factors to vanish.

Canonical micro-obligation g3161, consumer `h77-degenerate-apsidal-cases`, obligation H77R-02.
Ledger entry: undefined (the exact text is carried below, not in a shard).

Exact hypotheses (all of them, and nothing else):

    n, l, a, b  real;
    L+ == (n**2 - l**2)*a - 2*n*l*b;
    L- == (n**2 - l**2)*a + 2*n*l*b;
    L+ == 0;
    L- == 0.

Exact conclusion:

    (n**2 - l**2)*a == 0  and  n*l*b == 0.

Single step: add the two vanishing combinations to get 2*(n**2 - l**2)*a == 0, subtract them
to get 4*n*l*b == 0, then divide by 2 and by 4.

JOINS MADE BY READING: none.  Every step is exact rational algebra on the reals below.  No
source is used, no float is used, no other leaf is composed in, and no `sorry` is left.  The
antecedents are exactly those of the micro-implication: the two definitions of L+ and L-, and
the two equations saying each is zero.  The definitions name the combinations; they are not
the conclusion.  The conclusion is the conjunction of the two factors, which no single given
states.  No definite integral (A06), no trigonometry (A15), no wave-integral composition and
no float appears here.
"""

from chemlean import *


@theorem
def g3161():
    """Under L+ = L- = 0, both (n^2 - l^2)*a and n*l*b vanish.

    Let L+ = (n^2 - l^2)*a - 2*n*l*b and L- = (n^2 - l^2)*a + 2*n*l*b, and suppose
    L+ = 0 and L- = 0.  Then

        L+ + L- = 2*(n^2 - l^2)*a = 0,   so   (n^2 - l^2)*a = 0,
        L- - L+ = 4*n*l*b          = 0,   so   n*l*b          = 0.

    The divisions are by the nonzero numerals 2 and 4.  This is the exact conclusion of
    g3161, for every real n, l, a, b.
    The symbol `l` of the obligation is written `ell` here so that ruff's ambiguous-name rule
    (E741) stays quiet; the chemlean unknown it binds is still named `l`.
    """
    n, ell, a, b = (unknown(name) for name in ("n", "l", "a", "b"))
    Lp = unknown("Lp")
    Lm = unknown("Lm")
    with (
        given(
            Lp == (n**2 - ell**2) * a - 2 * n * ell * b,
            Lm == (n**2 - ell**2) * a + 2 * n * ell * b,
            Lp == 0,
            Lm == 0,
        ),
    ):
        return show((n**2 - ell**2) * a == 0) and show(n * ell * b == 0)
