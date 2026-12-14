"""Leaf m2-g1974: D returns at the least cost c, and the returned pair attains c.

Canonical micro-obligation g1974, consumer T-M09 under child T of parent D in LEAF_B.md.
Exact hypotheses: A finite and nonempty; c = min over (j, w) in A of max(j, |w|, t_j(x, w)).
Exact conclusion: D returns at stage exactly c, and the returned pair attains c.
Single step: T-M08 finds the attaining pair at stage c; for s < c no pair meets the three
inequalities by minimality of c.

How the claim is carried.  T-M08 (the row immediately above T-M09, checked) says a pair
(j, w) is found accepting at stage s exactly when j <= s, |w| <= s and t_j(x, w) <= s.  Write
m = |w| and cost(j, m, t) = max(j, m, t).  Then the three inequalities of T-M08 hold exactly
when cost <= s, so T-M08 is the iff

    (j, w) is found at stage s   iff   cost(j, m, t) <= s.

The hypothesis "c = min over A of cost" is the attained least value of cost on A: c lies at or
below every member's cost, and some member a* of A has cost exactly c.  Finite sets are not
enumerated and finiteness is not used; a nonempty set with an attained least value is enough,
which is stronger than the stated hypothesis.  The program never assumes the desired
conclusion: the lower bound and the attaining member are the two definitional halves of
"minimum", and the return stage and the returned pair's cost are derived from T-M08.

The program checks:

  * the order core, four theorems universal in the reals: cost <= s exactly when all three
    entries are <= s (both directions); minimality, that a pair in A found at stage s has
    c <= s, so nothing in A is found below c; and attainment, that a pair whose cost is c is
    found at stage c and that a pair in A found at c has cost exactly c;
  * two exhaustive finite models of the operational dovetail D: every acceptance table of one
    shape, and every nonempty subset of a cost universe, each confirming that D returns at
    stage c, that the returned pair attains c, and that no pair is found at any stage below c.

JOINS MADE BY READING (no program checks them): the standard reading of "min" as the attained
least value (c is a lower bound on the cost of every member of A, and some member attains c), and
the definition of D as scanning stages 1, 2, ... and returning the first pair found accepting.
Neither is an extra mathematical assumption: the first is the meaning of the hypothesis (the
same reading used by the checked min leaf m2-g1209), and the second is the ledger's model of D.
Finiteness of A is not used, so no finite-set minimum or induction on a set's size enters.

No sorry, no float, no cited source, no A06/A15 input, no wave-integral composition, and no
conclusion of the micro-implication placed among the givens.
"""

from itertools import product

from chemlean import *

# ---------------------------------------------------------------------------------------------
# The order core, universal in the reals.  m stands for |w|, and cost = max(j, m, t).
# ---------------------------------------------------------------------------------------------

j, m, t, s = unknown("j"), unknown("m"), unknown("t"), unknown("s")
c = unknown("c")


@theorem
def a_found_pair_has_cost_at_most_its_stage():
    """T-M08 forward: j <= s, m <= s, t <= s  ==>  max(j, m, t) <= s.

    This is the first half of the exact membership equivalence of T-M08: when the index, the
    witness length and the acceptance time are all within the stage's fuel, the cost index of
    the pair is at most the stage.
    """
    with given(j <= s, m <= s, t <= s):
        return show(max(j, m, t) <= s)


@theorem
def a_pair_whose_cost_is_at_most_the_stage_is_found_there():
    """T-M08 reverse: max(j, m, t) <= s  ==>  j <= s, m <= s and t <= s.

    This is the second half of the membership equivalence: a cost index within stage s puts
    each of the index, the witness length and the acceptance time within s, so the pair is
    found accepting at stage s.  In particular the member of A whose cost is c is found at c.
    """
    with given(max(j, m, t) <= s):
        return show(j <= s) and show(m <= s) and show(t <= s)


@theorem
def below_the_least_cost_no_member_is_found():
    """Minimality: c <= max(j, m, t) and j, m, t <= s  ==>  c <= s.

    The hypothesis c <= cost is the lower-bound half of "c is the least value of cost on A":
    it holds for every member (j, w) of A.  Read with T-M08, if s < c then no member of A is
    found at stage s, because being found would force cost <= s < c.
    """
    with given(c <= max(j, m, t), j <= s, m <= s, t <= s):
        return show(c <= s)


@theorem
def a_pair_returned_at_the_least_cost_attains_it():
    """Attainment: c <= max(j, m, t) <= c  ==>  max(j, m, t) == c.

    A pair that D returns at stage c is in A, so its cost is at least c by minimality; it is
    found at stage c, so its cost is at most c by T-M08.  Both bounds together are equality.
    """
    with given(c <= max(j, m, t), max(j, m, t) <= c):
        return show(max(j, m, t) == c)


ja, ma, ta = unknown("ja"), unknown("ma"), unknown("ta")


@theorem
def the_attaining_pair_is_found_at_the_least_cost():
    """Attainment: c == max(ja, ma, ta)  ==>  ja <= c, ma <= c and ta <= c.

    The member a* of A that attains the minimum has cost c by the hypothesis.  Its three
    entries are then at most its cost, so by T-M08 it is found at stage c.  This is the
    "T-M08 finds the attaining pair at stage c" half of the single step.
    """
    with given(c == max(ja, ma, ta)):
        return show(ja <= c) and show(ma <= c) and show(ta <= c)


