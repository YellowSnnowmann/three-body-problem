# h314-slow-drift-per-revolution: the action of the normal form drifts by O(p^N)

Leaf of H31 in [LEAF_B.md](../../LEAF_B.md), kind new-math. It makes
precise the sentence "for any prescribed finite N they are O_d(p^N) per
revolution" in [note 184](../notes/184-b-polar-band.md), section 1, and
the construction behind it in [note 183](../notes/183-b-polar-torque.md),
section 1, eq (1). It serves H32 and H33.

**Verdict: proved-conditional, with a correction.** (Adversarial check: the buffer exponent was
written `p^(N-3)` and is `p^(3-N)` outer periods; `Omega_d` now states the safe-prefix and
near-circular conditions that the proof used.) The claim is true
once its two quantities are named correctly (section 1). Every step of
the argument is shown, by hand or by totum, except the analytic
estimates listed as J2 to J5 and J9 below (J7 is shown from J2 to J4 since
2026-12-17). Those are read or by hand,
and no program checks them. `sorry` names each. J6 is checked in leaf
h311 since 2026-12-17. J5's rotation half is leaf h21's open step, called
here, and its E half is a definition (2026-12-17). The correction:

- The drift is a statement about the action `t'` of the **new**
  coordinates, not about the osculating `t` of the original ones. The
  osculating `t` oscillates by an amount of order p^4 on every revolution,
  and this does not shrink with N (section 8).
- The estimate holds for every time interval, at rate O(p^N) per unit
  time. A revolution is the special case. The length of the traverse
  does not enter.
- The constants depend on d and N. Nothing is claimed uniform in d.

## Joins by reading (no program checks these)

- **J1 (setting, note 95 section 1, note 52 sections 1 and 2, read).**
  In the units of note 95, `H = eps + rho B - Psi`, with `eps = -1/(2 I^2)`
  the inner energy, `B = |V|^2/2 - K/R`, `Psi = lambda F(Y, q)`,
  `F = alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R`. The pairs
  `(q, u)` and `(Y, rho V)` are canonical. The flow of `Hi = eps`
  divided by its frequency `omega = I^-3` is a circle action of
  period 2 pi (the Kepler flow in mean anomaly, regular at circles).
  It commutes with simultaneous rotations. Tubes are the invariant
  complex neighbourhoods of note 52 section 2.
- **J2 (one step, note 52 section 2, read, not re-derived).** The
  estimates of section 3 below: the average and the primitive lose no
  width, and the pullback by a time-one flow costs one inverse width.
  Their proof there is by Cauchy estimates on nested tubes with finite
  atlases for the direction sphere.
- **J3 (the band fits the hypotheses, notes 183 section 1, 184 section 1,
  note 52 section 1).** On a fixed invariant compact set `Kd` (for
  each d) that contains the whole traverse, in the scaled outer chart
  `xi = p^2 Y`, `zeta = V/p`: `m(rho B) <= b1 p^3` and
  `||U|| <= d1 p^6`, `U = -Psi`, with `b1, d1` independent of p. The
  set uses only: `1 - |A|^2 >= d/(rho K)`, `1/4 <= |xi| <= rho K/d`,
  `|zeta|^2 <= 8K` (all shown in section 2 from J8), and the inner
  ellipse near circular, `|b| <= C d p^2`, `I - 1 = O(d p^2)`
  (note 184 section 1, quoting note 89 (3)).
- **J4 (commutations).** The action `I = sqrt(a)` commutes with every
  outer variable and with `Hi`. Hence `{I, rho B} = 0`, and `{I, Z} = 0`
  when `{Hi, Z} = 0` (as `I` is a function of `Hi`). `dI` is bounded on
  the tubes.
