"""Leaf m2-g2954: -y <= 2 e from e >= 0, a - y <= e and -a <= e.

Micro-obligation g2954, consumer P2-14 under the child
`b4-p-parabolic-b2-computable-separation-equivalence`.
Ledger entry: undefined.

The obligation is the real implication

    e >= 0,  a - y <= e,  -a <= e   implies   -y <= 2 e.

The single step is the chain

    -y <= e - a <= 2 e.

Its two links are exact algebra:

    a - y <= e   rearranges to   -y <= e - a;
    -a <= e      rearranges to   e - a <= 2 e   (add e to both sides).

The two outer comparisons compose by transitivity to give -y <= 2 e.

Joins made by reading (no program checks them): none.  Every step below is
exact rational algebra on the three unknowns a, y and e.  No source is used,
no float is used, and nothing is composed with another leaf.
"""

from chemlean import *

# Exactly the antecedents of the micro-implication: a, y and e are real; the
# comparisons e >= 0, a - y <= e and -a <= e are carried as givens below.
# Nothing further is assumed.
a = unknown("a")
y = unknown("y")
e = unknown("e")


@theorem
def neg_y_is_at_most_e_minus_a():
    """From a - y <= e: -y <= e - a, by rearranging the comparison.

    Adding y - a to both sides of a - y <= e gives -y <= e - a.  This is the
    first link of the chain, and it is exact algebra.
    """
    with given(a - y <= e):
        return show(-y <= e - a)


@theorem
def e_minus_a_is_at_most_twice_e():
    """From -a <= e: e - a <= 2 e, by adding e to both sides.

    Adding e to both sides of -a <= e gives e - a <= 2 e.  This is the second
    link of the chain, and it is exact algebra.
    """
    with given(-a <= e):
        return show(e - a <= 2 * e)


@theorem
def g2954_neg_y_is_at_most_twice_e():
    """The micro-implication: e >= 0, a - y <= e and -a <= e give -y <= 2 e.

    The first two of the chain's three terms come from the two hypotheses:
    a - y <= e gives -y <= e - a, and -a <= e gives e - a <= 2 e.  Their
    composition gives -y <= 2 e.  The hypothesis e >= 0 is carried because it
    is an antecedent; no link needs it (it bounds e from below, while the chain
    takes e upward), just as a carried hypothesis is not a used one.
    """
    with given(e >= 0, a - y <= e, -a <= e):
        return show(-y <= 2 * e)
