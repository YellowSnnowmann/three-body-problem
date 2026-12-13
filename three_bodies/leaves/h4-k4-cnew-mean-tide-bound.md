# h4-k4-cnew-mean-tide-bound

Lemma. **The mean inner tide obeys** `|<Psi>| <= C_Psi p^6 xi^3` with `C_Psi = G m3 M r_+^2`,
free of the band width `d`. Hence `<Psi>/p^2` carries `p^4 xi^3`.

Serves core **k4-cnew**, the H4 "mean tide" step. Parent: `r3-k4-cnew-h4-pullback`, section 4
(the `J-tide` step), where `<Psi>/p^2` is the largest error in the energy identity (2.1).
Consumed by `h4-k4-cnew-traverse-end-energy-tests`. Program:
[h4-k4-cnew-mean-tide-bound.chem.py](h4-k4-cnew-mean-tide-bound.chem.py).

Status: **proved-conditional**, `strict_closed = false`. The route below is complete and the
algebra is machine-checked; four steps are joins that no program checks (G-geom, G-series,
H-mean, r-plus), each named, and strict closure needs a second agent's check, which this pass did
not have.

---

## 1. Setup and notation

Bodies `1, 2` are the inner pair (masses `m1, m2`), body `3` the third (mass `m3`). Write

- `M = m1 + m2`, `mu = m1 m2 / M`;
- `rho` the inner separation vector, `r = |rho|`, `u = rho/r`;
- `P` the third body's position relative to the pair's centre of mass, `R = |P|`, `N = P/R`;
- `eta_1 = (m2/M) rho`, `eta_2 = -(m1/M) rho` the inner bodies about that centre;
- `a_i = |P - eta_i|` the third-to-`i` distance, `q_i = N . eta_i`, `s_i = |eta_i|^2`;
- `sig = N . u`; `Psi` the inner tide, `S = m1/a1 + m2/a2 - M/R`, so `Psi = G m3 S`;
- `xi = 1/(p^2 R)` (the exterior chart of note 185), so `1/R^3 = p^6 xi^3`.

The claim follows from the pointwise bound `|S| <= 2 mu r^2 / R^3` (section 2) and
`3 mu <= M` (derived in section 5, not assumed):
`|<Psi>| <= 2 G m3 mu r^2/R^3 <= 3 G m3 mu r^2/R^3 <= G m3 M r^2/R^3 <= G m3 M r_+^2 p^6 xi^3`,
using `r <= r_+` and `1/R^3 = p^6 xi^3`. Every factor of `C_Psi = G m3 M r_+^2` is a mass or
`r_+`, none a band quantity `d`. So the whole content is the bound on `S`; the rest is bookkeeping.

## 2. The finite route: an exact split

No series and no Legendre polynomial appears in this route.

Per body, with the third distance `a = a_i`, the third distance `R`, and `d = a - R` (so
`(R-a)^2 = d^2`), the exact two-term split

```
1/a - 1/R = (R^2 - a^2)/(2 R^3)  +  (R^2 - a^2) * ( 1/(R a (R+a)) - 1/(2 R^3) ).
```

The second term is elementary algebra. Put both over `2 R^3 a (R+a)`:

```
1/(R a (R+a)) - 1/(2 R^3) = (2 R^2 - a R - a^2) / (2 R^3 a (R+a)),
(R^2 - a^2)(2 R^2 - a R - a^2) = (R-a)(R+a)(2R+a)(R-a) = (R-a)^2 (2R+a),
```

since `2 R^2 - a R - a^2 = (2R+a)(R-a)`. Hence the second term is

```
(R-a)^2 (2R + a) / (2 R^3 a) = d^2 (2R + a) / (2 R^3 a) >= 0,      (2.1)
```

the exact square correction. This identity is machine-checked: `body_correction_is_nonnegative`
gives the correction `>= 0`, `body_high` gives it `<= 5 m s/(2 R^3)`, and `body_low` records the
symmetric envelope `>= -5 m s/(2 R^3)`; together the two-sided bound
`|m (1/a - 1/R) - m (R^2-a^2)/(2 R^3)| <= 5 m s/(2 R^3)`, whose content is (2.1).

