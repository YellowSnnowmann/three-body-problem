# h5-hyperbolic-max-step: retry at chemlean ba63d6b4

Status: **BLOCKED. No sorry removed. Not candidate strict.** The two sorries in scope
(`ln_one_plus_x_at_least_half_x` and the exact step-size bound that rests on it) are not
derivable from the exp/log facts at this commit. The two note-184 dynamical inputs (J1, J2)
are kept open as required. Nothing is promoted strict.

- Worktree: `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`, branch
  `h-polar-leaves`, base commit `78ba21b` at task start. The shared worktree has since
  advanced with unrelated H7 commits (HEAD `47d7910`); none of those touch this leaf.
- Editable chemlean: `/home/ubuntu/work/three-body-problem/worktrees/chemlean`, main
  `ba63d6b472512d7cc275e7849c7aa8d76eb9db83` (`ba63d6b4`, the merge of PR #129 `gap-vectors`
  after PR #130 `gap-exp-log`).
- Features read: `docs/specs/exp-log.md`, `language.md`, `every-case.md`, `each-n.md`,
  `series.md`, `vectors.md`, `flows.md`, `certificates.md`; ADRs 36, 39, 42, 43.
- Target: `three_bodies/leaves/h5-hyperbolic-max-step.chem.py` and `.md`. Only those and this
  retry file are touched. No count, parent, chemlean or config change.

## The original claims, unchanged

The program keeps all eleven theorems. The four sorries are unchanged:

1. `induction_closed_forward_for_unstable_type` (Step 4 of the `.md`; sequence-level, out of
   this task's scope).
2. `ln_one_plus_x_at_least_half_x`: `ln(1+x) >= x/2` on `(0,1]` (J3 of the `.md`).
3. `exact_return_map_has_the_row_form` (J1, note-184 dynamical input, kept open).
4. `traverse_stays_in_the_neighbourhood` (J2, H3 / note-184, kept open).

The file's hypotheses, conclusions and examples are untouched. The exact step-size bound is
`L = ceil(ln(r0/mu)/ln(1+kappa)) <= 4 ln(r0/mu)/gamma + 1` with `kappa = gamma/2`; it rests on
J3 through `ln(1+gamma/2) >= gamma/4`.

## What the exp/log feature at ba63d6b4 gives

`docs/specs/exp-log.md` and ADR 36 give the checker exactly these facts: `e^P > 0`;
`e^P >= 1 + P`; `e^(a+b) = e^a e^b`; `e^(log P) = P`; `log(e^P) = P`; strict and non-strict
monotonicity of `e` and `log` between two *atoms*; and the one-sided `log P <= P - 1`.

Everything about `log` is one-sided. There is no fact that gives a positive lower bound on a
log. In particular the companion bound `log P >= 1 - 1/P`, the reciprocal law
`log(1/P) = -log P`, the product law `log(PQ) = log P + log Q`, and injectivity of `e` are all
absent. Also, `log_mono` needs its lower argument to be a log *atom*; `log(1)` is rewritten to
the number `0` before the checker sees it, so the fact `x >= 1 -> log x >= 0` cannot be built
from `log_mono`. The prover does not make a new atom to fit a law.

These are not incidental: every route to `log(1+x) >= x/2` from the present facts needs one of
them. The cheapest route is `log(1+x) >= 1 - 1/(1+x) = x/(1+x) >= x/2` on `x <= 1`, which is
exactly the missing companion bound (equivalently `P log P >= P - 1`). The second route, through
`log_mono` with `e^(x/2)`, needs the upper bound `e^(x/2) <= 1+x`, and the feature has only the
lower bound `e^P >= 1 + P`. The third, through `log(1/(1+x))`, needs the reciprocal law.

## Attempts, with exact outputs

All probes ran from the worktree with `uv run chemlean /tmp/h5try/<probe>.chem.py`, so they used
the editable chemlean at `ba63d6b4`.

### Probe 1: the exact original claim

```python
x = unknown("x")
with given(x > 0, x <= 1):
    return show(log(1 + x) >= x / 2)
```

```text
/tmp/h5try/t11.chem.py:7: error: cannot show '- 1/2 x + log(1 + x) >= 0' for every case. It may still be true: split it into smaller steps, or name what helps with show(claim, using=[...])
```

### Probe 2: the companion lower bound and the reciprocal form

```python
with given(x > 0):      return show(log(x) >= 1 - 1 / x)
with given(x > 0, x <= 1): return show(log(1 + x) >= x / (1 + x))
```

```text
/tmp/h5try/t4.chem.py:7: error: cannot show '(1 - x + x log(x)) / (x) >= 0' for every case. It may still be true: split it into smaller steps, or name what helps with show(claim, using=[...])
/tmp/h5try/t5.chem.py:7: error: cannot show '(- x + x log(1 + x) + log(1 + x)) / (1 + x) >= 0' for every case. It may still be true: split it into smaller steps, or name what helps with show(claim, using=[...])
```

### Probe 3: the trivial lower bounds at 1

```python
with given(x >= 1): return show(log(x) >= 0)
with given(x > 0):  return show(log(1 + x) >= 0)
```

```text
/tmp/h5try/t8.chem.py:7: error: cannot show 'log(x) >= 0' for every case. It may still be true: split it into smaller steps, or name what helps with show(claim, using=[...])
/tmp/h5try/t17.chem.py:7: error: cannot show 'log(1 + x) >= 0' for every case. It may still be true: split it into smaller steps, or name what helps with show(claim, using=[...])
```

So even `log` of something shown `>= 1` is not shown `>= 0`; the feature cannot express the
base point `log(1) = 0` as a monotonicity comparison.

### Probe 4: the equivalent exp upper bound

```python
with given(x > 0, x <= 1):
    return show(exp(x / 2) <= 1 + x)
```

```text
/tmp/h5try/t12.chem.py:7: error: cannot show '1 + x - exp(1/2 x) >= 0' for every case. It may still be true: split it into smaller steps, or name what helps with show(claim, using=[...])
```

### Probe 5: how far the exp-log laws do reach

These two are proved and are the useful half of the reciprocal identity:

```python
# A
with given(x > 0, x <= 1):
    return show(exp(log(1 / (1 + x))) * exp(log(1 + x)) == 1)
# B, using A
with given(x > 0, x <= 1):
    return show(exp(log(1 / (1 + x)) + log(1 + x)) == 1,
                using=[exp(log(1 / (1 + x))) * exp(log(1 + x)) == 1])
```

```text
/tmp/h5try/t14a.chem.py: ok (1 theorems; resting 1 on assumptions)
/tmp/h5try/t14b.chem.py: ok (1 theorems; resting 1 on assumptions)
```

The step that is blocked is turning `e^S == 1` (with `S = log(1/(1+x)) + log(1+x)`) into
`S == 0`. With `using=[exp(...) == 1]`:

```text
/tmp/h5try/t14c.chem.py: timeout after 60 s (no output)
/tmp/h5try/t15.chem.py: timeout after 45 s, on show(S >= 0)
/tmp/h5try/t16.chem.py:7: error: cannot show '- log(1/(1 + x)) - log(1 + x) >= 0' for every case
```

This is the exact missing step: `e` is injective, or `log(e^S) = S` together with `e^S = 1`
must give `S = 0`, and no rule joins them because `log(1)` is a number, not a log atom.

### Probe 6: the exact step-size bound is algebra, but rests on two log facts

```python
with given(g > 0, g <= 1 / 8, mu > 0, r0 > mu):
    with given(log(1 + g / 2) >= g / 4):
        with given(log(r0 / mu) >= 0):
            return show(log(r0 / mu) / log(1 + g / 2) <= 4 * log(r0 / mu) / g)
```

```text
/tmp/h5try/t13.chem.py: ok (1 theorems; resting 1 on assumptions)
```

The rational algebra of `L` is machine-checkable. But both inner givens are exactly what the
feature cannot show: `log(1+gamma/2) >= gamma/4` is J3 (concavity), and `log(r0/mu) >= 0` is the
missing base-point rule of Probe 3. So this is not a proof of the step-size bound, and no
conditional version was added to the program.

### Probe 7: `encloses` certifies the number, not the universal claim

`encloses` can follow `u' = v`, `v' = -v^2` from `u = 0, v = 1` (so `u = log(1+t)`,
`v = 1/(1+t)`) and certify `log 2 >= 1/2` at the single exact time `t = 1`:

```python
return encloses([(u, v), (v, -v * v)], start=[u == 0, v == 1], time=1,
                steps=2000, goal=[u > 1 / 2])
```

```text
/tmp/h5try/t10.chem.py: ok (1 theorems; resting 1 on assumptions)
```

With `steps=100` the same goal was refused ("the motion was followed, but not closely enough").
That is a numerical statement about one exact start and one time. It cannot replace the
universal `(0,1]` claim, and offering it would be substituting an example, which the task
forbids. `encloses` also cannot take a symbolic time or a symbolic start.

## Remaining blockers, named

- **J3 `ln(1+x) >= x/2`.** Non-polynomial analytic blocker, and a missing chemlean fact. The
  present exp/log set has only the one-sided `log P <= P - 1`. A sound follow-up chemlean PR
  would add the companion lower bound `log P >= 1 - 1/P` for `P > 0` (equivalently
  `P log P >= P - 1`), with its step, tests and ADR update, and/or allow `log_mono` against the
  constant `log(1) = 0`. From either, Probe 1 closes. This retry did not add it: proofs stay in
  Python and a new rule of proof belongs in chemlean as a reviewable PR.
- **J1 `exact_return_map_has_the_row_form`.** Source join: derivative bounds of the exact return
  map, diagonalisation and weights, change of basis (note 184 sections 3 and 5). Read, not
  derived. Kept open.
- **J2 `traverse_stays_in_the_neighbourhood`.** Source join: H3, note 184 section 2. Kept open.
- **Step 4 induction.** Sequence-level packaging with a symbolic exponent and a finite split
  over rows; out of scope here and unchanged.
- **Exact step-size bound.** Reduces to J3 and to the missing `log(r0/mu) >= 0` base-point rule;
  the algebra is checked in Probe 6, the bound itself is not proved.

## Commands and actual output

Run from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`.

```
$ uv run chemlean three_bodies/leaves/h5-hyperbolic-max-step.chem.py
three_bodies/leaves/h5-hyperbolic-max-step.chem.py: not finished (11 theorems; resting 4 on sorry, 7 on assumptions)

$ uv run chemlean --sorries three_bodies/leaves/h5-hyperbolic-max-step.chem.py
three_bodies/leaves/h5-hyperbolic-max-step.chem.py: not finished (11 theorems; resting 4 on sorry, 7 on assumptions)
  three_bodies/leaves/h5-hyperbolic-max-step.chem.py:94: theorem 'induction_closed_forward_for_unstable_type'
    to show: induction on the segment, shown by hand in h5-hyperbolic-max-step.md section 4
  three_bodies/leaves/h5-hyperbolic-max-step.chem.py:100: theorem 'ln_one_plus_x_at_least_half_x'
    to show: elementary calculus, concavity of ln, used only to turn the node count into 4 ln(r0/mu)/g
  three_bodies/leaves/h5-hyperbolic-max-step.chem.py:106: theorem 'exact_return_map_has_the_row_form'
    to show: dynamical input of note 184 section 3 and 5: derivative bounds of the return map, persistence of z_*(t); no machine check
  three_bodies/leaves/h5-hyperbolic-max-step.chem.py:112: theorem 'traverse_stays_in_the_neighbourhood'
    to show: H3 (notes 184 section 2): a long safe crossing is forced into the local neighbourhood

$ uv run chemlean --proofs /tmp/h5-hyperbolic-max-step-ba63-proofs.json three_bodies/leaves/h5-hyperbolic-max-step.chem.py
three_bodies/leaves/h5-hyperbolic-max-step.chem.py: not finished (11 theorems; resting 4 on sorry, 7 on assumptions)
/tmp/h5-hyperbolic-max-step-ba63-proofs.json: ok (7 theorems about every case, checked again)
```

The counts are unchanged: 11 theorems, 7 on assumptions, 4 on sorry; 7 certificates check
again. No `sorry` was replaced, no hypothesis weakened, no bound widened, no case dropped, and
no example offered in place of the universal claim.

## Files touched

- `three_bodies/leaves/h5-hyperbolic-max-step.md` (a short retry note; statement unchanged)
- `three_bodies/leaves/h5-hyperbolic-max-step.ba63d6b4-retry.md` (this file)

The `.chem.py` is unchanged: nothing in it was proved that removes a sorry. No counts, parents,
chemlean source or config were changed.
