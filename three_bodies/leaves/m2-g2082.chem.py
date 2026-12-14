"""Micro-obligation g2082 for h5-hyperbolic-max-step (see m2-g2082.md).

The claim is one scalar step of row HMS-13 in
`m1-extract-h5-hyperbolic-max-step.md`: with `mu >= 0`, `A <= mu` and a bound on `Mj`
by `max(mu, A)`, the bound by `mu` follows, because `max(mu, A) = mu` when `A <= mu`.

Joins made by reading: none. The whole claim is an order comparison and the maximum of
two reals, decided by chemlean's own maximum rule. There is no flow, no cited source, no
integral (A06), no trigonometry (A15) and no wave composition. No float is used.
"""

from chemlean import *


@theorem
def g2082_the_max_of_a_dominated_pair_is_the_dominating_member():
    """mu >= 0, A <= mu, Mj <= max(mu, A)  =>  Mj <= mu.

    `max(mu, A)` is `mu` when `A <= mu`: chemlean decides the comparison `A > mu` on
    the given `A <= mu` and keeps the first argument. The bound `Mj <= max(mu, A)` is
    then the bound `Mj <= mu`, with nothing else assumed.
    """
    mu, A, Mj = (unknown(n) for n in ("mu", "A", "Mj"))
    with given(mu >= 0, A <= mu):  # noqa: SIM300 (the row states A <= mu)
        top = max(mu, A)
        with given(Mj <= top):
            return show(Mj <= mu)
