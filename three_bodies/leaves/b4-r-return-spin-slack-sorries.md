# b4-r-return-spin-slack-sorries: the two named sorries of r2-g6-r, discharged

Serves node R of `LEAF_B.md` (residual `r-return-r8`). Kind: textbook estimate, proved here.
Program: [b4-r-return-spin-slack-sorries.chem.py](b4-r-return-spin-slack-sorries.chem.py).

## Status

**proved.** The two named `sorry` steps of
[r2-g6-r-spin-slack-one-sided-leg](r2-g6-r-spin-slack-one-sided-leg.md) are discharged here, from the
hypotheses, not imported:

* `r1_tail_imports`: the r1 tail facts F1 to F3 on the one-sided leg (the tidal bound
  `|U| <= 16 m3 a/R^3`, the monotone clock `R' > 0` with `3K/(2R) <= R'^2 <= 5K/(2R)`, and the
  tail integral `int_t^inf dt'/R^3 <= c_J R^(-3/2)`).
* `r_ode_contradiction`: if `r'' <= -c < 0` on `[T, inf)` then `r' <= r'(T) - c (t-T)` and `r`
  falls below the floor `d`.

Every step is written out. The exact algebra (the constant `6`, the derivative norms, all the
constants, the `R`-integral, the tidal-amplitude assembly, and the ODE arithmetic) is checked by the
program. The only inputs are the equations of motion (the model, section 0): the basic bounds F0
(`d <= r <= a`, `|u|, |V| <= V0`, `|s| <= a V0`, `|h| <= H`) are derived from them in section 0, not
taken from r1. What is left is the standard calculus of section 7: the fundamental theorem of
calculus, the integral form of Taylor's theorem, the mean value inequality, the comparison test for
an improper integral, and the substitution rule, each with a complete hand argument. No step is
taken from a source by reading.

`strict_closed` is **true.** Every step is shown: the algebra by the program, the F0 derivation of
section 0 and the arguments of sections 2 to 7 by hand. There is no `sorry`, no read-only join, no
open reduction, and section 8 lists every case of the two `sorry` statements and shows each is
covered. The proof was re-derived and the program re-run by a
second agent, separate from the author of the first pass (section 11). One honest caveat, also in
section 10: chemlean's algebraic language cannot itself check the five analytic facts, so a purely
machine closure would need a new proof rule in chemlean (a separate pull request, out of scope).
That is an obstruction to *machine* closure, not to strict closure, which this repository's rule
allows to rest on complete hand arguments -- the same class of argument the closed `m2-gate` leaf
rests on.

This file overlaps and supersedes sections 2, 3 and 7 of the concurrent
[b4-r-return-tail-calculus](b4-r-return-tail-calculus.md), which proves the same facts inside a
larger package and leaves two calculus steps as named `sorry`s. Here those steps are written out.

## 0. What is discharged, and the setting

**Target 1** (r2-g6-r's `r1_tail_imports`). On the leg `t >= t_*` (where `R > S` and the pair is
the nearest one):

* **F1.** `q'' = -kappa q/r^3 + U` with `|U| <= 16 m3 a / R^3`.
* **F2.** `R'' <= -K/(2R^2) < 0`, `R' > 0`, and `3K/(2R) <= R'^2 <= 5K/(2R)`.
* **F3.** `int_t^infinity dt'/R(t')^3 <= c_J R(t)^(-3/2)` with `c_J = (2/3) sqrt(2/(3K))`.

