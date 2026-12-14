# Independent review: A2 feature retry

**candidate: false**

Reviewed against chemlean commit `6f04e153299ade20f6e562c101820d66d7e436f7`
(short: `6f04e153`). The worktree's `../chemlean` checkout reports that full hash.

## Verdict

The original claim was not weakened. `a_nonzero_sum_halts_and_zero_returns_zero`
still has the same full Lemma a1 `sorry` at line 106: square roots of rationals in
pairwise distinct square classes are linearly over Q, a nonzero merged coefficient
list has nonzero value, and the loop halts. The `.chem.py` and main `.md` have no
working-tree diff, and `git diff --exit-code e938e6b -- <those two files>` returned
0. No hypothesis, case, or conclusion was replaced by a finite example.

There is no newly claimed proved step to accept. The retry record claims only that
the attempt is blocked, and the fresh runs support that. The four passing theorems
are concrete grid or named-case computations; they are not universal symbolic proof
certificates and do not discharge Lemma a1. The hand proof remains only a named
reading join, not a chemlean-checked proof. Nothing is promoted strict.

## Exact blockers

1. The sole open obligation remains Lemma a1 in full, including every finite family,
   not a fixed-size or scalar specialization.
2. At this chemlean commit, `least`/`greatest` accept only written-out polynomial
   members. ADR 40 and `docs/specs/finite-sets.md` expressly exclude symbolic-length
   indexed families, condition-defined sets, and root or fraction members. Thus the
   new finite-set feature cannot state or prove the required finite-family claim.
3. ADR 39 says whole-number, floor, and multiple support is checker-only: the prover
   does not write those atoms or steps, and no language-level whole-number unknown is
   available. This does not supply the squarefree/divisibility development or the
   radical-linear-independence rule needed by a1.
4. No `sorry` was removed and no universal theorem certificate was emitted. There is
   therefore no basis for CANDIDATE STRICT, now or pending a follow-up PR.

## Fresh outputs

Run from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`.

```text
$ uv run chemlean three_bodies/leaves/a2-radical-sign-sound.chem.py
three_bodies/leaves/a2-radical-sign-sound.chem.py: not finished (5 theorems; resting 1 on sorry)
exit=0

$ uv run chemlean --sorries three_bodies/leaves/a2-radical-sign-sound.chem.py
three_bodies/leaves/a2-radical-sign-sound.chem.py: not finished (5 theorems; resting 1 on sorry)
  three_bodies/leaves/a2-radical-sign-sound.chem.py:106: theorem 'a_nonzero_sum_halts_and_zero_returns_zero'
    to show: Lemma a1: sqrt of rationals in pairwise distinct square classes are linearly independent over Q, so a nonzero merged coefficient list has a nonzero value and the loop halts; the hand proof is in a2-radical-sign-sound.md
exit=0

$ uv run chemlean --proofs /tmp/a2-radical-sign-sound-feature-review-proofs.json three_bodies/leaves/a2-radical-sign-sound.chem.py
three_bodies/leaves/a2-radical-sign-sound.chem.py: not finished (5 theorems; resting 1 on sorry)
/tmp/a2-radical-sign-sound-feature-review-proofs.json: ok (0 theorems about every case, checked again)
exit=0
```

The emitted certificate file was read directly and contains exactly:

```json
{"format": 1, "theorems": [], "statements": []}
```

The author's blocked result is accurate. This review adds no proof and changes no
claim; the child remains non-strict with the original a1 obligation open.
