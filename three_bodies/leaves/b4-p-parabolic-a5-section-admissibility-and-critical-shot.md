# b4-p-parabolic-a5: section admissibility and the critical shot (escalation)

Serves node P1 of [LEAF_B.md](../../LEAF_B.md): locate the last outward leg on an explicit
section. Covers inventory residuals **p-parabolic-r11** (`spin_and_energy_persist_on_ascent`),
**r12** (`cone_improvement`), **r13** (`critical_shot_exists`) and **r14**
(`spin_floor_from_hit_floor`), the four named `sorry`s of
[p1-effective-section.md](p1-effective-section.md) section 6.

This file **supersedes** an earlier draft at this same path (replaced, not kept). That draft
reduced r11 to r14 to the single hypothesis **H16** (the
hand proof of [note 16](../notes/16-b-radial-graph.md), resting on
[note 15](../notes/15-b-excursion.md)) as one bundle. That reduction is sound, but it is not
minimal: three of the six things it needs from H16 are elementary, and one of the four residuals
(r11 energy half) does not need the non-elementary part of H16 at all. This file proves the
elementary part outright, reduces r13 to the single non-elementary input HS, states the remaining
inputs exactly, and proves they are load-bearing. A previous form of this file claimed that r13 was
proved from SL0 with no non-elementary input; that claim was wrong (section 5), because SL0's
hypothesis `R'^2 >= 1/R` fails on turning shots and on the critical shot's tail.

Kind: new-math (the cone estimate) plus source / computation. Status: **proved-conditional.**
`strict_closed = false`. The non-textbook inputs that remain are three named estimates HS, HT, HU
below (the spin-loss rate, the transport bound, the uniform tidal estimate); everything else is a
textbook theorem written out, an exact-rational check in the program, or an elementary
triangle-inequality / conservation step proved here. H16 is **not** subtree H (the polar band,
notes 183/184); no `h-*`, `r3-*`, `h4-*` or `CORE-H-*` file is touched. Nothing here decides P2
equality, P3 clearance, or any rational start.

Companion program:
[b4-p-parabolic-a5-section-admissibility-and-critical-shot.chem.py](b4-p-parabolic-a5-section-admissibility-and-critical-shot.chem.py)
(`uv run chemlean`: `ok (40 theorems; resting 37 on assumptions)`; `--sorries`: the same, **no
`sorry`**; `uv run ruff check` and `ruff format --check`: clean).

## 1. What the previous reduction left, and the refinement

The previous file's hypothesis H16 is the conjunction (a) to (g) of its section 2: radial bounds,
the spin-loss rate, the direction estimate, the transport bound, the uniform exterior estimates,
the critical-speed graph, and the units. Every one is stated in notes 15 or 16, whose proofs are
hand arguments under review. The previous file's four lemmas then derived r11 to r14 from H16.

The refinement separates H16 into six independent inputs, of two kinds.

Elementary, and **proved here**:

- **HE (energy band).** Over the ascent, `n eps = E - K_out - U_far <= -W/2`, so
  `eps <= -W/(2n) = -w0`; and the same identity forces `r < a` at a supposed first equality.
- **HR (radial bounds).** `-2/R^2 <= R'' <= -1/(2R^2)` on the ascent.
- **HD (direction).** `4H/sqrt(S) + a/S <= 1/512` makes every outer-to-end direction within
  `1/256` of `e`.
- **SL0 (never-turning spin integral).** On a shot with `R'^2 >= 1/R`, the total spin loss is at
  most `(256/81) Q`.

Non-elementary, and **named, not proved here**:

- **HS (spin-loss rate).** Note 15: on an excursion that turns, the pair spin changes by at most
  `(28/3) Q sqrt(1 - S/T)`; and `(28/3) Q` on a never-turning leg. Needed by r11's spin half and,
  for collision-freeness of the whole connectedness family, by r13.
- **HT (transport bound).** Note 16 section 3: on a common unresolved prefix satisfying its
  condition (2), `sqrt(S) >= 20000 C` gives `D(t) <= z(t)/1000`. Needed by r12.
