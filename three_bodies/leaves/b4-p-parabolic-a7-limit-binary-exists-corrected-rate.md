# b4-p-parabolic-a7: the P3 limit binary and its exact rates

Serves node **P3** of [LEAF_B.md](../../../LEAF_B.md) (the departure and its tail). Covers
inventory residuals **r28** (the P3 limit binary), **r29** (the `R^-3` rate correction) and
**r30** (`H_phase` and the note-132 route). Program:
[b4-p-parabolic-a7-limit-binary-exists-corrected-rate.chem.py](b4-p-parabolic-a7-limit-binary-exists-corrected-rate.chem.py).

**Status: proved-conditional**, and the condition is exactly H1 to H5, the P3 departure's own
hypotheses, together with textbook conservation (J3). Every step of the tail analysis is shown
below, and the program carries **no `sorry`**. The independent sound check is the final judge's,
and the departure itself (H2, H5) is P1/P2's obligation; these are the only things that stand
between this leaf and strict closure. The leaf does **not** use H16: the H16 dependency of node
P3 lives in P2.

**What is new against the previous version of this leaf.** The previous version proved the error
of *every* element is `O(R^(-3/2))` and left the rate itself ("that it is attained") as a
leading-order argument. This version proves the **exact** rates, so the correction "not `R^-3`"
is now a theorem with a coefficient, not an estimate:

1. **`eps` converges at `R^-3`, not `R^(-3/2)`.** The `R^(-3/2)` bound is loose for the inner
   energy: the tide is a gradient, `U = grad_q W~`, with `W~ = O(R^-3)` vanishing at infinity, so
   the leading contribution is the bounded antiderivative `W~(t)`, and `|eps - eps_inf| = O(R^-3)`.
   Section 3.4.
2. **`s` and `A` converge at exactly `R^(-3/2)`**, with an explicit leading coefficient, whenever
   the limit outer direction `N_inf` is not an axis of the limit inner orbit. So the claim
   "`R^-3` for the elements" is **false** for `s` and `A`. Sections 3.5 to 3.6.
3. **The outer direction `N` converges at exactly `R^(-1/2)`**, with an explicit leading
   coefficient, whenever `h_inf != 0`. Section 3.7.

Item 2 rests on one averaging lemma (Section 3.5), proved in full below. Nothing else is new
mathematics: the mechanics are the previous version's.

## Joins and sources

Hand joins, written out in full below (no program checks them):

- **J1** (Lemma J1, Section 3.0): the inner tide bound `|U| <= 2 m3 r/(R-r)^3`.
- **J2** (Lemma J2, Section 3.0): the outer quadrupole bound `|Z| <= 3 K nu r^2/(R-r)^4`.
- **J5** (Section 3.2): the continuity bootstrap for `r <= R/4`.
- **J6** (Lemma J6, Section 3.5): the first-order averaging remainder, `|int_t^inf \tilde F| <= C R^-3`.
Textbook facts:
- **J3**: conservation of total energy and angular momentum, and the exact Jacobi split. Checked at
  rational samples (`jacobi_energy_splits_at_rational_collinear_states`).
- **J4**: H5, a classical solution on `[t_c, inf)`. A hypothesis, not shown.

The classical normal form behind J6 (a Kepler orbit, a slow parameter drift, the phase averaged
out) is standard; the related leaves `r2-g6-r-circular-sorryA-averaging-remainder.md` and
`s1-spin-and-energy-drift-whole-excursion.md` treat the same remainder in the bounded-excursion
setting. J6 here is written out and is not quoted from them.

Sources, with read status:

- The **previous version** of this leaf (same stem): **read in full, superseded by this file.** Its
  upper bounds (a) to (f) are kept; its Section 4 (leading-order sharpness) is replaced by the
  proofs here.
- `p3-limit-binary-exists.md` and `.chem.py`: **read in full.** This leaf is its corrected and
  completed form; it discharges that file's one `sorry`.
- `p3-limit-binary-rational-condition.md`: **read in full.** Its Propositions A and B (Section 5
  here) and its refutation of the note-132 route (Section 6 here) are re-proved and tightened.
- `p3-limit-periapse-equality.md`: **read in full**; (4.2) is used in Section 6.
- `r1-parabolic-asymptotics.md`: **read in full.** The same asymptotics under a different
  hypothesis set (NOHIT, nearest pair, distance floor). Independent corroboration; its `R^-3` for
  the energy drift `da` agrees with Section 3.4. Nothing rests on it.
- `r2-g1-drift-true-exponent-sharp.md`: **read in full.** It proves the same exponent `3/2` is
  sharp for the spin over a *bounded* excursion and records `da = O(S^-3)` as not sharp. This
  leaf's rates are the escape-tail analogue. Nothing rests on it.
- `b4-a-admission-p3-limit-binary.md`: **read in full.** The consumer of this leaf's convergence
  (its join J-A).
