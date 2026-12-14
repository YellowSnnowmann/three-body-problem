"""Leaf m2-g2660: an empty V_1 branch does not delay V_2's empty-witness accept.

Micro-obligation g2660, consumer T2-M07 under child T2 of LEAF_B.md.
Ledger entry: undefined.

Exact hypotheses: V_1 has no accepting key in the scan; V_2 accepts the empty
witness at t = 2; the acceptance table is {(2, ""): 2}; n = 3.

Exact conclusion: D returns (2, 2, "") at stage 2; the empty-V_1 branch does
not delay it.

Single step: stage 1 scans only j <= min(3, 1) = 1 with no key, so nothing
accepts; stage 2 scans j <= 2, w = "", sees t = 2 <= 2, returns.

Joins made by reading (no program checks them): none.  The whole claim is one
finite evaluation of the stage schedule on the exact table named above.  No
source is used, no float is used, and there is no sorry.
"""

from chemlean import *

# The setting named in the micro-obligation.
NVER = 3  # n = 3 verifiers
ALL_VERIFIERS = (1, 2, 3)
ALPHABET = ("0", "1")  # a code alphabet; the claim rests on no property of it
MAXLEN = 4  # more than enough: stages 1 and 2 scan witnesses of length <= 2


def strings_to(length):
    """Every code string of length at most `length`, grouped by length (shortlex order)."""
    by_length = [[""]]
    for _ in range(length):
        by_length.append([w + c for w in by_length[-1] for c in ALPHABET])
    out = []
    for group in by_length:
        out.extend(group)
    return out


WITS = tuple(strings_to(MAXLEN))


def scan_order(stage, verifiers=ALL_VERIFIERS, wits=WITS):
    """The pairs (j, w) D scans at stage `stage`, in order: j ascending, then the given order.

    D runs j = 1 .. min(n, stage), and for each j every witness w with |w| <= stage.
    With verifiers = 1 .. n this is exactly j <= min(n, stage); a subset of the
    indices keeps the same index rule j <= stage.
    """
    window = [w for w in wits if len(w) <= stage]
    return [(j, w) for j in verifiers if j <= stage for w in window]


def dovetail(acc, verifiers=ALL_VERIFIERS, wits=WITS, last_stage=MAXLEN):
    """D on the acceptance table `acc`: the first accepted pair in stage order, with its stage.

    A key (j, w) with value t means V_j accepts w after t steps at every stage s >= t.
    A missing key never accepts.  Returns None if no stage up to `last_stage` accepts.
    """
    for stage in range(1, last_stage + 1):
        for j, w in scan_order(stage, verifiers, wits):
            t = acc.get((j, w))
            if t is not None and t <= stage:
                return (stage, j, w)
    return None


def accepted_at(acc, stage, verifiers=ALL_VERIFIERS, wits=WITS):
    """The first pair (j, w) whose fuel test passes at `stage`, or None."""
    for j, w in scan_order(stage, verifiers, wits):
        t = acc.get((j, w))
        if t is not None and t <= stage:
            return (j, w)
    return None


# The exact acceptance table of the micro-obligation: the only key is (2, ""): 2.
ACC = {(2, ""): 2}


@theorem
def v1_has_no_accepting_key_in_the_scan():
    """V_1 is j = 1, and the table has no key with j = 1, so no V_1 key accepts."""
    return not any(j == 1 for (j, _w) in ACC)


@theorem
def stage_one_window_is_only_verifier_one():
    """min(3, 1) = 1: stage 1 scans j <= 1 only, and it does scan a nonempty window."""
    return min(NVER, 1) == 1 and bool(scan_order(1)) and all(j == 1 for j, _w in scan_order(1))


@theorem
def stage_one_accepts_nothing():
    """No pair scanned at stage 1 is a key of the table, so stage 1 does not return."""
    return accepted_at(ACC, 1) is None and all((j, w) not in ACC for j, w in scan_order(1))


@theorem
def stage_two_scans_verifier_two_and_the_empty_witness():
    """min(3, 2) = 2, and (2, "") is scanned at stage 2: j = 2 <= 2 and |""| = 0 <= 2."""
    return min(NVER, 2) == 2 and (2, "") in scan_order(2) and len("") == 0 and 2 <= 2


@theorem
def the_empty_witness_accepts_at_stage_two():
    """V_2 accepts "" after t = 2 steps, and the stage-2 fuel test 2 <= 2 passes."""
    return ACC[(2, "")] == 2 and ACC[(2, "")] <= 2


@theorem
def the_empty_witness_is_scanned_first_in_verifier_two():
    """Within the j = 2 block, shortlex reaches "" before any longer witness (its length is 0)."""
    block = [w for j, w in scan_order(2) if j == 2]
    return block[0] == "" and len(block[0]) == 0


@theorem
def no_stage_before_two_accepts():
    """The only stage before 2 is stage 1, and it accepts nothing."""
    return all(accepted_at(ACC, s) is None for s in range(1, 2)) and accepted_at(ACC, 2) == (2, "")


@theorem
def every_accepting_stage_accepts_only_the_same_pair():
    """At every scanned stage up to MAXLEN, the accepted pair, when there is one, is (2, "")."""
    return all(accepted_at(ACC, s) in (None, (2, "")) for s in range(1, MAXLEN + 1))


@theorem
def the_returned_stage_is_the_cost_index_of_the_key():
    """max(j, |w|, t) = max(2, 0, 2) = 2, and D's returned stage is that value."""
    return max(2, len(""), 2) == 2 and dovetail(ACC)[0] == 2


@theorem
def the_least_accepting_stage_is_two():
    """c = min over keys of max(j, |w|, t) = max(2, 0, 2) = 2, independent of the witness list."""
    return min(max(j, len(w), t) for (j, w), t in ACC.items()) == 2


@theorem
def the_output_is_the_same_for_any_witness_universe():
    """Any witness list containing "" gives the same pair at stage 2; extra or reordered strings
    do not matter."""
    universes = (
        ("",),
        ("", "0", "1"),
        strings_to(2),
        tuple(reversed(strings_to(2))),
        ("", "z" * 20, "z" * 5),
    )
    return all(dovetail(ACC, wits=wits) == (2, 2, "") for wits in universes)


@theorem
def the_empty_v1_branch_does_not_delay_the_return():
    """Scanning only V_2 gives the same output, so V_1's empty branch adds no delay."""
    return dovetail(ACC) == (2, 2, "") and dovetail(ACC, verifiers=(2,)) == (2, 2, "")


@theorem
def d_returns_two_two_empty_at_stage_two():
    """The exact conclusion: on the table {(2, ""): 2} with n = 3, D returns (2, 2, "")."""
    return dovetail(ACC) == (2, 2, "")


@main
def show_it():
    print("g2660 checked")
