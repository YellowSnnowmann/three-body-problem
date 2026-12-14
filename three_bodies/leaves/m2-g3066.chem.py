"""Micro-obligation g3066 for P2-15 and P2-16 (see m2-g3066.md).

Consumers: **P2-15** and **P2-16**, both under the child
`b4-p-parabolic-b2-computable-separation-equivalence` (certify equality at the escape threshold).
Ledger entry: **undefined**.

Exact hypotheses: `e >= 0`, `abs(y - a) <= e`, `y > 2 * e`.
Exact conclusion: `a > e`.
The single step: `a >= y - e > 2 * e - e = e`.

The claim is the arithmetic core of the positive approximation at the threshold: if the true
value `y` is strictly above twice the error `e`, then every approximation `a` within `e` of `y` is
strictly above `e`. The lower side of the absolute-value band gives `a >= y - e`; with
`y > 2 * e` and `e >= 0` that is `a >= y - e > 2 * e - e = e`.

Joins made by reading (no program checks them): **none**. There is no flow, no join, no cited
source, no integral (A06), no trigonometry (A15) and no wave-integral composition. No float run is
used; every symbol is an exact real unknown. The explicit antecedents are exactly the three of the
micro-implication, and the desired conclusion `a > e` is not among the givens.
"""

from chemlean import *


@theorem
def g3066_the_lower_side_of_the_band_is_y_minus_e():
    """e >= 0, abs(y - a) <= e and y > 2 * e give a >= y - e.

    This is the first link of the single step. |y - a| <= e bounds y - a above by e, so
    a >= y - e. The upper side of the band, a <= y + e, is not needed here.
    """
    y, a, e = (unknown(name) for name in ("y", "a", "e"))
    with given(e >= 0, abs(y - a) <= e, y > 2 * e):
        return show(a >= y - e)


@theorem
def g3066_the_error_margin_is_above_e():
    """e >= 0 and y > 2 * e give y - e > e.

    This is the middle link of the single step: subtract the same e > -e from y in y > 2 * e,
    i.e. y - e > 2 * e - e = e. e >= 0 is carried so the antecedents are exactly those of the
    micro-implication; this arithmetic link itself needs only y > 2 * e.
    """
    y, e = unknown("y"), unknown("e")
    with given(e >= 0, y > 2 * e):
        return show(y - e > e)


@theorem
def g3066_a_is_strictly_above_the_error():
    """e >= 0, abs(y - a) <= e and y > 2 * e give a > e.

    The single step, in one line: a >= y - e > 2 * e - e = e. The first inequality is the lower
    side of the band (the first theorem); the strict second one is the error margin (the second
    theorem). Composing them gives a > e, the exact conclusion. The theorem proves the
    implication directly from its own three hypotheses, so no other theorem is taken as a
    premise.
    """
    y, a, e = (unknown(name) for name in ("y", "a", "e"))
    with given(e >= 0, abs(y - a) <= e, y > 2 * e):
        return show(a > e)
