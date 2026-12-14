# Independent review: h44-tube-entry-growth ba63d6b4 retry

Date: 2026-12-14.

**candidate=true**

**Verdict: CANDIDATE STRICT pending the chemlean follow-up PR, for the J3 log reduction and the
count algebra only. Not strict now. The child h44-tube-entry-growth is not closed.** J1, J2 and
the J3 `sorry` remain. The fresh checks and the actual certificates support that scoped status.

## Version and target inspected

Reviewed:

- `three_bodies/leaves/h44-tube-entry-growth.chem.py`
- `three_bodies/leaves/h44-tube-entry-growth.ba63d6b4-retry.md`

The diff against `HEAD` (`47d7910dbbc74f5c70737af6f94ca4c94a74a1d4`) shows exactly five
appended theorems. The original eight theorems, their hypotheses and conclusions, and the three
`sorry` lines are unchanged. No original case, bound or hypothesis was weakened or removed.

The shared chemlean checkout is currently `50ac9f02`, so the fresh runs below used
`PYTHONPATH=/tmp/chemlean-ba63/src`. Every one of the 46 source files in that export was compared
by git blob hash with `ba63d6b472512d7cc275e7849c7aa8d76eb9db83`; all match. Only `__pycache__`
files are extra. The imported module was `/tmp/chemlean-ba63/src/chemlean/__init__.py`.

## Fresh exact outputs

From `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/tmp/chemlean-ba63/src uv run python -m chemlean three_bodies/leaves/h44-tube-entry-growth.chem.py
three_bodies/leaves/h44-tube-entry-growth.chem.py: not finished (13 theorems; resting 1 on sorry, 12 on assumptions)
exit=0
```

```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/tmp/chemlean-ba63/src uv run python -m chemlean --sorries three_bodies/leaves/h44-tube-entry-growth.chem.py
three_bodies/leaves/h44-tube-entry-growth.chem.py: not finished (13 theorems; resting 1 on sorry, 12 on assumptions)
  three_bodies/leaves/h44-tube-entry-growth.chem.py:89: theorem 'joins_of_the_tube_entry_lemma'
    to show: J1: H3 (H31 to H33) puts every node of the safe prefix in the weighted neighbourhood |v| <= rho
  three_bodies/leaves/h44-tube-entry-growth.chem.py:90: theorem 'joins_of_the_tube_entry_lemma'
    to show: J2: note 184 section 3: y+ = D(T) y + r(x,y) with gaps kappa p^5, r with C^1 norm O(p^12), r(x,0) = O(p^N), t increments O(p^N_t), weights polynomial in 1/p
  three_bodies/leaves/h44-tube-entry-growth.chem.py:91: theorem 'joins_of_the_tube_entry_lemma'
    to show: J3: ln(1+x) >= x/2 on (0,1] and the mean value inequality on the convex ball |v| <= rho
exit=0
```

```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/tmp/chemlean-ba63/src uv run python -m chemlean --proofs /tmp/h44-tube-entry-growth-ba63-review-proofs.json three_bodies/leaves/h44-tube-entry-growth.chem.py
three_bodies/leaves/h44-tube-entry-growth.chem.py: not finished (13 theorems; resting 1 on sorry, 12 on assumptions)
/tmp/h44-tube-entry-growth-ba63-review-proofs.json: ok (12 theorems about every case, checked again)
exit=0
```

Exit status 0 is not a strict-completion claim: the checker still says `not finished` and lists
J1, J2 and J3.

## Certificate inspection

`/tmp/h44-tube-entry-growth-ba63-review-proofs.json` has format 1, 12 theorem entries and 21
statements. It excludes `joins_of_the_tube_entry_lemma`; no `sorry` is certified.

- `the_log_step_follows_from_an_exp_upper_bound` owns statements 9 to 13. The final certificate
  uses `log_mono` and `log_exp`, with the assumed `exp(x/2) <= 1+x`, and concludes the exact
  formal goal `log(1+x) >= x/2` for `x > 0`.
- `the_exp_upper_bound_follows_from_the_log_step` owns statements 14 to 17. Its final certificate
  uses `exp_mono` and `exp_log`, with the assumed `log(1+x) >= x/2`, and concludes the exact goal
  `exp(x/2) <= 1+x` for `x > 0`.
- `the_exit_count_from_the_log_denominator` owns statement 18. Its `numbers` certificate uses the
  stated positivity, denominator bound and numerator bound, including inverse atoms for `a` and
  `logden`, and proves the displayed quotient inequality without dropping the sign-sensitive case.
- `the_exit_count_substitutes_the_gap` owns statement 19 and proves the exact substitution
  `a = kappa p^5` in the quotient.
- `the_ceiling_adds_at_most_one` owns statement 20 and proves the final inequality by combining the
  explicit hypothesis `exit_count <= 1 + logr/logden` with the quotient bound.

All unknown names in the five additions are plain identifiers: `x`, `logr`, `logden`, `loginv`,
`a`, `M`, `kappa`, `p` and `exit_count`. None contains whitespace, a newline or an operator.

## Scope and remaining reading joins

The two exp/log theorems prove only the conditional equivalence. Neither proves the missing upper
bound on `exp`, and neither removes J3. The stronger formal domain `x > 0` includes the required
`(0,1]`; it does not weaken the required reduction.

The three count theorems are scalar algebra over named unknowns. The identifications
`logr = ln(rho p^-M)`, `logden = ln(1+a/2)` and `loginv = ln(1/p)`, and the comparison
`logr <= M loginv`, are not certified by these theorems. The retry file and section 7 explicitly
leave those identifications and that comparison as joins by reading. No such identification is
smuggled into a formal hypothesis or conclusion.

Likewise, the ceiling theorem assumes `exit_count <= 1 + logr/logden`; it does not formally define
`exit_count` as a ceiling or prove the elementary ceiling law. Its certified scope is only the
 downstream `+1` algebra, which is how the candidate status must be read.

## Open blockers

- **J1 and J2:** untouched source/interface joins.
- **J3 log:** reduced but open; `exp(x/2) <= 1+x` is still an explicit hypothesis, not a theorem.
- **J3 mean value:** the analytic, multivariable mean-value inequality on the convex ball remains
  outside the polynomial rules and is not proved.
- **Log naming/product comparison:** remains by reading, as recorded.
- **Ceiling identification/law:** remains outside the certified scalar statement, as described
  above.

These limitations are consistent with **candidate pending follow-up PR**, not strict promotion or
child closure. No proof, count, parent or config file was edited by this review.
