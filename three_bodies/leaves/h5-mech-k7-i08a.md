# K7-I08a — the cubic antiderivative behind `int (1 - e cos t)^3`

**Claim (I08, K7-MICRO-LEDGER).** For every eccentricity `e`,
`int_0^{2 pi} (1 - e cos t)^3 dt = pi (2 + 3 e^2)`.

**This leaf.** It proves the whole obligation exactly, with no `sorry`, no float, and
no reading join. The route is an explicit cubic antiderivative
`F3(t) = t - 3 e sin t + 3 e^2 (t/2 + sin t cos t / 2) - e^3 (sin t - sin^3 t / 3)`,
whose derivative is `(1 - e cos t)^3`, evaluated at the two endpoints by FTC2.

| Part | Statement | Status |
| --- | --- | --- |
| I08a-1 | `dF3/dt = (1 - e cos t)^3` | checked exactly |
| I08a-2 | `F3(0) = 0` | checked exactly |
| I08a-3 | `F3(2 pi k) = 2 pi k (1 + 3 e^2/2)` | checked exactly |
| I08a-4 | `2 pi (1 + 3 e^2/2) = pi (2 + 3 e^2)` | checked exactly |
| I08a-5 | `int_0^{2 pi k} (1 - e cos t)^3 dt = 2 pi k (1 + 3 e^2/2)` | checked exactly (FTC2) |

At `k = 1`, I08a-5 reads `int_0^{2 pi} (1 - e cos t)^3 dt = 2 pi + 3 e^2 pi`, and
I08a-4 rewrites the right side as `pi (2 + 3 e^2)`. The `k`-general integral is
stronger than the I08 statement; the statement at `k = 1` is the parent exactly.
Nothing is weakened: the derivative, both endpoints, the endpoint algebra, and the
definite integral are all exact identities, and the integral is the library's own
FTC2 rule applied to the explicit `F3`.

The proof uses the chemlean rules merged on `main` at `0269143d`:

- **A15 (#120).** Exact symbolic `sin` and `cos` on an `angle`, the exact angle
  `pi_angle`, and the exact whole turn `whole_turn(k)` whose waves are `0` and `1`.
  The trig rates are intrinsic to `change` in the wave language, so this file assumes
  no circle relation; the identity `sin^2 t + cos^2 t = 1` is the library's rule.
- **A06 (#119), wave path (#121), soundness fixes (#122).**
  `integral(F, [(t, 1)], by=t, start=0, end=whole_turn(k))` is FTC2,
  `int_a^b F' = F(b) - F(a)`, evaluated exactly at a whole turn.

## Why I08a-1 is true

Expanding with the product rule and the rates `(sin t)' = cos t`, `(cos t)' = -sin t`:

```
dF3/dt = 1 - 3 e cos t
         + (3/2) e^2 (1 + cos^2 t - sin^2 t)
         - e^3 (cos t - sin^2 t cos t)
       = 1 - 3 e cos t + (3/2) e^2 (1 + cos^2 t - sin^2 t) - e^3 cos^3 t,
```

and

```
(1 - e cos t)^3 = 1 - 3 e cos t + 3 e^2 cos^2 t - e^3 cos^3 t.
```

The gap is `(3/2) e^2 (1 - sin^2 t - cos^2 t)`, which is zero on the circle. The wave
language carries that circle identity intrinsically, so the file needs no `given`.
The program checks the identity with `change` and `show`. No float and no limiting
argument is used.

## Hypotheses and conclusions, precisely

| Part | Hypotheses | Conclusion |
| --- | --- | --- |
| I08a-1 | `t = angle("t")`, `e` ordinary; rates `t' = 1` (A15 wave rates) | `change(F3, [(t,1)]) == (1 - e cos t)^3` |
| I08a-2 | zero angle, `e` ordinary | `F3(0) == 0` |
| I08a-3 | `k = integer("k")`, `e` ordinary | `F3(whole_turn(k)) == whole_turn(k) * (1 + 3 e^2/2)` |
| I08a-4 | `e` ordinary, exact `pi_angle` | `2 pi (1 + 3 e^2/2) == pi (2 + 3 e^2)` |
| I08a-5 | `F3`, `t = angle("t")`, `k = integer("k")`, `e` ordinary | `integral(F3, [(t,1)], by=t, start=0, end=whole_turn(k)) == whole_turn(k) * (1 + 3 e^2/2)` |

The pieces cover I08: I08a-1 says `F3` is an antiderivative of the integrand on all
of `R`; I08a-2 and I08a-3 give the two endpoint values; I08a-5 (FTC2) connects them;
I08a-4 turns `2 pi + 3 pi e^2` into `pi (2 + 3 e^2)`.

## Dependencies

- **K7-A15 (trig rates and endpoints).** The exact waves of `angle("t")`, their rates
  under `change`, the exact `pi_angle`, and the exact whole turn `whole_turn(k)`. In the
  ledger A15 was a BLOCKER; it is supplied here by the merged chemlean A15 (#120), so
  this leaf no longer names it as an open dependency. The file uses it as a library
  rule; it does not restate the trig derivatives as an assumption.
- **K7-A06 (FTC2).** `int_a^b F' = F(b) - F(a)`. In the ledger A06 was a BLOCKER with
  no integral term former. It is supplied here by the merged chemlean A06 (#119) plus
  the wave path (#121) and its soundness fixes (#122).
- **K7-A05 (FTC part 1).** Not used. The leaf supplies an explicit antiderivative `F3`
  and never forms `H(x) = int_a^x h`.
- **K7-I06 and K7-I07.** Not used. The cubic is integrated directly by its own
  antiderivative; the linear result I06 is not needed.

## What the prover checks

`uv run chemlean --sorries three_bodies/leaves/h5-mech-k7-i08a.chem.py` prints:

```
three_bodies/leaves/h5-mech-k7-i08a.chem.py: ok (6 theorems)
```

No `sorry` and no `given` assumption remains. `uv run chemlean --proofs FILE ...`
rechecks every case from the written proof file:

```
three_bodies/leaves/h5-mech-k7-i08a.chem.py: ok (6 theorems)
FILE: ok (5 theorems about every case, checked again)
```

`uv run chemlean --evidence ...` reports each wave theorem "rests on the trig circle".
That is the library's A15 rule `sin^2 t + cos^2 t = 1`, a prover rule, not a
hypothesis this file supplies; `--sorries` lists no assumptions on the file.

## Negative controls

The statements are not vacuous, and the exact shapes matter:

- Changing the derivative right side to `(1 - e cos t)^3 + cos t` is rejected:
  `'- cos(t) == 0' ... fails for t = -1000`.
- Changing it to `(1 - e cos t)^3 + e^2 cos t` is rejected: fails for `e = -1000`.
- Claiming the integral equals `whole_turn(k)` (dropping the `3 e^2/2` term) is
  rejected: fails for `e = -1000, k = -3`.
- Replacing the `t/2` coefficient in `F3` by `t/3` and keeping the same integral value
  is rejected: fails for `e = -1000, k = -3`.
- A scaled endpoint `2 * pi_angle` is refused: "the end of a wave integral has to be
  0, one fixed ordinary angle, or whole_turn(k)".

## Joins by reading

None remain.

- `sin t` and `cos t` are the library's own exact waves on `angle("t")`; their rates
  are the A15 rule, not a declaration this file supplies.
- The endpoints are the library's exact `whole_turn(k)` waves, not named placeholders
  for `sin` and `cos`.
- I08a-4 uses the exact `pi_angle`, not a generic symbol named `P` for `pi`.
- The derivative I08a-1 and the integral I08a-5 use the identical `F3` expression in
  the identical atoms `t`, `sin(t)`, `cos(t)`, so identifying the integrand of I08a-5
  with `F3'` is substitution of equals, not a semantic join.

**One representation point, not a proof step.** `whole_turn(1)` is the exact angle
`2 pi` and `pi_angle` is the exact `pi`, but the library keeps those atoms apart:
`whole_turn(1) == 2 * pi_angle` is not derivable from the wave rules alone. I08a-5
states the integral value in the `whole_turn` spelling; that this is `pi (2 + 3 e^2)`
is the checked scalar identity I08a-4 together with the definition of `whole_turn(k)`
as the exact angle `2 pi k`. This is the whole-turn versus literal-pi spelling limit
recorded in `CHEMLEAN-WAVE-INTEGRAL-DESIGN.md`, not a hidden assumption.

## Files and commands

- Program: `three_bodies/leaves/h5-mech-k7-i08a.chem.py`
- Checks:
  - `uv run chemlean three_bodies/leaves/h5-mech-k7-i08a.chem.py`
  - `uv run chemlean --sorries three_bodies/leaves/h5-mech-k7-i08a.chem.py`
  - `uv run chemlean --proofs /tmp/i08a-proofs.txt three_bodies/leaves/h5-mech-k7-i08a.chem.py`
  - `uv run ruff check three_bodies/leaves/h5-mech-k7-i08a.chem.py`
  - `uv run ruff format --check three_bodies/leaves/h5-mech-k7-i08a.chem.py`
