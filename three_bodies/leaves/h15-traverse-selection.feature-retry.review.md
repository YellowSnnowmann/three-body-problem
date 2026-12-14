# h15-traverse-selection: independent feature-retry review

**Verdict: BLOCKED; candidate=false.** This is not a candidate proof and must not be promoted strict now. The one `sorry` remains at `traverse_exists_from_intermediate_values`, line 213. Any later removal depends on a chemlean follow-up PR implementing and certifying the missing first/last-crossing feature.

**chemlean reviewed:** editable checkout `/home/ubuntu/work/chemlean`, commit `6f04e153` (`Merge pull request #127 from tinyhumansai/gap-finite-sets`).

## Claim preservation

The `.chem.py` proof file has no diff against `HEAD`. The target still asks for the full original statement: for continuous `g` on `[a,S]`, `l < u`, `g(a) > u`, and `g(S) <= l`, there are `a < t1 < t2 <= S` with `g(t1) = u`, `g(t2) = l`, and `l < g < u` throughout `(t1,t2)`. The retry record states the same hypotheses and conclusions. No antecedent was added and no case, endpoint, equality, or strict-interior conclusion was dropped. The signed-rate condition `w <= -cap` discussed in the retry was only a rejected temporary experiment, not an addition to the proof file.

## Certificates and checked scope

The fresh certificate run succeeded for the 15 non-sorry theorems. The review JSON contains all 15 theorem records, with 24 `shows` references to 24 certified statements. It includes the `f >= 0` case split and the `lasts` certificate for the rate cap. There is no certificate for `traverse_exists_from_intermediate_values`; the hand proof in markdown section 3 therefore does not close it and no hand proof or reading join was counted.

The other 15 results remain non-strict results resting on their explicit assumptions. No newly checked traverse-selection step was claimed, so there is no new machine-checked step that could close the target.

## Exact blockers

1. `hits` needs a fixed positive `rising_by` and a corresponding lower rate bound while the level is negative. The available hypothesis is only `-cap <= w <= cap`; the level `d-f` has rate `-w`, which need not be at least `cap`. The recorded refusal is `'- f + d' may rise more slowly than 'cap': its change is - w`. Supplying `w <= -cap` would add a new signed-rate antecedent.
2. `hits` supplies one hitting time, not the required first `t2`, last earlier `t1`, and strict two-sided inequalities on `(t1,t2)`. The original lemma assumes continuity, not a positive fixed rise.
3. chemlean at `6f04e153` lacks the needed interval-continuity/first-and-last-crossing statement and its completeness certificate. A follow-up PR must add that rule with `certificates.py` support, tests, and an ADR before this target can become strict.

## Fresh outputs

Run from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h15-traverse-selection.chem.py
    three_bodies/leaves/h15-traverse-selection.chem.py: not finished (16 theorems; resting 1 on sorry, 15 on assumptions)

    uv run chemlean --sorries three_bodies/leaves/h15-traverse-selection.chem.py
    three_bodies/leaves/h15-traverse-selection.chem.py: not finished (16 theorems; resting 1 on sorry, 15 on assumptions)
      three_bodies/leaves/h15-traverse-selection.chem.py:213: theorem 'traverse_exists_from_intermediate_values'
        to show: least and greatest elements of closed bounded sets of reals (completeness), for the first time g <= l and the last earlier time g >= u; proved by hand in h15 section 3

    uv run chemlean --proofs /tmp/h15-traverse-selection-feature-review-proofs.json three_bodies/leaves/h15-traverse-selection.chem.py
    three_bodies/leaves/h15-traverse-selection.chem.py: not finished (16 theorems; resting 1 on sorry, 15 on assumptions)
    /tmp/h15-traverse-selection-feature-review-proofs.json: ok (15 theorems about every case, checked again)

Counts are unchanged: 16 theorems, one on `sorry`, 15 on assumptions. The child remains non-strict and blocked pending the chemlean feature PR.
