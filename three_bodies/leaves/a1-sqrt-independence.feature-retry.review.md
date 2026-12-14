# Independent review: a1 square-root independence feature retry

- **Reviewer verdict:** BLOCKED.
- **`candidate`:** `false`.
- **Strict status:** not strict; the whole child remains non-strict.
- **chemlean reviewed:** editable checkout `/home/ubuntu/work/chemlean`, commit `6f04e153` (full HEAD `6f04e153299ade20f6e562c101820d66d7e436f7`).
- **Files reviewed:** `a1-sqrt-independence.chem.py`, `a1-sqrt-independence.feature-retry.md`, and the original statement in `a1-sqrt-independence.md`.

## Claim integrity

The original statement in `a1-sqrt-independence.md`, Section 1, is independence over `Q` of square roots of positive rationals whose pairwise ratios are not rational squares. Its reduction in Section 2 gives the distinct-positive-squarefree-integer formulation used by the `sqrt_independence` sorry. The feature-retry document calls that reduced formulation the original statement; it is not the verbatim Section 1 statement, but Section 2 explicitly records the reduction. This is not a newly proved or machine-checked reduction.

The diff adds only explanatory comments to the `.chem.py` file. It does not change the `sqrt_independence` theorem body, its docstring, or its sorry. The sorry still says "for every n and every finite set of squarefree integers." No finite collection of examples replaces the universal claim. The original hand proof and the reading joins remain exactly that: hand proof and reading joins. They do not count as chemlean proof.

## Newly claimed checked steps

There are none. The retry proves no new theorem and adds no certificate. The 12 assertions and the existing `merged_zero_implies_value_zero` example check only fixed computations; they do not establish the general independence theorem or the general correctness of `is_zero`. In particular, the example theorem cannot be promoted to the universal fact suggested by its name. The author correctly leaves everything non-strict.

## Fresh commands and actual outputs

All commands were rerun from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves` against chemlean `6f04e153`.

```text
$ uv run chemlean three_bodies/leaves/a1-sqrt-independence.chem.py
three_bodies/leaves/a1-sqrt-independence.chem.py: not finished (12 assertions, 2 theorems; resting 1 on sorry)
EXIT:0
```

```text
$ uv run chemlean --sorries three_bodies/leaves/a1-sqrt-independence.chem.py
three_bodies/leaves/a1-sqrt-independence.chem.py: not finished (12 assertions, 2 theorems; resting 1 on sorry)
  three_bodies/leaves/a1-sqrt-independence.chem.py:95: theorem 'sqrt_independence'
    to show: sqrt_independence: hand proof N(n) in a1-sqrt-independence.md, for every n and every finite set of squarefree integers
EXIT:0
```

```text
$ uv run chemlean --proofs /tmp/a1-sqrt-independence-feature-review-proofs.json three_bodies/leaves/a1-sqrt-independence.chem.py
three_bodies/leaves/a1-sqrt-independence.chem.py: not finished (12 assertions, 2 theorems; resting 1 on sorry)
/tmp/a1-sqrt-independence-feature-review-proofs.json: ok (0 theorems about every case, checked again)
EXIT:0
```

The generated certificate file was inspected directly. Its complete JSON content is:

```json
{"format": 1, "theorems": [], "statements": []}
```

Thus the successful certificate command is only a successful recheck of an empty set of universal theorems. It is not evidence that `sqrt_independence`, the general zero test, or any newly claimed step passed checking.

## Exact blockers

1. **Universal finite-family quantifier:** chemlean `6f04e153` has no set type, symbolic-length indexed family, `forall i < n`, or induction over a symbolic finite family. Written-out `least`/`greatest` inputs have fixed program length and cannot express the original universal claim.
2. **Statement vocabulary:** there is no prover-visible squarefree predicate or rational-coefficient sort adequate for this statement, no irrationality/`not in Q` claim, and concrete non-square roots such as `sqrt(2)` are inexact. Even a fixed-length instance therefore lacks the required exact vocabulary.
3. **Proof rule:** the hand argument is induction on the number of radicands/field generators. No corresponding chemlean induction rule proves that argument. Adding the rule would require a sound chemlean change, certificates, tests, an ADR, and review; no such change is part of this retry.
4. **Open dependency:** `sqrt_independence` is still an explicit sorry at line 95. The Section 2 reduction, field argument, and exactness of the general routines are not wholly chemlean-checked.

## Conclusion

The author's BLOCKED result and `candidate: false` classification are confirmed. No original case was dropped in the chemlean artifact, but also no part of the universal independence claim was newly proved. Nothing is eligible for candidate-strict promotion now. Any future candidate would remain pending the required chemlean follow-up PR and independent certificate review, never strict merely on the basis of this hand proof or these probes.
