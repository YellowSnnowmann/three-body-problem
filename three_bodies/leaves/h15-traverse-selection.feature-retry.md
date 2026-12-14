# h15-traverse-selection: feature retry with `hits`

**Target.** `three_bodies/leaves/h15-traverse-selection.chem.py`, theorem
`traverse_exists_from_intermediate_values` (line 213), and
[its markdown](h15-traverse-selection.md) section 3.

**chemlean.** Editable checkout at commit `6f04e153` ("Merge pull request
#127 from tinyhumansai/gap-finite-sets"), read with `hits` from ADR 41
and `docs/specs/first-hits.md`, and the mean value and Taylor rules of
ADR 38.

**Scope tried.** The original claim, over the full stated interval
`[a, S]`, with every original hypothesis and conclusion:

> g continuous on `[a, S]`, `l < u`, `g(a) > u`, `g(S) <= l`;
> there are `a < t1 < t2 <= S` with `g(t1) = u`, `g(t2) = l`, and
> `l < g(t) < u` on `(t1, t2)`.

**Outcome: BLOCKED. The `sorry` stays.** No claim was weakened and no
antecedent was added.

## What `hits` shows, and what it needs

`hits(level, rates, rising_by=c, clock=t, deadline=T, throughout=[...])`
shows the first moment at which `level` is not below zero, on three
proofs (ADR 41, `first-hits.md`):

1. `c > 0`;
2. at every moment while `level < 0`, the rate of `level` is at least
   `c`;
3. `level` has a value at every moment, also where it is not below zero.

It reports one moment and one claim, `level == 0` (plus the clock
deadline). It does not report two moments, a strict interior, or a
crossing of a level that is only continuous. `throughout` is assumed, not
shown.

The lemma needs a first time at or below `l` and a last earlier time at
or above `u`, from continuity alone. Those are the two least and
greatest elements of closed bounded sets, which the language cannot
state.

## The exact attempt and its refusal

The natural level for the traverse of `f` in section 4 is `d - f`. With
the rate bound `|f'| = |w| <= cap` that the file has, the attempt is:

```python
from chemlean import *

f, w, t, d = unknown("f"), unknown("w"), unknown("t"), unknown("d")
cap = unknown("cap", above=0)


@theorem
def first_crossing_with_only_the_speed_bound():
    return hits(d - f, [(f, w), (t, 1)], rising_by=cap, throughout=[w >= -cap, w <= cap])
```

Run from the worktree:

    uv run chemlean /tmp/h15-attempt/attempt.chem.py

Output:

    /tmp/h15-attempt/attempt.chem.py:11: error: '- f + d' may rise more slowly than 'cap': its change is - w

The same call passes only if the file assumes the missing sign,
`throughout=[w <= -cap]`. That antecedent is not in the original claim:
the original has continuity, and the application has only
`|df/dt| <= cap` from `f_falls_no_faster_than_its_rate_cap`. Adding the
sign would be a convenient antecedent, so it is refused.

## Why no level closes it

For a motion with `|w| <= cap`, the rate of any formula built from `f`
and the clock is linear in `w` with coefficients that do not depend on
`w`. Over `w` in `[-cap, cap]` that rate has no positive lower bound
unless the coefficient of `w` is zero, and then the formula does not
contain `f` and cannot detect the crossing of `d`. So no `hits` level,
and no `rising_by`, can express the first crossing of `f` from the sign
information the original claim provides. The clock alone only gives times,
not the values of `f`.

The generic form has a second, independent block: chemlean has no way to
state that `g` is continuous on an interval, or to name a final time `S`
with `g(S) <= l`, or to return a pair `t1 < t2`. `integrals.md` says the
language cannot state continuity on a whole interval, and
`language.md` line 495 says `increases`, `mean_value` and `taylor_bound`
are for polynomials, give no point, and have no strict form. `hits`
gives one point, not two, and needs a signed rate that the lemma does
not have.

## Missing feature or mathematics

A first/last-crossing rule, or the intermediate value theorem as a
statement about a continuous level:

- from `level` continuous on `[a, S]` (or differentiable with a value),
  `level(a) > 0` and `level(S) <= 0`, return the first `t2` with
  `level(t2) = 0` and the last earlier `t1` with `level(t1) >= u`, with
  `l < level < u` on `(t1, t2)`, and no fixed positive `rising_by`.

This is the `events-happen` gap of `CHEMLEAN-GAP-MAP.md` in its IVT
form. ADR 41 deliberately does not cover it: it decides against a level
whose rise goes to zero, and against a jump, and says nothing of a
second endpoint. A follow-up chemlean PR would need the statement, its
`certificates.py` check, tests and an ADR before any `sorry` here can be
removed. No hand proof counts.

## Checks (recorded verbatim)

From `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h15-traverse-selection.chem.py
    three_bodies/leaves/h15-traverse-selection.chem.py: not finished (16 theorems; resting 1 on sorry, 15 on assumptions)

    uv run chemlean --sorries three_bodies/leaves/h15-traverse-selection.chem.py
    three_bodies/leaves/h15-traverse-selection.chem.py: not finished (16 theorems; resting 1 on sorry, 15 on assumptions)
      three_bodies/leaves/h15-traverse-selection.chem.py:213: theorem 'traverse_exists_from_intermediate_values'
        to show: least and greatest elements of closed bounded sets of reals (completeness), for the first time g <= l and the last earlier time g >= u; proved by hand in h15 section 3

    uv run chemlean --proofs /tmp/h15-traverse-selection-feature-proofs.json three_bodies/leaves/h15-traverse-selection.chem.py
    three_bodies/leaves/h15-traverse-selection.chem.py: not finished (16 theorems; resting 1 on sorry, 15 on assumptions)
    /tmp/h15-traverse-selection-feature-proofs.json: ok (15 theorems about every case, checked again)

Counts unchanged: 16 theorems, 15 resting on assumptions, 1 on `sorry`.
No other file, count, parent, leaf or config was changed.

**Status: CANDIDATE STRICT does not apply.** The result is blocked, not a
candidate proof, pending the chemlean feature above.
