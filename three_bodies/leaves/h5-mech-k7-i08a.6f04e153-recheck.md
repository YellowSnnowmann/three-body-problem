# K7-I08a recheck at chemlean 6f04e153

Date: 2026-12-14. Independent recheck of
`three_bodies/leaves/h5-mech-k7-i08a.chem.py` in the `h-polar-leaves` worktree. The proof was not
edited. Its SHA-256 during the checks was
`bd99f153bfc3dcb748f6ec8e999da0f81ff1de58912064f40c0576fb91fc57f3`.

The editable import resolved to `/home/ubuntu/work/chemlean/src/chemlean/__init__.py`. That checkout
was at `6f04e153299ade20f6e562c101820d66d7e436f7`, the requested revision.

## Commands and actual results

```text
uv run chemlean three_bodies/leaves/h5-mech-k7-i08a.chem.py
  three_bodies/leaves/h5-mech-k7-i08a.chem.py: ok (6 theorems)

uv run chemlean --sorries three_bodies/leaves/h5-mech-k7-i08a.chem.py
  three_bodies/leaves/h5-mech-k7-i08a.chem.py: ok (6 theorems)

uv run chemlean --proofs /tmp/h5-mech-k7-i08a-6f04e153-proofs.json three_bodies/leaves/h5-mech-k7-i08a.chem.py
  three_bodies/leaves/h5-mech-k7-i08a.chem.py: ok (6 theorems)
  /tmp/h5-mech-k7-i08a-6f04e153-proofs.json: ok (5 theorems about every case, checked again)
```

The counts for this exact leaf are:

- **6 theorems checked**: five base results and `I08a_assembled`, their conjunction.
- **0 sorries**. `--sorries` lists none.
- **0 assumptions**. `--sorries` lists none, and all five serialized statements have `given: []`.
- **5 proof certificates rechecked**. The assembled conjunction is not a sixth independent proof
  certificate.

The generated proof file has SHA-256
`82ac3b696bd9b7598a031aafc855209e60ff9daa5469963d9fff47884522b3b3`.

## Prior exact status

The prior verdict remains warranted at this revision: **`strict_closed = true`, classification
`closed-exactly`**. The fresh results match the prior six-theorem, zero-sorry, zero-assumption status
and the five-certificate recheck. There is no new local blocker. The previously disclosed
`whole_turn(1)` versus `2 * pi_angle` representation limit remains a representation limit, not a new
assumption or a hidden sorry. This recheck does not change any strict count or promote a parent.

## Consumer sorries remain open and visible

The zero counts above apply only to K7-I08a. They do not mean that its consumers are closed. The
consumer `h4-k7-clock-lifted-hit.chem.py` already imports `I08a_assembled()` in
`integral_of_u_cubed_over_a_turn`; no wiring was changed here.

A separate fresh `uv run chemlean --sorries` on that consumer reported:

```text
not finished (36 theorems; resting 7 on sorry, 8 on assumptions)
```

Its seven listed sorry theorems remain `sorry_integral_of_abs_sin_over_a_period`,
`sorry_integral_of_abs_cos_over_a_period`, `sorry_integral_of_cos_times_abs_sin`,
`sorry_integral_of_cos_squared_times_abs_sin`, `sorry_integration_by_parts_for_M1`,
`sorry_lifted_angle_is_globally_defined`, and `sorry_change_of_variables_angle_time`. None is hidden
or discharged by this leaf recheck.
