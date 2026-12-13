# b4-f-foundations-limit-binary-and-asymptotics

Serves the F and Q/P interfaces of [LEAF_B.md](../../../LEAF_B.md): the P3 limit binary, the P3
strict clearance, and node R's parabolic asymptotics. Covers inventory residuals
`f-foundations-r42` (P3 limit binary), `f-foundations-r43` (strict limit clearance) and
`f-foundations-r46` (parabolic asymptotics) of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 1. Program:
[b4-f-foundations-limit-binary-and-asymptotics.chem.py](b4-f-foundations-limit-binary-and-asymptotics.chem.py).

**Status: proved-conditional.** Parts (a) and (c) are proved by hand from the hypotheses H1 to H5,
with the analytic hand joins J1 to J3, the osculating-element join J5, the textbook existence input
H5, and the finite-prefix interface `H_prefix`. Four things are new here. First, the element error is
`R^(-3/2)`, never `R^(-3)`: the derivative is `R^(-3)`, the integrated element error is `R^(-3/2)`,
and `R^(-3)` as an *upper bound* is not available (one integration in the radial clock costs a half
power). Second, in the zero-speed setting `H_conv` is a *consequence* of the limit-binary theorem,
and `H_R` reduces to eventual monotonicity plus the prefix. Third, **Theorem D** settles the
`rho_inf < d` face: under H1 to H5, `liminf_{t -> infinity} r(t) = rho_inf` exactly, by proving the
recurrence of the osculating periapse (hand join J6). So the inner gap fails to clear `d` whenever
`rho_inf < d`, and clearance holds exactly when `rho_inf > d` (with the equality face open). Fourth,
the three-dimensional Runge-Lenz, Lagrange and dot-`q` identities (join J4) are now machine-checked,
not just asserted. The **equality** `rho_inf = d` stays open; the two named `sorry`s are the textbook
existence input H5 and the external prefix `H_prefix`, down from six in the earlier version.

`strict_closed = false`: J1 to J3, J5 and J6 are hand analysis no program checks, H5 is a textbook
input, `H_prefix` is a separate leaf, and the equality case is outside the proved claim.

## 0. The claim, and what is corrected

The lemma has three parts.

- **(a) Limit binary.** From a zero-speed departure the inner pair converges to a Kepler orbit. The
  element limits `eps_inf, s_inf, A_inf, N_inf, h_inf` exist, and the element and periapse errors
  are `O(R^(-3/2))`.
- **(b) Strict limit clearance.** If the limit periapse exceeds `d` (`rho_inf > d`), the true tail
  of the inner pair stays above `d` after a computable tail time; the other two gaps stay above `d`
  once the outer body is far enough. The equality `rho_inf = d` is open.
- **(c) Parabolic asymptotics.** For zero-speed escape the time law
  `R ~ (9K/2)^(1/3) t^(2/3)`, the limit binary, and the `R^(-3/2)` rate all hold. They do not
  extend to positive-speed escape: there `R ~ v_inf t` and the element rate is `R^(-2)`.

Corrections to the statements as they were posed:

1. **`R^(-3)` is dead as an element rate.** The old claim gave element errors `R^(-3)`. The proved
   error is `C R^(-3/2)`. What is `R^(-3)` is the *time derivative* `eps', s', A'`; the tail integral
   of `R^(-3)` is `R^(-3/2)` (checked), and `R^(-3/2)` is a *larger* bound than `R^(-3)`, so the
   derivative bound cannot give the old one (checked). The leading quadrupole torque has a nonzero
   Kepler mean of size `R^(-3)` whenever the outer direction is not an axis of the orbit's
   second-moment tensor (checked), so the averaged elements drift at `R^(-3)` in time and `R^(-3/2)`
   in the tail. What the leading argument does *not* give is a lower bound; see section 4.
2. **The argument of periapse need not converge.** When `e_inf = 0` the Runge-Lenz vector tends to
   zero and its direction has no limit. The correct statement is that `A` converges, and its
   direction converges when `e_inf > 0`.
3. **`H_conv` and `H_R` are not independent in the zero-speed setting.** Part (a) gives the `K/t`
   periapse rate with `a_hi = a_max`, and `R` is eventually increasing, so the only genuinely
   separate clearance input is the finite-prefix floor `H_prefix` (section 3).
