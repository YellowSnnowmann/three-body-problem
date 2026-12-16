# P3: the floor at the limiting periapse, rho_inf = d

Status: **proved-conditional**, with the statement corrected in five places (section 1). The decomposition
(section 3) and the sign rule when the leading coefficient is not zero (sections 5 and 6) are hand
proofs. They rest on one named estimate, H_avg, and on the hypotheses of `p3-limit-binary-exists`.
The case where the leading coefficient is zero is **reduced**: the next two coefficients are stated,
not checked, and no example of oscillating signs was found or excluded. The equality `rho_inf = d`
itself is shown to be not certifiable from any finite enclosure (section 8).
Program: `p3-limit-periapse-equality.totum.py`. It checks the orbit average exactly at four rational
samples and the scalar sign lemmas. It lists two `sorry`s (section 10).

## Joins made by reading, and sources

- J1. At a minimum of `r(t)`, `q.u = 0`, so `r` is a root of the radial quadratic of the osculating
  Kepler orbit. It is the smaller root, so `r_min = a(1 - e)` of the osculating orbit at that
  instant. Needs `e_inf > 0` to say "smaller root". Hand (section 3).
- J2. Hypotheses H1 to H5 and conclusions (a) to (f) of `p3-limit-binary-exists` (read, hand proof,
  itself conditional). Nothing is re-proved here.
- J3. H_avg (section 5): the oscillating part of the periapse drift and the octupole and
  `a`-drift parts are of lower order in the tail integral. Not shown.
- J4. The orbit average is by time, with `q = a(cos E - e, g sin E, 0)`, weight `dM`.
  Checked at samples by the program. The general-(e, N) formula is by hand (section 5).
- J5. `R' = sqrt(2K/R) (1 + O(1/R))` and `N - N_inf = O(R^(-1/2))`. From the P3a bounds `-5K/(4R^2)
  <= R'' <= -3K/(4R^2)` (hand there; the exact constant 2K needs one more line, not written).
- Note 101: **read in full.** It bounds the outer binding energy from below, for returning orbits.
  It does not contain a periapse drift for an escape. See correction 2.
- Notes 141, 140, 91: **not read.** (141 grep'd only: its "pole equality" is a spin pole, not this
  equality.) Nothing here rests on them. No paper was read. Kozai and Lidov are named for orientation
  only, and nothing rests on them. The coefficient below was derived and then checked, not quoted.

## 1. The statement as given, and the corrections

The statement asks: show `delta_k = rho_inf - d + sum_{j>=k} c_j`, `c_j = O(R_j^-3)` summable;
find the sign of the tail; prove it is eventually constant and equals the sign of an explicit
coefficient; say what `rho_inf = d` requires.

1. **Index of the passages.** `rho_k` must be the k-th *periapse passage*, that is a strict local
   minimum of `r(t)` of the inner pair. A passage exists once per inner revolution only if `e_inf > 0`.
   For `e_inf = 0`, `omega_inf` is also undefined (P3a, correction 3). So the lemma is posed for
   `e_inf > 0`. The case `e_inf = 0` is not covered (section 9).
2. **Note 101 is not the first-order drift.** `C_* e p^3` in note 101 bounds the outer binding of a
   returning orbit and comes from the octupole forcing, proportional to the mass asymmetry `delta`
   of the inner pair. It is not the leading periapse drift under tide for an escape. That is the
   quadrupole term of section 5, of order `R^-3` per unit time, and its coefficient has no
   dependence on the mass ratio of the pair. The note 101 type term enters at order `R^(-5/2)` in
   the tail (section 9), and only after the first two coefficients vanish.
3. **The decomposition is exact, not an expansion.** `delta_k = rho(t_k) - d` where `rho` is the
   osculating periapse (section 3). `c_j = rho(t_j) - rho(t_{j+1})`. Summability is `sum j^-2`.
4. **"The sign is eventually constant" is true only when the leading coefficient `G` is not zero.**
   When it is zero, the statement is open here (section 9), and no oscillating example is given.
5. **"What equality requires of the rational input"** has a clean answer in terms of the limit
   binary (section 4), and a negative answer in terms of the input (section 8). The equality is one
   real equation on the limit, and no rational condition on the input is equivalent to it.

## 2. Setting

