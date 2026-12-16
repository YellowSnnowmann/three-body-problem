# h5-mech-k3-f2-unsquared: `d = |Y + alpha q|` between `R - r` and `R + r`, exactly

Leaf of [LEAF_B.md](../../LEAF_B.md), mechanical pass on K3 of
[K3-K4-MICRO-LEDGER.md](K3-K4-MICRO-LEDGER.md). It closes the unsquared half of obligation
**K3-03** (K3 (F2)): the distance extraction that
[h5-mech-k3-f2-lower.md](h5-mech-k3-f2-lower.md) and
[h5-k3-turn-margin.totum.py](h5-k3-turn-margin.totum.py) both left as a hand step.

Companion program:
[h5-mech-k3-f2-unsquared.totum.py](h5-mech-k3-f2-unsquared.totum.py). Source:
[r2-g4-ledger-K3-margin-from-diameter-bound.md](r2-g4-ledger-K3-margin-from-diameter-bound.md)
section 1, (F2).

**Note on a file name.** The task named `h5-mech-k3-turn-margin.totum.py`. That file does not
exist. The upper squared theorem is `f2_distance_upper_squared` in
[h5-k3-turn-margin.totum.py](h5-k3-turn-margin.totum.py), which was read in full and is the one
mirrored here.

## 1. The obligation, with exact quantifiers

For all reals `Y1, Y2, q1, q2, alpha, R, r, d`, with

    R^2 = Y1^2 + Y2^2,
    r^2 = q1^2 + q2^2,
    R >= 0,   r >= 0,   R >= r,
    -1 <= alpha <= 1,
    Y1 q1 + Y2 q2 <= R r,
    -(Y1 q1 + Y2 q2) <= R r,          (so |Y.q| <= R r)
    d >= 0,
    d^2 = (Y1 + alpha q1)^2 + (Y2 + alpha q2)^2,

show both

    R - r <= d        and        d <= R + r.

This is pointwise in time. No confinement, no turn, no hypothesis H, and no other leaf is used.
`|Y.q| <= R r` is Cauchy-Schwarz and is an input, checked as `t02_lagrange_identity_plane` in
[h5-k7-direct-derivative-identities.totum.py](h5-k7-direct-derivative-identities.totum.py)
(row K3-04).

## 2. Statement of what is proved

- **Exactly, by the program.** The theorem `f2_distance_unsquared` checks `R - r <= d` and
  `d <= R + r` for every case of the hypotheses in section 1. It is one theorem; the final
  line is the conjunction of the two `show`s. The lower squared side is proved on the two
  paths `alpha >= 0` and `alpha < 0`; the upper squared side is direct.
- **Status: closed exactly.** No square root, no monotonicity of `t -> t^2` as a separate rule,
  no FTC, no new prover rule, no `sorry`, no float. Both squared sides are re-derived inside
  this program from the primitive hypotheses, so the theorem rests on nothing but its givens.

The step that the earlier leaves called the "sqrt extraction" is no longer a join. The squared
order and the sign of a sum are enough, and both are exact order algebra over the reals.

## 3. Proof

Write `S = Y1 q1 + Y2 q2` and `E = d^2 - (R - r)^2`. Since `d^2 = |Y + alpha q|^2`, expanding
as in [h5-mech-k3-f2-lower.md](h5-mech-k3-f2-lower.md) section 3 gives

    E = 2 alpha S + alpha^2 r^2 + 2 R r - r^2.

### 3.1 The lower squared side

Split on the sign of `alpha`, exactly as in the lower leaf.

- `alpha >= 0`: `S + R r >= 0` and
  `E = 2 alpha (S + R r) + (1 - alpha) (2 R r - r^2 (1 + alpha)) >= 0`.
  The program shows it with `using=[2 R r - r^2 (1 + alpha)]`.
- `alpha < 0`: `S - R r <= 0` and
  `E = 2 alpha (S - R r) + (1 + alpha) (2 R r - r^2 (1 - alpha)) >= 0`.
  The program shows it with `using=[2 R r - r^2 (1 - alpha)]`.

Both paths give `(R - r)^2 <= d^2`. Every case is one of them.

### 3.2 The upper squared side

Expand:

    (R + r)^2 - d^2 = 2 R r + r^2 (1 - alpha^2) - 2 alpha S.

Here `r^2 (1 - alpha^2) >= 0` because `|alpha| <= 1`. The cross term is handled by the
Cauchy sign that matches the sign of `alpha`, exactly as in the lower side:

- `alpha >= 0`: `S <= R r`, so `-2 alpha S >= -2 alpha R r` and
  `(R+r)^2 - d^2 >= 2 R r (1 - alpha) + r^2 (1 - alpha^2) >= 0`.
- `alpha < 0`: `S >= -R r`, so `-2 alpha S >= 2 alpha R r` and
  `(R+r)^2 - d^2 >= 2 R r (1 + alpha) + r^2 (1 - alpha^2) >= 0`.

The program shows `d^2 <= (R + r)^2` in one step; the prover covers both signs of `alpha`
inside that step, so no explicit `if` is written here.

### 3.3 The unsigned extraction (no square root)

**Lower.** Put `T = d + (R - r)`. The hypotheses give `d >= 0` and `R - r >= 0`, so `T >= 0`.
Also

    (d - (R - r)) T = d^2 - (R - r)^2 = E >= 0.

