# K1 round 3. The branch on a tube of relative width, with d-free constants

Lemma `r3-k1-data-relative-branch`, kind computation. Serves
[r2-g1-h21-data-exact-weights](r2-g1-h21-data-exact-weights.md), Step A.
Program: [r3-k1-data-relative-branch.totum.py](r3-k1-data-relative-branch.totum.py).

**Status: proved-conditional.** The claim is true as stated. The scalar chain of
constants is checked in exact arithmetic by the program. The vector inequalities
(triangle, Cauchy-Schwarz) and the holomorphy of the principal root are textbook
and are named as three `sorry` in one theorem. Nothing else is open.

## Joins by reading, and sources

* J1. **Setting.** `w_c`, `f_c`, `F` are as in section 3 of the round 2 file
  (**read in full**): `w_c = (2 c t Y'.q + c^2 t^2 q.q)/(Y'.Y')`, `f_c = (1+w_c)^(-1/2)`,
  `F = alpha f_beta + beta f_(-alpha) - 1`. Taken, not rederived.
* J2. **Textbook facts, used by name, no source read.** (i) Cauchy-Schwarz for the
  bilinear product: `|a.b| <= |a||b|` with Hermitian norms on `C^3` (because
  `|sum a_i b_i| <= sum |a_i||b_i| <= |a||b|`). (ii) Triangle inequality.
  (iii) The principal square root is holomorphic off `(-inf, 0]`.
* No paper is used. A float run was not needed.

## 1. Statement, and one remark on it

Fix `alpha, beta` in `[0,1]`, `alpha + beta = 1`, `r0 > 0`, `Rq0 > 0`. Put
`sigma = 1/24` and `t* = r0 / (20 Rq0)`. `U` is the set of `(q, Y', t)` with
`q = q_r + zeta` (`q_r` real, `|q_r| <= Rq0`, `|zeta| <= sigma Rq0`),
`Y' = y + eta` (`y` real, `|y| >= r0`, `|eta| <= sigma |y|`), `|t| <= t*`.

**Claim.** On `U`:

1. `|Y'.Y' / |y|^2 - 1| <= 49/576 < 1/7`, so `Re(Y'.Y') > 0`.
2. For `c` in `{beta, -alpha}`, `|w_c| <= 1025/8432 < 0.1216 < 1/7`.
3. `(Y'.Y')^(-1/2)` and `(1+w_c)^(-1/2)` (principal) are holomorphic on a
   neighbourhood of `U`, `|(Y'.Y')^(-1/2)| <= 1.05 / |y|`, `|f_c| <= (6/7)^(-1/2) < 1.09`,
   `|F| <= alpha |f_beta| + beta |f_(-alpha)| + 1 < 2.1`.

The constants `sigma`, `t*` depend on `r0` and `Rq0` only. There is no upper bound of
`|y|` anywhere, so no `R0` and no `d`.

Remark. The set `U` is not a product: `y` is a real point that only exists to
define the tube. A point of `U` has `|Y'| >= (1 - sigma)|y| > 0`, so nothing
degenerates. The domain on which the functions are holomorphic is open: it is the
set where `Y'.Y'` and `1 + w_c` lie off `(-inf, 0]`, and the bounds below keep both
inside discs about `1` (after scaling), which are in that set. `U` lies in it.

## 2. Proof

Norms are Hermitian, `z.w = sum z_i w_i`. All steps use `|a.b| <= |a||b|`.

**(1) The square.** `Y'.Y' = y.y + 2 y.eta + eta.eta`, `y.y = |y|^2` (`y` real). So

    |Y'.Y' - |y|^2| <= 2 |y||eta| + |eta|^2 <= (2 sigma + sigma^2) |y|^2.

With `sigma = 1/24`: `2 sigma + sigma^2 = 1/12 + 1/576 = 49/576`. Since `49 * 7 = 343 < 576`,
this is `< 1/7`. Divide by `|y|^2`. Then `Re(Y'.Y') >= (527/576)|y|^2 > 0` and
`|Y'.Y'| >= (527/576)|y|^2`. As `Y'.Y'/|y|^2` lies in the disc `|z - 1| <= 49/576`,
its principal root is holomorphic and `|(Y'.Y')^(-1/2)| <= (576/527)^(1/2)/|y| < 1.05/|y|`
(`576/527 = 1.0930 < 1.1025`). At real `eta = 0` it is `1/|y|`.