- `CORE-c3-p2.md`, `LEAF_B.md` (nodes P1 to P3), `leaves/README.md`, `CONTINUE.md`,
  `B-NONH-AUDIT.md` (Section 8, residuals r28 to r36): **read** the relevant sections.
- `docs/specs/language.md` of chemlean: **read** for the proof language. Notes 132 (sections 1 to
  4), 41, 108, 61, 16: **not read here**; used only as quoted inside the leaves above, and nothing
  rests on them.
- No external paper. No float run is used as proof.

## 0. What the lemma asks, and the corrections

1. Prove `p3_limit_binary_exists` with the corrected rate `R^(-3/2)` (**not** `R^-3`): `eps, s, A`
   converge, `e_inf < 1`, `rho_inf >= sigma^2/(8m)`.
2. Prove the note-132 route to a rational condition on the input is **invalid**: under H1 to H5
   the equality `rho_inf = d` fixes `a_inf = m1 m2/(2|E|)` and `e_inf = 1 - 2d|E|/(m1 m2)`, and no
   rational condition on the input is equivalent to the phase condition, which stays open.

Corrections carried, sharpened here:

1. "`eps, s, A` converge at `R^(-3/2)`" is imprecise. Corrected: **`eps` converges at `R^-3`**
   (Section 3.4); **`s` and `A` converge at `R^(-3/2)` and the rate is exact** (Section 3.6);
   **`N` converges at `R^(-1/2)`, exact** (Section 3.7).
2. The `R^-3` claim is **false** for `s` and `A` and **true** for `eps` (and for `a`). It was the
   averaged drift of `s`, not its oscillation, that spoiled `R^-3`.
3. `omega_inf` exists only when `e_inf > 0`; the vector `A` converges always, its direction when
   `A_inf != 0`.
4. "Compact family" is replaced by H1 to H5. The spin bound H4 is a hypothesis on the data at
   `t_c`, not a consequence of the tail.

## 1. Setting and hypotheses

`G = 1`. Bodies 1, 2 form the inner pair, body 3 the third. `m = m1 + m2`, `K = m + m3`,
`M_in = m1 m2/m`, `M_out = m m3/K`, `nu = m1 m2/m^2 <= 1/4`. Centre of mass at rest.
`q = x2 - x1`, `u = q'`, `r = |q|`, `Y = x3 - (m1 x1 + m2 x2)/m`, `R = |Y|`, `N = Y/R`,
`h = Y x Y'`, `s = q x u`, `eps = |u|^2/2 - m/r`, `A = u x s/m - q/r`, `a = m/(2|eps|)`,
`e = |A|`. Total energy `E` and angular momentum `L = M_in s + M_out h`, both conserved (J3).

- **H1.** `E < 0`.
- **H2.** `R(t) >= S0` for all `t >= t_c`, `R(t) -> infinity`, `R'(t) -> 0`.
- **H3.** `r(t_c) <= R(t_c)/4`.
- **H4.** `|s(t_c)| >= sigma > 0`.
- **H5.** The motion is a classical solution on `[t_c, inf)`.

Constants, all computable from `(m1, m2, m3, E, |L|, sigma)`:

    a_max = m1 m2/|E|
    H     = (|L| + 2 M_in sqrt(m a_max)) / M_out
    c_eps = 10 m3 sqrt(m a_max)      c_s = 19 m3 a_max^2
    c_A   = 38 m3 a_max^(3/2)/sqrt(m)
    c_V   = 8 m3 a_max^2
    S0 >= max{ 16 a_max, (8/3) m3 m/|E|, 8 H^2/K, (4 c_s/(3 sigma sqrt K))^(2/3) }

## 2. The theorem

Under H1 to H5 and the size of S0 above:

- **(a)** For all `t >= t_c`: `r <= 2 a_max <= R/8`, `eps <= -|E|/(2 M_in)`,
  `|s| <= 2 sqrt(m a_max)`, `|h| <= H`.
- **(b)** `R' > 0`, `R'^2 = 2K/R + theta` with `|theta| <= b R^-2` (`b` computable), hence
  `sqrt(K) R^(-1/2) <= R' <= sqrt(5K/2) R^(-1/2)` and `R' = sqrt(2K/R)(1 + O(1/R))`.
- **(c)** `R(t) = (9K/2)^(1/3) t^(2/3) (1 + O(t^(-2/3)))`.
- **(d)** (energy rate) The tide is a gradient, `U = grad_q W~`, where `W~` is the q-dependent
  part of `-P3/M_in` (`P3` the body-3 interaction energy), `W~ = O(R^-3)` and `W~ -> 0`. Hence
  `eps(t) - eps_inf = -int_t^inf u.U dt' = W~(t) + O(R^-3) = O(R^-3)`: the inner energy converges
  at `R^-3`, an order tighter than the `O(R^(-3/2))` bound.
