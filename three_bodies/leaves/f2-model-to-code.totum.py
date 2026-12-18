"""F2 model to code: the floor arithmetic of the restart model, and what is left of F2.

Leaf F2 of node F (`LEAF_B.md`; `ASSEMBLY-BLOCKER-TABLE.md`, row F2). Hand text:
`f2-model-to-code.md`. Until 2026-12-17 the tree's F2 leaf was one `sorry` with three parts: the
model-to-code reading of the executed search, first-event reachability, and "the general integer
and floor arithmetic of the restart model". This program checks the third part for every bit
count and every restart count, and keeps the first two as one narrower named `sorry`.

Checked here (every real number that meets the stated equations, so every whole number too):

  restart   `bits = bits * 3 // 2` with `bits >= 160` adds more than 79 bits, and after any
            number k of restarts from `_FIRST_BITS = 160` the count is at least 160 + 79 k
            (induction); b7's growth for every `bits >= 2` is called as well
  budget    the halving limit `40 + bits // 16` of `settled_by._advance` passes any depth once
            `bits >= 16 (depth - 39)`, with the floor written as `bits = 16 q + r`, `0 <= r < 16`
  together  some number of restarts lets the floored limit pass any asked depth

Joined by reading, and checked by no program:

  J1  The floors are the code's: `bits * 3 // 2` (any_start.totum.py lines 178 and 266,
      settled_by.totum.py line 290) is the `more` of `3 bits = 2 more + rem`, `0 <= rem < 2`;
      `run.bits // 16` (settled_by.totum.py line 223) is the `q` of `bits = 16 q + r`,
      `0 <= r < 16`; Python's `//` on whole numbers at least 0 is the floor (b7's reads).
  J2  The run's bit count is `max(bits, _ell._LEAST)`, which is at least `bits`, and
      `_FIRST_BITS = 160` (settled_by.totum.py line 119); no other line changes `bits`.
  J3  The remaining `sorry` (`the_executed_search_is_the_checked_formula`) is what the old F2
      leaf said less its arithmetic part; nothing in it is shown here.

No float is used. The floor equations are stated for real numbers, so no whole-number rule is
needed (totum 0.6.0's prover writes none).
"""

from totum import *

_b7 = use("b7-f2-model-code-step")


@theorem
def a_restart_from_160_bits_or_more_adds_more_than_79():
    """`3 b = 2 m + r`, `0 <= r < 2`, `b >= 160` give `m > b + 79`.

    `m` is `b * 3 // 2` for a whole `b` (join J1). `m - b = (b - r) / 2 > (160 - 2) / 2 = 79`.
    """
    bits, more, rem = (unknown(n) for n in ("bits", "more bits", "remainder"))
    with given(bits >= 160, rem >= 0, rem < 2, 3 * bits == 2 * more + rem):
        return show(more > bits + 79)


@theorem
def after_any_number_of_restarts_the_bits_are_at_least_160_plus_79_k():
    """From `_FIRST_BITS = 160`, k restarts `bits = bits * 3 // 2` leave at least 160 + 79 k bits.

    Induction on the number of restarts k: each step is `3 b = 2 b' + r` with a new `r` in
    [0, 2), so `b' = (3 b - r) / 2`. So the count is not bounded: some number of restarts passes
    any bound, and the bits that `settled_by_proof.enough_bits_keep_every_error_below_any_margin`
    asks for are reached.
    """
    k, bits, rem = unknown("k"), unknown("bits"), unknown("remainder")
    return repeats(
        [(k, k + 1), (bits, (3 * bits - rem) / 2)],
        start=[(k, 0), (bits, 160)],
        keeps=[k >= 0, bits >= 160 + 79 * k],
        new=[rem],
        each=[rem >= 0, rem < 2],
    )


