# b4-m1-margin-c1-drift-uniform-in-b: DR uniform in the launch radius B

Serves c1 (drift and one margin for all trips), node S1, and the per-trip loss
`C_L S^(-3/2)` of `r2-g1-drift-uniform-S-star`. This is the named sorry
`DR_uniform_in_B` of `r2-g1-drift-uniform-S-star` and of
`s1-escape-and-return-endpoint-hypotheses`. It feeds A2. Program:
`b4-m1-margin-c1-drift-uniform-in-b.totum.py`.

**Status: proved-conditional.** The three drift bounds, the uniform `S*` and the TAIL
statement are proved by hand for the true flow, one excursion, every launch speed and
every sign of the outer energy. The constants are free of the turn radius `B`.

What is new against the earlier attempt of this leaf: the tidal force and potential
bounds are **not** read from `s1-tidal-force-and-potential-bounds-general` any more.
They are re-derived here from the *exact* algebraic derivative norms of `F(z) = z/|z|^3`
(three checked polynomial inequalities) together with one elementary join, the
fundamental theorem of calculus along a chord. That removes the read-join to the sibling
leaf: its Taylor-remainder sorry leaves the dependency chain, replaced by the in-file
sorry `calculus_segment_bounds`, which is the *same* elementary-analysis step (the
FTC/Taylor integral remainder along the chord) applied here to the explicit derivative
norms. Since 2026-12-17 one named join remains on the critical path of DR,
`calculus_segment_bounds`: `leg_time_integral` is shown in totum without integrals (section 5,
join J-clock). The H3 averaging remainder is a third component, quoted, whose
`compact_primitive_W` step is off the DR path (H3 also keeps the note-87 octupole
constant, not re-derived here).

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| `s1-tidal-force-and-potential-bounds-general.md` | **read in full.** Its hand proof and its constants; **superseded here**: this leaf re-derives items 1, 3, 4, 5 from the exact derivative norms, so its Taylor-remainder sorry is no longer in the dependency chain. |
| `r2-g1-drift-bootstrap-nohit.md` and `.totum.py` | **read in full.** The first-failure bootstrap, the leg structure, the Beta integral, the explicit `S*`. Reused; its own named sorry `leg_time_integral` is shown by hand here and its arithmetic checked. |
| `r2-g1-drift-averaging-remainder-h3.md` and `.totum.py` | **read in full.** H3 for one excursion, any launch speed, any duration. Quoted for the H3 component; its H1 force bounds are supplied by the re-derived tidal bounds *except* the octupole constant `|T1| <= 300/R^4`, which stays note-87 based. |
| `r2-g1-drift-h-and-outer-bound-uniform.md` | **read in full.** `|h| <= h_max` from conservation of `L`. Reused. |
| `r2-g1-drift-pointwise-from-integrals.md` | **read in full.** The `a`-from-`eps` identity; stops at `S^(-3/2)` and flags `3` as a goal. Superseded on the energy exponent here. |
| `r2-g1-drift-true-exponent-sharp.md` | **read in full.** `da <= C S^-3`, `ds <= C S^(-3/2)` sharp; refutes `5/2` for the spin. |
| `b4-s1-excursions-dr-uniform.md` | **read in full.** The sibling assembly; same exponents, one sorry (`H3`). This leaf adds the self-contained tidal derivation. |
| `r2-g1-drift-uniform-S-star.md`, `r2-g1-drift-scaling-general-range.md`, `r2-g1-drift-hyperbolic-and-no-return.md` | read in full. Constants and the hyperbolic/TAIL corner. |
| `s1-spin-and-energy-drift-whole-excursion.md`, `s1-averaging-remainder-many-revolutions.md`, `s1-escape-and-return-endpoint-hypotheses.md`, `s1-far-gaps-and-pair-identity.md` | read. The objects `eps, s, G, Loss, T_tail` and the osculating threshold. |
| `CORE-c1-drift.md`, `CORE-c2-m1.md`, `README.md`, `ROUND2.md`, `LEAF_B.md`, `CONTINUE.md` | read. Status and context only; nothing rests on them. |
| notes 87, 18, 41, 89, 108 | **not read in this task.** They enter only through the leaves above. Nothing here rests on a note's wording. |
| Guardia–Martin–Paradela–Seara, arXiv:2207.14351 (GMPS) | **not read.** Only the c2 judge quotes it; no step here uses it. |

Joins that no program checks (all listed again where used):

1. **`calculus_segment_bounds`.** The fundamental theorem of calculus along the chord:
   `F(Y+h) - F(Y) = int_0^1 DF(Y+th) h dt` and the two-fold form with `D^2F`, and the
   segment bound `|Y+sq| >= (1-theta)R` on `s in [-l2,l1]`. Elementary one-variable
   calculus; shown by hand in section 2.
2. **`leg_time_integral`.** The Beta integral over one monotone leg. Elementary calculus;
   shown by hand in section 5. Since 2026-12-17 the program shows the time integral itself
   (section 5); what is left is **J-clock**: `I` is the running integral of `R^-3` (it grows at
   `R^-3` from 0 at the launch), the true `R, R', R''` on `[t0, tau]` are a motion of `lasts`
   with `R'' = A`, `A R^2 <= -m_tot/2` (radial_acceleration_sign) and `R >= S`, and the four
   theorems of section G speak of these same quantities.
