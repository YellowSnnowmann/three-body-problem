# h5-mech-k3-k7-d09-rem: the lifted-angle remainder after `X = e cos`, `Z = e sin`

Closes the hand step of [h4-k7-clock-lifted-hit.md](h4-k7-clock-lifted-hit.md) section 5,
the line just before (11): the exact rewrite

    rem := theta' - l/r = [ cos theta (l'y + l B) + sin theta (rho' r) ] / e.

The derivative that produces `theta'` is K7-D09: its numerator identity is checked, and the
passage from that numerator to the rate is the hand step of the source's section 4(c), in a
source program that rests 11 theorems on named sorries. That step is consumed here as a
hypothesis, not closed here. What this leaf supplies is the substitution `X = e c`,
`Z = e s`, `c^2 + s^2 = 1`, `e > 0`, and the cancellation of one factor of `e`. It is pure
algebra.

**Status: proved.** The program
[h5-mech-k3-k7-d09-rem.totum.py](h5-mech-k3-k7-d09-rem.totum.py) checks 5 theorems with no
`sorry`; `--sorries` lists nothing. Every statement is an exact rational identity or exact
inequality. No float is used, no claim is strengthened or weakened, and no new rule of proof
is added to totum.

## Statement

Let `e > 0`, `X = e c`, `Z = e s` with `c^2 + s^2 = 1`, `l > 0`, `r > 0`, and

    N = X (l' y + l B) + Z (rho' r).

Suppose

    theta' = l/r + N/e^2.

Then

    theta' - l/r = [ c (l' y + l B) + s (rho' r) ] / e.

The hypothesis `r > 0` is the domain condition that `l/r` needs (in the source, `r = |q| > 0`).
Nothing else about `r` is used. The identity `c^2 + s^2 = 1` is not needed for this rewrite
either: it enters only the companion theorem `rem_xy_on_the_circle`, which connects the
substitution to the checked circle identity. That is stated below rather than hidden.

## Dependencies

- **K7-D09 numerator identity** — `d09_angle_numerator_identity` in
  [h5-k7-direct-derivative-identities.totum.py](h5-k7-direct-derivative-identities.totum.py).
  It gives `X Z' - Z X' = l e^2/r + X l B + X l' y + Z rho' r`, whence
  `theta' = l/r + N/e^2` with `N` as above (source section 4(c)). The numerator identity is
  checked; the passage from it to the rate is the hand step of the source's section 4(c) /
  section 1 lemma, and that source program is not fully closed (11 theorems rest on named
  sorries: FTC/elementary integrals, one integration by parts, the lift's global existence,
  and the angle-time change of variables). None of those is used here, and the rate is
  consumed as a hypothesis, so no closure of it is claimed. Read, not re-derived here.
- **Circle identity** — `circle_identity` in
  [h4-k7-clock-lifted-hit.totum.py](h4-k7-clock-lifted-hit.totum.py):
  `X^2 + Z^2 = e^2`. Read. The theorem `rem_xy_on_the_circle` re-checks the piece the
  substitution supplies, `X = e c`, `Z = e s`, `c^2 + s^2 = 1 => X^2 + Z^2 = e^2`.
- **Source proof** — [h4-k7-clock-lifted-hit.md](h4-k7-clock-lifted-hit.md) sections 4 and 5,
  read in the worktree. It names `c = cos theta`, `s = sin theta` for the continuous lift.

## Proof

All quantities are real, `e > 0`, `l > 0`, `r > 0`.

1. Subtract `l/r` from the rate. `theta' = l/r + N/e^2` gives `theta' - l/r = N/e^2`
   (`rem_rate_split`).
2. Substitute `X = e c` and `Z = e s` into `N`:

       N = e c (l'y + l B) + e s (rho' r).

   Divide by `e^2 = e e` and cancel one `e` from each term, using `e > 0`:
   `N/e^2 = [c (l'y + l B) + s (rho' r)]/e` (`rem_numerator_over_e_squared`).
3. Compose 1 and 2: `theta' - l/r = [c (l'y + l B) + s (rho' r)]/e`
   (`rem_identity`, the obligation).

Step 2 is the whole content. `e > 0` is used exactly once, to cancel a factor of `e`
without changing the sign or the value. No case is dropped and no bound is introduced.

## What the program checks

| theorem | exact statement |
|---|---|
| `rem_xy_on_the_circle` | `e c == X`, `e s == Z`, `c^2 + s^2 == 1` => `e^2 == X^2 + Z^2` |
| `rem_numerator_over_e_squared` | `e > 0`, `e c == X`, `e s == Z`, `c^2 + s^2 == 1`, `X (l'y+lB) + Z rho' r == N` => `N/e^2 == [c(l'y+lB) + s(rho' r)]/e` |
| `rem_rate_split` | `r > 0`, `e > 0`, `l/r + N/e^2 == theta'` => `theta' - l/r == N/e^2` |
| `rem_identity` | all the hypotheses above together => `theta' - l/r == [c(l'y+lB) + s(rho' r)]/e` |
| `rem_is_bounded_by_the_two_coefficients` | `c^2 + s^2 == 1` => `(c A + s C)^2 <= A^2 + C^2` |

`rem_identity` is the obligation itself, stated in the exact form of the source line.
`rem_is_bounded_by_the_two_coefficients` is the exact Cauchy step that (11) uses next; it
is included so the rewrite is shown to feed the bound that follows it, not as a substitute
for any part of the rewrite.

## Negative checks

A proof that would pass without its hypotheses proves nothing. Two checks were run on
throwaway copies outside the worktree:

- **Dropping `X == e c`** (keeping the rest) makes `rem_identity` unprovable: the prover
  answers `cannot show '(- e l + e r theta - c l B r - c lp y r - s rhop r^2)/(r)/(e) == 0'
  for every case`. The substitution is load-bearing.
- **Dropping the rate equation** `l/r + N/e^2 == theta'` likewise makes it unprovable. The
  rate is a genuine hypothesis and is not manufactured from `N`.

- **Dropping `c^2 + s^2 == 1`** leaves `rem_identity` provable. This is reported rather than
  hidden: the rewrite is algebra on `X = e c`, `Z = e s` alone, and `c^2 + s^2 = 1` belongs to
  the circle side, checked by `rem_xy_on_the_circle`. Keeping it in `rem_identity` is faithful
  to the source hypothesis, not a prop for the proof.

## What is joined by reading

- **The rate `theta' = l/r + N/e^2` is K7-D09.** Its numerator identity is checked in
  `h5-k7-direct-derivative-identities.totum.py`; the passage from that numerator to the rate
  is the source leaf's section 4(c), a hand step in a file that still rests 11 theorems on
  named sorries. This leaf consumes the rate as a hypothesis and does not re-derive it, so it
  is conditional on that step and does not claim the source's sorries are closed.
- **`c` and `s` are `cos theta` and `sin theta`.** The source leaf names them so in section
  4(b), as the continuous lift of `(X, Z)/e`. No program can see the trig names; only
  `c^2 + s^2 = 1` is algebraic, and it is used only in `rem_xy_on_the_circle`.
- **`X^2 + Z^2 = e^2` is the checked circle identity.** The substitution side is re-checked
  here; the equality itself is taken from the dependency program.
- **`r > 0`** is carried as a domain condition for `l/r`. The source has `r = |q| > 0`; no
  other property of `r` is used.

## Check results

Run from `worktrees/h-polar-leaves`:

```text
$ uv run totum three_bodies/leaves/h5-mech-k3-k7-d09-rem.totum.py
three_bodies/leaves/h5-mech-k3-k7-d09-rem.totum.py: ok (5 theorems; resting 5 on assumptions)
$ uv run totum --sorries three_bodies/leaves/h5-mech-k3-k7-d09-rem.totum.py
three_bodies/leaves/h5-mech-k3-k7-d09-rem.totum.py: ok (5 theorems; resting 5 on assumptions)
$ uv run ruff check three_bodies/leaves/h5-mech-k3-k7-d09-rem.totum.py
All checks passed!
$ uv run ruff format --check three_bodies/leaves/h5-mech-k3-k7-d09-rem.totum.py
1 file already formatted
```

"Resting on assumptions" is totum's count of theorems that use their `given` hypotheses;
here the assumptions are exactly the hypotheses stated above. `--sorries` lists nothing.
