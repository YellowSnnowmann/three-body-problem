"""Micro-obligation g2572 for consumer R7-E19 (child r7-soft-exclusion-impossible).

Exact hypotheses: a = 1/2; S_{1/2} = {(x, y) : x = 1/2}.
Exact conclusion: (1/2, 0) is in S_{1/2}, and (1/2, 0) has rational coordinates.
Single step: substitute x = 1/2, y = 0.

Joins made by reading, which no program here checks: none.  The set S_{1/2} is used only
through its set-builder definition, and membership in it is the defining equation x = 1/2
on the x-coordinate; unfolding that definition is the substitution the obligation names,
not a join.  "Rational coordinates" is encoded as an explicit integer-ratio witness:
x = 1/2 because 2 * x = 1 with 2 != 0, and y = 0 because 1 * y = 0 with 1 != 0.  Nothing
outside the two coordinates is used.

The claims are stated twice: once with the exact constants (resting on nothing but their own
numbers) and once with unknowns and the stated values in `given` (the literal implication
form).  The two forms are the same claim, not a weaker and a stronger one.

No sorry.  No hand join.  No cited source.  No float: every number is exact.  No case is
dropped or split off: a fixed half and a fixed point are substituted, so the two claims hold
for exactly the point the obligation names.
"""

from chemlean import *


def belongs_to_S(a, x, y):
    """The set S_a = {(x, y) : x = a}, applied to the pair (x, y).

    This is the set-builder definition written out: a pair is in S_a exactly when its
    x-coordinate equals a.  The y-coordinate is free.
    """
    return x == a


# --- The exact constants: these theorems rest on nothing but their own numbers -------------


@theorem
def the_point_lies_in_the_half_level_set():
    """(1/2, 0) is in S_{1/2}: substitute x = 1/2 into the defining equation x = a."""
    a = exact("1/2")
    x = exact("1/2")
    y = exact("0")
    return show(belongs_to_S(a, x, y))


@theorem
def the_point_has_rational_coordinates():
    """(1/2, 0) has rational coordinates: x = 1/2 and y = 0/1, as integer ratios."""
    x = exact("1/2")
    y = exact("0")
    return show(2 * x == 1) and show(2 != 0) and show(1 * y == 0) and show(1 != 0)


# --- The same claims as literal implications with the values in `given` ---------------------


@theorem
def the_point_lies_in_the_half_level_set_under_the_stated_values():
    """Given a = 1/2 and the point (x, y) = (1/2, 0), the defining equation x = a holds."""
    x = unknown("x")
    y = unknown("y")
    a = unknown("a")
    with given(a == exact("1/2"), x == exact("1/2"), y == 0):
        return show(belongs_to_S(a, x, y))


@theorem
def the_point_has_rational_coordinates_under_the_stated_values():
    """Given x = 1/2, y = 0: 2 * x = 1, 2 != 0, 1 * y = 0, 1 != 0."""
    x = unknown("x")
    y = unknown("y")
    with given(x == exact("1/2"), y == 0):
        return show(2 * x == 1) and show(2 != 0) and show(1 * y == 0) and show(1 != 0)


@theorem
def g2572_holds_in_every_case():
    """The two parts of g2572 together, under exactly the stated values."""
    x = unknown("x")
    y = unknown("y")
    a = unknown("a")
    with given(a == exact("1/2"), x == exact("1/2"), y == 0):
        return (
            show(belongs_to_S(a, x, y))
            and show(2 * x == 1)
            and show(2 != 0)
            and show(1 * y == 0)
            and show(1 != 0)
        )