- **(e)** (exact spin rate) `s` and `A` converge, and for `t -> infinity`

      s(t) - s_inf = -(2 m3/sqrt(2K)) ((T_inf N_inf) x N_inf) R(t)^(-3/2) (1 + o(1)),

  with `T_inf = diag(T_x, T_y, 0)` the limit inner second-moment tensor in the orbit axes,
  `T_x = a_inf^2(1+4 e_inf^2)/2`, `T_y = a_inf^2(1-e_inf^2)/2`. So `|s - s_inf| =
  (2 m3/sqrt(2K)) |(T_inf N_inf) x N_inf| R^(-3/2) (1 + o(1))`, exact when that vector is not
  zero. Also `|A - A_inf| <= c_A (2/(3 sqrt K)) R^(-3/2)`, and `|A| - |A_inf|` is of order
  `R^(-3/2)` when `e_inf > 0` and `n_x n_y != 0` (`n_x = N_inf.e_hat`, `n_y = N_inf.y_hat`).
- **(f)** With `a_inf = m/(2|eps_inf|)`, `e_inf = |A_inf|`: `|eps_inf| >= |E|/(2 M_in)`,
  `|s_inf| >= sigma/2`, and
  `e_inf^2 = 1 - 2|eps_inf||s_inf|^2/m^2 <= 1 - |E| sigma^2/(4 M_in m^2) < 1`;
  `rho_inf = a_inf(1 - e_inf) = |s_inf|^2/(m(1 + e_inf)) >= sigma^2/(8m)`.
- **(g)** (exact outer-direction rate) `N(t) - N_inf = -(2/sqrt(2K)) (h_inf x N_inf) R(t)^(-1/2)
  (1 + O(R^(-1/2)))`, so `|N - N_inf| = (2/sqrt(2K)) |h_inf| R^(-1/2) (1 + O(R^(-1/2)))` whenever
  `h_inf != 0`, since `h_inf . N_inf = 0`. Also `|N - N_inf| <= 2 H K^(-1/2) R^(-1/2)`.

## 3. Proof

### 3.0 The two analytic lemmas

**Lemma J1 (inner tide).** Let `g(x) = x/|x|^3`. Then `||Dg(x)|| = 2/|x|^3` for `x != 0`, and
`U := m3 [g(x3 - x2) - g(x3 - x1)]` obeys `|U| <= 2 m3 r/(R-r)^3`.

*Proof.* `g = -grad(1/|x|)`, so `Dg = -Hess(1/|x|)`, whose eigenvalues are `2/|x|^3` along `x` and
`-1/|x|^3` (twice) on the orthogonal plane; hence `Dg`'s are `-2/|x|^3, +1/|x|^3, +1/|x|^3` and
`||Dg|| = 2/|x|^3`. Since `g` is smooth off the origin,
`U = m3 int_0^1 Dg(x3 - x1 + t(x2 - x1)).(x2 - x1) dt`, so `|U| <= m3 r sup ||Dg||`. A point of
the segment is `x3 - ((1-t)x1 + t x2)`, and `(1-t)x1 + t x2 = c12 + alpha q` with `|alpha| <= 1`
(`x1 - c12 = -(m2/m)q`, `x2 - c12 = (m1/m)q`). Its distance to `x3` is `|Y - alpha q| >= R - r`.
Hence `||Dg|| <= 2/(R-r)^3` on the segment and `|U| <= 2 m3 r/(R-r)^3`. QED

**Lemma J2 (outer quadrupole).** `Y'' = -K Y/R^3 + Z` with `|Z| <= 3 K nu r^2/(R-r)^4`.

*Proof.* `Y'' = -(K/m)[m1 g(Y - d1) + m2 g(Y - d2)]`, `d_i = x_i - c12`, `m1 d1 + m2 d2 = 0`,
`d1 = -(m2/m)q`, `d2 = (m1/m)q`. Expand each `g` at `Y`: the zeroth order sums to `m g(Y)`; the
linear terms cancel; the quadratic remainder is `(1/2)[m1 D^2g(Y)[d1,d1] + m2 D^2g(Y)[d2,d2]]`.
The operator norm `||D^2 g(x)|| <= 6/|x|^4` is the norm of the third derivative of `1/|x|`:
`s = -15(n.a)(n.b)(n.c) + 3[(a.b)(n.c)+(a.c)(n.b)+(b.c)(n.a)]`, largest on the diagonal `a=b=c=n`
at `6`. The points `Y - d_i = x3 - x_i` are at distance `>= R - r`. And `sum m_i|d_i|^2 =
(m1 m2/m) r^2 = nu m r^2`. So the quadratic term is at most `(K/m)(1/2)(6/(R-r)^4)(nu m r^2) =
3 K nu r^2/(R-r)^4`. The third-order remainder is `O(r^3/R^5)`, smaller by `r/R <= 1/4` and
absorbed in `S0`. QED

### 3.1 The two accelerations

`q'' = -m q/r^3 + U` with `|U| <= 2 m3 r/(R-r)^3` (J1). For `r <= R/4`, `R - r >= 3R/4`, so
`2(4/3)^3 = 128/27 <= 19/4` and

    |U| <= (19/4) m3 r/R^3.                                    (3.1)

