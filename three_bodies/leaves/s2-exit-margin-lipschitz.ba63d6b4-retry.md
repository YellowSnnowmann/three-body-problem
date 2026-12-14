# s2-exit-margin-lipschitz: vectors feature retry

Date: 2026-12-14. Feature under test: **vectors** at chemlean main `ba63d6b4`
(full hash `ba63d6b472512d7cc275e7849c7aa8d76eb9db83`, "Merge pull request #129 from
tinyhumansai/gap-vectors"). Scope: only the exact vector norm / gradient / Cauchy-Schwarz
micro-obligations of `three_bodies/leaves/s2-exit-margin-lipschitz.chem.py` and its `.md`. The
non-polynomial Taylor and multivariable mean-value step was not in scope. No hand proof counts.

Read in the chemlean checkout: `docs/specs/vectors.md`, ADR 42
(`docs/adr/0042-vectors-as-scalar-formulas.md`), `docs/specs/exp-log.md`, ADR 36
(`docs/adr/0036-exp-and-log-of-an-unknown.md`), the rules table and vector row of
`docs/specs/language.md`, `docs/specs/intervals.md`, and `_is_plain` / `intervals._bound` at the
named commit. Also read: this leaf's `.chem.py` and `.md`, and
`m1-extract-s2-exit-margin-lipschitz.md` (the `D-LAG` and `D-DIST` rows). No paper was read. The
section 8 float run remains a guess and decides nothing.

## Result

**CANDIDATE STRICT pending the chemlean follow-up PR, for the vector micro-obligations only. Not
promoted strict. The child is not closed.**

- The nine original theorems, their hypotheses, and the one `sorry` are kept unchanged (the
  `sorry` is still at line 92).
- Eight exact vector theorems are added at the end of the program. They mechanize the leaf's VE
  joins: the space Lagrange identity, the cross-product norm bound, Cauchy-Schwarz for vectors,
  the triangle and reverse triangle, the exact row-combination square, and the squared norms of
  the two gradient blocks.
- No `sorry` was proved, so none was removed. The `sorry` is one mixed statement (gradient
  formulas **and** the multivariable mean-value inequality); the vector feature reaches only its
  exact norm algebra, not the derivative identification or the analytic step.
- The child stays proved-conditional and non-strict: 17 theorems, resting 1 on `sorry`, 7 on
  assumptions. Counts of sorries and strict closures in the audit files, parents, chemlean, and
  config were not changed.

## Chemlean version and exact outputs

The editable checkout `../chemlean` is at `ba63d6b4`; its only working-tree entry is the
untracked `.claude/worktrees/`, not code. Commands run from
`/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

```
$ uv run chemlean three_bodies/leaves/s2-exit-margin-lipschitz.chem.py
three_bodies/leaves/s2-exit-margin-lipschitz.chem.py: not finished (17 theorems; resting 1 on sorry, 7 on assumptions)
exit=0

$ uv run chemlean --sorries three_bodies/leaves/s2-exit-margin-lipschitz.chem.py
three_bodies/leaves/s2-exit-margin-lipschitz.chem.py: not finished (17 theorems; resting 1 on sorry, 7 on assumptions)
  three_bodies/leaves/s2-exit-margin-lipschitz.chem.py:92: theorem 'the_gradient_bound_and_the_mean_value_inequality'
    to show: calculus by hand in the md: gradient of E_pair and of |r x v|^2 on the box, then |F(x) - F(c)| <= sup |grad F| |x - c| along the segment, which lies in the convex box
exit=0

$ uv run chemlean --proofs /tmp/s2-exit-margin-lipschitz-ba63-proofs.json three_bodies/leaves/s2-exit-margin-lipschitz.chem.py
three_bodies/leaves/s2-exit-margin-lipschitz.chem.py: not finished (17 theorems; resting 1 on sorry, 7 on assumptions)
/tmp/s2-exit-margin-lipschitz-ba63-proofs.json: ok (16 theorems about every case, checked again)
exit=0
```

The proofs file re-checks the 16 theorems other than the `sorry`. Exit 0 does not mean strict
completion: the checker says `not finished`, and the sole `sorry` is listed above. On the target
file, `uv run ruff check` and `uv run ruff format --check` both pass.

## What the vectors feature provides

`docs/specs/vectors.md` and ADR 42 say: a vector is a fixed list of scalar formulas, and every
operation is worked out entry by entry into ordinary scalar formulas, which the existing prover
and checker already handle. The words are `vector`, `matrix`, `dot`, `cross`, `norm_squared`,
`det`, `transpose`, `@`, and entry reading. The hard limits:

- **Fixed size.** The size is fixed when the vector is made. There is no vector of unknown size.
- **No norm atom.** There is no `norm`; a length is written `sqrt(norm_squared(u))`. The root is
  the ordinary root the prover already knows, with its usual bounds.
- **No order on vectors.** A claim of order is written on `norm_squared` or on a `dot`.
- **No derivative, gradient, or vector field.** A vector is data, not a function. There is no term
  former for a gradient, a supremum, a segment, or a directional derivative.
- **Scalar scaling only.** `u * k` scales; a vector times a vector with `*` is refused.
- The compilation of `cross`, `dot`, `det` into scalar formulas is a join by reading; the tests
  narrow it, and the checker sees only the resulting scalar claim.

So the feature proves exact polynomial vector identities and inequalities, including ones with
`sqrt(norm_squared(...))`. It does not supply the two analytic parts of this leaf's `sorry`.

## The eight added theorems

They are appended after the original program, which is untouched. Unknown names are plain
identifiers (`r1`, `r2`, `r3`, `v1`, `v2`, `v3`, `al`, `be`, `nred`, `kprod`); no name has a
newline, space, or operator.

| theorem | exact claim | section it supports |
| --- | --- | --- |
| `lagrange_identity_in_space` | `|r x v|^2 = |r|^2 |v|^2 - (r.v)^2` in `R^3` | 4.3, `D-LAG` |
| `the_cross_product_is_at_most_the_product_of_the_lengths` | `|r x v|^2 <= |r|^2 |v|^2` | 4.3, `D-LAG` |
| `cauchy_schwarz_for_vectors` | `(r.v)^2 <= |r|^2 |v|^2` | 4.3 |
| `the_triangle_inequality_for_the_vector_norm` | `|r + v| <= |r| + |v|` | 4.3, 4.4 |
| `the_reverse_triangle_inequality_for_the_vector_norm` | `|r| <= |r - v| + |v|`, and with `r`, `v` swapped | 4.4, `D-DIST` |
| `the_squared_norm_of_a_row_combination_expands` | `|al r + be v|^2 = al^2|r|^2 + 2 al be r.v + be^2|v|^2` | 4.3 row step |
| `the_floor_gradient_squared_norm` | with `G = |r x v|^2`, `|grad G|^2 = 4|r x v|^2(|r|^2+|v|^2)` | 4.3 gradient algebra |
| `the_pair_energy_gradient_squared_norm` | `|(k r/|r|^3, n v)|^2 = k^2/|r|^4 + n^2|v|^2`, for `|r| > 0` | 4.2 gradient algebra |

Every original hypothesis and conclusion is preserved. The original nine theorems are unchanged
except that one pre-existing 105-character line was wrapped by `ruff format`; the claim on it is
identical. No case is dropped, no claim is widened, and no example is substituted. The seven
assumptions are the original six `given(...)` mass hypotheses plus `given(norm_squared(rv) > 0)`
for the pair-energy gradient identity, where the division by `|r|^4` needs it.

The `--proofs` file holds 16 theorem records (all but the `sorry`), each checked again by the
second checker. This is the same certificate format as any scalar theorem; the vector claims
compile to scalar formulas and need no new checker step (ADR 42).

## The exact sorry, and why vectors cannot remove it

The only `sorry` is `the_gradient_bound_and_the_mean_value_inequality` at
`three_bodies/leaves/s2-exit-margin-lipschitz.chem.py:90`. It stands for two joined things:

1. the **gradient formulas** for `E_pair` and for `|r x v|^2` on the box;
2. `|F(x) - F(c)| <= sup |grad F| |x - c|` along the segment, which lies in the convex box.

Neither is reachable with vectors at `ba63d6b4`:

- **A vector is data, not a function.** `vector(...)` builds a list of scalar formulas. There is
  no term former for a derivative, a gradient, a vector field, a supremum over a set, or the
  movement of several coordinates along a segment. The `sorry`'s step 2 is exactly that.
- **The scalar Taylor and mean-value rules are polynomial and one-runner only.** `_is_plain`
  refuses a root, an inverse, a log, and other atoms; `intervals._bound` applies the same test to
  the bound. Fresh refusals at `ba63d6b4` (probes in `/tmp/s2probe/`):

```
$ uv run chemlean /tmp/s2probe/mvtrefuse.chem.py
/tmp/s2probe/mvtrefuse.chem.py:9: error: the function has to be a polynomial in unknowns
exit=1
$ uv run chemlean /tmp/s2probe/boundrefuse.chem.py
/tmp/s2probe/boundrefuse.chem.py:9: error: the upper bound has to be a polynomial in unknowns
exit=1
```

  `E_pair = (1/2) n |v|^2 - k/|r|` carries a root and an inverse in the coordinates, so it is
  refused as the function of a mean-value or Taylor step, and the leaf's constants `L_E` and `L_f`
  carry square roots, so they are refused as bounds. The merged `exp-log` feature does not help:
  `E_pair` has no `exp` or `log`.
- **The added vector theorems are not the `sorry`'s conclusion.** The gradient-norm theorems are
  exact identities about named blocks, not proofs that the blocks are derivatives. The summed
  bilinear cross bound `|B(dr,v)+B(r,dv)| <= |dr||v|+|r||dv|` is still hand; only its exact
  ingredients (cross norm bound, triangle, Cauchy-Schwarz, row expansion) are checked. Rewriting
  line 92 into a vector-only claim would drop the analytic conclusion, which the rules forbid.

The probes below were written in `/tmp/s2probe/` (not in the repo) to confirm each added claim
and the two refusals before touching the target. The target's own fresh runs are the three
commands above.

```
$ uv run chemlean /tmp/s2probe/vec.chem.py
/tmp/s2probe/vec.chem.py: ok (5 theorems)
$ uv run chemlean --proofs /tmp/s2probe-vec-proofs.json /tmp/s2probe/vec.chem.py
/tmp/s2probe-vec-proofs.json: ok (5 theorems about every case, checked again)
$ uv run chemlean /tmp/s2probe/floorgrad.chem.py
/tmp/s2probe/floorgrad.chem.py: ok (1 theorems)
$ uv run chemlean /tmp/s2probe/vec10.chem.py
/tmp/s2probe/vec10.chem.py: ok (2 theorems; resting 1 on assumptions)
$ uv run chemlean --proofs /tmp/s2probe-vec10-proofs.json /tmp/s2probe/vec10.chem.py
/tmp/s2probe-vec10-proofs.json: ok (2 theorems about every case, checked again)
```

Two further bounds were **not** found by the prover as stated and are not claimed: the summed
bilinear cross bound, and `|al r + be v|^2 <= (al^2+be^2)(|r|^2+|v|^2)` as one step (its exact
square is `the_squared_norm_of_a_row_combination_expands`, which is checked). A future proof would
split them into the checked square identity plus the checked Cauchy-Schwarz and triangle steps.

## Remaining joins and blockers, recorded explicitly

- `D-MVT`: the multivariable mean value inequality on the convex box, and `C^1` where gaps are at
  least `d`. Outside chemlean. **Blocks the child; the `sorry` stands for it.**
- `D-GRAD`: the gradient formulas are derivatives by hand. The exact squared-norm algebra is now
  checked in `the_floor_gradient_squared_norm` and `the_pair_energy_gradient_squared_norm`, but
  the identification with the derivative is not. **Blocks the child.**
- `D-LAG`: the space Lagrange identity and the cross norm bound are now checked; the summed
  bilinear cross bound remains a hand step.
- `D-DIST`: the two halves of the reverse triangle for the vector norm are now checked; the
  distance to `Sigma_A` is still a reading of an infimum over a set.
- `D-KIN`, `D-PAIR`, `D-SPEC`, `D-NORM`: per-pair kinetic decomposition, the physical reading of
  the Jacobi rows, the spectral-norm route, and the weighted-to-plain norm conversion remain joins
  by reading or remarks. Vectors do not check the physical identification.
- `D-A`: `A(x)` is still undefined in the repo; H-A is a structural hypothesis.
- `D-LABEL`, `D-BOX`, `D-VEL0`: H-label (fixed far body), H-box (interval arithmetic on the
  enclosure), and H-vel (`H <= 0` on all of `K`) are structural or external checks, not vector
  algebra.
- `D-FLOAT`, `D-SCOPE`: the section 8 float run is a guess; section 7 (one launch, M1 open) is
  scope, not an implication.
- Source joins: `the_end_state.chem.py` does not define a vector margin; the margin vector is a
  reading of the task text. The pair-floor reading of `s_ij, n_ij, k_ij` is a join. No source was
  read for this retry.

## Status

The vector micro-obligations are **CANDIDATE STRICT pending the chemlean follow-up PR**: they are
machine-checked at `ba63d6b4` and re-checked by the second checker, but nothing is promoted strict
until that PR. The child is **not** closed and stays proved-conditional and non-strict; the one
`sorry` at line 92 is unchanged. Files touched: the target `.chem.py` (eight theorems appended and
one pre-existing line wrapped), the target `.md` (counts and the vector join statements updated,
section 9 added), and this retry file. No other file was touched; counts of sorries and strict
closures in the audit files, parents, other leaves, chemlean, and config are unchanged.
