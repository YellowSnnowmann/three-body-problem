"""Micro-obligation g0475, serving P2-09 (child P2 "Certify equality at the escape threshold",
leaf b4-p-parabolic-b2-computable-separation-equivalence).

Exact hypotheses: e >= 0; abs(Delta - A) <= e; A < -e.
Exact conclusion: phi = -A - e satisfies phi > 0 and -Delta >= phi.

Single step: phi = -A - e > 0 from A < -e; and Delta <= A + e (the upper half of the absolute-value
bound) gives -Delta >= -A - e = phi.

Joins made by reading: none. The whole claim is order arithmetic on real numbers under the three
stated hypotheses. There is no flow, no pair geometry, no computable analysis, no cited source, no
integral (A06), no trigonometry (A15) and no wave-integral composition. No float run is used; no
`sorry` is used and no hand join is assumed.
"""

from chemlean import *


@theorem
def the_separation_value_from_a_negative_search_is_positive_and_below_minus_delta():
    """With e >= 0, abs(Delta - A) <= e and A < -e: phi = -A - e has phi > 0 and -Delta >= phi.

    A < -e gives A + e < 0, hence phi = -A - e > 0. The absolute-value bound gives
    Delta - A <= e, hence Delta <= A + e, hence -Delta >= -A - e = phi.
    """
    d = unknown("Delta")
    a = unknown("A")
    e = unknown("e")
    with given(e >= 0, abs(d - a) <= e, a < 0 - e):
        phi = 0 - a - e
        return show(phi > 0) and show(0 - d >= phi)


# The two conclusions drawn one at a time, with exactly the same three antecedents each
# time, so each half of the step is checked on its own.
@theorem
def the_negative_search_value_is_positive():
    """A < -e gives phi = -A - e > 0, from the full antecedent set."""
    d = unknown("Delta")
    a = unknown("A")
    e = unknown("e")
    with given(e >= 0, abs(d - a) <= e, a < 0 - e):
        return show(0 - a - e > 0)


@theorem
def the_negative_search_value_is_below_minus_delta():
    """abs(Delta - A) <= e gives Delta <= A + e, hence -Delta >= -A - e, from the full set."""
    d = unknown("Delta")
    a = unknown("A")
    e = unknown("e")
    with given(e >= 0, abs(d - a) <= e, a < 0 - e):
        return show(0 - d >= 0 - a - e)
