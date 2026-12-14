"""Micro-obligation g1067 for consumer T2-M04 (`Finite enumeration and validation`, node T2).

Canonical micro-obligation g1067, serving the child T2 under parent T in LEAF_B.md, ledger
row T2-M04 of m1-extract-t2.md.  Exact hypotheses: A = {(j,w) : t_j(x,w) < infinity} is
finite and nonempty; c = min over (j,w) in A of max(j, |w|, t_j(x,w)).  Exact conclusion:
D returns at stage exactly c, and the returned pair (j*, w*) attains c, that is
max(j*, |w*|, t_{j*}(x,w*)) = c.  Single step: T2-M03 finds the attaining pair at stage c;
for s < c no pair meets all three inequalities, by minimality of c.

What this program checks.

  * The order core, for arbitrary reals (no sign, no bound): the four short theorems
    `all_three_at_most_the_stage_implies_the_cost_at_most_the_stage`,
    `the_cost_at_most_the_stage_implies_each_at_most_the_stage`,
    `below_the_least_cost_no_pair_is_at_most_the_stage`, and
    `a_pair_whose_cost_is_the_least_cost_is_caught_at_it`.  These say that the cost
    max(j, |w|, t) is at most s exactly when all three of j, |w|, t are at most s (T2-M03's
    conjunction), and that a pair whose cost is the least cost c is caught at c while no
    pair caught at s has cost below c.  They are universal in the four reals, so they hold
    for every index, length, time and stage, with no case dropped.

  * A finite model of D over every acceptance table of one shape (two verifiers, three
    witnesses, times 1..3, or "never"): the stage at which D returns is the least cost c and
    the returned pair attains c.

  * A finite model of the schedule that does not even need a table: every nonempty subset of
    a finite universe of cost triples (j, |w|, t) obeys the obligation -- return stage equal
    to the least cost, returned pair attaining it, and no pair caught at any stage below it.
    This exhausts 2^18 - 1 nonempty subsets, not a sample.

JOINS MADE BY READING (not checked by this program): the passage from an arbitrary finite
nonempty set A of pairs to the finite models above.  chemlean has no finite-set type and no
induction on the cardinality of a set, so it cannot state or check "every finite nonempty
subset of an arbitrary universe has a least element, attained at a member".  In the models
that fact is computed by Python's `min` on the actual finite set.  That is the one reading
join, and it is why this file is candidate evidence and not a strict closure.  A second
reading is the ledger's own model of D: a pair is accepting exactly when its time is finite,
and stage s scans it exactly when j <= s, |w| <= s and t <= s (T2-M03), which the ledger marks
CHECKED.  Neither reading is a cited source.

No `sorry`, no A06/A15, no wave-integral composition, no float, no cited paper, and no
desired conclusion among the givens.  The finite checks are exact integer enumeration.
"""

from itertools import product

from chemlean import *


@theorem
def all_three_at_most_the_stage_implies_the_cost_at_most_the_stage():
    """For arbitrary reals j, m, t, s: if j <= s, m <= s and t <= s, then max(j,m,t) <= s.

    This is the forward half of T2-M03's conjunction: when the index, the length and the time
    of a pair are all within stage s, its cost is within s.
    """
    j, m, t, s = unknown("j"), unknown("m"), unknown("t"), unknown("s")
    with given(j <= s, m <= s, t <= s):
        return show(max(j, m, t) <= s)


@theorem
def the_cost_at_most_the_stage_implies_each_at_most_the_stage():
    """For arbitrary reals j, m, t, s: if max(j,m,t) <= s, then j <= s, m <= s and t <= s.

    This is the reverse half: a cost within stage s puts each of the index, the length and the
    time within s.  Together with the previous theorem it is the exact conjunction T2-M03 uses.
    """
    j, m, t, s = unknown("j"), unknown("m"), unknown("t"), unknown("s")
    with given(max(j, m, t) <= s):
        return show(j <= s) and show(m <= s) and show(t <= s)


@theorem
def below_the_least_cost_no_pair_is_at_most_the_stage():
    """For arbitrary reals c, j, m, t, s: if c <= max(j,m,t) and j, m, t <= s, then c <= s.

    Read contrapositively: if s < c no pair whose cost is at least c (in particular no pair in
    A, since c is the least cost on A) is caught at stage s.  This is the minimality half.
    """
    c, j, m, t, s = unknown("c"), unknown("j"), unknown("m"), unknown("t"), unknown("s")
    with given(c <= max(j, m, t), j <= s, m <= s, t <= s):
        return show(c <= s)