# ---------------------------------------------------------------------------------------------
# Finite model I: D over every acceptance table of one shape.
# ---------------------------------------------------------------------------------------------

NVER = 2
WITS = ["", "0", "1"]  # shortlex order; the code length is len(w)
TIMES = [None, 1, 2, 3]  # None means "never accepts"
KEYS = [(j, w) for j in range(1, NVER + 1) for w in WITS]
LIMIT = 8  # larger than any cost of this shape


def dovetail(acc):
    """First accepted pair in stage order and the stage at which it is found."""
    for stage in range(1, LIMIT + 1):
        for j in range(1, min(NVER, stage) + 1):
            for w in sorted((w for w in WITS if len(w) <= stage), key=lambda v: (len(v), v)):
                time = acc.get((j, w))
                if time is not None and time <= stage:
                    return (stage, j, w)
    return None


def stage_of(j, w, time):
    """The cost index max(j, |w|, t) of the accepted pair (j, w) with time t."""
    return max(j, len(w), time)


@theorem
def d_returns_at_the_least_cost_and_attains_it_over_all_tables():
    """Every acceptance table of the shape 2 x 3 x 4: D returns at stage c = min cost, the
    returned pair attains c, and no pair meets the three inequalities at any stage below c."""
    for row in product(TIMES, repeat=len(KEYS)):
        acc = {k: time for k, time in zip(KEYS, row, strict=False) if time is not None}
        if not acc:
            continue
        least = min(stage_of(j, w, time) for (j, w), time in acc.items())
        out = dovetail(acc)
        if out is None or out[0] != least:
            return False
        if stage_of(out[1], out[2], acc[(out[1], out[2])]) != least:
            return False
        for earlier in range(1, least):
            for (j, w), time in acc.items():
                if j <= earlier and len(w) <= earlier and time <= earlier:
                    return False
    return True


# ---------------------------------------------------------------------------------------------
# Finite model II: every nonempty subset of a cost universe.
# ---------------------------------------------------------------------------------------------

COST_UNIVERSE = [(j, ell, time) for j in (1, 2) for ell in (0, 1, 2) for time in (1, 2, 3)]
COST_STAGE_LIMIT = 4  # larger than every cost in the universe


def cost(pair):
    """max(j, |w|, t), carried by the triple (j, ell, t) with ell = |w|."""
    return max(pair)


def caught(pair, stage):
    """Whether the pair meets all three inequalities at stage (T-M08)."""
    jj, ell, time = pair
    return jj <= stage and ell <= stage and time <= stage


def d_on_subset(a_set):
    """The stage and pair at which D returns, scanning COST_UNIVERSE in a fixed order."""
    for stage in range(1, COST_STAGE_LIMIT + 1):
        for pair in COST_UNIVERSE:
            if pair in a_set and caught(pair, stage):
                return (stage, pair)
    return None


@theorem
def every_nonempty_subset_of_the_cost_universe_obeys_the_obligation():
    """All 2^18 - 1 nonempty subsets A of the 18-triple cost universe: D returns at stage
    c = min cost(A), the returned pair attains c, and no pair is caught below c."""
    seen = 0
    for mask in range(1, 1 << len(COST_UNIVERSE)):
        a_set = frozenset(COST_UNIVERSE[k] for k in range(len(COST_UNIVERSE)) if mask >> k & 1)
        least = min(cost(pair) for pair in a_set)
        out = d_on_subset(a_set)
        if out is None or out[0] != least:
            return False
        pair = out[1]
        if cost(pair) != least:
            return False
        for earlier in range(1, least):
            if any(caught(other, earlier) for other in a_set):
                return False
        seen += 1
    return seen == (1 << len(COST_UNIVERSE)) - 1


# ---------------------------------------------------------------------------------------------
# A non-vacuity instance of the two finite models.
# ---------------------------------------------------------------------------------------------

EXAMPLE = {(1, "1"): 4, (2, ""): 3}
EXAMPLE_COST = min(stage_of(j, w, time) for (j, w), time in EXAMPLE.items())


@theorem
def an_exact_instance_returns_at_its_least_cost():
    """The example {(1, "1"): 4, (2, ""): 3} has c = 3 and D returns (3, 2, "").

    The cost of (1, "1") is max(1, 1, 4) = 4; the cost of (2, "") is max(2, 0, 3) = 3.
    Stage 3 finds (2, "") and no stage below 3 finds either pair.
    """
    return (
        EXAMPLE_COST == 3
        and dovetail(EXAMPLE) == (3, 2, "")
        and stage_of(2, "", EXAMPLE[(2, "")]) == EXAMPLE_COST
        and all(
            not (j <= earlier and len(w) <= earlier and time <= earlier)
            for earlier in (1, 2)
            for (j, w), time in EXAMPLE.items()
        )
    )


# Prints:
#
#     least cost 3; D returns (3, 2, '')
#
@main
def show_the_exact_instance():
    """Print the least cost and the pair D returns on the example."""
    print(f"least cost {EXAMPLE_COST}; D returns {dovetail(EXAMPLE)}")
