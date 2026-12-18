# s1: tidal force and potential bounds, for all masses

Node S1, kind computation. Status: **proved by hand, in full, with explicit constants.**
The program `s1-tidal-force-and-potential-bounds-general.totum.py` checks the scalar algebra
(polynomial inequalities, mass-fraction facts, constants at theta = 1/2) and, with the vectors
of totum `ba63d6b4`, the two derivative-norm identities as vector computations. Since
2026-12-16 it also checks the segment bound of section 3 and `grad_q Phi = T` of section 5. The
rest of the analysis is two named sorries there, under `taylor_remainder_and_segment_steps`
(section 8), and is shown here, by hand.

## Joins made by reading, and sources

- J1. The analytic argument (sections 2 to 6) is a hand proof. Its two sorries stand for the
  Taylor remainders (A), (B) and for items 1 to 6; the segment bound and `grad_q Phi = T` are
  checked (section 8).
- J2. The `.totum.py` checks `45c^4-18c^2+9 <= 36` and `C3^2+2cC3C2+C2^2 <= 16` on `|c| <= 1`.
  It also writes the vector formulas `d2 = -6c h + (15c^2-3) z` and `d3 = C3 z + C2 h` and checks
  `norm_squared(d2) = 45c^4-18c^2+9` and `norm_squared(d3) = C3^2+2cC3C2+C2^2`. That is a check of
  the algebra of sections 2 and 3 in totum, not a sympy check outside it.
- J2b. The vector identities are checked at the representative unit pair `z = e1`,
  `h = (c, sqrt(1-c^2), 0)`, which has `z.h = c`. Two reads remain: that the written `d2`, `d3` are
  `D^2F[h,h]` and `D^3F[h,h,h]/6` (the differentiation and the Gegenbauer expansion, J3 below), and
  that every unit pair with `z.h = c` is a rotation of the representative, the norm and dot being
  rotation invariant. Neither read is machine-checked; the vector identity itself is.
- J3. The Gegenbauer coefficients `C2 = (15c^2-3)/2`, `C3 = (15c-35c^3)/2` of
  `(1+2ct+t^2)^(-3/2)` (here the argument is `-c`, so signs differ from `C_n^(3/2)(x)`). Standard
  generating function. A sympy series expansion agreed. Not a totum check.
- J4. Taylor's theorem with integral remainder for a smooth map of a real variable.
- J4b. `r <= a(1+e) < 2 a_hi` is the instantaneous Kepler inequality for the osculating elliptic
  elements of the inner pair (note 87). It is a read join, used only to pick `S0 = 2 a_hi/theta`.
  The theorem itself needs only `r <= theta R`.
- J5. Float evidence: 200000 random draws (masses `e^U(-6,6)`, theta in {.5,.2,.05,.01}) of every
  stated bound below gave ratio (actual/claimed) at most 0.9995. A float run is evidence, not
  proof.
- Sources: notes/87-b-grazing.md section 2 (read), notes/41-b-matched-limits.md section 1 (read),
  notes/89 section 2 (NOT read again by me; nothing here rests on it). Note 87 uses
  `|T| <= 12/R^3` etc. for `a <= 2`; the constants here are new and do not use them.
  No paper was used.

## 1. Setting and statement

Units: G = 1 (absorb it into the masses). Masses `m1, m2, m3 > 0`. Pair (1,2) is the inner pair,
body 3 the far body. Any of the three bodies may be the far body: the statement below is for an
arbitrary labelling, so it covers all three pairings. Put

    M = m1 + m2,   m_tot = M + m3,   l1 = m2/M,   l2 = m1/M,   l1 + l2 = 1,
    delta = l2 - l1 = (m1 - m2)/M   (|delta| < 1).

Positions: q = x2 - x1, r = |q|; c = (m1 x1 + m2 x2)/M; Y = x3 - c, R = |Y|, N = Y/R. Then
`x1 - c = -l1 q`, `x2 - c = l2 q`, so `x3 - x1 = Y + l1 q`, `x3 - x2 = Y - l2 q`.
Let `F(z) = z/|z|^3` (the field, with `F = -grad(1/|z|)`).

The equations of motion are

    q'' = -M q/r^3 + T,         T = m3 [ F(Y - l2 q) - F(Y + l1 q) ],
    Y'' = -m_tot [ l2 F(Y + l1 q) + l1 F(Y - l2 q) ].

