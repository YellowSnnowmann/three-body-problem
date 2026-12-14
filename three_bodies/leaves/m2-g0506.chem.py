"""Leaf m2-g0506: the clearance bound survives the damped sweep.

Canonical micro-obligation g0506, consumer SH-10
(child `s1-escape-and-return-endpoint-hypotheses`, parent S1, LEAF_B row S1).
Ledger entry: undefined.

Exact hypotheses: r >= 0, r <= 2*ahi, c >= 0, c <= 1, R >= 2*ahi + d.
Exact conclusion: R - c*r >= d.
Single step: c*r <= r <= 2*ahi; so R - c*r >= R - 2*ahi >= d.

Joins made by reading (no program checks them): none.  Every step is exact
rational arithmetic on the unknowns below.  No source is used, no float is
used, and no other leaf is composed in.  The five antecedents written in the
`given` are exactly those of the micro-implication; nothing else is assumed.
"""

from chemlean import *


@theorem
def the_clearance_bound_survives_after_damping():
    """Given r >= 0, r <= 2*ahi, c >= 0, c <= 1, R >= 2*ahi + d, then R - c*r >= d.

    The single step of the obligation, in two parts.  First, `c <= 1` with
    `r >= 0` gives `c*r <= r`, and `r <= 2*ahi` gives `c*r <= 2*ahi`.  Second,
    `R >= 2*ahi + d` subtracts `c*r <= 2*ahi` to leave `R - c*r >= d`.  It
    holds for every choice of the five reals under these bounds; no case is
    split off and none is dropped.
    """
    r = unknown("r")
    ahi = unknown("ahi")
    c = unknown("c")
    R = unknown("R")
    d = unknown("d")

    with given(r >= 0, r <= 2 * ahi, c >= 0, c <= 1, R >= 2 * ahi + d):  # noqa: SIM300 (as stated)
        return show(R - c * r >= d)


@theorem
def the_clearance_bound_survives_after_damping_in_domains():
    """The same implication with the lower bounds carried as domains.

    A cross-check on the encoding, not a different or weaker claim.  `r` and
    `c` are declared `above=0`, so `r >= 0` and `c >= 0` live in their domains
    and the three upper/lower bounds sit in the `given`.  The conclusion and
    the remaining antecedents are unchanged.
    """
    r = unknown("r_", above=0)
    ahi = unknown("ahi_")
    c = unknown("c_", above=0)
    R = unknown("R_")
    d = unknown("d_")

    with given(r <= 2 * ahi, c <= 1, R >= 2 * ahi + d):  # noqa: SIM300 (as stated)
        return show(R - c * r >= d)