Same as P3a: `q = x2 - x1`, `u = q'`, `s = q x u`, `eps = |u|^2/2 - m/r`,
`A = u x s/m - q/r`, `m = m1 + m2`, `K = m + m3`, outer `Y`, `R = |Y|`, `N = Y/R`,
`h = Y x Y'`. Hypotheses H1 to H5 of P3a hold from `t0`. Limits `eps_inf`, `s_inf`, `A_inf`,
`N_inf`, `h_inf` exist, with `e_inf = |A_inf| > 0`, `a_inf = m/(2|eps_inf|)`.
Osculating `a = m/(2|eps|)`, `e = |A|`, `rho = a(1 - e)`.
Write `e_hat = A_inf/e_inf`, `s_hat = s_inf/|s_inf|`, `y_hat = s_hat x e_hat`, and

    n_x = N_inf . e_hat,        n_y = N_inf . y_hat.

## 3. The exact decomposition (hand)

**Lemma 1.** Let `t_j` be the time of the j-th strict minimum of `r`. Then `r(t_j) = rho(t_j)`.

*Proof.* At a minimum `q.u = r r' = 0`. The osculating orbit through `(q, u)` has the same `r` and
the same `q.u`. For it, `q.u = 0` at an apse, so `r` is `a(1 - e)` or `a(1 + e)`. At a strict local
minimum, `r'' = (|u|^2 - m/r + q.U)/r >= 0`, where `U` is the tide and `|q.U| <= (19/4) m3 r^2/R^3`
(P3a (4.1)). At the apoapse root `|u|^2 - m/r = -m e/r < 0`, of size at least `m e_inf/(2 a_max)`
once `R` is large, so `r'' < 0` there. So the minimum is the periapse root. QED (hand).

So the actual periapse distance is the osculating periapse at the apse time. No gap between "true"
and "osculating" periapse remains. This is the identity that the strict-clearance leaf needed only
as an inequality (`r >= rho`).

**Lemma 2.** `delta_k := rho(t_k) - d = (rho_inf - d) + sum_{j>=k} c_j`, `c_j = rho(t_j) - rho(t_{j+1})`,
`|c_j| <= C R(t_j)^-3`, and `sum_j c_j` converges absolutely.

*Proof.* `rho(t) -> rho_inf` (P3a (d), (e)), so the telescoping sum converges to `rho(t_k) - rho_inf`.
By P3a Step 4, `|eps'|`, `|s'|`, `|A'|` are `<= c R^-3`, and `rho = a(1-e)` is a smooth function
of `(eps, A)` on the compact set that P3a (a), (e) give. So `|rho'| <= C R^-3`. The inner period is
bounded above and below (`a` is between `sigma^2/(8m)` and `a_max`), so `t_{j+1} - t_j <= T_+`
for large `j`, and `|c_j| <= C T_+ R(t_j)^-3`. With `R ~ (9K/2)^(1/3) t^(2/3)` and `t_j >= j T_-`,
`R_j^-3 <= C' j^-2`. QED (hand, given the period bound, which is not written out).

This answers the first request: the form `rho_inf - d + sum c_j` with summable `c_j = O(R_j^-3)`
is right. It does not give a sign. Absolute summability only gives `sum_{j>=k} |c_j| = O(k^-1) =
O(R_k^(-3/2))`, the same order as the secular tail. The sign needs the coefficient.

## 4. What `rho_inf = d` says, exactly

With `eps_inf < 0`, `S = |s_inf|^2`, `e_inf^2 = 1 + 2 eps_inf S/m^2`, `rho_inf = a_inf(1 - e_inf)`:

    S = 2 m rho_inf + 2 eps_inf rho_inf^2.           (4.1)

(Checked: `the_turning_point_equation_at_the_limit_periapse`. It says `|u|^2 = S/r^2` at `r = rho`,
that is `r' = 0`.) The quadratic `eps r^2 + m r - S/2 = 0` has the two roots `a(1 - e)`, `a(1 + e)`,
with sum `2a`. Hence

    rho_inf = d   iff   eps_inf d^2 + m d - S/2 = 0   and   d < a_inf = m/(2|eps_inf|)    (4.2)

(strict, because `e_inf > 0` separates the roots). This is the exact content of "equality at the
limiting periapse". In words: `d` is a radial turning point of the limit Kepler ellipse, and it is
the near one. It is one real equation in the pair `(eps_inf, |s_inf|)`.

## 5. The leading drift of the periapse (hand; formula checked at samples)

