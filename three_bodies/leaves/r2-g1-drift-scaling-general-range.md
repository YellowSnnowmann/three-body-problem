# Leaf r2-g1-drift-scaling-general-range: Theorems A and B on the whole admission range

**Status: proved-conditional.** The scaling is exact and shown. The removal of `e0` in
`[1/10, 9/10]` and `|h0| <= 4` is shown by hand. It rests on two sets of quoted estimates (H1,
N18 below). No float run was made. The scalar arithmetic is checked in
`r2-g1-drift-scaling-general-range.totum.py` (20 theorems checked, 2 named `sorry`, one per quoted set).

## Joins made by reading, and sources

- `s1-spin-and-energy-drift-whole-excursion.md` sections 0 to 4: **read in full.** Lemma I
  (outer integrals) and the proofs of A and B are re-used. Lemma I is by hand there. Only its
  scalar steps are re-checked here.
- `notes/87-b-grazing.md` sections 1 to 3: **read in full** (the whole note was printed).
  H1 and H2 below are its section 2 estimates, **quoted as given**.
- `notes/18-b-kepler-mean.md`: **read in full** (sections 1 to 6). N18 below is its sections 2
  and 3, **quoted as given**. Its scalar identity is run in `three_bodies/b_kepler_mean.totum.py`
  (ok, 3 theorems). The product-rule bounds of its section 3 are not recomputed.
- `notes/41-b-matched-limits.md` section 1: read. Used only for the form of the `U` bound.
- Hand joins (no program checks them): Newton's equations are invariant under Kepler scaling;
  the Jacobi form of the equations; the first-failure argument (section 5); the averaging chain
  (section 4); the form of `M0` in vector form (section 4).
- Kepler scaling is textbook. It was not looked up.

**What is quoted and used as a hypothesis** (normalised units, `a0 = 1`, `G` times total mass
`= 1`, `R >= S`, pair size `r <= 2a <= 4`, `|h| <= H' := H + 1`):

- **H1** (note 87 s.2): `Y'' = -N/R^2 + U`, `|U| <= 60/R^4`; `|T| <= 12/R^3`;
  `|T - T0| <= 300/R^4` with `T0 = mu (3 N N^T - I) q / R^3`; `|s'| <= r |T| <= 48/R^3`;
  `|h'| <= 60/R^3`; `Lambda = 1 - |h|^2/R - R^2 N.U` with `|Lambda - 1| <= (H'^2 + 1)/S`.
- **H2** (note 87 s.2): the exact tidal potential `Psi*` with `grad_q Psi* = T`,
  `|Psi*| <= 32/R^3`, `|grad_Y Psi*| <= 300/R^4`.
- **N18** (note 18 s.2 and s.3): the symmetric tensors `M`, `W1` of the Kepler orbit with
  `W1' = qq^T - M` on the unforced orbit, and under the tide, for `a <= 2`, `R >= 4 r`:
  `|M| <= 3a^2`, `|M'| <= m'/R^3`, `|W1| <= w1`, `|W1' - (qq^T - M)| <= d1/R^3`, where
  `m' = 360 mu a^(7/2)/sqrt(kappa)`, `w1 = 10 a^(7/2)/sqrt(kappa)`, `d1 = 2100 mu a^5/kappa`.

## 0. Verdict in short

1. **Scaling is exact.** A and B hold for every initial semimajor axis `a0` with `S` replaced
   by `S/a0`, and the constants convert by explicit powers of `a0` and `GM` (section 1).
2. **`e0` in `[0,1)` costs nothing in A and in the `|s|^2` form of B.** Not one constant of
   A or B depends on `e0` or on `eta`. The only place the box in `e` entered note 87 was
   `r >= .025`, `|u| <= 20`, used for `|eps'|` and `|b'|`. Neither is needed (section 3).
3. **`e0 = 0` is covered** because the leading term is polynomial in the vector `b0`
   (section 2). The axes `i = b0/e0` are not needed.
4. **`e0 -> 1` has one real edge: collision.** The theorems hold up to the first collision.
   A floor `|s0| >= 320 S^(-3/2)` (in `a0` units) excludes collision on the whole excursion.
   The `|s|` form (not squared) needs `|s0| >= S^(-1/2)` in addition.