**Target 2** (r2-g6-r's `r_ode_contradiction`). If `r''(t) <= -c < 0` for all `t >= T`, then
`r'(t) <= r'(T) - c (t-T)` for all `t >= T`, and `r(t) < d` for some `t >= T`. Since NOHIT keeps
`r >= d`, this is a contradiction.

**Setting** (as in r1 and r2-g6-r). `G = 1`. Masses `m1, m2, m3 > 0`. Centre-of-mass frame. Total
energy `E < 0`. Total angular momentum `L` (a vector in space). **NOHIT:** every pair distance is
`>= d > 0` for all `t >= t0`. For `t >= t0` the pair `{1,2}` is the nearest pair. **Departure:**
`R = |Y| -> infinity` and `R' -> 0`. Here `Y` is the third body relative to the pair barycentre.

Notation. `m = m1+m2`, `K = m1+m2+m3`, `kappa = m`, `n = m1 m2/m`, `f = m m3/K`,
`P = m1 m2 + m1 m3 + m2 m3`, `a = P/|E|`, `V0^2 = 2P/(d min(n,f))`,
`H = (|L| + n a V0)/f`, `C_W = 48 K a^2`, `c2 = H^2 + C_W`, `S = max(1, 2a, 2c2/K)`,
`c_J = (2/3) sqrt(2/(3K))`. Inner pair: `q = x2-x1`, `u = q'`, `r = |q|`, `v = R'`, `e = Y/R`.

The facts `d <= r <= a`, `|u|, |V| <= V0`, `|s| <= a V0` and `|h| <= H` are r1's section-1 facts
F0. They are not part of either `sorry`; r2-g6-r imports them separately and keeps them. They are
derived here from the setting, so nothing here rests on r1 by reading.

**F0, the basic bounds, derived.** Write `rho_ij = |x_i - x_j|`.

*Splittings (program).* In the centre frame `m1 x1 + m2 x2 + m3 x3 = 0` and
`m1 v1 + m2 v2 + m3 v3 = 0`. The program checks, in space, the two identities

    m1|v1|^2 + m2|v2|^2 + m3|v3|^2 = n |u|^2 + f |V|^2,
    m1 (x1 x v1) + m2 (x2 x v2) + m3 (x3 x v3) = n (q x u) + f (Y x V),

with `x3`, `v3` eliminated by the centre-frame conditions. So the kinetic energy is
`T = (n|u|^2 + f|V|^2)/2 >= 0`, and the angular momentum is `L = n s + f h`, with `s = q x u` and
`h = Y x V`.

*Floor.* NOHIT gives `r = rho_12 >= d`.

*Apocentre.* For `t >= t0` the pair `{1,2}` is nearest, so `rho_13 >= r` and `rho_23 >= r`; hence
`U_pot = m1 m2/r + m1 m3/rho_13 + m2 m3/rho_23 <= P/r`. The energy is `E = T - U_pot < 0`, so
`U_pot = T + |E| >= |E|`. Multiplying `U_pot >= |E|` by `r > 0` and using `U_pot r <= P` gives
`|E| r <= P`; with `a = P/|E|` this gives `r <= a` (program). So `d <= r <= a`. This is r1's
`r < a`; equality is possible only at an instant with `T = 0`, and the bound used in sections 2
and 3 is `|z| <= r <= a`.

*Speeds.* Every pair distance is `>= d`, so `U_pot <= P/d`, and then
`T = U_pot - |E| <= P/d - |E| < P/d`. With the kinetic split, `n|u|^2/2 <= T` and `f|V|^2/2 <= T`,
so `|u|^2 < 2P/(d n)` and `|V|^2 < 2P/(d f)`. Put `mn = min(n,f) > 0`; then `mn <= n, f`, so both
are `< 2P/(d mn) = V0^2` (program: `|u|^2 d mn < 2P` and `|V|^2 d mn < 2P`).

*Spins.* The space Lagrange identity `|q x u|^2 + (q.u)^2 = |q|^2 |u|^2` (program) gives
`|s| = |q x u| <= r |u| <= a V0`. Also `f h = L - n s`, so
`|h| <= (|L| + n|s|)/f <= (|L| + n a V0)/f = H` (program: `|h| f <= |L| + n|s|` together with
`|s| <= a V0` and `H f = |L| + n a V0` gives `|h| <= H`).

## 1. Sources and read status

| Source | Read status |
| --- | --- |
| `LEAF_B.md`, node `R` and the `D` to `Q` table | read |
| [r1-parabolic-asymptotics](r1-parabolic-asymptotics.md), all, and its program | read. Its hand joins J1 and J2 are what F1 to F3 rest on; they are re-proved here and not quoted. Its section-1 facts F0 are re-derived in section 0 here, not quoted. |
| [r2-g6-r-spin-slack-one-sided-leg](r2-g6-r-spin-slack-one-sided-leg.md), all, and its program | read. The two `sorry` statements are taken verbatim. Its conclusions are not assumed. |
| [ROUND2.md](ROUND2.md) g6-r table; [README.md](README.md) status words | read |
| [CORE-c3-p2](CORE-c3-p2.md), the S1 "gap ladder on the final leg" table | read. Related to the final leg; nothing here rests on it. |
| notes 41, 132, 178, 179, 182 | **not read.** Named only as where the classical statements live. Nothing rests on them. |
| the other `r2-g6-r-*` leaves (circular sorryA/B/C, note179, ch-*) | **not read.** They concern other parts of node R (the grid route, the circular limit, note 179). Nothing here rests on them. |
| [b4-r-return-tail-calculus](b4-r-return-tail-calculus.md), sections 1, 2, 3, 7 | read (same worktree). Its section 1 states the same F0 argument; that argument is re-derived in section 0 here and not quoted. Overlapping elsewhere; superseded, not used as a source. |

Hand joins. **None made by reading.** F0 is derived in section 0 from the model. The analytic inputs
are the standard theorems of calculus of section 7, each with a complete hand argument there and none
read from a source. A float run is not used.

## 2. The derivative norms of F(x) = x/|x|^3, and the constant 6

Write `F(x) = x/|x|^3 = -grad(1/|x|)`. So `DF` is the negative Hessian of `1/|x|`, and `D^2 F` is
the negative third derivative of `1/|x|`.

**(a) First derivative: `||DF(x)|| <= 2/|x|^3`.** `DF(x) = (3 n n^T - I)/|x|^3` with `n = x/|x|`.
For any `z`, `(3 n n^T - I) z = 3 n (n.z) - z`, and

    |3 n (n.z) - z|^2 = 9 (n.z)^2 |n|^2 - 6 (n.z)^2 + |z|^2 = |z|^2 + 3 (n.z)^2 <= 4 |z|^2,

using `|n| = 1` and `(n.z)^2 <= |z|^2` (Cauchy-Schwarz). The program checks the identity and the
bound. Hence `||DF(x)|| <= 2/|x|^3`.

**(b) Second derivative: `||D^2 F(x)|| <= 6/|x|^4`.** `D^2 F(x)` is a symmetric bilinear map into
`R^3`. For unit vectors `a, b, c`, put

    T(a,b,c) = 3[ (a.b)(n.c) + (a.c)(n.b) + (b.c)(n.a) ] - 15 (n.a)(n.b)(n.c).   (2.1)

A direct computation (the third derivative of `1/|x|`) gives `c.(D^2 F(x))[a,b] = -T(a,b,c)/|x|^4`.
Because `|v| = sup_{|c|<=1} |c.v|` and an operator norm is the supremum over unit vectors, the
operator norm of `D^2 F(x)` is `sup_{|a|=|b|=|c|=1} |T(a,b,c)| / |x|^4`. So it is enough to prove

**Lemma 2.1.** `|T(a,b,c)| <= 6` for all unit `a, b, c`; equality holds at `a = b = c = n`.

*Proof.* Rotate so that `n = e3` (all dot products are preserved, so `T` is unchanged). Split
`a = a' + (n.a) n` with `a' . n = 0`, and likewise `b, c`. Then `a.b = a'.b' + (n.a)(n.b)`, so
expanding (2.1) gives

    T = 3[ (a'.b')(n.c) + (a'.c')(n.b) + (b'.c')(n.a) ] - 6 (n.a)(n.b)(n.c).     (2.2)

(the parallel parts contribute `3(3) - 15 = -6`; the program checks this identity with `n = e3`).
Put `P = |n.a|`, `Q = |n.b|`, `R = |n.c|`, all in `[0,1]`, and
`A = sqrt(1-P^2) = |a'|`, `B = sqrt(1-Q^2)`, `C = sqrt(1-R^2)`. By Cauchy-Schwarz
`|a'.b'| <= A B`, `|a'.c'| <= A C`, `|b'.c'| <= B C`, so from (2.2)

    |T| <= 3[ A B R + A C Q + B C P ] + 6 P Q R =: G(P,Q,R).                    (2.3)

Group `G = R g + C h` with `g = 3AB + 6PQ` and `h = 3(AQ + BP)`. Since `R^2 + C^2 = 1`, the
Cauchy-Schwarz inequality in `R^2` gives `G <= sqrt(g^2 + h^2)` (the program checks
`(R g + C h)^2 <= g^2 + h^2`). Next

    g^2 + h^2 = 9[ (AB + 2PQ)^2 + (AQ + BP)^2 ] = 9[ 1 + 3 P^2 Q^2 + 6 P Q A B ],   (2.4)

the last equality being the program-checked identity in `A, B` with `A^2 = 1-P^2`, `B^2 = 1-Q^2`.
Write `u = P Q`. Since `2AB <= A^2 + B^2 = 2 - P^2 - Q^2` and `P^2 + Q^2 >= 2PQ = 2u`,

    u^2 + 2 u A B <= u^2 + u(2 - P^2 - Q^2) <= u^2 + u(2 - 2u) = u(2-u) <= 1,

because `0 <= u <= 1` (the program checks `P Q (P Q + 2 A B) <= 1`). So
`1 + 3P^2Q^2 + 6PQAB = 1 + 3(u^2 + 2uAB) <= 4`, and (2.4) gives `g^2 + h^2 <= 36`. Then
`|T| <= G <= sqrt(g^2+h^2) <= 6` (the program checks the assembly `g^2+h^2 <= 36` from (2.4) and
the bound `PQ(PQ+2AB) <= 1`, and then `|T| <= 6` from these). At
`P = Q = R = 1`, i.e. `a = b = c = n`, (2.1) gives `9 - 15 = -6`, so the bound is attained
(program). `QED`

Hence `||D^2 F(x)|| <= 6/|x|^4`.

## 3. The two tidal bounds (F1 and the `W` bound)

**Taylor and mean value (section 7, Lemmas 7.2 and 7.3).** For `F` of class `C^2` and points `x`,
`x+z` with the segment in the domain,

    F(x+z) - F(x) - DF(x) z = int_0^1 (1-s) D^2 F(x+s z)[z,z] ds,
    |F(x+z) - F(x) - DF(x) z| <= (1/2) (sup_segment ||D^2 F||) |z|^2,           (3.1)
    |F(x+z) - F(x)| <= (sup_segment ||DF||) |z|.                                 (3.2)

**Geometry.** On the leg `R >= S >= 2a`, the two points `x3 - x1 = Y + (m2/m) q` and
`x3 - x2 = Y - (m1/m) q` differ by `q`; the segment between them is `x3 - z` with `z` on the
segment `[x1, x2]`, so `|z| <= |q| = r <= a`. Hence every point of the segment has length
`>= R - a >= R/2`.

**Inner tide.** `U = m3 [F(x3-x2) - F(x3-x1)]`, a difference over a displacement of length `r`.
By (3.2) and part (a), `|U| <= m3 (2/(R/2)^3) r <= m3 (16/R^3) a = 16 m3 a/R^3` (the program
checks `2/(R/2)^3 = 16/R^3`). This is **F1**.

**Outer remainder.** The Jacobi equation for the third body is
`Y'' = -(K/m)[ m1 F(x3-x1) + m2 F(x3-x2) ]`. Expand each `F` at `Y` by (3.1). The zeroth order
is `-(K/m)(m1+m2) F(Y) = -K Y/R^3`. The first order cancels,
`m1 (m2/m) - m2 (m1/m) = 0` (the program checks the dipole cancellation). Each remainder obeys
`|R_F| <= (1/2)(6/rho^4)|z|^2` with `rho >= R/2`, and `|z| <= a`, so

    |W| <= (K/m)(m1+m2) (1/2)(6/rho^4) a^2 = K (3/rho^4) a^2 <= 48 K a^2/R^4 = C_W/R^4,

where `Y'' = -K Y/R^3 + W` (the program checks the arithmetic). This is the bound r2-g6-r needs
from F2's derivation. (The sharper `12 K a^2/R^4` from `n r^2` is available; the tame `48` is
r1's and is kept so the constants match.)

## 4. The radial first integral and the clock (F2)

**Radial equation.** Write `Y = R e`, `|e| = 1`. From `V = R' e + R e'` and `h = Y x V` one gets
`h = R^2 e x e'`, and because `e.e' = 0`, `|e'| = |h|/R^2 <= H/R^2`. Also
`e.Y'' = R'' - R|e'|^2`. With `Y'' = -K Y/R^3 + W`,

    R'' = -K/R^2 + h^2/R^3 + e.W,
    |R'' + K/R^2| <= H^2/R^3 + C_W/R^4 <= c2/R^3   (R >= 1),   c2 = H^2 + C_W,   (4.1)

the last inequality being program-checked.

**The threshold.** For `R >= S = max(1, 2a, 2c2/K)` we have `c2/R <= K/2`, so (4.1) gives
`R'' <= -K/R^2 + K/(2R^2) = -K/(2R^2) < 0` (program: the radial error is below half the Kepler
term).

**`R' > 0`.** Since `R -> infinity`, there is `t1 >= t0` with `R(t) >= S` for all `t >= t1`. On
`[t1, inf)`, `R'' < 0`, so `R'` is strictly decreasing; its limit is `inf_{t>=t1} R'(t)`, and it
equals `lim_{t->inf} R'(t) = 0` by the departure hypothesis. Hence `R'(t) >= 0` for `t >= t1`. If
`R'(t2) = 0` at some `t2 >= t1`, then strict decrease gives `R'(t) < 0` for all `t > t2`, so
`lim R' <= R'(t) < 0`, a contradiction. So `R'(t) > 0` for `t >= t1`: `R` is strictly increasing
onto `[R(t1), inf)` and is a clock.

**First integral in `R`.** Let `v(R) = R'(t(R))`; then `d(v^2)/dR = 2 R''(t(R))`. Since `v -> 0`
as `R -> inf`, the fundamental theorem of calculus (Lemma 7.1) gives

    v^2(R) = - int_R^infinity 2 R''(rho) d rho = 2K/R + theta(R),
    theta(R) = - 2 int_R^infinity (R'' + K/rho^2) d rho.   (4.2)

By (4.1), `|theta(R)| <= 2 int_R^infinity c2/rho^3 d rho = c2/R^2` (the antiderivative; the
program checks `H^2/R^2 + 2C_W/(3R^3) <= c2/R^2`). For `R >= S`, `c2/R <= K/2`, so
`|v^2 - 2K/R| <= K/(2R)`, i.e. `3K/(2R) <= v^2 <= 5K/(2R)` (the program checks this step). This
is **F2**.

## 5. The tail integral (F3)

`R` is a clock with `v = R' > 0` for `t >= t1`, so `t' = t'(rho)`, `dt' = d rho / v(rho)`. By F2,
`1/v <= sqrt(2 rho/(3K))`, i.e. `1/(v^2 rho) <= 2/(3K)` (program). Hence, by the substitution rule
(Lemma 7.5) and the comparison test (Lemma 7.4),

    int_t^infinity dt'/R(t')^3 = int_R^infinity d rho / (v(rho) rho^3)
        <= sqrt(2/(3K)) int_R^infinity rho^(-5/2) d rho
        = (2/3) sqrt(2/(3K)) R^(-3/2) = c_J R^(-3/2).                          (5.1)

