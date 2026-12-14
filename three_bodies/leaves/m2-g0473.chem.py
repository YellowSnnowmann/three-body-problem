"""Leaf m2-g0473: a bracket of width at most `e/2` around the escape threshold has its midpoint
within `e`.

Canonical micro-obligation **g0473**, consumer **P2-02** of child
`b4-p-parabolic-b2-computable-separation-equivalence` (node P2, "Certify equality at the escape
threshold", under parent B, LEAF_B.md).  The exact statement is the one supplied with this leaf;
the consumer states the same implication as its theorem
`the_midpoint_of_a_half_width_bracket_has_the_wanted_error`.

Exact hypotheses (all of them, and nothing else):

    p < vs;
    vs < q;
    q - p <= e / 2;
    e > 0.

Exact conclusion:

    abs(vs - (p + q) / 2) <= e.

Single step (as supplied): the midpoint error is at most half the bracket width,
`abs(vs - (p+q)/2) <= (q-p)/2`, and `(q-p)/2 <= e/2 < e`.

WHAT THIS FILE PROVES
  * `the_midpoint_error_is_at_most_half_the_width`: from `p < vs < q`, the midpoint `(p+q)/2` is
    within `(q-p)/2` of `vs`.  Writing `vs - (p+q)/2 = (vs - p) - (q-p)/2`, the square
    difference `(q-p)^2 - (2 vs - p - q)^2 = 4 (q - vs) (vs - p)` is a product of two positive
    factors, so the half-width bound holds.  Chemlean's own search finds this; no rule of proof
    is added.
  * `the_half_width_is_at_most_half_e`: from `q - p <= e/2` and `e > 0`,
    `(q-p)/2 <= e/2`.  This is monotonicity of division by two together with `e/2 <= e`.
  * `e_is_more_than_half_of_e`: from `e > 0`, `e/2 < e`.
  * `g0473`: the micro-obligation itself, under exactly the four antecedents above, giving
    `abs(vs - (p+q)/2) <= e`.  It chains the three lemmas above.
  * `an_exact_instance_meets_the_hypotheses_and_conclusion`: an exact integer instance that
    meets every antecedent and the conclusion, so the antecedent set is not empty.

HOW THE SYMBOLS ARE ENTERED
  `p`, `vs`, `q` and `e` are free real unknowns; `|.|` is chemlean's `abs`, the usual absolute
  value of a real number (chemlean reads it as `sqrt(x^2)`).  Nothing is assumed of any unknown
  beyond the four antecedents.  In particular no sign is assumed of `p`, `vs`, `q` or `e`; the
  order facts are exactly the four `given` conditions.  The four givens are, in the prover's
  normal form, `-p + vs > 0`, `-vs + q > 0`, `p - q + (1/2) e >= 0` and `e > 0`.

ON THE REDUNDANCY OF `e > 0`
  The first three antecedents already force `e > 0`: `p < vs < q` gives `q - p > 0`, and
  `q - p <= e/2` then gives `e/2 > 0`.  The fourth antecedent `e > 0` is therefore implied, not
  independent.  It is kept because the micro-obligation states it explicitly and the
  conclusion `abs(vs - (p+q)/2) <= e` must hold for every `e` meeting the hypotheses; the
  implication is not weakened or strengthened by keeping it.

WHAT THIS PROGRAM DOES NOT CLAIM
  * It does not close consumer P2-02's dynamical use, the child
    `b4-p-parabolic-b2-computable-separation-equivalence`, node P2, or the parent B.  It proves
    only the scalar midpoint-error step: a bracket `(p, q)` that contains `vs` and has width at
    most `e/2` has its midpoint within `e` of `vs`.
  * No `sorry`, no hand join, no cited source, no A06 (FTC2), no A15 (symbolic trigonometry),
    no wave-integral composition and no float.  No desired conclusion is written as a
    hypothesis, and no case is weakened or dropped.

Joins made by reading: none.  Every step is exact real algebra and order arithmetic checked by
chemlean.  Reading `|.|` as the ordinary absolute value is the definition of `abs`, not a join
between proved claims.
"""

from chemlean import *

# The quantities the claim names.  They are free real unknowns; the only facts about them are
# the four antecedents written in `given` in `g0473` below.
p = unknown("p")
vs = unknown("vs")
q = unknown("q")
e = unknown("e")


@theorem
def the_midpoint_error_is_at_most_half_the_width():
    """p < vs, vs < q  ==>  abs(vs - (p + q) / 2) <= (q - p) / 2.

    The midpoint `(p+q)/2` lies inside the bracket, and the distance from `vs` to it is at most
    half the width.  The proof is the identity
    `(q - p)^2 - (2 vs - p - q)^2 = 4 (q - vs) (vs - p)` together with `q - vs > 0` and
    `vs - p > 0`; the right side is a product of two positive numbers, so it is nonnegative,
    and the absolute-value bound follows.  It is shown by chemlean's own search.
    """
    with given(p < vs, vs < q):
        return show(abs(vs - (p + q) / 2) <= (q - p) / 2)


@theorem
def the_half_width_is_at_most_half_e():
    """q - p <= e / 2, e > 0  ==>  (q - p) / 2 <= e / 2.

    Halving preserves the order, and `e / 2 <= e` because `e > 0`; together they give
    `(q-p)/2 <= e/2`.  This is the middle inequality of the single step.
    """
    with given(q - p <= e / 2, e > 0):
        return show((q - p) / 2 <= e / 2)


@theorem
def e_is_more_than_half_of_e():
    """e > 0  ==>  e / 2 < e.

    The last inequality of the single step, `e/2 < e`, is strict exactly because `e > 0`.
    """
    with given(e > 0):
        return show(e / 2 < e)


@theorem
def g0473():
    """p < vs, vs < q, q - p <= e / 2, e > 0  ==>  abs(vs - (p + q) / 2) <= e.

    The exact conclusion of g0473, the midpoint-error step of consumer P2-02.  The midpoint
    error is at most `(q-p)/2` by the first lemma, `(q-p)/2 <= e/2` by the second, and
    `e/2 < e` by the third; chaining gives the conclusion.  All four antecedents are used as
    stated (see the note on the redundancy of `e > 0` above).
    """
    with given(p < vs, vs < q, q - p <= e / 2, e > 0):
        return show(
            abs(vs - (p + q) / 2) <= e,
            using=[
                the_midpoint_error_is_at_most_half_the_width,
                the_half_width_is_at_most_half_e,
                e_is_more_than_half_of_e,
            ],
        )


# --- Non-vacuity: an exact instance of the hypotheses and the conclusion -----------------------
#
# p = -2, vs = -1, q = 2, e = 8.  Then
#   p < vs      is  -2 < -1,
#   vs < q      is  -1 < 2,
#   q - p = 4 <= e/2 = 4,
#   e = 8 > 0,
# and the conclusion |vs - (p+q)/2| = |-1 - 0| = 1 <= 8 holds.  Every antecedent is met and the
# conclusion is true, so the implication is not vacuous.  It is also non-degenerate: the midpoint
# error is 1, not 0, and the width bound 4 is attained with equality.

P0, VS0, Q0, E0 = -2, -1, 2, 8


@theorem
def an_exact_instance_meets_the_hypotheses_and_conclusion():
    """The exact integer instance p = -2, vs = -1, q = 2, e = 8."""
    return P0 < VS0 and VS0 < Q0 and Q0 - P0 <= E0 / 2 and E0 > 0 and abs(VS0 - (P0 + Q0) / 2) <= E0
