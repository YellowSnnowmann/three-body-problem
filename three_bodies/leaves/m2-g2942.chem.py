"""Micro-obligation g2942 for Q-M03 and Q-M08 (see m2-g2942.md).

The claim is the pointwise order step of the Q ledger, rows Q-M03 and Q-M08 of
m1-extract-q.md: from a peak M at or above B + a and a size S at or above M - a, with a > 0,
conclude S >= B. The one step is

    S >= M - a >= (B + a) - a = B.

The program binds the peak, the bound and the size as `peak`, `bound` and `size` (the M, B and S
of the claim) to keep the names lower-case for the linter.

Joins made by reading: none. The claim is a single chain of order arithmetic over reals. There is
no flow, normal form, remainder estimate, cited paper, A06 integral, A15 trigonometry, or
wave-integral composition. No float run is used.
"""

from chemlean import *

peak = unknown("M comma the visit peak")
bound = unknown("B comma the fixed bound")
size = unknown("S comma the size")
a = unknown("a comma the close minus pair bound")


@theorem
def g2942_a_peak_past_every_bound_takes_the_size_past_every_bound():
    """peak >= bound + a, size >= peak - a, a > 0: size >= peak - a >= (bound + a) - a = bound."""
    with given(peak >= bound + a, size >= peak - a, a > 0):
        return show(size >= bound)
