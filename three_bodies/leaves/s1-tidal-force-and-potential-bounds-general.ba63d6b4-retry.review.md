# Independent review: s1 vectors retry at chemlean ba63d6b4

- **Candidate:** `candidate=false`.
- **Status:** scoped vector-algebra progress only. The leaf is not strict and is not closed. A candidate could only remain pending the relevant chemlean follow-up PR; this leaf still has its named analytic `sorry`, so it is not a candidate now.
- **Reviewed chemlean:** editable `/home/ubuntu/work/chemlean`, branch `main`, commit `ba63d6b472512d7cc275e7849c7aa8d76eb9db83` (`ba63d6b4`). Its worktree has only the unrelated untracked `.claude/worktrees/` entry.
- **Files reviewed:** `s1-tidal-force-and-potential-bounds-general.chem.py` and `s1-tidal-force-and-potential-bounds-general.ba63d6b4-retry.md`. The pre-retry proof at base `78ba21b` was compared for scope.

## Fresh checks

All commands ran from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`.

```text
$ uv run chemlean three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py
three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py: not finished (7 theorems; resting 1 on sorry, 3 on assumptions)
exit=0

$ uv run chemlean --sorries three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py
three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py: not finished (7 theorems; resting 1 on sorry, 3 on assumptions)
  three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py:103: theorem 'taylor_remainder_and_segment_steps'
    to show: Taylor with integral remainder for F(z)=z/|z|^3 along the segment, with the norms 2, 6, 24
exit=0

$ uv run chemlean --proofs /tmp/s1-tidal-force-and-potential-bounds-general-ba63-review-proofs.json three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py
three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py: not finished (7 theorems; resting 1 on sorry, 3 on assumptions)
/tmp/s1-tidal-force-and-potential-bounds-general-ba63-review-proofs.json: ok (5 theorems about every case, checked again)
exit=0
```

These outputs reproduce the author's counts and the remaining `sorry` exactly.

## Certificate inspection

The fresh JSON has format 1, five theorem entries, and fifteen statements. All statements use the `numbers` rule. The enhanced theorems have the claimed show indices:

- `second_derivative_norm_squared_is_at_most_36`: `[0, 1, 2]`.
- `third_derivative_norm_squared_is_at_most_16`: `[5, 6, 7]`.

Statements 0 and 5 derive `1-c^2 >= 0` from the two givens. Statements 1 and 6 contain the root atom for `sqrt(1-c^2)` and prove the expanded squared-norm equalities. Statement 1's residual is `-36c^2 + 36c^2 root^2 + 36c^4 = 0`, which is exactly the expansion of the second vector identity after using `root^2 = 1-c^2`. Statement 6 likewise carries the expanded third vector identity, including the `c^6` terms. Statements 2 and 7 prove the unchanged scalar bounds, respectively `27 + 18c^2 - 45c^4 >= 0` and `55/4 - 45c^2/4 + 165c^4/4 - 175c^6/4 >= 0`.

The two polynomial identities have statements 3 and 4. The seven mass-fraction shows have statements 8 through 14. No certificate is emitted for `taylor_remainder_and_segment_steps`; `constants_at_theta_one_half` has no `show` certificate. The second checker accepted all fifteen emitted statements.

## Scope and joins

The diff from `78ba21b` adds the representative vectors, the two vector expressions, and their `norm_squared(...)` shows. The second and third scalar `show` conclusions are unchanged. The givens remain `c^2 <= 1` and `c^2 >= 0`; moving `c2` and `c3` inside the third theorem's `given` block does not alter them. No theorem was removed, no bound was widened, and no case was dropped. The count remains seven. The only unknown declarations are the plain names `c`, `l1`, and `l2`; there is no finite-example substitution.

The strict machine-checked scope is narrower than the full derivative claims. At the representative pair, the certificates check the vector norm identities and scalar inequalities for every allowed `c`. They do not identify the written vectors with `D^2F[h,h]` and `D^3F[h,h,h]/6`, and they do not prove rotation invariance from an arbitrary unit pair. Those steps remain explicit read joins J1 and J1b in the program. The Gegenbauer expansion, general-rho homogeneity, Taylor remainder, segment geometry, potential, and gradient estimate also remain outside the certificate. Thus no hand or read join is hidden inside a newly claimed strict general derivative theorem, but neither general derivative theorem is strict as a whole.

The retry file calls the rotation join `J2b` and describes narrowing `J2`, while the program names these J1b and J1. This is documentation naming drift, not a change in proof scope.

## Blocker and verdict

The named `sorry` at line 103 remains. Its text names vector-valued Taylor with integral remainder for `F(z)=z/|z|^3` and derivative norms 2, 6, 24; its theorem docstring and the leaf documentation also assign the segment bound, potential, and gradient analysis to it. The vectors feature supplies entrywise scalar algebra only. It does not supply the required vector-valued Taylor rule or vector integral.

Accordingly, the author correctly reports scoped progress and no removed `sorry`. **Not strict, not closed, `candidate=false`.**
