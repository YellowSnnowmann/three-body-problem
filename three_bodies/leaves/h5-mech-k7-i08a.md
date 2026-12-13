# K7-I08a — the cubic antiderivative behind `int (1 - e cos t)^3`

**Claim (I08, K7-MICRO-LEDGER row 89).** For every eccentricity `e`,
`int_0^{2 pi} (1 - e cos t)^3 dt = pi (2 + 3 e^2)`.

**This leaf.** It proves the exact polynomial part and leaves the definite integral open
with a named gap. In detail:

- **I08a-1 (proved, exactly).** With `F3(t) = t - 3 e sin t + 3 e^2 (t/2 + sin t cos t / 2)
  - e^3 (sin t - sin^3 t / 3)`,
  `dF3/dt = (1 - e cos t)^3`.
- **I08a-2 (proved, exactly).** `F3(0) = 0`.
- **I08a-3 (proved, exactly).** At a point with `sin t = 0` and `cos t = 1`, and elapsed
  angle `T`, `F3(T) = T (1 + 3 e^2 / 2)`.
- **I08a-4 (proved, exactly).** `2 P (1 + 3 e^2 / 2) = P (2 + 3 e^2)` for a symbol `P`
  standing for `pi`; at `T = 2 pi k` this is `F3(2 pi k) - F3(0) = pi k (2 + 3 e^2)`.
- **I08a-5 (open).** FTC2 turns I08a-1 into the integral. `chemlean` has no integral term
  former, so this is a `sorry` naming the missing certificate.

The source is `three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py`, line 248, the theorem
`sorry_integral_of_u_cubed_over_a_turn`. This leaf replaces that named gap with everything
about it that the current prover can check, and states the one rule it still needs.

## Hypotheses and conclusion, precisely

| Part | Hypotheses | Conclusion |
| --- | --- | --- |
| I08a-1 | unknowns `t, st, ct, e`; `ct^2 + st^2 = 1`; rates `dt = 1`, `dst = ct`, `dct = -st`; `e` fixed | `change(F3, rates) == (1 - e ct)^3` |
| I08a-2 | `t = 0`, `st = 0`, `ct = 1` | `F3(0) = 0` |
| I08a-3 | `st = 0`, `ct = 1`, elapsed angle `T`, eccentricity `e` | `F3(T) = T (1 + 3 e^2/2)` |
| I08a-4 | `P` a symbol for `pi`, `e` | `2 P (1 + 3 e^2/2) = P (2 + 3 e^2)` |
| I08a-5 | I08a-1 with `f = F3`, I08a-2, I08a-3 at `T = 2 pi k` | `int_0^{2 pi} (1 - e cos t)^3 dt = pi (2 + 3 e^2)` |

The pieces cover I08: I08a-1 says `F3` is an antiderivative of the integrand on all of
`R`; I08a-2 and I08a-3 give the two endpoints; FTC2 (I08a-5) connects them; the algebra of
I08a-4 turns `2 pi + 3 pi e^2` into `pi (2 + 3 e^2)`.

## Why I08a-1 is true

Expanding with the product rule and `d(st^2)/dt = 2 st ct`:

```
dF3/dt = 1 - 3 e ct
         + (3/2) e^2 (1 + ct^2 - st^2)
         - e^3 (ct - st^2 ct)
       = 1 - 3 e ct + (3/2) e^2 (1 + ct^2 - st^2) - e^3 ct^3.
```

and

```
(1 - e ct)^3 = 1 - 3 e ct + 3 e^2 ct^2 - e^3 ct^3.
```

The gap is `(3/2) e^2 (1 - st^2 - ct^2)`, which is zero on the circle `ct^2 + st^2 = 1`.
No float and no limiting argument is used. The program checks the polynomial identity with
`change` and `show`, under `given(ct*ct + st*st == 1)`.

## Dependencies

- **K7-A15 (trig rates and endpoints).** The rates `dst/dt = ct` and `dct/dt = -st`, the
  relation `ct^2 + st^2 = 1`, and the endpoint values `sin(2 pi k) = 0`, `cos(2 pi k) = 1`
  and the period `2 pi`. In the ledger A15 is itself an open BLOCKER
  (`sorry_angle_addition_and_polar_parametrization`). This leaf takes those rates as the
  input to `change`; it does not derive them.
- **K7-A06 (FTC2).** `int_a^b f'(t) dt = f(b) - f(a)` for `C1 f`. In the ledger A06 is an
  open BLOCKER with no integral term former. This is the missing step I08a-5.
- **K7-A05 (FTC part 1).** The ledger also lists A05 (`H(x) = int_a^x h` is `C1` with
  `H' = h`) against I08, but this leaf does not need it: it supplies an explicit
  antiderivative `F3` and never forms `H(x) = int_a^x h`. A06 applied to the explicit `F3`
  is the only integral rule required.

