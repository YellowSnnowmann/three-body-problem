"""Micro-obligation g3221 for consumer S2X-13 of child s2-transversal-exit-section (parent S2).

Exact hypotheses: reals Rb, Ra, S with `not (min(Rb, Ra) <= S <= max(Rb, Ra))`.
Exact conclusion: `S != Rb and S != Ra`.

Single step: `Rb` and `Ra` lie in their own closed interval; equality would put `S` in it.
Both `Rb` and `Ra` lie in the closed interval with ends `min(Rb, Ra)` and `max(Rb, Ra)`. If
`S` were equal to `Rb`, or to `Ra`, then `S` would lie in that closed interval, which the
hypothesis denies. So `S` differs from both ends.

The antecedent is written as the `if not (...)` case split, so it is exactly the antecedent of
the implication and nothing more. Where the antecedent fails (`S` lies in the closed interval)
the implication is vacuous and nothing is claimed. On every path where the antecedent holds, the
negated interval membership is given and both disequalities are shown. The conclusion is not
assumed, and no comparison is added to the givens beyond the antecedent's own case sides.

Joins made by reading: none. The whole claim is one order step over the reals, which chemlean
proves from its own rules for `min`, `max`, the real order and `and`-cases. There is no flow, no
hand join, no cited source, no integral (A06), no trigonometry (A15) and no wave-integral
composition. No float run is used: every step is exact, over symbolic unknowns only.
"""

from chemlean import *

Rb = unknown("Rb")
Ra = unknown("Ra")
S = unknown("S")


@theorem
def g3221_outside_the_closed_interval_is_neither_endpoint():
    """Exact hypotheses: reals Rb, Ra, S with not (min(Rb, Ra) <= S <= max(Rb, Ra)).
    Exact conclusion: S != Rb and S != Ra.

    Take the two ends lo = min(Rb, Ra) and hi = max(Rb, Ra). Both Rb and Ra lie in [lo, hi].
    The `if not (...)` takes the antecedent as its cases: on the branch inside [lo, hi] the
    implication is vacuously true, and on every branch outside it the interval membership is
    denied, so S equals neither end. Both disequalities are shown on each such branch.
    """
    lo = min(Rb, Ra)
    hi = max(Rb, Ra)
    if not (lo <= S <= hi):
        return show(S != Rb) and show(S != Ra)  # noqa: SIM300 (the conclusion is stated as asked)
    return True
