# s2-jacobi-change-map retry at chemlean ba63d6b4

Historical status at `ba63d6b4`: **CANDIDATE STRICT pending the chemlean follow-up PR.**
The follow-up has now merged. The same scoped package passes fresh program, `--sorries`, and
certificate checks at `50ac9f02`; see `s2-jacobi-change-map.50ac9f02-recheck.md`. This admits
only the reviewed exact-algebra/vector-matrix micro-package, not S2 or a parent.
The full stated vector and matrix obligations of the Jacobi change map are now mechanized with
chemlean's fixed-size vectors and small matrices (ADR 42), not only their scalar components. The
eleven original theorems are kept unchanged. Thirteen vector/matrix theorems are added. No
`sorry` was present and none was removed; the program still has no `sorry`.

- Worktree: `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`
- chemlean main: `ba63d6b472512d7cc275e7849c7aa8d76eb9db83` (`ba63d6b4`)
- Target: `three_bodies/leaves/s2-jacobi-change-map.chem.py` and `.md`
- Features used: `vector`, `matrix`, `dot`, `cross`, `det`, `transpose`, `@`, and vector/matrix
  `==` at this commit (ADR 42, merged as "gap-vectors").
- Counts, parents, chemlean, and config were not changed.

## What was done

The old `.md` listed three joins by reading: the scalar-to-vector polarisation, `L' = L`, and the
matrix identity `A^T W' A = W`. All three are now claims in the program, written with vectors and
matrices. The added theorems are:

1. `the_change_map_on_vectors` — `q' = Y + (m_j/kappa) q` and
   `Y' = (m_i M/(kappa kappa')) q - (m_k/kappa') Y` as vector identities in `R^3`, with the
   positions as vectors. Every Cartesian component is checked at once.
2. `the_third_gap_on_vectors` — `x_k - x_j = Y - (m_i/kappa) q` as a vector identity.
3. `the_map_is_A_tensor_I2` — `A (x) I_2` built as a 4x4 matrix and applied to the stacked vector
   `(q, Y)`, for `d = 2`.
4. `the_map_is_A_tensor_I3` — the same block map as a 6x6 matrix, for `d = 3`.
5. `the_determinant_is_minus_one_by_matrix` — `det A = -1` with `A` built as a matrix.
6. `the_inverse_map_is_the_swap` — `A @ B = I` and `B @ A = I` for `B = [[c, 1], [b, -a]]`.
7. `the_metric_on_vectors_in_the_plane` — `n dot(q,q) + f dot(Y,Y) = n' dot(q',q') + f' dot(Y',Y')`
   in `R^2`: the polarisation step, mechanized with `dot`.
8. `the_metric_on_vectors_in_space` — the same in `R^3`.
9. `the_metric_identity_as_matrices` — `transpose(A) @ W' @ A == W` as one matrix identity.
10. `angular_momentum_is_carried_on_vectors` — `n (q x q.) + f (Y x Y.) = n' (q' x q.') +
    f' (Y' x Y.')` in `R^3`, with `cross`; the primed positions and velocities are the block map
    applied to `(q, Y)` and `(q., Y.)`.
11. `inertia_is_the_weighted_square_on_vectors` — `m_i |x_i|^2 + m_j |x_j|^2 + m_k |x_k|^2 =
    n |q|^2 + f |Y|^2` in `R^3`, with `dot` and the supplied position formulas.
12. `the_characteristic_polynomial_by_matrix` — `det(A^T A - lam I) = lam^2 - F^2 lam + (det A)^2`
    for a general 2x2 matrix, with `transpose`, `@`, and `det`.
13. `the_characteristic_polynomial_of_A_by_matrix` — its specialization to
    `A = [[a, 1], [b, -c]]`, using `(det A)^2 = 1`.

