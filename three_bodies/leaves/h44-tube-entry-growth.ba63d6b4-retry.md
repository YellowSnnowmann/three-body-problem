# h44-tube-entry-growth: exp/log and taylor-mvt retry

Date: 2026-12-14. Feature under test: **exp/log** (ADR 36, `docs/specs/exp-log.md`) and
**taylor-mvt** (ADR 38, `docs/specs/intervals.md`) at chemlean main `ba63d6b4` (full hash
`ba63d6b472512d7cc275e7849c7aa8d76eb9db83`). Scope: only the J3 logarithm / mean-value
inequalities of `three_bodies/leaves/h44-tube-entry-growth.chem.py` and its `.md`, and the exact
growth algebra that follows from the log inequality. J1 and J2 were kept open: they are source
inputs and no part of this pass touches them. The whole child is **not** claimed closed. No hand
proof counts.

Read in the chemlean checkout: `docs/specs/exp-log.md`, ADR 36
(`docs/adr/0036-exp-and-log-of-an-unknown.md`), `docs/specs/intervals.md`, ADR 38
(`docs/adr/0038-intervals-and-taylor-bounds.md`), `docs/specs/language.md`, and `docs/specs/series.md`.
The exp/log prover laws and the interval refusals were checked in `src/chemlean/prover.py`,
`src/chemlean/certificates.py`, `src/chemlean/witness.py`, and `src/chemlean/intervals.py` at the
named commit. Also read: this leaf's `.chem.py` and `.md`, and
`m1-extract-h44-tube-entry-growth.md` (which had dropped logarithms and the mean value
inequality). No paper was read. Notes 184 and 185 are still joins by reading, as the leaf says.

## Result

**CANDIDATE STRICT pending the chemlean follow-up PR, for the J3 log reduction and the count
algebra only. Not promoted strict. The child is not closed.**

- The original eight theorems, their hypotheses, and the one `sorry` are unchanged. The `sorry`
  theorem is still at `three_bodies/leaves/h44-tube-entry-growth.chem.py:86`, with the three
  `sorry` lines at 89 to 91, and still lists J1, J2 and J3.
- Five exact theorems are appended. They check the log half of J3 as an equivalence with one
  missing upper bound for `e^u`, and check the exit-count algebra that the log inequality feeds.
- **No `sorry` was proved, so none was removed.** J3 has two halves. The log half is now reduced to
  the single missing law `e^u <= 1/(1-u)`; it is not proved. The mean value half is a
  non-polynomial analytic step that `taylor-mvt` refuses.
- The file now reports 13 theorems, resting 1 on `sorry`, 12 on assumptions. No count in the audit
  files, parents, chemlean or config is changed.

## Chemlean version and exact outputs