3. **`compact_primitive_W`.** `W` is `C^1` on `{eps<0, s != 0}` and `K` is compact, so
   `|W|, |D_u W|` are bounded on `K`. Standard; only H3 uses it.
4. Kepler facts for the osculating ellipse with `eps < 0`: `|s|^2 = kappa a (1-e^2)`,
   `a(1-e) <= r <= a(1+e)`, `|u|^2 = kappa(2/r - 1/a)`. Textbook, not looked up.
5. Vector facts: `eps' = u.T`, `s' = q x T`, `h' = Y x U`,
   `R'' = |h|^2/R^3 - m_tot/R^2 + N.U`, `V = R' N + (h x N)/R`, `|N'| = |h|/R^2`.
   One-line derivations.
6. Conservation of total angular momentum about the centre of mass: the split
   `L = mu_in s + mu_out h`. Textbook.
7. The first-failure (continuity) argument and the extension of a maximal solution while
   all gaps stay bounded below. Standard ODE facts.
8. The mean tensor `<q q^T> = (a^2/2)[(1-e^2)P + 5 b b^T]` of the Kepler orbit, quoted
   from note 87 section 3 through the leaves; only its scalar trace is checked anywhere.
   Used only by H3.
9. Scalar arithmetic is checked in the program; it does not see vectors, flows or
   integrals. No float run was made. Nothing here is a numerical claim.

## 0. The statement, as proved

Let `G = 1`. Masses `m1, m2, m3 > 0`; the pair `(1,2)` is inner, body `3` far.
`kappa = m1+m2`, `m_tot = m1+m2+m3`, `q = x2-x1`, `u = q'`, `r = |q|`,
`Y = x3 - (m1 x1 + m2 x2)/(m1+m2)`, `R = |Y|`, `V = Y'`, `N = Y/R`, `h = Y x V`,
`s = q x u`, `eps = |u|^2/2 - kappa/r = -kappa/(2a)`.

Fix `a_hi > a_lo > 0`, `da in (0,(a_hi-a_lo)/2]`, `eta in (0,1)`, `h_max > 0`. Put

    r_min = eta a_lo / 4,     c3 = 18/sqrt(m_tot),
    K_s = 64 m3 a_hi^2,       K_h = 48 m_tot a_hi^2,
    K_eps = 32 m3 a_hi sqrt(2 kappa / r_min),
    S_geo = max(14 a_hi, 16 h_max^2/m_tot),
    D* = c3 * max( (2 a_hi^2/kappa) K_eps max(2/da, 9/a_lo),
                   20 K_s / sqrt(kappa a_lo eta),
                   2 K_h / h_max ),
    S* = max( S_geo, (D*)^(2/3), 4 a_hi, 1).

**Theorem (DR uniform in B).** Let `S >= S*`. Let `t0` be a launch: `R(t0) = S`,
`R'(t0) >= 0`, the pair `(1,2)` is the nearest, `a(t0) in [a_lo+da, a_hi-da]`,
`e(t0) <= 1-eta`, `|h(t0)| <= h_max`. Let `[t0,t1)` be the maximal interval with `R > S`
for `t in (t0,t1)`, `t1` the first return or `infinity`. Then on all of `[t0,t1]`:

* (D1) `R >= S` and the pair stays strictly nearest;
* (D2) `|a(t) - a(t0)| <= C_a S^-3 <= C_L S^(-3/2)`;
* (D3) `| |s|(t) - |s|(t0) | <= C_s S^(-3/2) <= C_L S^(-3/2)`;
* (D4) `|eps(t) - eps(t0)| <= C_e S^-3`;
* (D5) `|h(t)| <= 2 h_max`;

where

    C_e = 192 m3 a_hi^2 (1 + 2 h_max c3),
    C_a = (2 a_hi^2/kappa) C_e,
    C_s = K_s c3 = 64 m3 a_hi^2 c3,
    C_L = max(C_a, C_s).

None of `S*, C_a, C_s, C_e, C_L` contains the turn radius `B = max R`, the launch speed
`R'(t0)`, the sign or size of the outer energy, the duration, or the trip index.

If `t1 = infinity` (a final departure), then also

* (TAIL) `T_tail(t0) := int_{t0}^infinity (|da/dt| + |d|s|/dt|) dt <= C_T c3 S^(-3/2)` and
  `Loss(t0) <= C_L' T_tail(t0) <= C_L' S^(-3/2)`, with `C_L'` free of `B` and of the
  launch speed. (`Loss = 2 s_max ds + kappa d^2 da/a_lo^2` is bounded by
  `max(2 s_max, kappa d^2/a_lo^2) T_tail`, so the two tail integrals are enough.)

## 1. Corrections to the task wording

The task asks for "`a` and `|s|` change by at most `C_L S^(-3/2)` and the pair energy by
`O(S^-3)`". That is what is proved. Three readings, none weakening it.