If `T > 0` then `d - (R - r) = E / T >= 0`. If `T = 0` then `d = 0` and `R - r = 0`, because
both are non-negative, so `d - (R - r) = 0`. Hence `R - r <= d` in every case.

**Upper.** Put `T' = R + r + d` and `X' = R + r - d`. Here `R + r >= 0` and `d >= 0`, so
`T' >= 0`, and

    X' T' = (R + r)^2 - d^2 >= 0.

If `T' > 0` then `X' >= 0`; if `T' = 0` then `R + r = 0` and `d = 0`, so `X' = 0`. Hence
`d <= R + r`.

These are sign arguments on products, not square roots. The program does not spell the
divisions: it asks the prover for `R - r <= d` and `d <= R + r` directly, with the squared
facts supplied, and the prover closes them in the ordered reals. We did not inspect its
internal certificate; we checked the truth of the statement by hand as above, and checked that
the prover refuses when an essential hypothesis is removed (section 5).

## 4. Joins made by reading

| Item | Status |
| --- | --- |
| (F2) in `r2-g4-ledger-K3-margin-from-diameter-bound.md` s.1 | read in full |
| `h5-mech-k3-f2-lower.md` and `.totum.py` | read in full; the lower squared identity is mirrored |
| `h5-k3-turn-margin.totum.py` `f2_distance_upper_squared` | read in full; the upper squared side is mirrored |
| `totum` `docs/specs/language.md` and `cases.md` | read in full |
| Cauchy-Schwarz `|Y.q| <= R r` | **input**, not re-derived; checked as K3-04 in the K7 file |
| `d = |Y + alpha q|` as the Euclidean norm | **join**, below |
| `h5-mech-k3-turn-margin.totum.py` named by the task | **does not exist**; used `h5-k3-turn-margin.totum.py` |

The joins that no program checks:

1. **The word "norm".** In the plane, `d = |Y + alpha q|` means `d >= 0` and
   `d^2 = (Y1 + alpha q1)^2 + (Y2 + alpha q2)^2`. The program proves the order for any real
   `d` with those two properties. Identifying that `d` with the Euclidean length is the
   definition of the norm, not a polynomial step. This join is definitional and replaces the
   old sqrt-monotonicity join; it is not a gap in the inequalities.
2. **Cauchy-Schwarz.** `|Y.q| <= R r` is given in both signs. That it holds for the actual
   vectors is K3-04, checked in the K7 derivative file, and is an input here.

Nothing else is joined. The two case identities and the upper squared inequality are exact
polynomial identities and are checked, not asserted.

## 5. Which hypotheses each side uses

The search is not vacuous: `example=[Y1 == 1, Y2 == 0, q1 == 1, q2 == 0, a == 1,
R == 1, r == 1, d == 2]` satisfies every hypothesis. Dropping a hypothesis from split copies
of the same proof gives:

| Dropped | Lower `R - r <= d` | Upper `d <= R + r` |
| --- | --- | --- |
| `d >= 0` | refused | still proved |
| `r <= R` | refused | still proved |
| `alpha <= 1` | refused | refused |
| `alpha >= -1` | refused | refused |
| `r >= 0` | refused | refused |
| `R^2 = Y1^2 + Y2^2` | refused | refused |
| `r^2 = q1^2 + q2^2` | refused | refused |
| `Y.q <= R r` | refused | refused |
| `-(Y.q) <= R r` | refused | refused |
| `R >= 0` | still proved | still proved |

The last row is expected: `r >= 0` and `R >= r` imply `R >= 0`. The two exceptions are
honest, not hidden:

- The upper side does not need `d >= 0`. It is the statement `d <= R + r`, and
  `d^2 <= (R + r)^2` with `R + r >= 0` already gives `|d| <= R + r`, hence `d <= R + r`
  for either sign of `d`. The hypothesis `d >= 0` is kept because it belongs to the stated
  context and the lower side needs it.
- The upper side does not need `r <= R`. It uses only `R + r >= 0`, which comes from
  `R >= 0` and `r >= 0`.

Every other hypothesis is used by at least one side. This shows the proof draws on each; it
is not a claim that the inequalities are false without the dropped hypothesis in every
possible setting, only that these proofs no longer close.

## 6. Checks run

```sh
uv run totum three_bodies/leaves/h5-mech-k3-f2-unsquared.totum.py
uv run totum --sorries three_bodies/leaves/h5-mech-k3-f2-unsquared.totum.py
uv run ruff check three_bodies/leaves/h5-mech-k3-f2-unsquared.totum.py
uv run ruff format --check three_bodies/leaves/h5-mech-k3-f2-unsquared.totum.py
```

All four pass. `totum` reports `1 theorems; resting 1 on assumptions` (the `given`
hypotheses of section 1, nothing else) and prints the program's line. `--sorries` lists none.
`--evidence` shows the two paths `a >= 0` and `-a > 0`, each shown.

## What is not shown

- Cauchy-Schwarz itself; `|Y.q| <= R r` is the K3-04 input.
- The definitional identification of `d` with `|Y + alpha q|` from `d >= 0` and the squared
  coordinate sum (join 1).
- Nothing else. In particular the sqrt extraction is now shown, not joined.
