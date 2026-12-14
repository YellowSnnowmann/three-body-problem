"""Leaf m2-g3943: `|q1 u2 - q1' u2'| <= delta (2B + delta)`, R3G-12 of r3-grid-approximation.

Canonical micro-obligation g3943, consumer R3G-12 of child `r3-grid-approximation`
(child under parent R, LEAF_B.md).  Ledger entry: undefined; the exact statement is the one
supplied with this leaf, and it is row R3G-12 of
`m1-extract-r3-grid-approximation.md`.

Exact hypotheses (all of them, and nothing else):

    |q1|, |u2| <= B;
    |q1 - q1'| <= delta;
    |u2 - u2'| <= delta;
    delta >= 0.

Exact conclusion:

    |q1 u2 - q1' u2'| <= delta (2B + delta).

Single step (as in the ledger): the identity
`a b - a' b' = a (b - b') + b' (a - a')`, the shifted bound `|b'| <= B + delta`, and the
triangle inequality.

WHAT THIS FILE PROVES
  * `the_abs_triangle`: `|x + y| <= |x| + |y|` for every two reals `x`, `y`.  This is the
    triangle inequality for real numbers, and it is shown by chemlean's own search; no rule of
    proof is added.
  * `u2p_bound`: from `|u2| <= B` and `|u2 - u2'| <= delta`, the shifted bound
    `|u2'| <= B + delta`.  It is `the_abs_triangle` on `u2' = u2 + (u2' - u2)`.
  * `the_error_splits`: the identity together with the triangle inequality gives
    `|q1 u2 - q1' u2'| <= |q1 (u2 - u2')| + |u2' (q1 - q1')|`.
  * `the_first_product_is_small`: from `|q1| <= B` and `|u2 - u2'| <= delta` (and `delta >= 0`),
    `|q1 (u2 - u2')| <= B delta`.
  * `the_second_product_is_small`: from `|u2| <= B`, `|u2 - u2'| <= delta`, `|q1 - q1'| <= delta`
    and `delta >= 0`, `|u2' (q1 - q1')| <= (B + delta) delta`, using `u2p_bound`.
  * `g3943`: the micro-obligation itself, under exactly the five antecedents above, giving
    `|q1 u2 - q1' u2'| <= delta (2B + delta)`.
  * `an_exact_instance_meets_the_hypotheses_and_conclusion`: an exact integer instance that
    meets every antecedent and the conclusion, so the antecedent set is not empty.

HOW `|q1|`, `|u2|`, `|q1 - q1'|`, `|u2 - u2'|` ARE ENTERED
  The four norm bounds are entered through the real numbers they name.  `q1`, `q1'`, `u2`,
  `u2'`, `B` and `delta` are free real unknowns; `|.|` is chemlean's `abs`, which is the usual
  absolute value of a real number (the same symbol chemlean reads as `sqrt(x^2)`).  Nothing is
  assumed of any unknown beyond the five antecedents; in particular no sign is assumed of `B`
  or of any of `q1, q1', u2, u2'`.

WHAT THIS PROGRAM DOES NOT CLAIM
  * It does not close consumer R3G-12's physical use or child `r3-grid-approximation`.  This is
    the scalar product-error step of the child, and nothing about the return map, the grid or
    the reconstruction is asserted.
  * No `sorry`, no hand join, no cited source, no A06 (FTC2), no A15 (symbolic trigonometry),
    no wave-integral composition, and no float.  No desired conclusion is written as a
    hypothesis, and no case is weakened or dropped.

Joins made by reading: none.  Every step is exact real algebra and order arithmetic checked by
chemlean.  Identifying `|q1|` with a real number is the definition of the absolute value, not a
join between checked claims.
"""

from chemlean import *

# The quantities the claim names.  They are free real unknowns; the only facts about them are
# the five antecedents written in `given` in `g3943` below.
q1 = unknown("q1")
q1p = unknown("q1p")  # q1'
u2 = unknown("u2")
u2p = unknown("u2p")  # u2'
B = unknown("B")
delta = unknown("delta")

# Two plain reals for the triangle inequality, which is stated once and reused by `.where`.
x = unknown("x")
y = unknown("y")


@theorem
def the_abs_triangle():
    """|x + y| <= |x| + |y| for every two reals x and y.

    The triangle inequality for real numbers.  It is shown here by chemlean's own search, so it
    adds no rule of proof; the rest of the file uses it through `theorem.where`.
    """
    return show(abs(x + y) <= abs(x) + abs(y))


