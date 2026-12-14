# b7-f2-model-code-step: the exact floor of the bit restart

One micro-step of the model-to-code interface of F2. It is the smallest piece I found that is
exact arithmetic and not code: the bit restart `bits = bits * 3 // 2`. Program:
[b7-f2-model-code-step.chem.py](b7-f2-model-code-step.chem.py), 5 theorems, `--sorries` prints no
`to show:`.

**Verdict: the arithmetic is strictly closed; the join is not.** The exact quotient operation is
proved for every bit count at or above 2, with no `sorry`, no open reduction, and no float. The
one remaining read is the naming: that the Python name `bits` holds that integer at the three
assignment lines, that `//` is the floor, and that no other assignment intervenes. That read is
the same model-to-code gap B1 of [b6-focus-f-f2.md](b6-focus-f-f2.md) names; this leaf removes the
arithmetic content inside it and leaves exactly one line of reading. It does not close join E1,
and it does not weaken F2.

It also records a separate semantic mismatch found while reading: the C1 "common certificate
length" claim is false if "exact rationals" is literal. The witness fields `distance`, `speed`,
and `within` are bounded quantities, not exact rationals (section 5). The finite-length claim is
true; the exactness claim is not.

## 1. The micro-obligation

Let `b` be the whole number held by `bits` at a restart. The executed assignment is

```python
bits = bits * 3 // 2
```

at [any_start.chem.py](../any_start.chem.py) lines 178 and 266, and at
[settled_by.chem.py](../settled_by.chem.py) line 290. `_FIRST_BITS` is 160
(`settled_by.chem.py` line 119).

**Micro-step R1.** For every whole `b >= 2`, the new count `m = b * 3 // 2` satisfies `m > b` and
`m > 2`. The hypothesis `b >= 2` is inherited at every restart. Hence the bit sequence strictly
increases at every restart, and every later restart sees the same hypotheses.

This is the arithmetic that the restart needs. It is not the statement that the sequence is
unbounded, nor that the restarted solver finishes; those are the surrounding arguments.

## 2. The proof, and what is explicit

For a nonnegative whole `b`, division of `3 b` by 2 gives whole `m, r` with

```
3 b = 2 m + r,    0 <= r < 2.
```

`m` is the value of `b * 3 // 2`, and `r` is 0 when `b` is even and 1 when it is odd. In the
program the three unknowns are real numbers satisfying the same equation. The theorem is proved
for every real triple that meets the hypotheses, so it covers the whole-number case without an
integrality hypothesis:

- `the_floor_restart_grows`: from `b >= 2`, `0 <= r < 2`, `3 b = 2 m + r`, show `m > b`.
  Since `m - b = (b - r)/2` and `b >= 2 > r`, the difference is positive.
- `the_floor_restart_stays_above_two`: from `b >= 2` and `m > b`, show `m > 2`, so the hypothesis
  `b >= 2` is inherited by `m` and the induction continues.
- `the_first_bits_admit_the_floor_restart`: `160 >= 2`, so the first restart meets the hypothesis.
- `the_floor_restart_reaches_an_odd_bit_count`: running the exact update from 160 gives
  `240, 360, 540, 810, 1215`; the last is odd, so the odd case below is reachable.

**Explicit micro-hypotheses.**

1. `bits` is a nonnegative whole number at each restart.
2. Python `//` on nonnegative whole numbers is the floor of the exact quotient.
3. `_FIRST_BITS` is 160 and is not changed before the loop.
4. The only assignments to `bits` in these loops are the initial one and `bits * 3 // 2`.

**Hidden assumptions.** None beyond those four: the program's theorem is over reals, so no
integrality is smuggled in; the concrete runs use Python integers, exactly. The four are read from
the source, not proved. `m > 2` uses only the two displayed inequalities; it does not assume that
the step grows by a whole number.

## 3. The mismatch that this corrects

`b6-focus-f-f2.the_restart_by_three_halves_never_shrinks` states: given `bits > 0` and
`more >= 3 * bits / 2`, show `more > bits`. That is a true statement about the real-division
update, but it is **not** satisfied by the executed code at an odd bit count.

