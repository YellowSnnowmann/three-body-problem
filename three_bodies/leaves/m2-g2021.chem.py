"""Micro-obligation g2021, ledger row R7-E14, for consumer r7-soft-exclusion-impossible.

Canonical micro-obligation g2021, serving the child r7-soft-exclusion-impossible (a child of
parent R in LEAF_B.md).  Exact hypotheses: a in R; S_a = {(x, y): x = a}; the slice at x = a
is S_a intersected with ({a} x R).  Exact conclusion: S_a intersected with ({a} x R) =
{a} x R; elementwise, a point p is in the slice iff p = (a, y) for some y in R.  Single step:
set-builder: both sides equal {(a, y): y in R}.

This is row R7-E14 of the eligible ledger in
m1-extract-r7-soft-exclusion-impossible.md.  It is the exact slice set identity used by the
Fubini correction (D7 of that ledger): a null set need not have a null slice, but the toy
vertical line {x = a} has slice {a} x R, the whole line, and that identity is exact set
algebra.  This file proves only the set identity.  It does not prove planar nullness, Fubini,
any measure statement, or any dynamical fact; those are the dropped D7 and stay dropped.

How the claim is carried.  chemlean has no set type, so a set is carried by its indicator
function at a point: for a point p = (x, y), iS(p) = 1 if p is in the set and 0 otherwise.
The point p is arbitrary, so a theorem about the indicators is a theorem about every point,
and set extensionality then gives the set identity.

  * S_a = {(x, y): x = a} is defined by the condition x = a on the first coordinate.  Write
    m for the indicator of that condition: m = 1 exactly when x = a, m = 0 otherwise.
  * {a} x R = {(a, y): y in R} is defined by the very same condition x = a, so its indicator
    is also m.  This is the single step: both sides are the same set-builder {(a, y)}.
  * The slice S_a intersected with ({a} x R) has indicator iS * iH (a Boolean product is the
    intersection of indicators), and with iS = iH = m this is m * m.

Then m * m = m for a Boolean m, so the slice indicator equals the indicator of {a} x R: the
set identity by extensionality.  Elementwise, p is in the slice iff m = 1 iff x = a iff
p = (a, y) for some y in R (take y the second coordinate of p).

The Boolean law m * (1 - m) = 0 is what it means for m to be a membership indicator.  It is
the same for every set and is the only way membership at a point can be stated here; it is
not an extra hypothesis about these two sets and not the desired conclusion.  The only given
in each theorem below is this indicator law.  No inequality and no extra antecedent is added;
a in R is the ambient sort of the unknown, every quantity being a real.

What this program checks, exactly:
  * `the_indicator_product_is_idempotent`: under the indicator law, m * m = m.  This is the
    Boolean content of "a set intersected with itself is itself".
  * `the_slice_is_inside_the_vertical_line`: i_slice <= i_vertical.  The first direction of
    the elementwise equivalence: p in the slice forces p = (a, y).
  * `the_vertical_line_is_inside_the_slice`: i_vertical <= i_slice.  The second direction:
    p = (a, y) forces p into the slice.
  * `g2021`: the two indicators are equal, i.e. S_a intersected with ({a} x R) = {a} x R.
  * `a_point_on_the_line_and_a_point_off_it`: both truth values of the indicator, m = 1 on
    the line and m = 0 off it, with slice indicator 1 and 0 respectively (non-vacuity).
  * `the_identity_holds_on_every_finite_grid`: a finite set model over a grid of points and
    every a on its axes, checking the set identity, both inclusions, and the elementwise
    "p in slice iff p = (a, y)" at every point.  A check, not the proof.

Joins made by reading: none.  The single step is the set-builder reading assigned to R7-E14,
carried pointwise by the indicators.  No Fubini, no measure, no nullness, no codimension, no
A06 definite integral, no A15 trigonometry, no wave-integral composition, no cited source, and
no float is used.  No `sorry`.
"""

from chemlean import *


@theorem
def the_indicator_product_is_idempotent():
    """Under the indicator law m * (1 - m) = 0:  m * m = m.

    This is the Boolean content of the slice identity.  The slice indicator is the product
    of the two membership indicators, both equal to m because S_a and {a} x R are the same
    set-builder condition x = a.  A set intersected with itself is itself, so m * m = m.
    """
    m = unknown("m")
    with given(m * (1 - m) == 0):
        return show(m * m == m)


