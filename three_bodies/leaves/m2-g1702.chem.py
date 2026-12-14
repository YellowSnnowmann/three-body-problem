"""Leaf m2-g1702: backward growth on a stable row, `v >= (1 + k) M`, HMS-05 of
h5-hyperbolic-max-step.

Canonical micro-obligation g1702 for the consumer `HMS-05` of child
`h5-hyperbolic-max-step` (child under parent H5, LEAF_B.md).  Ledger entry: undefined; the exact
statement is the one supplied with this leaf, and it is row HMS-05 of
`m1-extract-h5-hyperbolic-max-step.md`.

Exact hypotheses (all of them, and nothing else):

    g > 0;  g <= a;  a <= 1/8;  th > 0;  th <= 1/8;  k = g/2;
    M > 0;  Mp > 0;  Mp <= 7*M/5;
    eps >= 0;  eps <= th*a*M;
    dd >= 0;  dd <= th*a*Mp + eps;
    v >= 0;  (1 - a) * v >= M - dd;
    stable row at the previous node.

Exact conclusion:

    v >= (1 + k) * M.

Single step (as in the ledger): `dd <= (12/5) th a M`; then
`(1 - a) v >= (1 - (12/5) th a) M >= (1 - a/2) M` because `(12/5) th <= 1/2`; and
`(1 - a/2) / (1 - a) >= 1 + a/2 >= 1 + g/2`.

WHAT THIS FILE PROVES
  * `the_perturbation_bound`: from `Mp <= 7 M / 5`, `eps <= th a M` and
    `dd <= th a Mp + eps`, the bound `dd <= (12/5) th a M`.  This is the first line of the
    single step: `th a Mp + eps <= th a (7 M / 5) + th a M`.
  * `the_linear_bound`: from `a <= 1/8`, `th <= 1/8`, `M > 0`, `dd >= 0`,
    `dd <= (12/5) th a M`, `v >= 0` and `(1 - a) v >= M - dd`, the bound `v >= (1 + a/2) M`.
    This is the stable-row inversion: `(1 - a) v >= (1 - (12/5) th a) M >= (1 - a/2) M` and
    `(1 - a)(1 + a/2) <= 1 - a/2` with `1 - a > 0`.
  * `g1702`: the micro-obligation itself, under exactly the antecedents above, giving
    `v >= (1 + k) M`, using the two bounds and `a >= g`, `k = g/2`.

HOW THE "STABLE ROW AT THE PREVIOUS NODE" IS ENTERED
  The stable-row antecedent is the pair of scalar facts `v >= 0` and
  `(1 - a) * v >= M - dd`: the previous node's value `v` obeys its row relation with the stable
  sign, so the coefficient of `v` is `1 - a`, not `1 + a`.  The words "stable row" name that
  sign; they add no scalar condition beyond the two inequalities already written.  This is the
  same scalar form the child's own program uses for its stable-row step.  Nothing is joined by
  hand: every numeric consequence is checked below.

WHAT THIS PROGRAM DOES NOT CLAIM
  * It does not close consumer HMS-05's physical use or the child `h5-hyperbolic-max-step`.
    This is the scalar backward-growth step of one row, and nothing about the return map, the
    traverse or the maxima `M_j` is asserted.
  * No `sorry`, no hand join, no cited source, no A06 (FTC2), no A15 (symbolic trigonometry),
    no wave-integral composition, and no float.  No desired conclusion is written as a
    hypothesis, and no case is weakened or dropped.

Joins made by reading: none.  Every step is exact real algebra and order arithmetic checked by
chemlean.
"""

from chemlean import *

# The quantities the claim names.  They are free real unknowns; the only facts about them are
# the antecedents written in `given` below.
g = unknown("g")
a = unknown("a")
th = unknown("th")
k = unknown("k")
M = unknown("M")
Mp = unknown("Mp")
eps = unknown("eps")
dd = unknown("dd")
v = unknown("v")