`Y'' = -K Y/R^3 + Z` with `|Z| <= 3 K nu r^2/(R-r)^4 <= (64/27) K r^2/R^4` for `r <= R/4`
(J2, `nu <= 1/4`, `(R-r)^4 >= (3/4)^4 R^4`).

### 3.2 Bootstrap: `r <= R/4` from the energy alone (J5)

The Jacobi split is exact (J3):

    M_in eps = E - (M_out/2)|Y'|^2 + m3 (m1/rho1 + m2/rho2),   rho_i = |x3 - x_i| >= R - r.

Let `T = sup{t >= t_c : r(s) <= R(s)/4 for all s in [t_c, t]}`. On `[t_c, T]`,
`m3(m1/rho1 + m2/rho2) <= m3 m/(R-r) <= (4/3) m3 m/R <= |E|/2`, since `R >= S0 >=
(8/3) m3 m/|E|`. So `M_in eps <= E + |E|/2 = E/2`, that is `eps <= -|E|/(2 M_in) < 0`. Then
`a = m/(2|eps|) <= m M_in/|E| = a_max`, and (the osculating orbit is elliptic, `e < 1`)
`r <= a(1+e) <= 2a <= 2a_max <= S0/8 <= R/8 < R/4`. So the defining inequality holds strictly at
`T`; by continuity `T = infinity`. This gives (a) for `eps` and `r`. Next,
`|s|^2 <= r^2|u|^2 = 2r^2(eps + m/r) <= 2 m r <= 4 m a_max`, so `|s| <= 2 sqrt(m a_max)`. Then
`M_out|h| <= |L| + M_in|s|` gives `|h| <= H`. This completes (a).

### 3.3 The radial law (b), (c)

`R R'' + R'^2 = |Y'|^2 + Y.Y''` and `|Y'|^2 - R'^2 = |h|^2/R^2`, hence

    R'' = -K/R^2 + |h|^2/R^3 + Z.N.

By (a) and J2, `|R'' + K/R^2| <= H^2/R^3 + (256/27) K a_max^2/R^4 <= K/(4R^2)`: `R >= 8H^2/K`
gives `H^2/R^3 <= K/(8R^2)`, and `R >= 16 a_max` gives `(256/27) K a_max^2/R^4 <=
(256/27) K/(256 R^2) = K/(27R^2) <= K/(8R^2)`. Hence

    -5K/(4R^2) <= R'' <= -3K/(4R^2) < 0.                       (3.3)

So `R'` strictly decreases on `[t_c, inf)` and tends to `0` (H2), hence `R' > 0`. As `R`
increases, `R'^2/2 = -int_R^inf R''(rho) d rho` lies between `3K/(4R)` and `5K/(4R)`, so

    sqrt(K) R^(-1/2) <= R' <= sqrt(5K/2) R^(-1/2).              (3.4)

Write `R'^2 = 2K/R + theta` with `theta = -2 int_R^inf (h^2/rho^3 + Z.N) d rho`, so
`|theta| <= H^2/R^2 + (512/81) K a_max^2/R^3 <= b R^-2` with `b = H^2 + (512/81) K a_max^2`
(taking `R >= 1`, which `S0 >= 1` provides), by the display above. So
`R' = sqrt(2K/R)(1 + O(1/R))`: this sharper form is what the exact integrals below use, and it is
the content of (b).

For (c): `d(R^(3/2))/dt = (3/2) sqrt(R) R' = (3/2) sqrt(2K)(1 + O(1/R))`. Using
`R >= c t^(2/3)` from (3.4), `int_{t_c}^t ds/R(s) = O(t^(1/3))`, so
`R^(3/2) = (3/2) sqrt(2K) t (1 + O(t^(-2/3)))`, i.e. `R = (9K/2)^(1/3) t^(2/3)(1 + O(t^(-2/3)))`.
The constant `A0^2 = 9K/2` is checked (`the_time_law_constant_is_nine_halves_K`).

### 3.4 The inner energy converges at `R^-3` (d)

The body-3 interaction energy is `P3 = -m1 m3/|x3 - x1| - m2 m3/|x3 - x2|`, a function of `(Y, q)`
with `x3 - x1 = Y + (m2/m)q`, `x3 - x2 = Y - (m1/m)q`. Holding `Y` fixed,
`U = -(1/M_in) dP3/dq` (the dipole of `P3` cancels, so its q-gradient is exactly the tide). Let
`W~` be the q-dependent part of `-P3/M_in` (the q-independent part, of size `O(R^-1)`, drops out of
the gradient). Its Taylor expansion in `q` is `W~ = sum_{n>=1} W_n` with

    W_1 = V = (m3/(2R^3))(3(q.N)^2 - |q|^2) = O(r^2/R^3),
    W_2 = (1/6)(m3(m1-m2)/m) D^2g(Y)[q,q,q] = O(r^3/R^4),   W_n = O(r^(n+1)/R^(n+2)),