@theorem
def the_slice_is_inside_the_vertical_line():
    """First direction, pointwise:  i_slice <= i_vertical.

    If the point p is in the slice S_a intersected with ({a} x R) then its first coordinate
    is a, i.e. p = (a, y) for its second coordinate y.  In indicators, i_slice = m * m and
    i_vertical = m, so the inclusion is m * m <= m, which the indicator law turns into an
    equality.  No point is dropped: m ranges over both values.
    """
    m = unknown("m")
    with given(m * (1 - m) == 0):
        i_slice = m * m
        i_vertical = m
        return show(i_slice <= i_vertical)


@theorem
def the_vertical_line_is_inside_the_slice():
    """Second direction, pointwise:  i_vertical <= i_slice.

    If p = (a, y) for some y in R then its first coordinate is a, so p is in S_a and also in
    {a} x R, hence in the slice.  In indicators, i_vertical = m <= m * m = i_slice, again an
    equality by the indicator law.
    """
    m = unknown("m")
    with given(m * (1 - m) == 0):
        i_slice = m * m
        i_vertical = m
        return show(i_vertical <= i_slice)


@theorem
def g2021():
    """Under a in R, S_a = {(x, y): x = a}, slice = S_a intersected with ({a} x R):
    S_a intersected with ({a} x R) = {a} x R.

    Both sets are the set-builder {(a, y): y in R}: S_a is {(x, y): x = a}, the same
    condition on the first coordinate, and {a} x R is {(a, y): y in R}.  So their indicators
    coincide, iS = iH = m, and the slice indicator is iS * iH = m * m.  By the indicator law
    m * m = m = iH, which is the set identity by extensionality.  Elementwise, p is in the
    slice iff m = 1 iff x = a iff p = (a, y) for some y in R.  This is the exact conclusion
    of R7-E14.
    """
    m = unknown("m")
    with given(m * (1 - m) == 0):
        i_s_a = m  # indicator of S_a = {(x, y): x = a}
        i_vertical = m  # indicator of {a} x R = {(a, y): y in R}
        i_slice = i_s_a * i_vertical  # indicator of S_a intersected with ({a} x R)
        return show(i_slice == i_vertical)


@theorem
def a_point_on_the_line_and_a_point_off_it():
    """Non-vacuity, both truth values of the indicator.

    On the line, m = 1, so the slice indicator m * m is 1; off the line, m = 0, so it is 0.
    Both sides of the conclusion are {a} x R, whose indicator is m, so the equality holds at
    both a point of the line and a point off it.  This keeps the general proof non-vacuous.
    """
    on_line = unknown("on_line")
    off_line = unknown("off_line")
    with given(on_line == 1, off_line == 0):
        return (
            show(on_line * (1 - on_line) == 0)
            and show(off_line * (1 - off_line) == 0)
            and show(on_line * on_line == on_line)
            and show(off_line * off_line == off_line)
            and show(on_line * on_line == 1)
            and show(off_line * off_line == 0)
        )


def _points(xs, ys):
    """Every pair (x, y) from two finite tuples, as a frozenset."""
    return frozenset((x, y) for x in xs for y in ys)


@theorem
def the_identity_holds_on_every_finite_grid():
    """A check, not the proof: every point of a finite grid and every a on its axes.

    For each a, S_a = {(x, y) in grid: x = a} is exactly the vertical line {(a, y)}, so it
    equals the vertical line (the single set-builder step); the slice S_a intersected with
    the vertical line equals the vertical line (the conclusion); and at every point p the
    membership "p in the slice" agrees with "p = (a, y) for some y" (the elementwise form).
    The grid has points on and off each line, so both truth values are visited.  This cannot
    replace the pointwise theorem over all of R^2; it only confirms that no finite trace of
    the identity is missing.
    """
    xs = (-1, 0, 1, 2)
    ys = (-1, 0, 1)
    grid = _points(xs, ys)
    for a in xs:
        s_a = frozenset((x, y) for (x, y) in grid if x == a)
        vertical_line = frozenset((a, y) for y in ys)
        if s_a != vertical_line:
            return False  # S_a and {a} x R are the same set-builder {(a, y)}.
        slice_at_a = s_a & vertical_line
        if slice_at_a != vertical_line:
            return False  # The conclusion: the slice is the vertical line.
        for x, y in grid:
            in_slice = (x, y) in slice_at_a
            on_the_line = (x, y) in vertical_line
            if in_slice != on_the_line:
                return False  # Elementwise: p in slice iff p = (a, y) for some y.
            if in_slice != (x == a):
                return False  # Equivalently, iff the first coordinate is a.
    return True
