# r3-k4-cnew-rows

Round 3 leaf, serves k4-cnew. Kind: reduction. Third attempt.
Program: [r3-k4-cnew-rows.chem.py](r3-k4-cnew-rows.chem.py). `uv run chemlean` on it says
"not finished (22 theorems; resting 3 on sorry, 7 on assumptions)". `--sorries` lists three items:
S-rows (S1, S2, S3, S7a together), J-rows (rows 1 and 2 quoted, the rest of row 3) and R1.

## Verdict

**reduced, with two corrections to the statement as posed.** The algebra is proved by the
program. The size estimates are not: they are S1, S2, S3, S7a of the ledger (cited, each
conditional), rows 1 and 2 as quoted from note 183, one bound for row 3, and R1.

What is new in this attempt (section 7, all checked by the program):

1. **Row 4 is not uniform in `v`.** The frame terms of `F, G` in note 183 carry a factor
   `kappa = c/(sigma p) = 1 + p v/sigma`. With `kappa` kept, term (4) and the boundary term of its
   integration by parts pick up `p v Theta(X, Y1)` with
   `Theta = (2 gamma/sqrt K)(3X/8 - 1/4) Y1`, which is not zero. So the `O(p)` of row 4 holds for
   `|v| <= V` with a constant that grows with `V`. The second attempt said it was uniform over
   `|c| <= c_bar p`. That is **false**: there `v` can be of size `1/p`, and `p v Theta` is then of
   the same order as `T`. The task's "not on `v`" is right only in the form "for `v` in a fixed
   bounded set, with constants depending on that bound".
2. **Row 3 needs `|A|` bounded below.** `phi = arg(X + i Y1)` and `d phi = (X dY1 - Y1 dX)/|A|^2`.
   The remainder of row 3 is divided by `|A|^2`. The domain must have `d <= |A| <= 1 - d`, not
   only `|A| <= 1 - d`. Note 183 assumes `0 < |A| < 1` on a compact band, so this is a precision,
   not a change.
3. **Row 3's leading term is now derived, not quoted.** The means of `F, G` with `kappa` are
   `(3/8)(1 - kappa)(Y1, -X)`. This gives `D0 phi = p^2 v` exactly at leading order. What is left
   of row 3 is a single bound (J-row3 below), smaller than the quoted row.

Correction kept from the second attempt: `C_old - C_new = O(p^6)` enters row 3 at `O(p^6)`, not
`O(p^4)`; `O(p^4)` is its size in `v`. Both are inside `O(p^3)`.

## Sources and joins

- [Note 183](../notes/183-b-polar-torque.md), sections 1 to 4. **Read in full this attempt.** Rows
  (2), the frame rate `Omega`, `F, G, O0`, term (4) and its integration by parts, the three means,
  (5). Rows 1 and 2 are quoted from it.
- [r2-g5-source-ledger.md](r2-g5-source-ledger.md). **Read in full.** S1, S2, S3, S7a, S4, S5, R1 and
  P2 (the true `p^5` term) come from it. Statuses repeated, not upgraded.
- [r2-g5-xy-drift-remainder.md](r2-g5-xy-drift-remainder.md), sections 0, 1, 5, 7, 8. **Read.** Its
  theorem `d(X, Y1)/dtheta = nu p^4 (F, G) + E` and the visible term `-2 a0 v p^5 W x^2 (Y1, -X)`.
  Its hypothesis B2 is "`v` bounded".
- [r2-g6c-h62-return-rows-uniform-to-zero.md](r2-g6c-h62-return-rows-uniform-to-zero.md), J-Lambda
  and section 1. **Read** (second attempt, those parts only).
- [h24-lambda-assembly-and-saddle.md](h24-lambda-assembly-and-saddle.md). **Not read.** Nothing rests
  on it. `Lambda >= 25/128` is shown here from note 183 (5).
- [r3-k4-cnew-cov-rows34.md](r3-k4-cnew-cov-rows34.md). **Read for its join list** (second attempt).
  Used only for the sign of `w`, section 5.
- No outside paper is used.

Joins that no program checks:

- **J-S.** `D0 C_new = p^4 [T + O(p)]` for `|v| <= V`: the sorries S1, S2, S3, S7a of the ledger.
  Each is cited: it holds if the named hand estimates in its own leaf hold.
