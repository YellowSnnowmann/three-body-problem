# Independent review: s2-compact-spin-bootstrap ba63d6b4 retry

Date: 2026-12-14. Reviewer result: **candidate=false; BLOCKED; not strict.** The editable
chemlean checkout is `/home/ubuntu/work/chemlean` at
`ba63d6b472512d7cc275e7849c7aa8d76eb9db83` (`ba63d6b4`, "Merge pull request #129 from
tinyhumansai/gap-vectors"). Its only working-tree entry is the untracked `.claude/worktrees/`.

Reviewed:

- `three_bodies/leaves/s2-compact-spin-bootstrap.chem.py`
- `three_bodies/leaves/s2-compact-spin-bootstrap.ba63d6b4-retry.md`
- `three_bodies/leaves/s2-compact-spin-bootstrap.md` for the original claim and read joins

The target `.chem.py` and original `.md` are unchanged in this worktree; only the retry file was
already untracked. This review changes no proof, count, source, or configuration.

## Fresh checks

All commands were run from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`.
Exact outputs:

```
$ uv run chemlean three_bodies/leaves/s2-compact-spin-bootstrap.chem.py
E_cap = 19  sigma^2 = 29/100  K'', K', K = 800 16000 640000
certified time at s0 = 1: Theta <= (1 - sigma) / K'' with sigma^2 = 29/100
three_bodies/leaves/s2-compact-spin-bootstrap.chem.py: not finished (5 assertions, 13 theorems; resting 3 on sorry, 9 on assumptions)
exit=0

$ uv run chemlean --sorries three_bodies/leaves/s2-compact-spin-bootstrap.chem.py
E_cap = 19  sigma^2 = 29/100  K'', K', K = 800 16000 640000
certified time at s0 = 1: Theta <= (1 - sigma) / K'' with sigma^2 = 29/100
three_bodies/leaves/s2-compact-spin-bootstrap.chem.py: not finished (5 assertions, 13 theorems; resting 3 on sorry, 9 on assumptions)
  three_bodies/leaves/s2-compact-spin-bootstrap.chem.py:192: theorem 'the_set_of_good_times_is_open_and_closed'
    to show: J3: continuity argument (open and closed in I) and extension of the solution while the gaps are bounded below; read, not checked
    waiting for it: theorem 'the_whole_chain_for_all_three_pairs'
  three_bodies/leaves/s2-compact-spin-bootstrap.chem.py:201: theorem 'the_spin_rate_is_the_tide_in_the_plane'
    to show: J1: the equations of motion for the relative vector; the vector step to Lemma T
    waiting for it: theorem 'the_whole_chain_for_all_three_pairs'
exit=0

$ uv run chemlean --proofs /tmp/s2-compact-spin-bootstrap-ba63-review-proofs.json three_bodies/leaves/s2-compact-spin-bootstrap.chem.py
E_cap = 19  sigma^2 = 29/100  K'', K', K = 800 16000 640000
certified time at s0 = 1: Theta <= (1 - sigma) / K'' with sigma^2 = 29/100
three_bodies/leaves/s2-compact-spin-bootstrap.chem.py: not finished (5 assertions, 13 theorems; resting 3 on sorry, 9 on assumptions)
/tmp/s2-compact-spin-bootstrap-ba63-review-proofs.json: ok (10 theorems about every case, checked again)
exit=0
```

Exit status 0 does not make the leaf finished or strict.

## Certificate inspection

The fresh JSON has format 1, 10 theorem entries, 23 statements, and 23 `shows` references. Its
statement rules are 22 `numbers` and 1 `cases` (the two branches of the tide bound). It covers:

1. `lemma_t_squared`
2. `the_sum_over_squares_is_below_two_over_d_cubed`
3. `the_tide_bound_with_the_size_cap`
4. `the_suggested_k_is_weaker_than_the_sharp_ones`
5. `the_pair_kinetic_energy_is_part_of_the_whole`
6. `lagrange_identity_in_the_plane`
7. `the_pair_energy_has_a_cap_inside_the_compact_region`
8. `a_spin_above_the_threshold_keeps_the_pair_apart`
9. `the_spin_chain_closes`
10. `the_threshold_is_the_square_of_sigma`

There is no entry for `the_spin_rate_is_the_tide_in_the_plane`,
`the_set_of_good_times_is_open_and_closed`, or `the_whole_chain_for_all_three_pairs`. Thus the
certificates do not certify either open obligation or the assembly. They also contain no new
`vectors`, `encloses`, or `hits` result. The successful external probes described by the retry
remain scoped probes, not target proof obligations discharged here.

All unknowns introduced by the target use plain identifier names. Compound expressions occur as
algebraic atoms in the certificates, not as disguised named unknowns. The certificates retain the
stated hypotheses and case split; no bound, time interval, pair, or endpoint was dropped.

## Scope and joins

The original claim remains the finite-segment, all-three-pairs bootstrap on
`I = [t0, t0 + Theta]`: existence on `I`, all gaps at least `d`, and the spin and refined-size
bounds. It does not claim the infinite compact tail, which remains the separate
`CORE-c5-s2tail` obligation. The retry preserves that scope.

No sorry was removed and no new strict obligation is claimed. Consequently there is no new hand
or read join hidden inside a newly claimed strict result. The existing joins remain visible:

- **J1:** the Newtonian equations of motion, central-pull/tide identification, and the vector step
  to Lemma T. Generic vector identities would not by themselves supply the physical model or the
  full rate bound.
- **J3:** continuity, openness and closedness of the good-time set, and continuation of the
  solution while the gaps are bounded below. A polynomial, numeric-start enclosure or a first-hit
  theorem would not discharge this arbitrary-motion, whole-interval claim.
- **J2/J4:** the spatial additions and the identification/composition of quantities between the
  component theorems. The chain is explicitly a conjunction joined by reading, not a strict proof
  of the full theorem.

The retry correctly declines to replace either universal obligation with an example, a polynomial
surrogate, a first hit, or isolated calculus lemmas. Any of those substitutions would narrow the
claim. Its recorded non-polynomial force/enclosure blocker and the failed explicit-force search
are consistent with the unchanged target and the absence of new certificates; no stronger result
is inferred from them.

## Verdict

**candidate=false.** Both original sorries remain, the parent chain still waits on them, and the
leaf remains proved-conditional and non-strict. There is no scoped-only partial promotion: the
10 certified component theorems were already the target's checked components, while J1 and J3
are untouched. Nothing is CANDIDATE STRICT now, even pending a chemlean follow-up PR. A future
candidate would still require that follow-up and a fresh review of the complete, unweakened
obligations.
