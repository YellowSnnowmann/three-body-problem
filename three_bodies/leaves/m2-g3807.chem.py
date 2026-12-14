"""Leaf m2-g3807: clearing the denominators keeps the integer gap.

Canonical micro-obligation g3807, serving two consumers:
  * `{"child": "O", "id": "O1-05"}` -- row O1-05 of m1-extract-o.md line 98;
  * `{"child": "O1", "id": "O1-12"}` -- row O1-12 of m1-extract-o1.md line 124.
Ledger entry g3807: undefined; nothing here is drawn from a g3807 ledger row.  The two
consumer rows above are quoted only as context and are reproduced exactly in m2-g3807.md.

Exact hypotheses: b > 0; q > 0; (a*q - b*p)^2 >= 1.
Exact conclusion:   ((a/b - p/q)*b*q)^2 >= 1.
Single step: substitute the identity (a/b - p/q)*b*q = a*q - b*p.

The three antecedents in the main `given` are exactly those of the micro-implication:
`b > 0`, `q > 0`, and `(a*q - b*p)**2 >= 1`.  The unknowns `a` and `p` carry no sign
assumption, because the obligation gives none.  The desired conclusion is not among the
givens; it is the claim `show` is asked to prove.

The arithmetic is exact and symbolic, not a float run.  `b > 0` and `q > 0` are exactly what
makes the division by `b` and by `q` defined and the cleared denominator `b*q` nonzero; no
further nonzero assumption is slipped in.  There is no case split to lose: the identity and
the squared identity are equalities in four real unknowns, so every real tuple is covered.

Joins made by reading (no program checks them): none.  Every step is checked inside this
file.  No source is used or quoted, no float is used, no other leaf is composed in, and in
particular there is no A06 integral, no A15 trigonometry, no wave-composition dependency, and
no hand join.
"""

from chemlean import *

# The four real unknowns of the obligation.  `a` and `p` are sign-free, as the hypotheses say;
# only `b` and `q` are assumed positive, and only in the `given` blocks below.
a = unknown("a")
b = unknown("b")
p = unknown("p")
q = unknown("q")


@theorem
def clearing_the_denominators_gives_the_cross_difference():
    """Given b > 0 and q > 0, then (a/b - p/q)*b*q = a*q - b*p.

    This is the identity named as the single step.  `b > 0` and `q > 0` are exactly the
    antecedents the identity needs: they make the two quotients defined and the multiplier
    `b*q` nonzero.  It holds for every real `a` and every real `p`, with no sign assumption on
    either, and for every positive `b` and `q`.  No case is split off and none is dropped.
    """
    with given(b > 0, q > 0):
        return show((a / b - p / q) * (b * q) == a * q - b * p)


@theorem
def the_squared_sides_are_the_same_and_are_the_gap():
    """Given b > 0 and q > 0, then ((a/b - p/q)*b*q)^2 = (a*q - b*p)^2.

    Squaring the identity turns the left side of the obligation into the exact square that
    the hypothesis bounds.  This isolates the squaring from the substitution: the quantity
    whose square is taken is `a*q - b*p`, the cross difference of the two fractions.  It holds
    for every real `a`, `p` and every positive `b`, `q`; no case is omitted.
    """
    with given(b > 0, q > 0):
        return show(((a / b - p / q) * (b * q)) ** 2 == (a * q - b * p) ** 2)


@theorem
def g3807():
    """b > 0, q > 0, (a*q - b*p)^2 >= 1 give ((a/b - p/q)*b*q)^2 >= 1.

    The literal micro-implication.  Its three `given` antecedents are exactly the hypotheses
    stated for g3807, and no others.  The `using` claim is the cleared identity of the single
    step, re-checked by the prover here rather than assumed: replacing the left side by
    `a*q - b*p` inside the square turns the conclusion into the hypothesis.  The conclusion is
    not among the givens.  Every real tuple meeting the three antecedents is covered; there is
    no case split and no dropped case.
    """
    with given(b > 0, q > 0, (a * q - b * p) ** 2 >= 1):
        return show(
            ((a / b - p / q) * (b * q)) ** 2 >= 1,
            using=[(a / b - p / q) * (b * q) == a * q - b * p],
        )