@theorem
def the_perturbation_bound():
    """Mp <= 7 M / 5, eps <= th a M and dd <= th a Mp + eps  ==>  dd <= (12/5) th a M.

    `th > 0` and `a > 0` make `th a >= 0`, so `th a Mp <= th a (7 M / 5)`.  Adding
    `eps <= th a M` gives `th a Mp + eps <= (7/5 + 1) th a M = (12/5) th a M`, and the given
    `dd` bound chains through.  This is the first line of the single step.
    """
    with given(
        g > 0,
        g <= a,
        a <= 1 / 8,
        th > 0,
        th <= 1 / 8,
        M > 0,
        Mp > 0,
        Mp <= 7 * M / 5,
        eps >= 0,
        eps <= th * a * M,
        dd >= 0,
        dd <= th * a * Mp + eps,
        example=[g == 1 / 8, a == 1 / 8, th == 1 / 8, M == 1, Mp == 1, eps == 0, dd == 0],
    ):
        return show(dd <= 12 * th * a * M / 5)


@theorem
def the_linear_bound():
    """a <= 1/8, th <= 1/8, M > 0, dd >= 0, dd <= (12/5) th a M, v >= 0 and
    (1 - a) v >= M - dd  ==>  v >= (1 + a/2) M.

    The stable-row inversion.  From `dd <= (12/5) th a M`,
    `(1 - a) v >= M - dd >= (1 - (12/5) th a) M`.  Since `th <= 1/8`, `a <= 1/8` and `a > 0`,
    `(12/5) th a <= (12/5)(1/8) a = (3/10) a <= a/2`, so `1 - (12/5) th a >= 1 - a/2`, hence
    `(1 - a) v >= (1 - a/2) M`.  Also `(1 - a)(1 + a/2) = 1 - a/2 - a^2/2 <= 1 - a/2`, and
    `1 - a > 0`; so `(1 - a) v >= (1 - a)(1 + a/2) M` and `v >= (1 + a/2) M`.
    """
    with given(
        g > 0,
        g <= a,
        a <= 1 / 8,
        th > 0,
        th <= 1 / 8,
        M > 0,
        dd >= 0,
        dd <= 12 * th * a * M / 5,
        v >= 0,
        (1 - a) * v >= M - dd,
        example=[g == 1 / 8, a == 1 / 8, th == 1 / 8, M == 1, dd == 0, v == 8 / 7],
    ):
        return show(v >= (1 + a / 2) * M)


@theorem
def g1702():
    """The exact micro-implication HMS-05:

    g > 0; g <= a; a <= 1/8; th > 0; th <= 1/8; k = g/2; M > 0; Mp > 0; Mp <= 7 M/5;
    eps >= 0; eps <= th a M; dd >= 0; dd <= th a Mp + eps; v >= 0; (1 - a) v >= M - dd
    ==>  v >= (1 + k) M.

    `the_perturbation_bound` gives `dd <= (12/5) th a M`; `the_linear_bound` then gives
    `v >= (1 + a/2) M`.  Since `a >= g`, `a/2 >= g/2 = k`, so `(1 + a/2) M >= (1 + k) M`.
    """
    with given(
        g > 0,
        g <= a,
        a <= 1 / 8,
        th > 0,
        th <= 1 / 8,
        k == g / 2,
        M > 0,
        Mp > 0,
        Mp <= 7 * M / 5,
        eps >= 0,
        eps <= th * a * M,
        dd >= 0,
        dd <= th * a * Mp + eps,
        v >= 0,
        (1 - a) * v >= M - dd,
        example=[
            g == 1 / 8,
            a == 1 / 8,
            th == 1 / 8,
            k == 1 / 16,
            M == 1,
            Mp == 1,
            eps == 0,
            dd == 0,
            v == 8 / 7,
        ],
    ):
        return show(
            v >= (1 + k) * M,
            using=[the_perturbation_bound, the_linear_bound],
        )


@main
def run():
    print("m2-g1702: backward growth on a stable row, v >= (1 + g/2) M; checked.")