@theorem
def a_pair_whose_cost_is_the_least_cost_is_caught_at_it():
    """For arbitrary reals c, j, m, t: if c == max(j,m,t), then j <= c, m <= c and t <= c.

    A pair attaining the least cost c is caught at stage c, because each of its three entries
    is at most its cost.  This is the attainment half.
    """
    c, j, m, t = unknown("c"), unknown("j"), unknown("m"), unknown("t")
    with given(c == max(j, m, t)):
        return show(j <= c) and show(m <= c) and show(t <= c)


# ---- finite model I: D over every acceptance table of one shape ----------------------------

NVER = 2
WITS = ["", "0", "1"]  # shortlex order; the code length is len(w)
TIMES = [None, 1, 2, 3]  # None means "never accepts"
KEYS = [(j, w) for j in range(1, NVER + 1) for w in WITS]
LIMIT = 8  # larger than any cost of this shape


def dovetail(acc):
    """First accepted pair in stage order and the stage at which it is found."""
    for s in range(1, LIMIT + 1):
        for j in range(1, min(NVER, s) + 1):
            for w in sorted((w for w in WITS if len(w) <= s), key=lambda v: (len(v), v)):
                t = acc.get((j, w))
                if t is not None and t <= s:
                    return (s, j, w)
    return None


def stage_of(j, w, t):
    """The cost of the accepted pair (j, w) with acceptance time t."""
    return max(j, len(w), t)


@theorem
def d_returns_at_the_least_cost_and_attains_it_over_all_tables():
    """Every acceptance table of the shape 2 x 3 x 4: D returns at stage c = min cost, and the
    returned pair attains c; no pair meets the three inequalities at any stage below c."""
    for row in product(TIMES, repeat=len(KEYS)):
        acc = {k: t for k, t in zip(KEYS, row, strict=False) if t is not None}
        if not acc:
            continue
        c = min(stage_of(j, w, t) for (j, w), t in acc.items())
        out = dovetail(acc)
        if out is None or out[0] != c:
            return False
        if stage_of(out[1], out[2], acc[(out[1], out[2])]) != c:
            return False
        for s in range(1, c):
            for (j, w), t in acc.items():
                if j <= s and len(w) <= s and t <= s:
                    return False
    return True


# ---- finite model II: every nonempty subset of a cost universe ----------------------------

COST_UNIVERSE = [(j, m, t) for j in (1, 2) for m in (0, 1, 2) for t in (1, 2, 3)]
COST_STAGE_LIMIT = 4  # larger than every cost in the universe


def cost(pair):
    """max(j, |w|, t), carried by the triple (j, m, t) with m = |w|."""
    return max(pair)


def caught(pair, s):
    """Whether the pair meets all three inequalities at stage s (T2-M03)."""
    j, m, t = pair
    return j <= s and m <= s and t <= s


def d_on_subset(a_set):
    """The stage and pair at which D returns, scanning COST_UNIVERSE in a fixed order."""
    for s in range(1, COST_STAGE_LIMIT + 1):
        for pair in COST_UNIVERSE:
            if pair in a_set and caught(pair, s):
                return (s, pair)
    return None


@theorem
def every_nonempty_subset_of_the_cost_universe_obeys_the_obligation():
    """All 2^18 - 1 nonempty subsets A of the 18-triple cost universe: D returns at stage
    c = min cost(A), the returned pair attains c, and no pair is caught below c."""
    seen = 0
    for mask in range(1, 1 << len(COST_UNIVERSE)):
        a_set = frozenset(COST_UNIVERSE[k] for k in range(len(COST_UNIVERSE)) if mask >> k & 1)
        c = min(cost(pair) for pair in a_set)
        out = d_on_subset(a_set)
        if out is None or out[0] != c:
            return False
        pair = out[1]
        if cost(pair) != c:
            return False
        for earlier in range(1, c):
            if any(caught(other, earlier) for other in a_set):
                return False
        seen += 1
    return seen == (1 << len(COST_UNIVERSE)) - 1
