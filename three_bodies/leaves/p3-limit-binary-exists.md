# P3a: a zero-speed escape has a limiting binary

Status: **proved-conditional** (upper bounds under H1 to H5), with the statement corrected in four
places (section 1). The refutation of `R^(-3)` is leading-order only and is not a proof.
Every step is a hand proof. The chemlean file checks identities and constants only. It carries one
named sorry that stands for the hand proof in sections 3 to 5.

## Joins by reading, and sources

- Note 108, section 1 to the start of section 3: **read**. It has the same argument for a constant
  binary energy, with errors `R^(-1-b)`, `b = 1/2` at zero speed. It is not used as a lemma. Here
  the argument is redone without assuming the energy is constant.
- Note 61, first page: **read**. Used only for the shape of the scaling.
- Notes 15, 16, 18, 49, 141: **not read**. The "compact family" of note 15 is replaced below by
  explicit hypotheses H1 to H5, so nothing rests on note 15.
- P1 file (`p1-zero-speed-iff-gap-zero.md`): header read. Its data S0, H, a are not used.
- Chazy asymptotics, any paper: not read. Nothing rests on them.
- J1. Tide bound `|U| <= 2 m3 r/(R-r)^3`. Uses `||Dg|| = 2/|x|^3` for `g = x/|x|^3`
  (eigenvalues of `(I - 3 x^x^T)/|x|^3` are `1,1,-2`). Hand.
- J2. Outer bound `|Z| <= 3K nu r^2/(R-r)^4`. Uses `||D^2 g[v,v]|| <= 6|v|^2/|x|^4`. This is the
  norm of the third derivative of `1/|x|`; a symmetric form has the norm of its polynomial, and
  `|P_3| <= 1`. Hand.
- J3. Conservation of total energy and angular momentum. Textbook.
- J4. Existence: the three-body motion is a classical solution on `[t0, inf)` (no collision).
  This is a hypothesis (H5), not shown.
- No float run is used.

## 1. The statement as given, and the corrections

The statement says: R ~ (9K/2)^(1/3) t^(2/3); elements converge with error `C R^(-3/2)`, or
`R^(-3)` for Kepler-averaged elements; `e_inf < 1`, `spin_inf > 0`.

1. **Right:** the law of R (coefficient checked: `((3/2) sqrt(2K))^(2/3) = (9K/2)^(1/3)`), the
   `R^(-3/2)` error, and `e_inf < 1`.
2. **Not supported, and false at leading order (not proved false):** "the sharper `R^(-3)` for
   Kepler-averaged elements". The leading quadrupole torque has a nonzero Kepler mean of size
   `R^(-3)`, so the averaged elements drift at rate `R^(-3)` in time and the tail sum is of size
   `R^(-3/2)`. Without remainder estimates (section 7, item 1) this refutes the claim only at
   leading order. The theorem here proves the `R^(-3/2)` upper bound and does not prove it is attained. Section 6 shows the mean is nonzero whenever the
   limit outer direction `N` is not an axis of the orbit's second-moment tensor. So `R^(-3/2)` is
   expected to be sharp in general (hand, leading order, unproved). What is `R^(-3)` is only the **oscillating** part (not proved here).
3. **Ill-posed:** `omega_inf` (argument of periapse) exists only when `e_inf > 0`. When `e_inf = 0`
   the limit is circular and `omega` is undefined. Corrected: the Runge-Lenz vector `A` converges,
   and the direction of `A` converges when `A_inf != 0`, with error `<= 2|A - A_inf|/|A_inf|`.
4. **Hypothesis missing:** "inner states in the compact family" is not enough to say what is used.
   Corrected below by H1 to H5. Without a spin bound at `t0`, `e_inf = 1` cannot be excluded:
   `s(t) -> 0` with the right rate is allowed by every other hypothesis. So "the spin bound makes
   `e_inf < 1`" is right, and the spin bound is a **hypothesis on the data at `t0`**, not a
   consequence of the tail.

## 2. Setting and hypotheses

