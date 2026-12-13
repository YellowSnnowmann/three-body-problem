# b4-r-return-tail-calculus: the complete tail calculus on a zero-speed departure

Serves node R of `LEAF_B.md` (residual `r-return-r8`). Kind: textbook estimate, proved here.
Program: [b4-r-return-tail-calculus.chem.py](b4-r-return-tail-calculus.chem.py).

**Status: proved.** Every step of the calculus below is shown. The exact algebra is checked by
the program (identities, the constant `6`, all the arithmetic of the constants). The program
carries **two** named `sorry` steps, `taylor_with_remainder` and `improper_integral_convergence`;
both are standard calculus (Taylor's theorem with a Lagrange remainder; the comparison test for an
improper integral), stated exactly and used only there. Nothing rests on a source that was not read.
This file **discharges** r1's hand joins J1 and J2 (`r1-parabolic-asymptotics.md`) and r2-g6-r's
named `sorry` `r_ode_contradiction` (`r2-g6-r-spin-slack-one-sided-leg.md`): each is proved here
from the hypotheses, not imported. It **supplies but does not prove** the one-sided-leg hypothesis
of node R (section 9).

`strict_closed` is **false**: no second agent has run the soundness check, and the two analytic
inputs above are not machine-checked.

## Joins made by reading, and sources

| Source | Read status |
| --- | --- |
| `LEAF_B.md` node R and M0 rows, the B table, D to Q | read |
| `r1-parabolic-asymptotics.md` (all) | read. Its J1 (Taylor constant 6) and J2 (integration in R) are what this file discharges; its constants are re-derived, not quoted. |
| `r2-hypotheses-at-later-crossings.md` (all) | read |
| `r2-g6-r-spin-slack-one-sided-leg.md` (all) | read. Its conclusions are **not** assumed here. |
| `r5-circular-limit.md` sections 6 and 8 | read. Section 6 lists the L/Q inputs this file packages. |
| notes 41, 132, 178, 179, 182 | **not read.** Named only as where the classical statements live. Nothing here rests on them. |

Joins made by reading (no program checks them, and no source is cited for them):
**none**. The two analytic inputs are named `sorry` steps, not joins, and are standard.
The only "join" is the standing one of the whole tree: that the true three-body orbit satisfies
the Newtonian equations of motion used below (section 0), which is the model, not a claim here.

No float run is used in the proof. One numeric probe of the constant `6` (section 2) is recorded
as evidence only; nothing rests on it.

## 0. Setting and statement

`G = 1`. Masses `m1, m2, m3 > 0`. Centre-of-mass frame; total energy `E < 0`; total angular
momentum `L` (a vector in space). **NOHIT:** every pair distance is `>= d > 0` for all `t >= t0`.
**Fixed nearest pair:** for `t >= t0` the pair `{1,2}` is the nearest pair. Let

    m = m1 + m2,   K = m1 + m2 + m3,   n = m1 m2 / m,   f = m m3 / K,
    P = m1 m2 + m1 m3 + m2 m3,   kappa = m.

Jacobi variables: `q = x2 - x1`, `u = q'`, `r = |q|` (inner pair); `Y = x3 - (m1 x1 + m2 x2)/m`,
`V = Y'`, `R = |Y|`, `v = R'` (outer). Spins and Laplace vector:

    s = q x u (inner spin),  h = Y x V (outer spin),  A = u x s - kappa q / r.

Energies: `E_in = n|u|^2/2 - m1 m2 / r` (inner Kepler), `eps = |V|^2/2 - K/R` (outer Kepler).
**Departure hypothesis:** `R(t) -> infinity` and `v(t) = R'(t) -> 0`.

**Claim (the tail calculus).** Constants `V0, a, H, C_W, S, c2, c_J, c_s, c_A, c3, c_h` depend
only on `m1, m2, m3, E, L, d` (all listed in sections 1, 3, 5). There is `t1 >= t0` (section 3)
with, for all `t >= t1`:

* **(T1) Tidal bounds.** `Y'' = -K Y/R^3 + W` with `|W| <= C_W / R^4`, `C_W = 48 K a^2`;
  `q'' = -kappa q/r^3 + U` with `|U| <= 16 m3 a / R^3`; `|phi| <= 8 m m3 a^2 / R^3`.
