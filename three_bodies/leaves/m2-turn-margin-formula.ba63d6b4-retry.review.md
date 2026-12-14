# Independent review: m2-turn-margin-formula vectors retry

Date: 2026-12-14. Chemlean: `ba63d6b472512d7cc275e7849c7aa8d76eb9db83` (`ba63d6b4`).
Reviewed `three_bodies/leaves/m2-turn-margin-formula.chem.py` and
`three_bodies/leaves/m2-turn-margin-formula.ba63d6b4-retry.md` against the stated vector-only scope.

**Candidate: true.** This is a candidate for the newly checked vector-scope steps, pending the
chemlean follow-up PR. It is not strict now and does not close or promote the child. The leaf remains
`proved-conditional`: `tide_is_small` is still a sorry and the physical naming of the energy pieces
remains a join by reading.

## Fresh checks

The pinned archive was confirmed to load `/tmp/chemlean-ba63/src/chemlean/__init__.py`. Commands were
run from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves` with
`PYTHONPATH=/tmp/chemlean-ba63/src`.

```
$ uv run chemlean three_bodies/leaves/m2-turn-margin-formula.chem.py
three_bodies/leaves/m2-turn-margin-formula.chem.py: not finished (14 theorems; resting 1 on sorry, 9 on assumptions)
CHEMLEAN_EXIT=0

$ uv run chemlean --sorries three_bodies/leaves/m2-turn-margin-formula.chem.py
three_bodies/leaves/m2-turn-margin-formula.chem.py: not finished (14 theorems; resting 1 on sorry, 9 on assumptions)
  three_bodies/leaves/m2-turn-margin-formula.chem.py:240: theorem 'tide_is_small'
    to show: Taylor remainder of 1 / |x| along the pair segment, Hessian norm 2 / |x|^3
SORRIES_EXIT=0

$ uv run chemlean --proofs /tmp/m2-turn-margin-formula-ba63-review-proofs.json three_bodies/leaves/m2-turn-margin-formula.chem.py
three_bodies/leaves/m2-turn-margin-formula.chem.py: not finished (14 theorems; resting 1 on sorry, 9 on assumptions)
/tmp/m2-turn-margin-formula-ba63-review-proofs.json: ok (13 theorems about every case, checked again)
PROOFS_EXIT=0
```

These outputs match the retry note exactly, including the theorem counts and sole sorry.

## Certificate inspection

The fresh format-1 certificate file contains exactly the 13 non-sorry theorem names listed in the
retry note, in source order, with 32 checked `show` statements. It includes the kinetic split,
position split, both squared-distance expansions, the weighted squared-distance identity, the
Lagrange turn identity, the scalar turn-motion and margin steps, and `jacobi_split`. The second
checker accepted every certificate.

The unconditional kinetic split certificate is an exact coordinate polynomial identity. The position
and norm certificates likewise check coordinate sums; where position equalities or
`alpha + beta = 1` are used, they appear as certificate `given` data rather than hidden assertions.
The Lagrange certificate carries only the orthogonality hypothesis. The scalar turn-motion, margin,
and composed `jacobi_split` certificates carry their displayed scalar hypotheses. No certificate is
emitted for `tide_is_small`.

## Claim scope and soundness review

- The new vector statements retain arbitrary positive masses and arbitrary three-dimensional
  position and velocity coordinates. The kinetic identity is the full three-body Jacobi polynomial
  identity, not a component example or a restricted mass case. The norm identities are exact, with
  the expected signs and weights.
- The removed `jacobi_split` sorry is replaced by checked composition of two explicit subtheorems.
  Its two local `given`s repeat those subtheorems' conclusions. This proves only the scalar
  substitution step; it does not silently discharge the physical energy-split or spin-naming joins.
  Those joins are stated at the top of the chem file and in the retry note.
- No hand/read join is included in a newly claimed unconditional vector obligation. The turn-motion
  and final `jacobi_split` claims are correctly counted among the nine assumption-based theorems,
  not among the four proved outright.
- The previous labelled unknowns `B_k / R`, `f h^2 / (2 R^2)`, and `u_k = E_pair - E` are now the
  plain names `w`, `motion`, and `u`. Their meanings are retained in comments and the scalar
  assembly gives `w` and `tide` their exact definitions. All other unknown names, including generated
  vector entries and `B_k`, are plain identifiers. This naming cleanup does not weaken a claim.
- The only other change to an old theorem is a docstring clarification in
  `a_size_bound_gives_the_margin`; its hypotheses and conclusion are unchanged. The existing tide
  statement and constants are unchanged.

## Blockers and status

1. `tide_is_small` still needs the reciprocal-square-root Taylor remainder and Hessian-norm argument;
   it remains the sole sorry and blocks closing the child.
2. Naming the checked vector and scalar pieces as the physical energy remains a reading join.
3. The beyond-S1 numerical hypotheses remain quoted assumptions, as documented.
4. The candidate is pending the chemlean follow-up PR and must not be represented as strict now.

No proof, count ledger, parent, or other leaf was edited during this review. The only repository file
written is this review note; the fresh certificate output is
`/tmp/m2-turn-margin-formula-ba63-review-proofs.json`.