For `Y''`: `x3'' = -m1 F(Y+l1 q) - m2 F(Y-l2 q)` and
`c'' = (m3/M)[m1 F(Y+l1 q) + m2 F(Y-l2 q)]` (the internal force cancels), and `m1 = M l2`,
`m2 = M l1`. In note 41's normalisation (G m_tot = 1) one has `mu = m3` and `kappa = M = 1 - mu`;
here the constants are in `m3`, `m_tot` and need no relation between them.

Let `T0 = m3 (3 N N^T - Id) q / R^3`, and `Psi*(q,Y) = int_0^1 T(tq,Y).q dt`.

**Theorem.** Let `0 < theta < 1`, and let `q, Y` satisfy `r <= theta R` (true for the whole
admitted set: `r <= a(1+e) < 2 a_hi`, so take `S0 = 2 a_hi / theta`; with theta = 1/2,
`S0 = 4 a_hi`). The constants below hold for all positive masses, any `e in [0,1)`, any `a`,
and `R >= S0`. Write `s = 1 - theta`. Then

1. `|T| <= C1 r/R^3`, `C1 = 2 m3 / s^3`.
2. `|T - T0| <= C2 r^2/R^4`, `C2 = 3 m3 (l1^2 + l2^2)/s^4 <= 3 m3/s^4`.
2'. (octupole form) `|T - T0 - (m3 delta/2) D^2F(Y)[q,q]| <= C2' r^3/R^5`,
    `C2' = 4 m3 (l1^3 + l2^3)/s^5 <= 4 m3/s^5`; and `|D^2F(Y)[q,q]| <= 6 r^2/R^4`, so
    `|T - T0| <= 3 m3 |delta| r^2/R^4 + C2' r^3/R^5`. The first term has the asymmetry factor
    `|delta| = |m1-m2|/(m1+m2)`.
3. `|Y'' + m_tot N/R^2| <= C3 r^2/R^4`, `C3 = 3 m_tot l1 l2 / s^4 <= (3/4) m_tot / s^4`.
4. `|Psi*| <= C4 r^2/R^3`, `C4 = m3 / s^3`.
5. `|grad_Y Psi*| <= C5 r^2/R^4`, `C5 = 3 m3 / s^4`.
6. (bonus) `Psi*` is the exact potential: `grad_q Psi* = T`, and
   `|Psi* - Psi0| <= (C2/3) r^3/R^4`, `Psi0 = m3 (3 (q.N)^2 - r^2)/(2 R^3)`.

At theta = 1/2: `C1 = 16 m3`, `C2 = 48 m3`, `C2' = 128 m3`, `C3 <= 12 m_tot`, `C4 = 8 m3`,
`C5 = 48 m3`. (Checked in the `.totum.py`.) All constants are symmetric under relabelling of
bodies 1 and 2 (which sends `q -> -q`, `delta -> -delta`). C1 is sharp as theta -> 0: if
`q || N`, `T0 = 2 m3 q/R^3`.

Nothing here uses `kappa >= 1/4`, `e in [.1,.9]`, `S >= 1e12`, `|h| <= 5`. Only `r <= theta R`
enters. The admitted set matters only through `r < 2 a_hi`.

## 2. Norms of F and its derivatives

Fix z, h with |z| = rho, |h| = 1; c = z.h/rho.

**First derivative.** `DF(z) = (Id - 3 n n^T)/rho^3`, n = z/rho. Eigenvalues `1, 1, -2` over
rho^3. So `||DF(z)|| = 2/rho^3`.

**Second derivative.** Differentiating `DF` gives, with `|h| = 1`,
`D^2F(z)[h,h] = -6 (z.h) h/rho^5 - 3 z/rho^5 + 15 (z.h)^2 z/rho^7`. Put `rho = 1`, write
`h = c z + w`, `w` orthogonal to z, `|w|^2 = 1 - c^2`. Then
`D^2F[h,h] = (9c^2 - 3) z - 6 c w`, so

    |D^2F[h,h]|^2 = (9c^2-3)^2 + 36 c^2 (1-c^2) = 45 c^4 - 18 c^2 + 9.

Also `36 - (45c^4 - 18c^2 + 9) = 9 (1-c^2)(5c^2+3) >= 0` for `|c| <= 1`. (Both facts are
checked in the `.totum.py`. The first is now a vector check: with `z = e1` and
`h = (c, sqrt(1-c^2), 0)`, the program forms `d2 = -6c h + (15c^2-3) z` and shows
`norm_squared(d2) = 45c^4-18c^2+9`.) So `|D^2F(z)[h,h]| <= 6 |h|^2/rho^4`, equality for h || z.