At `b = 1215`, the code gives `m = 1215 * 3 // 2 = 1822`, and `3 * 1215 = 2 * 1822 + 1`. The real
product is `3 * 1215 / 2 = 1822.5`, so `1822 >= 1822.5` is false.
`the_real_division_model_misses_the_code_at_an_odd_bit_count` checks this exactly, together with
`1822 > 1215`. So:

- the **hypothesis** of the b6 restart theorem fails for the code at odd bits;
- its **conclusion** (`m > b`) still holds, and R1 proves it from the exact floor.

Odd counts are reachable by five applications of the update from 160. This proves the update's
reachable values, not that any particular three-body run takes five `_Lost` restarts. The repair
does not weaken F2. F2 needs the bit count not to shrink under a restart; the exact floor
keeps it growing, and the corrected statement matches the code at every bit count `>= 2`. It
strengthens the model's coverage, because the real-division version omits the odd counts.

What the b6 docstring says in words ("the sequence strictly grows") is true of the code. What its
theorem's hypothesis says (`more >= 3 * bits / 2`) is not. The program's theorem is sound; it is
the transfer to the executed floored update that was not stated.

## 4. Is strict closure of this micro-step justified?

Separate the two layers.

- **Arithmetic: yes, strictly closed.** The exact quotient identity, one-step growth, inheritance
  of `b >= 2`, the starting value, and the reachable odd value are all checked by chemlean with no
  `sorry` and no open reduction. `--evidence` puts three of the five theorems on nothing but their
  own numbers; the other two rest only on their displayed `given` hypotheses.
- **Model-to-code naming: no, still a read.** The program does not prove that the Python token
  `bits * 3 // 2` denotes the equation `3 b = 2 m + r`, nor that `bits` is whole, nor that no
  other branch assigns it. Those are the four explicit micro-hypotheses of section 2. Chemlean has
  no rule for Python execution; adding one belongs in chemlean with its part in
  `certificates.py`, its tests, and an ADR (`CLAUDE.md`; b6 section 7, B1). One nuance: the
  reachability theorem runs the literal Python expression `bits * 3 // 2` on concrete integers, so
  for `160 -> ... -> 1215` the operation is checked by executing it, not read. The general transfer
  from the token to the equation for every `b >= 2` is the read.

So the honest status of R1 is: **arithmetic strict, one named read left**. It is not a strict
closure of any of F2's twelve joins. It is a strict closure of the arithmetic discrepancy inside
S3/E1, and it reduces the join's unproved content to four source-reading sentences instead of a
falsely matching real-division hypothesis. I do not claim more. A second reviewer should decide
whether the remaining read is acceptable or whether only a chemlean inadequacy rule closes it.

The neighboring floor `40 + bits // 16` (`settled_by.chem.py` line 223) is **not** covered here.
To transfer the real-division budget theorem to the floor one needs the quotient of `bits` by 16
to be a whole number, and chemlean has no whole-number predicate for an `unknown`. With integer
`bits >= 16 (depth - 40)`, `floor(bits / 16) >= depth - 40` is elementary, but it cannot be
written as a chemlean claim without encoding integrality. It remains a read. This is the boundary
of what the current language can close here.

## 5. Adjacent mismatch: the C1 "exact rationals" claim is false

This is outside R1 and is reported, not proved.

C1 of b6 says each F2 witness has "at most three exact fields"; a2's table line 180 states the
stronger "all exact rationals/indices; no limit object enters". Reading the code and running it on
exact starts:

- `_fate` ([any_start.chem.py](../any_start.chem.py) lines 181-192) builds a `thing` whose
  numeric fields come from `settled_by._distances`, `leaves_sooner`, and `never_this_near`.
- `distance` is `_length(...) = sqrt(square)`; `speed` is `sqrt(kept)` in
  [tree_escapes_sooner.chem.py](../tree_escapes_sooner.chem.py) line 116; `within` is `reach`,
  built from a `sqrt` length in [for_ever_parting.chem.py](../for_ever_parting.chem.py) lines
  177-206.