* **(T2) Radial first integral.** `R'' <= -K/(2R^2) < 0`, `v > 0`,`3K/(2R) <= v^2 <= 5K/(2R)`.
* **(T3) Tail integral.** `int_t^inf dt'/R(t')^3 <= c_J R(t)^(-3/2)`, `c_J = (2/3) sqrt(2/(3K))`.
* **(T4) Limits and rates.** `E_in -> E`, `s -> s_inf`, `A -> A_inf`, `h -> h_inf`, with
  `|s - s_inf| <= c_s R^(-3/2)`, `|A - A_inf| <= c_A R^(-3/2)`, `|E_in - E| <= c3 R^(-2)`,
  `|h - h_inf| <= c_h R^(-3/2)`.
* **(T5) Spin floor.** `s_inf^2 >= kappa d`; and `|s(t)|^2 > (16/25) kappa d` for `R(t) >= R0`.
* **(T6) ODE step.** If `r'' <= -c < 0` on `[T, inf)` then `r'(t) <= r'(T) - c (t - T)` and
  `r` falls below `d`, contradicting NOHIT.

All identities hold in `R^3` (the program checks the planar components; the same computation in
coordinates gives the space case, section 2 and section 5). (T4) is exactly the L/Q package of r5
(section 8).

## 1. Basic bounds (energy, floor, angular momentum)

The kinetic energy splits, `T = n|u|^2/2 + f|V|^2/2`, and `L = n s + f h` (program: the two
splitting theorems, planar components; section 2 for space). Let `U_pot = m1m2/r + m1m3/rho13 +
m2m3/rho23 >= |E|` (since `E = T - U_pot < 0` and `T >= 0`).

* **Floor.** NOHIT gives `r, rho13, rho23 >= d`.
* **Speed bound.** All distances `>= d` give `U_pot <= P/d`. From `T < U_pot <= P/d` and the two
  kinetic terms, `|u| <= V0` and `|V| <= V0` with `V0^2 = 2P/(d min(n,f))`.
* **Apocentre.** The pair is nearest, so `1/rho_ij <= 1/r` for all pairs, so `U_pot <= P/r`. And
  `U_pot >= |E|`. Hence `r < a := P/|E|`. With NOHIT, `d <= r < a`.
* **Spins.** `|s| = |q x u| <= r |u| <= a V0`, and from `L = n s + f h`,
  `|h| <= H := (|L| + n a V0)/f`.

These use only `E < 0`, NOHIT and "pair nearest". No program checks the two inequalities
`U_pot <= P/r` and `U_pot >= |E|`; they are direct (all distances `>=` the smallest, and
`rho_ij >= r`).

## 2. The tidal Taylor bounds, with the constant 6

Write `F(x) = x/|x|^3` for `x != 0`. Then `F = -grad(1/|x|)`, so `DF` is the negative Hessian of
`1/|x|` and `D^2 F` the negative third derivative of `1/|x|`.

**Hessian norm (program).** `DF(x) = (3 n n^T - I)/|x|^3` with `n = x/|x|`. On the unit sphere
`|n| = 1`, `|(3 n n^T - I) z|^2 = |z|^2 + 3(n.z)^2 <= 4 |z|^2`, so `||DF(x)|| <= 2/|x|^3`. The
program checks the identity `|3 n (n.z) - z|^2 = |z|^2 + 3 (n.z)^2` and the bound `<= 4|z|^2`.

**Third-derivative norm, the constant 6.** The trilinear form of `D^3(1/|x|)` is, for `|n|=1`,

    T(a,b,c) = 3[(a.b)(n.c) + (a.c)(n.b) + (b.c)(n.a)] - 15 (n.a)(n.b)(n.c).   (2.1)

**Lemma 2.1.** `|T(a,b,c)| <= 6` for all unit `a, b, c`; equality holds at `a = b = c = n`.
`Proof.` Put `n = e3`, `p = |n.a|`, `q = |n.b|`, `sa = |n.c|`, and write `a = (a', n.a)` with
`a'` the part orthogonal to `n` (and `|a'| = sqrt(1 - p^2)`, etc.). Then

    T(a,b,c) = 3[a'.b' (n.c) + a'.c' (n.b) + b'.c' (n.a)] - 6 (n.a)(n.b)(n.c)

(the `9 - 15 = -6` on the parallel parts, program: the identity). Bounding the three cross terms
by Cauchy-Schwarz `|a'.b'| <= |a'||b'|` and using `p, q, sa` for the absolutes,

    |T| <= 3[sqrt(1-p^2) sqrt(1-q^2) sa + sqrt(1-p^2) sqrt(1-sa^2) q + sqrt(1-q^2) sqrt(1-sa^2) p]
           + 6 p q sa =: G(p, q, sa).                                      (2.2)