- **HU (uniform tidal estimate).** Note 16 section 6: over the time `T` after the crossing, the
  pair stays `r <= a`, the tidal acceleration is at most `kappa/(4a^2)`, and the spin changes by at
  most `sigma`. Needed by r14.

The previous H16(a) contains HE and HR as conclusions; H16(c) is HD; H16(b) is HS; H16(d) is HT;
H16(e) is HU. H16(f) (uniqueness / continuity of `v*`) is not used by any of r11 to r14: the
previous file says so, and this file keeps that. H16(g) is units. (This mapping is quoted from the
earlier draft at this path, which is no longer kept, so it cannot be cross-checked here; nothing
below relies on it.)

**Result of the refinement.** r11's energy half needs only HE (proved) and conservation. r13 needs
HE and HR (proved), **HS** (for collision-freeness of the connectedness family), and textbook ODE.
r12 needs HT (plus proved HD). r11's spin half needs HS. r14 needs HU. So the non-textbook core of
r11 to r14 is exactly HS, HT, HU, with HS serving both r11's spin half and r13.

## 2. HE: the energy band, proved

Fix `G = 1`, Jacobi coordinates, unit `K = GM = 1`; write `Bp = G m_k (m_i+m_j)`,
`W = -n eps0/2`, `a = 2A/W`, `w0 = W/(2n) = -eps0/4`. Let the crossing be `R = S` with total
energy `E <= -W` and inner state `eps0 <= -w0`, `s0 = n h_c >= sigma`.

On the unresolved ascent `R' >= 0`, so `R >= S`. Let `xi_i, xi_j` be the pair-end offsets from the
pair barycentre: `m_i xi_i + m_j xi_j = 0`, `|xi_a| = (m_other/m) r < r`. The two far distances are
`d_a = |Y - xi_a| >= R - |xi_a| > R - r >= S - a`. So the far potential magnitude is at most
`Bp/(R - a) <= Bp/(S - a) <= Bp/(2 Bp/W) = W/2` whenever `S >= a + 2Bp/W`. This is the triangle
inequality only; no note-15 hand step is used. (Checked: `the_far_potential_drops_below_half_the_floor`.)

Let `K_out >= 0` be the outer kinetic energy and `U_far >= -W/2` the far potential. Conservation
gives the finite identity `n eps = E - K_out - U_far <= -W - 0 + W/2 = -W/2`. With `n > 0`,
`eps <= -W/(2n) = -w0`. (Checked: `the_pair_energy_stays_below_the_margin`,
`the_inner_energy_stays_below_the_margin_over_n`, `the_band_margin_is_a_quarter_of_the_crossing_energy`.)

The closure `r < a`: the transverse kinetic energy of the pair is `s^2/(2 n r^2)`, so
`s^2/(2 n r^2) - A/r <= n eps < -W/2`, hence `s^2 < n(2 A r - W r^2) <= n A^2/W`, since
`W (r - A/W)^2 >= 0` gives `2 A r - W r^2 <= A^2/W`. At `r = a = 2A/W` the factor
`2 A a - W a^2 = 0`, so the inequality would read `s^2 < 0`, impossible. Hence `r = a` is never
reached from `r < a`, and by continuity `r < a` for all `t` on the ascent. (Checked:
`the_energy_closure_forces_the_pair_inside_a`, `the_crossing_radius_equality_is_impossible`.) The
energy bound holds for all `t` because it holds at every first time it could fail. This is r11's
energy half, and it is unconditional.

## 3. HR: the radial bounds, proved

Two inputs: the outer specific angular momentum `h = |Y x V|` satisfies `f h <= L + s`, so
`h <= H` (the standard Jacobi decomposition of the total angular momentum; textbook, written out).
And the radial pull range. Write `Y'' = h^2/R^3 · e_rad - (g/R^2) e_rad` with `g` the pull:

    R'' = h^2/R^3 - g,     g = (1/m) sum_a m_a c_a / t_a^2,   t_a = |Y - xi_a|/R,
    c_a = cos angle(Y, Y - xi_a) = (1 + t_a^2 - p_a)/(2 t_a),   p_a = |xi_a|^2/R^2.