1. **`S*` depends on the data, not on `B`.** `S*` is a function of the masses, `a_lo, a_hi,
   da, eta, h_max`. This is the whole point: `B` grows along unbounded returns and must not
   enter.
2. **The launch is admitted on the shrunk interval** `[a_lo+da, a_hi-da]`, exactly what
   `r2-g1-drift-uniform-S-star` and `s1-escape` use. (D2) itself holds on all of `[t0,t1]`;
   the shrunk interval only guarantees `a` stays in `[a_lo, a_hi]`.
3. **`C_L` is not sharper than it must be.** `C_a` is third order, so (D2) holds with
   `C_a S^-3`; it is reported as `C_L S^(-3/2)` to match the task. `C_s` is the true order
   and cannot be improved (`r2-g1-drift-true-exponent-sharp`).

The exponent `3/2` for the spin is sharp; the exponent `3` for the energy is not claimed
sharp. This confirms the S1 leaf's guess and refutes the `5/2` in the original task text
for the spin change.

## 2. The tidal force and potential bounds, re-derived

This is the new content. Write `theta = 1/2`, `s_theta = 1 - theta = 1/2`, and
`F(z) = z/|z|^3`. The exact norms of its derivatives are polynomial inequalities in
`c = n.w`, `n = z/rho`, `|w| = 1`:

* `DF(z) = (Id - 3 n n^T)/rho^3`, so `DF(z)w = (w - 3 c n)/rho^3` and
  `|DF(z)w|^2 = 1 + 3 c^2 <= 4`: `||DF(z)|| = 2/rho^3`. (checked: `first_derivative_norm`)
* `D^2F(z)[h,h]` with `|h| = 1`: writing `h = c z + w`, `w` orthogonal to `z`, one gets
  `D^2F[h,h] = (9 c^2 - 3) z - 6 c w`, so `|D^2F[h,h]|^2 = 45 c^4 - 18 c^2 + 9 <= 36`:
  `|D^2F(z)[h,h]| <= 6 |h|^2/rho^4`. (checked: `second_derivative_norm`)
