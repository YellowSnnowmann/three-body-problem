# r2-g10-textbook-floor-half

Status: **proved-conditional** on two named hand joins: J1 (division with remainder, rational y)
and J2 (existence of the floor of a real number, Archimedean axiom). J2 IS needed by the leaf
`r3-grid-approximation`: it rounds Q x for x a coordinate of the four-tuple X(R), which is real
algebraic and not rational (V1 is a square root). Only the rounded point p/Q is rational. No `sorry` in
the file. Program: `r2-g10-textbook-floor-half.chem.py`. `uv run chemlean <file>` gives
`ok (8 theorems; resting 6 on assumptions)`. `--sorries` lists none.

## Joins by reading, and sources

- **J1 (hand).** For integers N and M > 0 there are integers p and r with
  2Mp + r = 2N + M and 0 <= r < 2M. This is division with remainder, which is the definition of
  `floor` on the rationals. It is not proved in chemlean. The file takes the identity as a given
  and checks it on 40 x 241 rationals by an exact finite run (evidence, not proof).
- **J2 (hand).** The statement for real y that are not rational needs the Archimedean axiom
  (a greatest integer <= t exists). The leaf DOES need this case: y = Q x with x a real
  coordinate of X(R) (an earlier version of this note said the leaf only uses rational y; that
  was wrong, since only the grid point p/Q is rational). The theorem `nearest_integer_exists`
  covers real y as well, once J2 is granted: take M = 1 and r = 2(y + 1/2 - p) with p the
  greatest integer <= y + 1/2, so 2p + r = 2y + 1 and 0 <= r < 2. The file's check on
  rationals does not cover real y; the real case rests on J2 by reading.
- **J3 (read).** The two statements are those of the sorries `nearest_integer_exists` and
  `product_difference` in `r3-grid-approximation.chem.py`, which I read. In the second, the
  sorry text says "|u2'| <= B + d"; this follows from |u2| <= B and |u2 - u2'| <= d, and the
  file shows it.
- Sources: none external. Nothing read outside the repo. Nothing rests on a quoted paper.

## 1. Rounding

Claim. Let y be rational, y = N/M with M > 0. Put p = floor(y + 1/2). Then p is an integer and
y - 1/2 < p <= y + 1/2, so |y - p| <= 1/2.

Proof. Write y + 1/2 = (2N + M)/(2M). By J1, 2Mp + r = 2N + M with 0 <= r < 2M. Divide by 2M:
p + r/(2M) = y + 1/2, with 0 <= r/(2M) < 1. So p <= y + 1/2 and p > y + 1/2 - 1 = y - 1/2.
Subtract y: -1/2 < p - y <= 1/2. Hence |y - p| <= 1/2.

In chemlean, with y, M, p, r unknowns and the given `2 M p + r == 2 M y + M`:

- `floor_half_upper`: from r >= 0 and M > 0, shows M (2y + 1 - 2p) >= 0, then 2y + 1 - 2p >= 0.
- `floor_half_lower`: from r < 2M, shows 2p - 2y + 1 > 0.
- `nearest_integer_exists`: both sides, giving y - p <= 1/2 and y - p >= -1/2.
- `floor_half_on_many_rationals`: exact check on M = 1..40, N = -120..120 (evidence).

The "rests on assumptions" count in the output is the given identity of J1.

Note on the leaf: the leaf calls it with y = Q x, a rational. The conclusion
`|Q x - p| <= 1/2` is what `grid_error_from_rounding` takes as input.

## 2. Product difference

Claim. If |a| <= B, |b| <= B, |a - a'| <= d, |b - b'| <= d, then
|a b - a' b'| <= B d + (B + d) d. (Here a = q1, a' = q1', b = u2, b' = u2'.)

Proof. a b - a' b' = a (b - b') + b' (a - a'). This is an identity (`product_identity`).
First, |b'| <= |b| + |b - b'| <= B + d. Then |a (b - b')| <= B d and
|b' (a - a')| <= (B + d) d. The triangle inequality gives the claim.

In chemlean the absolute values are split into two one-sided inequalities. Each product bound
comes from two products of given facts that are not below zero, for example
(B - a)(d - (b - b')) >= 0 and (B + a)(d + (b - b')) >= 0 for the upper bound of a (b - b').
`product_difference_upper` and `product_difference_lower` show both sides; `product_difference`
joins them. No sorry stands for any step.

## What replaces the sorries

In `r3-grid-approximation.chem.py` the two sorries can be replaced by calls to the theorems here
(`nearest_integer_exists` by the rounding theorem, with J1 as a stated hand join; and
`product_difference` by the file's `product_difference`). I did not edit that file.

## Corrections to the statement

- "For every rational (indeed real) y": true, but the real case rests on J2 and is not shown
  in the file. The leaf needs the real case (see J2), so it rests on J2.
- The target is not fully "every step shown" because J1 is a hand join. Hence
  `proved-conditional`, not `proved`.
