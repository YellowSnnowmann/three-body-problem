# Independent review: h773 retry at chemlean ba63d6b4

- **Candidate:** `false`.
- **Status:** scoped-only and blocked. The determinant arithmetic remains checked, but the leaf is not strict and is not candidate strict. The open span, Taylor-minor, and prime-reduction obligation is unchanged. Any future candidate remains pending the required chemlean follow-up PR; nothing is promoted strict now.
- **Versions:** editable chemlean `/home/ubuntu/work/chemlean` is at `ba63d6b4`. The retry records worktree base `78ba21b`; this review ran in the current `h-polar-leaves` worktree.

## Scope and claim review

The only change to the target chem file against its base is the retry comment above the existing `sorry`. The five theorem bodies, their hypotheses and conclusions, and the five source joins are unchanged. In particular, the real determinant claims still use plain `unknown` names (`n`, `l`, `x`, `y`, `a1`, `a2`, `c1`, `c2`, `A`, `J`, and `s` as applicable). There is no integer-only, finite-example, or other weakened substitution for the general span claim.

The four completed theorems remain limited to real arithmetic. The fifth theorem still stands for `F6` outside the finite-dimensional span, existence of a finite injective Taylor family and nonzero `(r+1)`-minor, and persistence modulo all but finitely many primes. The hand/read joins for the form of `F6`, the span and its pole bounds, the scalars, the quadratics, and the primes remain explicit. None is embedded in a newly claimed strict obligation, because this retry claims no new strict obligation.

The real 4 by 4 determinant probe is only another presentation of the existing determinant scope. It does not prove the symbolic-dimensional Taylor step or prime reduction and does not remove the `sorry`.

## Fresh checks

All commands ran from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves` with chemlean `ba63d6b4`.

```text
$ uv run chemlean three_bodies/leaves/h773-fifth-pole-determinant-independence.chem.py
three_bodies/leaves/h773-fifth-pole-determinant-independence.chem.py: not finished (5 theorems; resting 1 on sorry, 2 on assumptions)
EXIT:0
```

```text
$ uv run chemlean --sorries three_bodies/leaves/h773-fifth-pole-determinant-independence.chem.py
three_bodies/leaves/h773-fifth-pole-determinant-independence.chem.py: not finished (5 theorems; resting 1 on sorry, 2 on assumptions)
  three_bodies/leaves/h773-fifth-pole-determinant-independence.chem.py:98: theorem 'taylor_functionals_separate_span_from_F6'
    to show: F6 is not in the span S; so for N large the Taylor map to degree N is injective on S + F6, a nonzero (r+1)-minor exists, and it stays nonzero modulo all but finitely many primes; chemlean has no rational-function or reduction-mod-p step
EXIT:0
```

```text
$ uv run chemlean --proofs /tmp/h773-fifth-pole-determinant-independence-ba63-review-proofs.json three_bodies/leaves/h773-fifth-pole-determinant-independence.chem.py
three_bodies/leaves/h773-fifth-pole-determinant-independence.chem.py: not finished (5 theorems; resting 1 on sorry, 2 on assumptions)
/tmp/h773-fifth-pole-determinant-independence-ba63-review-proofs.json: ok (4 theorems about every case, checked again)
EXIT:0
```

## Certificate inspection

The generated format-1 certificate has four theorem entries and 19 statements, all using the `numbers` rule:

- `determinant_is_eight_i_nl_times_n2_minus_l2`: shows 0 and 1.
- `the_two_pole_coefficients_split_into_sum_and_difference`: shows 2 through 5.
- `both_fifth_order_poles_vanish_only_if_A_and_C_vanish`: shows 6 through 17, with the stated positivity and vanishing assumptions.
- `quadratic_zero_is_at_i_only_if_discriminant_vanishes`: show 18, with `s = -1` given.

`taylor_functionals_separate_span_from_F6` has no certificate entry. The checker successfully rechecked the four present entries; this does not certify the fifth theorem.

## Blockers

The remaining blockers are exactly the unproved general steps: rational functions and pole orders, a basis and matrix of symbolic dimension, exact Taylor-coefficient extraction and a nonzero `(r+1)`-minor, and reduction modulo primes. Small determinants, tail bounds, and fixed-length finite sets do not supply those steps. The retry therefore remains blocked, with `candidate=false`.