- **J5 (symmetry).** `H` is invariant under simultaneous rotation. So
  are `Hi`, `rho B`, `U`, the circle action, the average and the primitive
  of note 52 section 2, and thus every generator. Since 2026-12-17 this
  half is the open step `the_total_spin_is_kept_exactly` of
  [leaf h21](h21-equivariant-normal-form.totum.py), which the program calls:
  the same generators and the same `L o P = L`. The other half, `E = H o P`
  (section 6), is a definition: `D` is what the steps leave, so
  `H o P = Hi + rho B + Z + D`, and `(H o P)(x') = H(P(x')) = E`.
- **J6 (the tide).** `dPsi/dY = O(r^2/R^4)` for `r <= R/2`. Proof in
  section 7. Checked since 2026-12-17 in [leaf h311](h311-floor-small-eccentricity.totum.py):
  `|dF/dY| <= (1803/18) alpha beta r^2/R^4`, so `|dPsi/dY| <= (1803/18) gamma r^2/R^4`,
  with the joins by reading of that program (its items J2 (a), (b), (d)).
- **J7 (displacement, note 52 (2)).** The composite change moves points
  by at most `2 M_a d1 p^6` in the ambient norm. Shown since 2026-12-17
  from J2, J3 and J4 (still open): one step's flow line moves a coordinate
  by at most `m(chi_k) <= M_a ||D||` and `I` by at most `lip` times that
  (`lasts`, `lip = sup |dI|`); `||D||` starts at `d` and at least halves, so
  the lengths add up to at most `2 M_a d` (`repeats`). Then
  `|I - I'| <= 2 lip M_a d1 p^6` and `|t - t'| <= 2 lip M_a d1 p^4`. Read:
  `P` is the composition of the flows, the flow lines stay in the tube (J2),
  and the triangle inequality of the norm (program docstring, J7 (a) to (e)).
- **J8 (the floor, leaf h313, note 184 section 1).** On a safe prefix with
  pair 12 closest and gaps at least one: `r <= rmax`, `|h|^2 p^2 >= K/2`
  hence `R >= 1/(4 p^2)`, and `R >= 2r` for small p. Quoted.
- **J9 (bounded complex time).** For time at most 7 the complex flow of
  the new Hamiltonian maps a tube into the next larger one. By hand,
  section 5.

## Sources

- [Note 183](../notes/183-b-polar-torque.md), section 1: read. Its
  statement (1) is the target. Its proof says "by Taylor's formula";
  that is replaced here by the step estimate of note 52.
- [Note 184](../notes/184-b-polar-band.md), section 1: read.
- [Note 52](../notes/52-b-averaging.md), sections 1 to 4: read. Sections
  2 and 3 are the engine. Its argument was read, and its constants K and
  M_a were not rechecked.
- [Note 95](../notes/95-b-forced-pair.md), section 1: read.
- [Leaf h313](h313-traverse-extraction.md) and
  [h21](h21-equivariant-normal-form.totum.py): read. h21 checks, on a toy,
  the finer count in note 183 (first mean correction at weight 12). This
  leaf does not need that count (section 9).
- Arnold-style averaging and Nekhoroshev theory: not read, not used. No
  outside source. A float run was not made. Nothing here is numerical.

## 1. Statement

Fix the masses with unequal inner masses, `d > 0` with `6d < b0` and
`12d < rho K`, and an integer `N >= 1`. Write `f = -rho B/p^2` for the
scaled outer binding and `Omega_d` for the states with pair 12 closest,
all gaps at least one, `E + 1/2 = o(p^2)` and `d <= f <= 6d`.
States of `Omega_d` are also states of a safe prefix (leaf h313), so that J8 holds,
and have the inner ellipse near circular, `|b| <= C_b d p^2` (J3, from note 184
section 1 quoting note 89 (3); read, not re-derived). These two are not
consequences of the pointwise conditions above, and the proof uses both.
A segment is **inside Omega_d** when each of its states is.

**Theorem.** There are `p0 > 0` and `C` (depending on the masses, d, N)
and a real-analytic symplectic map `P`, defined on a neighbourhood of
`Kd`, independent of the orbit, such that for `0 < p < p0`:

- (a) `H o P = Hi + rho B + Z + D`, with `{Hi, Z} = 0` and
  `||D|| <= C p^(N+2)` on the tube `T1` (function and Hamiltonian
  field). For each `m`, the derivatives of order at most `m` of `D` on
  `T_(1/2)` are at most `C_m p^(N+2)`.
- (b) `L o P = L` exactly, and `E = H o P` exactly.
- (c) Let `I' = I o P^-1` and `t' = (I' - 1)/p^2`. For every segment
  inside `Omega_d` and all times `s < s'` of it,
  `|t'(s') - t'(s)| <= C p^N (s' - s)`.
  In particular this holds over one inner revolution (at most 7 time
  units) or any fragment, and over a window of `M p^-3` units with
  `C M p^(N-3)`. The constant does not depend on where the window lies or
  on the length of the traverse.
- (d) `|I - I'| <= C p^6`, so `|t - t'| <= C p^4` where
  `t = (I - 1)/p^2` is the osculating action.
- (e) On every state of `Omega_d`, in the original coordinates,
  `|df/dtime| <= C p^7`. This needs no normal form.
- (f) `f = t' - (E + 1/2)/p^2 + kappa` with `|kappa| <= C p^2`.

The note 184 sentence is (c) with (e). The order of the quantifiers is
as in note 184: fix d and N, then take p small.

## 2. The compact set (J3 from J8, shown)

Let `h2 = |h|^2`. By J8, `2 h2 p^2 >= K`. From note 95 section 2:
`B = K^2 (|A|^2 - 1)/(2 h2)`, and `B >= -K/R` since `V^2 >= 0`.
On `Omega_d`, `f >= d` and `rho B = -f p^2`.

- `1 - |A|^2 = 2 f p^2 h2/(rho K^2) >= f/(rho K) >= d/(rho K)`. So the
  outer ellipse is at distance of order d from the parabola.
- `p^2 R <= rho K/f <= rho K/d`: the apocentre in the scaled chart.
- `V^2 = 2(B + K/R) <= 2K/R <= 8 K p^2` by `R >= 1/(4 p^2)`: so
  `|zeta|^2 <= 8K`.
- `p^2 R >= 1/4` is J8.

totum checks all four as `outer_ellipse_stays_off_the_parabola` and
`scaled_outer_radius_and_speed_are_bounded`. So the scaled outer
position stays in a fixed annulus, the speed is bounded, and `|A|` is
bounded away from 1 by an amount that depends on d. The set `Kd` is the
union over all orientations and inner phases of the states with these
bounds. It is invariant under the circle action of `Hi`, which moves
only the inner phase, and under rotations.

Why three powers. In the scaled outer variables the bracket has factor
`p/rho`, and `B = p^2 (|zeta|^2/2 - K/|xi|)`. So the Hamiltonian field of
`rho B` has size `p * p^2 = p^3`: `b = m(rho B) <= b1 p^3`. The tide
`Psi` is of order `r^2/R^3 = O(p^6)` (J6 and J8), so `d = ||U|| = O(p^6)`.
The first number is the loss per bracket with `rho B`; the second is the
size of the start.

## 3. One step (J2, quoted)

Write `X_G F = {F, G}`, `m(G) = sup |X_G|`, and
`||G|| = max(sup |G|, m(G))` on the current tube. Let `g_s` be the
circle action of `Hi/omega`, and let `A D` be the average of `D o g_s`
over `0 <= s <= 2 pi`.

Note 52 section 2 gives constants `M_a >= 1` and `K_* >= 1` (the second
is written K there, which clashes with the mass K here) such that:

1. `chi = (1/omega) average of (s - pi) D o g_s` solves
   `{chi, Hi} = D - A D`, and `||A D||, ||chi|| <= M_a ||D||`, with **no
   loss of width**. By J5 it is rotation invariant when `D` is.
2. Let `P_v` be pullback by the flow of `chi` for time `v`, `|v| <= 1`,
   with a loss `delta` of width. If `K_* ||chi|| <= delta` then
   `||P_v G - G|| <= (K_*/delta) ||chi|| m(G)`. This costs **one**
   inverse width, not two.

