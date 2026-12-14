"""Leaf m2-g3568: micro-obligation g3568 (T2-M06): the pair D returns is accepting.

Micro-obligation g3568, consumer T2-M06 under child T2 of LEAF_B.md. Ledger entry: undefined.
The row wording is T2-M06 in three_bodies/leaves/m1-extract-t2.md; that row routes the claim to
`returned_pair_is_accepted` in b4-t-termination-finite-validation-dovetail.chem.py. That file was
read for the row and the route name and is not a dependency: this program imports nothing from it.

Exact hypotheses:
  (1) a finite acceptance table acc, where acc[(j, w)] is the number of steps t_j(x, w) after
      which V_j accepts witness w, or infinity when it never accepts;
  (2) D returns out = (s, j, w) from acc, per T2-M04;
  (3) the return branch fires only when acc[(j, w)] = t <= s.
Exact conclusion:
  (j, w) lies in A = {(j, w) : t_j(x, w) < infinity}: the returned pair is accepting.

Single step: the return branch is entered only on t <= s, i.e. t < infinity; substitute into the
definition of A.

Encoding, disclosed because the language has no infinity. An entry is a pair (accepts, time).
accepts is True exactly when t_j(x, w) < infinity, and then time is t_j(x, w); accepts False is
t_j(x, w) = infinity and time is an unused placeholder. Thus A = {(j, w) : accepts of the entry},
and the return gate is `accepts and time <= s`, the obligation's `t <= s` with `t = infinity`
excluded. This is a representation of the obligation's own words, not an added hypothesis.

Joins made by reading (no program checks them): none beyond that encoding. The single logical
step, `(a and b) implies a`, is proved over the complete case space of the two booleans `a` and
`b`, where `a` is "the entry accepts" and `b` is "t <= s". No table, size, bound or scan order
enters it, so it is every case rather than a sample. The exhaustive tables below are supporting
evidence that the modelled D returns only through the gate; they are not the general proof.

No source was used. No float, no A06, no A15, no wave-integral composition, and no other leaf
enters. There is no sorry.
"""

from itertools import product

from chemlean import *

NVER = 2  # verifiers in the finite model
WITS = ("", "0")  # witnesses, shortlex; |""| = 0, |"0"| = 1
KEYS = tuple((j, w) for j in range(1, NVER + 1) for w in WITS)
STAGES = tuple(range(1, 7))  # more than any return stage below

# An entry (accepts, time). accepts False is t = infinity; time is then an unused placeholder.
NEVER = (False, 0)
STATES = (NEVER, (True, 1), (True, 2), (True, 3))


def all_tables():
    """Every acceptance table of the model: each key gets a state in STATES."""
    for row in product(STATES, repeat=len(KEYS)):
        yield dict(zip(KEYS, row, strict=True))


def accepting(acc):
    """A: the pairs whose acceptance time is finite, i.e. whose accepts flag is True."""
    return frozenset(key for key, (a, _t) in acc.items() if a)


def gate(acc, key, s):
    """The return-branch condition at (key, stage s): the pair accepts and t <= s."""
    a, t = acc[key]
    return a and t <= s


def dovetail(acc):
    """D: the first pair in stage order that passes the return gate, with its stage.

    None when no stage up to STAGES finds one; for these tables that is exactly an empty A.
    """
    for s in STAGES:
        for j in range(1, min(NVER, s) + 1):
            for w in sorted((w for w in WITS if len(w) <= s), key=lambda v: (len(v), v)):
                if gate(acc, (j, w), s):
                    return (s, j, w)
    return None


@theorem
def conjunction_elimination_is_every_truth_case():
    """The single step over its complete case space: (a and b) implies a, for all booleans.

    `a` is "the entry accepts" (t < infinity) and `b` is "t <= s". A Boolean has exactly two
    truth values and both are checked, so this covers every entry, every time and every stage,
    with no table and no bound. It is `t <= s, i.e. t < infinity, therefore the pair is in A`.
    """
    return all((not (a and b)) or a for a in (False, True) for b in (False, True))


@theorem
def an_infinite_entry_never_passes_the_gate():
    """An entry with accepts False (t = infinity) fails `t <= s` at every stage s."""
    for acc in all_tables():
        for key in KEYS:
            a, _t = acc[key]
            if a:
                continue
            if any(gate(acc, key, s) for s in STAGES):
                return False
    return True


@theorem
def the_gate_is_the_text_condition():
    """On every table, key and stage, the gate is exactly `accepts and time <= s`."""
    for acc in all_tables():
        for key in KEYS:
            for s in STAGES:
                a, t = acc[key]
                if gate(acc, key, s) != (a and t <= s):
                    return False
    return True


@theorem
def a_gated_pair_lies_in_A():
    """T2-M06 in the model: fire the gate at any table, key and stage and the pair is in A.

    Over all tables of the shape, every key and every stage. Membership in A is the accepts flag,
    and the gate conjoins it, so this is the substitution of the single step.
    """
    for acc in all_tables():
        for key in KEYS:
            for s in STAGES:
                if gate(acc, key, s) and key not in accepting(acc):
                    return False
    return True


@theorem
def every_return_satisfies_the_gate():
    """Whatever D returns, out = (s, j, w), satisfies the branch condition at (j, w), stage s.

    Over all tables of the shape. This is the antecedent (3) read off the modelled schedule.
    """
    for acc in all_tables():
        out = dovetail(acc)
        if out is None:
            continue
        s, j, w = out
        if not gate(acc, (j, w), s):
            return False
    return True


@theorem
def every_returned_pair_is_accepting():
    """T2-M06: for every table, if D returns out = (s, j, w) then (j, w) is in A.

    Over all tables of the shape, every stage and every scan position. The returned key is in
    A = accepting(acc), so the returned pair is accepting.
    """
    for acc in all_tables():
        out = dovetail(acc)
        if out is None:
            continue
        _s, j, w = out
        if (j, w) not in accepting(acc):
            return False
    return True


@theorem
def a_returned_pair_has_a_finite_time_below_its_stage():
    """If D returns (s, j, w), the entry accepts and its time is at most s: t < infinity."""
    for acc in all_tables():
        out = dovetail(acc)
        if out is None:
            continue
        s, j, w = out
        a, t = acc[(j, w)]
        if not (a and t <= s):
            return False
    return True


@theorem
def an_infinite_entry_is_never_returned():
    """A key whose acceptance time is infinity is never the pair D returns, on any table."""
    for acc in all_tables():
        out = dovetail(acc)
        if out is None:
            continue
        _s, j, w = out
        a, _t = acc[(j, w)]
        if not a:
            return False
    return True


@theorem
def a_table_with_an_infinite_and_a_finite_entry_returns_the_finite_one():
    """One concrete table: two infinite entries, two finite; D returns the earliest finite one.

    acc = {(1, ""): infinity, (1, "0"): 2, (2, ""): 1, (2, "0"): infinity}. Stage 1 has no pair
    through the gate; at stage 2, (1, "0") accepts after 2 <= 2 steps and is returned. It lies in
    A; neither infinite entry is returned.
    """
    acc = {
        (1, ""): NEVER,
        (1, "0"): (True, 2),
        (2, ""): (True, 1),
        (2, "0"): NEVER,
    }
    out = dovetail(acc)
    return (
        out == (2, 1, "0")
        and accepting(acc) == frozenset({(1, "0"), (2, "")})
        and (out[1], out[2]) in accepting(acc)
    )


# Prints:
#
#     g3568 checked
#
@main
def show_it():
    print("g3568 checked")