**Third derivative.** Let `rho = 1`. `F(z+th) = (z+th) p^(-3/2)`, `p = |z+th|^2 = 1 + 2ct + t^2`
(|h| = 1). By the generating function of Gegenbauer polynomials,
`p^(-3/2) = 1 - 3c t + C2 t^2 + C3 t^3 + ...` with `C2 = (15c^2-3)/2`, `C3 = (15c-35c^3)/2`.
The t^3 coefficient of F is `C3 z + C2 h`, and `D^3F[h,h,h] = 6 (C3 z + C2 h)`. Its squared
norm over 36 is `C3^2 + 2c C3 C2 + C2^2`, and

    16 - (C3^2 + 2c C3 C2 + C2^2) = (5/4)(1-c^2)(35c^4 + 2c^2 + 11) >= 0.

The `.totum.py` now forms `d3 = C3 z + C2 h` at the same representative unit pair and shows
`norm_squared(d3) = C3^2 + 2c C3 C2 + C2^2` by `show`, so this norm identity is machine-checked
too. So `|D^3F(z)[h,h,h]| <= 24 |h|^3/rho^5`. Equality for h || z (`t^-2` has third derivative `-24 t^-5`).

By homogeneity (F has degree -2) the general-rho forms follow.

## 3. Geometry of the segment

For `|s| <= 1` and `r <= theta R`: `|Y + s q| >= R - |s| r >= (1-theta) R = sR`. The points we use
are `Y + s q` with `s in [-l2, l1]`, so `|s| < 1`. Hence all the norms above are evaluated at
`rho >= sR`.

Taylor with integral remainder for `g(t) = F(Y + t h)`, `|h| = r'` and `t in [0,1]`:

    F(Y+h) = F(Y) + DF(Y)h + int_0^1 (1-t) D^2F(Y+th)[h,h] dt,
    |F(Y+h) - F(Y) - DF(Y)h| <= (1/2)(6 |h|^2/(sR)^4) = 3 |h|^2/(sR)^4,                (A)
    |F(Y+h) - F(Y) - DF(Y)h - (1/2) D^2F(Y)[h,h]| <= (1/6)(24)|h|^3/(sR)^5 = 4|h|^3/(sR)^5.   (B)

(B) uses `int_0^1 (1-t)^2/2 dt = 1/6` and the third remainder form.

## 4. Proof of 1, 2, 2', 3

**1.** `T = -m3 int_{-l2}^{l1} DF(Y + s q) q ds`, interval of length 1. So
`|T| <= m3 * 2 r/(sR)^3`.

**2.** Apply (A) with `h = -l2 q` and `h = l1 q`:
`F(Y-l2 q) - F(Y+l1 q) = -DF(Y) q + E`, since `-l2 - l1 = -1`. Here
`|E| <= 3 (l1^2 + l2^2) r^2/(sR)^4`. And `-m3 DF(Y) q = m3 (3NN^T - Id) q/R^3 = T0`.

**2'.** Apply (B) with the same two h. The second-order terms are `(1/2)(l2^2 - l1^2) D^2F(Y)[q,q]`
and `l2^2 - l1^2 = (l2 - l1)(l1 + l2) = delta`. Remainder:
`4 (l1^3 + l2^3) r^3/(sR)^5`. The bound `|D^2F(Y)[q,q]| <= 6 r^2/R^4` is section 2.
(`3 m3 |delta| r^2/R^4` is `m3 |delta|/2` times 6.)

**3.** `Y'' + m_tot N/R^2 = -m_tot [ l2 (F(Y+l1 q) - F(Y)) + l1 (F(Y-l2 q) - F(Y)) ]`
since `l1 + l2 = 1`. The linear terms are `l2 l1 DF q - l1 l2 DF q = 0`. Use (A) twice:
`|.| <= m_tot [ l2 * 3 l1^2 + l1 * 3 l2^2 ] r^2/(sR)^4 = 3 m_tot l1 l2 r^2/(sR)^4`.
`l1 l2 <= 1/4`.

## 5. Proof of 4 and 6, the potential

Let `phi(z) = 1/|z|`, so `F = -grad phi`. Define

    Phi(q,Y) = m3 [ phi(Y - l2 q)/l2 + phi(Y + l1 q)/l1 ].

