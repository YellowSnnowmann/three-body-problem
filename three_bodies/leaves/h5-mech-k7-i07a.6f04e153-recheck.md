# K7-I07a independent recheck against chemlean 6f04e153

Date: 2026-12-14.

I rechecked `three_bodies/leaves/h5-mech-k7-i07a.chem.py` without editing it. Its SHA-256 was
`8091c2f51f1be74f40766cde785eb951e5a9a64595014be94a4829393fbecd7f`. The editable chemlean
source resolved to `/home/ubuntu/work/chemlean/src/chemlean/__init__.py`, at revision `6f04e153`.

## Required checks

All three commands were run on that exact file.

```text
uv run chemlean three_bodies/leaves/h5-mech-k7-i07a.chem.py
  h5-mech-k7-i07a: exact full-turn quadratic integral checked
  three_bodies/leaves/h5-mech-k7-i07a.chem.py: ok (4 theorems)

uv run chemlean --sorries three_bodies/leaves/h5-mech-k7-i07a.chem.py
  h5-mech-k7-i07a: exact full-turn quadratic integral checked
  three_bodies/leaves/h5-mech-k7-i07a.chem.py: ok (4 theorems)
  [no sorry listed]

uv run chemlean --proofs /tmp/h5-mech-k7-i07a-6f04e153-proofs.json three_bodies/leaves/h5-mech-k7-i07a.chem.py
  h5-mech-k7-i07a: exact full-turn quadratic integral checked
  three_bodies/leaves/h5-mech-k7-i07a.chem.py: ok (4 theorems)
  /tmp/h5-mech-k7-i07a-6f04e153-proofs.json: ok (4 theorems about every case, checked again)
```

The actual leaf counts are **4 theorems, 0 sorries, and 0 assumptions**. The exported proof file
contains the same four theorem entries and seven statements; every statement has `given: []`.
The proof export therefore rechecks every case without carrying an assumption.

## Consumer sorries remain visible

This is a file-local result, not a claim that either consumer is finished. Fresh consumer
`--sorries` runs still report:

- `h4-k7-clock-lifted-hit.chem.py`: 36 theorems, 7 resting on sorry and 8 on assumptions, with all
  seven remaining sorries listed.
- `h4-k7-clock-lifted-periapsis.chem.py`: 23 theorems, 1 resting on sorry and 7 on assumptions,
  with `sorry_lifted_angle_is_globally_defined` listed.

Both consumers import `integral_over_one_turn` for their quadratic full-turn integral. The zero
leaf-sorry count does not erase or hide their other open obligations.

## Verdict

The prior exact status remains warranted: **`closed-exactly`, `strict_closed = true`**. The same
four unconditional theorems pass, `--sorries` is empty for the leaf, and the written proofs pass
an independent recheck. The previously disclosed whole-turn-versus-literal-pi representation
limit remains a reading join, not a new assumption or sorry. No parent promotion was made and no
strict count was changed.