At the start of this pass the editable checkout `../chemlean` was at `ba63d6b4`. While the pass ran,
the shared checkout fast-forwarded to `50ac9f02` ("Merge pull request #132 from
tinyhumansai/review-follow-ups"). Per the task I did not change chemlean. The three literal
commands were therefore run at the checkout as it then stood, `50ac9f02`, and produce exactly the
output below. To back the `ba63d6b4` claim I also exported the `src/chemlean` tree at `ba63d6b4`
with `git archive` into `/tmp/chemlean-ba63/` (no edit to the checkout) and re-ran the same three
checks with `PYTHONPATH=/tmp/chemlean-ba63/src`. The outputs are identical.

At the checkout as it stood (`50ac9f02`), from
`/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

```
$ uv run chemlean three_bodies/leaves/h44-tube-entry-growth.chem.py
three_bodies/leaves/h44-tube-entry-growth.chem.py: not finished (13 theorems; resting 1 on sorry, 12 on assumptions)
exit=0

$ uv run chemlean --sorries three_bodies/leaves/h44-tube-entry-growth.chem.py
three_bodies/leaves/h44-tube-entry-growth.chem.py: not finished (13 theorems; resting 1 on sorry, 12 on assumptions)
  three_bodies/leaves/h44-tube-entry-growth.chem.py:89: theorem 'joins_of_the_tube_entry_lemma'
    to show: J1: H3 (H31 to H33) puts every node of the safe prefix in the weighted neighbourhood |v| <= rho
  three_bodies/leaves/h44-tube-entry-growth.chem.py:90: theorem 'joins_of_the_tube_entry_lemma'
    to show: J2: note 184 section 3: y+ = D(T) y + r(x,y) with gaps kappa p^5, r with C^1 norm O(p^12), r(x,0) = O(p^N), t increments O(p^N_t), weights polynomial in 1/p
  three_bodies/leaves/h44-tube-entry-growth.chem.py:91: theorem 'joins_of_the_tube_entry_lemma'
    to show: J3: ln(1+x) >= x/2 on (0,1] and the mean value inequality on the convex ball |v| <= rho
exit=0

$ uv run chemlean --proofs /tmp/h44-tube-entry-growth-ba63-proofs.json three_bodies/leaves/h44-tube-entry-growth.chem.py
three_bodies/leaves/h44-tube-entry-growth.chem.py: not finished (13 theorems; resting 1 on sorry, 12 on assumptions)
/tmp/h44-tube-entry-growth-ba63-proofs.json: ok (12 theorems about every case, checked again)
exit=0
```

Against the pristine `ba63d6b4` source export:

```
$ PYTHONPATH=/tmp/chemlean-ba63/src uv run python -m chemlean three_bodies/leaves/h44-tube-entry-growth.chem.py
three_bodies/leaves/h44-tube-entry-growth.chem.py: not finished (13 theorems; resting 1 on sorry, 12 on assumptions)
exit=0

$ PYTHONPATH=/tmp/chemlean-ba63/src uv run python -m chemlean --sorries three_bodies/leaves/h44-tube-entry-growth.chem.py
three_bodies/leaves/h44-tube-entry-growth.chem.py: not finished (13 theorems; resting 1 on sorry, 12 on assumptions)
  ... the same three J1/J2/J3 lines ...
exit=0

$ PYTHONPATH=/tmp/chemlean-ba63/src uv run python -m chemlean --proofs /tmp/h44-tube-entry-growth-ba63-proofs.json three_bodies/leaves/h44-tube-entry-growth.chem.py
three_bodies/leaves/h44-tube-entry-growth.chem.py: not finished (13 theorems; resting 1 on sorry, 12 on assumptions)
/tmp/h44-tube-entry-growth-ba63-proofs.json: ok (12 theorems about every case, checked again)
exit=0
```

Exit 0 does not mean strict completion: the checker says `not finished`, and the sole `sorry` is
listed above. The 12 non-`sorry` theorems are also re-checked by the second checker.

`uv run ruff check` on this target file reports 11 `E501` lines and `uv run ruff format --check`
reports it would be reformatted. Both are **pre-existing**: the file at `HEAD` has the same 11
`E501` lines and the same six formatting hunks. The five added theorems introduce no new lint
finding (`ruff check --select SIM117` passes on the file). The other modified files in the working
tree are from concurrent passes, not this one.

## What the features provide, and what they refuse

ADR 36 gives `exp(x) > 0`, `exp(x) >= 1 + x`, `exp(a+b) = exp(a)exp(b)`, `exp(log x) = x`,
`log(exp x) = x`, monotonicity between two named `exp` or `log` atoms, and `log(x) <= x - 1`. A
`log` is made only where its argument is shown above zero. ADR 38 gives `increases`, `mean_value`
and `taylor_bound` for a **polynomial** of one runner; the derivative bound is shown for a runner
between the ends, and elementary functions are refused.

The exact gaps this pass hit, with the probes (written in `/tmp/h44scratch/`, not in the repo) run
against the `ba63d6b4` export:

```
$ ... u2.chem.py            # with given(x > 0, x <= 1): show(exp(x/2) <= 1 + x)
error: cannot show '1 + x - exp(1/2 x) >= 0' for every case. ...

$ ... t1.chem.py            # with given(x > 0, x <= 1): show(log(1 + x) >= x / 2)
error: cannot show '- 1/2 x + log(1 + x) >= 0' for every case. ...

$ ... z1.chem.py            # taylor_bound(exp(u), by=u, at=0, end=x, order=2, bound=1)
error: the function has to be a polynomial in unknowns

$ ... z2.chem.py            # mean_value(exp(u), by=u, start=0, end=x, lower=1, upper=2)
error: the function has to be a polynomial in unknowns
```

Two further facts are missing and block the log step:

- **No upper bound on `e^u`.** `exp-log.md` and ADR 36 have only `e^u >= 1 + u` and
  `log y <= y - 1`. ADR 36 lists `e^u <= 1/(1-u)` for `u < 1` under "Left for later". That is the
  law the step needs.
- **No `exp_add` to the constant 1, and no `log` of a product, quotient or inverse.** The
  `exp_add` step needs an `exp` atom whose power is `0`, but `exp(0)` is the number `1` before the
  checker sees it, so the prover has no atom to name `e^t e^(-t)`; a probe
  `show(exp(x) * exp(-x) == 1)` times out (20 s, status 124) rather than proving it. So
  `log(rho p^-M) <= M log(1/p)` for `rho <= 1` is not available either.

## The five added theorems

Appended after the original program, which is untouched. Unknown names are plain identifiers
(`x`, `logr`, `logden`, `loginv`, `a`, `M`, `kappa`, `p`, `exit_count`); no name has a newline,
space or operator.

| theorem | exact claim | role |
| --- | --- | --- |
| `the_log_step_follows_from_an_exp_upper_bound` | `x > 0`, `e^(x/2) <= 1+x` imply `log(1+x) >= x/2` | J3 log, forward |
| `the_exp_upper_bound_follows_from_the_log_step` | `x > 0`, `log(1+x) >= x/2` imply `e^(x/2) <= 1+x` | J3 log, converse |
| `the_exit_count_from_the_log_denominator` | `a>0`, `logden >= a/4`, `logden>0`, `logr <= M loginv` imply `logr/logden <= 4 M loginv/a` | count algebra |
| `the_exit_count_substitutes_the_gap` | `a = kappa p^5` gives `4 M loginv/a = 4 M loginv/(kappa p^5)` | count algebra |
| `the_ceiling_adds_at_most_one` | `exit_count <= 1 + logr/logden` and the quotient bound give `exit_count <= 1 + 4 M loginv/a` | the `ceil` and the `+1` |

Every original hypothesis and conclusion is preserved. No case is dropped, no claim is widened,
no bound is widened, and no example is substituted. The five new theorems are conditional lemmas:
the two log ones carry the exp upper bound or the log step as an explicit hypothesis, and the
three count ones carry the named logs and the log comparison. They do not add a hypothesis to any
original theorem.

The three count theorems name the three logarithms with `logr = ln(rho p^-M)`, `logden = ln(1+a/2)`
and `loginv = ln(1/p)`. That identification, and the comparison `ln(rho p^-M) <= M ln(1/p)` for
`rho <= 1`, are joins by reading; they are recorded in the leaf's section 7, not claimed.

## The exact sorry, and why the two features do not remove it

The sole `sorry` is `joins_of_the_tube_entry_lemma` at
`three_bodies/leaves/h44-tube-entry-growth.chem.py:86` (the `sorry` lines are 89 to 91). J3 in it
stands for two things:

1. **The log inequality `ln(1+x) >= x/2` on `(0,1]`.** The two new log theorems show this is
   equivalent to `e^(x/2) <= 1+x`, so it is **one** obligation, not an independent one. The
   missing piece is an upper bound on `e^u` (ADR 36's "left for later" `e^u <= 1/(1-u)`), plus the
   ability to form `e^t e^(-t) = 1`. Neither is in `ba63d6b4`. The log inequality is therefore
   reduced, not proved, and the `sorry` stays.
2. **The mean value inequality on a convex ball.** `mean_value` and `taylor_bound` accept a
   polynomial of one runner only, and there is no multivariable or elementary-function rule. A
   `log(1+u)` cannot even be formed while `u` runs, as its argument is not shown above zero on the
   interval. The analytic `r(x,y)` in `R^4` is outside all of this. This is a non-polynomial
   analytic blocker and the `sorry` stands for it.

## Remaining joins and blockers, recorded explicitly

- **J1 (open, untouched).** H3 (H31 to H33) puts every node of the safe prefix in the weighted
  neighbourhood `|v| <= rho`. A source input, not in scope.
- **J2 (open, untouched).** The form `y+ = D(T)y + r(x,y)`, the gaps, the sizes of `r`, the time
  increments and the weights come from note 184 section 3 by reading. The coupling product
  condition and `|d| <= 2` are part of it.
- **J3-log (reduced, open).** Equivalent to the missing upper bound `e^(x/2) <= 1+x`. Needs a new
  chemlean law (`e^u <= 1/(1-u)`), which ADR 36 defers, and an `exp_add` witness for a zero power.
  Blocks the exit count.
- **J3-MVT (open).** The mean value inequality for the analytic `r` on the convex ball.
  Non-polynomial and multivariable; refused by `taylor-mvt`. Blocks the A4 assembly.
- **Log product (open).** `ln(rho p^-M) <= M ln(1/p)` for `rho <= 1`, and the three-log naming,
  are joins by reading. chemlean has no `log` of a product or a power.

## Status

The J3 log reduction and the count algebra are **CANDIDATE STRICT pending the chemlean follow-up
PR**: machine-checked at `ba63d6b4` (and again at the later `50ac9f02` checkout) and re-checked by
the second checker, but nothing is promoted strict until that PR. The child is **not** closed and
stays proved-conditional and non-strict; the one `sorry` stands. Files touched by this pass: the
target `.chem.py` (five theorems appended), the target `.md` (J3 wording and a new section 7), and
this retry file. No other file was touched; counts of sorries and strict closures in the audit
files, parents, other leaves, chemlean and config are unchanged.