* `|D^3F(z)[h,h,h]| <= 24 |h|^3/rho^5`, via the Gegenbauer coefficients
  `C2 = (15 c^2-3)/2`, `C3 = (15 c-35 c^3)/2` and `C3^2 + 2c C3 C2 + C2^2 <= 16`.
  (checked: `third_derivative_norm`; only H3's octupole uses this.)

The equations are `q'' = -kappa q/r^3 + T`,
`T = m3[F(Y - l2 q) - F(Y + l1 q)]` (`l1 = m2/kappa`, `l2 = m1/kappa`), and
`Y'' = -m_tot[l2 F(Y + l1 q) + l1 F(Y - l2 q)]`.

**`|T| <= C1 r/R^3`, `C1 = 2 m3/s_theta^3`.** `T = -m3 int_{-l2}^{l1} DF(Y+sq) q ds`,
and `|Y+sq| >= (1-theta)R` on `s in [-l2,l1]`. So `|T| <= m3 * (interval length 1) *
(2/((1-theta)R)^3) * r = 2 m3 r/((1-theta)^3 R^3)`. At `theta = 1/2`, `C1 = 16 m3`.
(checked: `tidal_constants_at_half`)

**`|Y'' + m_tot N/R^2| <= C3 r^2/R^4`, `C3 <= (3/4) m_tot/s_theta^4`.** The linear terms
`l2 DF(Y) l1 q - l1 DF(Y) l2 q` cancel; what is left is `l2 rem(l1 q) + l1 rem(-l2 q)`
with `|rem(h)| <= (1/2) 6 |h|^2/((1-theta)R)^4`. So
`|.| <= 3 m_tot l1 l2 r^2/((1-theta)^4 R^4) <= (3/4) m_tot r^2/((1-theta)^4 R^4)`. At
`theta = 1/2`, `C3 <= 12 m_tot`. (checked: `tidal_constants_at_half`)

**`|Psi*| <= C4 r^2/R^3`, `C4 = C1/2`.** With `Psi* = int_0^1 T(tq,Y).q dt` and the `|T|`
bound at `tq`, `|Psi*| <= int_0^1 C1 t r^2/R^3 dt = C1 r^2/(2R^3)`. At `theta = 1/2`,
`C4 = 8 m3`. (checked)

**`|grad_Y Psi*| <= C5 r^2/R^4`, `C5 = 3 m3/s_theta^4`.** `grad_Y Psi*` is
`m3[(psi(-l2)-psi(0))/l2 + (psi(l1)-psi(0))/l1]`, `psi(s) = grad phi(Y+sq)`, `phi = 1/|z|`.
The linear parts cancel and each difference is bounded by `(l^2/2) sup|psi''|` with
`sup|psi''| = sup|D^2F(Y+sq)[q,q]| <= 6 r^2/((1-theta)R)^4`. So `|grad_Y Psi*| <=
3 m3 r^2/((1-theta)^4 R^4)`. At `theta = 1/2`, `C5 = 48 m3`. (checked)

**`grad_q Psi* = T`.** `Psi* = int_0^1 T(tq,Y).q dt = Phi(q,Y) - Phi(0,Y)`, `grad_q Phi = T`
(a Hessian), so `grad_q Psi* = T`. This is the identity that makes the energy a potential
difference (section 6).

All four bounds and the potential identity come from (i) the exact derivative norms,
(ii) the fundamental theorem of calculus along chords, and (iii) the segment bound. That
single elementary join is `calculus_segment_bounds`. Its two-fold form
(`int_0^1 (1-t) D^2F(Y+th)[h,h] dt`) is the integral-remainder form of Taylor's theorem
along the chord, so it is the *same* elementary-analysis step as the sibling leaf's
Taylor-remainder sorry; the difference is only that here it is applied directly to the
explicit algebraic derivative-norm bounds rather than invoked as an abstract theorem for
a map. Nothing here is machine-checked; both are unshown analysis.

## 3. The uniform `|h|` bound at every launch (D5)

This is `r2-g1-drift-h-and-outer-bound-uniform`, Theorem U, and it does not depend on `B`.
In the centre-of-mass frame `L = mu_in s + mu_out h`, `mu_in = m1 m2/kappa`,
`mu_out = kappa m3/m_tot`, so `mu_out |h| <= |L| + mu_in |s|`. For the osculating ellipse
with `eps < 0`, `|s|^2 = kappa a (1-e^2) <= kappa a <= kappa a_hi` at a launch. Hence

    h_max := ( |L| + mu_in sqrt(kappa a_hi) ) / mu_out

at **every** launch of **every** trip, from `|L|`, the masses and `a_hi` alone. No turn
radius, launch speed, outer energy, time or trip index enters. Take the max over the three
choices of far body. (checked: `h_bound_from_conservation`)

Inside one excursion we need `|h| <= 2 h_max`, not only at the launch. The bootstrap
(section 5) gives `| |h(t)| - |h(t0)| | <= K_h c3 S^(-3/2)`; the budget
`K_h c3 S^(-3/2) <= h_max/2` is one term of `D*`, so `|h| <= 3 h_max/2 < 2 h_max`. (checked:
`h_persists_as_two_hm`)

## 4. The radius `S*`, independent of `B` (D1)

`S*` is the finite max in section 0; each entry is a function of `(masses, a_lo, a_hi, da,
eta, h_max)`. The only place an outer turn radius, launch speed or outer energy could
enter is the outer motion, and it does not. On a good interval the radial acceleration is

    R'' = -m_tot Lambda / R^2,    Lambda = 1 - |h|^2/(m_tot R) - R^2 N.U/m_tot,   U = Y'' + m_tot N/R^2.

With `|h| <= 2 h_max` and `|U| <= 12 m_tot r^2/R^4`, `r <= 2 a_hi`:
`|h|^2/(m_tot R) <= 4 h_max^2/(m_tot S) <= 1/4` once `m_tot S >= 16 h_max^2`, and
`R^2 |N.U|/m_tot <= 48 a_hi^2/S^2 <= 1/4` once `S >= 14 a_hi` (`192 <= 196`). So
`Lambda >= 1/2`, `R'' <= -m_tot/(2R^2) < 0`. (checked: `radial_acceleration_sign`)

Consequences, none of which contains `B`:

* `R'` strictly decreases, so `R` turns at most once; each leg is monotone.
* **No bounded non-returning leg.** A leg at `R >= S` that never returns and never turns
  is impossible: on it `R <= B` and `R'' <= -m_tot/(2B^2) < 0`, a fixed negative
  acceleration, so `R` falls to `S` in finite time. The exactly circular case is also
  excluded, since `R'' < 0` there too. So the "stays at `R >= S` forever, bounded" corner
  is empty, not merely outside the lemma. (checked: `no_bounded_nonreturn_leg`)
* On a monotone leg `v^2 >= m_tot(1/R - 1/B)` (`1/B = 0` if the leg never turns): on the
  outward leg `v^2(R)/2 = int_R^B |R''| drho >= (m_tot/2)(1/R - 1/B)`, and the inward leg
  is the same. This uses neither `R'(t0)` nor the sign of the outer energy.

Then `int_{t0}^{tau} R^(-3) dt <= c3 S^(-3/2)` for every good `tau` (section 5). Every
bootstrap budget has the form `delta <= b/K` with `delta = c3 S^(-3/2)`; the finite max is
`D*`, and `S_geo`, the threshold `4 a_hi` (so `r < 2 a_hi <= R/2`), and `1` are added.
So `S*` is independent of `B`. (checked: `S_star_budgets_can_be_met`)

## 5. The `a` and `|s|` drift, and the Beta integral (D2, D3)

This is the first-failure bootstrap of `r2-g1-drift-bootstrap-nohit`, constants rechecked.
Say `t` is *good* on `[t0,t]` if `a in [a_lo,a_hi]`, `1-e >= eta/4`, `|h| <= 2 h_max`,
`R >= S`. At `t0` all four hold strictly. On a good interval the re-derived bounds give
`|T| <= 16 m3 r/R^3`, `|U| <= 12 m_tot r^2/R^4`, and the two force rates

    |eps'| = |u.T| <= K_eps / R^3,     |s'| = |q x T| <= K_s / R^3.

*Spin.* `| |s|(t) - |s|(t0) | <= int |s'| <= K_s int R^-3 <= K_s c3 S^(-3/2) = C_s
S^(-3/2)`. This is (D3). (`s` is `C^1` while the pair does not collide, so no derivative of
`|s|` at `s = 0` is taken.) (checked: `spin_drift_constant`)

*Energy and axis.* The crude `|eps'| <= K_eps/R^3` gives `|eps-eps0| <= K_eps c3 S^(-3/2)`
and, with `kappa(a-a0) = 2 a a0 (eps-eps0)`, `delta_a <= min(da/2, a_lo/9)`: `a` stays in
`[a_lo+da/2, a_hi-da/2]`, strictly inside the good set. So the good set is closed and open
in `[t0, min(t1,T_max))`, hence all of it, and the solution does not end early (section 8).
This gives (D1). (checked: `axis_drift_constant`, `axis_is_third_order_in_y`)

*The Beta integral.* On one monotone leg `dt = dR/|v|` and `v^2 >= m_tot(1/R - 1/B)`.
Substituting `R = B x` (`x0 = S/B`),

    int_leg R^(-3) dt <= m_tot^(-1/2) B^(-3/2) int_{x0}^1 x^(-5/2)(1-x)^(-1/2) dx.

Split at `1/2`. On `[x0,1/2]`, `(1-x)^(-1/2) <= sqrt 2`, giving `sqrt 2 (2/3) x0^(-3/2)`. On
`[1/2,1]`, `x^(-5/2) <= 2^(5/2) = 4 sqrt 2` and `int (1-x)^(-1/2) = 2 sqrt(1/2)`, giving
`2^(5/2) * 2 sqrt(1/2) = 8`. So the leg is `<= (2 sqrt 2/3) S^(-3/2) + 8 B^(-3/2) <=
(2 sqrt 2/3 + 8) S^(-3/2) <= 9 S^(-3/2)`, and two legs give `18 S^(-3/2)/sqrt(m_tot) = c3
S^(-3/2)`. (checked: `beta_integral_split_arithmetic`; the bound itself is
`leg_time_integral`, hand, a sorry only because totum has no integrals.) The exponent
`3/2` here is sharp (`r2-g1-drift-true-exponent-sharp`).

*Checked without integrals (2026-12-17).* totum 0.6.0 cannot take the integral to `x = 1`,
where `(1-x)^(-1/2)` has no value. So the program shows the time integral directly, on both
legs at once. Put `u = R' sqrt(R/m_tot)` and

    P = 2 u / ( sqrt(m_tot) R^(3/2) sqrt(1 + u^2) ) = 2 R' / ( sqrt(m_tot) R sqrt(m_tot + R'^2 R) ).

