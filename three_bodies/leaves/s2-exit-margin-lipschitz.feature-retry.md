# s2-exit-margin-lipschitz: taylor-mvt feature retry

Date: 2026-12-14. Target: `three_bodies/leaves/s2-exit-margin-lipschitz.chem.py` and its
`.md`. Feature under test: the merged `increases` / `mean_value` / `taylor_bound` rules
([ADR 38](../../../chemlean/docs/adr/0038-intervals-and-taylor-bounds.md),
[docs/specs/intervals.md](../../../chemlean/docs/specs/intervals.md)). Scope: only the scalar
Taylor/MVT/Lipschitz obligations of this leaf. Vector parts were not attempted, and no strict
closure of the child is claimed. The retry was run inside `worktrees/h-polar-leaves`, with the
editable chemlean checkout at `../chemlean`.

## Result

**Blocked.** The feature cannot remove the one sorry in this leaf. There is no separate scalar
Taylor/MVT sorry to remove: the single sorry is a mixed statement whose every part is either
non-polynomial, multivariable, or vector. The `.chem.py` is unchanged: 9 theorems, the same 1
sorry, the same 6 resting on assumptions. Nothing is promoted, not even as a candidate. The child
stays proved-conditional and non-strict.

## Chemlean version and exact outputs

Editable checkout `../chemlean` (the dependency `pyproject.toml` names):

```
$ git -C ../chemlean rev-parse HEAD
6f04e153299ade20f6e562c101820d66d7e436f7
```

