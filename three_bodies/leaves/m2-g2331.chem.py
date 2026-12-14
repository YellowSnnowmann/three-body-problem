"""Leaf m2-g2331: the band-variable rewrite `e2 k = k - 2 beta eta2` from the H21R-03 hypotheses.

Canonical micro-obligation g2331, consumer H21R-03 of `h21-return-map-differentiated`
(child of parent H2).  Ledger entry: undefined (no row for g2331 exists in the ledger files
of this worktree); the exact text is the workflow task text, and the same row is H21R-03 of
`m1-extract-h21-return-map-differentiated.md`.  In the child's own program this implication
is the theorem `eccentricity_in_band_variables` of `h21-return-map-differentiated.chem.py`.

Exact hypotheses: k > 0; p > 0; e2 k^2 = k^2 + 2 b hh^2; b = -beta p^2; eta2 k = p^2 hh^2.
Exact conclusion: e2 k = k - 2 beta eta2.
Single step: substitute b, divide by k > 0, substitute eta2 k = p^2 hh^2.

Joins made by reading (no program checks them): none.  Every step is exact rational equality
arithmetic on the seven real unknowns below.  No source is used, no float is used, no other
leaf is composed in, and there is no A06, A15 or wave-composition dependency.  The five
antecedents of the final theorem are exactly those of the micro-implication, and the desired
conclusion is not among them.  No `sorry`.
"""

from fractions import Fraction as Q

from chemlean import *

e2, b, hh, k, p = unknown("e2"), unknown("b"), unknown("hh"), unknown("k"), unknown("p")
beta, eta2 = unknown("beta"), unknown("eta2")


@theorem
def after_substituting_b():
    """k > 0, p > 0, e2 k^2 = k^2 + 2 b hh^2, b = -beta p^2, eta2 k = p^2 hh^2
    ==>  e2 k^2 = k^2 - 2 beta p^2 hh^2.

    First part of the single step: replace b by -beta p^2 in the eccentricity identity.
    """
    with given(
        k > 0,
        p > 0,
        e2 * k**2 == k**2 + 2 * b * hh**2,
        b == -beta * p**2,
        eta2 * k == p**2 * hh**2,
    ):
        return show(e2 * k**2 == k**2 - 2 * beta * p**2 * hh**2)


@theorem
def after_dividing_by_k():
    """k > 0, p > 0, e2 k^2 = k^2 - 2 beta p^2 hh^2  ==>  e2 k = k - 2 beta p^2 hh^2 / k.

    Second part of the single step: k > 0 makes k nonzero, so both sides divide by k.
    """
    with given(k > 0, p > 0, e2 * k**2 == k**2 - 2 * beta * p**2 * hh**2):
        return show(e2 * k == k - 2 * beta * p**2 * hh**2 / k)


@theorem
def after_substituting_eta2():
    """k > 0, eta2 k = p^2 hh^2  ==>  p^2 hh^2 / k = eta2.

    Third part of the single step: k > 0 makes k nonzero, so eta2 k = p^2 hh^2 divides by k.
    """
    with given(k > 0, eta2 * k == p**2 * hh**2):
        return show(p**2 * hh**2 / k == eta2)


@theorem
def g2331():
    """k > 0, p > 0, e2 k^2 = k^2 + 2 b hh^2, b = -beta p^2, eta2 k = p^2 hh^2
    ==>  e2 k = k - 2 beta eta2.

    The exact micro-implication.  The three parts above chain into the single step: substitute
    b, divide by k > 0, substitute eta2 k = p^2 hh^2.  It holds for every choice of the seven
    reals under these bounds; no case is split off and none is dropped.
    """
    with given(
        k > 0,
        p > 0,
        e2 * k**2 == k**2 + 2 * b * hh**2,
        b == -beta * p**2,
        eta2 * k == p**2 * hh**2,
    ):
        return show(
            e2 * k == k - 2 * beta * eta2,
            using=[
                e2 * k**2 == k**2 - 2 * beta * p**2 * hh**2,
                e2 * k == k - 2 * beta * p**2 * hh**2 / k,
                p**2 * hh**2 / k == eta2,
            ],
        )


# --- Non-vacuity: one exact rational instance of the hypotheses and the conclusion -----------

K0, P0, BETA0, HH0 = Q(2), Q(3), Q(1), Q(5)
B0 = -BETA0 * P0**2
E2_0 = (K0**2 + 2 * B0 * HH0**2) / K0**2
ETA2_0 = P0**2 * HH0**2 / K0


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """k = 2, p = 3, beta = 1, hh = 5, b = -9, e2 = -223/2, eta2 = 225/2.

    Every antecedent holds, and e2 k = -223 = k - 2 beta eta2.  This is non-vacuity
    evidence for the same implication, not a different or weaker claim.
    """
    return (
        K0 > 0
        and P0 > 0
        and E2_0 * K0**2 == K0**2 + 2 * B0 * HH0**2
        and B0 == -BETA0 * P0**2
        and ETA2_0 * K0 == P0**2 * HH0**2
        and E2_0 * K0 == K0 - 2 * BETA0 * ETA2_0
    )
