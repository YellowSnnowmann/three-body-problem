# m2-turn-margin-formula: taylor-mvt feature retry

Date: 2026-12-14. Target: `three_bodies/leaves/m2-turn-margin-formula.chem.py` and its `.md`.
Feature under test: the merged `increases` / `mean_value` / `taylor_bound` rules
([ADR 38](../../../chemlean/docs/adr/0038-intervals-and-taylor-bounds.md),
[docs/specs/intervals.md](../../../chemlean/docs/specs/intervals.md)). Scope: only the scalar
Taylor/MVT remainder obligations. Vector parts were not attempted, and no strict closure of the
child is claimed. Run inside `worktrees/h-polar-leaves`.

## Result

**Blocked.** The one scalar Taylor/MVT remainder sorry in this leaf cannot be removed by the
merged feature. The `.chem.py` is unchanged: 6 theorems, the same 2 on sorry, the same 4 on
assumptions. Nothing is promoted, not even as a candidate. The leaf stays `proved-conditional`
and the child stays non-strict.

The other sorry, `jacobi_split`, is the exact Jacobi energy split. It is an algebraic identity,
not a Taylor/MVT remainder, so it is outside this retry's scope and was left alone.

## Chemlean version and exact outputs

Editable checkout (`pyproject.toml` names `../chemlean`; the imported module resolves to the same
real path, `/home/ubuntu/work/chemlean/src/chemlean`):

```
$ git -C ../chemlean rev-parse HEAD
6f04e153299ade20f6e562c101820d66d7e436f7
```

That is the `6f04e153` the task names (PR #125 `gap-taylor-mvt`, PR #127 `gap-finite-sets`). Its
only working-tree entry is the untracked `.claude/worktrees/`, not code. Commands run from
`/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`, exact output:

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

$ uv run chemlean --proofs /tmp/m2-turn-margin-formula-feature-proofs.json three_bodies/leaves/m2-turn-margin-formula.chem.py
three_bodies/leaves/m2-turn-margin-formula.chem.py: not finished (6 theorems; resting 2 on sorry, 4 on assumptions)
/tmp/m2-turn-margin-formula-feature-proofs.json: ok (4 theorems about every case, checked again)
EXIT=0
```

The proofs file re-checks the 4 theorems that do not rest on a sorry. This is the same state as
before the retry; nothing was added or removed.

## The exact open step

`three_bodies/leaves/m2-turn-margin-formula.chem.py:39`, theorem `tide_is_small`. The docstring
claim is

> `|tide| <= G m_k n r^2 / (R - max(alpha, beta) r)^3`, `n = m_i m_j / (m_i + m_j)`.

Its proof is the scalar Taylor step of section 2 of the `.md`: for `g(t) = 1/|Y + t q|`, a
second-order Taylor bound with the first-order terms cancelling, so

    |g(t) - g(0) - t g'(0)| <= (t^2 / 2) sup |g''| <= t^2 r^2 / (R - |t| r)^3,

the last step using the Hessian norm `2/|x|^3` (the vector part, out of scope). The scalar step is
the Taylor remainder. It is still a `sorry`, unchanged.

## What the feature can do

Read in the chemlean checkout: `docs/adr/0038-intervals-and-taylor-bounds.md`,
`docs/specs/intervals.md`, and `src/chemlean/intervals.py`. The merged words are:

- `increases(F, by=u, start=a, end=b)` — `F(b) - F(a) >= 0`.
- `mean_value(f, by=u, start=a, end=b, lower=m, upper=M)` — MVT as an inequality.
- `taylor_bound(f, by=u, at=a, end=b, order=n, bound=M)` — the polynomial Taylor remainder.

All three require `F` / `f` to be a **polynomial in unknowns** (`_is_plain`), and the bound to be a
polynomial too (`_bound`). ADR 38 puts them plainly: "The step. ... a polynomial `F` in unknowns"
and under "Left for later: A rational function, with a proof that its denominator is not zero on
the interval." The function here is not rational; it is worse, a reciprocal square root.

## Why the feature cannot state this step

The scalar function is `g(t) = (R^2 + 2 t (Y.q) + t^2 r^2)^(-1/2)`: a reciprocal square root of a
quadratic in the runner `t`. That is not a polynomial, not a rational function, and its
denominator is a square root. Two probes in `/tmp` (not part of the leaf) mark the boundary exactly:

```
$ uv run chemlean /tmp/probe_taylor2.chem.py
/tmp/probe_taylor2.chem.py:15: error: the function has to be a polynomial in unknowns
EXIT=0
```

That probe is `taylor_bound(u**4 / R, by=u, at=0, end=b, order=2, bound=24 * b / R)` — an
otherwise-polynomial `u^4` times the reciprocal of a *constant* unknown `R`. Even that is refused,
because `_is_plain` refuses an inverse atom. An explicit one-dimensional version here:

```
$ uv run chemlean /tmp/probe_taylor.chem.py
/tmp/probe_taylor.chem.py:15: error: division by u + R, which could be zero; say when it is not, as in `with given(x > 0):`
EXIT=0
```

That probe is `taylor_bound(1 / (R + u), by=u, ...)`. A `1/|x|`-type function cannot even be
*constructed* as a polynomial formula with the runner in the denominator, let alone handed to the
rule. `sqrt` is no help: a `sqrt` term is an `_is_plain` refusal too, and a square-root-valued
bound is refused by `_bound`. So the feature has no way to express the function whose remainder
is wanted.

The vector part (Hessian operator norm `2/|x|^3`) was not attempted, as instructed; it is a
separate `vectors` gap of this leaf in `CHEMLEAN-GAP-MAP.md`.

## Missing feature or mathematics

1. **A Taylor/MVT rule for a non-polynomial scalar function.** The needed function is the
   reciprocal square root of a quadratic, `(R^2 + 2 t (Y.q) + t^2 r^2)^(-1/2)`, on an interval
   where the quadratic is bounded below. A follow-up chemlean PR would need its part in
   `certificates.py`, its tests, and an ADR — for example, a `sqrt` rule with derivative bounds
   shown by the search, or a Newton/binomial remainder for `(1 + s)^(-1/2)`. ADR 38's left-for-later
   item, "a rational function", would still not cover the square root.
2. **The Hessian norm** `||D^2(1/|x|)|| = 2/|x|^3` (eigenvalues `2 lambda`, `-lambda` of
   `(3 x x^T - |x|^2 I)/|x|^5`). This is the `vectors` part and is out of scope here.

## What is not done, and why

The same tide bound is also handled *without* Taylor, by exact algebra, in
`three_bodies/leaves/b4-m1-margin-a1-turn-sandwich-jacobi-split.chem.py` ("no Taylor remainder, no
mean value inequality"). That program has no sorry, but it is not strict either: it reports
`ok (45 theorems; resting 38 on assumptions)`, and its tide inequalities take their geometric
inputs as `given`s. That route is not the taylor-mvt feature, it duplicates an existing leaf, and
adopting it here would replace the proof strategy rather than exercise the feature. It would also
need the geometric range `7/8 <= d_i/R <= 9/8`, which comes from the vector join. It was not done.

## State of the target, unchanged

- Only the target's own files are touched: nothing in the `.chem.py` and nothing in the `.md` was
  changed; this retry note is the only new file.
- No count, parent, other leaf, chemlean file, or config was changed.
- No float run is used. No source is quoted here without being marked.