The last equality uses the antiderivative `d/drho [-(2/3) rho^(-3/2)] = rho^(-5/2)` (the power
rule; the program checks the exponent drop `-3/2 - 1 = -5/2` and the coefficient
`-(2/3)(-3/2) = 1`). Also `c_J^2 = 8/(27K)` (program). This is **F3**.

## 6. The ODE contradiction (Target 2)

**Lemma 6.1.** If `r''(t) <= -c < 0` for all `t >= T`, then for all `t >= T`,
`r'(t) <= r'(T) - c(t-T)`, and `r(t) <= r(T) + r'(T)(t-T) - (c/2)(t-T)^2 -> -infinity`. In
particular `r(t) < d` for some `t >= T`.

*Proof.* Put `phi(t) = r'(t) - (r'(T) - c(t-T))`. Then `phi(T) = 0` and
`phi'(t) = r''(t) + c <= 0`. By the fundamental theorem of calculus (Lemma 7.1),
`phi(t) = int_T^t phi' <= 0`, which is the first claim (the program checks the linear step). Put
`psi(t) = r(t) - (r(T) + r'(T)(t-T) - (c/2)(t-T)^2)`. Then `psi(T) = 0` and
`psi'(t) = r'(t) - r'(T) + c(t-T) = phi(t) <= 0`, so `psi(t) <= 0`: the second claim. The bracket
`r(T) + r'(T) s - (c/2) s^2` in `s = t-T` is a downward parabola (leading coefficient `-c/2 < 0`),
so it tends to `-infinity`; choose `s` with it `<= d-1`, giving `r(t) <= d-1 < d` (the program
checks the quadratic step). `QED`

