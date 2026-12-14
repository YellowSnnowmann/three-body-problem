# r3-grid-approximation retry at chemlean ba63d6b4

Status: **CANDIDATE STRICT pending the chemlean follow-up PR. Not promoted strict.**
One named sorry is now proved. Four named sorries remain, all blocked on language features or on
analytic facts that the language cannot state.

- Worktree: `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`
- chemlean main: `ba63d6b472512d7cc275e7849c7aa8d76eb9db83` (`ba63d6b4`)
- Target: `three_bodies/leaves/r3-grid-approximation.chem.py` and `.md`
- Features used: the `exp`/`log` atoms and `integer(name)` at this commit.

## What was attempted

The whole file was read against the feature set, then each sorry was tried as a real claim.

1. **`product_difference`** (triangle inequality for a product difference). Proved. The two
   unknowns `q1`, `u2`, `q1p`, `u2p` are now declared with plain identifier names, the hypotheses
   `|q1| <= B`, `|u2p| <= B + d`, and both error bounds `|u2 - u2p| <= d`, `|q1 - q1p| <= d`
   are kept, and the theorem shows the two per-term bounds and the combined
   `|q1 u2 - q1p u2p| <= d (2B + d)`. No hint was needed.
2. **`nearest_integer_exists`** (the floor). Not proved. `integer(name)` exists at this commit,
   but there is no `floor(...)` in the language: `floor` is a `NameError` in a program, and the
   prover has no rule turning `n > 0` into `n - 1 >= 0` for an `integer`. ADR 39 is accepted
   for the checker only; its floor and `whole` atoms are written by hand, and the prover does
   not write them. A program cannot state the nearest integer yet.
3. **`weil_sum_product_inverse_root`, `naive_height_from_weil`.** Not proved. These name
   properties of the absolute logarithmic Weil height and the Mahler measure (sum/product/
   inverse/root laws, `h(a) = (1/deg a) log M(a)`, `H(a) <= 2^deg M(a)`). The language has no
   height atom, no Mahler measure, and no algebraic-number object. They are a source join
   (Bombieri-Gubler 1.5, Waldschmidt 3, quoted from memory, not read) and a non-polynomial
   analytic blocker.
4. **`r3_reconstruction_height`.** Not proved, for the same reason: the term-by-term table is a
   statement about `h`, a function the language does not have. `exp`/`log` give `e^u` and
   `log u` for an unknown real `u`, not a height `h(a)` of an algebraic number, so the table
   cannot be restated without substituting a model of its own. It also rests on the two quoted
   height facts above.
5. The five theorems already certified (`grid_error_from_rounding`, `grid_height_bound`,
   `closer_than_r_to_minus_c`, `ceiling_height_below_r_to_h`, `square_difference`) still check.
   No hypothesis was weakened, no case dropped, and no claim bent.

## Commands and actual output

Run from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`.

```
$ uv run chemlean three_bodies/leaves/r3-grid-approximation.chem.py
three_bodies/leaves/r3-grid-approximation.chem.py: not finished (11 theorems; resting 4 on sorry, 6 on assumptions)

$ uv run chemlean --sorries three_bodies/leaves/r3-grid-approximation.chem.py
three_bodies/leaves/r3-grid-approximation.chem.py: not finished (11 theorems; resting 4 on sorry, 6 on assumptions)
  three_bodies/leaves/r3-grid-approximation.chem.py:30: theorem 'nearest_integer_exists'
    to show: floor(y + 1/2) is an integer p with y - 1/2 < p <= y + 1/2
  three_bodies/leaves/r3-grid-approximation.chem.py:127: theorem 'weil_sum_product_inverse_root'
    to show: h(a+b) <= h(a)+h(b)+log 2; h(ab) <= h(a)+h(b); h(1/a) = h(a); h(a^(1/2)) = h(a)/2; h(a) = (1/deg a) log M(a)
    waiting for it: theorem 'r3_reconstruction_height'
  three_bodies/leaves/r3-grid-approximation.chem.py:135: theorem 'naive_height_from_weil'
    to show: H(a) <= 2^deg(a) M(a) = (2 e^h)^deg for deg(a) <= d*, since |coeff_k| <= C(d,k) M
    waiting for it: theorem 'r3_reconstruction_height'
  three_bodies/leaves/r3-grid-approximation.chem.py:141: theorem 'r3_reconstruction_height'
    to show: h(V2) <= l0 + 2 mu + 4T + rho + 2 log 2; h(V1) <= 1.5 l0 + 9T + 2 rho + 8.5 mu + 6.25 log 2 (term by term, see the .md section 4)

$ uv run chemlean --proofs /tmp/r3-grid-approximation-ba63-proofs.json three_bodies/leaves/r3-grid-approximation.chem.py
three_bodies/leaves/r3-grid-approximation.chem.py: not finished (11 theorems; resting 4 on sorry, 6 on assumptions)
/tmp/r3-grid-approximation-ba63-proofs.json: ok (6 theorems about every case, checked again)
```

The certificate count rose from 5 at the parent commit to 6; the new one is `product_difference`.
The sorry count fell from 5 to 4.

## Remaining blockers, named

- **`nearest_integer_exists`.** Language blocker, not mathematics: no `floor` constructor and no
  `whole` step in the prover (ADR 39, checker-only). Would need a chemlean PR exposing floor and
  the nearest-integer rule.
- **`weil_sum_product_inverse_root`, `naive_height_from_weil`, `r3_reconstruction_height`.**
  Source join plus non-polynomial analytic blocker: the source is Bombieri-Gubler, *Heights in
  Diophantine Geometry*, section 1.5, and Waldschmidt, *Diophantine Approximation on Linear
  Algebraic Groups*, section 3, quoted from memory and not read. The language has no height or
  Mahler-measure atom, so none of the three can be stated, let alone checked.
- The hand joins already listed at the top of the `.chem.py` (J1 to J3) are unchanged.
- The open external join **(CH) `C(H) < H`** of the `.md` remains, as before; it is not a sorry
  in the program.

## Files touched

- `three_bodies/leaves/r3-grid-approximation.chem.py`
- `three_bodies/leaves/r3-grid-approximation.md`
- `three_bodies/leaves/r3-grid-approximation.ba63d6b4-retry.md` (this file)

Nothing else was changed: no counts, parents, chemlean source, or config.
