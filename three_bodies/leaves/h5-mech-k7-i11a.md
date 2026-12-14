# K7-I11a: the window integral of cos^2

Status: **closed, strict.** The window integral and its bound are now checked exactly by
chemlean, with no `sorry`, no open reduction, and one disclosed representation limit. This is K7-I11 of
[`K7-MICRO-LEDGER.md`](K7-MICRO-LEDGER.md), the old gap
`sorry_integral_of_cos_squared_over_a_period` at `h4-k7-clock-lifted-hit.chem.py` line 280.

Program: [`h5-mech-k7-i11a.chem.py`](h5-mech-k7-i11a.chem.py).

The result uses merged chemlean main at `0269143d`: A06 (#119, definite integrals and
FTC2), A15 (#120, exact waves at a symbolic angle), and the wave-aware integral
composition (#121), with the soundness fixes (#122).

## The claim

With `st^2 + ct^2 = 1` and `F11(t) = t/2 + st*ct/2`, where `st = sin t`, `ct = cos t`:

1. `dF11/dt = ct^2`.
2. On `W = [theta0, whole_turn(k)]` of length `L = whole_turn(k) - theta0 < 2*pi`,
   `int_W cos^2 t dt = F11(whole_turn(k)) - F11(theta0) = L/2 - s0*c0/2 <= pi + 1/4`,
   because `L/2 < pi` and `-s0*c0/2 <= 1/4`.

The parent's `- sin(2 theta0)/4` is the same as `- s0*c0/2`, since `sin(2 theta0) =
2 s0 c0`. The language keeps `sin(2 theta0)` as one opaque atom, so the program writes the
product form.

Dependencies named by the ledger for K7-I11: K7-A05 (FTC1), K7-A06 (FTC2) and K7-A15
(trig rates, `sin(whole_turn(k)) = 0`). The leaf uses A06 and A15. It does not use A05: the
obligation is FTC2 applied to an exhibited antiderivative, so no integral-as-a-function
construction is needed. A06 and A15 are now rules of chemlean, not assumptions of this leaf.

## What chemlean checks

All exact, no float:

| step | statement | theorem |
| --- | --- | --- |
| derivative (retained) | `change(F11) = ct^2` under `t' = 1`, `st' = ct`, `ct' = -st`, given `st^2 + ct^2 = 1` | `f11_derivative_is_cos_squared` |
| product bound (retained) | `s0^2 + c0^2 = 1` gives `-s0*c0/2 <= 1/4` | `endpoint_product_le_quarter` |
| endpoint value (retained) | `sin(b) = 0` and `L = b - a` give `F11(b) - F11(a) = L/2 - s0*c0/2` | `endpoint_evaluation` |
| generic inequality (retained) | `L = b - a`, `L < 2*p` and `s0^2 + c0^2 = 1` give `F11(b) - F11(a) <= p + 1/4` | `endpoint_increment_at_most_pi_plus_quarter` |
| window integral | `int_W cos^2 t dt = L/2 - s0*c0/2`, with `W = [theta0, whole_turn(k)]` | `integral_of_cos_squared_over_the_window` |
| window bound | `int_W cos^2 t dt <= pi + 1/4` when `L < 2*pi` | `window_integral_at_most_pi_plus_quarter` |

The last two are the obligation. They are written with the exact terms of the language:

- `angle("theta0")` and `angle("t")` are symbolic angles; `sin` and `cos` of them are exact
  waves with the exact chain rule and the circle `sin^2 + cos^2 = 1`.
- `integer("k")` and `whole_turn(k)` are the whole turn `2*pi*k`, with
  `sin(whole_turn(k)) = 0` and `cos(whole_turn(k)) = 1`, exact.
- `pi_angle` is the exact angle `pi`, not the inexact `pi` error ball.
- `integral(F11, [(t, 1)], by=t, start=theta0, end=whole_turn(k))` is FTC2. Its
  certificate checks that `F11` changes at `cos^2 t` along `t' = 1`, including the rates
  `sin(t)' = cos(t)` and `cos(t)' = -sin(t)`, and gives the value
  `F11(whole_turn(k)) - F11(theta0)`.

So `integral_of_cos_squared_over_the_window` checks the equality in the parent's `L` form,
and `window_integral_at_most_pi_plus_quarter` checks the bound as one exact inequality about
the integral. The bound follows from `L < 2*pi` giving `L/2 < pi`, the value
`L/2 - s0*c0/2`, and `-s0*c0/2 <= 1/4` from the square `(s0 + c0)^2 >= 0`, used through
`show(..., using=[(sin(theta0) + cos(theta0))**2])`.

The four retained theorems are exact algebra checked in the same file. The generic-`p`
endpoint inequality states a bound for an arbitrary real `p` with `L < 2*p`; it makes no
claim that `p` is pi. None of the four is needed by the two integral theorems, whose
wave-aware certificate checks the derivative and endpoints itself.

## Non-integral dependencies, explicit

- **A15, exact waves.** `sin` and `cos` of a symbolic angle, their chain rule, the circle,
  and the exact whole-turn values are chemlean rules. They are implemented in the wave atom,
  the prover and `certificates.py`, tested in `tests/test_waves.py`, and recorded in chemlean's
  `docs/adr/0034-exact-waves-at-a-symbolic-angle.md`.
- **A06, FTC2.** `integral` is a certificate, not an axiom: the checker recomputes the
  antiderivative's rate and the endpoint value. It is implemented with tests and recorded in
  chemlean's `docs/adr/0033-definite-integrals-and-ftc.md`; the wave composition is
  `docs/adr/0035-wave-aware-ftc-composition.md`.
- **Hypotheses of the two integral theorems.** `whole_turn(k) = theta0 + length` and
  `length < 2*pi` (`window_integral_at_most_pi_plus_quarter`); the circle for `theta0` is a
  built-in wave fact. These are the only `given`s; `--evidence` lists them.

## Joins by reading

**No unrecorded mathematical join.** One representation-level spelling bridge remains explicit:
the parent's `sin(2 theta0)/4` is the standard double-angle form of `sin(theta0) cos(theta0)/2`.
Chemlean keeps `sin(2 theta0)` opaque and proves the product form; the ledger's inequality does
not depend on this spelling bridge. The independent review classifies it as a representation
limit, not a hidden proof join.

The former joins are now exact terms of the language:

- The old placeholder `p = pi` is gone: the bound is stated with `pi_angle`, the exact angle
  pi, so no identification is made by reading.
- The old hand identification of the declared trig rates with the physical derivatives of
  `sin` and `cos` is gone: the integral's wave-aware certificate checks `F11' = cos^2 t`
  with the exact wave rates.
- The old hand value `sin(2*pi*k) = 0` is gone: `whole_turn(k)` evaluates the endpoint waves
  exactly, and the certificate substitutes them.

Instantiating the universally stated theorem at the parent's concrete `theta0` and `k` is
ordinary universal instantiation, not a reading join.

## Checks run

From `worktrees/h-polar-leaves`, on the files above:

```sh
uv run chemlean three_bodies/leaves/h5-mech-k7-i11a.chem.py
uv run chemlean --sorries three_bodies/leaves/h5-mech-k7-i11a.chem.py
uv run chemlean --no-sorry three_bodies/leaves/h5-mech-k7-i11a.chem.py
uv run chemlean --proofs /tmp/k7-i11a-final2-proofs.txt three_bodies/leaves/h5-mech-k7-i11a.chem.py
uv run chemlean --evidence three_bodies/leaves/h5-mech-k7-i11a.chem.py
uv run chemlean --reductions three_bodies/leaves/h5-mech-k7-i11a.chem.py
uv run ruff check three_bodies/leaves/h5-mech-k7-i11a.chem.py
uv run ruff format --check three_bodies/leaves/h5-mech-k7-i11a.chem.py
```

Results:

- `chemlean`, `--sorries`, `--no-sorry`: `ok (6 theorems; resting 6 on assumptions)`. The
  "assumptions" are the explicit `given` hypotheses listed by `--evidence`; there is no
  `sorry` step.
- `--proofs`: `ok (6 theorems about every case, checked again)`. The written file is
  re-checked independently; it contains two `integral` steps and zero `sorry` steps.
- `--evidence`: the two integral theorems rest on the trig circle (a built-in wave fact) and
  their stated `given`s.
- `--reductions`: `ok`, no reduction drawn.
- `ruff check`: all checks passed. `ruff format --check`: the file is already formatted.

## Sources

Read in this worktree: `three_bodies/leaves/K7-MICRO-LEDGER.md` (rows K7-I11, K7-A05,
K7-A06, K7-A15), `three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py` (the old sorry at line 280),
`three_bodies/leaves/h5-mech-k7-i11a.md` and `.chem.py`, the scratch draft
`/tmp/k7-wave-integral-drafts/h5-mech-k7-i11a.chem.py`, and the workflow task statement that
merged chemlean main is `0269143d`.

Read in the chemlean checkout: `docs/specs/integrals.md`,
`docs/adr/0033-definite-integrals-and-ftc.md`,
`docs/adr/0034-exact-waves-at-a-symbolic-angle.md`, and
`docs/adr/0035-wave-aware-ftc-composition.md`.

Not read: `direct-sundman-oscillator.md` section 12 (named by the ledger for K7-A15). The
wave rules used here are the implemented chemlean rules above, not that paper. No outside
paper was read, and no claim rests on one.
