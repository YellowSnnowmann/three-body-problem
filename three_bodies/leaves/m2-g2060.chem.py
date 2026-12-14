"""Micro-obligation g2060 (ledger row H16-08): the tide term, divided by p^2, is O(p^4).

Canonical micro-obligation g2060 for the consumer `H16-08` of child
`h16-action-coordinate-identity`.  The ledger row is
`three_bodies/leaves/m1-extract-h16-action-coordinate-identity.md`, section H16-08.

Exact hypotheses (exactly the antecedents of the micro-implication):

    C > 0;  0 < p <= 1;  0 <= Psi;  Psi <= C p^6.

Exact conclusion:

    Psi / p^2 <= C p^4   and   C p^4 <= C p^2.

Single step: divide the Psi bound by p^2 > 0; p^2 <= 1 and C > 0 give the second inequality.

What this leaf is.  The child grants the tide size Psi = O(p^6) (its join J2, the quadrupole
size q^2/R^3 with R of order p^-2, read from note 184 section 1 and not rechecked).  This leaf
checks only the scalar consequence of that granted size: after division by p^2 the tide term is
at most C p^4, and since p <= 1 the fourth power is at most the square, so the term is also
O(p^2).  The physical size itself is the dropped dependency D-J2 and is not proved here.

The scalar division is not a join: `Psi <= C p^6` is a given, `p > 0` makes `p^2 > 0`, and
`Psi / p^2 <= C p^6 / p^2 = C p^4` is exact rational algebra on the unknowns.  No source is
cited, no float is used, there is no definite integral (A06), no trigonometry (A15), no
wave-integral composition, and no dependence on another leaf.

JOINS MADE BY READING (no program checks them): none.  Every step is exact rational algebra on
the unknowns below.  The desired conclusions are not antecedents: the only givens are the four
stated hypotheses.  No `sorry`.
"""

from chemlean import *


@theorem
def division_by_p_squared_preserves_the_tide_bound():
    """0 < p and Psi <= C p^6 give Psi / p^2 <= C p^4.

    p > 0 makes p^2 > 0, so dividing the given bound by p^2 keeps the order, and
    p^6 / p^2 = p^4.  This is the first half of the single step.
    """
    C, p, Psi = (unknown(n) for n in ("C", "p", "Psi"))
    with given(p > 0, Psi <= C * p**6):
        return show(Psi / p**2 <= C * p**4)


@theorem
def the_fourth_power_is_below_the_square():
    """C > 0 and 0 < p <= 1 give C p^4 <= C p^2.

    p <= 1 and p > 0 give p^2 <= 1; multiplying by p^2 > 0 gives p^4 <= p^2; multiplying by
    C > 0 gives the claim.  This is the second half of the single step.
    """
    C, p = (unknown(n) for n in ("C", "p"))
    with given(C > 0, p > 0, p <= 1):
        return show(C * p**4 <= C * p**2)


@theorem
def g2060():
    """The full micro-implication: the four antecedents give Psi/p^2 <= C p^4 <= C p^2.

    Divide the Psi bound by p^2 > 0 for the first inequality; use p^2 <= 1 and C > 0 for the
    second.  No case is split off and none is dropped; the argument holds for every choice of
    the four antecedents.
    """
    C, p, Psi = (unknown(n) for n in ("C", "p", "Psi"))
    with given(C > 0, p > 0, p <= 1, Psi >= 0, Psi <= C * p**6):
        return show(Psi / p**2 <= C * p**4) and show(C * p**4 <= C * p**2)


@main
def run():
    print("m2-g2060: tide over p squared is p fourth; checked.")
