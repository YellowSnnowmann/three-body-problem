"""Leaf m2-g2953: the escape-threshold bound y <= 2 e.

Canonical micro-obligation g2953, serving consumer
`P2 — Certify equality at the escape threshold`
(child `b4-p-parabolic-b2-computable-separation-equivalence`), obligation `P2-13`.
The ledger row for this obligation is undefined; the claim is taken from the
canonical micro-obligation itself, and nothing else is read into it.

Exact hypotheses (all of them, and nothing else):

    e >= 0,
    y - a <= e,
    a <= e.

Exact conclusion:

    y <= 2 * e.

Single step (as recorded): y <= a + e <= 2 * e.

WHAT THIS FILE PROVES
  * `the_shifted_bound`: from y - a <= e, the bound y <= a + e. This is the first
    half of the step: add a to both sides of the given inequality.
  * `twice_e_dominates_a_plus_e`: from a <= e, the bound a + e <= 2 * e. This is the
    second half: e <= e added to a <= e.
  * `the_single_step`: both halves at once, under exactly the three antecedents.
  * `g2953`: the micro-implication itself, y <= 2 * e under exactly the three
    antecedents, with no desired conclusion hidden among them.

`e >= 0` is carried even though neither half of the step needs it, because it is an
antecedent of the micro-obligation; nothing is weakened or dropped by carrying it.
Every quantity is a real unknown, so the theorems cover every real case; there is no
case split that could leave anything out. All numbers are exact (one rational example
is named only to let the engine enter the `given`).

No `sorry`, no hand join, no cited source, no A06, no A15, no composition with another
leaf, no float, and no hidden desired conclusion. Each theorem above is checked by the
program; the only reading is that the three antecedents are exactly this obligation's
antecedents.
"""

from chemlean import *


@theorem
def the_shifted_bound():
    """e >= 0, y - a <= e, a <= e give y <= a + e.

    Add a to both sides of y - a <= e. This is the first half of the single step. The
    other two antecedents are carried so that the hypotheses are exactly those of the
    micro-obligation; no case is dropped and nothing is added.
    """
    y, a, e = unknown("y"), unknown("a"), unknown("e")
    with given(
        e >= 0,
        y - a <= e,
        a <= e,
        example=[e == 1, a == 0, y == 0],
    ):
        return show(y <= a + e)


@theorem
def twice_e_dominates_a_plus_e():
    """e >= 0, y - a <= e, a <= e give a + e <= 2 * e.

    Add a <= e to the trivial e <= e. This is the second half of the single step. The
    other antecedents are carried so that the hypotheses are exactly those of the
    micro-obligation.
    """
    y, a, e = unknown("y"), unknown("a"), unknown("e")
    with given(
        e >= 0,
        y - a <= e,
        a <= e,
        example=[e == 1, a == 0, y == 0],
    ):
        return show(a + e <= 2 * e)


@theorem
def the_single_step():
    """e >= 0, y - a <= e, a <= e give both halves y <= a + e and a + e <= 2 * e.

    Together these are the recorded step y <= a + e <= 2 * e. Each half is checked by
    the program under exactly the three antecedents.
    """
    y, a, e = unknown("y"), unknown("a"), unknown("e")
    with given(
        e >= 0,
        y - a <= e,
        a <= e,
        example=[e == 1, a == 0, y == 0],
    ):
        return show(y <= a + e) and show(a + e <= 2 * e)


@theorem
def g2953():
    """The micro-implication g2953 in full: e >= 0, y - a <= e, a <= e imply y <= 2 * e.

    The antecedents are exactly those of the obligation. No desired conclusion is among
    the givens: y <= 2 * e is not assumed, and it follows from the two halves of the
    single step. The example e = 1, a = 0, y = 0 meets all three hypotheses
    (0 - 0 <= 1, 0 <= 1, 1 >= 0) and is named only so the engine can enter the `given`.
    """
    y, a, e = unknown("y"), unknown("a"), unknown("e")
    with given(
        e >= 0,
        y - a <= e,
        a <= e,
        example=[e == 1, a == 0, y == 0],
    ):
        return show(y <= 2 * e)


# Prints:
#
#     g2953 holds on an exact instance: e = 1  a = 0  y = 0  y <= 2 e
#
@main
def print_an_exact_instance():
    y, a, e = exact("0"), exact("0"), exact("1")
    print("g2953 holds on an exact instance: e =", e, " a =", a, " y =", y, " y <= 2 e")