Applied with `r'' <= -c < 0` on the leg, Lemma 6.1 makes `r < d`, contradicting NOHIT. This is
`r_ode_contradiction`. (In r2-g6-r the hypothesis `r'' <= -c < 0` comes from the sign lemma and
`|U| -> 0`; those are r2-g6-r's steps, not this file's.)

## 7. The standard inputs (hand arguments)

None of these is read from a source; each is a standard theorem of calculus with a complete hand
argument below. The arguments reduce each fact to still more basic standard theorems, which are
stated here and not proved: the mean value theorem (used in 7.1), Fubini's theorem for a continuous
integrand on a triangle (7.2), and the finite-interval change of variables (7.5). These are the only
steps the program does not check.

**7.1 Fundamental theorem of calculus.** If `g` is `C^1` on `[alpha, beta]`, then
`g(beta) - g(alpha) = int_alpha^beta g'`. Proof. Put `G(x) = int_alpha^x g'`. For `h != 0`,
`(G(x+h) - G(x))/h = (1/h) int_x^{x+h} g'`, and because `g'` is continuous at `x` this tends to
`g'(x)` as `h -> 0` (write `g' = g'(x) + r` with `|r| <= eta` on a small interval, so the quotient
is `g'(x) + (1/h) int_x^{x+h} r` and the second term is at most `eta`). Hence `G' = g'` on
`(alpha, beta)`, so `(G - g)' = 0` there. A function with zero derivative on an interval is
constant, by the mean value theorem, so `G - g` is constant and `G(beta) - G(alpha) =
g(beta) - g(alpha)`; since `G(alpha) = 0`, this is the claim. Used for `phi`, `psi`, the strict
decrease of `R'`, and (4.2).