The cosine identity is the law of cosines in the triangle `(0, Y, xi_a)`. With `r <= a`,
`S >= 4a` and `R >= S`: `t_a >= 1 - |xi_a|/R >= 1 - a/S >= 3/4`, so `t_a^{-2} <= 16/9`; and
`c_a >= 15/16` (both `t_a >= 3/4` and `p_a <= (a/S)^2 <= 1/16`). The mass-weighted mean of `t_a^2`
is `1 + sum_a (m_a/m) p_a = 1 + mean(p_a) <= 1 + (a/S)^2 <= 17/16`, because
`sum_a m_a (Y·xi_a) = Y·(sum_a m_a xi_a) = 0`. By Jensen (`1/x` convex)
`mean(t_a^{-2}) >= 1/mean(t_a^2) >= 16/17`. Then

    g = sum_a (m_a/m)(c_a/t_a) · t_a^{-2} >= (15/16) sum_a (m_a/m) t_a^{-2}
      >= (15/16)(16/17) = 15/17,                                        (lower pull)
    g = sum_a (m_a/m)(c_a t_a) · t_a^{-3} <= sum_a (m_a/m) t_a^{-2} <= 16/9,   (upper pull)

the upper using `c_a <= 1`, the lower using `c_a/t_a = (1-u_a)/t_a` with `1-u_a >= (15/16) t_a`.
(The two scalar constants are checked: `the_two_pull_constants_are_below_their_integer_bounds`,
`the_pull_lower_bound_follows_from_the_cosine_identity`.) Now `S >= 8 H^2/3` gives
`h^2/R^3 <= H^2/R^3 <= (3/8)/R^2`, so

    R'' <= (3/8 - 15/17)/R^2 = -(69/136)/R^2 <= -1/(2 R^2),
    R'' >= -g >= -(16/9)/R^2 >= -2/R^2.

(Checked: `the_pull_range_gives_the_upper_radial_bound`,
`the_pull_range_gives_the_lower_radial_bound`.) So HR holds, from the Jacobi angular-momentum
bound and elementary geometry. This removes the note-15 radial bounds from the hypothesis.

## 4. HD: the direction estimate, derived from HR

On the ascent, `h_outer <= H` and `R'' <= -1/(2R^2)` give, integrating `-R'' >= 1/(2R^2)`,
`R'(0) - R'(t) >= (1/2) int_0^t ds/R^2`, so `int_0^t ds/R^2 <= 2(R'(0) - R'(t)) <= 2 R'(0) <=
4/sqrt(S)` since the ascent is unresolved, `R'(0)^2 <= 4/R(0) = 4/S` gives `R'(0) <= 2/sqrt(S)`,
and `R'(t) >= 0`. The direction of `Y` turns at the rate
`|Y_perp'|/R <= h_outer/R^2 <= H/R^2`, so the direction drift is at most
`H int ds/R^2 <= 4H/sqrt(S)`. An end offset `xi_a` adds at most `a/S`. Hence the outer-to-end
directions differ from `e` by at most `4H/sqrt(S) + a/S`, which is `<= 1/512 <= 1/256` under
`sqrt(S) >= 4096 H`, `S >= 1024 a`. (Checked:
`the_direction_condition_is_met_above_the_two_size_thresholds`,
`the_direction_drift_is_bounded_by_the_radial_integral`.) So HD holds; r12 no longer needs it as a
separate input.

## 5. SL0, collision-freeness, and r13: a critical shot exists given HS