4. **`rho_inf < d` is settled, not open (new).** Theorem D gives `liminf_{t->infinity} r(t) =
   rho_inf` under H1 to H5, so the inner gap dips below `d` whenever `rho_inf < d`. The previous
   version left this "plausible but not proved"; the missing step was the recurrence of the
   osculating periapse, now hand join J6.
5. **The equality `rho_inf = d` is not decided.** Theorem D gives `liminf r = d` there, so the gap
   approaches `d`; whether it stays `> d` (grazing clearance) or dips below is the sign of the
   next-order term, which is P2's equality problem (section 3).

## 1. Setting, hypotheses and constants

`G = 1`. Bodies 1 and 2 form the inner pair; body 3 is the outer body. Centre of mass at rest.

    m = m1 + m2,  K = m + m3,  M_in = m1 m2/m,  M_out = m m3/K,  nu = m1 m2/m^2 <= 1/4,
    q = x2 - x1,  u = q',  r = |q|,  Y = x3 - (m1 x1 + m2 x2)/m,  R = |Y|,  N = Y/R,
    V = Y',  h = Y x V,  s = q x u,
    eps = |u|^2/2 - m/r,  A = u x s/m - q/r,  e = |A|,
    a = m/(2|eps|),  p = |s|^2/m = a(1 - e^2),  rho = a (1 - e),
    E = M_in eps + (M_out/2)|V|^2 - m3 (m1/rho1 + m2/rho2),  L = M_in s + M_out h  (both conserved).

Hypotheses of the zero-speed departure from the crossing time `t0`:

- **H1.** `E < 0`.
- **H2.** `R(t) >= S0` for all `t >= t0`, `R(t) -> infinity`, `R'(t) -> 0`.
- **H3.** `r(t0) <= R(t0)/4`.
- **H4.** `|s(t0)| >= sigma > 0`.
- **H5.** The motion is a classical solution on `[t0, infinity)` (no collision; standard
  continuation under a positive distance floor).

Constants, all computable from `(m1, m2, m3, E, |L|, sigma)`:

    a_max = m1 m2/|E|,
    H     = (|L| + 2 M_in sqrt(m a_max)) / M_out,
    c_eps = 10 m3 sqrt(m a_max),   c_s = 19 m3 a_max^2,   c_A = 38 m3 a_max^(3/2)/sqrt(m),
    c2    = H^2 + (512/81) K a_max^2,
    S0 >= max{ 1, 16 a_max, (8/3) m3 m/|E|, 8 H^2/K, 2 c2/K, (4 c_s/(3 sigma sqrt K))^(2/3) }.

## 2. Part (a): the limit binary

**Theorem A.** Under H1 to H5 and the displayed size of `S0`, for all `t >= t0`:

(i) `r <= 2 a_max <= R/8`, `eps <= -|E|/(2 M_in)`, `|s| <= 2 sqrt(m a_max)`, `|h| <= H`;
(ii) `R' > 0` and `sqrt(K) R^(-1/2) <= R' <= sqrt(5K/2) R^(-1/2)`;
(iii) `R(t) = (9K/2)^(1/3) t^(2/3) (1 + O(t^(-2/3)))`;
(iv) `eps, s, A` converge, and for `X` in `{eps, s, A}`,
`|X(t) - X_inf| <= c_X (2/(3 sqrt K)) R(t)^(-3/2)`;
(v) `|eps_inf| >= |E|/(2 M_in)`, `|s_inf| >= sigma/2`,
`e_inf^2 = 1 - 2|eps_inf||s_inf|^2/m^2 < 1`, and
`rho_inf = a_inf(1 - e_inf) = |s_inf|^2/(m(1 + e_inf)) >= sigma^2/(8m)`;
(vi) `|N - N_inf| <= 2 H K^(-1/2) R^(-1/2)`, and `h` converges with
`|h - h_inf| <= (M_in/M_out) c_s (2/(3 sqrt K)) R^(-3/2)`.

Moreover `|rho(t) - rho_inf| <= C_rho R^(-3/2)` with
`C_rho = (1 - e_inf) (2 m M_in^2/|E|^2) c_eps + a_max c_A`, times `(2/(3 sqrt K))`.

All quantities `a_inf, e_inf, rho_inf` are limits under H1 to H5; their algebraic status is not
claimed off the equality (see [b4-a-admission-p3-limit-binary](b4-a-admission-p3-limit-binary.md)).

