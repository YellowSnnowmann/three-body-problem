# K7-I11a recheck at chemlean 6f04e153

Date: 2026-12-14.

Independent recheck of `three_bodies/leaves/h5-mech-k7-i11a.chem.py`, without editing the proof.
The editable checkout named by `pyproject.toml` resolves to `/home/ubuntu/work/chemlean`, at
`6f04e153299ade20f6e562c101820d66d7e436f7`. The leaf SHA-256 is
`b60ed1fa6a73f2e74635e6e14ef7b2848faa9a045e336522f1a21388af00054d`.

## Fresh results

Run from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

```text
uv run chemlean three_bodies/leaves/h5-mech-k7-i11a.chem.py
  -> ok (6 theorems; resting 6 on assumptions)

uv run chemlean --sorries three_bodies/leaves/h5-mech-k7-i11a.chem.py
  -> ok (6 theorems; resting 6 on assumptions)
  -> no sorry listed

uv run chemlean --proofs /tmp/h5-mech-k7-i11a-6f04e153-proofs.json \
    three_bodies/leaves/h5-mech-k7-i11a.chem.py
  -> ok (6 theorems; resting 6 on assumptions)
  -> /tmp/h5-mech-k7-i11a-6f04e153-proofs.json:
     ok (6 theorems about every case, checked again)
```

Actual leaf counts are **6 theorems, 0 sorries, and 6 theorems resting on assumptions**.
These assumptions are the explicit theorem hypotheses, not unproved `sorry` steps. The proof
book contains 6 statements and 6 theorem entries, and the independent certificate recheck
passed for all 6.

## Consumer sorries remain visible

A fresh `uv run chemlean --sorries
three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py` reports **36 theorems, 7 sorries, and 8
theorems resting on assumptions**. It lists the seven existing consumer obligations:

1. `sorry_integral_of_abs_sin_over_a_period`
2. `sorry_integral_of_abs_cos_over_a_period`
3. `sorry_integral_of_cos_times_abs_sin`
4. `sorry_integral_of_cos_squared_times_abs_sin`
5. `sorry_integration_by_parts_for_M1`
6. `sorry_lifted_angle_is_globally_defined`
7. `sorry_change_of_variables_angle_time`

The former cos-squared-window sorry remains absent because its strict I11a import passes. None
of the seven other consumer sorries is hidden or closed by this recheck.

## Verdict

The prior exact status remains warranted: **strict closed, `closed-exactly`, with 0 leaf
sorries**. The disclosed double-angle representation limit is unchanged and is not needed for
the checked bound. This recheck makes **no parent promotion and no strict-count change**.