Fix the outer body: `R` and `N` frozen over one inner revolution. The tide on the relative orbit is
`U = (m3/R^3)(3 (q.N) N - q) = grad Psi`, `Psi = (m3/(2R^3))(3 (q.N)^2 - |q|^2)` (P3a (4.1), leading
term). Two means over a Kepler orbit, by time:

* `<eps'> = <u.grad Psi> = <dPsi/dt> = 0` over a full revolution, since `Psi` is a function of
  `q` only. So `a` has no secular `R^-3` drift. (The program checks `<u.U> = 0` exactly at
  four samples.)
* `s' = q x U = 3 (m3/R^3)(q.N)(q x N)`, so `<s'> = 3 (m3/R^3) (T N) x N`, `T = <q q^T>`
  `= diag(a^2(1+4e^2)/2, a^2(1-e^2)/2, 0)` in the axes `(e_hat, y_hat, s_hat)` (P3a program,
  `kepler_second_moments_are_the_stated_ones`, exact). Then
  `((T N) x N)_z = (T_xx - T_yy) n_x n_y = (5/2) a^2 e^2 n_x n_y`. So
  `<d|s|/dt> = (15/2)(m3/R^3) a^2 e^2 n_x n_y`.

Since `e^2 = 1 - |s|^2/(m a)` with `a` fixed on average and `|s| = sqrt(m a (1-e^2))`,

    <e'> = - (15/2) kappa e sqrt(1-e^2) n_x n_y,     kappa = m3 a^(3/2)/(sqrt(m) R^3).        (5.1)

The program checks (5.1) exactly with `m = a = m3 = R = 1` for four rational `(e, N)` by an
independent route: it averages the exact `A' = U x s/m + u x s'/m` over `E` with the weight
`dM`. All four agree (`the_orbit_averaged_eccentricity_drift_is_minus_15_over_2_e_g_nx_ny`).
It also checks that the average vanishes at `N` along `e_hat`, `y_hat` or `s_hat`.
In terms of the usual angles (`omega` from the node to periapse in the sense of motion, `i` the angle of
`s_hat` to `N`): `n_x n_y = (1/2) sin 2 omega sin^2 i`. (The sign convention is mine and was
not compared with a source.) With `rho = a(1 - e)` and `a` fixed on average:

    <rho'> = G R^-3,    G = (15/2) m3 a_inf^(5/2) m^(-1/2) e_inf sqrt(1 - e_inf^2) n_x n_y.     (5.2)

`G` depends on `(a_inf, e_inf, omega_inf, spin_inf)` through `n_x n_y` and on the masses only
through `m3` and `m = m1 + m2`. The split `m1 : m2` does not appear. `G > 0` means the periapse
grows on average.

**Remainders (J3, H_avg).** Exactly, `rho' = R^-3 Phi(elements, M, N) + O(R^-4)`, the `R^-4`
being the octupole. Split `Phi = Phibar + Phitilde` with `Phitilde` of zero mean in the mean anomaly
`M`. Integrating `Phitilde` by parts in `M` (`dM/dt = n + O(R^-3)`) gives a boundary term
`O(R^-3)` and a rest `O(R^(-9/2) dt)`. Then `integral_t^inf` of the oscillating part is `O(R^-3)`.
The time change of `R` over a revolution costs a relative `R'T/R = O(R^(-3/2))`. The `a` drift,
from `d(R^-3)/dt`, is `O(R^(-9/2))` per unit time and integrates to `O(R^-3)`. The octupole integrates
to `O(R^(-5/2))`. Elements and `N` differ from their limits by `O(R^(-3/2))` and `O(R^(-1/2))`.
All these are lower than `R^(-3/2)` except the `N` change, which gives a relative `O(R^(-1/2))`
correction to `G`. **This is H_avg. I argued it by orders; I did not write the constants.**

## 6. The tail and its sign

Use `R' = sqrt(2K/R)(1 + O(1/R))` (J5). For `p > 1`, `integral_t^inf R^-p dt =
(1/sqrt(2K)) integral_R^inf rho^(1/2 - p) d rho = (2/((2p-3) sqrt(2K))) R^(3/2-p)`.
So `p = 3` gives `(2/(3 sqrt(2K))) R^(-3/2)`; `p = 2` gives `(2/sqrt(2K)) R^(-1/2)`;
`p = 7/2` gives `(1/(2 sqrt(2K))) R^-2`. The program checks only the products of exponents
in these constants, not the integrals.