### Proof

**Step 1. The two accelerations (hand join J1).** Write `F(x) = x/|x|^3`. Its derivative has
eigenvalues `1, 1, -2` over `|x|^3` in the directions across, across, along `x`, so
`||DF(x)|| = 2/|x|^3`; and `||D^2 F(x)|| <= 6/|x|^4`, the sharp constant of the third derivative of
`1/|x|` (a symmetric trilinear form, `15 n_i n_j n_k - 3(...)`, whose norm is `6` at `x/|x|`). The
inner equation is `q'' = -m q/r^3 + U` with `U = m3 [F(x3 - x2) - F(x3 - x1)]`, the two arguments
differing by `q` and staying at distance `>= R - r`. For `r <= R/4`, `2 (4/3)^3 = 128/27 <= 19/4`, so

    |U| <= 2 m3 r/(R-r)^3 <= (19/4) m3 r/R^3.

The outer equation, expanding `F` about `Y` to second order, has the dipole term cancel
(`m1 (m2/m) - m2 (m1/m) = 0`), and `Y'' = -K Y/R^3 + Z` with `|Z| <= 3 K nu r^2/(R-r)^4 <=
(64/27) K r^2/R^4`. Since `Y = R N`, `|V|^2 = R'^2 + |h|^2/R^2` and `N' = h x N/R^2`, so
`|N'| = |h|/R^2` and `R'' = -K/R^2 + |h|^2/R^3 + Z.N`.

**Step 2. Bootstrap to all time, using the energy only.** The Jacobi split is exact:
`M_in eps = E - (M_out/2)|V|^2 + m3 (m1/rho1 + m2/rho2)`, with `rho_i = |x3 - x_i| >= R - r`. On the
maximal interval on which `r <= R/4`, `R - r >= 3R/4`, so `m3 m/(R-r) <= (4/3) m3 m/R <= |E|/2` by
`R >= S0 >= (8/3) m3 m/|E|` (checked). Dropping `-(M_out/2)|V|^2 <= 0`,
`M_in eps <= E + |E|/2 = -|E|/2`, so `eps <= -|E|/(2 M_in) < 0`. Then `a <= a_max` and
`r <= a(1+e) <= 2a_max <= R/8`, which beats `R/4`, so the interval is `[t0, infinity)`. This gives
the `eps` and `r` bounds of (i). Next `|s|^2 <= r^2 |u|^2 = 2 r^2 (eps + m/r) <= 2 m r <= 4 m a_max`,
and `M_out |h| <= |L| + M_in |s|` gives `|h| <= H`.

**Step 3. The radial law and the time law.** By Step 1 and `r <= 2 a_max`, `R >= S0`:
`|R'' + K/R^2| <= H^2/R^3 + (256/27) K a_max^2/R^4 <= K/(4 R^2)`, since `R >= 8 H^2/K` and
`R >= 16 a_max` (checked). Hence `-5K/(4R^2) <= R'' <= -3K/(4R^2) < 0`, so `R'` strictly decreases;
with `R' -> 0` we get `R' > 0`. With `R` as the clock and `v(R) = R'`,
`v^2(R) = - integral_R^infinity 2 R'' dzeta`, so `3K/(2R) <= v^2 <= 5K/(2R)`. For the time law put
`g = R^(3/2)` and `A0 = (3/2) sqrt(2K)`: then `g' = (3/2) sqrt(R v^2) = (3/2) sqrt(2K + R theta)` with
`|theta| <= c2/R^2` and `|R theta| <= K/2` (hand join J2), so `|g' - A0| <= A0/4`. Thus
`g(t) = A0 t + O(t^(1/3))` and `R = (A0 t)^(2/3)(1 + O(t^(-2/3))) = (9K/2)^(1/3) t^(2/3)
(1 + O(t^(-2/3)))` (checked constant). This is (ii), (iii).

**Step 4. The element rates.** The Runge-Lenz derivative is exact (checked at rational states):

    A' = (U x s + u x s')/m,   s' = q x U,

the Kepler part cancelling. From Step 1 and `r |u| <= sqrt(2 m r) <= 2 sqrt(m a_max)`:

    |eps'| = |u.U|      <= c_eps R^(-3),
    |s'|   = |q x U|    <= c_s   R^(-3),
    |A'|                <= c_A   R^(-3).

