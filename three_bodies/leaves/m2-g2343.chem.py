"""Leaf m2-g2343: the defining energy relation gives D as minus the correction.

Canonical micro-obligation g2343, consumer H61-02: child H61 (note 185 section 2,
"One exponentially accurate coordinate") under parent H6 (note 185 section 1).
Ledger entry: undefined.

Exact hypotheses: p > 0; q = 1/(2*I^2); E = -q + c.
Exact conclusion: (-q - E)/p^2 = -c/p^2.
Single step: substitute E, so -q - E = -q - (-q + c) = -c; divide by p^2 > 0.

The antecedent q = 1/(2*I^2) is written in the cleared form 2 q I^2 = 1.  chemlean
rightly refuses a division by a name that may be zero, and the cleared form is the
same equation: it entails I != 0, so no case is added or dropped, and nothing beyond
the three stated antecedents is assumed.  The conclusion does not mention I, so its
sign is not a case of this implication.

Joins made by reading (no program checks them): none.  Every step is exact rational
algebra on the unknowns below.  No source is used as a step of proof, no float is
used, and there is no A06 integral, A15 trigonometry or wave-composition dependency.
No `sorry`.
"""

from chemlean import *


@theorem
def the_substitution_cancels_the_q_terms():
    """For arbitrary q and c: -q - (-q + c) = -c.

    This is the first half of the single step, stated with no hypothesis at all.
    """
    q, c = unknown("q"), unknown("c")
    return show(-q - (-q + c) == -c)


@theorem
def g2343_the_micro_implication():
    """With p > 0, 2 q I^2 = 1 and E = -q + c: (-q - E)/p^2 = -c/p^2.

    The only givens are the three antecedents of the micro-implication, one for
    one.  The substitution -q - E = -c and the division by p^2 > 0 are both shown,
    so neither the intermediate result nor the conclusion is assumed.
    """
    p, q, Iact, E, c = (unknown(n) for n in ("p", "q", "I", "E", "c"))
    with given(p > 0, 2 * q * Iact**2 == 1, -q + c == E):
        substitution = show(-q - E == -c)
        quotient = show((-q - E) / p**2 == -c / p**2)
        return substitution and quotient