Every original hypothesis and conclusion is preserved. The old scalar theorems and their `given`
hypotheses are untouched. The added vector/matrix theorems take the same mass positivity
`given(mi > 0, mj > 0, mk > 0)`; the `example` inside `given` is a prover hint, not a changed
hypothesis. Unknowns use plain identifier names only. No case is dropped and no claim is bent. No
hand proof is counted as a theorem.

`ruff check` and `ruff format --check` pass on the target file. Two pre-existing lint complaints in
the original scalar code (`SIM300` on `0 < b`) and the new matrix code were fixed by reordering the
same claims; no claim changed.

## Commands and actual output

Run from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`.

```
$ uv run chemlean three_bodies/leaves/s2-jacobi-change-map.chem.py
three_bodies/leaves/s2-jacobi-change-map.chem.py: ok (24 theorems; resting 18 on assumptions)

$ uv run chemlean --sorries three_bodies/leaves/s2-jacobi-change-map.chem.py
three_bodies/leaves/s2-jacobi-change-map.chem.py: ok (24 theorems; resting 18 on assumptions)

$ uv run chemlean --proofs /tmp/s2-jacobi-change-map-ba63-proofs.json three_bodies/leaves/s2-jacobi-change-map.chem.py
three_bodies/leaves/s2-jacobi-change-map.chem.py: ok (24 theorems; resting 18 on assumptions)
/tmp/s2-jacobi-change-map-ba63-proofs.json: ok (24 theorems about every case, checked again)
```

`--sorries` lists no `sorry`. The theorem count rose from 11 to 24 (13 added). The resting-on-
assumptions count rose from 6 to 18; the twelve new vector/matrix theorems that divide by the
masses rest on `given(mi > 0, mj > 0, mk > 0)`, and the general 2x2 characteristic polynomial
needs no assumption. The second checker accepts all 24 certificates.

## Remaining joins and blockers, named

- **Vector/matrix compilation join (ADR 42, by reading).** `dot`, `cross`, `det`, `@`, and
  `transpose` are compiled to scalar formulas in chemlean's `vectors.py`; the checker reads only
  the scalar claim. ADR 42 records the tests that pin the compilations down. This is a source-level
  reading of the feature, not proved in this leaf.
- **Physical reading (by hand).** The program checks the exact algebra relating `q`, `Y`, `L`, and
  the positions. That these are the mechanical quantities of the three-body problem is read, not
  proved.
- **Square-root norm identifications (non-polynomial).** `r = |.|` for the three gaps needs a
  square root. The vector differences are now checked; the passage to a length stays analytic.
- **Spectral and operator-norm statements (non-polynomial analytic blocker).** The identification
  of the Euclidean norm of `A (x) I_d` with `sigma_1(A)`, the singular-value formula, the
  monotonicity of `sigma_1` in `F^2`, and the extraction of `phi` are not polynomial or
  exact-algebraic claims. The polynomial and order facts behind them are checked
  (`the_frobenius_square_is_at_most_three`, `the_characteristic_polynomial_by_matrix`), but
  `sigma_1 <= phi` is stated as an analytic conclusion, not as a theorem here.
- **Kinetic-energy transfer along a motion (external analysis).** `u.' = A u.` and
  `2T = n|q.|^2 + f|Y.|^2` carried along a motion is a differentiation reading. The algebraic
  quadratic-form identity is checked.
- **Enclosure and width statements (structural).** The operator-norm-1 isometry of the weighted
  norms, the enclosure width exactly `w`, and the `sqrt(2d)` and `sqrt(max/min)` coordinate-box
  factors are statements about enclosures and boxes, not algebra.
- **Sources.** None read. Whittaker and Szebehely were not read, and nothing here rests on them.

## What would promote this

The remaining blockers are not gaps in the stated exact algebra: they are the vector/matrix
compilation join (already tested in chemlean under ADR 42), the physical reading, and the
non-polynomial analytic steps. Promotion to strict needs the chemlean follow-up PR for the vectors
and small matrices feature and an independent review of this mechanization. Until then this is
**CANDIDATE STRICT**, not promoted strict. `S2` stays open.