G = 1. Bodies 1, 2 form the inner pair, body 3 is the third. `m = m1 + m2`, `K = m + m3`,
`M_in = m1 m2/m`, `M_out = m m3/K`, `nu = m1 m2/m^2 <= 1/4`. Centre of mass at rest.
`q = x2 - x1`, `u = q'`, `r = |q|`, `Y = x3 - (m1 x1 + m2 x2)/m`, `R = |Y|`, `N = Y/R`,
`h = Y x Y'`, `s = q x u`. Inner energy `eps = |u|^2/2 - m/r`, Runge-Lenz
`A = u x s/m - q/r`, `a = m/(2|eps|)`, `e = |A|`. Total energy `E` (all three bodies) and angular
momentum `L = M_in s + M_out h`, both conserved (J3).

Hypotheses (the zero-speed escape from crossing time `t0`):

- H1. `E < 0`.
- H2. `R(t) >= S0` for all `t >= t0`, `R(t) -> infinity`, `R'(t) -> 0`.
- H3. `r(t0) <= R(t0)/4`.
- H4. `|s(t0)| >= sigma > 0`.
- H5. The motion is a classical solution on `[t0, inf)`.

Constants, all computable from `(m1, m2, m3, E, |L|, sigma)`:

    a_max = m1 m2/|E|
    H     = (|L| + 2 M_in sqrt(m a_max)) / M_out
    c_eps = 10 m3 sqrt(m a_max)          c_s = 19 m3 a_max^2
    c_A   = 38 m3 a_max^(3/2)/sqrt(m)
    S0 >= max{ 16 a_max, (8/3) m3 m/|E|, 8 H^2/K, (4 c_s/(3 sigma sqrt K))^(2/3) }.

## 3. Theorem

Under H1 to H5 and the size of S0 above:

(a) For all `t >= t0`: `r <= 2 a_max <= R/8`, `eps <= -|E|/(2 M_in)`, `|s| <= 2 sqrt(m a_max)`,
`|h| <= H`.

(b) `R' > 0`, and `sqrt(K) R^(-1/2) <= R' <= sqrt(5K/2) R^(-1/2)`.

(c) `R(t) = (9K/2)^(1/3) t^(2/3) (1 + O(t^(-2/3)))`, constants computable from H, a_max, K.

(d) `eps, s, A` have limits `eps_inf, s_inf, A_inf` and for `X` in `{eps, s, A}`

    |X(t) - X_inf| <= c_X (2/(3 sqrt K)) R(t)^(-3/2).

(e) With `a_inf = m/(2|eps_inf|)`, `e_inf = |A_inf|`: `|eps_inf| >= |E|/(2 M_in)`, `|s_inf| >= sigma/2`,

    e_inf^2 = 1 - 2 |eps_inf| |s_inf|^2/m^2 <= 1 - |E| sigma^2/(4 M_in m^2) < 1.

The limit periapse obeys `rho_inf = a_inf(1 - e_inf) = |s_inf|^2/(m(1 + e_inf)) >= sigma^2/(8m)`.
Also `|a - a_inf| <= m |eps - eps_inf| / (2 eps_*^2)` with `eps_* = |E|/(2 M_in)`.

(f) The outer direction converges: `|N(t) - N_inf| <= 2H K^(-1/2) R^(-1/2)`.

## 4. Proof

**Step 1. The two accelerations.** From `q'' = -m q/r^3 + U` with
`U = m3 [g(x3 - x2) - g(x3 - x1)]`, `g(x) = x/|x|^3`. Points of the segment from `x3 - x1` to
`x3 - x2` are at distance `>= R - r` from `x3`. By J1, `|U| <= 2 m3 r/(R-r)^3`. For `r <= R/4`:
`2 (4/3)^3 = 128/27 <= 19/4`, so

    |U| <= (19/4) m3 r/R^3.                                   (4.1)