Magnitude of the correction. Write `|eta_i| = (m_other/M) r`, so `s_i = |eta_i|^2`. Because
`|d| = |a - R| = ||P-eta| - |P|| <= |eta|` (reverse triangle), `d^2 <= s_i`. And

- `a >= R - q_i >= R - |q_i| = R - (m_other/M) r |sig| >= R - r/2` — using `|sig| <= 1`
  (section 3) and `r <= R/2`. Since `|eta_i| <= r <= R/2`, in fact `a >= R/2`.
- Then `(2R+a)/a = 2R/a + 1 <= 4 + 1 = 5`.

So `0 <= correction <= 5 s_i / (2 R^3)`. (The exact upper bound `d_i^2 (2R+a_i)/(2R^3 a_i)` is
sharper; `5 s_i/(2R^3)` is the safe envelope the program carries.)

Sum over the pair. Multiply by `m_i` and add:

```
S = ( m1(R^2-a1^2) + m2(R^2-a2^2) ) / (2 R^3)  +  ( m1 corr_1 + m2 corr_2 ).
```

With `a_i^2 = R^2 - 2 R q_i + s_i` (section 3), the first numerator is
`2R (m1 q1 + m2 q2) - (m1 s1 + m2 s2)`. The dipole cancels and the weights add (section 3):

```
m1 q1 + m2 q2 = 0,     m1 s1 + m2 s2 = mu r^2,
```

so the first term is exactly `- mu r^2 / (2 R^3)`. The correction sum lies in
`[0, 5 (m1 s1 + m2 s2)/(2 R^3)] = [0, 5 mu r^2 / (2 R^3)]`. Therefore

```
- mu r^2/(2 R^3) <= S <= 2 mu r^2/R^3.
```

The sharp two-sided bound is `|S| <= 2 mu r^2/R^3` (upper) and `S >= -mu r^2/(2 R^3)` (lower).
The **program carries this sharp two-sided bound**: `tide_high` proves `S <= 2 mu r^2/R^3` and
`tide_low` proves `S >= -mu r^2/(2 R^3)`. The lower side uses `body_correction_is_nonnegative`
(the exact square correction is `>= 0`); `body_low` records the looser symmetric envelope
`-5 s m/(2 R^3)` and is kept for reference but no longer consumed by `tide_low`. With
`2 mu <= M` (hence `3 mu <= M`) the final `C_Psi` is unchanged.

## 3. The geometry, and what is machine-checked

`G-geom` is the coordinate model: positions are vectors in `R^3`, the third body at `P = R N`,
the inner bodies at `eta_1 = (m2/M) rho`, `eta_2 = -(m1/M) rho` with `rho = r u`, and
`a_i = |P - eta_i|`. Its **algebra** is machine-checked from explicit coordinates:

- `unit_vectors_give_the_cosine_bound`: for unit `N, u`, `sig = N.u` obeys `sig^2 <= 1`
  (the Lagrange identity `(N.N)(u.u) - (N.u)^2 = sum_{j<k}(N_j u_k - N_k u_j)^2 >= 0`).
- `the_squared_distance_expands`: for unit `N, u`,
  `|R N - c u|^2 = R^2 - 2 R q + S` with `q = c sig`, `S = c^2`. Applied to each body
  (`c = |eta_i|`, `q = q_i`, `s_i = S`) this is `a_i^2 = R^2 - 2 R q_i + s_i`.
- `the_dipole_cancels_and_the_weights_add`: with `q_1 = (m2/M) r sig`, `q_2 = -(m1/M) r sig`,
  `s_i = (m_other/M)^2 r^2`, it proves `m1 q1 + m2 q2 = 0` and `m1 s1 + m2 s2 = mu r^2`.
- `pair_centre_positions`: per coordinate, `m1 X1 + m2 X2 = 0`, `rho = X1 - X2` give
  `X1 = (m2/M) rho`, `X2 = -(m1/M) rho`.

What stays by hand is only the identification: the physical configuration **is** this vector data,
and a Euclidean distance is the norm of a difference of position vectors. That is the sorry
`the_geometric_setup_is_by_hand`. The `given` hypotheses of `tide_high`/`tide_low` are exactly the
conclusions of the four theorems above, so the two proof engines meet.

## 4. The multipole reading (cross-check, same constant)