**(2) The numerator of `w_c`.** From the triangle inequality, `|Y'| <= (1+sigma)|y|` and
`|q| <= |q_r| + |zeta| <= (1+sigma) Rq0`. Also `|c| <= 1` since `c` is `beta` or `-alpha`
with both in `[0,1]`. Then

    |2 c t Y'.q + c^2 t^2 q.q| <= (1+sigma)^2 [ 2 |t| |y| Rq0 + |t|^2 Rq0^2 ].

**(3) The ratio.** Divide by `|Y'.Y'| >= (527/576)|y|^2`, and use `(1+sigma)^2 = 625/576`:

    |w_c| <= (625/527) [ 2 (|t| Rq0/|y|) + (|t| Rq0/|y|)^2 ].

Now `|t| Rq0 / |y| <= t* Rq0 / r0 = 1/20 =: u`, and the bracket is increasing in the ratio, so

    |w_c| <= (625/527)(2u + u^2) = (625/527)(41/400) = 1025/8432 = 0.12156...  < 1/7.

(The program checks `1025/8432` exactly.) **This is where the relative tube pays:** the
only appearance of `|y|` is in the ratio `Rq0 |t| / |y|`, and `|y| >= r0` bounds it.
The old tube had an absolute `sigma0` and needed `|Y'| <= R0` in the numerator. Here the
numerator `|Y'|` scales with `|y|` and cancels against the `|y|^2` of the denominator
down to `|y|^(-1)`, which only improves for large `|y|`.

**(4) The roots.** `1 + w_c` lies in the disc `|z - 1| <= 1/7`, in the right half plane, so
`(1+w_c)^(-1/2)` is holomorphic in `(q, Y', t)` (a composition of holomorphic maps) and
`|f_c| <= (1 - 1/7)^(-1/2) = (7/6)^(1/2) = 1.0801 < 1.09` (`7/6 = 1.1667 < 1.1881 = 1.09^2`).
`|F| <= alpha 1.09 + beta 1.09 + 1 = 2.09 < 2.1`. Done.

## 3. Choice of `t*` and sharpness

With `u = t* Rq0 / r0`, the condition is `(625/527)(2u + u^2) <= 1/7`, i.e.
`u <= sqrt(1 + 527/4375) - 1 = 0.0586...`. The choice `u = 1/20` has room, and
`u = 1/15` fails (the program checks both). The condition is only an upper bound, so
a smaller `t*` also works. No claim is made that `sigma = 1/24` is sharp.

## 4. What it gives the weights lemma

Replace Step A of the round 2 file and the definition of `U` in its section 1 by this
claim, with `Rq0 = (3/2)(1 + c0)` and `r0` as there. Then `sigma0`, `R0` disappear from
Step A; `t* = r0 / (20 Rq0)` replaces `t* = min(1, r0^2/(16 Rq (R0 + sigma0 + Rq)))`.

Consequences for later steps, stated and not proved here:

* Step B (Schwarz): `|F| < 2.1` on `|t| <= t*` holds for each fixed `(q, Y')` in the tube,
  so `|G| <= 2.1/t*^2`, with `t*` free of `R0`. The factor `(Y'.Y')^(-1/2)` in `psi` is
  bounded by `1.05/|y| <= 1.05/r0`. So `M = 2.3 lambda / (r0 t*^2)` suffices: d-free.
  This uses only the relative claim and the round 2 argument (hand join, not rechecked).
* Step C (Cauchy estimates): the Cauchy radius in `Y'` must now be relative:
  discs of radius `(sigma/2)|y|` (not a fixed `sigma`). The bound on `d psi / d Y'_i` is
  `M / ((sigma/2) |y|)`, which is `<= 2M/(sigma r0)` and again d-free. In `q` the radius
  is `sigma Rq0 / 2`, giving `2M/(sigma Rq0)`. The inner tube is the set with half
  the widths, and for a point of it the discs lie in `U`. **This changes the
  definition of the tube `T_sigma` in Step C; it is part of the hand work of the
  weights lemma, not shown here.**
* Real points: `eta = 0`, `zeta = 0`, `t > 0` real give `Y'.Y' = |y|^2 > 0`, `1 + w_c = |Y + c q|^2 p^4 / |y|^2 > 0`,
  principal roots are the positive roots. (Same as round 2.)

## 5. Verdict

**Proved-conditional.** Every inequality is shown; the program checks the arithmetic
exactly; three textbook facts are marked `sorry` and listed under J2. The statement
needed no correction. One thing was sharpened: `|(Y'.Y')^(-1/2)| <= 1.05/|y|` is stated
with the factor `1/|y|` in place of the round 2 bound `1.07/r0`. Step C must use a
relative Cauchy radius (section 4) for the d-free bound to carry through.
