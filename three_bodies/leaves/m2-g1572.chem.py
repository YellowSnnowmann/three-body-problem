"""Leaf m2-g1572: the product bound T w^2 >= mu^3 and its scaled form.

Canonical micro-obligation g1572 for the consumer `H74-J02` of child `H74`.  Ledger entry:
undefined.  The obligation is the real implication

    T >= mu,  |w| >= mu,  mu > 0,  K > 0   =>   T w^2 >= mu^3 > 0   and
                                               T w^2 / K^2 >= mu^3 / K^2 > 0.

Single step: `|w| >= mu` gives `w^2 >= mu^2`; multiplying `T >= mu` by `w^2 >= mu^2` gives
`T w^2 >= mu^3`; dividing by `K^2 > 0` gives the scaled form.

The size step is the only place a case is taken: `|w|` is written `w` where `w >= 0` and `-w`
otherwise, and each path squares the resulting one-sided bound.  Both paths show the same
claim, so the claim is kept with neither sign given.  Every other step is exact rational
algebra on the four unknowns.

Joins made by reading (no program checks them): none.  No source is cited, no float is used,
there is no definite integral (A06), no trigonometry (A15), no wave-integral composition, and
no dependency on another leaf.  The desired conclusion `T w^2 >= mu^3` is not an antecedent:
the only givens are the four stated ones (plus the divisor side conditions the language asks
for, which follow from `mu > 0` and `K > 0`).  No `sorry`.
"""

from chemlean import *


@theorem
def the_size_squared_is_at_least_mu_squared():
    """mu > 0 and |w| >= mu give w^2 >= mu^2.

    Take the sign of w.  Where w >= 0, |w| is w, so w >= mu >= 0 and squaring gives
    w^2 >= mu^2.  Where w <= 0, |w| is -w, so -w >= mu > 0 and squaring gives w^2 >= mu^2.
    This is the size step that lets mu^2 stand under mu in the product.
    """
    w = unknown("w")
    mu = unknown("mu")
    with given(mu > 0, abs(w) >= mu):
        if w >= 0:
            return show(w**2 >= mu**2)
        return show(w**2 >= mu**2)


@theorem
def g1572():
    """The full micro-implication: the four antecedents give the two product bounds.

    The size step gives w^2 >= mu^2.  Since mu > 0, also T >= mu > 0 and w^2 >= mu^2 > 0, so
    multiplying the two one-sided bounds gives T w^2 >= mu * mu^2 = mu^3.  Its positivity is
    mu > 0.  Dividing by K^2 > 0 keeps the inequality and the strict positivity, giving
    T w^2 / K^2 >= mu^3 / K^2 > 0.
    """
    T = unknown("T")
    w = unknown("w")
    mu = unknown("mu")
    K = unknown("K")
    with given(T >= mu, abs(w) >= mu, mu > 0, K > 0):  # noqa: SIM300
        if w >= 0:
            return (
                show(T * w**2 >= mu**3)
                and show(mu**3 > 0)
                and show(T * w**2 / K**2 >= mu**3 / K**2)
                and show(mu**3 / K**2 > 0)
            )
        return (
            show(T * w**2 >= mu**3)
            and show(mu**3 > 0)
            and show(T * w**2 / K**2 >= mu**3 / K**2)
            and show(mu**3 / K**2 > 0)
        )


@main
def run():
    print("m2-g1572: the product bound T w^2 >= mu^3 and its scaled form; checked.")
