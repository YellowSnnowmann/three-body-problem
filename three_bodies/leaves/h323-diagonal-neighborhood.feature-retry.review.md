# h323-diagonal-neighborhood: independent taylor-mvt retry review

Date: 2026-12-14.

**Candidate: false.** The retry makes no strict advance, and there is no completed follow-up
chemlean change whose landing would make it strict. The original sine-chord obligation remains a
named `sorry`. The whole h323 child remains non-strict, as do its reading joins and assumptions.
The hand concavity argument does not count as a chemlean proof.

## Scope and claim integrity

Read the target `.chem.py`, its main `.md`, and the feature retry record. `git diff` reports no
change to either the target `.chem.py` or its main `.md`; only the retry record is untracked. Thus
the retry did not weaken the original claim, add an antecedent, drop a case, or replace the
universal sine chord with sample angles. It also added no new proved theorem. The exact open
obligation is still

`sin(e) >= (2/pi)e` for every `e` in `[0, pi/2]`,

represented by `the_sine_inequality_is_by_hand` at line 124 of the chem file. The separate scalar
`sine_to_angle` theorem only derives `a < r` from its stated hypotheses, including
`a <= PI*s/2`; it does not prove the sine chord.

## Chemlean revision and fresh outputs

The editable checkout `/home/ubuntu/work/chemlean` is at commit
`6f04e153299ade20f6e562c101820d66d7e436f7`.

Fresh commands, run from the h-polar-leaves worktree:

```text
$ uv run chemlean three_bodies/leaves/h323-diagonal-neighborhood.chem.py
three_bodies/leaves/h323-diagonal-neighborhood.chem.py: not finished (12 theorems; resting 1 on sorry, 11 on assumptions)
EXIT:0

$ uv run chemlean --sorries three_bodies/leaves/h323-diagonal-neighborhood.chem.py
three_bodies/leaves/h323-diagonal-neighborhood.chem.py: not finished (12 theorems; resting 1 on sorry, 11 on assumptions)
  three_bodies/leaves/h323-diagonal-neighborhood.chem.py:124: theorem 'the_sine_inequality_is_by_hand'
    to show: sin concave on [0, pi/2] with equal values at 0 and pi/2 chord: elementary, not run here
EXIT:0

$ uv run chemlean --proofs /tmp/h323-diagonal-neighborhood-feature-review-proofs.json three_bodies/leaves/h323-diagonal-neighborhood.chem.py
three_bodies/leaves/h323-diagonal-neighborhood.chem.py: not finished (12 theorems; resting 1 on sorry, 11 on assumptions)
/tmp/h323-diagonal-neighborhood-feature-review-proofs.json: ok (11 theorems about every case, checked again)
EXIT:0
```

The generated format-1 certificate was inspected directly. It names exactly the 11 non-sorry
theorems, with 64 checked `shows` entries and 64 statements (63 `numbers`, one `cases`). It has no
entry for `the_sine_inequality_is_by_hand`. The successful certificate re-check therefore supports
only the unchanged scalar obligations; it supplies no certificate for the sine chord and does not
discharge any markdown reading join.

## Exact blocker

At chemlean `6f04e153`, all three taylor-mvt entry points reject this function before interval
reasoning:

- `increases` at `src/chemlean/intervals.py:194-195` requires a plain polynomial antiderivative.
- `mean_value` at lines 249-250 requires a plain polynomial function.
- `taylor_bound` at lines 294-295 imposes the same requirement and provides a two-sided remainder
  bound for such a polynomial.
- `_is_plain` at `src/chemlean/prover.py:2644-2658` rejects `trig` and `pi_symbol` atoms, among
  other non-polynomial atoms.

The Jordan chord contains both `sin(e)` and the exact symbolic `pi`, so none of these rules can
express its proof. ADR 38 explicitly limits the new step to polynomials and lists `sin` and `cos`
among the elementary functions left out. Exact-wave endpoint values or a proof at finitely many
angles would not establish the original universal chord. No new interval rule, certificate rule,
tests, or ADR implementing wave concavity or a suitable signed-remainder theorem is present in this
retry.

## Verdict

The author's `BLOCKED`, `candidate=false` result is confirmed. The 11 existing scalar theorems
re-check, but there is no newly checked step toward the one open scalar micro-obligation. Even a
future chemlean-only proof of that micro-obligation would not by itself make the whole child strict;
the declared assumptions and J1-J9 reading joins would still remain outside the certificate.