**Theorem (conditional on H1 to H5, `e_inf > 0`, H_avg).** If `G != 0` then

    rho(t_k) - rho_inf = - G (2/(3 sqrt(2K))) R_k^(-3/2) (1 + o(1)).                   (6.1)

*Proof.* `rho(t_k) - rho_inf = -integral_{t_k}^inf rho' dt`. Insert (5.2) with `G(t) -> G` and the
remainders of section 5. QED.

**Corollary (sign).** Let `x = R_k^(-3/2)` and `B = |G| 2/(3 sqrt(2K))`. For large `k` the error in
(6.1) is `<= eta x` with `eta < B`. Then (lemma checked in the program,
`a_nonzero_leading_coefficient_fixes_the_sign_of_the_tail` and `the_other_sign`):

* `G > 0`: `rho(t_k) < rho_inf` for all `k >= k0`. The periapse approaches `rho_inf` from below.
* `G < 0`: `rho(t_k) > rho_inf` for all `k >= k0`. From above.

So the sign of the tail sum `sum_{j>=k} c_j` is eventually constant and equals `-sign G =
-sign(n_x n_y)`. When `rho_inf != d` the sign of `delta_k` is that of `rho_inf - d` for `k` large
(`a_cancelling_leading_term_does_not_help`), whatever `G` is, and this is the strict case.

## 7. The fate at `rho_inf = d` when `G != 0`

| `rho_inf` vs `d` | `G` | `delta_k` for `k >= k0` | tail |
| --- | --- | --- | --- |
| `> d` | any | `> 0` | clear (strict-clearance leaf) |
| `= d` | `< 0` | `> 0`, tends to 0 | **clear, grazing**: the gap `-> d` from above, never equal for `k >= k0` |
| `= d` | `> 0` | `< 0` | **floor crossed**: some passage has gap `< d`, so a hit occurs at a finite time |
| `< d` | any | `< 0` | floor crossed |

Reading of "hit": a passage with `r < d` is a crossing of the floor `d` of the flow as given. H1 to H5
do not contain `r >= d`, so the table describes the unobstructed flow; with a real barrier the orbit
would end there and the limit binary would not exist. The `G > 0` row is a statement about the
unobstructed flow, and was not checked against the P1 floor definition.

So the answer to "grazes without hitting, or hits later": both occur, and the rule is the sign of
`n_x n_y` at the limit: `n_x n_y < 0` grazes, `n_x n_y > 0` hits. The same sign test says that for
`rho_inf = d` and `G < 0` the infimum `d` of the tail gaps is not attained: the floor is "held" only
in the strict-inequality reading, and a rule that wants `gap > d` for every `t` is met in the tail.
The prefix before `k0` is still a separate check (P1).

## 8. What equality needs of the rational input, and why no finite test decides it

* `rho_inf = d` is (4.2): one real equation in `(eps_inf, |s_inf|)` plus an open inequality.
  `eps_inf`, `s_inf` are limits of a flow; no formula in the rational data gives them.
* The set of starts with zero-speed escape is already a hypersurface (P2 leaf, note 16 read there
  only as cited). Within it, (4.2) is a second condition. A rational start on both is not shown to
  exist, and nothing excludes one (this is a count of conditions, not a theorem).
* Given an enclosure from a finite prefix with the P3a error bound, `rho_inf` is known to lie in an
  interval `[lo, hi]`. If `d < lo` or `d > hi` the strict cases are decided. If `lo <= d <= hi` no finite
  enclosure separates `rho_inf = d` from `rho_inf = d +- tiny`. In that window `G`'s sign does not help
  by itself: `G < 0` and `rho_inf` slightly under `d` still hits, and `G > 0` and `rho_inf` slightly
  over `d` is clear for large `k` but the `k0` is not controlled. So the equality is not
  certifiable, and the verdict set `{rho_inf > d} U {rho_inf = d, G < 0}` is a closed-on-one-side set
  in the data, not semi-decidable from the inside at its boundary face.
* `G != 0` **is** certifiable: the P3a error bound lets an enclosure of `n_x n_y` exclude 0. The
  vanishing of `G` is again an equality, and is also not certifiable.

## 9. Degenerate cases, next orders, the note 101 term (stated, not checked)

`G = 0` iff `e_inf = 0` (excluded here), or `n_x = 0` or `n_y = 0`. The second includes the spin
parallel to `N` (`n_x = n_y = 0`), `N` along periapse, and `N` along `y_hat`. In the plane
(`n_z = 0`), `n_x n_y = sin(2 phi)/2`, `phi` the angle from periapse to `N`.