- **J-row12.** Rows 1 and 2 of note 183 (2) with their `O(p)`, from note 101 (6). Quoted.
- **J-row3.** The rest `E'` of `d(X, Y1)/dtheta`, that is `E` of xy-drift-remainder minus its `v`
  term, has circuit mean `O(p^6)`. That leaf shows `O(p^6)` for its parts (a), (c), (d), (e) and
  only `O(p^5)` for `tau_rest` and `c g.dm`. Note 183's finer count (`dm = O(p^5)`, so
  `c g.dm = O(p^6)`) and the parity table (octupole `p^7`) would close it. Not shown here.
- **J-kappa.** That `kappa` enters `F, G` and term (4) only through `Omega`, i.e. through `O0`. Read
  from note 183 section 2 (`Omega = -2 a0 p^3 c W x^2 + O(p^6)`) and xy-drift-remainder section 5.
  The other places `c` enters (`l^2 = 1 - c^2`, the ledger's `-11 c u1 w Y1/4`) are relative `O(p)`
  or smaller when `|c| <= c_bar p`, by the ledger S4 (read).
- **J-IBP.** That the within-circuit change of `W` enters (3) with weight one at this order, so the
  boundary term is `-2 nu (-mean F/3)`. Read from note 183 section 3.
- **J-shift (R1).** `C_old - C_new = O(p^6)` between sections. Used only to say row 3 is the same in
  `C_old`.
- **J-const.** The dependence of the constants, section 3.

## 1. The statement

**Coordinates.** Those of note 183 (1). `C_new` is `C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)` of note
183 section 2 in those coordinates; in the ledger, `C_new = C_old o Phi - delta` (section 6).

    v_new = (C_new - sigma p)/p^2,   sigma = nu sqrt(K)/(2 gamma),   kappa = c/(sigma p).

Other letters as in note 183 sections 1, 2: `p, K = 1 + gamma, nu, gamma, a0 = 3 gamma/(4 sqrt K)`,
`w = 5 delta_m/4` with `delta_m = alpha - beta`, `b = p^2 (u1 i + u2 g)`, `A = X f + Y1 g`,
`phi = arg(X + i Y1)`, `W = 1 + X x + Y1 y`. Section `theta = 0` mod `2 pi`. `D0` is the increment
between consecutive sections divided by `Delta = 2 pi a0 p^3`.

**Domain `B(d, V)`.** For `0 < d < 1/2` and `V > 0`:

- `0 < b0 <= -B/p^2 <= b1 < K/2` (band of note 183 section 1);
- `|u| <= K`, i.e. `|b| <= K p^2`;
- `d <= |A| <= 1 - d` (so `W >= d` on the circle, and `phi` is defined with `|A|^2 >= d^2`);
- `|v_new| <= V`;
- `0 < p <= p0(d, V)`.

`eps` and `d` are not defined in the task. I read "W bounded away from 0" as `W >= eps = d`. If the
class B leaves mean something else, only constants change.

**Statement (K4-rows).** Assume S1, S2, S3, S7a, J-row12, J-row3. On `B(d, V)`, along the true flow
in the coordinates (1), with `O(p^j)` a quantity bounded by `C(d, V) p^j`:

    D0 u1    = 2 u2 + w Y1/4 + O(p),
    D0 u2    = 3 u1 + O(p),
    D0 phi   = p^2 v_new + O(p^3),
    D0 C_new = p^4 [ T(u1, u2, X, Y1) + O(p) ],

with, at `c = sigma p` (ledger S5, `T` affine in `u2`, no `u1` at this order):

    T(u, X, Y1) = 5 nu X Y1/16 + 15 (1 - 3 nu) X Y1/32 - w X u2/4,
    T(0, -w Y1/8, X, Y1) = Lambda X Y1,   Lambda = (15 - 35 nu + w^2)/32 >= 25/128.

Hence `D0 v_new = p^2 [T + O(p)]`. The `O(p)` of row 4 contains the explicit term
`p v_new Theta(X, Y1)` (section 7), so `C(d, V)` is at least linear in `V`.

## 2. What the program shows (first and second attempts)

1. The means of `F, G` vanish at `kappa = 1`.
2. `-2 nu mean(x y W O0 + x^3 F/3 - y^3 G/3) = 5 nu X Y1/16`: the displayed (4).
3. The three means of note 183 section 4 on the graph: `0`, `w^2 X Y1/32`, `15(1 - 3 nu) X Y1/32`.
4. `T(0, z) = 5 nu X Y1/16 + 15(1 - 3 nu) X Y1/32 - w z X/4` equals `Lambda X Y1` at `z = -w Y1/8`.
5. Rows 1 and 2 vanish at `u1 = 0, u2 = -w Y1/8`. The fast matrix has eigenvalues `+-sqrt 6`.
6. `w^2 = 25(1 - 4 nu)/16`, `Lambda = (265 - 660 nu)/512 >= 25/128` for `nu <= 1/4`, equality at
   `nu = 1/4` (`w = 0`).
7. `D0 v = D0 C/p^2`, since `sigma p` is constant along the flow.
8. A shift `k p^6` is at most `k p^3` for `p <= 1` (row 3 in `C_old`).

## 3. The O-constants

- They depend on `(d, V, b0, b1, K, c_bar, nu, gamma)`, on the order `n` of the normal form and on
  the number of derivatives asked for in note 183 section 1. They are uniform over `B(d, V)`.
- **On `d`.** Through `W >= d` (weights `W^(n-1)` of the multipoles, primitives in (4); ledger P4)
  and through `|A| >= d` (the `1/|A|^2` of row 3).
- **On `V`.** Unavoidably, by section 7. For `|v| <= V` the term `p v Theta` is at most
  `p V max|Theta|`, inside `O(p)`. Without a bound on `v` it is not.
- **On `u`.** `T` is affine in `u2` with slope `-w X/4`; a deviation of `u` by `O(p)` moves `T` by
  `O(p)` (ledger S5). The odd `u1` term `-11 c u1 w Y1/4` is relative `O(p)` (ledger S4).
- Row 4's `O(p)` is sharp in the power of `p` (ledger P2, and section 7 gives its `v` part).

## 4. Why row 3 is unchanged in `C_new`

`p^2 v_old - p^2 v_new = C_old - C_new = delta`, which is `O(p^6)` between sections (R1). So
changing `C` changes the right side of row 3 by `O(p^6)`, inside `O(p^3)`. The task's "`O(p^4)`" is
`delta/p^2`, the change in `v`. Row 4 is **not** the same in `C_old`: there it fails by `p^4 J`
with `J != 0` at some band points (ledger (6.2)). Every citer of row 4 must say "in `C_new`".

## 5. Sign of `w`, and what a citer must say

- `w = 5 delta_m/4` flips under `alpha <-> beta`. Row 1 and the graph flip with it; `Lambda` and
  `T` on the graph do not. Note 183 writes `w = 5 (alpha - beta)/4`; h24, per cov-rows34, writes
  `w = 5 kappa_h/4` with `kappa_h = -(alpha - beta)` (not the `kappa` of this leaf). A citer must
  say which.
- A citer of row 4 must say "in `C_new`" and "for `|v| <= V`, constants depending on `V`".
- A citer of row 3 must keep `|A| >= d`.
- `D0` is a per-circuit increment of the true flow, not a derivative of the averaged equation.

## 6. Why `kappa` appears

Note 183 section 2: `Omega = -2 a0 p^3 c W x^2 + O(p^6)`. The program shows `2 a0 sigma = 3 nu/4`,
hence `Omega = kappa nu p^4 O0` with `O0 = -3 W x^2/4` and `kappa = c/(sigma p)`. Note 183 then
writes `nu p^4 O0 + O(p^5)`, which is `kappa = 1` with the `p^5 v` term put in the remainder. The
frame terms of `F, G` are `+O0 Y1`, `-O0 X` and come from `Omega` (note 183 section 3,
xy-drift-remainder section 5). So with `c` general they are `kappa O0 Y1`, `-kappa O0 X`. The
other terms of `F, G` come from the outer acceleration and do not involve `c` at this order
(xy-drift: the tilt correction is `O(c^2)`). This is J-kappa.

Since `c = sigma p + p^2 v + O(p^3)`, `kappa - 1 = p v/sigma + O(p^2)`.

## 7. What `kappa` does (all checked by the program)

**The means.** With the frame terms scaled by `kappa`,

    mean F = (3/8)(1 - kappa) Y1,     mean G = -(3/8)(1 - kappa) X.

**Row 3 from the means.** `d phi/dtheta = (X dY1 - Y1 dX)/|A|^2`, so the mean rate is
`nu p^4 (3/8)(kappa - 1)` per unit `theta`, whatever `A` is (with `|A| > 0`). Over a circuit,
divided by `Delta`, and with `kappa - 1 = p v/sigma`, `2 a0 sigma = 3 nu/4`:

    D0 phi = nu p (3/8)(kappa - 1)/a0 = p^2 v.

So the leading term of row 3 follows from section 3 of note 183. Its physical reading is the one of
note 183: the frame turns at `-c`, the pericentre at `-sigma p`; the difference is `p^2 v`. The
remainder `O(p^3)` is J-row3 plus the `O(p^3)` in `c = sigma p + p^2 v + O(p^3)` (an `O(p^2)` in
`kappa - 1`, which gives `O(p^3)` in `D0 phi`; that expansion of `c` is quoted from note 183 section 2).

**Term (4) with `kappa`.**

    -2 nu mean(x y W kappa O0 + x^3 F/3 - y^3 G/3) = nu X Y1 (3 kappa/8 - 1/16).

At `kappa = 1` this is `5 nu X Y1/16`.

**The boundary term.** Note 183 integrates by parts with primitives `-x^3/3` and `y^3/3` over one
circuit from the section `theta = 0`. The change of `X` within the circuit is `nu p^4 int_0^theta F`.
When `mean F != 0` this primitive is not periodic, and the `x` part leaves
`[(-x^3/3) int_0^theta F]_0^(2 pi)/(2 pi) = -mean F/3` (the `y` part has `y^3 = 0` at both ends).
In (4) this adds

    -2 nu (-mean F/3) = (nu/4)(1 - kappa) Y1.

It is zero at `kappa = 1`, which is why note 183 does not show it.

**Sum.** The `kappa`-dependent part of row 4, beyond its value at `kappa = 1`, is

    nu (kappa - 1)(3X/8 - 1/4) Y1 = p v (2 gamma/sqrt K)(3X/8 - 1/4) Y1 =: p v Theta(X, Y1),

using `nu/sigma = 2 gamma/sqrt K`. At `X = 0, Y1 = 1/2` the bracket is `-1/8`, so `Theta` is not
identically zero on the band.

**Consequence.** `D0 C_new = p^4 [T + p v Theta + R]`. For `|v| <= V` this is `p^4 [T + O(p)]` with a
constant at least `V max|Theta|`. On `|c| <= c_bar p` alone, `|v|` can be as large as
`(c_bar - sigma)/p`; then `p v Theta` is of order one, the same order as `T`, and the statement
with `T` independent of `v` fails (conditional on J-kappa and J-IBP). The second attempt's claim of
uniformity in that range is withdrawn.

This is the `p^5` term of ledger P2 and xy-drift-remainder finding 2, now with its coefficient in
`D0 C`. Whether further `p^5 v` terms arise elsewhere is not shown; it does not matter for the
conclusion, since the term shown already makes the constant depend on `V`, and further `v`-linear
terms could not make it uniform unless they cancel `Theta` exactly. Exact cancellation is not
excluded by anything here, so strictly: **the uniformity is not established, and the one
computed source contradicts it**.

For the barrier of note 184 this matters only if `v` is allowed to grow like `1/p`. On the band of
note 183 `v` is bounded, and then the rows hold as stated.

## 8. Reduction: what is left, in strictly smaller statements

1. **S1.** Multipole tail derivative by Bernstein on the circle (tail-bound leaf J1, J2).
2. **S2.** Q1 to Q7, J-rate, J-shift of second-order-averaging.
3. **S3.** A1 to A5 (scale-factors-frozen), xy-S1 to xy-S3 (xy-drift-remainder).
4. **S7a.** The section and frame in the coordinates of (1), second-order-averaging section 5.
5. **J-row12.** Rows 1 and 2 with `O(p)`, from note 101 (6). Quoted.
6. **J-row3.** `tau_rest` and `c g.dm` of xy-drift-remainder are `O(p^6)` in circuit mean (they are
   shown there only `O(p^5)`). This replaces the quoted row 3: its leading term is shown here.
7. **R1** (weak form), only for row 3 in `C_old`.

K4-rows holds on `B(d, V)` if these hold. The leaves h24, h62, h5, h63 that cite it are conditional
on exactly these items, and must carry the domain `B(d, V)`.

## Checks

`uv run chemlean three_bodies/leaves/r3-k4-cnew-rows.chem.py`: 22 theorems, 3 resting on `sorry`.
`--sorries` lists S-rows, J-rows (rows 1 and 2, J-row3) and R1. Ruff, the full tests and `--sorries`
on `general_theorem.chem.py` were **not run**, as instructed; this leaf edits no file that program
imports.