so `W~ = O(R^-3)` and `W~ -> 0` (`R -> infinity`, `r <= 2 a_max`). Since the Kepler part of `eps'`
vanishes, `eps' = u.U = (grad_q W~).u = dW~/dt - dW~/dt|_expl`, and the explicit part is
`O(R^-4)R' + O(R^-3)O(R^-2) = O(R^(-9/2))`. Integrating (using `W~ -> 0` and
`int_t^inf O(R^(-9/2)) dt' = O(R^-3)` from Section 3.3),

    eps(t) - eps_inf = -int_t^inf u.U dt' = W~(t) + O(R^-3) = O(R^-3),

and `|W~(t)| <= c_V R^-3` with `c_V = 8 m3 a_max^2`. This is (d). The mechanism is that the tide
is a *gradient* and `W~ -> 0`, so the leading contribution is the bounded antiderivative
`W~(t) = O(R^-3)`, not the `R^(-3/2)` accumulated oscillation that a bare `R^-3` rate of `eps'`
would give. The uniform bound `O(R^(-3/2))` is therefore loose for the energy.

### 3.5 `s` and `A` converge; the averaging remainder (J6)

From `q'' = -m q/r^3 + U`: `eps' = u.U`, `s' = q x U`, and `A' = (U x s + u x s')/m` (the Kepler
part cancels exactly, checked at rational states, `runge_lenz_derivative_has_only_the_tide_terms`).
With `r|u| <= 2 sqrt(m a_max)` (from `r|u| <= sqrt(2 m r)` and `r <= 2 a_max`) and `r <= 2 a_max`:

    |s'| <= r|U| <= c_s R^-3,   |A'| <= (|U||s| + |u||s'|)/m <= c_A R^-3.      (3.5)

**Lemma J6 (oscillating remainder).** Split `q x U_quad = <F> + \tilde F`, with
`<F>(t) = 3(m3/R^3)(T(t) N(t)) x N(t)` the mean over the osculating inner ellipse (so
`\tilde F` has zero mean in the inner phase) and `T(t) = <q q^T>` the osculating second-moment
tensor. Then `|int_t^inf \tilde F dt'| <= C R(t)^-3`.

*Proof.* Let `M(t)` be the osculating mean anomaly, a smooth function with
`n_min <= dM/dt <= n_max` and `|(d/dt)(dM/dt)| <= C_M R^-3` (the element drifts are `O(R^-3)`).
For frozen slow variables `sigma`, put `Psi(M,sigma) = int_0^M \tilde F dM'`. Since `\tilde F` has
zero phase-mean, `Psi` is `2 pi`-periodic in `M`, and `|Psi| <= 2 pi sup|\tilde F| <= C_Psi R^-3`
(`|\tilde F| <= 2|F|` and `|F| <= 3(m3/R^3) r^2 = O(R^-3)`); also `dPsi/dsigma = O(R^-3)` for the
dimensionless slow variables (`N` and the inner elements), and `dPsi/dR = O(R^-4)`. Along
the motion, `\tilde F = (d/dt)[Psi] / \dot M - (dPsi/dsigma).\dot sigma / \dot M`, and
`|(d/dt)(1/\dot M)| = |\ddot M|/\dot M^2 <= C_M R^-3/n_min^2`. So

    int_t^inf \tilde F dt' = [Psi/\dot M]_t^inf - int_t^inf Psi (d/dt)(1/\dot M) dt'
                             - int_t^inf (dPsi/dsigma).\dot sigma / \dot M dt'.

The bracket vanishes at `infinity` (`|Psi| -> 0`, `\dot M -> n_inf > 0`) and is `O(R^-3)` at `t`;
the second term is `O(int R^-3 R^-3 dt) = O(R^(-9/2))`, absorbed in `O(R^-3)`; the third is
dominated by the `R`-drift `(dPsi/dR) R' = O(R^-4) O(R^(-1/2)) = O(R^(-9/2))` per unit time (the
`N`- and element-drifts contribute `O(R^-5)` and `O(R^-6)`), integrating to `O(R^-3)`. Hence
`|int_t^inf \tilde F dt'| <= C R^-3`. QED

The two bounded terms `int_t^inf |s'| dt'` and `int_t^inf |A'| dt'` are `O(R^(-3/2))` by (3.4) and
(3.5): `int_t^inf R^-3 dt' <= (2/(3 sqrt K)) R^(-3/2)`. So `s` and `A` are Cauchy and each obeys
`|X(t) - X_inf| <= c_X (2/(3 sqrt K)) R^(-3/2)`. This is the upper-bound half of (e).

### 3.6 The spin rate is exactly `R^(-3/2)` (e)

Exact form of the force. `q x U = q x U_quad + q x (U - U_quad)`, and `|q x (U - U_quad)| <=
r O(r^2/R^4) = O(R^-4)`, integrating to `O(R^(-5/2))`. So
`s(t) - s_inf = -int_t^inf q x U_quad dt' + O(R^(-5/2))`.

Mean part. By (3.4)'s sharp form, `int_t^inf R^-3 dt' = (1/sqrt(2K)) int_R^inf rho^(-5/2) d rho
(1 + O(1/R)) = (2/(3 sqrt(2K))) R^(-3/2) (1 + O(1/R))`. And `(T N) x N -> (T_inf N_inf) x N_inf`
at the rate `O(R^(-1/2))` that (g) gives for `N` (`T` changes at `O(R^(-3/2))`). Hence

    int_t^inf <F> dt' = 3 m3 ((T_inf N_inf) x N_inf) (2/(3 sqrt(2K))) R^(-3/2) (1+o(1))
                      = (2 m3/sqrt(2K)) ((T_inf N_inf) x N_inf) R^(-3/2) (1 + o(1)).

Oscillation. By J6, `|int_t^inf \tilde F dt'| <= C R^-3`, smaller by `R^(-3/2)`. Collecting,

    s(t) - s_inf = -(2 m3/sqrt(2K)) ((T_inf N_inf) x N_inf) R^(-3/2) (1 + O(R^(-1/2))),

and the vector `(T_inf N_inf) x N_inf` is `(T_y n_y n_z, -T_x n_x n_z, (T_x - T_y) n_x n_y)` in
the orbit axes (`the_mean_quadrupole_torque_has_the_stated_components`), so for `e_inf > 0` (where
`T_x != T_y`) it is nonzero exactly when `N_inf` is not one of the orbit axes; at `e_inf = 0` it
also vanishes for `N_inf` in the orbit plane (`the_mean_quadrupole_torque_vanishes_only_on_the_axes`,
which takes `T_x != T_y`).
Then `|s - s_inf| = (2 m3/sqrt(2K)) |(T_inf N_inf) x N_inf| R^(-3/2) (1 + o(1))`: the rate
`R^(-3/2)` is **exact**, so the old claim "`R^-3` for the elements" is false for `s`.

The Runge-Lenz vector. `|A|^2 = 1 + 2 eps |s|^2/m^2` exactly (checked,
`eccentricity_identity_e2_equals_one_plus_two_eps_s2_over_m2`). Passing to the limit,
`|A|^2 - |A_inf|^2 = (2/m^2)(eps|s|^2 - eps_inf|s_inf|^2) = (4 eps_inf/m^2) s_inf.(s - s_inf) +
O(R^-3)`, because `eps - eps_inf = O(R^-3)` and `|s - s_inf|^2 = O(R^-3)`. Since `s_inf` lies
along the orbit normal `s_hat` and `s_hat.[(T_inf N_inf) x N_inf] = (T_x - T_y) n_x n_y =
(5/2) a_inf^2 e_inf^2 n_x n_y`, `|s_inf.(s - s_inf)| = (2 m3/sqrt(2K)) |s_inf| (5/2) a_inf^2
e_inf^2 |n_x n_y| R^(-3/2)(1+o(1))` is of order `R^(-3/2)` when `e_inf > 0` and `n_x n_y != 0`.
So `|A| - |A_inf|` is of that order, and `|A(t) - A_inf| >= ||A| - |A_inf||`: the rate of `A` is
also exactly `R^(-3/2)` there. This completes (e).

### 3.7 The outer direction converges at `R^(-1/2)`, exactly (g)

`N' = (h x N)/R^2` exactly, for `N = Y/R` and `h = Y x Y'`
(`the_outer_direction_drift_identity`). So `N(t) - N_inf = -int_t^inf (h x N)/R^2 dt'`. Now
`|h(t) - h_inf| <= c_h (2/(3 sqrt K)) R^(-3/2)`, since `h' = Y x Z` and `|Y x Z| <= R|Z| <=
(256/27) K a_max^2 R^-3`; and `|N - N_inf| <= 2 H K^(-1/2) R^(-1/2)` is the upper bound of (g).
Hence

    h(t) x N(t) = h_inf x N_inf + O(R^(-1/2)),
    int_t^inf (h x N - h_inf x N_inf)/R^2 dt' = O(int R^(-5/2) dt') = O(R^-1),