Along the motion, with `A = R''`,
`P' = R^-3 [ (2/(1+u^2)^(3/2)) (A R^2/m_tot + u^2/2) - 3 u^2/sqrt(1+u^2) ]`. Where
`A R^2 <= -m_tot/2` this is at most `-R^-3 (1 + 2u^2 + 3u^4)/(1+u^2)^(3/2) <= -R^-3`, as
`(1 + 2u^2 + 3u^4)^2 >= (1 + u^2)^3`. So `I + P` never rises, `I' = R^-3`
(`the_clock_integral_and_its_potential_never_rise`, a `lasts`). At the launch `I = 0` and
`P <= 2/(sqrt(m_tot) S^(3/2))` for every launch speed (`a_launch_starts_below_the_top`); at any
later time `P >= -2/(sqrt(m_tot) S^(3/2))` (`the_clock_potential_stays_above_minus_the_top`). So
`int_{t0}^{tau} R^-3 dt <= 4 S^(-3/2)/sqrt(m_tot) <= c3 S^(-3/2)` for every good `tau`, on a
returning or a final leg (`the_clock_integral_is_at_most_c3_S_to_the_minus_three_halves`). This
needs only `R'' <= -m_tot/(2R^2)` and `R >= S`: no Beta integral, no change of variable, no
end at the turn. The constant `4` is below the `18` of the two Beta legs, so `c3` stands.

## 6. The pair energy drift is `O(S^-3)` (D4)

This is the step assembled here; `r2-g1-drift-pointwise-from-integrals` stops at
`S^(-3/2)` and flags `3` as a goal. Along the true motion `eps' = u.T` and `T = grad_q
Psi*`, so, with `Psi*` the exact tidal potential,

    d/dt Psi*(q(t),Y(t)) = grad_q Psi*.u + grad_Y Psi*.V = eps' + grad_Y Psi*.V,