**SL0.** On a shot with `R'^2 >= 1/R` the total spin loss is bounded elementarily. The pair spin
`s = n |q x u|` obeys `ds/dt = n |q x q''_tidal|`. The tidal part of `q''` is the difference of
`-G m_k X/|X|^3` at the two pair ends `X_i, X_j`, whose difference has norm at most
`(2/(R-a)^3)|X_i - X_j| = 2r/(R-a)^3`. Hence `|ds/dt| <= 2 n G m_k r^2/(R-a)^3 <=
2 n G m_k a^2/(R-a)^3`. In the scaled variables `R = Sx`, `d tau = dt/S^{3/2}`,
`Q = n G m_k a^2/S^{3/2}`, this is `|z'| <= 2/(x - a/S)^3 <= 128/(27 x^3)` (since `a/S <= 1/4`,
`x >= 1`). (Checked: `the_instantaneous_torque_bound_in_scaled_units`.) With `R'^2 >= 1/R`,
`d tau <= sqrt(x) dx`, so the total loss is at most
`int_1^inf (128/27) x^{-3} sqrt(x) dx = (128/27)(2/3) = 256/81`, in units of `Q`. (Checked:
`the_integral_of_the_scaled_torque_is_at_most_256_over_81`.) Under condition (cond Q),
`Q <= 3 sigma/56`, this is at most `(256/81)(3/56) sigma = 768 sigma/4536 < sigma/2`. (Checked:
`the_never_turning_spin_loss_stays_below_half_the_floor`.)

SL0 is a **never-turning** statement: its hypothesis `R'^2 >= 1/R` fails at every turn (`R' = 0`)
and on the critical shot's tail (`R' -> 0`), so SL0 cannot by itself make the whole connectedness
family collision-free. It is the special case used below; the general bound is HS.

**r13.** Let `I = [0, 3/sqrt(S)]`; the inner state at the section is fixed and lies in the band
`D` (`eps0 <= -w0`, `s0 >= sigma`), and only the radial speed `v` varies. For `v in I` let
`alpha(v)` be the shot. By HE, HR the outer field obeys `-2/R^2 <= R'' <= -1/(2R^2)` while
`R >= S`. **Collision-freeness** of the whole family, turning and never-turning shots alike, is
**HS**: note 15's safety inequality bounds the loss on every excursion by `(28/3) Q`, which under
(cond Q) is at most `sigma/2`, so `s >= s0 - sigma/2 >= sigma/2`; the pair spin stays bounded away
from zero and the inner state stays in a fixed compact nonradial elliptic family (note 16 section
2). SL0 does not supply this (see above); it covers only the never-turning subset.

- The slow endpoint `v = 0` turns: `R'(0) = 0`, `R''(0) <= -1/(2S^2) < 0`
  (`the_slow_endpoint_turns_immediately`), so `R'(t) < 0` for small `t > 0`. The turn set `T` is
  open by continuous dependence (textbook).
- The fast endpoint `v = 3/sqrt(S)` is a fast escape: `R'(0)^2 - 4/R = 9/S - 4/S = 5/S > 0`
  (`the_fast_endpoint_starts_outside_the_turn_region`). While `R' >= 0`, `R >= S`,
  `d/dt(R'^2 - 4/R) = 2R'(R'' + 2/R^2) >= 0` (`the_turn_region_is_exited_monotone`), so a shot in
  the fast set `F` never turns; `F` is open.
- `T` and `F` are open, disjoint (`F` has `R' > 0` afterwards; `T` has `R' < 0` somewhere), and
  `0 in T`, `3/sqrt(S) in F`. `I` is connected, so `T union F != I`; pick `v in I \ (T union F)`.
- That shot never turns (`R' >= 0` always) and never fast-escapes (`R'^2 <= 4/R` always). Here
  HS is what lets HR be used for all time: every shot of the family is defined on
  `[0, infinity)`, because the pair spin is bounded away from zero. If `R` were bounded by `L`,
  HR gives `R'' <= -1/(2L^2)` and `R'(t) < 0` eventually, a contradiction, so `R -> infinity`;
  then `R'^2 <= 4/R -> 0` (`the_middle_shot_has_a_small_radial_speed`) and the transverse speed is
  at most `H/R -> 0`. The limiting relative speed is zero.