By (ii), `dt = dR/R' <= K^(-1/2) R^(1/2) dR`, so
`integral_t^infinity R^(-3) dt <= K^(-1/2) integral_R^infinity zeta^(-5/2) d zeta
= (2/(3 sqrt K)) R^(-3/2)` (checked). Each of `eps, s, A` is Cauchy and the displayed bound is (iv).
The derivative rate is `R^(-3)`; the element rate is its integral, `R^(-3/2)`.

**Step 5. The limit binary.** For `s`, the drift over `[t0, infinity)` is at most
`c_s (2/(3 sqrt K)) S0^(-3/2) <= sigma/2` by the last term in `S0`. With H4, `|s| >= sigma/2` for all
`t`, so `|s_inf| >= sigma/2`, and `eps_inf <= -|E|/(2 M_in)`. The exact identity
`e^2 = |A|^2 = 1 + 2 eps |s|^2/m^2` (checked, also in `R^3`) passes to the limit:
`e_inf^2 = 1 - 2 |eps_inf| |s_inf|^2 / m^2 < 1`. Since `|s_inf|^2 = m a_inf (1 - e_inf^2) =
m rho_inf (1 + e_inf)`, `rho_inf >= sigma^2/(8m)`. This is (v).

**Step 6. `N` and `h`.** `|N'| = |h|/R^2 <= H/R^2` and
`integral_t^infinity R^(-2) dt <= K^(-1/2) integral_R^infinity zeta^(-3/2) d zeta = 2 K^(-1/2) R^(-1/2)`,
so `N` converges at that rate. `L = M_in s + M_out h` is conserved and `s` converges, so `h`
converges, with the stated `R^(-3/2)` error. This is (vi).

**Step 7. The periapse rate.** Differentiating `a(1-e)`: `|a - a_inf| =
m |eps - eps_inf|/(2|eps eps_inf|) <= (2 m M_in^2/|E|^2)|eps - eps_inf|` and `|e - e_inf| <=
|A - A_inf|`, so `|rho - rho_inf| <= (1 - e_inf)|a - a_inf| + a_inf|e - e_inf| <= C_rho R^(-3/2)`
with `C_rho` as displayed. QED

### The `R^(-3)` correction, checked

The leading quadrupole tide is `U_2 = (m3/R^3)(3(q.N)N - q)`, so
`s' = q x U_2 = (3m3/R^3)(q.N)(q x N)`. Its Kepler mean is `(3m3/R^3)(T N) x N` with
`T = <q q^T> = diag(Tx, Ty, 0)`, `Tx = a^2(1+4e^2)/2`, `Ty = a^2(1-e^2)/2`. For `N = (n1, 0, n3)`
the `y` component of `(T N) x N` is `-Tx n1 n3`, nonzero when `n1 n3 != 0` and `Tx > 0`. So the
averaged spin changes at rate `~c R^(-3)` and the tail change is `~c' R^(-3/2)`: the `R^(-3)` element
claim is unsupported, and (since `R^(-3/2) > R^(-3)` for `R > 1`, checked) it is a genuinely weaker
statement at the level of upper bounds. See section 4 for the exact obstruction to a refutation.

## 3. Part (b): strict clearance, and the exact limit-periapse identity

**The clearance input, corrected.** Let `rho(t) = a(t)(1 - e(t))` be the osculating periapse.

- **H_conv.** There are `rho_inf`, `a_hi >= 0`, `K >= 0`, `T0 >= t0` such that for all `t >= T0`
  the pair is bound (`a > 0`, `0 <= e < 1`), `a(t) <= a_hi`, and `|rho(t) - rho_inf| <= K/t`.
- **H_R.** `R(t) >= S0` for all `t >= t0`, with `S0 >= d + 2 a_hi`.
- **H_prefix.** The floor `min gap > d` on `[0, T_tail]` is certified by
  [p1-certified-prefix](p1-certified-prefix.md).

**Theorem B (strict clearance).** Let `d > 0` and `0 < delta <= rho_inf - d`. Put
`T_tail = max(T0, 2K/delta, 1)`. Under H_conv, H_R and H_prefix, every gap exceeds `d` for all
`t >= 0`. In particular, if `rho_inf > d`, the inner tail clears `d`.

