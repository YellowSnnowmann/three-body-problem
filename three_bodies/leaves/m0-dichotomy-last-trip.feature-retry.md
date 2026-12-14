# Feature retry: m0-dichotomy-last-trip, with taylor-mvt and hits

Date: 2026-12-14. Target: `m0-dichotomy-last-trip.chem.py` and `m0-dichotomy-last-trip.md`.
Feature under test: the merged `increases` / `mean_value` / `taylor_bound` rules (ADR 38) and the
`hits` rule (ADR 41). Editable chemlean checkout: `/home/ubuntu/work/chemlean`, main at
`6f04e153299ade20f6e562c101820d66d7e436f7` (PR #125 `gap-taylor-mvt`, PR #127 `gap-finite-sets`).
This retry was run inside `worktrees/h-polar-leaves`.

**Status: BLOCKED. No sorry was removed. The leaf stays `proved-conditional`.** The two merged
features do not reach the original Rolle / strict-concavity / continuity step of this leaf. The
program is unchanged and still rests on `the_trip_facts`. There is no candidate strict result.

## What the original sorry stands for

The leaf's only sorry is `the_trip_facts` at
`three_bodies/leaves/m0-dichotomy-last-trip.chem.py:47`. Its text is:

> Rolle, strict concavity from R'' < 0, and that R is continuous across R = S1 (the nearest pair is
> unique for R >= S1 / 2): hand joins, not checked by a program here

The markdown splits this into the trip facts F1 to F4 (sections 2 and 3): a trip has at most one
turn (F1, strict concavity); a bounded trip ends at `S1` and, if both ends are interior, has a
turn (F2, Rolle plus continuity); an unbounded trip has no turn and `R` goes to infinity (F3);
and the opening leg (F4). `the_last_trip_dichotomy` waits on it.

## What was read

- Read here: chemlean `docs/specs/intervals.md`, `docs/specs/first-hits.md`,
  `docs/adr/0038-intervals-and-taylor-bounds.md`, `docs/adr/0041-first-hits.md`,
  `docs/specs/language.md` (the rules table and the every-case page), and the implementations
  `src/chemlean/intervals.py` (`increases`, `mean_value`, `taylor_bound`),
  `src/chemlean/prover.py` (`hits`, lines 3620 to 3755), `src/chemlean/certificates.py`
  (`_check_hits`, lines 1709 to 1790).
- The leaf's own markdown and program, in full. Its three-body sources were not re-read for this
  retry; nothing here rests on them.

## Why the taylor-mvt rules cannot state the step

`increases`, `mean_value`, and `taylor_bound` all require their function argument to be a
polynomial in unknowns (`_is_plain`) and the interval runner to be a free plain unknown
(`_runner`). They bound how such a polynomial changes as that one unknown runs between two ends.
They give no point (no `there exists c`), and ADR 38 says so: "It gives no point" and "It has no
strict form".

The leaf's `R` is not a polynomial in a free runner. It is one scalar `unknown("R at turn n", "m")`
in the program, and in the mathematics it is the nearest-pair distance `R(t)` defined implicitly
by the motion. The language has no function-valued unknown, so these rules can only read `R` as
constant in the runner. Two probes in `/tmp` (not part of the leaf) show the boundary:

```text
$ uv run chemlean /tmp/interval_probe2.chem.py
/tmp/interval_probe2.chem.py:11: error: theorem 'mean_value_cannot_say_the_distance_Rose' is false
EXIT=1
```

That probe asks `mean_value(R, by=u, start=a, end=b, lower=m)` with `m > 0` and `b > a`, i.e. that
`R` rose across the interval. It is false because `R` does not mention `u`, so the rule computes
`R(b) - R(a) = 0`. Setting `lower=0` instead makes a vacuous `0 <= 0` claim, which chemlean
accepts (`/tmp/interval_probe.chem.py: ok`), but it says nothing about a changing `R`. In short,
the new interval rules cannot express "`R` is C^2 and `R'' < 0` on the trip", so they cannot supply
either strict concavity or Rolle.

## Why `hits` cannot state the step

`hits` shows that a level which starts below zero and rises at least at a fixed positive rate
first comes to zero. Its checker (`_check_hits`) requires the level's computed change to be at
least `rising_by`, and ADR 41 states: "It says nothing about what happens after the hit."

One genuinely checked statement is available, and it was tried and accepted in `/tmp`:

```text
$ uv run chemlean /tmp/hit_proto.chem.py
/tmp/hit_proto.chem.py: ok (1 theorems; resting 1 on assumptions)
EXIT=0
```

That program is `with given(Rdot > 0, Rddot <= -c): return hits(-Rdot, [(Rdot, Rddot)], rising_by=c)`:
a strictly falling derivative that starts positive first reaches zero. It is a sufficient condition
for a turn in the special case where the derivative falls at a rate bounded away from zero.

It is not the leaf's step, and it cannot be substituted for it without bending the claim:

- It replaces the original hypotheses. Rolle uses `R(a) = R(b) = S1` with continuity; the probe
  uses `R'(a) > 0` and a constant `R'' <= -c < 0`. Adding those is a convenient antecedent.
- It shows existence of a first zero only. Strict concavity, "at most one turn" (F1), is a
  statement about not returning to zero after the hit, which `hits` explicitly does not make.
- The physical bound is `R'' <= -K / (2 R^2) < 0`, not a fixed constant. A constant `c > 0`
  exits only on a trip bounded above by some `S`, with `c = K / (2 S^2)`. Passing from the
  physical `R` and its derived `R'`, `R''` to the rate unknowns of the rule is a hand join the
  file does not contain.
- Continuity across `R = S1` is not a `hits` claim. `hits` shows its own level "has no jump" by
  requiring `level * level >= 0`; that is definedness, not continuity of an arbitrary `R`. The
  leaf's continuity rests on uniqueness of the nearest pair for `R >= S1 / 2`, a geometric join,
  which no rule here proves.

The other cases are the same. F2's turn comes from `R(a) = R(b)` through Rolle, not from a
monotone level. F3 applies the read sources `a_far_body_that_has_turned_back_comes_below_S1` and
`a_far_body_in_a_bounded_stretch_turns_back`, which are not polynomial identities. `lasts` could
carry a barrier once a fixed `R'' <= -c` is given, but there is still no rule that counts zeros of
a decreasing function, so "at most one turn" stays out of reach.

## The exact open step, unchanged

`three_bodies/leaves/m0-dichotomy-last-trip.chem.py:47`, theorem `the_trip_facts`, still a
`sorry`, still waiting for `the_last_trip_dichotomy`. Its statement and the leaf's hypotheses are
untouched. No count, parent, other leaf, chemlean file, or config was changed.

## What is missing, as a feature and as mathematics

1. **A calculus layer for an implicitly defined function.** chemlean has no function-valued
   unknown and no rule that a `C^2` function with `f'' < 0` on an interval is strictly concave,
   or that `f(a) = f(b)` with continuity gives a `c` with `f'(c) = 0`. The new interval rules are
   for an explicit polynomial in a free runner and give no point. Rolle and strict concavity for
   the physical `R(t)` need such a rule, with its part in `certificates.py`, its tests, and an ADR,
   as a chemlean PR.
2. **Monotone-zero counting.** A rule that a function with derivative bounded below by zero, or a
   strictly falling derivative, has at most one zero, and that says what happens after a hit.
   `hits` gives existence of a first zero and stops there; ADR 41 lists this as not done.
3. **Continuity of the nearest pair.** The continuity of `R` across `R = S1` comes from uniqueness
   of the nearest pair for `R >= S1 / 2`, a width-bound geometry join. Even a general continuity
   rule would not replace the uniqueness argument.

Until 1 and 2 exist, or the leaf is restated to accept the narrower falling-derivative statement
as a named lemma with its own hypotheses, the original step cannot be proved. Restating it is not
done here, because it would add antecedents to a universal claim.

## Exact commands and outputs on the unchanged target

Run from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

```text
$ uv run chemlean three_bodies/leaves/m0-dichotomy-last-trip.chem.py
three_bodies/leaves/m0-dichotomy-last-trip.chem.py: not finished (3 theorems; resting 2 on sorry, 2 on assumptions)
EXIT=0

$ uv run chemlean --sorries three_bodies/leaves/m0-dichotomy-last-trip.chem.py
three_bodies/leaves/m0-dichotomy-last-trip.chem.py: not finished (3 theorems; resting 2 on sorry, 2 on assumptions)
  three_bodies/leaves/m0-dichotomy-last-trip.chem.py:47: theorem 'the_trip_facts'
    to show: Rolle, strict concavity from R'' < 0, and that R is continuous across R = S1 (the nearest pair is unique for R >= S1 / 2): hand joins, not checked by a program here
    waiting for it: theorem 'the_last_trip_dichotomy'
EXIT=0

$ uv run chemlean --proofs /tmp/m0-dichotomy-last-trip-feature-proofs.json three_bodies/leaves/m0-dichotomy-last-trip.chem.py
three_bodies/leaves/m0-dichotomy-last-trip.chem.py: not finished (3 theorems; resting 2 on sorry, 2 on assumptions)
/tmp/m0-dichotomy-last-trip-feature-proofs.json: ok (1 theorems about every case, checked again)
EXIT=0
```

No float run is used. No source is quoted without being marked above.
