# K7-I06a independent recheck at totum 6f04e153

Date: 2026-12-14.

Scope: only `three_bodies/leaves/h5-mech-k7-i06a.totum.py`, independently rechecked against
editable totum `6f04e153299ade20f6e562c101820d66d7e436f7` (`Merge pull request #127
from tinyhumansai/gap-finite-sets`). `pyproject.toml` resolves the editable checkout to
`/home/ubuntu/work/totum`, whose `HEAD` was that exact commit. The proof source was not
edited. Its SHA-256 was
`3b048010538d072f685cea8ca35d5c3e7aef2eb1ac929714fc115be847a935f9`, and it matched the
worktree's `HEAD` before the checks.

I read the leaf, its earlier `h5-mech-k7-i06a.strict-review.md`, the current totum language
specification, and the source changes from the previously reviewed `0269143d` to `6f04e153`
around integral certificates, exact waves, and rates. The later changes are additive around
least/floor and other rules; the wave-integral construction and exact whole-turn evaluation
used by this leaf were not weakened.

## Required checks

All three commands were run fresh from the `h-polar-leaves` worktree on that exact file.

```text
uv run totum three_bodies/leaves/h5-mech-k7-i06a.totum.py
  h5-mech-k7-i06a: derivative identity and full-turn integral checked
  three_bodies/leaves/h5-mech-k7-i06a.totum.py: ok (10 theorems; resting 4 on assumptions)

uv run totum --sorries three_bodies/leaves/h5-mech-k7-i06a.totum.py
  h5-mech-k7-i06a: derivative identity and full-turn integral checked
  three_bodies/leaves/h5-mech-k7-i06a.totum.py: ok (10 theorems; resting 4 on assumptions)
  No sorry entry was listed.

uv run totum --proofs /tmp/h5-mech-k7-i06a-6f04e153-proofs.json three_bodies/leaves/h5-mech-k7-i06a.totum.py
  h5-mech-k7-i06a: derivative identity and full-turn integral checked
  three_bodies/leaves/h5-mech-k7-i06a.totum.py: ok (10 theorems; resting 4 on assumptions)
  /tmp/h5-mech-k7-i06a-6f04e153-proofs.json: ok (10 theorems about every case, checked again)
```

Actual counts:

| Measure | Count |
| --- | ---: |
| Theorems | 10 |
| Theorems resting on stated `given` assumptions | 4 |
| Sorries | 0 |
| Exported proof-file theorems rechecked about every case | 10 |
| Statements in the proof file | 11 |
| Conditional statements in the proof file | 4 |
| Integral atoms | 2 |

There are 11 statements because `endpoint_sine_is_zero_at_whole_turns` contains two conjuncts.
The proof JSON contains no `sorry` token. The four assumptions are the explicit hypotheses of
the four conditional elementary lemmas, not sorries or new axioms. In particular, the two
integral theorems have empty `given` lists in the exported proof file.

## Verdict

The prior exact micro-leaf status remains warranted: **`strict_closed = true`** and
**`classification = closed-exactly`**. The disclosed `whole_turn(1)` versus literal `2 * pi`
representation limit remains a representation limit, not a new proof dependency. Nothing in
this recheck narrows `e`, drops a whole-turn case, adds a hypothesis to either integral theorem,
or replaces the parent `k = 1` claim with only a finite collection of cases.

This is not a parent promotion and makes no strict-count change. It certifies only the K7-I06a
micro-obligation at the named totum revision.

## Consumer sorries remain open

The leaf's zero-sorry result does not make its consumers strict. Fresh `--sorries` checks at the
same totum revision still report:

- `h4-k7-clock-lifted-hit.totum.py`: **not finished; 36 theorems, 7 on sorry, 8 on assumptions**.
  The seven are `sorry_integral_of_abs_sin_over_a_period`,
  `sorry_integral_of_abs_cos_over_a_period`, `sorry_integral_of_cos_times_abs_sin`,
  `sorry_integral_of_cos_squared_times_abs_sin`, `sorry_integration_by_parts_for_M1`,
  `sorry_lifted_angle_is_globally_defined`, and `sorry_change_of_variables_angle_time`.
- `h4-k7-clock-lifted-periapsis.totum.py`: **not finished; 23 theorems, 1 on sorry,
  7 on assumptions**. The remaining sorry is `sorry_lifted_angle_is_globally_defined`.

The imported `one_turn_integral_is_two_pi` remains separate from all of those open obligations.
No consumer sorry is hidden, discharged, or reclassified by this recheck.

Only this recheck file was written in the repository. The requested proof JSON was written under
`/tmp` by totum. No proof, consumer, ledger, parent status, or strict accounting was changed.
