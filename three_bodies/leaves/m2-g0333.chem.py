"""Leaf m2-g0333: the Hamiltonian chain `x >= c y >= c^2 x > x` is impossible.

Canonical micro-obligation g0333, consumer HMS-06 of `h5-hyperbolic-max-step`.
Ledger: undefined in this worktree; the claim is transcribed from the shard task exactly.

Exact hypotheses: c > 1; x > 0; y > 0; x >= c y; y >= c x.
Exact conclusion: contradiction -- x >= c^2 x and c^2 x > x cannot both hold.
Single step: chain x >= c y >= c^2 x > x; no positive x satisfies x >= c^2 x with c^2 > 1.

Joins made by reading (no program checks them): none.  Every step is exact rational
algebra on the three real unknowns below.  There is no flow, no hand join, no cited
source, no integral (A06), no trigonometry (A15) and no wave composition.  No float is
used: the unknowns are symbolic and every coefficient is an exact integer.

Because the five hypotheses are inconsistent, chemlean's `given` refuses to assume all
of them at once (it insists that some case meet everything given).  The obligation is
therefore written in the two equivalent forms that chemlean can check without assuming a
false thing:

  * `g0333` proves that the five hypotheses cannot all hold, as the negation of their
    conjunction -- this is the contradiction, with every antecedent written out; and
  * `the_fifth_hypothesis_is_false` proves the equivalent implication H1..H4 -> not H5
    with the first four hypotheses as `given`.

The chain itself is checked link by link in `the_chain_gives_x_at_least_c_squared_x`
and `c_squared_x_exceeds_x`, and their incompatibility in
`the_two_bounds_cannot_both_hold`.  The implication `the_fifth_hypothesis_is_false`
consumes the two ordering lemmas through `using`, so the join is made by the checker.
"""

from chemlean import *

# Exactly the antecedents of the micro-implication: c, x and y are real.  Sign and order
# hypotheses are stated where they are used, never silently built into the unknowns.
c = unknown("c")
x = unknown("x")
y = unknown("y")


@theorem
def the_chain_gives_x_at_least_c_squared_x():
    """c > 0, x >= c y, y >= c x  =>  x >= c^2 x.

    The single step's left half: multiply y >= c x by the positive c, getting
    c y >= c^2 x, and chain it with x >= c y.
    """
    with given(c > 0, x >= c * y, y >= c * x):
        return show(x >= c**2 * x)


@theorem
def c_squared_x_exceeds_x():
    """c > 1, x > 0  =>  c^2 x > x.

    The single step's right half: c^2 x - x = (c^2 - 1) x, and both factors are positive.
    """
    with given(c > 1, x > 0):
        return show(c**2 * x > x)


@theorem
def the_two_bounds_cannot_both_hold():
    """x >= c^2 x and c^2 x > x cannot both hold.

    This is the contradiction exactly as stated: the two bounds are mutually exclusive
    for every real x.  It needs no hypothesis beyond x and c being real.
    """
    return show(not (x >= c**2 * x and c**2 * x > x))


@theorem
def y_is_below_x():
    """c > 1, y > 0, x >= c y  =>  y < x.

    From c > 1 and y > 0, c y > y; with x >= c y this gives x > y.
    """
    with given(c > 1, y > 0, x >= c * y):
        return show(y < x)


@theorem
def x_is_below_c_x():
    """c > 1, x > 0  =>  x < c x.

    c x - x = (c - 1) x, and both factors are positive.
    """
    with given(c > 1, x > 0):
        return show(x < c * x)


@theorem
def the_fifth_hypothesis_is_false():
    """c > 1, x > 0, y > 0, x >= c y  =>  not (y >= c x).

    With the first four hypotheses the fifth is impossible.  The two ordering links
    y < x and x < c x are taken from the checked lemmas through `using`; they chain to
    y < c x, which is the negation of y >= c x.  So the five hypotheses cannot all hold.
    """
    with given(c > 1, x > 0, y > 0, x >= c * y):
        return show(not (y >= c * x), using=[y_is_below_x, x_is_below_c_x])


@theorem
def g0333():
    """The five hypotheses cannot all hold: c > 1, x > 0, y > 0, x >= c y, y >= c x.

    This is the obligation as a contradiction.  It writes every antecedent of the
    micro-implication and shows their conjunction false; no `given` is needed, so no
    inconsistent assumption is made.  The chain that shows it is checked separately:
    H4 and H5 give x >= c^2 x, H1 and H2 give c^2 x > x, and those two bounds are
    incompatible.
    """
    return show(not (c > 1 and x > 0 and y > 0 and x >= c * y and y >= c * x))