5. **`|h0|` large costs only a larger `S`.** Same constants if `S/a0 >= 10^12 rho^2`,
   `rho = max(1, (H+1)/5)`.
6. **Small `kappa`** costs only a larger `S`: `S/a0 >= 10^12 / (4 kappa0)`.
7. The leaf's constant `10^5` in B is not sharp. The chain below gives `7950`. This is a
   by-product. It rests on N18 and H1 as quoted.
8. The leaf's remark (section 6) that near `e0 = 1` the constant "degrades like
   `1/sqrt(1-e0^2)`" is **corrected**: for `|s|^2` there is no degradation. For `|s|` the error
   term is `O(y^6/|s0|)`, which is `O(y^5)` as soon as `|s0| >= y`.

## 1. Scaling (shown)

Physical data: masses `m1, m2, m3`, constant `G`, `M = m1+m2+m3`. Pair `(1,2)`, third body 3.
`kappa~ = (m1+m2)/M`, `mu~ = m3/M`, `kappa_phys = G(m1+m2) = GM kappa~`.
Let `a0` be the osculating semimajor axis of the pair at time 0 and set

        L = a0,      T0 = sqrt(a0^3 / (GM)).

**Invariance.** Put `x = L x~`, `t = T0 t~`, masses `m_i/M`, `G = 1`. Then
`x'' = G sum m_j (x_j - x)/|x_j - x|^3` becomes
`(L/T0^2) x~'' = (GM/L^2) sum (m_j/M)(...)~`. The two prefactors agree iff `T0^2 GM = L^3`.
That is the choice of `T0`. (Checked scalar: `kepler_scaling_fixes_the_acceleration_scale`.)
So the normalised solution is a solution of the normalised problem of note 87 section 1.

**Dictionary.** `eps~ = eps a0/(GM)`, `s~ = s T0/a0^2 = s/sqrt(GM a0)`, `h~ = h/sqrt(GM a0)`,
`R~ = R/a0`, `S~ = S/a0`, `v~ = v T0/a0`, `a~0 = 1`, `e` unchanged, `b` unchanged.

**Hypotheses become.**

- masses in a compact set `K` of positive triples: `kappa~ in [kappa0, 1)`, with `kappa0 > 0`
  the minimum over `K` (and over the choice of the pair);
- `a0 in [a_lo, a_hi]`: free. It only enters through `S~ = S/a0 >= S/a_hi`;
- `|h0| <= h_max`: `|h~0| <= H := h_max / sqrt(GM a_lo)`;
- `S >= a_hi S~*`, with `S~*` from sections 5 and 6, gives `S~ >= S~*`.

The other two gaps are `>= R - r >= R - 4a0`, automatic.

**Conclusions in physical units.** Write `y~ = (a0/S)^(1/2)`.

- Energy: `|eps(t) - eps(0)| <= 270 (GM/a0)(a0/S)^3 = 270 GM a0^2 S^-3`.
  (`energy_scale_conversion`.) Hence `|Delta(1/a)| <= 540 a0^2 / (kappa~ S^3)`.
- Spin: `| |s|^2 - |s0|^2 - 15 G m3 a0^2 Gamma(t) | <= 7950 GM a0 (a0/S)^(5/2)`, with

        Gamma(t) = int_0^t (b0.N)((s0 x b0).N) dt / R^3        (physical, units 1/length).

  Check: normalised `A = 15 mu~ Gamma~` and `Gamma~ = a0 Gamma`. Then `A * a0^4/T0^2 = 15 mu~ GM a0^2 Gamma`
  (`physical_spin_term_from_normalised_term`). Here `mu~ GM = G m3`.
- Size of `Gamma`: `|Gamma| <= (1/2) |s0| e0^2 * 3.3 (GM)^(-1/2) S^(-3/2)`. There is no `a0`
  (the powers of `a0` cancel: `T0 a0^-3 (a0/S)^(3/2) = (GM)^(-1/2) S^(-3/2)`).
  For `e0 > 0` this is `|G| <= (33/20)(GM)^(-1/2) S^(-3/2)` of the leaf, with
  `Gamma = |s0| e0^2 G`.