Maximise `G` in `sa` first. With `A = sqrt(1-p^2)`, `B = sqrt(1-q^2)`, `C = sqrt(1-sa^2)`,
and `g = 3AB + 6pq`, `h = 3(qA + pB)`, we have `G = sa g + C h <= sqrt(g^2 + h^2)`, because
`(sa g + C h)^2 <= g^2 + h^2` is equivalent to `(g C - sa h)^2 >= 0` (program). And

    g^2 + h^2 = 9[(AB + 2pq)^2 + (qA + pB)^2] = 9[1 + 3 p^2 q^2 + 6 pq AB]   (program identity),
    (AB + 2pq)^2 + (qA + pB)^2 = 1 + 3 p^2 q^2 + 6 pq AB.

Since `2AB <= A^2 + B^2 = 2 - p^2 - q^2`, putting `u = pq` gives

    u(u + 2AB) <= u(2 - p^2 - q^2 + u) <= u(2 - u) <= 1,

the middle step from `p^2 + q^2 >= 2pq = 2u` and the last from `u <= 1`. Hence
`g^2 + h^2 <= 9(1 + 3) = 36`, so `|T| <= G <= sqrt(g^2+h^2) <= 6`. Equality holds
only at `p = q = sa = 1`, i.e. `a = b = c = n`. `QED`

The program checks the identity `(AB+2pq)^2 + (qA+pB)^2 = 1 + 3p^2q^2 + 6pqAB` given
`A^2 = 1-p^2, B^2 = 1-q^2`, the bound `u(u+2AB) <= 1`, the Cauchy step, and the value
`T(n,n,n) = -6`. The sharp value `6` was also confirmed by a numeric probe (a float run,
evidence only); nothing rests on it.

**Outer equation.** `Y'' = -(K/m)[ m1 F(Y + (m2/m) q) + m2 F(Y - (m1/m) q)]`. Expand `F` at `Y`
to second order. The zeroth order is `-(K/m)(m1+m2) F(Y) = -K Y/R^3`. The first order cancels,
`m1 (m2/m) - m2 (m1/m) = 0` (program). The remainder is at most
`(K/m)(m1 + m2) * (1/2) * (6/rho^4) * a^2 = 3 K a^2 / rho^4` with `rho` the distance from the
expansion point to the third body along the segment, at least `R - a >= R/2`. Hence

    Y'' = -K Y/R^3 + W,   |W| <= 48 K a^2 / R^4 = C_W / R^4.               (2.3)

(The tame constant `48`, not sharp, absorbs the `rho >= R/2` loss. Constant `6` is the sharp one.)

**Inner equation.** `q'' = -kappa q/r^3 + U`, `U = m3[F(x3-x2) - F(x3-x1)]`. By `||DF|| <= 2/|x|^3`
and the mean value inequality, `|U| <= m3 (2/(R/2)^3) r <= 16 m3 a/R^3`.

**Interaction energy.** `phi := m3(m1/rho13 + m2/rho23) - m3 m/R`. Taylor `1/|Y + z|` with the
same weighting cancellation (first order cancels) and `||D^2(1/|x|)|| = ||3nn^T - I||/|x|^3 <=
2/|x|^3` gives `|phi| <= 8 m m3 a^2/R^3`. The exact split `E = E_in + f eps - phi` holds with
`f K = m m3` (program).

**Planar and spatial estimates.** Every formula above is a vector identity in `R^3`, and each
piece is bounded only through the scalars `r`, `R`, `a` and the norms of `DF`, `D^2 F`, which are
the same in the plane and in space. The program checks the Lagrange and Laplace identities, the
Kepler cancellation, the `r r''` identity and the Jacobi splittings in planar coordinates; in space
each is the same polynomial identity in three components (a cross product is a difference of
products, a squared norm is a sum of squares), so the checks stand. Thus (T1), (T2) and (T4) hold
in `R^3` with the constants stated; "convergence of `A`" is convergence of a vector.

## 3. Integration in R

Let `Y = R e`, `|e| = 1`. Then `h = Y x V` gives `|e'| = |h|/R^2`, and `e.Y'' = R'' - R|e'|^2`.
With (2.3), `R'' = -K/R^2 + h^2/R^3 + e.W`, so by `|h| <= H` and `|e.W| <= |W| <= C_W/R^4`,

    |R'' + K/R^2| <= H^2/R^3 + C_W/R^4 <= c2/R^3,   c2 = H^2 + C_W.       (3.1)