A step takes `H = Hi + F + Z + D`, with `F = rho B`, to `P_1 H`
and replaces `Z` by `Z + A D`. The new remainder is exactly

    (P-1)(F+Z) + (P-1)D - integral_0^1 (P_v - 1)(D - A D) dv.

This uses `{chi, Hi} = D - A D` once and never estimates `Hi`. If
`||Z|| <= 2 M_a d` and `||D|| = r <= d`, item 2 gives

    ||D_new|| <= (K_* M_a r/delta) [ b + 2 M_a d + d + (1+M_a) d ]
              = (mu/delta) r,        mu = K_* M_a [ b + (2 + 3 M_a) d ],

provided `K_* M_a d <= mu <= delta/2`. The bracket with `F` is where the
three powers are lost. `b` dominates in `mu`: `mu <= mu1 p^3` with
`mu1 = K_* M_a [b1 + (2 + 3 M_a) d1]`, since `p <= 1`. The bracket of
`chi` with the mean part `Z` and with `D` only adds terms of size `d`, so
`mu` is p^3 times a constant.

## 4. The iteration and the exponent (shown)

Take `S >= 1` steps. Spend the width as note 52 section 3 does: loss
1/2 at step 1, then loss `delta = 1/(2(S-1))` at each of the other
`S - 1` steps. The total is 1. Take the data analytic on a tube of width
2, so `T1` is left, and `T_(1/2)` after a final Cauchy loss.

- Step 1: `||D_1|| <= 2 mu d <= 2 mu1 d1 p^9`. Weight 6 became weight 9.
- Each further step multiplies by `mu/delta = 2 (S-1) mu <= 2 (S-1) mu1 p^3`.
  It is at most 1/2 when `p^3 <= 1/(4 (S-1) mu1)`, which also gives the
  flow condition `mu <= delta/2`. Hence every step at least halves the
  remainder, and `||Z|| <= 2 M_a d` by summation (note 52).
- After S steps: `||D_S|| <= 2 mu1 d1 p^9 (2 (S-1) mu1)^(S-1) p^(3(S-1))
  = C_S p^(6 + 3 S)`.

So **each step gains exactly three powers**, the weight after S steps
is `6 + 3S`, and the number of steps for weight at least n is
`S = ceil((n - 6)/3)`. totum checks the count for each n from 9 to
200 (`weight_count_of_the_iteration`), the factor at most 1/2 and the
flow condition (`step_condition_is_met_for_small_p`), and by induction
that a remainder shrinking by a factor `theta <= 1/2` at each step
stays below the product (`geometric_decay_of_the_remainder`).

Take `n = N + 2` and `S = max(1, ceil((N - 4)/3))`. Then
`||D_S|| <= C p^(N+2)`. This is (a). `p0` depends on `S`, hence on `N`,
and on d through the constants. It is a finite number of steps, so no
factorial growth enters, and Taylor's formula is not used: the time-one
map is handled by item 2.

Derivatives. The orders kept are: the function and its first
derivatives (through `m`) at every step, on the width left at that
step. No count of derivatives is needed, because the tubes are complex
and each Cauchy loss is already inside item 2. For any fixed `m`, the
derivatives of order at most `m` of `D_S`, of the generators and of
`P - id` on `T_(1/2)` are at most `C_m` times the norms on `T1`, by
Cauchy with margin 1/2 (a fixed number, no power of p). So any preassigned
finite number of derivatives is bounded at the same power of p. That is
the sentence "with any preassigned finite number of derivatives on a
smaller domain" in note 183.

Displacement (J7). Item 2 integrated over the steps gives total
displacement at most `2 M_a d = O(p^6)` in the ambient norm of the
scaled variables, with `O(p^7)` in the outer scaled entries, because
their bracket carries the factor p. That is the statement of note 183.

## 5. The drift of the action (c), (d)