- `|s0|^2 = GM kappa~ a0 (1 - e0^2)`.

So the constants of the task are `C(masses, a_lo, a_hi, h_max)`: `270 GM a_hi^2`,
`7950 GM a_hi^(7/2)`, and the threshold `S >= a_hi S~*(H, kappa0)`. Only `S~*` depends on
`h_max`, `a_lo`, `kappa0`.

## 2. Spin term in vector form (e0 = 0 covered)

Normalised, `a0 = 1`. The leaf's leading term is `A = 15 mu |s0| e0^2 G`, with
`G = int (N.i)(N.j) dt/R^3` and axes `i = b0/e0`, `j = (s0/|s0|) x i`. At `e0 = 0` the axes are
undefined. But `|s0| e0^2 (N.i)(N.j) = (N.b0)(N.(s0 x b0))` because `b0 = e0 i` and
`s0 x b0 = |s0| e0 j`. So define

        A(t) = 15 mu Gamma(t),     Gamma(t) = int_0^t (N.b0)(N.(s0 x b0)) dt / R^3.

This is a polynomial in `b0, s0`. It is zero at `e0 = 0`. It is the same as the leaf's `A` for
`e0 > 0`. The same vector form is note 87 section 6's `c0, c1`.

**Bound.** `b0` is orthogonal to `s0` (`b = u x s/kappa - q/r`). Then `|N.b0||N.(s0 x b0)| <=
(1/2)|b0||s0 x b0| = (1/2)|s0| e0^2`. So `|Gamma| <= (1/2)|s0| e0^2 I3`, and with `I3 <= 3.3 y^3`

        |A| <= 24.75 mu e0^2 |s0| y^3 <= 24.75 |s0| y^3.          (`tidal_spin_integral_bound`)

(The leaf had `21 S^(-3/2)` without the factor `|s0|`; the new form is stronger and has no
division by `|s0|`.)

