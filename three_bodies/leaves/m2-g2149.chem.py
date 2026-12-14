"""Leaf m2-g2149: the note-123 height of the grid entry `p/Q` is at most `(2B+1)Q`.

Canonical micro-obligation g2149, consumer R3G-04 (child `r3-grid-approximation`,
under parent **R**, `LEAF_B.md`).  Ledger entry: undefined.  The exact text is the
one supplied with the leaf, and it is row R3G-04 of
`three_bodies/leaves/m1-extract-r3-grid-approximation.md`.

Exact hypotheses:

    |p| <= Q B + 1/2;   Q >= 1;   B >= 0;   note-123 height of p/Q is max(|a|, b).

Exact conclusion:

    height(p/Q) <= (2B + 1) Q.

STATUS: the stated micro-implication is NOT proved here.  The fourth hypothesis names
the reduced form `a/b` of `p/Q`, not the displayed pair `p, Q`: `p/Q` is the rounded
grid fraction and need not be in lowest terms (for example `p = 2, Q = 4` has reduced
form `1/2`, height `2`, while `max(|p|, Q) = 4`).  The micro-obligation's single step

    height(p/Q) = max(|a|, b) <= max(|p|, Q) <= max((B + 1/2) Q, Q) <= (2B + 1) Q

therefore begins with the reduction R3G-03, `max(|a|, b) <= max(|p|, Q)`.  That is an
integer fact about `gcd(|p|, Q)`, and chemlean's proof language has no integer type, no
divisibility relation and no `gcd`, so it cannot be stated or checked here; it is the
open gap recorded in leaf `m2-g1626` (consumer R3G-03).  It is not used as a proved step
and no closure of g2149 is claimed.

What this file does prove, with chemlean's existing exact rules and no `sorry`, is the
arithmetic core that remains once the reduction is granted:

    max(|p|, Q) <= (2B + 1) Q   from   |p| <= Q B + 1/2,   Q >= 1,   B >= 0.

The displayable numerator and denominator `p, Q` stand in for a pair that the reduction
has already produced; the real bound is checked exactly, and the case split on which of
`|p|` and `Q` is larger is exhaustive.  This core is true for every `B >= 0`, including
`B < 1/2` and the zero entry `p = 0`; the child's false intermediate
`max(|p|, Q) <= (B + 1/2) Q` is not used anywhere.

JOINS MADE BY READING: the reduction R3G-03, `max(|a|, b) <= max(|p|, Q)` for the reduced
form `a/b` of `p/Q`.  It is an open dependency on leaf `m2-g1626`, stated in the `.md` and
not used as a step in any theorem below; no program checks it.  No source is used as a
proof step, no float is used, no definite integral (A06), no trigonometry (A15), and no
wave-integral composition.  No `sorry`.
"""

from chemlean import *

# The displayable grid numerator `p`, grid size `Q`, and half-width `B`.  The note-123
# height of `p/Q` is `max(|a|, b)` for the reduced form `a/b`; that reduction is the open
# step R3G-03 (leaf m2-g1626), so this file bounds `max(|p|, Q)` and does not equate it
# with the height.
p = unknown("p")
Q = unknown("Q")
B = unknown("B")


@theorem
def abs_p_side_max_is_at_most_two_b_plus_one_times_q():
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
def q_side_max_is_at_most_two_b_plus_one_times_q():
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
def the_displayed_max_is_at_most_two_b_plus_one_times_q():
    """|p| <= QB + 1/2, Q >= 1 and B >= 0 give max(|p|, Q) <= (2B+1)Q.

    `Q >= 1` makes `QB + 1/2 <= QB + Q/2 = (B + 1/2)Q`, so `|p| <= (B + 1/2)Q`.
    The maximum of `|p|` and `Q` is then at most the maximum of `(B + 1/2)Q` and
    `Q`.  Since `B >= 0` and `Q >= 1`, both `(B + 1/2)Q` and `Q` are at most
    `(2B + 1)Q`, so their maximum is too.  The two sides of the maximum are
    handled by the two lemmas above.  This is the arithmetic core after R3G-03;
    it is not the height bound of g2149.
    """
    with given(abs(p) <= Q * B + exact("1/2"), Q >= 1, B >= 0):
        claim = max(abs(p), Q) <= (2 * B + 1) * Q
        if abs(p) < Q:
            return show(claim, using=[q_side_max_is_at_most_two_b_plus_one_times_q])
        return show(claim, using=[abs_p_side_max_is_at_most_two_b_plus_one_times_q])