@theorem
def the_floored_halving_limit_passes_any_depth():
    """`bits = 16 q + r`, `0 <= r < 16` and `bits >= 16 (depth - 39)` give `40 + q > depth`.

    `q` is `bits // 16` for a whole `bits` (join J1), so `settled_by._advance`, which gives up
    after `40 + bits // 16` halvings, allows any asked depth once the bits pass 16 (depth - 39).
    `16 q = bits - r > bits - 16 >= 16 (depth - 40)`. This is the floor form of
    `b6-focus-f-f2.the_halving_budget_grows_with_the_bits`, which used `bits / 16`.
    """
    bits, q, r, depth = (unknown(n) for n in ("bits", "q", "r", "depth"))
    with given(bits == 16 * q + r, r >= 0, r < 16, bits >= 16 * (depth - 39)):
        return show(40 + q > depth)


@theorem
def enough_restarts_let_the_floored_limit_pass_any_depth():
    """After k restarts with `160 + 79 k >= 16 (depth - 39)`, the floored limit passes `depth`.

    The run's count `run_bits = max(bits, 64)` is at least `bits` (join J2), `bits` is at least
    160 + 79 k by the induction above, and `run_bits = 16 q + r`, `0 <= r < 16`.
    """
    k, bits, run_bits = unknown("k"), unknown("bits"), unknown("run bits")
    q, r, depth = unknown("q"), unknown("r"), unknown("depth")
    with given(
        k >= 0,
        bits >= 160 + 79 * k,
        run_bits >= bits,
        160 + 79 * k >= 16 * (depth - 39),
        run_bits == 16 * q + r,
        r >= 0,
        r < 16,
        example=[k == 0, bits == 160, run_bits == 160, q == 10, r == 0, depth == 40],
    ):
        return show(40 + q > depth)


@theorem
def the_floor_arithmetic_of_the_restart_model():
    """The integer and floor arithmetic of the restart model, for every bit and restart count.

    The bit restart grows for every `bits >= 2` (b7) and by more than 79 from 160 on; any number
    of restarts leaves at least 160 + 79 k bits; and the floored halving limit passes any depth
    after enough restarts.
    """
    return (
        _b7.the_floor_restart_grows()
        and _b7.the_floor_restart_stays_above_two()
        and a_restart_from_160_bits_or_more_adds_more_than_79()
        and after_any_number_of_restarts_the_bits_are_at_least_160_plus_79_k()
        and the_floored_halving_limit_passes_any_depth()
        and enough_restarts_let_the_floored_limit_pass_any_depth()
    )


@theorem
def the_executed_search_is_the_checked_formula():
    """What is left of F2: the model-to-code reading and first-event reachability.

    The executed HIT/ESC search is `any_start.what_happens_to` with no time, which walks by
    `settled_by._walk` and `_advance` and names a leaver by `_one_that_leaves`. That it runs the
    checked formulas and returns the checked witness is twelve code joins (S1-S4, C1-C2, N1-N3,
    V1, E1-E2 of `b6-focus-f-f2.md` section 7): which Python object is passed, and what a Python
    body computes. totum has no rule for that (its `every-case-trust.md`: `joined` does not know
    that a program computes the formulas in a theorem). First-event reachability, that the
    halving walk reaches a sub-step whose end reports the first time a gap reaches d, is the hand
    proof of `b6-focus-f-f2.md` section 4 (B3); it needs a first time of a continuous gap, which
    totum 0.6.0 cannot state. b4-s2-tail-b4-analytic-total-s2-and-parent-assembly calls it too.
    """
    return sorry(
        "F2: certify that the executed HIT/ESC search (any_start.what_happens_to with "
        "settled_by._walk, _advance and _one_that_leaves) is the checked formula and returns the "
        "checked witness, the twelve code joins S1-S4, C1-C2, N1-N3, V1, E1-E2 of "
        "b6-focus-f-f2.md section 7; and prove first-event reachability, that the halving walk "
        "reaches a sub-step whose end reports the first time a gap reaches d (b6 section 4, by "
        "hand). Blocked on the totum features program-formula and events-happen; the integer "
        "and floor arithmetic of the restart model is checked in this program"
    )