@theorem
def u2p_bound():
    """|u2| <= B and |u2 - u2'| <= delta  ==>  |u2'| <= B + delta.

    Write `u2' = u2 + (u2' - u2)`.  The triangle inequality gives
    `|u2'| <= |u2| + |u2' - u2|`, and the two hypotheses bound the right side by `B + delta`.
    This is the shifted bound `|b'| <= B + delta` of the single step.
    """
    with given(abs(u2) <= B, abs(u2 - u2p) <= delta):
        return show(
            abs(u2p) <= B + delta,
            using=[the_abs_triangle.where([(x, u2), (y, u2p - u2)])],
        )


@theorem
def the_error_splits():
    """|q1 u2 - q1' u2'| <= |q1 (u2 - u2')| + |u2' (q1 - q1')|.

    The identity `q1 u2 - q1' u2' = q1 (u2 - u2') + u2' (q1 - q1')` holds by expanding and
    cancelling the cross terms.  The triangle inequality then bounds the absolute value of the
    sum by the sum of the absolute values of its two parts.
    """
    return show(abs(q1 * u2 - q1p * u2p) <= abs(q1 * (u2 - u2p)) + abs(u2p * (q1 - q1p)))


@theorem
def the_first_product_is_small():
    """|q1| <= B, |u2 - u2'| <= delta and delta >= 0  ==>  |q1 (u2 - u2')| <= B delta.

    The product of two bounded factors: `|q1 (u2 - u2')| = |q1| |u2 - u2'| <= B delta`.
    """
    with given(abs(q1) <= B, abs(u2 - u2p) <= delta, delta >= 0):
        return show(abs(q1 * (u2 - u2p)) <= B * delta)


@theorem
def the_second_product_is_small():
    """|u2| <= B, |u2 - u2'| <= delta, |q1 - q1'| <= delta and delta >= 0
    ==>  |u2' (q1 - q1')| <= (B + delta) delta.

    The shifted factor `u2'` is bounded by `B + delta` (`u2p_bound`), and the other factor by
    `delta`; their product is at most `(B + delta) delta`.
    """
    with given(abs(u2) <= B, abs(u2 - u2p) <= delta, abs(q1 - q1p) <= delta, delta >= 0):
        return show(
            abs(u2p * (q1 - q1p)) <= (B + delta) * delta,
            using=[u2p_bound],
        )


@theorem
def g3943():
    """|q1|, |u2| <= B, |q1 - q1'| <= delta, |u2 - u2'| <= delta, delta >= 0
    ==>  |q1 u2 - q1' u2'| <= delta (2B + delta).

    The exact conclusion of g3943, the product-error step of consumer R3G-12.  The error splits
    into two products, each bounded by `delta` times a factor at most `B` or `B + delta`, and
    `B delta + (B + delta) delta = delta (2B + delta)`.
    """
    with given(
        abs(q1) <= B,
        abs(u2) <= B,
        abs(q1 - q1p) <= delta,
        abs(u2 - u2p) <= delta,
        delta >= 0,
    ):
        return show(
            abs(q1 * u2 - q1p * u2p) <= delta * (2 * B + delta),
            using=[
                the_error_splits.where([]),
                the_first_product_is_small,
                the_second_product_is_small,
            ],
        )


# --- Non-vacuity: an exact instance of the hypotheses and the conclusion -----------------------
#
# B = 2, delta = 1, q1 = 1, q1' = 2, u2 = 1, u2' = 0.  Then
#   |q1| = 1 <= 2,  |u2| = 1 <= 2,
#   |q1 - q1'| = 1 <= 1,  |u2 - u2'| = 1 <= 1,  delta = 1 >= 0,
# and the conclusion |q1 u2 - q1' u2'| = |1 - 0| = 1 <= 1 (2*2 + 1) = 5 holds.  Every
# antecedent is met and the conclusion is true, so the implication is not vacuous.

B0, D0, Q10, Q1P0, U20, U2P0 = 2, 1, 1, 2, 1, 0


@theorem
def an_exact_instance_meets_the_hypotheses_and_conclusion():
    """The exact integer instance B = 2, delta = 1, q1 = 1, q1' = 2, u2 = 1, u2' = 0."""
    return (
        abs(Q10) <= B0
        and abs(U20) <= B0
        and abs(Q10 - Q1P0) <= D0
        and abs(U20 - U2P0) <= D0
        and D0 >= 0
        and abs(Q10 * U20 - Q1P0 * U2P0) <= D0 * (2 * B0 + D0)
    )