hence `eps(t) - eps(t0) = Psi*(t) - Psi*(t0) - int_{t0}^{t} grad_Y Psi*.V dt`. On a good
interval `r <= 2 a_hi <= R/2`, and section 2 gives `|Psi*| <= C4 (2 a_hi)^2 R^-3`,
`|grad_Y Psi*| <= C5 (2 a_hi)^2 R^-4`. So `|Psi*(t)-Psi*(t0)| <= 2 C4 (2 a_hi)^2 S^-3`. For
the integral, split `V = R' N + (h x N)/R`, so `|V| <= |R'| + |h|/R` (checked: `speed_split`).
On each monotone leg `|R'| dt = |dR|`, so

    int |R'| R^-4 dt <= 2 (1/3) S^-3 = (2/3) S^-3

(two legs; `int_S^infinity R^-4 dR = (1/3) S^-3`). And, with `|h| <= 2 h_max` (D5) and
`int R^-3 <= c3 S^(-3/2)`,

    int |h| R^-5 dt <= 2 h_max S^-2 int R^-3 <= 2 h_max c3 S^(-7/2) <= 2 h_max c3 S^-3.

Therefore `int |V| R^-4 dt <= (2/3 + 2 h_max c3) S^-3` and

    |eps(t) - eps(t0)| <= [ 2 C4 (2 a_hi)^2 + C5 (2 a_hi)^2 (2/3 + 2 h_max c3) ] S^-3
                        = 192 m3 a_hi^2 (1 + 2 h_max c3) S^-3 = C_e S^-3.

(checked: `energy_drift_constant`, `outer_radial_integral`,
`tangential_integral_is_higher_order`.) All constants: `2*8*4 = 64`, `48*4 = 192`,
`192*(2/3) = 128`, `64+128 = 192`, `192*2 = 384`. No `B`, `v0`, outer energy or duration
appears. Why this beats `S^(-3/2)`: `eps - Psi*` has derivative `-grad_Y Psi*.V =
O(R^-4 |V|)`, and the radial part integrates exactly as `dR`; the `|h|` term is one power
higher. From (D4) and `kappa(a-a0) = 2 a a0 (eps-eps0)` with `a, a0 <= a_hi`,
`|a-a0| <= C_a S^-3`, which is (D2).

## 7. The averaging remainder H3 (auxiliary)

This is `r2-g1-drift-averaging-remainder-h3`, quoted. In the normalised units `a_0 = 1`,
with `mu = 1 - kappa`, `e_0` the launch eccentricity, `b_0` the launch eccentricity
vector, `s_0` the launch spin, and `G(t) = int_0^t (N.i)(N.j) dt/R^3`
(`i = b_0/e_0`, `j = (s_0/|s_0|) x i`), the true flow satisfies, on the whole excursion,

    | |s(t)|^2 - |s_0|^2 - 15 mu |s_0| e_0^2 G(t) | <= C S^(-5/2),

with `C` depending on the masses and the compact inner set `K` only, and **not** on the
apogee `B`, the launch speed `v_0`, the escape speed, or the duration (so not on the number
of inner revolutions). The mechanism is one integration by parts: `q q^T - <q q^T>` has
zero mean over each inner period, so it is the Kepler derivative of a bounded primitive
`W`; the weight `R^-3 N (x) N` varies on the slow outer time scale. The force inputs of
that leaf are supplied here by the re-derived tidal bounds (section 2): its `|T|`, its
`|Lambda - 1|` and the element rates. Its octupole constant `|T1| <= 300/R^4` stays note-87
based; the third-derivative norm behind it is checked here as `third_derivative_norm`.

Two open points in the earlier `s1-averaging-remainder-many-revolutions` are closed by that
leaf: hypothesis (V) (`|V|^2 <= K_V/R`) is not needed -- its role is played by the exact
`|N'| = |h|/R^2` and by `int |R'| R^-4 = int |dR| R^-4`; and the clock integral `(I)` holds
for one excursion of any duration, hyperbolic included, because `R'' < 0` and `R` has at
most one turn. Its remaining unshown steps are `compact_primitive_W` and the note-87 force
bounds (its octupole constant is not re-derived here). This is the **only** place
`compact_primitive_W` enters, and it is not on the DR path.

This exponent `5/2` is the size of the **residual** after subtracting the leading secular
term, not of the net spin change: the net change `15 mu |s_0| e_0^2 G` is itself
`O(S^(-3/2))` and sharp. DR for the spin is therefore `S^(-3/2)`; H3 is the refinement used
where the leading term vanishes.

## 8. Hyperbolic and zero-energy legs, TAIL, and the closure

The bootstrap of section 5 is on the true flow and never looks at the sign of the outer
energy or at the launch speed: it uses only `R'' = -m_tot Lambda/R^2` with `Lambda >= 1/2`,
which holds for both. So the hyperbolic (`E > 0`) and zero-energy (`E = 0`) legs are not a
separate case; (D1) to (D5) hold on them with the same constants. This is stronger than
`r2-g1-drift-hyperbolic-and-no-return`, which had to pass from an exact Kepler outer arc to
the true perturbed one through a named sorry; here the re-derived bounds work on the true
flow directly, so that perturbation join is not needed.

