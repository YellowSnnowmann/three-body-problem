"""Leaf m2-g0624: from y < t and t < 1, conclude y < 1.

Canonical micro-obligation g0624, consumer
{"child": "s2-switch-certificate-carry (under parent S2)", "id": "S2C-08"}.
Ledger: OMITTED-LEDGER. The task says the exact text is in `shard-1.json` at gid `g0624`,
but that file is not present in this worktree; the hypotheses and conclusion below are
transcribed from the shard task exactly and nothing is drawn from memory.

Exact hypotheses: y < t; t < 1.
Exact conclusion: y < 1.
Single step: transitivity of strict order.

Joins made by reading (no program checks them): none. The whole claim is a single
transitivity step of strict order over the reals on the two unknowns `y`, `t` and the
numeral `1`. There is no flow, no join, no cited source, no integral (A06), no
trigonometry (A15) and no wave composition. The hypotheses are exactly `y < t` and
`t < 1`, with no `given` added and no case dropped. No float is used. The desired
conclusion `y < 1` is not among the givens; the givens are the two adjacent strict
orders.
"""

from chemlean import *

y = unknown("y")
t = unknown("t")


@theorem
def g0624():
    """y < t and t < 1 give y < 1, for real y, t.

    Strict order on the reals is transitive: the two adjacent strict inequalities
    y < t and t < 1 chain through the common middle term t to the strict inequality
    y < 1. No case is dropped, and the upper bound 1 is the numeral exactly as stated.
    """
    with given(y < t), given(t < 1):
        return show(y < 1)