K7-I06 (`int (1 - e cos t) = 2 pi`) is **not** used, although the ledger lists it; the cubic
is integrated directly by its own antiderivative. K7-I07 is not used either.

## What the prover checks, and what it does not

`uv run chemlean --sorries three_bodies/leaves/h5-mech-k7-i08a.chem.py` prints:

```
three_bodies/leaves/h5-mech-k7-i08a.chem.py: not finished (6 theorems; resting 2 on sorry, 2 on assumptions)
  ...:132: theorem 'sorry_I08a_needs_FTC2'
    to show: FTC2 (K7-A06): int_0^{2 pi} f' = f(2 pi) - f(0) for f = F3, with exact pi and the K7-A15 endpoints st(0) = st(2 pi k) = 0, ct = 1 there
    waiting for it: theorem 'I08a_assembled'
```

- **Checked:** the derivative identity (I08a-1), the two endpoint evaluations (I08a-2,
  I08a-3), and the endpoint algebra (I08a-4), all as exact rational polynomial identities.
- **Resting on assumptions:** I08a-1 and the assembled theorem, because the circle relation
  `ct^2 + st^2 = 1` is taken with `given`. This is a genuine hypothesis, recorded as such.
- **Resting on sorry:** the assembled theorem, through I08a-5.
- **Not checked:** the definite integral and the exact constant `pi`. `chemlean` has no
  `int`/`integral`/FTC construct and no exact `pi`; `pi` is an inexact error-ball and
  `turn` is exact only at rational shares, not at a symbolic angle (A15).

A negative control confirms I08a-1 is not vacuous: without `given(ct*ct + st*st == 1)` the
same `show` is rejected, and changing the right side to `(1 - e ct)^3 + ct` is rejected with
the failing case `st = 0, ct = 1, e = 10`.

## Joins by reading

The program cannot see any of these; they are stated here instead.

- **J1.** `st` and `ct` stand for `sin t` and `cos t`. In `change` they are separate
  unknowns. That their rates are `ct` and `-st`, and that `ct^2 + st^2 = 1`, is K7-A15.
  The file checks only the consequence of those rates and that relation.
- **J2.** At an angle `t = 2 pi k`, `sin t = 0` and `cos t = 1`, so I08a-3 with
  `T = 2 pi k` gives the endpoint value. That `sin(2 pi k) = 0` and `cos(2 pi k) = 1` is
  K7-A15's period `2 pi`.
- **J3.** The integrand of I08 is `(1 - e cos t)^3`, which is the right side of I08a-1.
  Matching `ct` there to `cos t` is J1.
- **J4.** The symbol `P` in I08a-4 is `pi`. `chemlean` has no exact `pi`, so naming `P`
  as pi is a hand join, and the closed form `pi (2 + 3 e^2)` rests on the same exact-pi
  gap as the integral. `P` is used for the endpoint algebra only; the value itself is
  stated in I08a-5's `sorry`, not proved from `P`.

## The missing certificate

A new rule of proof in `chemlean` is needed, and per the project rules it belongs there as
a pull request with its part in `certificates.py`, its tests, and an ADR:

- **A definite-integral term former with FTC2.** Write a definite integral
  `integral(a, b, body, d)` of a formula over an interval, and a step that, when `body` is
  the derivative `change(F, rates)` of a formula `F` in the same unknowns, replaces
  `integral(a, b, body, d)` by `F(b) - F(a)`. The checker must also know the exact value of
  the endpoints, here `sin(2 pi k) = 0`, `cos(2 pi k) = 1`, and an exact constant `pi`.
- **Or, minimally for this obligation,** an exact symbolic `pi` and a certificate
  `F(b) - F(a) = pi (2 + 3 e^2)` for the concrete `F3`, with the endpoint values supplied
  as facts. The two endpoint facts I08a-2 and I08a-3, and the derivative I08a-1, are
  already checked here and would be the inputs.

Until that rule exists, I08a is **not** closed. The derivative, endpoint values and
endpoint algebra are proved; the integral equality is open in `sorry_I08a_needs_FTC2`, and
no claim in this leaf rests on a float run.

## Files and commands

- Program: `three_bodies/leaves/h5-mech-k7-i08a.chem.py`
- Checks:
  - `uv run chemlean three_bodies/leaves/h5-mech-k7-i08a.chem.py`
  - `uv run chemlean --sorries three_bodies/leaves/h5-mech-k7-i08a.chem.py`
  - `uv run ruff check three_bodies/leaves/h5-mech-k7-i08a.chem.py`
  - `uv run ruff format --check three_bodies/leaves/h5-mech-k7-i08a.chem.py`