*Closure.* Let `delta := c3 S^(-3/2)`, so `S >= (D*)^(2/3)` gives `c3 S^(-3/2) <= c3/D*` and
each term of `D*` becomes a budget `delta <= b/K` with `b/K <= 1`. The energy/axis, spin and
angular-momentum drifts are then `<= K_eps delta`, `<= K_s delta`, `<= K_h delta`, each
strictly inside its good-set bound. The set of good `tau` is closed (the conditions are
closed, `r >= r_min > 0`) and open (the inequalities are strict at a good `tau`), so it is
all of `[t0, min(t1, T_max))`. The solution does not end early: positions and velocities are
bounded and the gaps bounded below, so the vector field is bounded and Lipschitz on the
orbit and the solution extends. Hence (D1) to (D5). Far gaps are `>= R - 2 a_hi >= 12 a_hi
> r`, so the pair stays strictly nearest.

*TAIL.* Let `t1 = infinity` and the final leg satisfy (D1) to (D5). On it `|eps'| = |u.T|
<= C R^-3`, `|d|s|/dt| <= |s'| <= C R^-3`, so

    T_tail(t0) = int_{t0}^infinity (|da/dt| + |d|s|/dt|) dt <= C_T int_{t0}^infinity R^-3 dt
               <= C_T c3 S^(-3/2),

and the tail of a convergent integral tends to `0`. The hand-over loss is `Loss(t0) <= C_L'
T_tail(t0) <= C_L' S^(-3/2)` (as in section 0: `Loss` is bounded by `max(2 s_max, kappa
d^2/a_lo^2)` times the two tail integrals), `C_L'` free of `B`, `v0`, outer energy. This is
TAIL.

## 9. What is shown and what is not

Shown by hand (given the joins), for the true flow, one excursion, every launch speed,
every outer energy sign:

1. (D1) the leg structure and `R >= S`, by `Lambda >= 1/2`, the empty non-return corner and
   the Beta integral.
2. (D2) `|a-a0| <= C_a S^-3 <= C_L S^(-3/2)`, from (D4) and `a(eps)`.
3. (D3) `| |s|-|s0| | <= C_s S^(-3/2)`, from `s' = q x T`.
4. (D4) `|eps-eps0| <= C_e S^-3`, from the re-derived tidal potential and the outer integrals.
5. (D5) `|h| <= 2 h_max`, from conservation of `L`.
6. `S*, C_a, C_s, C_e, C_L` independent of `B`, launch speed, outer energy, trip index.
7. (H3) the `S^(-5/2)` averaging residual, uniform in launch speed and number of revolutions
   (quoted; its residual `compact_primitive_W`).
8. (TAIL) for a final departure, `T_tail(t0) <= C_T c3 S^(-3/2)` and `Loss(t0) <= C_L'
   S^(-3/2)`.

The **tidal bounds are re-derived, not read**: from the exact derivative norms
(`first_derivative_norm`, `second_derivative_norm`, `third_derivative_norm`) and the single
elementary join `calculus_segment_bounds`. This is the improvement on the earlier attempt.

Not shown; named in the program:

* **`calculus_segment_bounds`** (hand): FTC along the chord, giving items 1, 3, 4, 5 and
  `grad_q Psi* = T`. Elementary one-variable calculus; the only analysis behind the tidal
  bounds. *Tried in totum 0.6.0 on 2026-12-17, not closed.* The route is `mean_value` of
  `e . F` along the chord (`along_segment`), with the operator bound of `DF` in its rate proof.
  The first step is refused: for `e, q, z` in space,
  `show(4 |e|^2 |q|^2 |z|^4 - (e.q |z|^2 - 3 (e.z)(z.q))^2 >= 0)` says "cannot show ... for
  every case", also with its exact sum of squares `|e x v|^2 + 3 |e|^2 |z|^2 |z x q|^2`
  (`v = q |z|^2 - 3 z (z.q)`, checked at random points) given in `using`, and even
  `show(|e x v|^2 >= 0)` alone is refused (degree 8 in 9 unknowns). The scalar form in `c`
  (`first_derivative_norm`) is checked; the step from vectors to `c` is what totum cannot take.
* **`leg_time_integral`**: shown in the program since 2026-12-17, up to J-clock (section 5).
  Before, the Beta integral by hand, a sorry only because totum had no such integral.
* **`compact_primitive_W`** (hand): `W` is `C^1` on `{eps<0, s != 0}` and `K` is compact, so
  `|W|, |D_u W|` are bounded. Standard; only H3 rests on it.

