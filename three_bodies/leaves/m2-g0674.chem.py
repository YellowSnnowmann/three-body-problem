"""Micro-obligation g0674 for h16-action-coordinate-identity (see m2-g0674.md).

The claim is the bottom-endpoint row H16-13 of the ledger
m1-extract-h16-action-coordinate-identity.md: with d > 0 and -d/2 <= off <= d/2, the point
t = f + off at f = d lies strictly below 2d, so d + off < 2d.

Joins made by reading: none. The whole claim is one step of order arithmetic over the reals.
There is no flow, no join, no cited source, no integral (A06), no trigonometry (A15) and no
wave composition. No float run is used.
"""

from chemlean import *


@theorem
def g0674_bottom_endpoint_lands_below_two_d():
    """d > 0 and -d/2 <= off <= d/2 give d + off < 2d.

    off <= d/2 gives d + off <= 3d/2; d > 0 gives 3d/2 < 2d. The lower bound off >= -d/2 is
    carried so the antecedents are exactly those of the micro-implication; no step here needs it.
    """
    d, off = unknown("d"), unknown("off")
    with given(d > 0, off >= -d / 2, off <= d / 2):
        return show(d + off < 2 * d)