Order `R^-2` (hand, from the change of `N`, unchecked). `N' = (h x N)/R^2`, so
`N - N_inf = -(2/sqrt(2K)) R^(-1/2) w`, `w = h_inf x N_inf`. If `G = 0`, put
`D = (w.e_hat) n_y + n_x (w.y_hat)`. Then

    rho(t_k) - rho_inf = (15/(4K)) m3 a^(5/2) m^(-1/2) e g D R_k^-2 (1 + o(1)).   (9.1)

This vanishes when `h_inf = 0` (a radial escape) or `D = 0`. The sign claim of section 6 then holds
with `D` for `G` if `D != 0`. It has not been computed with a program or integrated against a flow.
The coefficient in (9.1) is `kappa'' D/(2K)` with `kappa'' = (15/2) m3 a^(5/2) m^(-1/2) e g`; the
simplification to `15/(4K)` was done by hand once.

Order `R^(-5/2)`: the octupole and the next terms of the forcing. Note 101's `w = 5 delta/4` has this
shape (a coefficient proportional to the mass asymmetry `delta` and zero for `m1 = m2`). I did not
derive the octupole drift of `rho` for an escape. It is not in note 101. For `m1 = m2` it is zero at
this order (the README of the leaves says the leaf `m1o-equal-mass-octupole-vanishing` finds a
hexadecapole term that survives; I read that line only, not the leaf).

Whether the signs can oscillate when the first non-vanishing coefficient has a sign that changes
with `k`: no term above changes sign with `k`, because each is a fixed coefficient times a positive
power of `R_k^-1`. An oscillation would need a term of the oscillating part to survive to the
leading order, which happens only if all of the averaged terms vanish to an order at least as high
as the oscillating `R^-3`. I found no example of that and did not prove none exists. It is an
open sub-question with a sharp trigger: `G = 0`, `D = 0`, and the `R^(-5/2)` coefficient zero.

`e_inf = 0`. Here `rho = a - a e`, and `a` has no `R^-3` drift, so the periapse tail is controlled
by `a - a_inf = O(R^-3)` and the forced eccentricity (`e ~ R^(-5/2)` in r6, as cited, unread). The sign is
a competition of two terms at different orders. Not worked.

## 10. What is and is not shown

Checked in the program, exactly: (5.1) at four rational samples and `<eps'> = 0`; the turning-point
equation (4.1); the sign lemmas; the integral constants (exponent products only).

Shown by hand here: Lemma 1, Lemma 2 (period bound not written), (4.2), the derivation of (5.1) from
`T`, Theorem (6.1) given H_avg, the sign table.

**Two `sorry`s** (`--sorries` lists exactly these):
1. `p3_limit_periapse_equality`: H_avg and the P3a hypotheses.
2. `the_degenerate_case_needs_the_next_order`: (9.1) and the octupole coefficient.

Not shown: that `G != 0` holds for any particular start; the exact constant 2K in `R'`; the
period bound; (9.1); any oscillating example; the constants in H_avg.

## 11. Evidence, not proof

One RK4 integration of the relative orbit under the frozen tide (`m = a = 1`, `e = 0.5`,
`m3/R^3 = 2e-4`, 40 revolutions). Per revolution the change of `e` was `-1.85e-3`, `+2.06e-3`, `-1.02e-3`
for `N = (.6, .8, 0)`, `(.6, -.8, 0)`, `(.5, .5, .7)/|.|`. Formula (5.1) gives `-1.96e-3`, `+1.96e-3`,
`-1.03e-3`. The few-percent gap is the drift of `e` and `N`'s own oscillation over 40 revolutions.
This is a float run; it supports the sign and the size of (5.1) and proves nothing.
It is not a run of the three-body flow and says nothing about H_avg.

## 12. What changed compared with the task statement

* `rho_k` is the periapse passage, equal exactly to the osculating periapse at the apse time.
* Note 101's `C_* e p^3` is not the leading drift. The leading drift is the quadrupole term (5.2),
  with the explicit coefficient `G`, built from `(a_inf, e_inf, omega_inf, spin_inf)` and `m3, m`.
* The sign is eventually constant if `G != 0`: `-sign(n_x n_y)`. Otherwise reduced (section 9).
* `rho_inf = d` means (4.2), and no rational condition on the input is equivalent to it.