Not re-derived: item 2' of the tidal theorem (the octupole constant `C2'`), used only by
H3's Step 1. The third-derivative norm behind it is checked (`third_derivative_norm`); its
constant is the sibling leaf's, note-87 based.

**The precise obstruction to strict closure.** totum checks scalar polynomial and
arithmetic facts only. It has no integrals, no derivatives, and no vector calculus, so
every analytic step (FTC, the Beta integral, the smoothness and compactness of `W`) is
outside the language by design. A machine-checked closure would need those rules added to
totum (a separate PR, with its part in `certificates.py`, tests and an ADR); it is not a
gap in the mathematics. What *is* checked here: every algebraic derivative norm, every
constant assembly, the Beta-integral split arithmetic, the `S*` budget form, and the
exponent bookkeeping.

Not claimed: the sign of the leading spin term `A(t)` (note 87 sections 7 and 8, not read);
anything about the next close encounter; that the inner pair stays in `K` beyond (D1) to
(D5).

## 10. What this does for c1 and A2

* It discharges `DR_uniform_in_B` in `r2-g1-drift-uniform-S-star`: with `ds <= C_s
  S^(-3/2)` and `da <= C_a S^-3`, the one-trip loss is `Loss(S) <= C_L S^(-3/2)` with `C_L`
  free of `B` and of the trip index, so `S_0 = max(S*, (4 C_L/j_*)^(2/3), 2 a_hi + d)` is a
  single radius for every trip. The re-entry margin is at least `3 j_*/4`.
* It discharges the DR sorry of `s1-escape-and-return-endpoint-hypotheses`, with
  `gamma = 3/2` (not `5/2`), and its TAIL hypothesis for a final departure.
* Wired 2026-12-17: `dr_uniform_in_B` is called by `DR_uniform_in_B` of
  `b4-m1-margin-a2-margin-iff-bounded-diameter`, by `drift_over_excursion` of
  `s1-escape-and-return-endpoint-hypotheses` and by `the_drift_input_DR` of
  `b4-s1-excursions-parent-assembly`. Each lists its match (J-DR); the three DR steps of the tree
  now rest on the one `sorry` `calculus_segment_bounds` here; since the merge of section 12, on
  the two sorries of `s1-tidal-force-and-potential-bounds-general`, already in the tree.
* **What it does not do** (the remaining interface to A2 and a closed c1): the fresh launch
  margin `J >= j_*` at every launch, the uniform `a_lo, a_hi`, and a compact-phase floor.
  These are (O1) to (O4) of `r2-g1-drift-uniform-S-star` and belong to S2 and M1
  (`m1o-reentry-same-pair-gap-floor`, `c1-a2`). A sum over trips still diverges; the point
  of the uniform `S*` and `C_L` is that a single `S` works for all trips and no sum is
  needed once each launch is admitted afresh. Whether some rational start is in M1 with such
  fresh margins is not decided here and is not this lemma's claim.

## 11. Checks

    uv run totum three_bodies/leaves/b4-m1-margin-c1-drift-uniform-in-b.totum.py
    # -> DR uniform in B checked; tidal bounds re-derived
    # -> not finished (25 theorems; resting 3 on agreement, 7 on sorry, 14 on assumptions)

    uv run totum --sorries three_bodies/leaves/b4-m1-margin-c1-drift-uniform-in-b.totum.py
    # -> lists exactly: calculus_segment_bounds, leg_time_integral, compact_primitive_W

2026-12-17, totum 0.6.0: `not finished (29 theorems; resting 1 on agreement, 6 on sorry, 19 on
assumptions)`, about 10 s; `--sorries` lists `calculus_segment_bounds` and
`compact_primitive_W`. `dr_uniform_in_B` waits only on `calculus_segment_bounds`; it no longer
calls the Beta arithmetic, a numerical agreement. Before that date,
`dr_uniform_in_B` waited only on `calculus_segment_bounds` and `leg_time_integral`;
`compact_primitive_W` is reached only through `averaging_remainder_H3` (the H3 component).
The program checks the derivative norms `1 + 3 c^2 <= 4` and `45 c^4 - 18 c^2 + 9 <= 36`
and `C3^2 + 2c C3 C2 + C2^2 <= 16`; the tidal constants at `theta = 1/2`; the energy
constant `192 m3 a_hi^2 (1+2 h_max c3)`; the outer radial and tangential integrals; the
speed split; the axis and spin constants; the drift orders `y^6 <= y^3`, `y^7 <= y^6`; the
`h` bound and its persistence to `2 h_max`; `Lambda >= 1/2`; the empty non-return corner;
the `S*` budget form; and the Beta-integral split arithmetic. It does not see vectors, flows
or integrals; those are the joins listed at the top. Only the two owned files were written;
nothing was committed.

## 12. Merge with the sibling leaf (2026-12-17)

`calculus_segment_bounds` is no sorry of its own any more. It calls
`taylor_remainder_and_segment_steps` of `s1-tidal-force-and-potential-bounds-general`, whose
items 1 to 6 hold for every `0 < theta < 1` and all masses (the segment bound and
`grad_q Phi = T` are checked there; (A), (B) and the integrals of items 1 to 6 are its two
named sorries). Join **J-tide** (top of the program): the objects are the same (`T`, `Y''`,
`Psi*`, `l1 = m2/kappa`, `l2 = m1/kappa`, `r <= theta R`), and at `theta = 1/2` its items 1,
3, 4, 5 and 6 are (1), (3), (4), (5) and `grad_q Psi* = T` here with the same constants
(`C3 = 3 m_tot l1 l2/s^4 <= 12 m_tot`). The sibling's claim is stronger (every theta, items 2
and 2' too), so the merge asks for more, never less. totum 0.6.0: `not finished (29 theorems;
resting 1 on agreement, 6 on sorry, 20 on assumptions)`, about 22 s (it loads the sibling,
12 s); `--sorries` lists `compact_primitive_W` and the sibling's two sorries.
