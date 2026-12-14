"""Leaf m2-g3919: the dovetail halts with an accepted pair exactly when A is nonempty.

Micro-obligation g3919, for consumer T-M10 ("the dovetail is a semidecision, not a
decision") of child T under parent D, in the mechanical micro-ledger m1-extract-t.md.

Exact hypotheses, exactly those of the micro-implication:
  - A = {(j, w) : t_j(x, w) < infinity} is the same finite set, as in T-M07;
  - each stage of D terminates, as in T-M07.

Exact conclusion:
  D halts with an accepted pair iff A is nonempty;
  if A is empty, D halts at no stage.

Single step, the one in the row:
  if A is nonempty, T-M09 gives a stage c; at that stage a pair of A is scanned,
  run long enough, and accepted, so D halts there or earlier.  If A is empty,
  T-M08 lets no stage find a pair; every stage ends, so D passes through all of
  them and halts at no stage.

JOINS MADE BY READING: none.  "A is nonempty" means that it has a member, and "a
pair is found at a stage" means that its three tests hold; both are the definitions
of the words, not extra facts.  No source is used, no float is used, no A06/A15
step is used, and this file does not lean on another leaf: the fuel test, the cost
stage and the finite table are all restated and checked here.

The arithmetic is checked for every case, in unknowns: the fuel test is the single
comparison max(j, |w|, t) <= s, an accepting pair passes it at its own cost stage,
and a pair whose index, length or time is past the stage is not passed.  The
schedule of D itself is checked exhaustively over a family of finite tables (the
model of the same finite A), for every stage up to and past the point where the
scanned window stops growing.
"""

from itertools import product

from chemlean import *

# ---------------------------------------------------------------- the fuel test
#
# A pair has a verifier index j >= 1, a witness code length wl >= 0 and an
# acceptance time t >= 1.  These are the types of the three numbers, not extra
# hypotheses: they say what an index, a length and a time are.  A stage is s >= 1.
j = unknown("j")
wl = unknown("wl")
t = unknown("t")
s = unknown("s")
c = unknown("c")


@theorem
def the_test_is_the_single_max_comparison():
    """If max(j, wl, t) <= s then j <= s, wl <= s and t <= s: a maximum is at least each member."""
    with given(max(j, wl, t) <= s):
        a = show(j <= s)
        b = show(wl <= s)
        d = show(t <= s)
        return a and b and d


@theorem
def the_three_inequalities_pass_the_test():
    """If j <= s, wl <= s and t <= s then max(j, wl, t) <= s: each member is at most s."""
    with given(j <= s, wl <= s, t <= s):
        return show(max(j, wl, t) <= s)


@theorem
def an_accepting_pair_passes_the_test_at_its_own_cost():
    """An accepting pair is scanned and run long enough at the stage max(j, wl, t).

    The cost stage is at least the index, the length and the time, and at least 1,
    so each of the three tests holds there.
    """
    with given(j >= 1, wl >= 0, t >= 1):
        cost = max(j, wl, t)
        a = show(cost >= j)
        b = show(cost >= wl)
        d = show(cost >= t)
        e = show(cost >= 1)
        return a and b and d and e


@theorem
def a_stage_after_the_cost_also_passes_the_test():
    """Once the three tests hold at a stage c, they hold at every stage s >= c."""
    with given(j <= c, wl <= c, t <= c, s >= c):
        a = show(j <= s)
        b = show(wl <= s)
        d = show(t <= s)
        return a and b and d


@theorem
def a_pair_is_not_passed_before_its_index():
    """If j > s the pair is not scanned at stage s: max(j, wl, t) > s."""
    with given(j > s):
        return show(max(j, wl, t) > s)


@theorem
def a_pair_is_not_passed_before_its_length():
    """If wl > s the witness is not yet listed at stage s: max(j, wl, t) > s."""
    with given(wl > s):
        return show(max(j, wl, t) > s)


@theorem
def a_pair_is_not_passed_before_its_time():
    """If t > s the run is cut off before acceptance: max(j, wl, t) > s."""
    with given(t > s):
        return show(max(j, wl, t) > s)


# ------------------------------------------------------------- the finite model
#
# The schedule of D on a finite acceptance table.  A table gives a time in
# TIMES \ {None} to finitely many keys (j, w), and "None" (equivalently a missing
# key) means the pair never accepts.  Several shapes are checked: the index can be
# past the witness lengths, the witness length can be past the number of verifiers,
# and the time can be past both.
SHAPES = (
    (3, ("", "0", "00"), (None, 1, 2, 3)),
    (2, ("", "0", "00", "000"), (None, 1, 2, 3)),
    (4, ("",), (None, 2, 3, 5)),
)


def keys_of(nver, wits):
    """The finitely many keys of a table of this shape."""
    return [(j, w) for j in range(1, nver + 1) for w in wits]


def all_tables(nver, wits, times):
    """Every acceptance table of this shape: each key gets a time, or None (never accepts)."""
    keys = keys_of(nver, wits)
    for row in product(times, repeat=len(keys)):
        yield {k: value for k, value in zip(keys, row, strict=False) if value is not None}


def scan_pairs(stage, nver, wits):
    """The pairs scanned at a stage: j <= min(nver, stage) and |w| <= stage, in scan order."""
    return [
        (j, w)
        for j in range(1, min(nver, stage) + 1)
        for w in sorted((w for w in wits if len(w) <= stage), key=lambda v: (len(v), v))
    ]