That is the `6f04e153` the task names (PR #125 `gap-taylor-mvt`, PR #127 `gap-finite-sets`);
its only working-tree entry is the untracked `.claude/worktrees/`, not code. Commands run from
`/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`, exact output:

```
$ uv run chemlean three_bodies/leaves/s2-exit-margin-lipschitz.chem.py
three_bodies/leaves/s2-exit-margin-lipschitz.chem.py: not finished (9 theorems; resting 1 on sorry, 6 on assumptions)
exit=0

$ uv run chemlean --sorries three_bodies/leaves/s2-exit-margin-lipschitz.chem.py
three_bodies/leaves/s2-exit-margin-lipschitz.chem.py: not finished (9 theorems; resting 1 on sorry, 6 on assumptions)
  three_bodies/leaves/s2-exit-margin-lipschitz.chem.py:90: theorem 'the_gradient_bound_and_the_mean_value_inequality'
    to show: calculus by hand in the md: gradient of E_pair and of |r x v|^2 on the box, then |F(x) - F(c)| <= sup |grad F| |x - c| along the segment, which lies in the convex box
exit=0

$ uv run chemlean --proofs /tmp/s2-exit-margin-lipschitz-feature-proofs.json three_bodies/leaves/s2-exit-margin-lipschitz.chem.py
three_bodies/leaves/s2-exit-margin-lipschitz.chem.py: not finished (9 theorems; resting 1 on sorry, 6 on assumptions)
/tmp/s2-exit-margin-lipschitz-feature-proofs.json: ok (8 theorems about every case, checked again)
exit=0
```

The proofs file re-checks the 8 theorems other than the sorry. This is the same state as before
the retry; nothing was added or removed.

## What the read material says the feature can do

Read in the chemlean checkout: `docs/adr/0038-intervals-and-taylor-bounds.md`,
`docs/specs/intervals.md`, the rules table and intervals line of `docs/specs/language.md`,
`src/chemlean/intervals.py`, and `_is_plain` in `src/chemlean/prover.py`. The new words are:

- `increases(F, by=u, start=a, end=b)` — `F(b) - F(a) >= 0`, for `F` a polynomial.
- `mean_value(f, by=u, start=a, end=b, lower=m, upper=M)` — the MVT as an inequality, for a
  polynomial `f`.
- `taylor_bound(f, by=u, at=a, end=b, order=n, bound=M)` — the polynomial Taylor remainder
  `|f(b) - T(b)| <= M (b-a)^(n+1)/(n+1)!`, for a polynomial `f`.

All three rest on one checker step, `increases`. The bound on the derivative is shown, not taken,
for a runner between the ends. The hard limits, from `_is_plain`, `_bound` and the specs:

- **Polynomials only.** `_is_plain` refuses any atom that is a `square` (a root), `least`,
  `inverse`, `integral`, `trig`, `pi_symbol`, `whole`, or `whole_turn`. A rational function such as
  `1/q` or `1/sqrt(q1^2+q2^2)` is refused.
- **The Taylor/MVT constant must itself be a polynomial.** `_bound` applies `_is_plain` to
  `lower`, `upper` and `bound`, so a square-root-valued constant is refused.
- **One unknown runs.** The ends may not mention the runner and the runner may not have a bound.
  Inside the proof of the rate, every `given` fact that mentions the runner is dropped (the
  `outside` filter in `Increasing.proof`), so a general derivative bound supplied as an outer
  hypothesis about the state cannot be carried in.
- **No vectors.** The language has no vector term former, no norm, no gradient, no supremum, and
  no vector-valued map.
- **No elementary or rational functions.** ADR 38 leaves `exp`, `log`, `sin`, `cos`, and rational
  functions for later, the rational case together with a proof that the denominator is not zero.

## The exact sorry, and why the feature cannot reach it

The only sorry is at `three_bodies/leaves/s2-exit-margin-lipschitz.chem.py:90`,
`the_gradient_bound_and_the_mean_value_inequality`. Its text stands for two things, joined:

1. the gradient formulas for `E_pair` and for `|r x v|^2` on the box;
2. `|F(x) - F(c)| <= sup |grad F| |x - c|` along the segment, which lies in the convex box.

Neither part is reachable:

- **`E_pair` is rational in a root.** `E_pair = (1/2) n |v|^2 - k/|r|`, and `|r|` is a square root
  in the coordinates. So `E_pair` carries both a `square` atom and an `inverse` atom, and
  `_is_plain` refuses it. Probe (`/tmp`):
  `error: the function has to be a polynomial in unknowns`. The same refusal holds for the pair
  gap `1/|q|` and for the root `|q|` itself.
- **The constants are not polynomials.** `L_E = c sqrt(n^2 V^2 + k^2/d^4)` and
  `L_f = c Delta V sqrt(Delta^2+V^2)/kappa` both carry a square root. Even a polynomial surrogate
  cannot take them as the Taylor bound: probe (`/tmp`), with `bound = Delta V sqrt(Delta^2+V^2)`,
  gives `error: the bound has to be a polynomial in unknowns`.
- **The MVT is multivariable and directional.** `increases` differentiates a polynomial by a
  single runner and holds every other unknown fixed. The leaf's step moves the whole state
  `z -> x` along a segment in a convex subset of state space, takes a full gradient, and bounds it
  by a supremum over `K`. There is no term former for a gradient, a vector, a supremum, or a
  segment on which several coordinates move at once. A derivative bound supplied as a `given`
  about the state is dropped inside the interval run; a probe that does this is refused as false
  on a concrete path, which is exactly the dropped-given behaviour.
- **The `|r x v|^2` part is vector in space.** In the plane it is a component polynomial, and in
  space its gradient is still a polynomial in the components, but the bilinear cross-product
  bound `|B(dr,v)+B(r,dv)| <= |dr||v|+|r||dv|`, the Lagrange identity in space, and the vector
  norm are all vector steps. The gap map already marks this child **TM + VE**; taylor-mvt alone
  cannot finish it, and the task explicitly leaves the vector parts out of scope.
- **No strict form.** `increases` gives `>=`, not `>`. The leaf's `jx > 0` step is already a
  separate checked order theorem, so this is not where the sorry sits, but the feature supplies no
  strict form for a future scalar MVT.

## What is already machine-checked, and what is not

- The scalar algebra already in the file (the plane Lagrange identity, the two-term
  Cauchy-Schwarz, the row norms, the pair floor `n/k = 1/(ma+mb)`, and the order step
  `a_margin_at_the_centre_beyond_the_loss_is_a_margin_at_every_point`) is checked and is not a
  Taylor/MVT claim. `lagrange_identity_in_the_plane` and `cauchy_schwarz_for_two_terms` are exact
  polynomial identities, not interval steps.
- The scalar Lipschitz inequalities that the margin needs (reverse triangle for squares, the
  speed square `|v1^2-v2^2| <= 2V|v1-v2|`, `|1/r1-1/r2| <= |r1-r2|/d^2`, the radial halves of
  `E_pair`, and the `R` slot) are **not** in this file. They are proved in the sibling
  `b4-m1-margin-c8-l1-l2-l3-launch-chain.chem.py` by direct elementary inequalities, not by
  taylor-mvt, and that is a different leaf. Adding them here would change the theorem count, which
  this task forbids, and would still not discharge the sorry's general gradient formula and
  multivariable mean value inequality.

## Attempts and why they do not count

- **Scalar surrogate polynomial.** `mean_value(A*u**2, ...)` with a nonnegative coefficient is
  shown by the feature (probe: ok, resting on assumptions). But `A*u**2` is not `E_pair` or
  `|r x v|^2`; substituting it would replace the claim by an example and add a convenient
  antecedent, which the project rules forbid.
- **A polynomial quartic in the segment parameter.** Written with a parameter `t`, the plane
  floor `|r(t) x v(t)|^2` is a quartic in `t`, so `taylor_bound` could in principle take it. But
  the leaf's constant `L_f` has a square root (refused as `bound`), the supremum is over the
  convex box and not expressible, and the space case and `E_pair` remain outside the feature. This
  does not amount to the sorry.
- **Splitting the sorry into a scalar sorry and a vector sorry.** No scalar part is provable by
  the feature (each is rational or multivariable), so the split would not remove anything; it
  would also change the theorem count, and it could look like narrowing the claim.
- **The direct elementary Lipschitz route of the sibling leaf.** It proves the scalar Lipschitz
  pieces without a mean value theorem, but it is not this feature, it lives in another leaf, and
  it does not prove the gradient formulas or the multivariable MVT that the sorry states. Porting
  it is out of this retry's scope and forbidden by the counts rule.

## Missing feature or mathematics for the exact step

- **A multivariable mean value inequality on a segment in a convex subset of R^N**, with a
  gradient, a supremum over the set, and a vector state. chemlean has one runner, no vector, no
  gradient and no supremum.
- **Taylor/MVT for a rational scalar function**, here `E_pair` in `|r|` (a root and an inverse),
  with a proof that the denominator is not zero on the interval. ADR 38 lists the rational
  function, with a nonzero-denominator proof, as left for later; the elementary functions are left
  for later too.
- **A Taylor/MVT constant that is not a polynomial.** The leaf's `L_E` and `L_f` contain square
  roots. `_bound` requires a plain polynomial, so the natural constant cannot even be written.
- **Vector support** for the space Lagrange identity, the cross-product bilinear bound, the
  reverse triangle for the vector norm, and `dist(.,Sigma_A)`. This is the **VE** half of the
  child's gap, explicitly outside this retry.
- The mathematics of the step is standard textbook calculus (mean value theorem, chain rule,
  Lagrange identity); the missing item is the language rule, not an open theorem. No external
  source was read for this retry.

## Status

Blocked for the taylor-mvt feature. The sorry `the_gradient_bound_and_the_mean_value_inequality`
at `three_bodies/leaves/s2-exit-margin-lipschitz.chem.py:90` is left exactly as it was. No sorry
was removed, so no CANDIDATE STRICT is claimed, even pending a chemlean follow-up PR, and nothing
is promoted. The child remains proved-conditional and non-strict. Only this retry file was
written; the leaf's `.chem.py` and `.md`, the theorem counts, parents, other leaves, chemlean and
config are unchanged.

Sources read: chemlean ADR 38, `docs/specs/intervals.md`, `docs/specs/language.md` (rules table
and intervals line), `src/chemlean/intervals.py`, `_is_plain` in `src/chemlean/prover.py`; this
leaf's `.chem.py` and `.md`; `m1-extract-s2-exit-margin-lipschitz.md`; the sibling
`b4-m1-margin-c8-l1-l2-l3-launch-chain.chem.py` for the direct scalar Lipschitz route, which is
not used here. No paper was read; section 8's float run remains a guess and decides nothing.