In the new coordinates the Hamiltonian is `H' = Hi + rho B + Z + D`.
For any function `G`, `dG/dtime = {G, H'}`. For `G = I`:
`{I, Hi} = 0`, `{I, rho B} = 0` and `{I, Z} = 0` (J4), so

    dI'/dtime = {I, D} = dI (X_D),   |dI'/dtime| <= sup|dI| m(D) <= C p^(N+2).

Divide by `p^2`: `|dt'/dtime| <= C p^N`. This holds at every state of
the segment that lies in the image of `T1`, and the real set `Kd` is
inside it. It is a bound on a derivative at a point, so integrating over
any interval of any length `T` gives `|Delta t'| <= C p^N T`. There is no
estimate by elapsed time, no iterated error on a fast angle and no
dependence on how long the traverse has lasted. This is (c).

A revolution. In the new coordinates the inner angle moves at
`omega(I') + O(p^6)`, with `omega = I'^-3 = 1 + O(p^2)`. A full
revolution takes `2 pi (1 + O(p^2)) <= 7`. So `|Delta t'| <= 7 C p^N`
over one revolution or a part of one.

(d): `I' - I` is the displacement of a canonical change moving
points by `O(p^6)` (J7), and `dI` is bounded, so `|I - I'| <= C p^6` and
`|t - t'| <= C p^4`.

Derivatives of the return increment (J9). Let `T <= 7` and
`Delta(z) = t'(phi^T z) - t'(z) = p^-2 integral_0^T {I, D}(phi^s z) ds`.
The flow of `Hi` preserves the invariant tubes. The rest of `H'` has field
`O(p^3)` there (the field of `rho B`), `O(p^6)` and `O(p^7)` for `Z`, and
smaller for `D`. So for small p the complex flow of time `T` maps
`T_(3/4)` into `T1`, and `Delta` is analytic on `T_(3/4)` with sup bound
`C p^N T`. By Cauchy every derivative of order at most `m` of `Delta`
on `T_(1/2)` is at most `C_m p^N`. The derivatives in the scaled
entries that H32 and H33 take are among these.

## 6. E and L are exact (b)

