# h5-mech-k7-d07b: the scalar step from K7-D07 to `R'' >= -|Y''|`

Closes the J4 gap recorded in [MECHANICAL-PROGRESS.md](MECHANICAL-PROGRESS.md) §7 item 2:
the step between the radial-acceleration identity K7-D07 and the twice-integrated
bound K7-A06. It is the mean-value/Cauchy join, not a `sorry`.

**Status: proved.** The program
[h5-mech-k7-d07b.totum.py](h5-mech-k7-d07b.totum.py) checks 5 theorems with no `sorry`;
`--sorries` lists nothing. Every statement is an exact rational inequality or exact
algebra; no float is used and no claim is weakened. The boundary cases `b = 0` and
`W = 0` are included.

## Statement

Let `R = |Y| > 0`, `V = Y'`, `R' = (Y·V)/R`, `A = Y·Y''`, `W = |Y''| >= 0`, and

    b = |V|^2 - R'^2.

Suppose `b >= 0` and `A >= -R W`. The radial-acceleration identity K7-D07 says

    R'' = (|V|^2 - R'^2)/R + (Y·Y'')/R = b/R + A/R.

The obligation is

    R'' >= -W = -|Y''|.

The twice-integrated consequence of this (K7-A06) is **not** part of this leaf.

## Proof

All quantities are real and `R > 0`.

1. `b >= 0` gives `b/R >= 0`.
2. `A >= -R W` and `R > 0` give, dividing by `R`, `A/R >= -W`.
3. Adding 1 and 2, `R'' = b/R + A/R >= -W`.

Each step is checked exactly by the prover, including the division by a
strictly positive number and the addition of two lower bounds. Nothing else is used.

## What the program checks

| theorem | exact statement |
|---|---|
| `d07b_velocity_gap_is_nonnegative` | `R = sqrt(Y1^2+Y2^2)`, `R' = (Y·V)/R` => `b = \|V\|^2 - R'^2 >= 0` |
| `d07b_pairing_with_normal_is_bounded` | `R = \|Y\|`, `W = \|Y''\|` => `Y·Y'' >= -R W` |
| `d07b_gap_term_over_radius_is_nonnegative` | `R > 0`, `b >= 0` => `b/R >= 0` |
| `d07b_normal_term_over_radius_is_at_least_minus_norm` | `R > 0`, `A >= -R W` => `A/R >= -W` |
| `d07b_radial_acceleration_is_at_least_minus_norm` | `R > 0`, `b >= 0`, `W >= 0`, `A >= -R W`, `R'' = b/R+A/R` => `R'' >= -W` |

The last theorem is the obligation itself, with the K7-D07 identity supplied as the
equality `R'' = b/R + A/R`. The first two theorems re-check, from the component
definitions, the two signs the identity feeds on; they match the Cauchy step already
checked as K7-T02 (`t02_lagrange_identity_plane`) in
[h5-k7-direct-derivative-identities.totum.py](h5-k7-direct-derivative-identities.totum.py).

A negative check confirms the proof is not vacuous: dropping `A >= -R W` makes the
last claim unprovable (the prover refuses `W + R'' >= 0`), as it must, since
`R = 1`, `b = 0`, `A = -1`, `W = 0` would violate it.

## What is joined by reading

* **K7-D07 is taken as checked.** The identity `R'' = (|V|^2 - R'^2)/R + (Y·Y'')/R`
  is proved in `h5-k7-direct-derivative-identities.totum.py` and is not re-derived
  here. The only reading is definitional: `b = |V|^2 - R'^2` and `A = Y·Y''` are the
  same names the identity uses, so `b/R + A/R` is its right-hand side.
* **K7-T02 is taken as checked.** The two component lemmas re-check the Cauchy
  inequalities that give `b >= 0` and `A >= -R W`; the space form of the same
  Lagrange identity is checked in the same dependency file. The scalar composition
  does not depend on dimension.
* **The two component lemmas are the plane form**, matching the plane form of
  `d07_radial_acceleration_identity`. The scalar theorem is dimension-free and holds
  in space as well.
* **K7-A06 is outside.** Integrating `R'' >= -W` twice to get the trial bound uses
  the fundamental theorem of calculus and the initial values; that step is a separate
  obligation and is neither needed nor claimed here.

## Check results

Run from `worktrees/h-polar-leaves`:

```sh
uv run totum three_bodies/leaves/h5-mech-k7-d07b.totum.py
uv run totum --sorries three_bodies/leaves/h5-mech-k7-d07b.totum.py
uv run ruff check three_bodies/leaves/h5-mech-k7-d07b.totum.py
uv run ruff format --check three_bodies/leaves/h5-mech-k7-d07b.totum.py
```

Output: `ok (5 theorems; resting 5 on assumptions)`; `--sorries` lists nothing;
`ruff check` and `ruff format --check` pass. "On assumptions" means the theorems use
`given`, which is the statement's hypotheses, not a hidden step.

## Sources

* [h4-k7-clock-direct-first-exit.md](h4-k7-clock-direct-first-exit.md), §3.4 — read.
  The hand argument this leaf mechanises.
* [h5-k7-direct-derivative-identities.totum.py](h5-k7-direct-derivative-identities.totum.py)
  — read. Supplies the checked K7-D07 identity and the K7-T02 Lagrange identity.
* [MECHANICAL-PROGRESS.md](MECHANICAL-PROGRESS.md), §3.3 and §7 item 2 — read.
  Records this as the J4 scalar join.

No paper is used. Nothing here rests on an unread source.