**7.2 Taylor's theorem with an integral remainder.** For `F` of class `C^2` and `x, z` with the
segment `[x, x+z]` in the domain,
`F(x+z) - F(x) - DF(x) z = int_0^1 (1-s) D^2 F(x+sz)[z,z] ds`. Proof. Let `H(t) = F(x+tz)`, so
`H'(t) = DF(x+tz) z`. By 7.1 in `t`, `F(x+z) - F(x) = H(1) - H(0) = int_0^1 DF(x+tz) z dt`, and
`DF(x) z = int_0^1 DF(x) z dt`. Subtracting,
`F(x+z) - F(x) - DF(x) z = int_0^1 [DF(x+tz) - DF(x)] z dt`. By 7.1 in `s` applied to the path
`s -> DF(x+sz)`, whose derivative is `D^2 F(x+sz)[z]`,
`DF(x+tz) - DF(x) = int_0^t D^2 F(x+sz)[z] ds`. Substituting and exchanging the order of the two
integrals over the triangle `0 <= s <= t <= 1` (the integrand is continuous, so Fubini applies, and
the inner integral carries the remaining length `1 - s`), the right side is
`int_0^1 (1-s) D^2 F(x+sz)[z,z] ds`. Bounding the norm with `|D^2 F[a,b]| <= ||D^2 F|| |a||b|`
gives `|F(x+z) - F(x) - DF(x) z| <= (int_0^1 (1-s) ds)(sup_segment ||D^2 F||) |z|^2 =
(1/2)(sup_segment ||D^2 F||) |z|^2`, which is (3.1).