**The mean tensor, vector form.** Note 18's `M = (XX + ZZ)/2 + 2cc` is constant on the Kepler
orbit (`DM = 0`). At pericentre `X = a i`, `Z = a sqrt(1-e^2) j`, `c = a e i` (checked by hand in
note 18's formulas), so with `a0 = 1`, `k = s0/|s0|`:

        M0 = ((1 - e0^2)/2)(I - k k^T) + (5/2) b0 b0^T.

This is smooth at `e0 = 0` (where it is `(1/2)(I - kk^T)`). With `phi(Z,N) = s0.((Z N) x N)`:
`phi(M0,N) = (5/2)(N.b0)(N.(s0 x b0))`, because the `(I - kk^T)` part gives
`k.((N - k(k.N)) x N) = 0`. Then `6 mu phi(M0,N) = 15 mu (N.b0)(N.(s0 x b0))`.

## 3. Where the box in e was used, and why it can go

Note 87 section 2 assumes `.5 <= a <= 2`, `.05 <= e <= .95`, `|h| <= 5`. Read line by line:

| Input | Uses | Needed here |
| --- | --- | --- |
| `.025 <= r <= 4` | `r <= a(1+e) <= 2a <= 4` holds for any `e < 1`. `r >= .025` is `a(1-e)` with `e <= .95` | upper bound only |
| `\|u\| <= 20` | from `r >= .025` | used in `\|eps'\| <= 240/R^3` and `\|b'\| <= 7680/R^3` only |
| `\|T\| <= 12/R^3`, `\|T - T0\| <= 300/R^4`, `\|U\| <= 60/R^4`, `Lambda` | field of the third body along the pair segment (length `r <= 4`) | yes, `r <= 4` only, no `e`, no `kappa` |
| `Psi*` bounds | same | yes |

I re-derived the dependence by hand for any masses (Jacobi form `Y'' = -sum w_i f(Y - x_i)`,
`w_i = m_i/m12`, so `U` has `w_i w_j <= 1/4` and no `kappa`; `T = mu~ (f(Y-x_i) - f(Y-x_j))`). With
`|Df| <= 2/|z|^3`, `|D^2 f| <= 24/|z|^4` (note 87's constants) this gives `|T| <= 8/R^3`,
`|T1| <= 192/R^4`, `|U| <= 48/R^4` for every `mu~ <= 1`, which are inside note 87's
`12, 300, 60`. This is a check of the arithmetic, not of the `24`. It is sorry
`note_87_section_2_bounds_use_only_r_le_4`.

`|eps'|` and `|b'|` are not needed. Their only use in note 87 is to keep `a` and `e` in the box
during the first-failure argument. Here `a <= 2` is closed by Theorem A (section 5), and the
`e` bound is replaced by "no collision", closed by the spin bound.

For the record, `|u|` can be bounded without `e`: from `u^2 = kappa(2/r - 1/a)`,
`r^2 u^2 <= kappa a` (`perpendicular_speed_bound_has_no_eccentricity`). So `|eps'| = |u.T| <=
r|u| |T|/r` stays bounded for every `e`. Note 18 section 3 uses this and says that none of its facts needs division
by the eccentricity.

## 4. Theorem B in the `|s|^2` form, derived again (hand)

Normalised. `S~ >= S~*`, `y = S~^(-1/2)`, on a prefix `[0,t]` where H1 holds, the pair has no
collision, `a <= 2`, `|h| <= H'`. Lemma I of the leaf gives `I2 <= 3.3 y`, `I3 <= 3.3 y^3`,
`I4 <= 3.3 y^5`, `I6 <= 3.3 y^9`, `int |v| dt/R^4 <= 2/(3S^3)`, `TV(R^-3) <= 2 y^6`,
`int |N'| dt = |h| I2 <= 3.3 H' y`. (Constants unchanged for large `H`, see section 6.)

**Exact expansion.** `Delta = s - s0 = int q x T dt`, `|Delta| <= 48 I3 <= 158.4 y^3`.

        |s|^2 = |s0|^2 + 2 s0.Delta + |Delta|^2.

- `|Delta|^2 <= 25091 y^6 =: rho2`.
- `T = T0 + T1`. The `T1` part: `2|s0| int r|T1| dt <= 2|s0| * 4 * 300 * I4 <= 7920 |s0| y^5`.
- The `T0` part: `q x T0 = (3 mu/R^3)(q.N)(q x N)`. So
  `2 s0.int q x T0 = 6 mu int phi(qq^T, N) dt/R^3`, `phi(Z,N) = N^T [s0]_x Z N`, and
  `|phi(Z,N)| <= |s0| |Z|` (operator norm).

**Averaging with N18.** `qq^T = M + W1' - D1` with `D1 = W1' - (qq^T - M)`.

1. `M` for `M0`: `|M - M0| <= m' I3`. Cost `6 mu |s0| m' I3^2`.
2. `D1`: cost `6 mu |s0| d1 I6`.
3. `W1'`: integrate by parts in `phi(W1,N) R^-3`. Endpoints `2 |s0| w1 y^6`. The `R^-3` factor
   `|s0| w1 TV <= 2 |s0| w1 y^6`. The `N'` factor (note `phi` is quadratic in `N`)
   `2 |s0| w1 y^6 H' I2`. Total `|s0| w1 y^6 (4 + 6.6 H' y)`.
4. What remains is `6 mu int phi(M0,N) dt/R^3 = A(t)` (section 2).

In the old box (`kappa >= 1/4`, `a <= 2`): `m' <= 6110`, `w1 <= 226.4`, `d1 <= 201600`. Costs:
`3.0*10^5 y^6`, `4.1*10^3 y^6`, `10^-17 y^5`. In general `kappa0` the same costs scale as
`1/sqrt(kappa0)` and `1/kappa0`; with `y^2 <= 4 kappa0 10^-12` the `M`, `W1`, `D1` costs (with `a <= 1.0001`, `mu <= 1`: about
`23600/sqrt(kappa)`, `240/sqrt(kappa)` and `41700/kappa` times `y^6`, `y^6`, `y^9`) stay below `y^5`
(`spin_remainder_budget_small_kappa`). So `7920 y^5 + y^5 <= 7921 y^5` still holds.

**Result.** Write `rho_tot = |s|^2 - |s0|^2 - A`. Then

        |rho_tot| <= |s0| (7920 + 1) y^5 + 25091 y^6 <= 7921 y^5 |s0| + 25091 y^6 <= 7950 y^5

for `|s0| <= 1` (`spin_remainder_budget_per_unit_s0`, `spin_remainder_total_for_s0_at_most_one`).
`|s0|^2 = kappa(1-e0^2) <= 1`. This is Theorem B with `10^5` replaced by `7950`.

Also `|x| := |s|^2 - |s0|^2 <= |s0| (24.75 y^3 + 7921 y^5) + 25091 y^6`.

## 5. First failure (bootstrap), and collision (hand)

Let `t*` be the first time one of these fails on the excursion: (a) the solution exists with
`r > 0` and no collision; (b) `a <= 2`; (c) `|h| <= H' = H + 1`.
On `[0,t*)` H1, H2, Lemma I and N18 hold, so A and B hold.

- (b) Theorem A gives `|eps - eps0| <= 270 y^6`. With `eps0 = -kappa/2`, `a <= 1.0001`
  (`a_stays_below_one_and_a_tenth_of_a_percent`).
- (c) `|h - h0| <= 60 I3 <= 198 y^3 < 1`.
- (a) `|s|^2 >= |s0|^2 - |x|`. If `|s0| >= 320 y^3` then `|x| <= |s0|^2/2` (`no_collision_floor`), so
  `|s|^2 >= |s0|^2/2 > 0`. The pericentre `a(1-e) = |s|^2/(kappa(1+e)) >= |s|^2/(2 kappa)` is
  bounded below, so `r` is, so velocities are bounded and the solution continues.
  If there is no floor, then A and B hold on `[0, t_c)` where `t_c` is the first collision.
  (At a collision `|s| <= r|u| <= sqrt(2 kappa r) -> 0`.)

So there is no first failure. The inner pair stays nearest (gaps `>= R - 4`).

**Floor from `eta`.** `e0 <= 1 - eta`, `eta <= 1`, gives `1 - e0^2 >= 2 eta - eta^2 >= eta`, so
`|s0|^2 >= kappa eta` (`spin_floor_from_eccentricity_cap`). Then `|s0| >= 320 y^3` holds if
`y^3 <= eta sqrt(kappa0)/1000` (condition E). Check: `320 y^3 <= .32 eta sqrt(kappa) <= sqrt(kappa eta)`.

## 6. The edges, stated

**Theorem GR (statement).** Fix a compact `K`, `kappa0`, `0 < a_lo <= a_hi`, `h_max`, and
`eta in (0,1]` (any `eta`, even tiny). Put

        H = h_max/sqrt(GM a_lo),    rho = max(1, (H+1)/5),
        S~* = 10^12 max(1, rho^2, 1/(4 kappa0)).

Take `S >= a_hi S~*`, `R0 = S`, `v0 >= 0`, `|h0| <= h_max`, `a0 in [a_lo, a_hi]`,
`e0 in [0, 1)`, no restriction on the outer energy. For all `t` on the excursion up to first
collision:

- (A) `|eps(t)-eps(0)| <= 270 GM a0^2 S^-3`.
- (B) `| |s|^2 - |s0|^2 - 15 G m3 a0^2 Gamma(t) | <= 7950 GM a0^(7/2) S^(-5/2)`,
  and `|Gamma| <= (3.3/2)|s0| e0^2 (GM)^(-1/2) S^(-3/2)`.
- (C) If `|s0| >= 320 y^3 sqrt(GM a0)` (for example `e0 <= 1 - eta` with condition E), there is
  no collision on the excursion.
- (D) If `|s0| >= y sqrt(GM a0)` (for example `S >= a_hi/(kappa0 eta)` with `e0 <= 1 - eta`):

        | |s| - |s0| - A/(2|s0|) | <= 17000 y^5 sqrt(GM a0),    y = (a0/S)^(1/2),

  with `A/(2|s0|) = 15 G m3 a0^2 Gamma/(2|s0|)`. In normalised form `A/(2|s0|) = (15/2) mu e0^2 G`.
- (E) If `e0 <= 1 - eta` and `S~^(3/2) >= 1000/(eta sqrt(kappa0))`, then `e(t) <= 1 - eta/2` for all
  `t`. Proof: `1 - e^2 = |s|^2/(kappa a) >= (1 - e0^2 - drop)/1.0001`, `drop = |x|/kappa <=
  24.8 y^3/sqrt(kappa) + 25091 y^6/kappa <= eta/5` (`eccentricity_threshold_arithmetic`),
  then `1 - e^2 >= eta - eta^2/4` (`eccentricity_cap_persists`).

So the constants depend on `eta` only through the floor (C), (D) and threshold (E). They do
not depend on it in (A), (B).

**Proof of (D).** `s0 >= y`, `|x| <= 25 y^3 s0` (use `y^6 <= y^5 s0`). Sqrt bounds from
`sqrt(s0^2 + x) <= s0 + x/(2 s0)` and `sqrt_lower_bound` (needs `|x| <= s0^2/2`, true by (C)
arithmetic). Error `|rho_tot|/(2 s0) + x^2/(2 s0^3) <= 17000 y^5`
(`spin_floor_error_for_s0_at_least_y`). The singular term is `12546 y^6/s0` and it is real: for
`|s0| = 0` the quantity `|s|` is `|Delta| ~ y^3`, so no bound of the form `A/(2|s0|) + O(y^5)`
holds. The floor is necessary for (D), not an artefact.

**Large `h` (the scalar steps, re-checked).** `|Lambda - 1| <= (H'^2+1)/S <= 26 rho^2/S` since
`H' = 5 rho` gives `H'^2 + 1 <= 26 rho^2` for `rho >= 1`. With `rho y <= 10^-6`:
`escape_leg_speed_drop_general_h`, `return_leg_launch_speed_general_h`,
`return_leg_speed_drop_general_h` (`vr <= v0 + 11 rho y^2`, `W <= 3.2 y`),
`angular_integral_bound_general_h` (`I2 <= 3.3 y`) and
`energy_drift_constant_general_h` (the `|h|` term `300 * 5 rho * 3.3 y^7 <= 0.005 y^6`).
So Lemma I and A keep their constants. In B the `h` enters through `H' I2` in step 3 of
section 4, which costs `y^7` and is negligible.

**Small `kappa`.** `U`, `T`, `T1`, `Psi*` have no `kappa` (section 3). Only N18 does
(`1/sqrt(kappa)`, `mu/kappa`). The condition `y^2 <= 4 kappa0 10^-12` makes those costs
`<= y^5` and keeps `a <= 1.0001` (`540 y^6 <= kappa/10^4`).

## 7. What is not shown

- **H1 and H2** are quoted (note 87 section 2). Section 3 re-derives their dependence on
  `r`, `kappa`, `mu` but takes the constants `2`, `24` of the field derivatives from note 87.
  Named `sorry`: `note_87_section_2_bounds_use_only_r_le_4`.
- **N18** is quoted (note 18 section 3). Named `sorry`:
  `note_18_primitive_bounds_have_no_eccentricity_factor`. The claim "no `e`" is note 18's own
  remark, plus my check that every bound there uses `r <= 2a` and `r|u| <= sqrt(kappa a)`.
  The first thing to audit.
- **Lemma I and the hand steps** of the leaf (concavity, monotone legs) are used as proved
  there. I rechecked the scalar parts only.
- **Corollary C** (the quartic `int P(z)(F + zF1) dz` against the true `Gamma`) is not touched.
  Scaling carries it over exactly, and the vector forms `c0, c1` of note 87 section 6 are
  polynomial in `b0, s0`, so `e0 = 0` is fine. Its constants were not tracked in the leaf and
  are not tracked here.
- Not covered: `S < 10^12 a0` (the numbers need it), outer orbits in which the third body
  is not the one far away, and anything after the return to `R = S`.
- The sign of `A(t)` is not controlled (leaf section 6).

## Files

`three_bodies/leaves/r2-g1-drift-scaling-general-range.totum.py` (runs; 2 named sorries).