*Proof.* The bound pair has osculating Kepler elements at every time (join J5), so with the
osculating true anomaly `f`, `r (1 + e cos f) = a (1 - e^2)`, `-1 <= cos f <= 1`, `0 <= e < 1`.
Dividing, `r = rho (1+e)/(1 + e cos f)`, and since `1 + e cos f <= 1 + e` and `1 + e cos f >= 1 - e > 0`,
we get `r >= rho` and `r <= a(1+e) < 2a` (checked). For `t >= T_tail`, `K/t <= delta/2`, so
`rho(t) >= rho_inf - K/t >= rho_inf - delta/2 >= d + delta/2 > d` (checked), hence `r(t) > d`. For
the two outer gaps, the vector triangle inequality gives `|x3 - xi| >= R - |xi - c| >= R - r >
S0 - 2 a_hi >= d` (checked). So all three gaps exceed `d` on `[T_tail, infinity)`; H_prefix covers
`[0, T_tail]`. QED

**Theorem D (the limit periapse is the liminf of the distance; new).** Under H1 to H5,

    liminf_{t -> infinity} r(t) = rho_inf.

*Proof.* With the osculating elements (join J5), `r = p/(1 + e cos f)`, `p = |s|^2/m = a(1-e^2)`.
First, `1 + e cos f <= 1 + e` gives `r >= p/(1+e) = a(1-e) = rho`, and `rho = a(1-e) -> a_inf(1-e_inf)
= rho_inf`, so `liminf r >= rho_inf`. For the reverse, two cases.

- `e_inf = 0`. Then `e -> 0` and `p -> p_inf = a_inf(1-e_inf) = rho_inf`, so
  `r = p/(1+e cos f) -> p_inf = rho_inf` directly (the denominator lies in `[1-e, 1+e] -> 1`).
- `e_inf > 0`. Then `e(t) >= e_inf/2` for `t >= T1`, so `A(t) != 0` and the periapse direction
  `e_hat = A/|A|` is defined and smooth. Let `f` be the angle from `e_hat` to `q/r` in the
  osculating plane (join J6). Differentiating the identity `q = r(cos f e_hat + sin f e_perp)` and
  crossing with `q` gives `|s| = r^2 f' + r^2 W`, where `W` collects the rotation of the frame;
  `|W| <= 2|e_hat'| + |Omega'|`, with `Omega = s/|s|`. Now `|e_hat'| <= 2|A'|/|A| <= 4 c_A R^(-3)/e_inf`
  and `|Omega'| <= 2|s'|/|s| <= 4 c_s R^(-3)/sigma`, so `|W| <= (8 c_A/e_inf + 4 c_s/sigma) R^(-3)
  -> 0`. And `|s|/r^2 >= (sigma/2)/(2 a_max)^2 = sigma/(8 a_max^2) > 0` by Step 5 and (i) (checked).
  Hence `f' >= sigma/(8 a_max^2) - o(1) > 0` for `t` large. So `f` is continuous, strictly
  increasing, and unbounded, hence assumes every residue mod `2pi`; pick `t_n -> infinity` with
  `f(t_n) ≡ 0`. There `cos f = 1`, so `r(t_n) = p/(1+e) = a(1-e) = rho(t_n) -> rho_inf` (checked).
  Thus `liminf r <= rho_inf`.

The two bounds meet: `liminf r = rho_inf`. QED

**Consequence (the `rho_inf < d` face is settled).** If `rho_inf < d`, then `liminf_{t->infinity} r(t)
= rho_inf < d`, so there are arbitrarily large times with `r(t) < d`: the inner gap does not stay
above `d`, and the clearance verdict is negative. Combined with Theorem B, clearance (all gaps
`> d` eventually) holds exactly when `rho_inf > d`, up to the equality face. This discharges the
"`rho_inf < d` implies an eventual dip" residual of r43 and supplies the substance of join J7 of
[b4-f-foundations-threshold-equality-interface](b4-f-foundations-threshold-equality-interface.md)
(the recurrence of the apse), which that leaf left as a reading join. When `e_inf > 0` the passages
`f(t_n) = 0` occur at least once per inner revolution and there `r = rho`; since the elements drift
only at `O(R^(-3))` while the osculating distance has a quadratic minimum at `f = 0`, a strict local
minimum of `r` lies near each passage, and Lemma 1 of that leaf (at a local minimum of `r`, `r = rho`)
is the apse-time form of the same osculating identity.

