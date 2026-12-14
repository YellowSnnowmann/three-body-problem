# Lifted-hit recheck at chemlean 6f04e153

Date: 2026-12-14.

Independent recheck of `three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py`, without editing the
proof. The editable checkout named by `pyproject.toml` resolves to `/home/ubuntu/work/chemlean`,
at `6f04e153299ade20f6e562c101820d66d7e436f7`. The leaf SHA-256 is
`c7d15ddcb4a0abbf9cca668c62ce1befed9b35222a9937a8acbcc17b11fb94db`.

## Fresh results

Run from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

```text
uv run chemlean three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py
  -> h4-k7-clock-lifted-hit: t_m <= 6.528 < 6.53 (non-circular dichotomy),
     r_m <= 1-e0+44 lam
  -> not finished (36 theorems; resting 7 on sorry, 8 on assumptions)

uv run chemlean --sorries three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py
  -> not finished (36 theorems; resting 7 on sorry, 8 on assumptions)
  -> seven named sorries listed, exactly as below

uv run chemlean --proofs /tmp/h4-k7-clock-lifted-hit-6f04e153-proofs.json \
    three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py
  -> not finished (36 theorems; resting 7 on sorry, 8 on assumptions)
  -> /tmp/h4-k7-clock-lifted-hit-6f04e153-proofs.json:
     ok (7 theorems about every case, checked again)
```

The actual counts are **36 theorems, 7 theorems resting on sorry, and 8 theorems resting on
assumptions**. The exported proof book has 7 statements and 7 theorem entries; all 7 universal
certificates passed the independent recheck. The 8 assumption counts are explicit theorem
hypotheses, not additional sorries.

## Consumer sorries remain visible

`--sorries` lists all seven existing obligations:

1. `sorry_integral_of_abs_sin_over_a_period`
2. `sorry_integral_of_abs_cos_over_a_period`
3. `sorry_integral_of_cos_times_abs_sin`
4. `sorry_integral_of_cos_squared_times_abs_sin`
5. `sorry_integration_by_parts_for_M1`
6. `sorry_lifted_angle_is_globally_defined`
7. `sorry_change_of_variables_angle_time`

The linear, quadratic, cubic, and cos-squared-window imports remain absent from the sorry list,
as expected. No remaining consumer sorry is hidden, renamed, discharged, or replaced by this
recheck.

## Verdict

The prior exact status remains warranted: the checker accepts the exact arithmetic, but the leaf
is **not finished and remains open**, with **36 theorems, 7 sorries, and 8 theorems resting on
assumptions**. This agrees with the status recorded in the leaf markdown. The strict imported
steps do not close the parent. This recheck makes **no parent promotion and no strict-count
change**.