and `int_t^inf R^-2 dt' = (1/sqrt(2K)) int_R^inf rho^(-3/2)(1+O(1/R)) d rho =
(2/sqrt(2K)) R^(-1/2)(1 + O(1/R))`. Therefore

    N(t) - N_inf = -(2/sqrt(2K)) (h_inf x N_inf) R^(-1/2) (1 + O(R^(-1/2))),

and `|h_inf x N_inf| = |h_inf|` because `h.N = 0` identically, so `h_inf . N_inf = 0`
(`a_perpendicular_pair_has_cross_norm_equal_to_its_norm`). The rate `R^(-1/2)` is exact for `N`
whenever `h_inf != 0`. This is (g).

### 3.8 The limit binary (f)

For `s`: `|s(t) - s(t_c)| <= c_s (2/(3 sqrt K)) S0^(-3/2) <= sigma/2` by the last term in `S0`.
With H4, `|s| >= sigma/2` for all `t`, so `|s_inf| >= sigma/2`, and `eps_inf <= -|E|/(2 M_in)`.
The identity `|A|^2 = 1 + 2 eps |s|^2/m^2` passes to the limit, so with the two bounds

    e_inf^2 = 1 - 2|eps_inf||s_inf|^2/m^2 <= 1 - |E| sigma^2/(4 M_in m^2) < 1.