**`H_conv` is a consequence in the zero-speed setting.** Theorem A gives `a <= a_max =: a_hi` and
`|rho - rho_inf| <= C_rho R^(-3/2)`. By (iii), `R^(3/2) >= (3/8) A0 t` for `t >= T0 = max(t0, 2t1)`,
so `|rho - rho_inf| <= K_conv/t` with `K_conv = 8 C_rho/(3 A0)`. Thus H_conv holds with these
constants, and the pair is bound because `eps < 0` and `|s| >= sigma/2 > 0` give `e < 1`.

**`H_R` reduces to eventual monotonicity plus the prefix.** By Step 3, once `R >= S` the derivative
`R'` is strictly decreasing and `R' > 0`, so `R` is eventually increasing. Replacing `S0` by
`S0' = max(S0, d + 2 a_max, S)` and taking `T_R` with `R >= S0'` for all `t >= T_R`, we get H_R on
the tail. The finite interval `[t0, T_R]` is covered by H_prefix once
`T_tail >= max(T0, 2K_conv/delta, T_R)`. For a *finite* certificate one must bound `T_R` explicitly;
that is the P1 prefix computation, not part of this implication.

**The equality `rho_inf = d` is open.** Theorem D gives `liminf r = d`, so the gap comes down to `d`
and the question is whether it ever goes strictly below. The bound `r >= rho` gives only
`r >= d - K/t`; the true sign of `rho(t) - d` is the sign of the next-order term, which is not
computed here. It is the P2 equality problem (`p2-equality-is-stable-manifold`,
`p3-limit-periapse-equality`), taken up in
[b4-a-admission-p3-limit-clearance-total](b4-a-admission-p3-limit-clearance-total.md), which computes
a leading `R^(-3)` coefficient `G` for the periapse gap and leaves the degenerate `G = 0` case open;
this leaf neither uses nor reproves that analysis.

**Interface.** Part (b) takes `rho_inf` as a limit and a `delta > 0`. The strict verdicts do not
decide `rho_inf > d` or `rho_inf < d`; that is the limit-element test of
[b4-a-admission-p3-limit-binary](b4-a-admission-p3-limit-binary.md). If the enclosure of `rho_inf`
straddles `d`, no `delta` exists and part (b) gives nothing (the equality face).

## 4. Part (c): parabolic asymptotics, and the positive-speed contrast

**Theorem C.** Under H1 to H5, the zero-speed departure satisfies the time law (iii), has the
limit binary of Theorem A, and every element and the periapse converge at rate `O(R^(-3/2))`. The
analytic hand joins are J1 to J3 and J5, J6. This is the content of Theorem A; part (c) records that
the *parabolic* time law and the `R^(-3/2)` rate belong to the zero-speed case.

**Positive-speed contrast (remark, proved in outline).** Suppose instead `R'(t) -> v_inf > 0` and
`R -> infinity` for a bound inner pair. Then `R'' = -K/R^2 + O(R^(-3)) -> 0` and `R'' < 0`
eventually, so `R'` decreases to `v_inf`; hence `R/t -> v_inf` and `R` is squeezed between
`(v_inf/2) t` and `b t`. For every constant `C`, eventually `R > C t^(2/3)` (checked), so the
parabolic law fails. The element derivative bounds are unchanged, but with `R >= (v_inf/2) t`,
`integral_t^infinity R^(-3) dt = O(t^(-2)) = O(R^(-2))` (checked), so the element rate improves to
`R^(-2)`. The limit binary still exists (same Step 2 and Step 5 with `R >= c t`). This leaf does not
claim a theorem for positive-speed departures; the remark fixes exactly what fails.

**The `R^(-3)` refutation, and its exact obstruction.** The derivatives are `O(R^(-3))` and the
element error is the tail integral, `O(R^(-3/2))`; `R^(-3/2)` is a larger bound than `R^(-3)`, so no
proof at this order can produce the old rate. To *refute* "the element error is `O(R^(-3))`"
rigorously one must lower-bound the tail integral: with `s' = bar{s}' + tilde{s}'` splitting into the
Kepler-mean torque (`~(T N) x N`, size `R^(-3)`, nonzero, checked) and a zero-mean oscillation, the
tail integral of the mean is `~ c R^(-3/2)`, but the accumulated oscillation is itself only bounded
by `O(R^(-3))` from these estimates -- the same order as the claim. Separating them needs the
oscillatory remainder of the averaged torque to be shown `o(R^(-3))`, a beyond-leading-order
averaging theorem not available here. So the honest statement is: the proved upper bound is
`C R^(-3/2)`; the `R^(-3)` rate is unsupported and false at leading order; a full refutation (and the
matching lower bound, i.e. sharpness of `R^(-3/2)`) is open.