For the outer motion, `Y'' = -(K/m)[m1 g(Y - d1) + m2 g(Y - d2)]` with `d_i = x_i - c12`,
`m1 d1 + m2 d2 = 0`. Taylor to second order, the first-order terms cancel, and J2 with
`sum m_i |d_i|^2 = (m1 m2/m) r^2` gives `Y'' = -K Y/R^3 + Z`,

    |Z| <= 3K nu r^2/(R-r)^4 <= (64/27) K r^2/R^4   (r <= R/4).     (4.2)

Hence `R'' = -K/R^2 + |h|^2/R^3 + Z.N`, because `|Y'|^2 - R'^2 = |h|^2/R^2`.

**Step 2. Bootstrap for `r <= R/4`, using the energy only.** Exactly,

    M_in eps = E - (M_out/2)|Y'|^2 + m3 (m1/rho1 + m2/rho2) <= E + m3 m/(R - r),

with `rho_i = |x3 - x_i| >= R - r`. Let `T` be the supremum of times such that `r <= R/4` on
`[t0, T]`; `T > t0` by H3 and continuity (if `r(t0) = R(t0)/4` use the strict improvement below).
On `[t0, T]`: `m3 m/(R-r) <= (4/3) m3 m/R <= |E|/2` since `R >= S0 >= (8/3) m3 m/|E|`
(checked in the chem file as `energy_step_keeps_the_binary_bound`). So
`M_in eps <= E/2`, that is `eps <= -|E|/(2 M_in) < 0`. Then `a = m/(2|eps|) <= m M_in/|E| = a_max`,
`r <= a(1 + e) <= 2 a_max <= S0/8 <= R/8`. This beats `R/4`, so `T = infinity` by continuity.
This gives `eps` and `r` in (a). Next, `|s|^2 <= r^2 |u|^2 = 2 r^2 (eps + m/r) <= 2 m r <= 4 m a_max`.
Then `M_out |h| <= |L| + M_in |s|` gives `|h| <= H`.

**Step 3. The radial law, (b) and (c).** By (4.2) and `r <= 2 a_max`, `R >= S0`:

    |R'' + K/R^2| <= H^2/R^3 + (256/27) K a_max^2/R^4 <= K/(4R^2),

because `R >= 8H^2/K` gives `H^2/R^3 <= K/(8R^2)`, and `R >= 16 a_max` gives
`(256/27) K a_max^2/R^4 <= K/(27 R^2) <= K/(8R^2)`. So `-5K/(4R^2) <= R'' <= -3K/(4R^2) < 0`.
Thus `R'` strictly decreases and tends to `0` (H2), so `R' > 0`. As `R` increases, write
`R'^2/2 = -integral_R^inf R'' d rho`, which lies between `3K/(4R)` and `5K/(4R)`. That gives (b)
(`R'^2 >= 3K/(2R) >= K/R`).

For (c): `R'^2 = 2K/R + theta`, `|theta| <= b/R^2` with `b` computable from the display above. Then
`d(R^(3/2))/dt = (3/2) sqrt(R) R' = (3/2) sqrt(2K) (1 + O(1/R))`. Integrate, using `R ~ t^(2/3)`
a posteriori (first with `R >= c t^(2/3)` from (b)). The integral of the error is `O(t^(1/3))`.
So `R^(3/2) = (3/2) sqrt(2K) t (1 + O(t^(-2/3)))`, i.e. `R = (9K/2)^(1/3) t^(2/3) (1 + O(t^(-2/3)))`.

**Step 4. Rates of the elements, (d).** By (4.1) and `r|u| <= sqrt(2 m r) <= 2 sqrt(m a_max)`:

    |eps'| = |u.U| <= (19/4) m3 r|u|/R^3 <= c_eps R^(-3)  (c_eps = 10 m3 sqrt(m a_max) covers 9.5),
    |s'|   = |q x U| <= r|U| <= (19/4) m3 r^2/R^3 <= c_s R^(-3),
    |A'|   = |U x s + u x s'|/m <= c_A R^(-3).