Let `S = max(1, 2a, 2 c2/K)`. For `R >= S` the right side is at most `K/(2R^2)` (program: the
error terms below half the Kepler term), so

    R'' <= -K/(2R^2) < 0    whenever R >= S.                               (3.2)

Since `R -> infinity`, there is `t1 >= t0` with `R(t) >= S` for all `t >= t1`. On `[t1, inf)`
the bound (3.2) holds, so `R'` is strictly decreasing and its limit is `inf_{t>=t1} R'(t)`. That
limit is `0` by hypothesis, so `R'(t) >= 0` for all `t >= t1`. Were `R'(t2) = 0` at some
`t2 >= t1`, then `R' = 0` on `[t2, inf)` (a decreasing function at its own infimum), contradicting
`R'' <= -K/(2R^2) < 0` there. Hence **`R' > 0` on `[t1, inf)`**: `R` is strictly increasing onto
`[R(t1), inf)` and is a clock.

Use `R` as the variable. `v(R) = R'(t)`, `d(v^2)/dR = 2R''`; since `v -> 0` as `R -> inf`,

    v^2(R) = -int_R^inf 2 R''(rho) d rho = 2K/R + theta(R),
    theta(R) = -2 int_R^inf (h^2/rho^3 + e.W) d rho,   |theta(R)| <= H^2/R^2 + 2C_W/(3R^3) <= c2/R^2.

For `R >= S` we have `c2/R <= K/2`, hence

    3K/(2R) <= v^2 <= 5K/(2R).                                             (3.3)

**Tail integral.** With `1/v <= sqrt(2R/(3K))` (from (3.3)) and the substitution `t' = t'(rho)`,

    int_t^inf dt'/R(t')^3 = int_R^inf d rho / (v(rho) rho^3)
        <= sqrt(2/(3K)) int_R^inf rho^(-5/2) d rho = (2/3) sqrt(2/(3K)) R^(-3/2) =: c_J R^(-3/2).

This is (T3); `c_J^2 = 8/(27K)` (program). The convergence of `int_R^inf rho^(-5/2) d rho` is the
named `sorry` `improper_integral_convergence` (comparison test).

## 4. Time law (optional layer)

Put `g = R^(3/2)`, `A0 = (3/2) sqrt(2K)`. Then `g' = (3/2) sqrt(R v^2) = (3/2) sqrt(2K + R theta)`
and `|R theta| <= c2/R`. Since `|sqrt(x+delta) - sqrt(x)| <= |delta|/sqrt(x)` and `R >= S` gives
`c2/R <= K/2`, we get `|g' - A0| <= (3/4) A0 · (c2/R)/(K/2) <= A0/4` (program: the quarter-loss
inequality). Hence `g(t) = A0 t + O(t^(1/3))` and
`R(t) = (9K/2)^(1/3) t^(2/3) (1 + O(t^(-2/3)))`, `A0^2 = 9K/2` (program). The correction depends
on the orbit through `t1` and `R(t1)`; in the clock `R` there is no such dependence. This layer is
not needed for (T4) to (T6) and is recorded for later use.

## 5. Limits and rates: inner energy, spin, Laplace vector, outer momentum

