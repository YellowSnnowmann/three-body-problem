# f2-model-to-code: what is left of F2

Leaf F2 of node F of [LEAF_B.md](../../LEAF_B.md). Program:
[f2-model-to-code.totum.py](f2-model-to-code.totum.py), 6 theorems, 1 named `sorry`.

## What the old leaf said

Until 2026-12-17 the tree's leaf `leaf_f2_model_to_code` was one `sorry` with three parts
([ASSEMBLY-BLOCKER-TABLE.md](ASSEMBLY-BLOCKER-TABLE.md), row F2;
[f2-strict-assembly.md](f2-strict-assembly.md); [b6-focus-f-f2.md](b6-focus-f-f2.md) section 7):

1. **Model to code.** The executed search `any_start.what_happens_to(rows, d)`, with no time,
   runs the formulas that [b4-f-foundations-three-kinds-and-search-joins](b4-f-foundations-three-kinds-and-search-joins.md)
   and [b6-focus-f-f2](b6-focus-f-f2.md) check, and returns their witness. These are twelve
   code joins (S1-S4, C1-C2, N1-N3, V1, E1-E2): which Python object is passed, and what a Python
   body computes. No mathematics is missing in them; totum has no rule that reads a program
   (`every-case-trust.md`: `joined` does not know that a program computes the formulas in a
   theorem).
2. **First-event reachability.** The halving walk reaches a sub-step whose end reports the first
   time a gap reaches `d` (b6 section 4, B3, a hand proof by continuity). totum 0.6.0 cannot
   state the first time of a continuous gap: `hits` needs a level that rises at a fixed rate.
3. **Integer and floor arithmetic of the restart model.** The two floors of the restart model,
   `bits = bits * 3 // 2` and the halving limit `40 + bits // 16`, for every bit count.

## What is checked now

Part 3, for every real number that meets the floor equations, so for every whole number:

| Theorem | Claim |
| --- | --- |
| b7 `the_floor_restart_grows`, `the_floor_restart_stays_above_two` | `3 b = 2 m + r`, `0 <= r < 2`, `b >= 2` give `m > b > 2` |
| `a_restart_from_160_bits_or_more_adds_more_than_79` | the same with `b >= 160` gives `m > b + 79` |
| `after_any_number_of_restarts_the_bits_are_at_least_160_plus_79_k` | induction (`repeats`): k restarts from 160 leave at least `160 + 79 k` bits |
| `the_floored_halving_limit_passes_any_depth` | `bits = 16 q + r`, `0 <= r < 16`, `bits >= 16 (depth - 39)` give `40 + q > depth` |
| `enough_restarts_let_the_floored_limit_pass_any_depth` | k restarts with `160 + 79 k >= 16 (depth - 39)` make the floored limit pass `depth` |

So the bit count is not bounded, and the floored halving limit passes any depth that the walk
needs. b6's `the_halving_budget_grows_with_the_bits` used `bits / 16`. Its note that this "only
makes the requirement larger" is the wrong way round: `bits // 16 <= bits / 16`. With whole
numbers its conclusion still holds; here the floor is stated, and no whole-number rule is used.

Parts 1 and 2 stay open as one named `sorry`, `the_executed_search_is_the_checked_formula`, with
the same words as the old leaf less part 3. The count of open steps is unchanged (1 -> 1); the
step is narrower.

## Joins by reading

- **J1.** The floors are the code's: `bits * 3 // 2` (any_start.totum.py lines 178 and 266,
  settled_by.totum.py line 290) is the `m` of `3 b = 2 m + r`, `0 <= r < 2`; `run.bits // 16`
  (settled_by.totum.py line 223) is the `q` of `bits = 16 q + r`, `0 <= r < 16`. Python's `//`
  on whole numbers at least 0 is the floor (b7's reads).
- **J2.** The run's bit count is `max(bits, _ell._LEAST)`, at least `bits`;
  `_FIRST_BITS = 160` (settled_by.totum.py line 119); no other line changes `bits`.
- **J3.** The remaining `sorry` is the old leaf's text less part 3.

## What would close F2

Part 1 is a reading of code, not mathematics. If a reader accepts the twelve joins as joins by
reading (node F2's docstring already reads "that the three kinds and the search joins of the leaf
are the tests that `any_start` runs"), part 2 is what is left: a first time for a continuous gap,
and the walk's halving near it. That needs the `events-happen` feature, or a proof of the walk's
reachability that avoids a first time.

## Checks

`totum --sorries` (0.6.0 and main): `not finished (6 theorems; resting 1 on sorry, 5 on
assumptions)`, listing only `the_executed_search_is_the_checked_formula`. `--proofs`: the 4 new
claims about every case are checked again. Under one second.