Then `grad_q phi(Y - l2 q) = -l2 grad phi (Y-l2 q) = l2 F(Y - l2 q)`, and
`grad_q phi(Y + l1 q) = l1 grad phi = -l1 F(Y + l1 q)`. So `grad_q Phi = T`. The derivative in q is
therefore symmetric (a Hessian). By the fundamental theorem on `t -> Phi(tq, Y)`:

    Psi*(q,Y) = int_0^1 T(tq,Y).q dt = Phi(q,Y) - Phi(0,Y),          (C)

where `Phi(0,Y) = m3 phi(Y)(1/l1 + 1/l2)`. The segment `t q` stays in the same cone `t r <= theta R`,
so every bound of section 4 holds at `tq`.

**4.** `|Psi*| <= int_0^1 |T(tq,Y)| r dt <= int_0^1 C1 t r^2/R^3 dt = (C1/2) r^2/R^3`. So `C4 = C1/2`.

**6.** `grad_q Psi* = T` by (C). For the comparison:
`|Psi* - Psi0| = |int_0^1 (T - T0)(tq).q dt| <= int_0^1 C2 t^2 r^3/R^4 dt = (C2/3) r^3/R^4`,
using `Psi0 = int_0^1 T0(tq).q dt` (T0 is linear in q, so `int t dt = 1/2` gives
`m3 (3 (q.N)^2 - r^2)/(2R^3)`). 

## 6. Proof of 5

From (C), differentiating in Y (the segment avoids the singularities, so this is smooth):

    grad_Y Psi* = m3 [ psi(-l2)/l2 + psi(l1)/l1 - (1/l1 + 1/l2) psi(0) ],   psi(s) = grad phi(Y + s q) = -F(Y + s q).

Rewrite as `m3 [ (psi(-l2) - psi(0))/l2 + (psi(l1) - psi(0))/l1 ]`. Add and subtract the linear
terms: `psi(-l2) - psi(0) = -l2 psi'(0) + rem1` and `psi(l1) - psi(0) = l1 psi'(0) + rem2`, so the
bracket is `-psi'(0) + rem1/l2 + psi'(0) + rem2/l1 = rem1/l2 + rem2/l1`. The linear parts cancel.
Taylor's remainder gives `|rem1| <= (l2^2/2) K`, `|rem2| <= (l1^2/2) K`, `K = sup_s |psi''(s)|`, so

    |bracket| <= (l2/2 + l1/2) K = K/2,

and `psi''(s) = -D^2F(Y + s q)[q,q]`, of norm at most `6 r^2/(sR)^4`. So
`|grad_Y Psi*| <= 3 m3 r^2/(sR)^4`. This uses only the diagonal bound `|D^2F[h,h]| <= 6|h|^2/rho^4`
(no Banach theorem on symmetric forms).

## 7. What the theorem does and does not give

- It is for every mass triple and all three far-body choices: apply with the labelling in which
  the far body is 3. The constants depend only on `m3`, `m_tot`, `l1 l2`, `delta` and `s`.
- Large `m3/M` is allowed (mu near 1, kappa near 0). Then `C1, C2, C4, C5` are large in absolute
  terms, but they are proportional to `m3`, as they must be. In units `G m_tot = 1` they
  are at most `2/s^3`, `3/s^4`, `1/s^3`, `3/s^4`.
- The pair's own Kepler force `-M q/r^3` and its size are not touched. The hypothesis `r <= theta R`
  is the only link to the launch set. For the admitted set one needs `r < 2 a_hi`, which is the
  instantaneous Kepler inequality `r <= a(1+e)`, a read join.
- Not shown: `Y''` to the octupole order. It is not asked.
- Not shown: how note 87's Lambda, w, h-bounds follow. Those use the constants of this lemma and
  belong to the perturbation lemmas that follow, not here.

## 8. Status

Proved (hand), explicit closed-form constants, no restriction on masses or kappa. Machine part:
the scalar algebra and, since totum `ba63d6b4`, the two vector derivative-norm identities at
the representative unit pair. Since 2026-12-16 also the segment bound of section 3 and
`grad_q Phi = T` of section 5 (below). `taylor_remainder_and_segment_steps` is now the conjunction
of four pieces, and two named sorries are left in the `.totum.py`.

**Split of `taylor_remainder_and_segment_steps` (2026-12-16).** The four pieces cover the old
sorry (the Taylor remainders, the segment bound, the potential, the gradient estimate):