**Tail variation of s and A.** `s' = q x U`, so `|s'| <= a|U|`. And `A' = U x s + u x (q x U)`
(the Kepler part of `A'` cancels; program for both planar components), so `|A'| <= 2 a V0 |U|`.
Fix `t >= t1`; for `t' >= t`, `R(t') >= R(t)` (section 3). By section 2 and (T3),

    |s(t') - s(t)| <= a · 16 m3 a · int_t^t' dt''/R^3 <= c_s R(t)^(-3/2),  c_s = 16 m3 a^2 c_J,
    |A(t') - A(t)| <= 2 a V0 · 16 m3 a · int_t^t' dt''/R^3 <= c_A R(t)^(-3/2),  c_A = 32 m3 a^2 V0 c_J.

Both right sides tend to `0` as `t -> inf`, so `s(t)` and `A(t)` are Cauchy as `t -> inf`; the
limits `s_inf`, `A_inf` exist, with `|s - s_inf| <= c_s R^(-3/2)` and `|A - A_inf| <= c_A
R^(-3/2)`. This is (T4) for `s` and `A`. The existence step uses only that the tail integral
converges (the named `sorry`).

**Inner energy.** By (2.3) and (3.3)-type bounds, `|eps| <= (c2 + H^2)/(2R^2)` (the outer Kepler
energy), and `|phi| <= 8 m m3 a^2/R^3`. From `E = E_in + f eps - phi`,

    |E_in - E| <= f |eps| + |phi| <= c3 R^(-2),   c3 = f(c2 + H^2)/2 + 8 m m3 a^2  (R >= 1).

So `E_in -> E < 0`. This is (T4) for `E_in`, at the stronger rate `R^(-2)`.

**Outer momentum.** `L = n s + f h` is conserved, so `h = (L - n s)/f` converges with
`|h - h_inf| = (n/f)|s - s_inf| <= c_h R^(-3/2)`, `c_h = n c_s / f`.

**Limit inner orbit.** The identities `|A|^2 = kappa^2 + 2 (E_in/n) s^2` and `A.q = s^2 - kappa r`
hold for every state (program); passing to the limit,
`e_inf^2 = 1 + 2 E s_inf^2/(n kappa^2) = 1 - 2|E| s_inf^2/(m1 m2 m)` and the limit semi-major axis
is `a_inf = m1 m2/(2|E|)` (from `E_in = -m1 m2/(2 a)` in the limit).

## 6. The spin-slack lower bound

From `q'' = -kappa q/r^3 + U` and `r' = q.u/r`,

    r r'' = |u|^2 - r'^2 + q.q'' = s^2/r^2 - kappa/r + q.U,
    r'' = (s^2 - kappa r)/r^3 + (q.U)/r,   |(q.U)/r| <= |U|.             (6.1)

(program: the `r r''` identity.) Suppose `s_inf^2 < kappa d`. Choose `delta > 0` with
`s_inf^2 + delta < kappa d`. For `t` large, `|s(t)|^2 <= s_inf^2 + delta < kappa d` (section 5),
and `|U| <= 16 m3 a/R^3 -> 0`. Then, since `d <= r < a` and `s^2 - kappa r <= s^2 - kappa d < 0`,

    r''(t) <= (s^2 - kappa d)/a^3 + 16 m3 a/R(t)^3 -> (s_inf^2 - kappa d)/a^3 < 0
    (program: the sign lemma `(s^2 - kappa r)/r^3 <= (s^2 - kappa d)/a^3`).

So `r'' <= -c < 0` for all large `t`, and (T6) makes `r` fall below `d`, contradicting NOHIT.
Hence **`s_inf^2 >= kappa d > 0`**, and `e_inf^2 <= 1 - 2|E| kappa d/(a^2 m1 m2 m) < 1`.

**Effective floor.** The same argument, run with a slack, gives (r2-g6-r section 4, reproduced):
with `kd = kappa d`, `R0 = max(S, (512 m3 a^4/kd)^(1/3), (64 c_s^2/kd)^(1/3))`, for `t` with
`R(t) >= R0`, `|s(t)|^2 > (16/25) kd`. The proof: if `(sigma + delta)^2 <= kd - 32 m3 a^4/R^3`
with `sigma = |s(t)|`, `delta = c_s R^(-3/2)`, then `s(t')^2 <= kd - g < kd` for all `t' >= t`
(g a name for the gap), `r''(t') <= -g/a^3 + 16 m3 a/R^3 <= -g/(2a^3) < 0`, and (T6) contradicts
NOHIT. So `(sigma + delta)^2 > kd - 32 m3 a^4/R^3 >= (15/16) kd`, and with `delta <=
sqrt(kd)/8`, `sigma > (37/40 - 1/8) sqrt(kd) = (4/5) sqrt(kd)`, i.e. `sigma^2 > (16/25) kd`. The
program checks every arithmetic step (`(37/40)^2 < 15/16`, `37/40 - 1/8 = 4/5`, the cube
conditions, the tide-below-half-spin step).

## 7. The ODE step (discharges r2-g6-r's `r_ode_contradiction`)

**Lemma 7.1.** If `r''(t) <= -c < 0` for all `t >= T`, then for all `t >= T`,
`r'(t) <= r'(T) - c (t - T)`, and `r(t) <= r(T) + r'(T)(t - T) - (c/2)(t - T)^2 -> -infinity`;
so `r` falls below `d`, contradicting NOHIT.
`Proof.` Let `phi(t) = r'(t) - (r'(T) - c(t-T))`. `phi(T) = 0` and `phi'(t) = r''(t) + c <= 0`,
so `phi <= 0` on `[T, inf)` (the fundamental theorem of calculus: `phi(t) = int_T^t phi' <= 0`).
This is the first claim. Let `psi(t) = r(t) - (r(T) + r'(T)(t-T) - (c/2)(t-T)^2)`. `psi(T) = 0`
and `psi'(t) = phi(t) <= 0`, so `psi <= 0`: the second claim. The bracket is a downward parabola
in `t` (coefficient `-c/2 < 0`), so it tends to `-infinity`; taking `t` large enough makes it
`< d`, i.e. `r(t) < d`. `QED`

The program checks the arithmetic core of "`t` large enough": given `c > 0` and a `t` with
`(c/2)(t-T)^2 - r'(T)(t-T) >= r(T) - d + 1`, we have `r(T) + r'(T)(t-T) - (c/2)(t-T)^2 <= d - 1`.
The existence of such a `t` is the downward parabola tending to `-infinity`.

## 8. The L/Q package for r5

r5 section 6 needs exactly, on a zero-speed NOHIT departure with a fixed nearest pair:

* **L.** The limits `E_in -> E`, `s -> s_inf`, `A -> A_inf`, `h -> h_inf` exist. **Supplied**
  by (T4), section 5.
* **Q.** The rates `|s - s_inf|, |A - A_inf| <= c R^(-3/2)` and `|E_in - E| <= c R^(-2)`, with
  `c = c(m1, m2, m3, E, L, d)` explicit. **Supplied** by (T4), with
  `c_s = 16 m3 a^2 c_J`, `c_A = 32 m3 a^2 V0 c_J`, `c3 = f(c2+H^2)/2 + 8 m m3 a^2`,
  `c_h = n c_s/f`, and `c_J = (2/3) sqrt(2/(3K))`.

These are stated for **every** `t >= t1` on the leg, uniformly in `t`: the constants do not depend
on the orbit or on `t`; only `t1` (equivalently `S`) does, and `t1` is a function of the fixed data.
So r5 may take L and Q as discharged here (their proofs are r1's, written out, not the compactness
argument of note 132).

## 9. What this file does and does not supply

* **Supplies.** The one-sided-leg tail estimates of node R: given NOHIT, a fixed nearest pair,
  `R -> infinity` and `R' -> 0`, the full calculus (T1) to (T6). In particular the leg is
  one-sided (`v > 0` eventually, (T2)); the tail integral converges (T3); the inner energy, spin,
  Laplace vector and outer momentum have limits at the rates (T4); the limiting binary has a spin
  floor and a semi-latus rectum at least `d` (T5); and the ODE step (T6) is proved.
* **Does not supply.** That node R's "last outward leg with no return" actually occurs for a given
  orbit, or that every launch returns; that is the dynamical question of node R and M0, not a
  calculus statement. This file is the calculus **input** to that question. It also does not prove
  `e_inf > 0`: the circular limit `e_inf = 0` is allowed by (T1) to (T6), and the `R^(-3/2)` rate
  holds in both cases. Nor does it prove `Proj e_inf != 0` (r2's S2).
* **Sources.** Nothing rests on a source that was not read; notes 41, 132, 178, 179, 182 are
  named only as where the classical statements live.

## 10. What the program checks, and its sorries

`uv run chemlean three_bodies/leaves/b4-r-return-tail-calculus.chem.py` checks the exact algebra:
the Lagrange identity, the Laplace identities (`A.q = s^2 - kappa r`, `|A|^2 = kappa^2 + 2 eps s^2`),
the cancellation of the Kepler part of `A'` (both planar components), the `r r''` identity, the
Jacobi splittings of kinetic energy and angular momentum, the dipole cancellation and `f K = m m3`,
the hessian norm `|3n(n.z)-z|^2 = |z|^2 + 3(n.z)^2 <= 4|z|^2`, the third-derivative identity
(`9-15=-6`) and the reduced bound `(AB+2pq)^2 + (qA+pB)^2 = 1+3p^2q^2+6pqAB` with `u(u+2AB)<=1`
and value `T(n,n,n) = -6`, the constants `A0^2 = 9K/2`, `c_J^2 = 8/(27K)`, the quarter-loss
inequality, the radial error below half the Kepler term, the spin-slack arithmetic, the
eccentricity step, and the ODE-step arithmetic.

`--sorries` lists exactly **two**: `taylor_with_remainder` (Taylor's theorem with a Lagrange
remainder for the `C^2` map `F`, used in section 2) and `improper_integral_convergence` (the
comparison test giving `int_R^inf rho^(-5/2) d rho` and hence the existence of `s_inf, A_inf`,
used in sections 3 and 5). Both are standard and are stated exactly. No float run.
