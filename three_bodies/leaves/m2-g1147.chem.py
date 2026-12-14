"""Micro-obligation g1147: p^17 / p^3 / p^2 = p^12 for p > 0.

Consumer: child `h16-action-coordinate-identity`, row H16-15.
Ledger entry: m1-extract-h16-action-coordinate-identity.md, row H16-15.

The micro-implication has exactly one real unknown p and one antecedent:

    hypotheses:  p > 0
    conclusion:  p^17 / p^3 / p^2 = p^12
    step:        exponents: 17 - 3 - 2 = 12

Division is left-associative, so the left side is ((p^17 / p^3) / p^2).  The exponent law
p^a / p^b = p^(a-b) applies twice because p > 0 makes p^3 and p^2 nonzero: 17 - 3 = 14 and
14 - 2 = 12.  The whole-number subtraction 17 - 3 - 2 = 12 is checked separately.

Joins made by reading (no program checks them): none.  The claim is exponent arithmetic over
the reals with p > 0.  There is no flow, no join, no cited source, no integral (A06), no
trigonometry (A15) and no wave composition.  No float run is used.  The only explicit
antecedent is p > 0, exactly as in the micro-implication; no p <= 1 and no ordering of powers
is assumed, because the step is cancellation alone.  No `sorry`.
"""

from chemlean import *


@theorem
def the_exponents_subtract_to_twelve():
    """17 - 3 - 2 = 12, the single whole-number arithmetic step of the obligation.

    This holds with no hypothesis.  It is the exponent bookkeeping that the power identity
    below carries out on p.
    """
    return show(17 - 3 - 2 == 12)


@theorem
def g1147_h16_drift_per_revolution_exponent():
    """With p > 0: p^17 / p^3 / p^2 = p^12.

    The remainder order is n = 17, one outer revolution lasts O(p^-3) and the division by the
    action weight is p^2, so the drift per revolution is p^17 / p^3 / p^2.  Cancelling the
    powers of p > 0 leaves p^(17 - 3 - 2) = p^12.
    """
    p = unknown("p")
    with given(p > 0):
        return show(p**17 / p**3 / p**2 == p**12)