- Such a shot has `R'^2 >= 1/R` as well: if `R'^2 < 1/R` somewhere, then
  `d/dt(R'^2 - 1/R) = 2R'R'' + R'/R^2 <= -R'/R^2 + R'/R^2 = 0` on the ascent, so
  `R'^2 <= 1/R - c` for some `c > 0`, which forces `R <= 1/c`
  (`the_slow_shot_forces_a_turn_if_it_stays_slow`); that bounds `R`, contradicting `R -> infinity`
  above. So SL0's hypothesis holds on the middle shot. The middle shot is already collision-free by
  HS; SL0 then supplies the explicit loss bound `256/81 Q < sigma/2` on it, which r13 does not
  need.

So a critical shot exists on the explicit section. This is r13, and it rests on HE and HR (proved
here), on **HS** for collision-freeness of the connectedness family, and on textbook ODE
(Picard-Lindelof existence, continuous dependence, connectedness). It does **not** rest on SL0
alone: the never-turning integral is a special case, while the family contains turning shots and
the critical shot's tail has `R' -> 0`, where `R'^2 >= 1/R` fails. HD is not used in this
argument. Uniqueness of the critical speed is H16(f) and is **not** used here; it is the interface
to P2 (section 8).

## 6. r11 spin half and r14: the two named inputs

**r11 spin half (HS).** On the actual orbit's ascent the radial speed may be slow near a turn, so
SL0's `R'^2 >= 1/R` is not available. Note 15's turning-excursion bound gives the loss
`<= (28/3) Q sqrt(1 - S/T) <= (28/3) Q`; under (cond Q), `Q <= 3 sigma/56`, this is
`(28/3)(3 sigma/56) = sigma/2`. Hence `s >= s0 - sigma/2 >= sigma/2` and `h >= sigma/(2n)`
(`the_spin_loss_leaves_half_the_floor`, `the_inner_specific_spin_stays_above_half_the_floor_over_n`).
This is r11's spin half, and it is exactly HS.

**r14 (HU).** Under `E < 0`, NOHIT with floor `d`, and HU, with
`V = 2 sqrt(2 P_pot/(d m_min))`, `sigma = n sqrt(kappa d)/4`, `T = 5 a^2 V/kappa`,
`S >= max(4a, 2 V T)`: suppose `s0 <= sigma`. Over `[0,T]` the spin is at most `2 sigma`, so
`s^2 <= 4 sigma^2` and `4 sigma^2/n^2 = kappa d/4`. With `r >= d`, `r <= a` (HU),
`4 sigma^2/(n^2 r^3) <= kappa/(4 r^2)` and the radial tide is at most `kappa/(4a^2)`, giving

    r'' <= kappa/(4r^2) - kappa/r^2 + kappa/(4a^2) <= -kappa/(2a^2).

Integrating, `r'(T) <= r'(0) - (kappa/(2a^2)) T = r'(0) - 5V/2`, while both radial speeds lie in
`[-V,V]`; this contradicts `cT <= 2V` with `cT = 5V/2 > 2V`
(`the_low_spin_centrifugal_term_is_a_quarter_of_the_kepler_term`,
`the_low_spin_radial_acceleration_is_at_most_minus_half_kappa_over_a_squared`,
`a_negative_radial_acceleration_over_T_caps_the_speed_drop`). So `s0 > sigma`. This is r14, and it
is exactly HU.

## 7. r12: the cone improvement, reduced to HT

The new estimate. Two shots share the inner state at the section and differ by `w0` in radial
speed. Write `Delta Y = z e + p`, `p` perpendicular to `e`, `w = z'`. On a common unresolved prefix
satisfying condition (2) `w >= w0/2`, `|p'| <= w/4`, note 16 section 3 gives `|p| <= z/4`,
`|Delta Y| <= 5z/4`, and — this is **HT** — `D(t) <= z/1000` for `sqrt(S) >= 20000 C`.

