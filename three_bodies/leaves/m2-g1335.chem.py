"""Leaf m2-g1335: micro-obligation g1335 for consumers O (row O1-04) and O1 (row O1-07).

Canonical micro-obligation g1335.  It serves child O ("Exact rational start") through ledger row
O1-04 of three_bodies/leaves/m1-extract-o.md, and child O1 ("Rational start and the pointwise
peak bounds") through ledger row O1-07 of three_bodies/leaves/m1-extract-o1.md.  Both rows state
the same finite implication.

Exact hypotheses: s > 0; c >= 0; k >= 1; s*(k-1) >= 2*(c+1).
Exact conclusion: (s/2)*(k^2-k) - c*k >= k.
Single step: factor (k/2)*(s*(k-1)-2*(c+1)) >= 0.

The algebra, in one step.  Subtract k from the left side of the conclusion:

    (s/2)*(k^2-k) - c*k - k
      = (k/2)*s*(k-1) - c*k - k
      = (k/2)*(s*(k-1) - 2*c - 2)
      = (k/2)*(s*(k-1) - 2*(c+1)).

The factor k/2 is not below zero because k >= 1 > 0, and the factor s*(k-1) - 2*(c+1) is not below
zero by the fourth hypothesis.  A product of two things not below zero is not below zero, so the
left side of the conclusion minus k is not below zero, which is exactly the conclusion.

This is the same arithmetic already checked under the name `return_times_exceed_any_bound` in
three_bodies/leaves/b4-o-oscillatory-a1-rational-start.chem.py (and again in
b4-o-oscillatory-cycle-rational-entry.chem.py).  This leaf isolates that one obligation with
exactly its own four antecedents and nothing else.

What this program checks, exactly, under the stated assumptions:
  * `g1335`: the four hypotheses imply the conclusion.
  * `g1335_by_the_named_factor`: the same implication through the factored form the single step
    names, `(k/2)*(s*(k-1)-2*(c+1)) >= 0`, before rewriting it back to the conclusion.

The arithmetic is chemlean's exact rule for real formulas, not a float.  Every quantity is a real
unknown; the claim is order algebra between reals, so no unit enters.  What this program does NOT
claim:
  * It does not prove that s, c, k are return-time rates, trip counts, or any dynamical quantity,
    nor any arithmetic fact of the parents O and O1 beyond this one implication.
  * No `sorry`, no hand join, no cited source, no definite integral (A06), no trigonometry (A15),
    no wave-integral composition, and no float.

Joins by reading: none beyond the statement of the micro-obligation.  The antecedents are exactly
s > 0, c >= 0, k >= 1, and s*(k-1) >= 2*(c+1), and nothing else.
"""

from chemlean import *


@theorem
def g1335():
    """s > 0, c >= 0, k >= 1, s*(k-1) >= 2*(c+1)  ==>  (s/2)*(k^2-k) - c*k >= k.

    The conclusion minus k rewrites to the product (k/2)*(s*(k-1)-2*(c+1)).  The first factor
    k/2 is not below zero because k >= 1, and the second is not below zero by the fourth
    hypothesis, so the product is not below zero.  This is the exact conclusion of rows O1-04
    (m1-extract-o.md) and O1-07 (m1-extract-o1.md).
    """
    s = unknown("s")
    c = unknown("c")
    k = unknown("k")
    with given(s > 0, c >= 0, k >= 1, s * (k - 1) >= 2 * (c + 1)):
        return show((s / 2) * (k**2 - k) - c * k >= k)


@theorem
def g1335_by_the_named_factor():
    """The same implication through the factored form of the single step.

    First show the factor (k/2)*(s*(k-1)-2*(c+1)) >= 0, which is the single step named for this
    micro-obligation, then show the conclusion, which is that factor rewritten as the left side
    minus k.  The conclusion is the same as in `g1335`; the extra shown form exposes the factor.
    """
    s = unknown("s")
    c = unknown("c")
    k = unknown("k")
    with given(s > 0, c >= 0, k >= 1, s * (k - 1) >= 2 * (c + 1)):
        return show((k / 2) * (s * (k - 1) - 2 * (c + 1)) >= 0) and show(
            (s / 2) * (k**2 - k) - c * k >= k
        )