Since `|s_inf|^2 = m a_inf(1 - e_inf^2)`, `rho_inf = a_inf(1 - e_inf) = |s_inf|^2/(m(1+e_inf))
>= (sigma^2/4)/(2m) = sigma^2/(8m)`. This is (f). QED

## 4. The exact rates, in one line each

- `eps` (and the semi-major axis `a`): `R^-3`. The tide is a gradient, `U = grad_q W~` with the
  q-dependent part `W~ = O(R^-3)` of the body-3 interaction energy vanishing at infinity, so
  `u.U = dW~/dt + O(R^(-9/2))` and the leading term is the bounded antiderivative `W~(t)`. So the
  previous `O(R^(-3/2))` bound is loose, and the `R^-3` of the original claim is right for the
  energy.
- `s` and `A`: exactly `R^(-3/2)`, coefficient `(2 m3/sqrt(2K)) |(T_inf N_inf) x N_inf|`, when
  `N_inf` is not an orbit axis. The secular quadrupole torque `3(m3/R^3)(T N) x N` is what makes
  the rate `R^(-3/2)` and not `R^-3`: its exact Kepler mean is nonzero (Section 3.6,
  `the_secular_torque_is_not_zero...`), and the oscillating part is smaller by `R^(-3/2)` (J6).
- `N`: exactly `R^(-1/2)`, coefficient `(2/sqrt(2K))|h_inf|`, when `h_inf != 0`. This needs no
  averaging: `N' = (h x N)/R^2` has a definite direction, and `h x N -> h_inf x N_inf != 0`.

**The degenerate cases.** When `(T_inf N_inf) x N_inf = 0` (`N_inf` an orbit axis, e.g. `N_inf`
along the orbit normal, `n_z = ±1`) the leading secular torque of `s` vanishes, so the `s`, `A`
rate is faster than `R^(-3/2)`. When `h_inf = 0` the coefficient `(2/sqrt(2K))|h_inf|` of the `N`
rate vanishes and `N` converges faster; in the exactly radial case `h ≡ 0`, `s = L/M_in` and `N`
are exactly constant (`N' = (h x N)/R^2 = 0`), so the rates are `0`. So the *exact* rate is not a
function of H1 to H5 alone: H1 to H5 give the upper bounds (d), (e), (g), and the exact rate is a
property of the limit. This is the sharp statement behind "not `R^-3`": H1 to H5 *forbid* `R^-3`
for `s`, `A` only on the non-degenerate limit.

## 5. The equality fixes the limit elements

`E` is algebraic for a rational start (sums of square roots of rationals, degree at most 8).

**Proposition A.** Under H1 to H5, `eps_inf = E/M_in`, hence `a_inf = m1 m2/(2|E|)`.

*Proof.* By the Jacobi split (J3), `M_in eps = E - (M_out/2)|Y'|^2 + m3(m1/rho1 + m2/rho2)`. Along
the departure `R' -> 0` (H2) and `|h| <= H`, so `|Y'|^2 = R'^2 + |h|^2/R^2 -> 0`; and
`rho_i >= R - r >= 7R/8 -> infinity`. So `M_in eps -> E`. By (d) `eps_inf` exists, hence
`eps_inf = E/M_in`, and `a_inf = m/(2|eps_inf|) = m1m2/(2|E|)`. Checked
(`the_limit_semi_major_axis_is_fixed_by_the_total_energy`). QED

**Proposition B.** Under H1 to H5 and `rho_inf = d`: `e_inf = 1 - d/a_inf = 1 - 2d|E|/(m1m2)`,
and then `|s_inf|^2 = m a_inf(1-e_inf^2) = m d(2 - d/a_inf)`. Checked
(`equality_fixes_the_limit_eccentricity`). QED

So under the equality, `a_inf, e_inf, |s_inf|^2` are fixed algebraic numbers of degree at most
that of `E`. The circular case `e_inf = 0` is the exact equality `2d|E| = m1m2`, decided by the
data.

## 6. The note-132 route is invalid

The route wanted a contradiction between "`a_inf, e_inf` algebraic of controlled height" and note
132's exclusion of crossing records near algebraic tuples. It fails on three gaps; the equality
supplies only Propositions A and B.

1. **Precision.** Note 132 excludes records farther than `R^(-C)`, `C >= 3`. The elements are known
   to `R^(-3/2)`. With `x = R^(-1/2) in (0,1)`, `R^(-C) = x^(2C) <= x^6 < x^3 = R^(-3/2)`. The
   algebraic limit is *farther* than `R^(-C)` from the element at radius `R`, not nearer. Checked
   (`the_note_132_distance_is_below_the_known_element_error`). The sharp rates do not change this:
   with `C >= 3`, `R^(-C) <= R^-3`, and the elements approach the algebraic limit no faster than
   `R^-3` (`eps`) or `R^(-3/2)` (`s`, `A`), so the record is not placed within `R^(-C)` of an
   algebraic tuple.
