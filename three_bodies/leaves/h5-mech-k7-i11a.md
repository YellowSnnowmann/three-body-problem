# K7-I11a: the window integral of cos^2

Status: open at the definite-integral boundary; the derivative and the algebra are exact and
checked. This is K7-I11 of [`K7-MICRO-LEDGER.md`](K7-MICRO-LEDGER.md), the old gap
`sorry_integral_of_cos_squared_over_a_period` at
`h4-k7-clock-lifted-hit.chem.py` line 280.

Program: [`h5-mech-k7-i11a.chem.py`](h5-mech-k7-i11a.chem.py).

## The claim

With `st^2 + ct^2 = 1` and `F11(t) = t/2 + st*ct/2`, where `st = sin t`, `ct = cos t`:

1. `dF11/dt = ct^2`.
2. On `W = [theta0, 2*pi*k]` of length `L = 2*pi*k - theta0 < 2*pi`,
   `int_W cos^2 t dt = F11(2*pi*k) - F11(theta0) = L/2 - s0*c0/2 <= pi + 1/4`,
   because `L/2 < pi` and `-s0*c0/2 <= 1/4`.

Dependencies named by the task: K7-A15 (trig rates, `sin(2*pi*k) = 0`) and K7-A06 (FTC2).

## What chemlean checks

All exact, no float:

| step | statement | theorem |
| --- | --- | --- |
| derivative | `change(F11) = ct^2` under `t' = 1`, `st' = ct`, `ct' = -st`, given `st^2 + ct^2 = 1` | `f11_derivative_is_cos_squared` |
| product bound | `s0^2 + c0^2 = 1` gives `-s0*c0/2 <= 1/4` | `endpoint_product_le_quarter` |
| endpoint value | `sin(b) = 0` and `L = b - a` give `F11(b) - F11(a) = L/2 - s0*c0/2` | `endpoint_evaluation` |
| rational bound | `L < 2*p` and `s0^2 + c0^2 = 1` give `F11(b) - F11(a) <= p + 1/4` | `endpoint_increment_at_most_pi_plus_quarter` |

The derivative is the exact chain rule of `change` for a formula in unknowns. It is not an
integral step. The product bound is the square `(s0 + c0)^2 >= 0` used through `show`'s
`using=[(s0 + c0)**2]`.

## What chemlean cannot check, and the exact missing certificate

The evaluation `int_W cos^2 t dt = F11(2*pi*k) - F11(theta0)` needs a term former for a definite
integral and FTC2 (K7-A06): `int_a^b F' = F(b) - F(a)` for C1 `F`. chemlean has no such term
former, so the equality cannot be written, let alone checked. The gap is named by
`integral_of_cos_squared_over_the_window` as a `sorry`:

```
to show: FTC2 on W = [theta0, 2 pi k] for the C1 antiderivative F11:
         int_W cos^2 t dt = F11(2 pi k) - F11(theta0), needing a definite-integral term former
waiting for it: theorem 'window_integral_at_most_pi_plus_quarter'
```

`window_integral_at_most_pi_plus_quarter` joins this gap with the checked algebra. It therefore
rests on the gap and on the stated hypotheses; it does not close the obligation. The smallest
missing rule is one definite-integral certificate: `int_a^b f` with FTC2 (and, for the rest of
K7, FTC1, named bounds, substitution, periodicity and by-parts). This is the same blocker
recorded in `MECHANICAL-PROGRESS.md` section 6. It belongs in chemlean as a new rule with its
certificate, tests and ADR, not in a leaf.

## Joins by reading

No program checks these.

- **`p = pi`.** The obligation is stated with `pi`. chemlean's `pi` is an inexact quantity (an
  error ball), so it cannot enter a symbolic polynomial proof. The program uses a free unknown
  `p` for the real number pi, and proves the bound for every `p` that meets `L < 2*p`. The
  obligation is the instance `p = pi`. This is not a weakening: `p` is unconstrained, so the
  result holds for pi.
- **`L < 2*pi`.** This is the window-length hypothesis. It is supplied as `2*p > L` with
  `p = pi`.
- **`sin(2*pi*k) = 0`.** Supplied as `sb = 0` with `sb = sin(b)` and `b = 2*pi*k`. This is
  K7-A15 (period 2*pi), read from `direct-sundman-oscillator.md` section 12; it is not
  re-derived. The value of `b` itself is never needed beyond `L = b - a`, because
  `F11(b) = b/2` when `sin(b) = 0`, and `b/2 - a/2 = L/2`.
- **`s0 = sin(theta0)`, `c0 = cos(theta0)`.** The Pythagorean identity `s0^2 + c0^2 = 1` is a
  `given`, the statement of the task.
- **FTC2 (K7-A06).** The gap above.

The `--evidence` run lists every `given` on each theorem. Those `given`s are the hypotheses
just named, not unproved proof steps. The only unproved proof step is the FTC2 `sorry`.

## Checks run

From `worktrees/h-polar-leaves`:

```sh
uv run chemlean three_bodies/leaves/h5-mech-k7-i11a.chem.py
uv run chemlean --sorries three_bodies/leaves/h5-mech-k7-i11a.chem.py
uv run ruff check three_bodies/leaves/h5-mech-k7-i11a.chem.py
uv run ruff format --check three_bodies/leaves/h5-mech-k7-i11a.chem.py
```

Results: `chemlean` runs and reports `not finished (6 theorems; resting 2 on sorry, 5 on
assumptions)`. `--sorries` lists the single FTC2 gap above. `ruff check` passes and `ruff format
--check` reports the file is already formatted. The obligation stays open at the integral
boundary.

## Sources

Read in this worktree: `three_bodies/leaves/K7-MICRO-LEDGER.md` (rows K7-A06, K7-A15, K7-I11),
`three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py` (the old sorry at line 280) and its
markdown, and `three_bodies/leaves/MECHANICAL-PROGRESS.md` (section 6, the integral blocker). The
chemlean language spec `docs/specs/language.md` and `docs/specs/every-case.md` were read for
`change`, `show`, `given` and `sorry`. `direct-sundman-oscillator.md` section 12 is named by the
ledger for K7-A15 but was not opened here; nothing in this program rests on it beyond the
`given` `sin(2*pi*k) = 0` supplied by hand.
