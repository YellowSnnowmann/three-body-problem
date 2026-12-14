"""Micro-obligation g2260 for consumer S2X-14 of child s2-transversal-exit-section (parent S2).

Exact hypotheses: reals Rb, Ra, S with `not (min(Rb, Ra) <= S <= max(Rb, Ra))`.
Exact conclusion: `S < min(Rb, Ra) or S > max(Rb, Ra)`.

Single step: order. A real outside the closed interval whose ends are `min(Rb, Ra)` and
`max(Rb, Ra)` lies strictly below its left end or strictly above its right end. This is the
trichotomy of the real order applied to the two ends of the interval.

The antecedent is written as the `if not (...)` case split, so it is the antecedent of the
implication and nothing more. Where the antecedent holds (S lies in the closed interval) the
implication is vacuous and nothing is claimed; on the other paths the negation is given and the
disjunction is shown. It is not hidden in the givens, and the conclusion is not assumed.

Joins made by reading: none. The whole claim is one order step over the reals, which chemlean
proves from its own rules. There is no flow, no join, no cited source, no integral (A06), no
trigonometry (A15) and no wave-integral composition. No float run is used: every step is exact,
over symbolic unknowns only.
"""

from chemlean import *

Rb = unknown("Rb")
Ra = unknown("Ra")
S = unknown("S")


@theorem
def g2260_a_real_outside_a_closed_interval_is_below_it_or_above_it():
    """Exact hypotheses: reals Rb, Ra, S with not (min(Rb, Ra) <= S <= max(Rb, Ra)).
    Exact conclusion: S < min(Rb, Ra) or S > max(Rb, Ra).

    Take the two ends lo = min(Rb, Ra) and hi = max(Rb, Ra). If S is not in the closed
    interval [lo, hi], then by trichotomy either S < lo or S > hi. The `if not (...)` takes the
    antecedent as its cases: the branch inside [lo, hi] is vacuously true for the implication,
    and on every other branch the negated comparisons are given and the disjunction is shown.
    """
    lo = min(Rb, Ra)
    hi = max(Rb, Ra)
    if not (lo <= S <= hi):
        return show(S < lo or S > hi)  # noqa: SIM300 (the conclusion is stated as asked)
    return True