`1/a_i` is the generating function of the Legendre polynomials. With `|eta_i|/R = w_i` and
`sig_i = cos`, `1/a_i = (1/R) sum_{n>=0} P_n(sig_i) w_i^n`. Then

```
S = sum_i m_i sum_{n>=1} P_n(sig_i) |eta_i|^n / R^{n+1}.
```

The `n = 1` (dipole) term cancels: `m1 sig_1 |eta_1| + m2 sig_2 |eta_2| = mu r (sig - sig) = 0`,
using `sig_1 = sig`, `sig_2 = -sig`. For `n >= 2`, `P_n(-x) = (-1)^n P_n(x)` and the mass factor is
`m1 beta^n + m2 alpha^n = mu (beta^{n-1} + alpha^{n-1})` with `alpha = m1/M`, `beta = m2/M`; since
`alpha + beta = 1`, `alpha^{n-1} + beta^{n-1} <= 1`. The `n`-th multipole is therefore at most
`mu r^n / R^{n+1} = (mu r^2/R^3) w^{n-2}`, `w = r/R`. With `|P_n| <= 1` and `w <= 1/2`,

```
|S| <= (mu r^2/R^3) sum_{n>=2} w^{n-2} = (mu r^2/R^3) / (1-w) <= 2 mu r^2/R^3.
```

This reproduces the sharp finite-route constant, so the two readings agree. Machine-checked pieces:
`the_quadrupole_angular_factor_is_bounded` (`|P_2| <= 1`, the `n = 2` case),
`the_quadrupole_term_is_bounded` (the `n = 2` magnitude is at most `mu r^2`, so the leading
multipole is a fixed multiple of `r^2/R^3`), `the_multipole_ratio_is_at_most_a_half`
(`0 <= w <= 1/2`, `1/(1-w) <= 2`), and `the_multipole_tail_stays_below_two` (the partial sums stay
`<= 2` by the invariant `(1-w) S + p = 1`). The all-order Legendre bound `|P_n| <= 1`, the closed
form `sum w^{n-2} = 1/(1-w)`, and the mass factor are the sorry `the_multipole_series_is_by_hand`
(G-series). This reading is not needed for the bound; it is a consistency check on the constant.

Consequence for the parent: the coefficient `m1 beta^n + m2 alpha^n` of the `n`-th multipole is
`<= mu`, so each higher multipole adds exactly one power of `r/R = r p^2 xi` beyond the quadrupole,
and the quadrupole is a fixed multiple of `p^6 xi^3`. Thus `<Psi>/p^2` carries `p^4 xi^3` at every
order, confirming that (2.1)'s error term is genuinely the largest.

## 5. The constant `C_Psi`

`the_tidal_potential_bound` proves
`3 G m3 mu r^2/R^3 <= G m3 M r_+^2 p^6 xi^3` from `r <= r_+`, the mass algebra
`m1 + m2 = M`, `mu M = m1 m2`, and `xi p^2 R = 1`. The step `3 mu <= M` is **not** a given
hypothesis: `three_mu_is_at_most_the_total_mass` proves `3 m1 m2/M <= M` (`m1 m2 <= M^2/4`) and
`the_tidal_potential_bound` chains it, `three_mu_is_at_most_the_total_mass.where(...)`, to derive
`3 mu <= M` before using it. So the tidal bound rests on the mass definitions, not on a separate
mass assumption.

`the_mean_tide_over_p_squared_carries_p_four_xi_cubed` proves the power count
`C p^6 xi^3 / p^2 = C p^4 xi^3`. Hence `C_Psi = G m3 M r_+^2`, free of `d`.

## 6. The mean (H-mean)

`<Psi>` is the mean of `Psi` over the inner longitudes `lam`. For any function bounded by `B` in
modulus, `|(1/2pi) int Psi dlam| <= (1/2pi) int |Psi| dlam <= sup_lam |Psi| <= B`. So the mean
inherits the pointwise bound of sections 2-5 with the same constant. This is the elementary step
`sorry the_mean_is_bounded_by_the_supremum_is_by_hand` (H-mean); no program checks the integral.

## 7. Where `r_+` comes from (join r-plus)

