"""g0705: energy at or below zero, and not zero, is below zero.

Canonical micro-obligation g0705, extracted by m1-extract-what-is-left-is-open.md
(row WLO-07) for the consumer `what_is_left_is_open` (under parent D, the sole direct
`sorry` in three_bodies/general_theorem.chem.py, at line 328).  Exact hypotheses:
E <= 0, E != 0.  Exact conclusion: E < 0.  Single step: order totality for exact
numbers -- from -E >= 0 and -E != 0, -E > 0, hence E < 0.

What this program checks, exactly, under the stated assumptions:
  * `neg_E_is_not_negative`: from E <= 0,  -E >= 0  (add E to both sides).
  * `neg_E_is_not_zero`:      from E != 0,  -E != 0  (a value and its negative are
    zero together: -E is E times -1).
  * `positively_signed_when_nonnegative_and_nonzero`: order totality for exact
    numbers: from X >= 0 and X != 0,  X > 0.
  * `g0705`: under E <= 0 and E != 0,  E < 0, by applying the totality theorem at
    X = -E; its hypotheses -E >= 0 and -E != 0 are the two conversion facts, each
    checked on its own above and re-derived inline by the search.

What this program does NOT claim:
  * It does not decide any fate, produce a finite calculation, or close
    `what_is_left_is_open` or D.  It is the one elementary sign step WLO-07.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15),
    no wave-integral composition, and no float.

Joins by reading: none beyond the statement of the micro-obligation.
"""

from chemlean import *

E = unknown("E")
X = unknown("X")


@theorem
def neg_E_is_not_negative():
    """E <= 0  ==>  -E >= 0.  Adding E to both sides of the given."""
    with given(E <= 0):
        return show(-E >= 0)


@theorem
def neg_E_is_not_zero():
    """E != 0  ==>  -E != 0.  A value and its negative are zero together."""
    with given(E != 0):
        return show(-E != 0)


@theorem
def positively_signed_when_nonnegative_and_nonzero():
    """X >= 0 and X != 0  ==>  X > 0.

    Order totality for exact numbers.  X >= 0 leaves X above zero or equal to it;
    X != 0 rules out the second, so X > 0.  No step is assumed.
    """
    with given(X >= 0, X != 0):
        return show(X > 0)


@theorem
def g0705():
    """E <= 0, E != 0  ==>  E < 0.

    The totality theorem at X = -E needs -E >= 0 and -E != 0, which are the two
    conversion facts above, each proved on its own.  The search re-derives them inline
    from the same givens and then applies the theorem, yielding -E > 0, that is E < 0.
    This is the exact conclusion of g0705.
    """
    with given(E <= 0, E != 0):
        totality = positively_signed_when_nonnegative_and_nonzero.where([(X, -E)])
        return show(E < 0, using=[totality])
