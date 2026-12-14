# h4-k7-clock-lifted-periapsis: independent recheck at chemlean 6f04e153

The proof file was not edited. The editable chemlean checkout was
`/home/ubuntu/work/chemlean`, at commit
`6f04e153299ade20f6e562c101820d66d7e436f7`.

## Observed checks

All three commands completed successfully on
`three_bodies/leaves/h4-k7-clock-lifted-periapsis.chem.py`.

- `uv run chemlean three_bodies/leaves/h4-k7-clock-lifted-periapsis.chem.py`
  reported the scalar-check success message, then: **23 theorems; 1 resting on
  sorry; 7 resting on assumptions; not finished**.
- `uv run chemlean --sorries three_bodies/leaves/h4-k7-clock-lifted-periapsis.chem.py`
  reported the same counts and listed exactly one sorry:
  `sorry_lifted_angle_is_globally_defined`, for “continuous lift of the angle of
  a continuous nonvanishing vector”.
- `uv run chemlean --proofs /tmp/h4-k7-clock-lifted-periapsis-6f04e153-proofs.json three_bodies/leaves/h4-k7-clock-lifted-periapsis.chem.py`
  reported the same counts and wrote the certificate file successfully:
  **7 theorems about every case, checked again**.

The seven assumption-backed theorems in the certificate export are
`s0_half_gives_e0`, `circle_identity`, `e_squared_is_at_most_one`,
`the_exact_rate_identity`, `cauchy_schwarz_on_the_circle`,
`one_over_one_minus_y_below_quadratic`, and `shift_identity`.

## Status

The prior exact status **proved-conditional** remains warranted: the checker
passes without a false claim, while the continuous angle lift is still an open
named sorry and seven general-case proofs retain explicit assumptions. The
existing sorry is visible; no consumer sorry is hidden. No parent promotion or
strict-count change is made by this recheck.