`P` is a composition of time-one flows of generators `chi`. Each is
rotation invariant (J5, and note 52 section 3: "each generator is
rotation invariant"). So `{L_i, chi} = 0` for each component, the
derivative `d(L_i o phi_v)/dv = {L_i, chi} o phi_v` is zero, and
`L o P = L`. The value `|L|`, hence `p = rho sqrt(K)/|L|`, is the same in
both coordinates, so every bracket factor and the scaling in section 2
are the same for every step.

`P` is symplectic (a flow of a Hamiltonian field), and
`H' = H o P` by definition. So a state and its image have the same
energy, and `H'` is conserved by its own flow. The remainder `D` is
**kept** in `H'`, not omitted, so nothing is lost: `E = H'` exactly.
This differs from note 183's computation in which `D` is dropped to
define the return map; that computation is an approximation and
preserves `I` only to the order of what it drops.

## 7. The binding rate (e), shown without the normal form

Canonical momenta are `u` for `q` and `rho V` for `Y` (J1), and `H` has
`rho B` for the outer part. So `rho dV/dtime = -rho dB/dY + dPsi/dY`, and
`Psi` does not depend on `V`. Hence

    dB/dtime = V . (dV/dtime + K Y/R^3) = V . (dPsi/dY)/rho.

*The tide.* `F(Y, q) = alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R` has
`F(Y, 0) = 0` and `dF/dq (Y, 0) = (-alpha beta + beta alpha) Y/R^3 = 0`.
The same holds for `dF/dY`, which is `0` at `q = 0` with zero first
`q`-derivative (differentiate in Y first). By Taylor to second order in q,
with `|Y + s q| >= R/2` for `r <= R/2` and
`|d^2/dq^2 dF/dY| <= c/|Y + s q|^4`, we get
`|dPsi/dY| <= c lambda r^2/R^4`. This is J6. It uses only r, R.
Leaf h311 now checks it another way, with `c lambda = (1803/18) gamma`:
`dF/dY = -(X Y + alpha beta Z q)/R^3` with `X = alpha y1^3 + beta y2^3 - 1`,
`Z = y1^3 - y2^3`, `y = R/d`, and exact bounds on the second-order
remainder of `(1 + u)^(-3/2)` (`the_gradient_of_the_tide_is_order_r_squared_over_R_to_the_4`).

*The rate.* On `Omega_d` use J8: `r <= rmax`, `1/R <= 4 p^2` and by
section 2 `|V|^2 <= 8 K p^2`. Then by Cauchy-Schwarz
`|dB/dtime|^2 <= |V|^2 |dPsi/dY|^2/rho^2 <= C p^2 (p^8)^2 = C p^18`, and
`df/dtime = -rho (dB/dtime)/p^2` gives `|df/dtime|^2 <= C p^14`.
That is `|df/dtime| <= C p^7`: (e). totum checks the arithmetic with
explicit constants (`binding_rate_is_p_to_the_seventh`), given the two
bounds on `V^2` and `dPsi/dY`.

The same order holds for the binding in the new coordinates (the field
of `Z` in the outer entries has the bracket factor p, so size `p^7`).
This is a remark by the size count, not shown, and not needed below.

(f). From `E = -1/(2 I^2) + rho B - Psi` with `I = 1 + p^2 t`:
`f = -rho B/p^2 = -(E + 1/2)/p^2 + (1/2 - 1/(2I^2))/p^2 - Psi/p^2`,
`(1/2 - 1/(2I^2))/p^2 = t (1 + O(p^2))`, `Psi/p^2 = O(p^4)`. With (d),
`f = t' - (E+1/2)/p^2 + kappa`, `|kappa| <= C p^2` (the d-dependent
constant coming from `t = O(d)`).

## 8. What this gives H32 and H33, and what it corrects

**Frozen band.** On a secular window of `M p^-3` time units, `t'` moves by
at most `C M p^(N-3)` and the scaled binding `f` by at most
`C M p^4`. Both tend to zero, for each fixed M. The osculating `t`
differs from `t'` by at most `C p^4`. So on windows of any fixed
number of outer periods the band `2d <= t <= 5d` is frozen.

**The buffer.** Let a segment inside `Omega_d` have `t'` go from `a` to
`a'`, `|a' - a| = w`. By (c) it lasts at least `w/(C p^N)`. A traverse of
f from `6d` to `d` has, by (f) with `E + 1/2 = o(p^2)`, `t'` crossing a
set of width at least `3d - C p^2 - o(1)`: the central portion needs at
least `d/(C p^N)` time units, i.e. at least `d p^(3-N)/C` outer periods (time `d p^-N/C`, outer period of order `p^-3`)
(totum: `crossing_a_band_in_t_takes_a_long_time`,
`band_in_f_and_band_in_t_differ_by_a_small_constant`). Since N is
arbitrary, this exceeds any fixed power of `1/p`. That is the "angular
buffer on both sides longer than any of the polynomial windows" of note
184 section 2. A weaker buffer from (e) alone is time at least
`d p^-7/C`, that is `p^-4` outer periods.

**What was ill-posed or wrong as written.**

1. *Osculating t.* The sentence "all its changes come from the remainder
   in (1)" is false for the physical `t`. In the original coordinates
   `dI/dtime = -dPsi/dlambda`. The generator of the first step has size
   `p^6`, and `I - I' = O(p^6)` is not smaller. At a circular orbit the
   quadrupole tide is a constant times `3 (Rhat . qhat)^2 - 1`. With
   `Rhat` having components `(a, b)` in the orbit plane, the part that
   depends on the inner longitude is `(1/2)(a^2 + b^2) cos 2(lambda - lambda0)`
   up to the constant, and `a^2 + b^2 = 1 - (Rhat . khat)^2` is not zero
   unless the outer direction is along the inner spin axis (hand remark;
   not needed anywhere). So `t` changes by order `p^4` within a
   revolution, for every N. The
   statement is true for `t'`, and note 184 does introduce
   "the new action coordinate t". The relation (f) with `kappa` of order
   `p^2` absorbs it. Use `t'` throughout H3, and use (d) when passing
   back.
2. *Per unit time.* "Per revolution" is the weakest form. The rate bound
   (c) is what carries uniformity in the traverse length.
3. *Uniformity in d.* `p0` and `C` depend on d (the tubes shrink as
   `1 - |A|` and the annulus move with d, section 2). Note 184 uses d fixed
   first, then a diagonal d to 0. That is consistent. Nothing claims `p0`
   is bounded below as d tends to 0.
4. *"By Taylor's formula."* Not used here. The proof of note 183 first
   cuts the Lie series by Taylor, and an error from the cut needs the
   Cauchy estimate of the time-one map. Section 4 uses the step estimate
   of note 52 instead, with a fixed finite number of steps.
5. *The O(p^7) of note 184.* It is correct as the rate of the scaled
   binding per unit physical time, with `f` the original (osculating)
   scaled binding. It is not a statement about the action.

## 9. The finer count of note 183 and the exponential bound of note 52

Note 183 says `E = ... + p^12 D + O(p^n)`, with brackets of `rho B` against
a zero-mean generator having zero mean. Here the mean parts that the
steps add are bounded only by `A D`, of order `p^9` at step 1. The finer
count is a statement about `Z`, not about `D`, and is not used: the
drift (c) needs only the power of `D`. The finer count is the content of
the toy of leaf h21 (first mean correction at weight 12, sharp), not of
this leaf. The mean of `{rho B, chi}` is zero because `rho B` is
invariant under the circle action, which moves only the inner phase.

Note 52 section 3 (3) gives, for the same structure, a remainder
`||D|| <= C p^6 exp(-c/p^3)`, with `S` of order `1/p^3` steps. That is
stronger than every N here. This leaf does not rely on it: the finite
iteration needs only that `mu <= mu1 p^3`, and the constants `c, C` of
that estimate for our compact set `Kd` were not rechecked.

## 10. What is checked

`uv run totum three_bodies/leaves/h314-slow-drift-per-revolution.totum.py`
says `not finished`. It shows the scalar parts: the compact set (two
theorems), the exponent count, the step condition, the induction, the
rate `p^7` with constants, the crossing time and the band comparison.
`--sorries` lists four gaps of this leaf, and one of leaf h21:

- J2 the step estimate of note 52 (quoted).
- J3 the data of the band fit the tubes and the sizes `b1 p^3`, `d1 p^6`.
- J4 the commutations of `I` and the bound on `dI`.
- J9 the complex flow for bounded time stays in a tube.
- J5's rotation half: `the_total_spin_is_kept_exactly` of leaf h21, open
  there, called here since 2026-12-17 (its E half is a definition, J5 above).

That is four gaps of this leaf (J2 to J4 and J9) and one of h21. J7, the
displacement, is shown from J2 to J4 (2026-12-17). J6, the tide derivative,
is checked in leaf h311 and called here (2026-12-17). J1 and J8 are
definitions and quoted floor facts, taken as given in the scalar theorems,
not steps.

## 11. Smaller statements this reduces to

If a reviewer does not accept the quoting of note 52, the leaf reduces
to exactly these, each smaller:

- **H314-a.** On the tube `T2` around `Kd`, `m(rho B) <= b1 p^3`,
  `||U|| <= d1 p^6`, uniformly in `p <= 1`. (J3.)
- **H314-b.** The one-step estimate of section 3, items 1 and 2, for the
  circle action of the inner Kepler flow on near-circular ellipses with
  all orientations. (J2; note 52 section 2.)
- **H314-c.** The complex flow of `Hi + rho B + Z + D` for time at most
  7 maps `T_(3/4)` into `T1`. (J9.)

Given a-c, the Theorem follows by sections 4 to 7. Note that a and b are
what note 183 section 1 and note 184 section 1 already use.
