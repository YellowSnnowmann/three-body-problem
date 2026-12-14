"""Micro-obligation g3389, row H16-17 for child h16-action-coordinate-identity
(see m2-g3389.md).

The exact claim, and nothing else:

    p > 0, x = p^2 * t  ==>  t = x / p^2.

The single step written out:

    x = p^2 * t, and p^2 != 0 because p > 0, so divide both sides by p^2:
    x / p^2 = (p^2 * t) / p^2 = t.

Joins made by reading: none.  The claim is one algebraic implication over the
reals, shown by chemlean's prover.  There is no flow, no join, no cited source,
no integral (A06), no trigonometry (A15) and no wave composition.  No float run
is used.

`p` is declared `above=0`, which is exactly the antecedent `p > 0`.  No other
unknown carries a domain.  The only given is the equation `x = p^2 * t`; the
conclusion `t = x / p^2` is not among the givens.
"""

from chemlean import *

# The one numeric antecedent: p > 0.  That makes p^2 > 0, so the division by
# p^2 in the conclusion is an ordinary division of reals.
p = unknown("p", above=0)
x = unknown("x")
t = unknown("t")


@theorem
def g3389_action_coordinate_inverts_the_scaling():
    """p > 0, x = p^2 * t  ==>  t = x / p^2.

    The single step: divide the given equation `x = p^2 t` by `p^2 > 0`.
    p > 0 makes p^2 nonzero, so `t = x / p^2` is the same relation as
    `t * p^2 = x`, which is the given with its sides exchanged and the product
    commuted.  Nothing else is assumed and no case is split off.
    """
    with given(x == p**2 * t):
        nonzero = show(p**2 != 0)
        cross = show(t * p**2 == x)
        return nonzero and cross and show(t == x / p**2)


# The same claim written as the literal implication, with `p > 0` and `x = p^2 t`
# as explicit `given`s rather than with p's domain carrying the positivity.  This is
# a cross-check on the encoding, not a different or weaker claim.
p_ = unknown("p_")
x_ = unknown("x_")
t_ = unknown("t_")


@theorem
def g3389_action_coordinate_inverts_the_scaling_under_the_stated_hypotheses():
    """p_ > 0, x_ = p_^2 t_  ==>  t_ = x_ / p_^2, with the antecedents in `given`.

    The same single step: p_ > 0 makes p_^2 nonzero, so dividing x_ = p_^2 t_ by
    p_^2 gives t_ = x_ / p_^2.  The two given antecedents are exactly `p_ > 0` and
    `x_ = p_^2 t_`; the conclusion is not among them.
    """
    with given(p_ > 0), given(x_ == p_**2 * t_):
        return show(t_ == x_ / p_**2)
