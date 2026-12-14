"""Leaf m2-g0583: the order split `t < -h or t > 5 h` is the negation of `-h <= t <= 5 h`.

Canonical micro-obligation g0583, consumer H74-E01 (child H74).
Ledger: undefined in this worktree; the claim is transcribed from the shard task exactly.

Exact hypotheses: t is real; h_* > 0.

Exact conclusion:

    (t < -h_* or t > 5 h_*)  iff  not (-h_* <= t <= 5 h_*).

Single step: split on t >= -h_*: if t >= -h_*, the negation of t <= 5 h_* forces
t > 5 h_*; otherwise t < -h_*; each reverse direction is the order tautology.

HOW THE `iff` IS CHECKED.  chemlean does not compare one claim with another: `Claim.__eq__`
refuses, saying to ask for each claim by itself.  So an `iff` is not written as one claim.
It is checked as its two directions, each of which is a statement about every real `t`:

  * `the_forward_direction`: (t < -h_* or t > 5 h_*) implies not (-h_* <= t <= 5 h_*).
  * `the_reverse_direction`: not (-h_* <= t <= 5 h_*) implies (t < -h_* or t > 5 h_*).
  * `g0583`: the same equivalence as one exhaustive truth table, evaluating both sides on
    each of the three order cases (t < -h_*, -h_* <= t <= 5 h_*, t > 5 h_*).  These three
    cases are every real `t`, so no case is dropped.

Each theorem first evaluates the comparisons it needs; by the language's rule for taking
cases, asking whether `t < -h` or `t <= 5 h` is true splits the run into paths, one per
side, and each path ends with a claim that holds given that side.  The order facts on the
paths are proved by chemlean's own arithmetic; none is handed to the prover as a hidden
`given`.

The hypothesis `h_* > 0` is carried exactly as the micro-implication states it.  The order
equivalence itself is a tautology of the order and does not use the sign of `h_*`; the
hypothesis is neither strengthened nor dropped, and no conclusion is folded into it.

Joins made by reading (no program checks them): none.  Every step is exact order reasoning
on the two real unknowns below.  No source is cited or read, no float is used, there is no
definite integral (A06), no trigonometry (A15), no wave-integral composition, and no other
leaf is composed in.  No `sorry`.
"""

from chemlean import *

t = unknown("t")
h = unknown("h_ times")


@theorem
def the_forward_direction():
    """From `t < -h_* or t > 5 h_*`, conclude `not (-h_* <= t <= 5 h_*)`.

    Split on `t < -h_*`.  Where `t < -h_*` holds, the first inequality of the conjunction
    fails, so the conjunction fails.  Where it does not, `t >= -h_*`; then the second
    disjunct `t > 5 h_*` makes the second inequality `t <= 5 h_*` fail, so the conjunction
    fails.  Where neither disjunct holds, `-h_* <= t <= 5 h_*`, and the implication is
    vacuous: this branch shows the antecedent false, it does not drop a case.
    """
    with given(h > 0):
        if t < -h:
            return show(t < -h) and show(not (-h <= t and t <= 5 * h))
        if t > 5 * h:
            return show(t > 5 * h) and show(not (-h <= t and t <= 5 * h))
        return show(-h <= t and t <= 5 * h)


@theorem
def the_reverse_direction():
    """From `not (-h_* <= t <= 5 h_*)`, conclude `t < -h_* or t > 5 h_*`.

    Split on `t < -h_*`.  Where it holds, the disjunction holds.  Where it does not,
    `t >= -h_*`; the negated conjunction forces `t <= 5 h_*` to fail, that is `t > 5 h_*`,
    and the disjunction holds.  Where `-h_* <= t <= 5 h_*` does hold, the hypothesis of this
    implication is false, and the branch shows that conjunction rather than dropping it.
    """
    with given(h > 0):
        if t < -h:
            return show(t < -h or t > 5 * h)
        if t > 5 * h:
            return show(t < -h or t > 5 * h)
        return show(-h <= t and t <= 5 * h)


@theorem
def g0583():
    """The equivalence in all three order cases.

    Case `t < -h_*`: the left side is true through its first disjunct; the right side is
    true because `-h_* <= t` fails.  Case `t > 5 h_*`: the left side is true through its
    second disjunct; the right side is true because `t <= 5 h_*` fails.  Case
    `-h_* <= t <= 5 h_*`: the left side is false, since neither disjunct holds, and the
    right side is false, since the conjunction inside its negation holds.  In every case
    both sides are evaluated and agree, and the three cases exhaust the reals.
    """
    with given(h > 0):
        if t < -h:
            return show(t < -h or t > 5 * h) and show(not (-h <= t and t <= 5 * h))
        if t > 5 * h:
            return show(t < -h or t > 5 * h) and show(not (-h <= t and t <= 5 * h))
        return show(not (t < -h or t > 5 * h)) and show(-h <= t and t <= 5 * h)