**Force difference.** `Y'' = -sum_a w_a (Y - xi_a)/|Y - xi_a|^3`, `w_a = m_a/m` (the standard
Jacobi reduction; textbook). For `g(X) = -X/|X|^3`, `Dg(X) = (3 l l^T - I)/|X|^3`, `l = X/|X|`,
operator norm `2/|X|^3`. The mean value theorem on the straight segments `X_{a,s}` gives
`Delta Y'' = sum_a w_a A_a (3 e e^T - I) Delta X_a + epsilon`, `A_a = int_0^1 |X_{a,s}|^{-3} ds`,
`Delta X_a = Delta Y - Delta xi_a`, and `||epsilon|| <= (6/256) sum_a w_a A_a |Delta X_a|` because
HD makes `|l - e| <= 1/256` and `|3 l l^T - 3 e e^T| <= 6|l - e| <= 6/256`. (Checked:
`the_direction_replacement_square_costs_at_most_six_over_256`.) With `beta = sum_a w_a A_a > 0`,
`(3 e e^T - I) Delta Y = 2 z e - p`, the offset term has norm `<= 2D`, and the remainder gives

    | Delta Y''/beta - (2 z e - p) | <= (6/256)(5z/4) + 3D.                    (C)

(The `3D` is the conservative remainder: note 16 writes `2D`; the offset difference also enters the
direction-replacement remainder. Both are below `z/16` with room.) Decomposing (C) along `e` and
perpendicular to it, with `D <= z/1000` (HT),

    z'' >= (31/16) beta z,     |p''| <= (5/16) beta z <= z''/5.

(Checked: `the_cone_error_is_at_most_a_sixteenth_part_of_z`,
`the_radial_cone_acceleration_keeps_thirty_one_sixteenths`,
`the_transverse_cone_acceleration_is_at_most_five_sixteenths`,
`the_fifth_fits_inside_the_cone_acceleration`.) Integrating `z'' >= 0` from `z'(0) = w0` gives
`w >= w0`; integrating `|p'|' <= |p''| <= z''/5` from `p'(0) = 0` gives
`|p'| <= (w - w0)/5 <= w/4`, so both inequalities in (2) improve strictly
(`the_improved_conditions_hold_with_room`). They hold with room at `t = 0`, so continuity extends
(2) to the whole common unresolved prefix. This is r12, reduced to HT (with HD, HR proved).
**Sharper threshold.** `D <= z/91` already suffices for the cone error
(`the_cone_error_is_at_most_a_sixteenth_part_of_z_with_the_sharp_transport`); the exact threshold is
`D <= 17z/1536`. HT's `z/1000` is stronger and is what note 16 supplies.

## 8. The obstruction: HS, HT, HU are load-bearing

Each named input is used by its residual in a way the arguments given here cannot replace, so none
can be dropped without new mathematics. The program checks the arithmetic; the reading is mine.

- **HT for r12.** The cone estimate reads `z''/beta >= 2z - [(6/256)(5z/4) + 3D]`. Without a
  transport bound, `D` can be as large as `z`, and then the bracket is `>= 2z`, so the estimate
  permits `z'' <= 0` and proves nothing (`the_cone_improvement_fails_without_a_transport_bound`).
  A bound `D = O(z)` (here `z/1000`) is therefore exactly the content of HT that the cone
  improvement needs; no weaker hypothesis replaces it, because the offset term `3D` is not
  controlled by HE, HR or HD.
- **HS for r11 spin half.** With `s0 = sigma` and a loss `L > sigma/2`, `s0 - L < sigma/2`
  (`the_spin_band_fails_without_the_loss_bound`). So the `sigma/2` band needs the loss rate; the
  elementary SL0 covers only the never-turning case and does not cover a turning leg.
- **HS for r13.** The connectedness family contains the turning shot `v = 0` and the critical
  shot's tail, so a loss bound on turning legs is what makes the whole family collision-free and
  therefore defined for all forward time; SL0 covers only the never-turning subset. This file does
  not claim that HS is *necessary* for r13: an elementary no-hit argument would replace it, but none
  is given here, so r13 is reduced to HS rather than proved elementarily.
