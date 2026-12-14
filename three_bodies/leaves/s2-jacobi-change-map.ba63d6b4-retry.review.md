# Independent review: s2-jacobi-change-map at ba63d6b4

`candidate=true`

Status: **CANDIDATE STRICT pending the chemlean follow-up PR. Not promoted strict now.**

The scoped retry is accepted for the stated Jacobi change-map algebra and its new vector/matrix
formulations. The editable chemlean checkout was freshly confirmed at
`ba63d6b472512d7cc275e7849c7aa8d76eb9db83` (`ba63d6b4`, branch `main`). This does not close S2,
the encounter/transfer parent, or any analytic or physical-reading obligation.

## Claim-scope audit

- All eleven original theorem names remain. The only original conclusion whose source text changed
  is `show(0 < b)` becoming `show(b > 0)` in `the_entries_lie_in_the_unit_interval`; these are the
  same strict inequality. The original hypotheses and other conclusions are unchanged. No bound
  was widened, no mass case was dropped, and no numerical example was substituted for a general
  claim.
- Thirteen theorems were added. They state the intended `R^3` change map and third gap, the
  coordinate-block action in dimensions 2 and 3, `det A = -1`, both inverse identities, the
  weighted quadratic form in `R^2` and `R^3`, `A^T W' A = W`, angular momentum in `R^3`, the
  centre-of-mass inertia algebra, and the general and specialized 2 by 2 Gram characteristic
  polynomials. Their formulas match the definitions in the leaf note.
- The block matrices act in the explicitly interleaved coordinate order `(QX,YX,QY,YY)` and
  `(QX,YX,QY,YY,QZ,YZ)`. They prove the componentwise block action. They do not, by themselves,
  prove an operator-norm, singular-value, enclosure, or width statement.
- The new mass-dependent theorems use exactly the expected `mi > 0, mj > 0, mk > 0` hypotheses.
  The `example=[mi == 1, mj == 1, mk == 1]` arguments are search hints and do not specialize the
  claims. The general Gram identity has no such hypothesis, as it should.
- The certificate's named atoms are plain identifiers: `mi`, `mj`, `mk`, `a`, `b`, `c`, `d`,
  `lam`, the `XI/XJ/XK` Cartesian names, `QX/QY/QZ`, `YX/YY/YZ`, `QDX/QDY/QDZ`, and
  `YDX/YDY/YDZ`. There are no decorated unknown names or hidden bounds.
- There is no `sorry`. No hand proof, quoted source, float result, square-root norm claim, spectral
  conclusion, differentiation step, or enclosure statement is embedded in a newly certified
  theorem. The supplied centre-of-mass position formulas are explicitly an algebraic premise; the
  program does not claim to derive the physical centre-of-mass condition.

## Actual certificates

The fresh `/tmp/s2-jacobi-change-map-ba63-review-proofs.json` has `format: 1`, 24 theorem entries,
and 56 statements. All 56 statements use rule `numbers`; every statement has empty `start`,
`throughout`, and `goal` fields. The independent re-check accepts all 24 theorems about every case.

The original eleven entries map to statements 0 through 15. The new entries map as follows:
`the_change_map_on_vectors` to 16--21, `the_third_gap_on_vectors` to 22--24,
`the_map_is_A_tensor_I2` to 25--28, `the_map_is_A_tensor_I3` to 29--34,
`the_determinant_is_minus_one_by_matrix` to 35, `the_inverse_map_is_the_swap` to 36--43,
`the_metric_on_vectors_in_the_plane` to 44, `the_metric_on_vectors_in_space` to 45,
`the_metric_identity_as_matrices` to 46--49, `angular_momentum_is_carried_on_vectors` to 50--52,
`inertia_is_the_weighted_square_on_vectors` to 53, `the_characteristic_polynomial_by_matrix` to 54,
and `the_characteristic_polynomial_of_A_by_matrix` to 55. Thus the vector and matrix equalities
produce the expected multiple scalar certificates rather than one unchecked assertion.

Statements 16--53 and 55 carry only the three displayed mass-positivity givens and the rational
inverse atoms needed by those givens. Statement 54 has no givens. The other assumption-free
statements are 0, 1, 2, 5, and 14, accounting for the reported 18 theorems resting on assumptions.
No certificate invokes a new vector proof rule: ADR 42's compilation to scalar formulas is still
an explicitly named source-level reading join.

## Fresh commands and exact outputs

Run from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

```
$ uv run chemlean three_bodies/leaves/s2-jacobi-change-map.chem.py
three_bodies/leaves/s2-jacobi-change-map.chem.py: ok (24 theorems; resting 18 on assumptions)

$ uv run chemlean --sorries three_bodies/leaves/s2-jacobi-change-map.chem.py
three_bodies/leaves/s2-jacobi-change-map.chem.py: ok (24 theorems; resting 18 on assumptions)

$ uv run chemlean --proofs /tmp/s2-jacobi-change-map-ba63-review-proofs.json three_bodies/leaves/s2-jacobi-change-map.chem.py
three_bodies/leaves/s2-jacobi-change-map.chem.py: ok (24 theorems; resting 18 on assumptions)
/tmp/s2-jacobi-change-map-ba63-review-proofs.json: ok (24 theorems about every case, checked again)

$ uv run ruff check three_bodies/leaves/s2-jacobi-change-map.chem.py
All checks passed!

$ uv run ruff format --check three_bodies/leaves/s2-jacobi-change-map.chem.py
1 file already formatted
```

The `--sorries` output lists no theorem or missing step. The counts in the retry record are
reproduced: 24 total theorems, 13 added to the original 11, and 18 resting on assumptions.

## Remaining blockers and scoped status

- The ADR 42 compilation of `dot`, `cross`, `det`, `@`, `transpose`, and vector/matrix equality to
  scalar formulas remains a reading join. The chemlean follow-up PR is still required before this
  candidate can be promoted strict.
- The physical meanings of positions, Jacobi variables, velocities, and angular momentum remain
  external mechanical readings.
- The square-root norm identifications, spectral and operator-norm formulas, monotonicity in the
  Frobenius bound, extraction of `sigma_1 <= phi`, and inverse singular-value statement remain
  analytic and are not certified here.
- Kinetic-energy transfer along a motion, including differentiation of the constant block map,
  remains outside the algebra certificate.
- Enclosure images and widths, including weighted isometry, exact width `w`, and coordinate-box
  conversion factors, remain outside the new theorems.

The retry's **CANDIDATE STRICT pending follow-up** label is therefore accurate only for this scoped
exact-algebra/vector-matrix target. It is not strict now and must not be read as proving the full
S2 dynamical conclusion. No proof, count, parent, chemlean source, configuration, or other file was
edited by this review.