def halt_limit(nver, wits, times):
    """A stage past every possible cost: at or beyond it the scanned window is saturated."""
    finest = max(value for value in times if value is not None)
    return max(nver, max(len(w) for w in wits), finest) + 2


def finds_at(acc, stage, nver, wits):
    """The accepted pairs the stage passes: scanned, and accepted within stage steps."""
    found = []
    for j, w in scan_pairs(stage, nver, wits):
        tempo = acc.get((j, w))
        if tempo is not None and tempo <= stage:
            found.append((j, w))
    return found


def dovetail(acc, nver, wits, limit):
    """The first stage that passes a pair, with that pair; None if no stage up to limit does."""
    for stage in range(1, limit + 1):
        found = finds_at(acc, stage, nver, wits)
        if found:
            return (stage, found[0][0], found[0][1])
    return None


@theorem
def each_stage_scans_a_finite_window():
    """Stage s scans finitely many pairs and runs each for at most s steps, so the stage ends.

    This is T-M07 on the model: a stage tests exactly the pairs with j <= min(nver, s)
    and |w| <= s, a finite set of size min(nver, s) times the number of listed witnesses.
    """
    for nver, wits, times in SHAPES:
        for stage in range(1, halt_limit(nver, wits, times) + 1):
            scanned = scan_pairs(stage, nver, wits)
            listed = sum(1 for w in wits if len(w) <= stage)
            if len(scanned) != min(nver, stage) * listed:
                return False
    return True


@theorem
def stage_finds_exactly_the_keys_whose_cost_is_reached():
    """A key is found at stage s exactly when max(j, |w|, t_jw) <= s.

    This is T-M08 on the model: the scan window (index and length) and the fuel test
    (time) are the three inequalities, and their conjunction is max <= s.
    """
    for nver, wits, times in SHAPES:
        limit = halt_limit(nver, wits, times)
        for acc in all_tables(nver, wits, times):
            for stage in range(1, limit + 1):
                found = set(finds_at(acc, stage, nver, wits))
                expected = {
                    (j, w) for (j, w), tempo in acc.items() if max(j, len(w), tempo) <= stage
                }
                if found != expected:
                    return False
    return True


@theorem
def d_halts_with_a_pair_iff_a_is_nonempty():
    """The row g3919 on the finite model: D halts with a pair iff A is nonempty.

    A is the set of keys with a finite time, so "A nonempty" is "the table is not
    empty".  For every table of every checked shape, D returns an accepted pair
    exactly when the table has a key, and returns None when it has none.  When the
    table is empty, no stage passes a pair, so the second sentence of the conclusion
    holds too.
    """
    for nver, wits, times in SHAPES:
        limit = halt_limit(nver, wits, times)
        for acc in all_tables(nver, wits, times):
            out = dovetail(acc, nver, wits, limit)
            if (out is None) != (len(acc) == 0):
                return False
            if len(acc) == 0:
                for stage in range(1, 3 * limit + 1):
                    if finds_at(acc, stage, nver, wits) != []:
                        return False
    return True


@theorem
def a_returned_pair_is_accepted():
    """Whatever D returns is an accepted pair, so a halting D witnesses that A is nonempty."""
    for nver, wits, times in SHAPES:
        limit = halt_limit(nver, wits, times)
        for acc in all_tables(nver, wits, times):
            out = dovetail(acc, nver, wits, limit)
            if out is not None and (out[1], out[2]) not in acc:
                return False
    return True


@theorem
def a_nonempty_table_halts_by_the_cost_of_any_accepting_pair():
    """If the table has an accepting pair, D halts no later than that pair's cost stage.

    This is the nonempty half of the single step (T-M09): pick any (j, w, t) in A;
    stage max(j, |w|, t) already passes it, so D halts there or earlier.
    """
    for nver, wits, times in SHAPES:
        limit = halt_limit(nver, wits, times)
        for acc in all_tables(nver, wits, times):
            out = dovetail(acc, nver, wits, limit)
            for (j, w), tempo in acc.items():
                if out is None or out[0] > max(j, len(w), tempo):
                    return False
    return True


@theorem
def an_empty_table_is_found_at_no_stage():
    """If A is empty, no stage passes any pair (T-M08): every stage is scanned and returns nothing."""
    for nver, wits, times in SHAPES:
        limit = halt_limit(nver, wits, times)
        for stage in range(1, 3 * limit + 1):
            if finds_at({}, stage, nver, wits) != []:
                return False
    return True


@theorem
def the_window_and_the_found_set_stop_changing_at_the_limit():
    """Past the limit the scan window is saturated, so later stages pass the same pairs.

    From stage halt_limit on, min(nver, stage) = nver and every listed witness has
    |w| <= stage; every finite time is at most the limit.  So for s at or beyond the
    limit the found set equals the one at the limit.  Then, if the table is empty, no
    stage anywhere passes a pair, not only those up to the limit.
    """
    for nver, wits, times in SHAPES:
        limit = halt_limit(nver, wits, times)
        for stage in range(limit, 3 * limit + 1):
            if scan_pairs(stage, nver, wits) != scan_pairs(limit, nver, wits):
                return False
        for acc in all_tables(nver, wits, times):
            if finds_at(acc, limit, nver, wits) != finds_at(acc, limit + 1, nver, wits):
                return False
    return True
