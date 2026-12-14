# s1-tidal-force-and-potential-bounds-general: taylor-mvt feature retry

Date: 2026-12-14. Feature: **taylor-mvt**. Scope: only the scalar Taylor/MVT obligations of
`three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py` and its `.md`.
Vector parts were not attempted. No strict closure of the child is claimed.

## Result

**Blocked.** The feature cannot remove the one sorry in this leaf, and no scalar Taylor/MVT
sorry exists here to remove. The `.chem.py` is unchanged: same 7 theorems, same 1 sorry, same
assumptions. Nothing is promoted strict, not even as a candidate.

## Chemlean version and exact outputs

Read-only chemlean checkout at `../chemlean` (editable dependency in `pyproject.toml`):

```
git -C ../chemlean rev-parse HEAD
6f04e153299ade20f6e562c101820d66d7e436f7
```

The task names `6f04e153`; that is the checkout used. Commands run from
`/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`, exact output:

```
$ uv run chemlean three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py
three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py: not finished (7 theorems; resting 1 on sorry, 3 on assumptions)
exit=0

$ uv run chemlean --sorries three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py
three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py: not finished (7 theorems; resting 1 on sorry, 3 on assumptions)
  three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py:89: theorem 'taylor_remainder_and_segment_steps'
    to show: Taylor with integral remainder for F(z)=z/|z|^3 along the segment, with the norms 2, 6, 24
exit=0

$ uv run chemlean --proofs /tmp/s1-tidal-force-and-potential-bounds-general-feature-proofs.json three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py
three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py: not finished (7 theorems; resting 1 on sorry, 3 on assumptions)
/tmp/s1-tidal-force-and-potential-bounds-general-feature-proofs.json: ok (5 theorems about every case, checked again)
exit=0
```

The proofs file re-checks the 5 theorems that carry `shows`; the two others are the sorry and
`constants_at_theta_one_half`, whose equalities are checked inline without a `shows` list. This
is the same state as before the retry.

## What the read material says the feature can do

Read in the chemlean checkout: `docs/specs/intervals.md`, `docs/adr/0038-intervals-and-taylor-bounds.md`,
`docs/specs/language.md` (start), `src/chemlean/intervals.py`, and `src/chemlean/prover.py`
(`_is_plain`). The new words are:

- `increases(F, by=u, start=a, end=b)` — `F(b) - F(a) >= 0`, for `F` a polynomial.
- `mean_value(f, by=u, start=a, end=b, lower=m, upper=M)` — the MVT as an inequality, for a
  polynomial `f`.
- `taylor_bound(f, by=u, at=a, end=b, order=n, bound=M)` — the polynomial Taylor remainder
  `|f(b) - T(b)| <= M (b-a)^(n+1)/(n+1)!`, for a polynomial `f`.

All three build on one checker step, `increases`. The bound on the derivative is **shown**, not
taken, for a runner between the ends. The hard limits, from `_is_plain` and the specs:

- **Polynomials only.** The function and its variable must be a polynomial in unknowns.
  `_is_plain` refuses any atom that is a `square`, `least`, `inverse`, `integral`, `trig`,
  `pi_symbol`, `whole`, or `whole_turn`; a fraction such as `1/(1+u)` is refused.
- **One unknown runs.** The ends may not mention the runner, and the runner may not have a bound.
- **No vectors.** The language has no vector term former, no norm, and no vector-valued map.
- **No elementary or rational functions.** ADR 38 leaves `exp`, `log`, `sin`, `cos`, and rational
  functions for later.

Probe (scratch program in `/tmp`, not part of the repo): scalar `taylor_bound(u**4, order=2, bound=24)`,
`mean_value(u**3, ...)`, and `increases(u**2, ...)` all pass; the same `taylor_bound` on
`1/(1+u)` is refused with `the function has to be a polynomial in unknowns`.

## The exact sorry, and why the feature cannot reach it

Line 89:

```
return sorry("Taylor with integral remainder for F(z)=z/|z|^3 along the segment, with the norms 2, 6, 24")
```

The hand proof in the `.md` (sections 3 to 6) breaks into these parts:

1. **Segment geometry.** `|Y + s q| >= R - |s| r >= (1-theta) R` (reverse triangle inequality on
   `R^3`). Vector norm; no scalar Taylor/MVT.
2. **Taylor with integral remainder.** For `g(s) = F(Y + s h)`, vector-valued, `F(z) = z/|z|^3`:
   `g(1) - g(0) - g'(0) = int_0^1 (1-s) g''(s) ds`, and the order-two form with
   `(1-s)^2/2 g'''(s)`. Needs vector integrals and `|int v| <= int |v|`. `F` is rational in a
   vector, not a polynomial in one unknown.
3. **Derivative norms `2, 6, 24`.** The only scalar ingredient. `6` and `24` are already checked
   in this file as `second_derivative_norm_squared_is_at_most_36` and
   `third_derivative_norm_squared_is_at_most_16`; the `2` is the sibling
   `r2-g10-textbook-taylor-remainder-force.chem.py` first-derivative bound. These are polynomial
   inequalities in `c = z.h`, proved by `show`'s nonnegative sums under `c*c <= 1`. They are not
   Taylor/MVT claims and `taylor_bound` does not express or improve them.

So the sorry is the vector-valued Taylor theorem plus the vector segment bound. `taylor_bound`
takes a polynomial in one unknown; it cannot take `F(z) = z/|z|^3` (vector and rational), and
it cannot take even one component, which is rational and is refused by `_is_plain`. The scalar
part of the sorry is already machine-checked, so `--sorries` still lists only the vector part.

This matches the gap map: `CHEMLEAN-GAP-MAP.md` lists this child as **TM VE**, and says
"taylor-mvt (with vectors) finishes" it. taylor-mvt alone cannot.

## Attempts and why they do not count

- **`taylor_bound` on a scalar surrogate.** A scalar polynomial with the same derivative bounds
  gives the same constant `4`, and the feature proves it. But the leaf's map is not a scalar
  polynomial. Replacing the claim by that surrogate would add a convenient antecedent and weaken
  the claim, which the project rules forbid.
- **`increases` on the existing polynomial inequality.** `36 - (45c^4 - 18c^2 + 9)` is not
  monotone on `[-1, 1]` (it rises then falls to 0), so no single `increases` gives the universal
  bound. The universal statement `45c^4 - 18c^2 + 9 <= 36` for `c*c <= 1` is already proved by
  `show` through the factorization `9(1-c^2)(5c^2+3) >= 0`. There is no sorry here to remove.
- **Splitting the sorry into a scalar sorry and a vector sorry.** The scalar norms are already
  separate checked theorems, so the split would not remove or narrow anything. It would also
  change the theorem count, which this task forbids.

## Missing feature or mathematics for the exact step

- **Vectors** (the `VE` gap): vector-valued maps, vector integrals, a norm, and the reverse
  triangle inequality. This is not in chemlean at `6f04e153`.
- **A Taylor remainder rule for vector-valued `C^3` maps on a segment.** ADR 38's Taylor bound is
  for polynomials in one unknown. Even a scalar smooth non-polynomial is out of reach; the vector
  case needs a separate analytic rule plus `|int v| <= int |v|`.
- **The Gegenbauer/analytic identification of derivatives** (reads J1 to J4 in the `.md`) and the
  potential `Phi` construction are hand joins, outside taylor-mvt.

## Status

Blocked for the taylor-mvt feature. The sorry `taylor_remainder_and_segment_steps` at
`three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py:89` stands unchanged.
No `sorry` was removed, so no CANDIDATE STRICT is claimed, even pending a chemlean follow-up PR.
The child remains non-strict.