## 5. Joins made by reading, and hand joins

- **J1 (tidal and quadrupole Taylor bounds; hand).** `||DF|| = 2/|x|^3` (eigenvalues `1,1,-2`) and
  `||D^2 F|| <= 6/|x|^4` (sharp `6` for the third derivative of `1/|x|`), giving `|U| <=
  (19/4) m3 r/R^3`, `|Z| <= (64/27) K r^2/R^4`, `|Phi| <= 8 m m3 a^2/R^3`, and the dipole
  cancellation. Hand proof in section 2, Step 1. Not read in any source; the sharp-constant `6`
  is also the subject of the reduced leaf `r2-g10-textbook-taylor-remainder-force`.
- **J2 (integration in the radial clock; hand).** `v^2 = 2K/R + theta`, `|theta| <= c2/R^2`, the
  tail integrals `integral R^(-3) dt <= (2/(3 sqrt K)) R^(-3/2)` and `integral R^(-2) dt <=
  2 K^(-1/2) R^(-1/2)`, the `O(t^(1/3))` error integral. Hand proof in sections 2 and 3.
- **J3 (the limiting spin does not vanish; hand).** For `r` in `[d, a]`, `r'' = s^2/r^3 - m/r^2 +
  q.U/r <= s^2/d^3 - m/a^2 + |U|`. If `s_inf^2 < m d^3/a^2` then eventually `r'' <= -c < 0`, so `r`
  becomes negative, contradicting `r >= d > 0`. Hence `s_inf^2 >= m d^3/a^2 > 0` and `e_inf < 1`
  (the floor-`d` route, independent of H4, used by [r1-parabolic-asymptotics](r1-parabolic-asymptotics.md)).
- **J4 (Runge-Lenz and Lagrange in space).** `|A|^2 = 1 + 2 eps |s|^2/m^2`, `A.q = |s|^2/m - r`,
  `|s|^2 + (q.u)^2 = r^2|u|^2` hold as vector identities in `R^3`; the program checks them. `omega`
  is replaced by the direction of `A`. This join is now machine-checked, not read.
- **J5 (osculating elements; read join).** At every time the bound pair has osculating Kepler
  elements of its relative two-body problem, with total mass `m`, and
  `r = p/(1 + e cos f)`, `p = a(1-e^2) = |s|^2/m`, `rho = a(1-e)`. Standard two-body facts with
  instantaneous data; read join, no program check.
- **J6 (the osculating anomaly advances; hand, new).** `f' = |s|/r^2 - W` with `|W| <=
  2|A'|/|A| + 2|s'|/|s| = O(R^(-3))` when `e_inf > 0`. Hand proof in section 3; it makes Theorem D
  rigorous and supplies the periapse recurrence that the reading join J7 of the threshold-equality
  leaf needs. No program check.
- **H5 (global existence; textbook input).** Under H3 and the positive floor, the motion is a
  classical solution on `[t0, infinity)`. Textbook continuation; named `sorry` in the program.
- **H_prefix (the finite-prefix floor; external).** From `p1-certified-prefix`. Named `sorry`.
- **Conservation.** `E` and `L` are conserved (textbook; the program checks the Jacobi splits but
  not conservation).

## 6. Sources and read status

- [p3-limit-binary-exists](p3-limit-binary-exists.md): **read in full** (sections 1 to 7). Its one
  `sorry` stands for its hand proof; here that proof is restated and split into J1 to J5. Its
  note-108 and note-61 remarks were read in that file only.
- [p3-strict-limit-clearance](p3-strict-limit-clearance.md): **read in full**. Its four `sorry`s are
  `H_conv`, `H_R`, the vector triangle, and `H_prefix`; here `H_conv` and `H_R` are discharged by
  Theorem A plus the prefix, and the triangle is proved, leaving `H_prefix`.