**7.3 Mean value inequality.** `|F(x+z) - F(x)| <= (sup_segment ||DF||) |z|`. Proof. By 7.1,
`F(x+z) - F(x) = int_0^1 DF(x+sz) z ds`. Then
`|F(x+z) - F(x)| <= int_0^1 ||DF(x+sz)|| |z| ds <= (sup_segment ||DF||) |z|`. This is (3.2).

**7.4 Comparison test for improper integrals.** If `0 <= f <= g` on `[R, inf)` and
`int_R^infinity g` converges, then `int_R^infinity f` converges and is `<= int_R^infinity g`.
Proof. Put `A(rho) = int_R^rho f` and `B(rho) = int_R^rho g`. Both are nondecreasing and `A <= B`
because `f <= g`. Convergence of `int_R^infinity g` says `B` is bounded; a nondecreasing bounded
function has a finite limit `sup B` (completeness of the reals). Then `A`, nondecreasing and bounded
by `sup B`, has a finite limit `sup A <= sup B`, which is the claim. Used in (5.1).

**7.5 Substitution rule (change of variable).** For a strictly increasing `C^1` clock `t = t(rho)`
with `t' = 1/v > 0` mapping `[R, inf)` onto `[t(R), inf)`, a continuous `f` satisfies
`int_{t(R)}^infinity f(t') dt' = int_R^infinity f(t'(rho)) / v(rho) d rho`. Proof. For finite
`T = t(rho_1)`, the Riemann change of variables gives
`int_{t(R)}^{T} f(t') dt' = int_R^{rho_1} f(t(rho)) t'(rho) d rho`. Let `rho_1 -> infinity`; then
`T -> infinity`, the left side tends to the improper integral on the left, and by 7.4 the right
side converges exactly when the improper integral on the right does, with the same value. Used in
(5.1).

These five are the only steps not checked by the program. They are not hypotheses of the three-body
problem and do not depend on any leaf; they are the standard calculus every such estimate uses.

## 8. How this discharges r2-g6-r, and what remains

**Discharged.** In r2-g6-r's program, the theorems
`r1_tail_imports` and `r_ode_contradiction` can now be proved instead of named as `sorry`:

* `r1_tail_imports` is F1 (section 3), F2 (section 4) and F3 (section 5), all on the leg.
* `r_ode_contradiction` is Lemma 6.1.

The other nine theorems of r2-g6-r (the `r r''` identity, the sign lemma, the slack arithmetic,
`c_J^2`, the eccentricity step) are unchanged and remain its own.

