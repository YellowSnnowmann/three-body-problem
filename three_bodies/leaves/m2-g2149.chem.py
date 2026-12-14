"""Leaf m2-g2149: the note-123 height of the grid entry `p/Q` is at most `(2B+1)Q`.

Canonical micro-obligation g2149, consumer R3G-04 (child `r3-grid-approximation`,
under parent **R**, `LEAF_B.md`).  Ledger entry: undefined.  The exact text is the
one supplied with the leaf, and it is row R3G-04 of
`three_bodies/leaves/m1-extract-r3-grid-approximation.md`.

Exact hypotheses:

    |p| <= Q B + 1/2;   Q >= 1;   B >= 0;   note-123 height of p/Q is max(|a|, b).

Exact conclusion:

    height(p/Q) <= (2B + 1) Q.

Single step:

    height <= max(|p|, Q) <= max((B + 1/2) Q, Q) <= (2B + 1) Q,

because `2B + 1 >= 1` and `2B + 1 >= B + 1/2` for `B >= 0`.

The note-123 height of a rational written `a/b` in lowest terms is `max(|a|, b)`.
The entry here is the displayed fraction `p/Q`, and the micro-obligation writes its
single step in terms of `p` and `Q`: its `a, b` are this displayed numerator and
denominator, so the height antecedent is `height(p/Q) = max(|p|, Q)`, written below
as `max(abs(p), Q)`.  Nothing else is assumed.  (The separate reduction step that
replaces a non-displayed `a/b` by the displayed `p/Q`, row R3G-03, is not used
here; this obligation already has the reduced pair displayed.)

Joins made by reading (no program checks them): none.  Every step is exact real order
arithmetic and chemlean's own case rule for `max`, on the unknowns below.  No source
is used, no float, no `sorry`, and no other leaf is composed in.  There is no A06,
A15 or wave-integral route.  The child's false intermediate
`max(|p|, Q) <= (B + 1/2) Q` is **not** used; the final bound holds for every
`B >= 0`, including `B < 1/2` and the zero entry `p = 0`.
"""

from chemlean import *

# The grid numerator `p`, grid size `Q`, and half-width `B`.  The note-123 height of
# the entry `p/Q` is `max(|p|, Q)` for the displayed reduced pair.
p = unknown("p")
Q = unknown("Q")
B = unknown("B")


@theorem
def height_bound_on_the_side_abs_p_at_least_q():
    """If `|p| >= Q`, then `max(|p|, Q) = |p| <= (2B+1)Q`.

    `Q >= 1` gives `|p| <= QB + 1/2 <= (B + 1/2)Q`, and `B >= 0` gives
    `(B + 1/2)Q <= (2B + 1)Q`.  On this side the maximum is `|p|`.
    """
    with given(
        abs(p) <= Q * B + exact("1/2"),
        Q >= 1,
        B >= 0,
        abs(p) >= Q,
    ):
        p_bound = show(abs(p) <= (B + exact("1/2")) * Q)
        scaled = show((B + exact("1/2")) * Q <= (2 * B + 1) * Q)
        return show(abs(p) <= (2 * B + 1) * Q, using=[p_bound, scaled])


@theorem
def height_bound_on_the_side_q_exceeds_abs_p():
    """If `Q > |p|`, then `max(|p|, Q) = Q <= (2B+1)Q`.

    `B >= 0` gives `1 <= 2B + 1`, and `Q > 0` follows from `Q >= 1`.  On this
    side the maximum is `Q`.
    """
    with given(
        abs(p) <= Q * B + exact("1/2"),
        Q >= 1,
        B >= 0,
        abs(p) < Q,
    ):
        return show(Q <= (2 * B + 1) * Q)


@theorem
def the_grid_entry_height_is_at_most_two_b_plus_one_times_q():
    """|p| <= QB + 1/2, Q >= 1 and B >= 0 give max(|p|, Q) <= (2B+1)Q.

    `Q >= 1` makes `QB + 1/2 <= QB + Q/2 = (B + 1/2)Q`, so `|p| <= (B + 1/2)Q`.
    The maximum of `|p|` and `Q` is then at most the maximum of `(B + 1/2)Q` and
    `Q`.  Since `B >= 0` and `Q >= 1`, both `(B + 1/2)Q` and `Q` are at most
    `(2B + 1)Q`, so their maximum is too.  The two sides of the maximum are
    handled by the two lemmas above.
    """
    with given(abs(p) <= Q * B + exact("1/2"), Q >= 1, B >= 0):
        claim = max(abs(p), Q) <= (2 * B + 1) * Q
        if abs(p) < Q:
            return show(claim, using=[height_bound_on_the_side_q_exceeds_abs_p])
        return show(claim, using=[height_bound_on_the_side_abs_p_at_least_q])
