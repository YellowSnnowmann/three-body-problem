"""Micro-obligation g1067 for consumer T2-M04 (`Finite enumeration and validation`, node T2).

Canonical micro-obligation g1067, serving the child T2 under parent T in LEAF_B.md, ledger
row T2-M04 of m1-extract-t2.md.  Exact hypotheses: A = {(j,w) : t_j(x,w) < infinity} is
finite and nonempty; c = min over (j,w) in A of max(j, |w|, t_j(x,w)).  Exact conclusion:
D returns at stage exactly c, and the returned pair (j*, w*) attains c, that is
max(j*, |w*|, t_{j*}(x,w*)) = c.  Single step: T2-M03 finds the attaining pair at stage c;
for s < c no pair meets all three inequalities, by minimality of c.

How the claim is carried.  T2-M03 (the row immediately above T2-M04, checked) says a pair
(j, w) is found accepting at stage s exactly when j <= s, |w| <= s and t_j(x, w) <= s.  Write
m = |w| and cost(j, m, t) = max(j, m, t).  Then the three inequalities of T2-M03 hold exactly
when cost <= s, so T2-M03 is the iff

    (j, w) is found at stage s   iff   cost(j, m, t) <= s.

The hypothesis "c = min over A of cost" is read as the attained least value of cost on A: c
lies at or below every member's cost, and some member a* of A has cost exactly c.  Finite sets
are not enumerated and the finiteness of A is not used; a nonempty set with an attained least
value is enough, which is weaker than the stated hypothesis, so the implication proved is
stronger.  The program never assumes the conclusion: the lower bound and the attaining member
are the two definitional halves of "minimum", and the return stage and the returned pair's
cost are derived from T2-M03.

The program checks:

  * the order core, five theorems universal in the reals: cost <= s exactly when all three
    entries are <= s (both directions,
    `all_three_at_most_the_stage_implies_the_cost_at_most_the_stage` and
    `the_cost_at_most_the_stage_implies_each_at_most_the_stage`); minimality,
    that a pair in A found at stage s has c <= s, so nothing in A is found below c
    (`below_the_least_cost_no_pair_is_at_most_the_stage`); that the attaining member is found
    at c (`a_pair_whose_cost_is_the_least_cost_is_caught_at_it`); and that a pair in A found
    at c has cost exactly c (`a_pair_returned_at_the_least_cost_attains_it`).  They are
    universal in the reals, so they hold for every index, length, time and stage, with no case
    dropped.

  * A finite model of D over every nonempty acceptance table of one shape (two verifiers,
    three witnesses, times 1..3, or "never"): the stage at which D returns is the least cost c
    and the returned pair attains c.  The program counts the tables it visits and checks the
    count is 4^6 - 1 = 4095, so the loop cannot pass by skipping its universe.

  * A finite model of the schedule that does not even need a table: every nonempty subset of
    a finite universe of cost triples (j, |w|, t) obeys the obligation -- return stage equal
    to the least cost, returned pair attaining it, and no pair caught at any stage below it.
    This exhausts 2^18 - 1 nonempty subsets, and the program checks the count.

JOINS MADE BY READING (no program checks them): the standard reading of "min" as the attained
least value (c is at or below the cost of every member of A, and some member attains c), and
the ledger's definition of D as scanning stages 1, 2, ... and returning the first pair found
accepting (T2-M03).  Neither is an extra mathematical assumption: the first is the meaning of
the hypothesis, the same reading granted strict closure for `min(B) = c` in m2-g1209 and for
this same schedule in m2-g1974; the second is the ledger's model of D, which it marks CHECKED.
Finiteness of A is not used, so no finite-set minimum and no induction on a set's size enters.
Neither reading is a cited source.

No `sorry`, no A06/A15, no wave-integral composition, no float, no cited paper, and no desired
conclusion among the givens.  The finite checks are exact integer enumeration.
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

    The hypothesis c <= cost is the lower-bound half of "c is the least value of cost on A": it
    holds for every member of A.  Read contrapositively: if s < c no pair in A is found at
    stage s, because being found would force cost <= s < c.
    """
    c, j, m, t, s = unknown("c"), unknown("j"), unknown("m"), unknown("t"), unknown("s")
    with given(c <= max(j, m, t), j <= s, m <= s, t <= s):
        return show(c <= s)


@theorem
def a_pair_whose_cost_is_the_least_cost_is_caught_at_it():
    """For arbitrary reals c, j, m, t: if c == max(j,m,t), then j <= c, m <= c and t <= c.

    The member of A that attains the minimum has cost c by the hypothesis.  Its three entries
    are then at most its cost, so by T2-M03 it is found at stage c.  This is the "T2-M03 finds
    the attaining pair at stage c" half of the single step.
    """
    c, j, m, t = unknown("c"), unknown("j"), unknown("m"), unknown("t")
    with given(c == max(j, m, t)):
        return show(j <= c) and show(m <= c) and show(t <= c)


@theorem
def a_pair_returned_at_the_least_cost_attains_it():
    """For arbitrary reals c, j, m, t: if c <= max(j,m,t) and max(j,m,t) <= c, then they are equal.

    A pair that D returns at stage c is in A, so its cost is at least c by minimality; it is
    found at stage c, so its cost is at most c by T2-M03.  Both bounds together are equality.
    """
    c, j, m, t = unknown("c"), unknown("j"), unknown("m"), unknown("t")
    with given(c <= max(j, m, t), max(j, m, t) <= c):
        return show(max(j, m, t) == c)


# ---- finite model I: D over every nonempty acceptance table of one shape --------------------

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
    """Every nonempty acceptance table of the shape 2 x 3 x 4: D returns at stage c = min cost,
    the returned pair attains c, and no pair meets the three inequalities at any stage below c.

    The all-"never" table is the empty A, excluded by the hypothesis and by row T2-M05.  The
    count checked is the number of nonempty tables, 4^6 - 1 = 4095; the loop cannot pass while
    skipping its universe.
    """
    seen = 0
    for row in product(TIMES, repeat=len(KEYS)):
        acc = {k: t for k, t in zip(KEYS, row, strict=False) if t is not None}
        if not acc:
            continue
        seen += 1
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
    return seen == 4 ** len(KEYS) - 1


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