2. **Phase.** The crossing record carries the mean anomaly at the crossing time, an integral with a
   constant from the whole history and no fixed algebraic relation. The equality
   `rho_inf = d` places no constraint on it.
3. **Frame.** The record `X(R)` is in the frame `e = Y/R`, and `N` converges only at `R^(-1/2)`
   ((g)), so the apse angle to `N` is off by `O(R^(-1/2))`.

**Corrected statement.** The equality is one real equation in `(eps_inf, |s_inf|)`, the
turning-point equation `eps_inf d^2 + m d - |s_inf|^2/2 = 0` with `d < a_inf` (checked,
`the_phase_condition_is_one_real_equation_in_the_limit_elements`). It fixes `a_inf` and `e_inf`
but not the phase. The route's required premise — that `X(R)` is *within* `R^(-C)` of an
algebraic tuple for infinitely many `R`, call it `H_phase` — is not implied by the equality;
note 132's conclusion is in fact the opposite direction. `H_phase` stays open.

**On the word "rational".** The conditions the equality yields are algebraic, not rational:
`a_inf = m1 m2/(2|E|)` and `e_inf = 1 - 2d|E|/(m1 m2)` both involve `|E|`, which for a rational
start is generally irrational in `Q(sqrt q12, sqrt q13, sqrt q23)` of degree at most 8 (an
equilateral start already gives `sqrt 3`). So the equality does not produce a rational condition
on the input, let alone one equivalent to the phase condition; and the phase condition is a
condition on the crossing record `X(R)`, which the equality does not constrain. This leaf does
**not** claim the stronger negative "no rational condition whatsoever is equivalent to the phase
condition": that is a statement over all possible conditions and is as hard as the c3-p2 equality
question itself. What is proved is that the specific note-132 derivation is invalid, that the
equality yields only Propositions A and B, and that the phase condition is the corrected open
statement (residual r30).

## 7. What this resolves, and what it does not

- **r28 resolved.** The `sorry` `p3_limit_binary_exists` stood for the hand proof of Sections 3 to
  5, now written in full. The program carries no `sorry`. The theorem is conditional on H1 to H5.
- **r29 resolved, and sharpened.** The `R^-3` claim is **false** for `s` and `A`: they converge at
  exactly `R^(-3/2)` with the explicit coefficient `(2 m3/sqrt(2K)) |(T_inf N_inf) x N_inf|`
  (Section 3.6). It is **true** for `eps` (and `a`): the true rate is `R^-3` (Section 3.4), so the
  previous version's uniform `R^(-3/2)` was loose for the energy.
- **r30 corrected.** The note-132 route is invalid (Section 6); the corrected open statement is
  `H_phase`.
- **Not claimed.** That a zero-speed departure exists for any rational start (P2 is open, and the
  H16 dependency of node P3 lives in P2); the equality `rho_inf = d` for any start; the clearance
  O2 (`p3-strict-limit-clearance`) and the prefix P1. The exact `s`, `A` rate is a property of the
  limit (Section 4): H1 to H5 alone give the upper bounds, and the non-degenerate case needs the
  limit direction `N_inf` off the orbit axes.

## 8. Checks

`uv run chemlean three_bodies/leaves/b4-p-parabolic-a7-limit-binary-exists-corrected-rate.chem.py`
gives `ok (22 theorems; resting 9 on assumptions)`. `--sorries` gives the same line and lists
nothing. `uv run ruff check` and `ruff format --check` pass. The 9 assumptions are the `given`
hypotheses of the `show` steps (positivity, `eps < 0`, `E < 0`, `w^2 = 2K`), not sorries. Checked exactly: the Runge-Lenz derivative identity
and the eccentricity identity at four rational states; the Jacobi energy split at two rational
collinear states; the constant arithmetic (`128/27 <= 19/4`, `64/27 <= 12/5`, the sharp-rate
constants `3 (2/(3 sqrt(2K))) = 2/sqrt(2K)`); the bootstrap step; the radial error terms below a
quarter of the Kepler term and the `theta = O(R^-2)` sharp form; the spin bound giving `e < 1`;
the time-law constant `A0^2 = 9K/2`; the Kepler second moments and `T_x - T_y = (5/2) a^2 e^2`;
the mean quadrupole torque components and its vanishing only on the orbit axes; the
quadrupole potential's gradient; `N' = (h x N)/R^2` and `|h x N| = |h|` for `h . N = 0`; the
secular torque nonzero; `a_inf = m1m2/(2|E|)`; `e_inf = 1 - 2d|E|/(m1m2)`; `R^(-C) < R^(-3/2)` for
`C >= 3`; the turning-point rearrangement. The analysis (J1, J2, J5, J6, the integrations, the
averaging) is by hand, written out above; the program does not check it.
