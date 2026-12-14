# h4-k7-clock-direct-sundman-oscillator: independent chemlean 6f04e153 recheck

Date: 2026-12-14. Scope: the unchanged
[`h4-k7-clock-direct-sundman-oscillator.chem.py`](h4-k7-clock-direct-sundman-oscillator.chem.py)
in worktree `h-polar-leaves`, checked against the editable chemlean checkout at
`6f04e153299ade20f6e562c101820d66d7e436f7`. The reviewed proof SHA-256 is
`7082e2283ac64d469e6c757057d6716a46be290fb8c3c4370304f16acbcfa24a`.
`git diff --exit-code` on that proof was empty after the checks. No proof was edited.

## Fresh commands and results

All commands were run from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`.

```text
uv run chemlean three_bodies/leaves/h4-k7-clock-direct-sundman-oscillator.chem.py
  h4-k7-clock-direct-sundman-oscillator: scalar clock checks pass
  ...: ok (5 assertions, 14 theorems; resting 12 on assumptions)

uv run chemlean --sorries three_bodies/leaves/h4-k7-clock-direct-sundman-oscillator.chem.py
  h4-k7-clock-direct-sundman-oscillator: scalar clock checks pass
  ...: ok (5 assertions, 14 theorems; resting 12 on assumptions)
  No sorry or missing step was listed.

uv run chemlean --proofs /tmp/h4-k7-clock-direct-sundman-oscillator-6f04e153-proofs.json \
  three_bodies/leaves/h4-k7-clock-direct-sundman-oscillator.chem.py
  h4-k7-clock-direct-sundman-oscillator: scalar clock checks pass
  ...: ok (5 assertions, 14 theorems; resting 12 on assumptions)
  /tmp/h4-k7-clock-direct-sundman-oscillator-6f04e153-proofs.json:
  ok (13 theorems about every case, checked again)
```

## Actual counts

| Measure | Fresh count |
| --- | ---: |
| assertions | 5 |
| theorems | 14 |
| theorems resting on assumptions | 12 |
| chemlean `sorry` declarations / entries listed by `--sorries` | 0 |
| entries in the exported proof book | 13 |

The proof book contains the 13 local `show` theorems. It does not contain a separate entry for
`turn_integral_of_the_linear_combination`, which re-exports the checked K7-I01a theorem through
`use("h5-mech-k7-i01a")`. Thus 13 certificate entries versus 14 reported theorems is not an extra
sorry or a hidden conditional theorem.

## Status verdict

The prior `closed-exactly` / `strict_closed = true` verdict **remains warranted for the K7-I01
consumer wiring only**. The counts exactly match the prior consumer review, all three fresh
checks pass, and the imported whole-turn integral remains present.

This recheck does **not** promote the parent. The companion markdown's status remains
`proved-conditional`; its section 12 still names seven foundational prose sorries: FTC and the
Leibniz rule, product and chain rules, zero derivative implies constant, ODE existence and
continuity, inverse function, angle addition and polar parametrization, and `pi < 3.1416`.
The absolute-sine integral, `(1-cos)` subturn bound, substitution, and other hand-proved calculus
also remain outside this scalar program. The zero chemlean-sorry count does not erase or hide
those existing consumer obligations. No parent promotion and no strict-count change is made.