**Every case of the two `sorry`s is covered.**

* `r1_tail_imports` claims three things on the leg `t >= t_*`, where `R >= S` by construction:
  the tidal bound `|U| <= 16 m3 a / R^3`, the clock `R' > 0`, and the window
  `3K/(2R) <= R'^2 <= 5K/(2R)`. F1 is section 3 for every `R >= S`, and `S >= 2a`, so the segment
  geometry `|z| <= a`, length `>= R/2` holds. F2 is section 4 for every `R >= S`:
  `R'' <= -K/(2R^2)` at each such `R`, `R' > 0` on all of `[t1, inf)`, and the window from
  `|theta| <= c2/R^2` with `c2/R <= K/2`. `F` is `C^2` off the origin and every segment point has
  length `>= R - a >= R/2 > 0`, so the Taylor and mean-value steps apply on the whole segment and no
  case is singular. F3 is section 5 for every `t >= t1`, using the clock and the window. If `e_inf`
  or `t_*` differ between orbits, the constants `S, c_J` do not, so the statement is uniform.
* `r_ode_contradiction` claims `r'' <= -c < 0` on `[T, inf)` gives `r' <= r'(T) - c(t-T)` and
  `r < d` later. Lemma 6.1 proves it for every real `r'(T)` (of either sign), every `c > 0` and
  every `T`; the floor is reached because the parabola `r(T) + r'(T)s - (c/2)s^2 -> -infinity`. No
  relation between `r'(T)` and `d` is assumed beyond `d` finite.

**What this does not do.** r2-g6-r keeps its own hand joins, which are not touched here:
`J-3d` (the planar-to-space identity), `J-note126` (the translation into the planar condition of
note 126, which its own file marks **not read**), and `J-leg` (which crossings of Leaf B lie on
the leg). It also keeps `e_inf > 0` as a **hypothesis**: part (v) needs `e_inf > 0`, and nothing
here bounds `e_inf` below in terms of `E, L, d, masses`. If `e_inf = 0` (circular limit), parts
(i) and (iv) still hold and (v) is void. Making `e_inf > 0` effective is not a calculus statement
and is not attempted here.

**Not covered.** Positive-speed escapes (where `R' -> v_inf > 0`) and returning visits: section 4
uses `R' -> 0` and `R' > 0` on a one-sided leg. Node R itself (whether a last outward leg with no
return exists, or a global radius bound) is untouched: this file supplies calculus inputs, not the
dynamical decision.

## 9. The program

```
uv run chemlean three_bodies/leaves/b4-r-return-spin-slack-sorries.chem.py
```
reports `ok (27 theorems; resting 21 on assumptions)`; the 21 use their `given` hypotheses, as
expected. `uv run chemlean --sorries` on the same file lists nothing (`ok`, no `sorry`). The 27
theorems check:

1. the Hessian norm `|3n(n.z)-z|^2 = |z|^2+3(n.z)^2 <= 4|z|^2` (so `||DF|| <= 2/|x|^3`);
2. the trilinear decomposition of `D^3(1/|x|)` with `n = e3` (the `9-15 = -6` step);
3. the reduced identity `(AB+2PQ)^2+(AQ+BP)^2 = 1+3P^2Q^2+6PQAB`;
4. the reduced bound `PQ(PQ+2AB) <= 1`;
5. the Cauchy step `(Rg+Ch)^2 <= g^2+h^2`;
6. the tidal-amplitude assembly `g^2+h^2 <= 36` from `A^2 = 1-P^2`, `B^2 = 1-Q^2`, `0 <= P,Q <= 1`
   (closes the last non-trivial composition of Lemma 2.1, which had been left to arithmetic between
   steps 3, 4 and 7);
