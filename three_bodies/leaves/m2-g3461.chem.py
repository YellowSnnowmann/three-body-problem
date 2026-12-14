"""Leaf m2-g3461: the drift loss in `s^2` (micro-obligation SH-05).

Consumer: SH-05 under child `s1-escape-and-return-endpoint-hypotheses`, parent S1 in
[LEAF_B.md](../../LEAF_B.md).  The exact row is the SH-05 row of
[three_bodies/leaves/m1-extract-s1-escape-and-return-endpoint-hypotheses.md]
(m1-extract-s1-escape-and-return-endpoint-hypotheses.md), read.  Ledger entry: undefined.

Exact hypotheses: ds >= 0, s >= ds, s <= smax, s2 >= s - ds.
Exact conclusion: s2^2 >= s^2 - 2*smax*ds.
Single step: s - ds >= 0, so s2 >= s - ds >= 0 and squaring keeps the order,
s2^2 >= (s - ds)^2.  Expand that to s^2 - 2*s*ds + ds^2.  Then ds^2 >= 0 and,
because s <= smax and ds >= 0, -2*s*ds >= -2*smax*ds; adding the two gives
s^2 - 2*smax*ds.

`ds` is the drift in `s` over one excursion and `smax` is the uniform bound on `s`; the
obligation is the scalar arithmetic only.  No case is split off, so no case is dropped.

Joins made by reading (no program checks them): none.  Every step is exact rational
algebra on the four scalar unknowns.  No source is used as a step, no float is used, and
there is no A06, A15, wave-integral or composition dependency.
"""

from chemlean import *

# The four antecedents, exactly as the SH-05 row states them, and nothing else.
ds = unknown("ds")
s = unknown("s")
smax = unknown("smax")
s2 = unknown("s2")


@theorem
def shifted_lower_bound_is_nonnegative():
    """s2 >= s - ds and s >= ds give s - ds >= 0 and so s2 >= 0.

    The four hypotheses are exactly those of SH-05.  Only `s >= ds` and `s2 >= s - ds`
    are used in the arithmetic; the other two are carried because they belong to this
    micro-implication and must not be dropped.
    """
    with given(ds >= 0, s >= ds, s <= smax, s2 >= s - ds):
        return show(s2 >= 0)


@theorem
def squares_preserve_the_lower_bound():
    """s2 >= s - ds >= 0, so squaring both sides keeps the order: s2^2 >= (s - ds)^2."""
    with given(ds >= 0, s >= ds, s <= smax, s2 >= s - ds):
        return show(s2**2 >= (s - ds) ** 2)


@theorem
def expansion_costs_at_most_the_allowed_slack():
    """(s - ds)^2 >= s^2 - 2*smax*ds.

    Expanding, the gap is 2*ds*(smax - s) + ds^2, which is >= 0 because ds >= 0,
    s <= smax and ds^2 >= 0.
    """
    with given(ds >= 0, s >= ds, s <= smax, s2 >= s - ds):
        return show((s - ds) ** 2 >= s**2 - 2 * smax * ds)


@theorem
def the_drift_loss_bound():
    """The obligation itself: s2^2 >= s^2 - 2*smax*ds, for the four stated hypotheses."""
    with given(ds >= 0, s >= ds, s <= smax, s2 >= s - ds):
        return show(s2**2 >= s**2 - 2 * smax * ds)
