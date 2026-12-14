"""Micro-obligation g0646, consumer B4A2-17 under child
`b4-m1-margin-a2-margin-iff-bounded-diameter` (see m2-g0646.md).

Ledger entry: undefined.  The exact statement is row B4A2-17 of
`m1-extract-b4-m1-margin-a2-margin-iff-bounded-diameter.md`.

Exact hypotheses:
    u_* = c B_min/D;   c > 0;   B_min > 0;   D > 0;   u_* > 0.
Exact conclusion:
    c B_min/u_* = D.
Single step:
    substitute u_* and cancel c B_min != 0.

`c`, `B_min`, `D` and `u_*` are the positive physical quantities of the child: `c > 0` is the
turn-sandwich constant (275/686 in the merged form, but free here), `B_min > 0` the lower bound
on `B_k`, `D > 0` the diameter, `u_* > 0` the common turn margin.  They are declared `above=0`
so that the quotients `c B_min/D` and `c B_min/u_*` are defined when they are written.  This is
not an extra antecedent: the micro-implication already states every one of `c > 0`, `B_min > 0`,
`D > 0` and `u_* > 0`, so the declared domains assume nothing beyond its hypotheses.  The
explicit antecedents in the main `given` are exactly the five of the micro-implication.  The
equality `u_* = c B_min/D` is carried because the statement carries it; it is the definition
being substituted, not a hidden conclusion: the conclusion is the different equation
`c B_min/u_* = D`.

Joins made by reading (no program checks them): none.  Every step is exact real algebra on the
unknowns below, checked by chemlean's prover with the five antecedents as the only givens.  No
source is read or quoted, no float is used, no other leaf is imported, there is no `sorry`, and
there is no A06 (definite integral), A15 (trigonometry) or wave-integral composition.
"""

from fractions import Fraction

from chemlean import *

# The four names of the micro-obligation.  c is the sandwich constant, B_min a lower bound on
# B_k, D the diameter, u_* the common turn margin.  Their positivity is an explicit antecedent
# of the statement, so `above=0` adds nothing to the hypotheses; it only makes the quotients
# well defined when written.
_c = unknown("c", above=0)
_Bmin = unknown("B_min", above=0)
_D = unknown("D", above=0)
_ustar = unknown("u_ times", above=0)

# One exact case meeting every given and the conclusion: c = 2, B_min = 3, D = 5 give
# u_* = 2*3/5 = 6/5, and c B_min/u_* = 6/(6/5) = 5 = D.  A witness for the prover's case
# search only; it is checked against every given and the conclusion.
_CASE = [
    _c == 2,
    _Bmin == 3,
    _D == 5,
    _ustar == exact("6/5"),
]


@theorem
def substituting_the_margin_gives_the_product():
    """u_* = c B_min/D and D > 0 imply c B_min = u_* D.

    Multiply the defining equality by the positive (hence nonzero) number D.  This is the
    substitution the ledger names: the right side c B_min/D times D cancels the D.
    """
    with given(_ustar == _c * _Bmin / _D, _D > 0):
        return show(_c * _Bmin == _ustar * _D)


@theorem
def cancelling_the_nonzero_product():
    """c B_min = u_* D, u_* > 0, c > 0 and B_min > 0 imply c B_min/u_* = D.

    Divide c B_min = u_* D by the positive (hence nonzero) number u_*.  The factor c B_min is
    nonzero because c > 0 and B_min > 0, but the cancellation actually used is by u_*, which is
    the quantity divided by; u_* > 0 is exactly what makes that division legal.
    """
    with given(_c * _Bmin == _ustar * _D, _ustar > 0, _c > 0, _Bmin > 0):
        return show(_c * _Bmin / _ustar == _D)


@theorem
def g0646():
    """u_* = c B_min/D, c > 0, B_min > 0, D > 0, u_* > 0  ==>  c B_min/u_* = D.

    The exact micro-implication.  Substituting u_* = c B_min/D into c B_min/u_* gives
    c B_min / (c B_min/D) = D, the cancellation of the nonzero factor c B_min (nonzero because
    c > 0 and B_min > 0).  The antecedents are exactly the five stated, and the conclusion is
    an equation distinct from the given one.  No case is split off and none is dropped: the
    argument holds for every real c, B_min, D, u_* meeting the hypotheses.
    """
    with given(
        _ustar == _c * _Bmin / _D,
        _c > 0,
        _Bmin > 0,
        _D > 0,
        _ustar > 0,
        example=_CASE,
    ):
        return show(_c * _Bmin / _ustar == _D)


# --- Non-vacuity: the same exact instance, at a non-unit margin -------------------------------
#
# c = 2, B_min = 3, D = 5 give u_* = 6/5, and c B_min/u_* = 6/(6/5) = 5 = D.  Every antecedent
# and the conclusion hold exactly.
c0, Bmin0, D0, ustar0 = Fraction(2), Fraction(3), Fraction(5), Fraction(6, 5)


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """c = 2, B_min = 3, D = 5, u_* = 6/5: all antecedents and the conclusion hold exactly.

    This is non-vacuity evidence, not a different or weaker claim.
    """
    return (
        ustar0 == c0 * Bmin0 / D0
        and c0 > 0
        and Bmin0 > 0
        and D0 > 0
        and ustar0 > 0
        and c0 * Bmin0 / ustar0 == D0
    )
