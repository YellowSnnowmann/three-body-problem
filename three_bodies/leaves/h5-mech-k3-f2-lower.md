# h5-mech-k3-f2-lower: the lower distance side of K3 (F2), squared and exact

Leaf of [LEAF_B.md](../../LEAF_B.md), mechanical pass on K3 of
[K3-K4-MICRO-LEDGER.md](K3-K4-MICRO-LEDGER.md). It closes obligation **K3-03, lower side**,
which the ledger left as a hand "norm triangle" JOIN and which
[MECHANICAL-PROGRESS.md](MECHANICAL-PROGRESS.md) section 7 listed as next obligation 1.
Only the upper squared side existed, in
[h5-k3-turn-margin.chem.py](h5-k3-turn-margin.chem.py) `f2_distance_upper_squared`.

Companion program:
[h5-mech-k3-f2-lower.chem.py](h5-mech-k3-f2-lower.chem.py). Source:
[r2-g4-ledger-K3-margin-from-diameter-bound.md](r2-g4-ledger-K3-margin-from-diameter-bound.md)
section 1, (F2).

## 1. The obligation

Let `Y = (Y1, Y2)`, `q = (q1, q2)`, and `alpha`, `R`, `r` be reals with

    R^2 = Y1^2 + Y2^2,   r^2 = q1^2 + q2^2,   R >= 0,   r >= 0,   R >= r,
    -(Y.q) <= R r,       Y.q <= R r,          -1 <= alpha <= 1.

Show

    (R - r)^2 <= (Y1 + alpha q1)^2 + (Y2 + alpha q2)^2.

This is the squared form of the lower half of `R - r <= |Y + alpha q|`; the upper half is
already checked as `f2_distance_upper_squared`. `|Y.q| <= R r` is the Cauchy-Schwarz
(Lagrange identity) input, checked as `t02_lagrange_identity_plane` in
[h5-k7-direct-derivative-identities.chem.py](h5-k7-direct-derivative-identities.chem.py)
(row K3-04). No confinement, no turn, and no hypothesis H is used: the obligation is
pointwise in time and pure algebra from the four `given` facts above.

## 2. Statement of what is proved

- **Exactly, by the program.** `f2_distance_lower_squared` checks
  `(R - r)^2 <= |Y + alpha q|^2` for every case of the hypotheses above, with no other
  input. The theorem takes the two cases `alpha >= 0` and `alpha < 0`; each path is shown.

- **Status: closed exactly.** No bound is widened, no case dropped, no `sorry`, no float,
  no new proof rule. The program rests only on its own `given` hypotheses.

## 3. Proof

Write `S = Y.q = Y1 q1 + Y2 q2` and, for

    E = |Y + alpha q|^2 - (R - r)^2
      = (R^2 + 2 alpha S + alpha^2 r^2) - (R^2 - 2 R r + r^2)
      = 2 alpha S + alpha^2 r^2 + 2 R r - r^2.

It is enough to show `E >= 0`. The given bounds give `-R r <= S <= R r`. Which side of this
pair helps depends on the sign of `alpha`, so split there.

### 3.1 Case alpha >= 0

Use `S + R r >= 0`. Add and subtract the cross term to write

    E = 2 alpha (S + R r) + (1 - alpha) (2 R r - r^2 (1 + alpha)).

Both terms are non-negative.

- `2 alpha (S + R r) >= 0`: `alpha >= 0` and `S + R r >= 0`.
- `(1 - alpha) (2 R r - r^2 (1 + alpha)) >= 0`: `1 - alpha >= 0` from `alpha <= 1`, and
  `2 R r - r^2 (1 + alpha) = r (2R - r - alpha r) >= r (2R - 2r) >= 0`, using
  `alpha <= 1` and `R >= r`.

The program checks this completion with
`show(claim, using=[2 R r - r^2 (1 + alpha)])`, plus the givens `alpha >= 0`,
`S + R r >= 0`, `1 - alpha >= 0`, and the product rule for given facts.

### 3.2 Case alpha < 0

Use `S - R r <= 0`, that is `R r - S >= 0`. Then

    E = 2 alpha (S - R r) + (1 + alpha) (2 R r - r^2 (1 - alpha)).

Both terms are non-negative.

- `2 alpha (S - R r) >= 0`: `alpha < 0` and `S - R r <= 0` (the product of two negatives).
- `(1 + alpha) (2 R r - r^2 (1 - alpha)) >= 0`: `1 + alpha >= 0` from `alpha >= -1`, and
  `2 R r - r^2 (1 - alpha) = r (2R - r + alpha r) >= r (2R - 2r) >= 0`, using
  `alpha >= -1` and `R >= r`.

The program checks this with `show(claim, using=[2 R r - r^2 (1 - alpha)])`.

Every case has `alpha >= 0` or `alpha < 0`, so `E >= 0` always, which is the claim.

## 4. Joins made by reading

| Item | Status |
| --- | --- |
| (F2) in `r2-g4-ledger-K3-margin-from-diameter-bound.md` s.1 | read in full |
| `h5-k3-turn-margin.chem.py` `f2_distance_upper_squared` | read in full; mirrored |
| `h5-k7-direct-derivative-identities.chem.py` `t02_lagrange_identity_plane` | read as the source of `|Y.q| <= R r` |
| norm triangle `R - r <= |Y + alpha q|` from the squared bound | **join**, below |
| textbook Cauchy-Schwarz | not read in a text; the two `given` inequalities are its two signs |

The joins that no program checks:

1. **The sqrt extraction.** The assigned obligation is the squared inequality, and that is
   what the program checks. To read the distance statement
   `R - r <= |Y + alpha q|` out of it one uses that `t -> t^2` is increasing on the
   non-negative reals: `(R - r)^2 <= |Y + alpha q|^2` and `R - r >= 0`, `|Y + alpha q| >= 0`
   give `R - r <= |Y + alpha q|`. This monotonicity is a hand step, not a polynomial one.
   It is the same extraction the upper side already leaves to the reader, and it is not part
   of the squared obligation proved here.
2. **Cauchy-Schwarz.** `|Y.q| <= R r` is given in both signs; that it holds for the actual
   vectors `Y`, `q` is K3-04, checked in the K7 derivative file, and is an input here, not
   re-derived.

Nothing else is joined. The two case identities in section 3 are exact polynomial identities
and are checked, not asserted.

## 5. Why the hypotheses are all used

The search is not vacuous. Removing any one of `R >= r`, `alpha >= -1`, `alpha <= 1`, or
either Cauchy bound makes `chemlean` refuse the same theorem, with the expanded polynomial
still to be shown. That shows the proof draws on each hypothesis; it is not a claim that the
statement is false without them.

## 6. Checks run

```sh
uv run chemlean three_bodies/leaves/h5-mech-k3-f2-lower.chem.py
uv run chemlean --sorries three_bodies/leaves/h5-mech-k3-f2-lower.chem.py
uv run ruff check three_bodies/leaves/h5-mech-k3-f2-lower.chem.py
uv run ruff format --check three_bodies/leaves/h5-mech-k3-f2-lower.chem.py
```

All four pass. `chemlean` reports `1 theorems; resting 1 on assumptions` (the `given`
hypotheses listed in section 1, nothing else), `--sorries` lists none, `--evidence` shows the
two paths `a >= 0` and `-a > 0`, and both are shown.

## What is not shown

- The upper side is not repeated here; it is `f2_distance_upper_squared`.
- The sqrt extraction of join 1, which is not needed for the squared obligation.
- `|Y.q| <= R r` itself is the K3-04 input, checked elsewhere.