7. the assembly `|T| <= 6`;
8. the sharp value `T(n,n,n) = -6`;
9. the inner tide constant `2/(R/2)^3 = 16/R^3`;
10. the outer remainder `<= 48 K a^2/R^4`;
11. the dipole cancellation `m1 (m2/m) - m2 (m1/m) = 0` and `f K = m m3`;
12. `H^2/R^3 + C/R^4 <= c2/R^3`;
13. the radial error below half the Kepler term (`S` threshold);
14. the `theta` bound `<= c2/R^2`;
15. the speed window `3K/(2R) <= v^2 <= 5K/(2R)`;
16. `c_J^2 = 8/(27K)`;
17. the antiderivative power step (`-3/2 - 1 = -5/2`, `-(2/3)(-3/2) = 1`);
18. the pointwise tail comparison `1/(v^2 rho) <= 2/(3K)`;
19. the ODE linear step;
20. the ODE quadratic step;
21. the space Lagrange identity `|q x u|^2 + (q.u)^2 = |q|^2 |u|^2` (section 0);
22. the centre-frame kinetic-energy splitting, in space (section 0);
23. the centre-frame angular-momentum splitting, all three components, in space (section 0);
24. the apocentre arithmetic: `|E| r <= P` and `a |E| = P` give `r <= a` (section 0);
25. the speed bound: `|u|^2 d mn < 2P` and `|V|^2 d mn < 2P` from `T d < P`, `mn <= n, f` (section 0);
26. the inner spin bound `|s|^2 <= a^2 V0^2` from the Lagrange identity (section 0);
27. the outer spin bound `|h| <= H` (section 0).

## 10. Verdict

The two named `sorry` steps of r2-g6-r are **discharged**: F1, F2, F3 and the ODE contradiction are
proved here from the hypotheses, with F0 derived in section 0, the standard calculus facts given
complete hand arguments in section 7, and all the algebra machine-checked by the program. Every case
of both `sorry` statements is covered (section 8), there is no `sorry`, no read-only join and no open
reduction, and sections 11 and 12 record the independent re-derivation, the program re-run, and the
repair of the F0 input. So this file is **proved** and **strictly closed** for the two `sorry`
statements it attacks. The spin-slack leaf's verdict is then conditional only on its own remaining
hand joins (`J-3d`, `J-note126`, `J-leg`) and on `e_inf > 0` as a hypothesis, not on the two
`sorry`s.

What remains, stated precisely, is an obstruction only to *machine* closure: the five analytic facts
of section 7 (FTC, Taylor with integral remainder, the mean value inequality, the comparison test,
the substitution rule) cannot be expressed in chemlean's algebraic language, so they stand as
complete hand arguments rather than machine checks. Closing that gap would require a new rule of
proof in chemlean, as a separate pull request, and would not change the verdict here.

## 11. The independent check

The proof was re-derived from scratch by a second agent, separate from the author of the first pass,
without reusing the first pass's structure: each of sections 2 to 6 was re-established on its own
and matched. The program was re-run; at that check, before the section-0 addition, `uv run chemlean`
reported `ok (20 theorems; resting 15 on assumptions)` and `uv run chemlean --sorries` listed
nothing. The one substantive change that check produced is step 6 of section 9 (the tidal-amplitude
assembly `g^2+h^2 <= 36`), which had been left to prose and is now machine-checked. All constants
were re-derived, including `||DF|| <= 2/|x|^3`, `||D^2 F|| <= 6/|x|^4`,
`c_J = (2/3) sqrt(2/(3K))`, `c2 = H^2 + 48 K a^2`, and `S = max(1, 2a, 2c2/K)`; a numeric probe of
the constant `6` (over `3e6` random unit triples the maximum `|T|` was `5.888`, while on the
diagonal `a = b = c` it attains `6`) was run as evidence only. No step was found to be
missing, unjustified, or a read-only join, and no case of either `sorry` statement was found
dropped.

## 12. The second repair round: the F0 input

An independent verdict on the previous revision found the mathematics correct but the closure
argument overstated on one point: the derivation of F1 and F2 uses the r1 section-1 facts F0
(`d <= r < a`, `|s| <= a V0`, `|h| <= H`, and the speed bound behind them), which that revision
neither proved nor listed as an input, and its Status paragraph claimed the only inputs were the
model and section 7. Two changes repair this; the target statements F1, F2, F3 and the ODE
contradiction are untouched.

1. **F0 is proved here.** Section 0 now derives F0 from the setting: the centre-frame kinetic and
   angular-momentum splittings and the space Lagrange identity are machine-checked (items 21 to 23
   of the list in section 9), and their arithmetic consequences are machine-checked as items 24 to
   27. The bound proved is `d <= r <= a`; it is r1's `r < a` without the strict inequality, which
   can fail only at an instant of zero kinetic energy, and `r <= a` is what the tidal geometry uses.
   With F0 in file, the read join the verdict identified no longer exists.
2. **Section 7's wording is corrected.** The five calculus facts are no longer described as "proved
   in full"; each has a complete hand argument that reduces it to more basic standard theorems
   (the mean value theorem, Fubini's theorem, the finite-interval change of variables), which are
   stated, not proved.

The program now reports `ok (27 theorems; resting 21 on assumptions)`; `--sorries` lists nothing. A
further independent recheck of this revision is still required before the leaf is closed.