The identity `A' = (U x s + u x s')/m` is exact: the Kepler part cancels (checked at rational states:
`runge_lenz_derivative_has_only_the_tide_terms`). Now by (b)

    integral_t^inf R^(-3) dt = integral_R^inf rho^(-3)/R' d rho <= K^(-1/2) integral rho^(-5/2) d rho
                            = (2/(3 sqrt K)) R^(-3/2).

So each of `eps, s, A` is Cauchy and obeys (d).

**Step 5. The limit binary, (e) and (f).** For `s`: `|s(t) - s(t0)| <= c_s (2/(3 sqrt K)) S0^(-3/2)
<= sigma/2` by the last term in `S0`. With H4, `|s| >= sigma/2` for all `t`, so `|s_inf| >= sigma/2`.
Also `eps_inf <= -|E|/(2 M_in)`. The identity `|A|^2 = 1 + 2 eps |s|^2/m^2` is algebraic (checked:
`eccentricity_identity_...`), so it passes to the limit, and with the two bounds gives (e). Since
`|s_inf|^2 = m a_inf (1 - e_inf^2)`, `rho_inf = |s_inf|^2/(m(1 + e_inf)) >= sigma^2/(8m)`, using
`e_inf < 1`. For (f): `|N'| = |h|/R^2 <= H/R^2` and
`integral_t^inf R^(-2) dt <= K^(-1/2) integral rho^(-3/2) d rho = 2 K^(-1/2) R^(-1/2)`. QED.

## 5. What this does for P3

The whole tail is a fixed Kepler ellipse `(a_inf, e_inf, A_inf, s_inf)` plus an error
`<= c_X (2/(3 sqrt K)) R^(-3/2)`. The limit periapse is bounded below by `sigma^2/(8m)`. The floor
question for the tail becomes: is `rho_inf` above the floor `d`, and is the explicit error below
`rho_inf - d` at the first time it matters. The error can be made as small as wanted by raising `S0`
(the constants do not depend on `S0`). If `rho_inf = d` exactly, the sign of the next-order term is
needed; this lemma does not give it.

Consistency with note 108: the tail sum `integral R^(-3) dt` converges. Note 108 concerns unbounded
**returns**, where `R` returns to `S` infinitely often and the sum diverges. Nothing here conflicts.

## 6. Why the `R^(-3)` claim for averaged elements is false

Take the quadrupole part of the tide, `U ~ (m3/R^3)(3 (q.N) N - q)`. Then `q x U = 3 (m3/R^3)(q.N)(q x N)`.
Its mean over the Kepler orbit is `3 (m3/R^3) (T N) x N`, where `T = <q q^T>`. In orbit axes
(`x` along periapse), `T = diag(a^2(1+4e^2)/2, a^2(1-e^2)/2, 0)`. This is checked exactly in the
chem file (`kepler_second_moments_are_the_stated_ones`). For `N = (n1, 0, n3)` the y-component of
`(T N) x N` is `-T_x n1 n3`, nonzero if `n1 n3 != 0` (checked: `the_secular_torque_is_not_zero...`).
The correction `N - N_inf = O(R^(-1/2))` changes this by a relative `O(R^(-1/2))` only. So the
averaged spin changes at a rate `~ c R^(-3)` and the tail sum is `~ c' R^(-3/2)`: not `R^(-3)`.
This is a leading-order argument. The remainders (octupole, `r^3/R^4`) are not carried.

## 7. Remaining and named

Everything above is proved by hand under H1 to H5 given J1, J2. Not shown:

1. Remainders in section 6 (needed to say `R^(-3/2)` is *attained*, hence to call the `R^(-3)`
   claim false rather than unsupported; not needed for the theorem).
2. The oscillating part is `O(R^(-3))`: not claimed.
3. Explicit `O` constants in (c): computable from the display in Step 3, not written out.
4. H3 and H4 for a given orbit. They come from the certificate at `t0` (P1), not from this lemma.
5. The positive-speed case `R' -> v > 0` (error `R^(-2)`): not treated.
6. The case `rho_inf = d`: needs a next-order term; open here.

The chem file lists this as one sorry: `p3_limit_binary_exists`.
