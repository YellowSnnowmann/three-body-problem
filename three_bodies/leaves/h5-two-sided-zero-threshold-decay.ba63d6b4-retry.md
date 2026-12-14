# h5-two-sided-zero-threshold-decay: J4 retry against chemlean ba63d6b4

Date: 2026-12-14. Parent **H5**, child `h5-two-sided-zero-threshold-decay`, branch
`h-polar-leaves`, worktree `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`.

Chemlean editable main: **`ba63d6b4`** (`Merge pull request #129 from tinyhumansai/gap-vectors`,
after `c8c20a12 Merge pull request #130 from tinyhumansai/gap-exp-log`).
Feature in scope: `exp`/`log` of an unknown (ADR 36, `docs/specs/exp-log.md`).
Read for this retry: `docs/specs/exp-log.md`, `docs/specs/language.md`, `docs/adr/0036-exp-and-log-of-an-unknown.md`,
`docs/adr/0042-vectors-as-scalar-formulas.md`, `docs/specs/integrals.md`, `docs/specs/intervals.md`,
the child markdown and chem file, and the strict assembly and its review.

## What was changed

Only the target chem file and its markdown were changed. Five new `@theorem`s were appended to
`three_bodies/leaves/h5-two-sided-zero-threshold-decay.chem.py`; no existing hypothesis,
conclusion, count, parent, chemlean file or config was touched. No original theorem was weakened,
widened, or had a case dropped, and no `sorry` was removed (the file had none).

Added theorems:

- `the_log_is_at_most_the_excess`: `log(1+a) <= a` for `a > 0`.
- `the_log_of_the_reciprocal_is_at_most_the_negative_excess`: `log(1/(1+a)) <= -a/(1+a)`.
- `one_step_of_the_geometric_decay_beats_the_exponential`: `(1+a)^(-1) <= exp(-kappa)`, `kappa = a/(1+a)`.
- `two_steps_of_the_geometric_decay_beats_the_exponential`: `(1+a)^(-2) <= exp(-2 kappa)`.
- `three_steps_of_the_geometric_decay_beats_the_exponential`: `(1+a)^(-3) <= exp(-3 kappa)`.

The one-step theorem is J4 at `m = 1`; the two- and three-step theorems are J4 at `m = 2, 3`.
For a whole literal `m`, `(1+a)^(-m)` is a power of an unknown with a whole-number exponent and
is allowed, so these are genuine instances of J4. The last three carry `using=[...]` hints that
supply the square/product identities (`(1+a)^(-2) == (1+a)^(-1)*(1+a)^(-1)`,
`exp(-2 kappa) == exp(-kappa)*exp(-kappa)`, and the three-step analogue); the checker still
checks every step.

## Actual outputs

Run from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`.

```sh
uv run chemlean three_bodies/leaves/h5-two-sided-zero-threshold-decay.chem.py
# ok (11 theorems; resting 11 on assumptions)          exit 0, ~1.4 s

uv run chemlean --sorries three_bodies/leaves/h5-two-sided-zero-threshold-decay.chem.py
# ok (11 theorems; resting 11 on assumptions)          exit 0, nothing listed

uv run chemlean --proofs /tmp/h5-two-sided-zero-threshold-decay-ba63-proofs.json \
  three_bodies/leaves/h5-two-sided-zero-threshold-decay.chem.py
# three_bodies/leaves/h5-two-sided-zero-threshold-decay.chem.py: ok (11 theorems; resting 11 on assumptions)
# /tmp/h5-two-sided-zero-threshold-decay-ba63-proofs.json: ok (11 theorems about every case, checked again)
# exit 0
```

Ruff (the file already had 5 findings before this retry; the additions add none):

```sh
uv run ruff check three_bodies/leaves/h5-two-sided-zero-threshold-decay.chem.py
# 5 errors: 1 E501 at line 24, 4 SIM300 at lines 27 and 35, all pre-existing
# exit 1
uv run ruff format --check three_bodies/leaves/h5-two-sided-zero-threshold-decay.chem.py
# 1 file already formatted
# exit 0
```

## Blocker probes (outside the repo, in /tmp)

- Symbolic exponent still refused:
  `with given(a > 0, m >= 0): show((1 + a)**(-m) <= exp(-m * kappa))` with `m = integer("m")`
  gives `the power of an unknown has to be a whole number`. So the family over all `m` cannot be written.
- The core log line `log(1+a) >= a/(1+a)` is not found by the prover; it reports
  `cannot show '(- a + a log(1 + a) + log(1 + a)) / (1 + a) >= 0' for every case`.
- The reciprocal-log identity is not found: `show(log(1/y) + log(y) == 0)` for `y > 0` reports
  `cannot show 'log(1/(y)) + log(y) == 0' for every case`.
- The reason is the `exp` atom treats its argument as a name: with `q + r == 0` given,
  `show(exp(q + r) == 1)` reports `cannot show '- 1 + exp(q + r) == 0' for every case`, and
  `show(exp(q) * exp(r) == 1)` does not finish (search timeout). So `e^(a/(1+a)) * e^(-a/(1+a)) = 1`
  cannot be closed at the zero sum, and the exponential route to the log line is not machine-checked.

## Remaining blockers

- **Symbolic exponent (chemlean feature).** `(1+a)^(-m)` with symbolic `m`, and the Part A envelope
  `M_j <= C (1+a)^(-min(j,n-j))` over all `j`, still cannot be stated; `repeats` and `for_each_n`
  refuse an `exp` or `log` atom, so the family cannot be carried.
- **Non-polynomial analytic blocker.** The `m`-free core `log(1+a) >= a/(1+a)` needs
  `log(1/(1+a)) = -log(1+a)` or the product `e^(a/(1+a)) e^(-a/(1+a)) = 1`. The exp/log fact set
  has no log-product/log-reciprocal step and does not rewrite an `exp` argument from a given
  equality. This is the note's "integrate `1/t` from `1` to `1+x`" join.
- **Source joins stay open as before:** J1, J2, J3's explicit (D1)/(G1) antecedents, J5, J6.
  J3 remains an independently reviewed hand proof, not chemlean-strict.

## Status

- New explicit J4 instances and the two one-sided log bounds: **CANDIDATE STRICT**, pending the
  chemlean follow-up (argument rewriting for `exp`, and a log-product or log-reciprocal step).
  They are not promoted strict.
- **J4 in general: open.** The child is not closed. No part of this retry claims the whole child
  closed, and the existing six theorems are unchanged.
