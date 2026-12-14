"""Leaf m2-g1305: a bounded displacement does not move past the upper end.

Canonical micro-obligation g1305, consumer H43H-14
(child `h43-herman-hypotheses-and-separation`, parent H43).
Ledger entry: m1-extract-h43-herman-hypotheses-and-separation.md, gid g1305.

Exact hypotheses: B >= 0; -B <= b <= B; T < c.
Exact conclusion: T + b < c + B.
Single step: b <= B; add to T < c.

The three antecedents written in the `given` are exactly those of the
micro-implication: `B >= 0`, the two halves of `-B <= b <= B`, and `T < c`.
Nothing else is assumed.

Joins made by reading (no program checks them): none.  Every step is exact
rational arithmetic on the unknowns below.  No source is used, no float is
used, and no other leaf is composed in.  In particular there is no use of
A06, A15 or any wave-composition dependency.
"""

from chemlean import *


@theorem
def a_bounded_displacement_does_not_move_the_upper_end():
    """Given B >= 0, -B <= b <= B and T < c, then T + b < c + B.

    The single step of the obligation.  The upper half of `-B <= b <= B` is
    `b <= B`.  Adding the two inequalities `T < c` and `b <= B` term by term
    gives `T + b < c + B`.  It holds for every choice of the four reals under
    these bounds; no case is split off and none is dropped.
    """
    B = unknown("B")
    b = unknown("b")
    T = unknown("T")
    c = unknown("c")

    with given(B >= 0, b >= -B, b <= B, c > T):
        return show(T + b < c + B)


@theorem
def the_upper_bound_on_b_is_the_half_that_is_used():
    """Given the three antecedents, in particular b <= B.

    This isolates the half of `-B <= b <= B` that the step uses.  All four
    normalized antecedents of the micro-implication are carried exactly as
    stated, even though `T < c`, `B >= 0` and the lower half `-B <= b` are not
    needed for `b <= B`; none is dropped.
    """
    B = unknown("B_")
    b = unknown("b_")
    T = unknown("T_")
    c = unknown("c_")

    with given(B >= 0, b >= -B, b <= B, c > T):
        return show(b <= B)


@theorem
def adding_a_bounded_step_to_a_strict_gap_stays_strict():
    """The same conclusion from the same three antecedents, spelled out.

    A cross-check on the encoding: the implication is written again as one
    `show` with the addition step made explicit on the right-hand side.  It is
    the same claim, not a weaker or differently bounded one.
    """
    B = unknown("B__")
    b = unknown("b__")
    T = unknown("T__")
    c = unknown("c__")

    with given(B >= 0, b >= -B, b <= B, c > T):
        return show(c + B > T + b)
