"""Micro-obligation g3821 for consumer S2C-12 (child s2-switch-certificate-carry, parent S2).

Exact hypotheses: V > 0, tau == (h - 1)*d/(2*V).
Exact conclusion: tau*(2*V) == (h - 1)*d.
Single step: multiply the definition by 2*V != 0.

Joins made by reading: none.  This is exact field arithmetic over the real unknowns h, d, V
and tau.  The only fact beyond the two hypotheses is that V > 0 makes 2*V nonzero, so the
division in the definition can be undone.  There is no flow, no hand join, no cited source, no
integral (A06), no trigonometry (A15), no wave-integral composition and no float.
"""

from chemlean import *

# `V` is declared above zero so that the division by `2*V` in the definition is defined; that
# is the same fact as the first hypothesis, `V > 0`, which is still stated in `given` below.
h, d, tau = unknown("h"), unknown("d"), unknown("tau")
V = unknown("V", above=0)


@theorem
def twice_a_positive_is_nonzero():
    """V > 0 gives 2*V != 0, so the divisor in the definition can be cancelled."""
    with given(V > 0):
        return show(2 * V != 0)


@theorem
def g3821():
    """V > 0 and tau == (h - 1)*d/(2*V) give tau*(2*V) == (h - 1)*d.

    Multiply both sides of the definition by the nonzero number 2*V and cancel the divisor.
    """
    with given(V > 0, tau == (h - 1) * d / (2 * V)):
        return show(
            tau * (2 * V) == (h - 1) * d,
            using=[twice_a_positive_is_nonzero()],
        )


@main
def show_it():
    print("g3821 checked")
