# m2-turn-margin-formula: independent taylor-mvt retry review

Date: 2026-12-14. Chemlean commit: `6f04e153299ade20f6e562c101820d66d7e436f7` (`6f04e153`).
The editable import resolves to `/home/ubuntu/work/chemlean/src/chemlean/__init__.py`.

## Verdict

**candidate: false. Status: BLOCKED.** No scalar micro-obligation was discharged. The target remains
non-strict: 6 theorems, 2 resting on `sorry`, and 4 on assumptions. There is no new checked step to
promote, even pending a follow-up PR. A future candidate would mean pending that PR, never strict
promotion now.

The exact original claim was not weakened. `git diff` is empty for both
`three_bodies/leaves/m2-turn-margin-formula.chem.py` and `m2-turn-margin-formula.md`. In particular,
`tide_is_small` still states the same bound
`|tide| <= G m_k n r^2 / (R - max(alpha, beta) r)^3`, with `n = m_i m_j / (m_i + m_j)`, and is still a
`sorry` at line 39. `jacobi_split` is also unchanged at line 29 and is outside this scalar-only retry.

## Fresh required checks

Run from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

```
$ uv run chemlean three_bodies/leaves/m2-turn-margin-formula.chem.py
three_bodies/leaves/m2-turn-margin-formula.chem.py: not finished (6 theorems; resting 2 on sorry, 4 on assumptions)
EXIT=0

$ uv run chemlean --sorries three_bodies/leaves/m2-turn-margin-formula.chem.py
three_bodies/leaves/m2-turn-margin-formula.chem.py: not finished (6 theorems; resting 2 on sorry, 4 on assumptions)
  three_bodies/leaves/m2-turn-margin-formula.chem.py:29: theorem 'jacobi_split'
    to show: the energy of three bodies in Jacobi variables, and R' = 0 gives |Y'| = h / R
  three_bodies/leaves/m2-turn-margin-formula.chem.py:39: theorem 'tide_is_small'
    to show: Taylor remainder of 1 / |x| along the pair segment, Hessian norm 2 / |x|^3
EXIT=0

$ uv run chemlean --proofs /tmp/m2-turn-margin-formula-feature-review-proofs.json three_bodies/leaves/m2-turn-margin-formula.chem.py
three_bodies/leaves/m2-turn-margin-formula.chem.py: not finished (6 theorems; resting 2 on sorry, 4 on assumptions)
/tmp/m2-turn-margin-formula-feature-review-proofs.json: ok (4 theorems about every case, checked again)
EXIT=0
```

The certificate file was read, not just the success line. It contains format 1 certificates for only
these four existing theorems:

- `with_the_stated_hypotheses_u_is_between_two_multiples_of_the_kepler_term`, two `numbers` proofs;
- `the_sandwich_fixes_the_size_to_a_factor`, one `numbers` proof;
- `a_size_bound_gives_the_margin`, one `numbers` proof;
- `size_form_of_the_margin`, one `numbers` proof using `above`, the givens, and an `absurd` step for
  division by positive `R`.

Their statements preserve the original coefficients `37/50` and `101/100`. There is no certificate for
`tide_is_small` or `jacobi_split`. Thus every newly claimed checked step is wholly chemlean-checked
because there are none; the four certificates add no progress on the scalar obligation and do not make
the hand proof in the `.md` a checked join.

## Exact blocker

The named scalar obligation is the second-order remainder for
`g(t) = 1 / |Y + t q| = (R^2 + 2 t (Y.q) + t^2 r^2)^(-1/2)`, including cancellation of the first-order
terms. This is a reciprocal square root of a quadratic, not a polynomial in the runner.

At this chemlean revision, `increases`, `mean_value`, and `taylor_bound` require a polynomial formula.
`intervals.py` lines 293-295 call `_is_plain` and refuse a non-polynomial `taylor_bound` function;
`_bound` likewise requires a polynomial bound. ADR 38 explicitly limits the accepted rule to a
polynomial and leaves rational functions for later. It supplies no square-root rule. The fresh probes
confirm that boundary:

```
$ uv run chemlean /tmp/probe_taylor2.chem.py
/tmp/probe_taylor2.chem.py:15: error: the function has to be a polynomial in unknowns
EXIT=1

$ uv run chemlean /tmp/probe_taylor.chem.py
/tmp/probe_taylor.chem.py:15: error: division by u + R, which could be zero; say when it is not, as in `with given(x > 0):`
EXIT=1
```

The error text matches the retry note, but its recorded probe exits do not: both fresh probe runs exit
1, not 0. This reporting discrepancy does not change the proof verdict.

The follow-up needs a sound chemlean extension, with certificate support, tests, and an ADR, for the
non-polynomial scalar function (or an equivalent fully checked algebraic reduction). Merely extending
Taylor/MVT to rational functions would still not cover the reciprocal square root. The separate vector
Hessian-norm obligation was not assessed or credited, and `jacobi_split` remains open. The child stays
non-strict.
