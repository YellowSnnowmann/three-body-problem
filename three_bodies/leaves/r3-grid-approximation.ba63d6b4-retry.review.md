# Independent review: r3-grid-approximation at ba63d6b4

`candidate=true`

Status: **CANDIDATE STRICT pending the chemlean follow-up PR. Not promoted strict now.**

The scoped retry is accepted. The editable chemlean checkout is at
`ba63d6b472512d7cc275e7849c7aa8d76eb9db83` (`ba63d6b4`). Fresh checks reproduce the author's
counts and outputs.

## Claim and certificate review

- `product_difference` keeps the intended general bound
  `|q1 u2 - q1p u2p| <= d (2B + d)`. Its hypotheses are exactly `|q1| <= B`,
  `|u2p| <= B+d`, `|u2-u2p| <= d`, and `|q1-q1p| <= d`, with the pre-existing `B,d > 0`.
  The two returned term bounds and the upper and lower combined bounds match the claim in the
  note. No hypothesis was weakened, no case was dropped, and no substitute model was introduced.
- `q1`, `u2`, `q1p`, and `u2p` are plain `unknown` identifiers. They have no hidden bounds.
- The fresh certificate file has six theorem entries. `product_difference` maps to `shows`
  `[8, 9, 10, 11]`; statements 8 and 9 are the per-term upper bounds, and statements 10 and 11
  are the combined lower and upper bounds. Each uses rule `numbers`, the eight displayed `given`
  inequalities, and only the declared `B,d > 0` atom bounds. The algebraic identity is exactly
  `q1(u2-u2p) + u2p(q1-q1p) = q1u2-q1pu2p`; the lower bound is certified from the same hypotheses
  applied with reversed signs. There is no `sorry`, hand join, or quoted/read source join inside
  this newly certified obligation.
- The other five certificates remain `grid_error_from_rounding`, `grid_height_bound`,
  `closer_than_r_to_minus_c`, `ceiling_height_below_r_to_h`, and `square_difference`.
- The target still has four sorries, so this is a partial-target result only. The retry record
  correctly leaves the leaf conditional and does not claim whole-file strict completion.

## Fresh commands and exact outputs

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

$ uv run chemlean --proofs /tmp/r3-grid-approximation-ba63-review-proofs.json three_bodies/leaves/r3-grid-approximation.chem.py
three_bodies/leaves/r3-grid-approximation.chem.py: not finished (11 theorems; resting 4 on sorry, 6 on assumptions)
/tmp/r3-grid-approximation-ba63-review-proofs.json: ok (6 theorems about every case, checked again)
```

## Open blockers

- `nearest_integer_exists`: the language lacks a floor constructor and the prover lacks the needed
  integer/`whole` step. This needs the chemlean follow-up PR; ADR 39's checker-only atoms do not
  discharge the program obligation.
- `weil_sum_product_inverse_root`, `naive_height_from_weil`, and `r3_reconstruction_height`: these
  remain explicit Weil-height/Mahler-measure source and analytic joins. The sources are identified
  as quoted from memory and not read. None is hidden inside `product_difference`.
- The pre-existing hand joins J1-J3 and open `(CH) C(H) < H` remain outside the newly certified
  obligation and keep the broader result conditional.

No proof, count, parent, chemlean source, configuration, or other file was edited by this review.
