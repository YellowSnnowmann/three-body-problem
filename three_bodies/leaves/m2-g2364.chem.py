"""Micro-obligation g2364 for H74-B01 (see m2-g2364.md).

Exact hypotheses:

    t <= -h_* / 2,   h_* > 0.

Exact conclusion:

    t < 0.

Single step: h_* > 0 gives -h_* / 2 < 0, and t <= -h_* / 2, so t <= -h_* / 2 < 0.

Joins made by reading: none. The whole claim is one step of order arithmetic over the reals.
There is no flow, no join, no cited source, no definite integral (A06), no trigonometry (A15)
and no wave composition. No float run is used.
"""

from chemlean import *


@theorem
def g2364_the_negative_endpoint_interval_lies_below_zero():
    """h_* > 0 and t <= -h_* / 2 give t < 0.

    h_* > 0 gives -h_* / 2 < 0. Chaining t <= -h_* / 2 with -h_* / 2 < 0 gives t < 0. The
    two givens are exactly the antecedents of the micro-implication; the conclusion t < 0 is
    not among them.
    """
    t = unknown("t")
    h_star = unknown("h_ times")
    with given(h_star > 0, t <= -h_star / 2):
        return show(t < 0)


@main
def run():
    print("m2-g2364: t <= -h_*/2 and h_* > 0 give t < 0; checked.")