`r <= r_+` on the safe prefix with `r_+ = O(1)` appears in note 185, section 2 (read): the exterior
chart keeps `r` bounded, `R >= const p^{-2}`. `r_+` is free of `d`. Read only; nothing here
re-derives it.

## 8. Sources

- Note 185 (b-shrinking band), section 2 — **read**. Exterior chart `xi = 1/(p^2 R)`, the bounds
  (1)/(2) with their `xi`-weights, and `r_+ = O(1)` free of `d`.
- Note 183 (b-polar torque) — **read**. Normal form `E = -1/(2I^2) + rho B - <Psi>`, band
  `0 < b0 <= -B/p^2`, `rho B` a band quantity. Fixes the notation for `Psi` and the `d`-free
  requirement.
- Leaf `r3-k4-cnew-h4-pullback`, section 4 — **read**. Parent: the energy identity (2.1) and the
  `J-tide` step.
- Leaf `r3-k4-cnew-cov-p4-table` — **read**. Multipole coefficients `c_n = nu(beta^{n-1} + (-1)^n
  alpha^{n-1})`, consistent with section 4 here.
- Legendre expansion of `1/|R - x|` and `|P_n| <= 1` — classical, **stated not read** from a
  paper. Rests on nothing; used only in the multipole cross-check (G-series), and the finite route
  avoids it entirely.

## 9. The joins (no program checks them)

- **G-geom** — the coordinate model identification (section 3). Its algebra is machine-checked;
  only the "the physics is this vector data" identification is by hand. Sorry
  `the_geometric_setup_is_by_hand`.
- **G-series** — `|P_n| <= 1`, `sum_{n>=2} w^{n-2} = 1/(1-w)`, mass factor, used only in section 4.
  Sorry `the_multipole_series_is_by_hand`.
- **H-mean** — mean bounded by supremum (section 6). Sorry
  `the_mean_is_bounded_by_the_supremum_is_by_hand`.
- **r-plus** — `r <= r_+`, `r_+` free of `d` (section 7). Read, not a sorry.

## 10. What is machine-checked

Program `h4-k4-cnew-mean-tide-bound.chem.py`, 19 theorems. Checked:
`pair_centre_positions`, `unit_vectors_give_the_cosine_bound`, `the_squared_distance_expands`,
`the_dipole_cancels_and_the_weights_add`, `the_quadrupole_angular_factor_is_bounded`,
`the_quadrupole_term_is_bounded`, `the_multipole_ratio_is_at_most_a_half`,
`the_multipole_tail_stays_below_two`, `body_high`, `body_low`, `body_correction_is_nonnegative`,
`tide_high`, `tide_low`, `three_mu_is_at_most_the_total_mass`, `the_tidal_potential_bound`,
`the_mean_tide_over_p_squared_carries_p_four_xi_cubed`. Named sorries (3):
`the_geometric_setup_is_by_hand`, `the_multipole_series_is_by_hand`,
`the_mean_is_bounded_by_the_supremum_is_by_hand`. The other 16 rest on the geometry hypotheses
(G-geom as `given`), no sorry. `body_low` is retained as the symmetric envelope but is not
consumed: the sharp lower side of `tide_low` uses `body_correction_is_nonnegative`.

Runs:

```
uv run chemlean            h4-k4-cnew-mean-tide-bound.chem.py
  -> not finished (19 theorems; resting 3 on sorry, 16 on assumptions)
uv run chemlean --sorries  h4-k4-cnew-mean-tide-bound.chem.py
  -> same, listing the 3 named sorries above
```

## 11. Status and what still blocks the parent

`proved-conditional`, `strict_closed = false`. The bound `|<Psi>| <= C_Psi p^6 xi^3` with
`C_Psi = G m3 M r_+^2` is proved with the sharp pointwise constant (`|S| <= 2 mu r^2/R^3`,
`S >= -mu r^2/(2 R^3)`), and its algebra is machine-checked. It closes the H4 "mean tide" step
**given** G-geom, G-series (used only in the cross-check), H-mean and r-plus. For strict closure
the parent still needs: a second agent's check of the finite route; and the four joins discharged
(G-geom's identification, H-mean's integral, the G-series facts if the multipole reading is kept,
and the read fact r-plus). No sharpening of the constant is outstanding: the program now carries
the sharp two-sided form directly.