- `chemlean.units.Quantity` holds an inexact value as a ball `(middle, radius, exponent)` of three
  integers. The observed values on the repository's own starts are non-exact:

  | start | kind | field | observed value |
  | --- | --- | --- | --- |
  | `_visitor`, size `1/100` | `leaves` final | `speed` | inexact ball, exponent −192 |
  | `_visitor`, size `1/100` | `leaves` final | `within` | inexact ball, exponent −192 |
  | `_late`, size `3/10` | `hit` | `distance` | inexact ball, exponent −194 |
  | `_visitor` | `leaves` | `leaver` | whole number 2 |
  | `_visitor` | `leaves` | `time` | exact (ball radius 0) |

The certificate is still **finite**: a ball is three integers, so checking a witness is finitely
many exact comparisons. Independent review found a second bookkeeping error: `leaves` also carries
`time`, so it has four fields, not three. The correct C1 statement is therefore "at most four
fields, each an index, an exact quantity, or a three-integer ball". This does not affect F2's
theorem, whose hit bound is already stated as an upper bound, and whose escape witness needs only
`w > 0` and a `within` bound. It does affect the bookkeeping claim that a witness is a tuple of
exact numbers. The coordinator repaired the canonical b6 and a2/a3 wording and schemas.

## 6. Sources, with read status

**Read in this repo.**

- `three_bodies/leaves/b6-focus-f-f2.md` (all), `b6-focus-f-f2.chem.py` (all), and the three
  attempts `b6-focus-f-f2-a1.md`, `-a2.md`, `-a3.md` (join tables and the certificate section).
- `three_bodies/leaves/B-NONH-AUDIT.md` (the focused ranking, blocker 1, and the f-foundations
  residual index).
- `three_bodies/any_start.chem.py` lines 79-96, 146-246, 259-266.
- `three_bodies/settled_by.chem.py`: the top, `_FIRST_BITS` (119), `_no_nearer_than`, `_advance`
  (193-244), `_answer`, `settled_by` (276-290).
- `three_bodies/tree_escapes_sooner.chem.py`: `leaves_sooner` and `every_hold` (75-118).
- `three_bodies/for_ever_parting.chem.py`: `all_part`, `_seen`, `leaves_a_loose_pair`,
  `never_this_near` (92-206).
- `chemlean/docs/specs/language.md` (whole, for `unknown`, `given`, `show`, exact arithmetic, and
  the absence of a whole-number predicate on unknowns).
- `chemlean/src/chemlean/units.py` and `balls.py` (grep only) for the ball representation of an
  inexact `Quantity`, used in section 5.

**Quoted, not read.** None new. No paper is used; nothing here rests on one. The b6 sources'
papers are untouched.

**Float runs.** The type inspection in section 5 was a plain Python run of the repository's exact
functions. It is evidence for the type of a field, not a proof of any arithmetic. No float is used
in the program or in R1.

## 7. Checks run

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean            three_bodies/leaves/b7-f2-model-code-step.chem.py
uv run chemlean --sorries  three_bodies/leaves/b7-f2-model-code-step.chem.py
uv run chemlean --evidence three_bodies/leaves/b7-f2-model-code-step.chem.py
uv run ruff check          three_bodies/leaves/b7-f2-model-code-step.chem.py
uv run ruff format --check three_bodies/leaves/b7-f2-model-code-step.chem.py
```

Recorded:

- `chemlean`: the three print lines above `@main`, then
  `ok (5 theorems; resting 2 on assumptions)`. The two are the `given` hypotheses of
  `the_floor_restart_grows` and `the_floor_restart_stays_above_two`, not gaps.
- `--sorries`: the same `ok` line, **no `to show:`**.
- `--evidence`: `the_first_bits_admit_the_floor_restart`,
  `the_floor_restart_reaches_an_odd_bit_count`, and
  `the_real_division_model_misses_the_code_at_an_odd_bit_count` rest on nothing but their own
  numbers; the other two rest on their displayed `given`s.
- `ruff check`: All checks passed. `ruff format --check`: already formatted.

The proof agent wrote only `b7-f2-model-code-step.md` and `.chem.py`. Independent review confirmed
the arithmetic implication strict and the model-to-code join open; the coordinator then repaired
b6/a2/a3 and committed the round.