| Piece | What | Status |
| --- | --- | --- |
| `the_segment_stays_beyond_one_minus_theta_of_R` | `s^2 <= 1`, `|q|^2 <= theta^2 |Y|^2`, `0 < theta < 1` give `|Y + s q| >= (1-theta)|Y|`, for every vector and every such s | checked (totum 0.4.0 and main), from the triangle inequality put in by `where` |
| `the_tide_is_the_q_gradient_of_the_potential` | for every direction `dq`, the rate of `Phi` as q moves at `dq` is `T.dq` (l1, l2 > 0, both points off the origin) | checked (totum 0.4.0 and main), by `change` |
| `taylor_remainders_A_and_B_along_the_segment` | (A) and (B) of section 3, with the norms 6 and 24 of section 2 at every point and for every z, h | named sorry |
| `the_bounds_one_to_six_from_the_remainders` | items 1 to 6 (section 4: item 1 by the integral of `DF` with norm 2, items 2, 2', 3 from (A), (B); section 5: `Psi* = Phi(q,Y) - Phi(0,Y)` and items 4, 6; section 6: item 5) | named sorry |

That the four together give the analytic part is joined by reading (J2 of the program).

**Remaining blocker, non-polynomial and analytic.** The sorry stands for Taylor's theorem with
integral remainder for the vector-valued map `F(z) = z/|z|^3` on the segment `Y + t h`, the segment
geometry `|Y + s q| >= (1-theta) R`, the potential `Phi`, and the gradient estimate for `Psi*`.
`F` is rational and vector-valued, not a polynomial in one unknown, so the `taylor_bound` /
`mean_value` words cannot express it, and totum has no vector-valued Taylor remainder rule or
vector integral. The vectors of `ba63d6b4` check the squared-norm algebra (J2) but not this
analytic step. See `s1-tidal-force-and-potential-bounds-general.ba63d6b4-retry.md`.

A vectors retry (2026-12-14, totum `ba63d6b4`) rewrote the two derivative-norm theorems to
form `d2` and `d3` with `vector` and check their `norm_squared` by `show`. Nothing was removed:
the theorem count, every hypothesis and every conclusion are unchanged, and the sorry remains.

A taylor-mvt feature retry (2026-12-14, totum `6f04e153`) changed nothing. The new feature is
for a polynomial in one unknown; the named sorry is the vector-valued Taylor remainder, so the
feature cannot reach it. See `s1-tidal-force-and-potential-bounds-general.feature-retry.md` for
the exact command output and the missing pieces.

**Round 4 attempt (2026-12-18, totum 0.6.0), not finished; the two sorries stay.** A route for
every theta, with no rotation read and no Taylor read: the e-trick in the plane of `Y` and `h`,
with `h` on the first axis, `Y = (a, w)`, `h = (b - a, 0)`, `R^2 = a^2 + w^2`, `b - a <= theta R`,
a direction `u = (c, d)` with `c^2 + d^2 <= 1`, and `g(t) = (c t + d w)/D^(3/2)`, `D = t^2 + w^2`.
Then (A) is `taylor_bound(g, at=a, end=b, order=1, bound=6/((1-theta)R)^4)`, (B) the same at
order 2 with `24/((1-theta)R)^5`, and `u = E/|E|` gives `|E|`. In this frame the derivative
bounds are small sums of squares: `g'' = N/D^(7/2)` with
`N = c(6t^3 - 9tw^2) + d(12t^2 w - 3w^3)` and `N^2 <= 36 (c^2+d^2) D^3`; `g''' = 3 N3/D^(9/2)`
with the vector `(-8t^4 + 24t^2 w^2 - 3w^4, (-20t^3 + 15t w^2) w)` and `N3^2 <= 64 (c^2+d^2) D^4`.
Shown as plain claims at a runner `x` in `[a, b]`: `R + a >= 0`, `D(x) >= ((1-theta)R)^2`,
`N^2 <= 36 D^3` (unit `u`), `6 D sqrt(D) - N >= 0`, and the rate claim
`6/((1-theta)R)^4 - g''(x) >= 0` from the last two (about 90 s). What blocks: an interval takes
only claims in `using`, never a theorem, so each step must be found by the search at the runner;
a whole `taylor_bound` with these helpers did not end in 500 s; and the link from the space
remainder to the plane one (`|E|^2 = X^2 + W^2`, `a = Y.h/|h|`) and (B) are not written. The same
sum of squares in `(Y, h)` coordinates (degree 18) fails in 26 s even with the exact hints: the
search fills its 600 columns with squares of the goal's own monomials first. The scratch files
are not kept.