- [r1-parabolic-asymptotics](r1-parabolic-asymptotics.md): **read in full**. Its four hand joins
  J1 to J4 are adopted with the same meaning; it is the source of the floor-`d` route to
  `s_inf != 0` (J3) and of the positive-speed caveat.
- [b4-f-foundations-threshold-equality-interface](b4-f-foundations-threshold-equality-interface.md):
  **read** sections 0 to 1.6. Its Lemma 1 and join J7 (apse recurrence) are supplied in substance
  here by Theorem D / J6; the strict-local-minimum refinement is the `O(R^(-3))` perturbation
  described in section 3. Nothing else here rests on it.
- [b4-a-admission-p3-limit-binary](b4-a-admission-p3-limit-binary.md): **read** sections 0 to 1 and
  the join list. Used for the interface (the algebraic comparison `rho_inf` vs `d` under H1 to H5).
- [b4-a-admission-p3-limit-clearance-total](b4-a-admission-p3-limit-clearance-total.md): **read**
  header and section 0. It supersedes the *total* P3 clearance verdict and states the same
  `R^(-3/2)` correction; this leaf supplies the strict-clearance implication and the limit-periapse
  identity it uses, but does not reprove its equality analysis. Nothing here rests on it.
- Their programs: run here (section 7). `r1` reports 14 theorems and no sorry;
  `p3-limit-binary-exists` reports 1 sorry; `p3-strict-limit-clearance` reports 4.
- Notes 41 and 132: **not read by me**; quoted inside r1, which says it read them. Not used here.
- Chazy, Alekseev, Marchal-Saari, McGehee: **not read**. Named only as the classical location of
  parabolic final motion; nothing rests on them.
- No float run is used as proof. Every number in the program is exact.

## 7. Program, and exact run results

    $ uv run chemlean three_bodies/leaves/b4-f-foundations-limit-binary-and-asymptotics.chem.py
    three_bodies/leaves/b4-f-foundations-limit-binary-and-asymptotics.chem.py: not finished
    (35 theorems; resting 4 on sorry, 28 on assumptions)

    $ uv run chemlean --sorries <same file>
    ... :392: theorem 'the_classical_solution_exists_on_the_tail'
        to show: H5: classical solution on [t0, infinity), textbook continuation
      waiting for it: theorem 'the_limit_binary_exists'
    ... :398: theorem 'the_finite_prefix_floor'
        to show: H_prefix: the finite-prefix floor, from p1-certified-prefix
      waiting for it: theorem 'the_strict_limit_clearance'

`uv run ruff check` and `uv run ruff format --check` pass on the program. Exactly two named `sorry`s
remain, H5 and `H_prefix`; the "resting 4" is those two plus the two assembly theorems that wait on
them. J1 to J3, J5 and J6 are hand proofs in this file, so the program lists no theorem for them and
they are hand joins, not `sorry`s. The 28 "assumptions" are the `given` hypotheses of the scalar
checks, not gaps. The program now also checks: the 3D Runge-Lenz identity, the 3D `A.q` identity, the
3D Lagrange identity (machine-checking J4); the periapse identity `r = rho` at `cos f = 1`; the
latus-rectum `p = |s|^2/m = a(1-e^2)`; the circular-limit identity `a(1-e) = a(1-e^2)`; the anomaly
rate `|s|/r^2 >= sigma/(8 a_max^2)`; and that `R^(-3/2)` is a strictly weaker bound than `R^(-3)`.

## 8. What is not claimed

- No zero-speed departure is constructed for any rational start. P2 (exact equality) is open.
- The equality `rho_inf = d` is not decided. Under it, Theorem D gives `liminf r = d`; whether the
  gap dips below is the next-order (P2) question.
- The `R^(-3)` element rate is not proved; it is dead at leading order. The proved statement is the
  `R^(-3/2)` upper bound, and the matching lower bound (sharpness) is open.
- `H_conv`/`H_R` hold with *some* constants; their explicit rational values and the bound on `T_R`
  depend on the orbit and are the P1 prefix's business.
- No positive-speed theorem is claimed; the positive-speed paragraph is a remark fixing what fails.
- `strict_closed = false`: J1 to J3, J5 and J6 are hand joins, H5 and `H_prefix` are named inputs,
  and the equality case is open.