- **HU for r14.** The contradiction needs `cT = 5V/2 > 2V` (`the_spin_floor_fails_without_the_tidal_bound`),
  i.e. it needs the tidal window of length `T` on which the radial tide is at most `kappa/(4a^2)`
  and the spin changes by at most `sigma`; without HU the radial acceleration bound
  `r'' <= -kappa/(2a^2)` is not available.

The three inputs are independent: HE, HR, HD are elementary and do not imply HS, HT or HU (each is
a dynamical estimate on a whole time interval, not a pointwise conservation or geometric bound).
So the non-textbook core of r11 to r14 is exactly {HS, HT, HU}, and the previous file's H16 is not
minimal.

## 9. The explicit S0

Let `S0` be the maximum of the computable numbers

    4a,  a + 2Bp/W,  8H^2/3,  100,  1024a,  (4096 H)^2,  (20000 C)^2  (C = 64 J B^2),
    f(9 + H^2)/W,  (56 n G m_k a^2/(3 sigma))^(2/3),  2 V T,
    (128 n G m_k a^2 T/sigma)^(1/3),  (512 G m_k a^3/kappa)^(1/3).

For `S >= S0`: HE, HR and HD hold (items 1 to 3, `the_condition_list_is_met_by_every_section_above_the_maximum`);
HT holds (item 7); the energy condition `E <= -W` holds (`the_energy_condition_is_met_above_its_threshold`);
condition (cond Q) and the tidal thresholds hold (`the_tidal_spin_condition_is_met_above_its_cube`,
`the_tidal_radial_condition_is_met_above_its_cube`); and r13 gives the critical shot, its
collision-freeness coming from HS (section 5). `S0` is computable from `(masses, G, eps0, sigma, b, d)`,
the same data HS is stated on.

## 10. Status, joins, sources, checks

**Status.** r11's energy half is proved from HE and conservation. r13 is reduced to HS: it needs
HE and HR (proved), HS (collision-freeness of the family), and textbook ODE. r12 is reduced to HT;
r11's spin half to HS; r14 to HU. The leaf is **proved-conditional**; `strict_closed = false`,
because HS, HT, HU are note 15/16 hand estimates under review, and the elementary derivations of
HE, HR, HD, SL0 are hand arguments (their scalar cores are checked).

Joins made by reading (no program checks them): (J1) the pull-range geometry of section 3 (the
cosine identity and the Jensen step), from note 15; (J2) the Jacobi angular-momentum bound
`h <= H`; (J3) HS, HT, HU are notes 15 and 16; (J4) the critical-speed graph H16(f) is unused here.
Textbook, named where used: Picard-Lindelof existence / uniqueness / continuous dependence; the
mean value theorem; `Dg(X) = (3 l l^T - I)/|X|^3`; energy and angular-momentum conservation;
`|p'|' <= |p''|`; connectedness of an interval.

Sources, with read status: [note 15](../notes/15-b-excursion.md) and
[note 16](../notes/16-b-radial-graph.md): **read in full.** [p1-effective-section.md](p1-effective-section.md),
[LEAF_B.md](../../LEAF_B.md) rows P1 to P3, [CORE-c3-p2.md](CORE-c3-p2.md) section 1,
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 8: **read.** No outside paper was read or used; no float
run is used. Nothing rests on an unread source.

**Checks.**

```sh
uv run chemlean three_bodies/leaves/b4-p-parabolic-a5-section-admissibility-and-critical-shot.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-p-parabolic-a5-section-admissibility-and-critical-shot.chem.py
```

Both report `ok (40 theorems; resting 37 on assumptions)` and list **no `sorry`**. "Resting on
assumptions" counts the `given(...)` hypotheses of the scalar theorems; it is not a missing step.
`uv run ruff check` and `uv run ruff format --check` are clean. The analysis is hand-proved above
and is not machine-checked.
