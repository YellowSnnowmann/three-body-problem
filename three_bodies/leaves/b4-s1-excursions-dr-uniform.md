# b4-s1-excursions-dr-uniform: one-excursion drift DR, uniform in the turn radius

Serves node S1 (residual `s1-excursions-r2`). Kind: new-math (integration). Program:
`b4-s1-excursions-dr-uniform.chem.py`.

**Status: proved-conditional.** The pointwise drift DR with exponents `gamma_a = 3`,
`gamma_s = 3/2` is assembled here for an admitted excursion **and** for a true final leg, with
explicit general-mass constants free of the turn radius `B`, the launch speed `v0`, the outer
energy, the elapsed time and the trip index; the loss `Loss <= C_L S^-3/2` and the one-trip
threshold `S >= (4 C_L / j_*)^(2/3)` follow. The assembly rests on three inputs that are hand
proofs in sibling leaves (read joins, listed below), not on a relabelled `sorry`: the general
tidal force and potential bounds, the outer-clock Lemma I, and the energy drift Theorem A. The
**sharp two-sided spin result** (exponent `3/2` exact, so no `5/2` bound exists) rests on the
averaging remainder H3, which is a named `sorry` in its own leaf; it is the one `sorry` in the
program here.

This replaces the `sorry DR_uniform_in_B` of `r2-g1-drift-uniform-S-star` and the
`drift_over_excursion` `sorry` of `s1-escape-and-return-endpoint-hypotheses` by the actual
upper-bound proof, not by a new name for the same gap wiring.

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `s1-tidal-force-and-potential-bounds-general.md` sections 1 to 7 | **read in full.** Gives `C1,C2,C3,C4,C5` for all masses. Used as the force/potential inputs H1. |
| `s1-spin-and-energy-drift-whole-excursion.md` sections 1 to 6 | **read in full.** Lemma I (outer integrals, every `v0`), Theorem A (energy), Theorem B (spin, two-sided). |
| `r2-g1-drift-pointwise-from-integrals.md` sections 1 to 6 | **read in full.** The scalar chain `|s'| -> I3 -> ds` and the exact identity `kappa(a-a0)=2aa0(deps)`. |
| `r2-g1-drift-scaling-general-range.md` sections 1 to 7 | **read in full.** The Kepler-scaling dictionary and Theorem GR (constants in physical units). |
| `r2-g1-drift-averaging-remainder-h3.md` sections 1 to 7 | **read in full.** The two-sided sharpness input (H3, the bounded Kepler primitive `W`). |
| `r2-g1-drift-true-exponent-sharp.md` sections 1 to 7 | **read in full.** The sharp lower bound on a radial family; `5/2` refuted. |
| `m1o-reentry-same-pair-gap-floor.md` sections 1 to 6 | **read in full.** An independent derivation of the same `S^-3/2` re-entry loss from Jacobi equations; its Theorem B refutes `S^-2`. |
| `s1-far-gaps-and-pair-identity.md`, `LEAF_B.md` node S1 | **read.** The osculating-threshold identity and the section convention. |
| `notes/87-b-grazing.md`, `notes/18-b-kepler-mean.md` | **quoted, not read here.** They stand behind H1/H3 only through the sibling leaves above. Nothing in this file rests on their wording. |

Joins that no program checks:

1. **Force and potential inputs.** `|T| <= C1 r/R^3` with `C1 = 2 m3/s^3`, `|Psi*| <= C4 r^2/R^3`
   with `C4 = m3/s^3`, `|grad_Y Psi*| <= C5 r^2/R^4` with `C5 = 3 m3/s^4` (`s = 1 - theta`,
   `r <= theta R`). Hand proof in the tidal leaf; read, not re-derived here.
2. **Lemma I.** `I2 = int dt/R^2 <= c S^(-1/2)` with `c = 3.3`; `int |v| dt/R^4 <= (2/3) S^-3`;
   `TV(R^-3) <= 2 S^-3`. Hand proof in the spin leaf; re-derived for every `v0` in the H3 leaf.
   The step `dt/R^2 = dw/Lambda` is the Feb. 2024 "radial clock": time is measured by the drop
   `w = v0 - v` of the outer speed, not by the apogee.
3. **Theorem A.** `|eps(t) - eps(t0)| <= C_eps S^-3`, hand proof in the spin leaf (uses H2 and
   the radial part `int |v| dt/R^4` integrated exactly as `dR`).
4. **Vectors to magnitudes and the integral.** `| |s|(t) - |s|(t0) | <= |s(t) - s(t0)| <=
   int |s'| dt` (reverse triangle inequality, fundamental theorem of calculus for the `C^1`
   vector `s`). No derivative of `|s|` at `s = 0` is taken.
5. **Kepler.** `eps = -kappa/(2a)` (osculating energy) and `|s|^2 = kappa a (1 - e^2) <= kappa a_hi`.
   Textbook, not looked up.
6. **Assembly.** chemlean does not link the unknowns of different theorems; the instantiations
   `s = |s|(t0)`, `s2 = |s|(t)`, `a = a(t0)`, `a2 = a(t)`, `I3` of the excursion, are by reading.
7. **The same section `S` at launch and at re-entry.** Read from `LEAF_B.md`.

## 1. Setting and statement

Fix once for all trips: masses `m1,m2,m3`, `G`, `kappa = G(m1+m2)` (the inner pair), the floor
`d > 0`, and `d <= a_lo < a_hi`. Let `theta in (0,1)` and `S0 = 2 a_hi/theta`. Use the admitted
outer state and the normalised outer constants `C1,C4,C5` of join 1 and `c = 3.3` of join 2.
Normalised units (`a0 = 1`, `G` times total mass `= 1`, `S = R0 >= 10^12`) below; the scaling
dictionary of `r2-g1-drift-scaling-general-range` section 1 carries every constant to physical
units by explicit powers of `a0` and `GM`.

**Excursion.** Start at `R = S`, `v0 = R'(0) >= 0`. Run until the first time `T` at which
`R` returns to `S` from above, or for all `t >= 0` if it does not. The outer orbit may be a
bound ellipse of any apogee, a parabola, or a hyperbola. `R >= S` on the whole interval.

**Final leg.** A departure of the pair with `R(t) -> infinity`, the pair staying nearest and
`R >= S` for all `t >= t0`.

**Lemma DR (uniform in B).** There are `C_a, C_s > 0`, depending only on `(masses, a_lo, a_hi,
theta)`, such that for every `S >= S0`, every admitted excursion or final leg, and every `t`
on it:

    (a)  |a(t) - a(t0)| <= C_a S^-3,
    (b)  | |s|(t) - |s|(t0) | <= C_s S^-3/2.

The constants depend on none of `B` (the turn radius), `v0`, the outer energy, the duration
`t - t0`, or the trip index. Normalised `C_a = 2 a_hi^2 C_eps / kappa` with `C_eps = 270` and
`C_s = 6.6 C1 a_hi`; the physical forms are in section 8.

Exponents: `gamma_a = 3` and `gamma_s = 3/2`. Both are pointwise (a sup bound over the whole
interval), not endpoint bounds.

## 2. The radial clock: the outer integrals are functions of `w = v0 - v` alone

`R'' = -Lambda/R^2` with `|Lambda - 1| <= 26/S` (H1, join 1). So `v' = -Lambda/R^2 < 0`: `v`
falls strictly and `R` turns at most once. Each leg is monotone. On a monotone leg `|v| dt =
|dR|`, so the two exact integrals

    int |v| dt / R^4 = (1/3) int |d R^-3| <= (2/3) S^-3,      TV(R^-3) <= 2 S^-3

are finite and independent of the apogee (join 2). Write `w(t) = int_0^t Lambda/R^2 dt' = v0 - v(t)`
and `W = v0 - v(t)`; then `dt/R^2 = dw/Lambda` (the radial clock), so

    I2 = int_0^t dt/R^2 = int_0^{w(t)} dw/Lambda <= W / (1 - 26/S).

The speed drop `W` is bounded for **every** `v0 >= 0`. In the three exhaustive cases of join 2:

* no turn (including `R -> infinity`): `W v0 <= 2/S + 52/S^2`, so `W <= (3/2) S^(-1/2)`;
* turn, then return to `S`: `v0 <= (3/2) S^(-1/2)` and `W = v0 + |v(T)| <= 3.2 S^(-1/2)`;
* turn, read at a time before the return: `W(t) <= 3.2 S^(-1/2)`.

Hence `I2 <= (3.2)/(1 - 26/S) S^(-1/2) <= 3.3 S^(-1/2) = c S^(-1/2)` for `S >= 1000` (with
`3.2/(487/500) = 3.2854 <= 33/10`). The elapsed time and the apogee enter only through `w(t)`,
which is bounded by `W`. This is the device that removes `B` and the duration.

For `R >= S`: `I_k <= S^{-(k-2)} I2`. In particular **`I3 <= 3.3 S^-3/2`**.

## 3. The spin drift ds

`s = q x u`, so `s' = q x T` and `|s'| <= r |T| <= C1 r/R^3` (join 1). With `r <= a(1+e) < 2a_hi`
on the excursion and on the final leg, and `I3 <= 3.3 S^-3/2`:

    | |s|(t) - |s|(t0) |  <=  |s(t) - s(t0)|  <=  int_{t0}^t |s'| dt'  <=  C1 (2 a_hi) I3
                           <=  6.6 C1 a_hi S^-3/2   =:  C_s S^-3/2.

First step: reverse triangle inequality. Second: fundamental theorem of calculus (join 4). Third:
join 1 and `r <= 2 a_hi`; the integrand `R^-3` is positive, so enlarging `[t0,t]` only adds and
no sign cancellation is used. Fourth: `I3`. This is (b). The constant is free of `B`, `v0`, the
outer energy and the duration because `I3` is (section 2). **For the final leg the same bound
holds**: `int_{t0}^{infty} R^-3 dt = S^-1 I2` still, since `R >= S` on `[t0, infinity)`.

## 4. The axis drift da

`eps = |u|^2/2 - kappa/r = -kappa/(2a)` is the osculating pair energy, and along the true motion
`eps' = u.T` (the Kepler part cancels). With `T = grad_q Psi*`, `d/dt Psi* = u.T + grad_Y Psi* . V`,
so, exactly,

    eps(t) - eps(t0) = Psi*(t) - Psi*(t0) - int grad_Y Psi* . V dt,

    |eps(t) - eps(t0)|  <=  2 C4 r_+^2 S^-3 + C5 r_+^2 int |V| dt / R^4                  (4.1)

with `r_+ = 2 a_hi` (join 3, Theorem A). Now `|V| <= |v| + |h|/R` exactly (`V = v N + (h x N)/R`),
and by join 2 `int |v| dt/R^4 <= (2/3) S^-3`, `int |h| dt/R^5 <= h_max S^-3 I2 <= 3.3 h_max S^-7/2`.
So `int |V| dt/R^4 <= (2/3) S^-3 + 3.3 h_max S^-7/2 <= S^-3` for `S` large, and

    |eps(t) - eps(t0)|  <=  C_eps S^-3 ,     C_eps = 2 C4 r_+^2 + C5 r_+^2 + 1  (normalised 270).

**From energy to axis.** Multiply `2 a eps = -kappa` by `a0` and `2 a0 eps0 = -kappa` by `a` and
subtract: the exact identity `kappa (a - a0) = 2 a a0 (eps - eps0)` (join 5, program
`axis_difference_identity`). With `a, a0 <= a_hi`,

    |a(t) - a(t0)|  <=  2 a_hi^2 |eps(t) - eps(t0)| / kappa  <=  (2 a_hi^2 C_eps / kappa) S^-3.

This is (a), independent of `B`, `v0`, the outer energy and the duration, since `C_eps` is.

**`a(t) <= a_hi` is not assumed circularly.** If `4 a0 * C_eps S^-3 <= kappa` then
`eps(t) <= eps0 + C_eps S^-3 < 0`, so the pair stays bound and `a(t) <= 2 a(t0) <= a_hi` once
`2 a0 <= a_hi` (program `axis_stays_bounded`). So the shrunk-interval clause of the S1 hand-over
is not needed; the bound holds on the whole excursion and the final leg, with `a_hi := 2 a(t0)`.

## 5. The final leg

Replace `[t0, t]` by `[t0, infinity)`. Every estimate above is a bound on an integral of a
**positive** integrand that only increases when the interval is enlarged:

* `int_{t0}^infty R^-3 dt = S^-1 I2 <= 3.3 S^-3/2`, so section 3 gives (b) on the final leg;
* `int_{t0}^infty |v| dt/R^4 = (1/3) S^-3 <= (2/3) S^-3` (the variation of `R^-3` is `S^-3 <
  2 S^-3`), and the `|h|/R` part is finite as before, so section 4 gives (a) on the final leg;
* `I2` is bounded by `W/(1-26/S)` with the same `W` (section 2, "no turn" case).

So a final leg is the same DR with the same constants; in particular the pair clears `d` with
the same positive margin. This supplies the sublemma **TAIL** left open in
`s1-escape-and-return-endpoint-hypotheses` section 5, and it needs no rate on `R(t)` (the
`R ~ t^{2/3}` growth is not used). The `J = 0` equality case (`J_infty = 0`, nodes P2/P3) is
still separate: DR eats a positive margin but cannot turn `Loss = 0` into a positive bound.

## 6. Loss, threshold, and the re-entry margin

Call a launch *admitted with margin `j_*`* if `J(t0) >= j_*` and `a(t0) in [a_lo, a_hi]`, where

    J = |s|^2 - 2 kappa d + kappa d^2 / a = (kappa/a)(q - d)(Q - d),   q = a(1-e), Q = a(1+e).

`J >= 0` iff the pericentre `q >= d` (for `d <= a`; `s1-far-gaps-and-pair-identity`). Writing
`s0 = |s|(t0)`, `s2 = |s|(t)` (`s0 <= s_max := sqrt(kappa a_hi)`), (b) gives `s2 >= s0 - ds`, so
`s2^2 >= s0^2 - 2 s_max ds` (program `spin_square_loss`), and (a) gives
`kappa d^2/a(t) >= kappa d^2/a(t0) - kappa d^2 da/a_lo^2` (program `inverse_axis_loss`). Adding,

    J(t) >= J(t0) - Loss,     Loss = 2 s_max ds + kappa d^2 da/a_lo^2.

With `ds <= C_s S^-3/2` and `da <= C_a S^-3 <= C_a S^-3/2` (`S >= 1`), and `d^2/a_lo^2 <= 1`,

    Loss <= 2 s_max C_s S^-3/2 + kappa C_a S^-3/2 = (2 s_max C_s + kappa C_a) S^-3/2 = C_L S^-3/2,

    C_L = 2 s_max C_s + kappa C_a = 13.2 s_max C1 a_hi + 2 a_hi^2 C_eps  (= 13.2 s_max C1 a_hi + 540 a_hi^2).

Put `T = S^(3/2)`; `S >= (4 C_L/j_*)^(2/3)` is `T >= 4 C_L/j_*`, so `Loss <= C_L/T <= j_*/4`
(program `loss_below_quarter_margin`). Then

    J(t) >= j_* - j_*/4 = 3 j_* / 4 >= j_*/2   at re-entry and at every time of the final leg.

This is the one-trip statement (`margin_from_drift`): the re-entry margin is `3 j_*/4 >= j_*/2`.
It is the quantitative form of `r2-g1-drift-uniform-S-star`, re-derived here from DR rather than
assumed.

## 7. The sharp two-sided spin result (no false exponent)

The upper bound (b) is one-sided. The exact size of `ds` is `S^-3/2`, and no `S^-5/2` bound can
hold. Two statements, from the sibling leaves, are quoted (`two_sided_spin_sharpness_H3`,
`--sorries` lists it):

* **Upper, residual form (Theorem B, two-sided).** With `mu = 1 - kappa`, `A(t) = 15 mu |s0| e0^2 G(t)`,
  `G(t) = int (N.i)(N.j) dt/R^3` along the true motion,

      | |s(t)|^2 - |s0|^2 - A(t) | <= C S^-5/2,

  so the **only** `S^-3/2` term is the secular `A(t)`; what remains is `S^-5/2`.
* **Lower, attained (radial family).** For an exactly radial launch (`h0 = 0`) with
  `m = |mu| e0^2 |c0| > 0` and `S` large, every excursion with `B >= 2S` has
  `| |s(T)| - |s(0) | >= 3 m S^-3/2`. So `ds` is of exact order `S^-3/2`.

Consequently, for every `C`, taking `S > (C/(3m))^2` makes `C S^-5/2 < 3 m S^-3/2`: the claim
"`ds <= C S^-5/2`" is **false** (program `no_false_five_halves_exponent`). This is the reason
the task's `gamma = 5/2` must not be used: the margin argument needs only `gamma > 0`, and `3/2`
is the true exponent. Averaging removes only the fast inner phase; the surviving slow quadrupole
torque `A(t)` is genuinely of size `S^-3/2`.

For `da` the exponent `3` (section 4) is used but not claimed sharp; the crude integral of
`|eps'| <= C3/R^3` would give only `3/2`, which already suffices for `Loss = O(S^-3/2)`.

The sharpness rests on Theorem B, hence on H3: the averaging remainder (note 87 section 3),
whose hand proof is in `r2-g1-drift-averaging-remainder-h3` and rests there on the note 87 force
constants (quoted) and the bounded zero-mean Kepler primitive `W` (`compact_primitive_W`,
textbook, constant not explicit). That is the single `sorry` of this file.

## 8. Uniformity, and the general-mass constants

Nothing in sections 2 to 6 contains `B`, `v0`, the outer energy, the duration, or the trip index:
the outer data enter only through `I2, I3, int|v|dt/R^4, TV(R^-3)`, each bounded by `W` and `S`
alone (section 2). The energy enters only through `eps = -kappa/(2a)`, and the launching speed
only through the case split of section 2, which covers every `v0 >= 0`. So DR is uniform in `B`
in the sense the S1 leaf asked for.

Physical units (scaling dictionary of `r2-g1-drift-scaling-general-range` section 1, `L = a0`,
`T0 = sqrt(a0^3/GM)`): with `kappa~ = (m1+m2)/M`, `mu~ = m3/M`, `s = 1 - theta`, `y~ = (a0/S)^(1/2)`,

    C_a = 2 a_hi^2 (270 GM a0^2)/(GM kappa~) = 540 a_hi^2 a0^2 / kappa~,
    C_s = 2 a_hi * (2 m3/s^3) * 3.3 (GM)^(-1/2) = 13.2 m3 a_hi / (s^3 sqrt(GM)),
    C_L = 2 s_max C_s + kappa~ d^2 C_a / a_lo^2 .

Here `270 GM a0^2 S^-3` is `|eps|` (Theorem GR), the normalised `I3 <= 3.3 y~^3` is physical
`3.3 (GM)^(-1/2) S^-3/2` (the powers of `a0` cancel, as Theorem GR notes), and `s_max = sqrt(kappa_phys a_hi)`
with `kappa_phys = GM kappa~`. Only `S0` depends on `theta`, `h_max`, `kappa~`.

## 9. What is shown and what is left

Shown (program, assumptions only, no `sorry`): the exact identity for `a - a0`; the `da` bound;
`a <= 2 a0` (no circular `a_hi`); `I3 <= 3.3 y^3`; the finite radial integral on the final leg;
`I2 <= 3.3 y` for every `v0`; the spin upper bound `ds <= C_s y^3`; the loss `Loss <= C_L y^3`;
the threshold `S >= (4 C_L/j_*)^(2/3)` giving `Loss <= j_*/4` and `J(t) >= 3 j_*/4`.

Left, as sublemmas (joins, or `sorry` in a sibling leaf):

* **H1/H2, Lemma I, Theorem A** (joins 1 to 3): hand proofs in the tidal and spin leaves; read,
  not re-derived here. If a constant there is wrong, `C_a, C_s, C_L` change, not the exponents.
* **H3, the two-sided sharpness** (section 7): `sorry two_sided_spin_sharpness_H3`. Rests on the
  note 87 force constants and the bounded Kepler primitive `W`.
* **The sum over trips, and the fresh `j_*` at every launch**: not here. `Loss` is a constant for
  a fixed `S` and does not shrink with the trip index; inheriting `3 j_*/4` trip by trip fails
  after `n ~ j_*/(4 Loss)` trips. That is node M1 / `m1o-no-summable-shortcut`, not S1.
* **`J_infty = 0`** (P2/P3): DR needs a strictly positive margin; equality is separate.
* **Which axes `i, j`** Theorem B uses at later times; and Corollary C's constants. Neither is
  used by the upper bounds.

## 10. Program results

`uv run chemlean three_bodies/leaves/b4-s1-excursions-dr-uniform.chem.py`:

    DR uniform in B: scalar algebra checked; loss and threshold assembled
    not finished (17 theorems; resting 1 on sorry, 16 on assumptions)

`uv run chemlean --sorries ...` lists exactly one named `sorry`:
`two_sided_spin_sharpness_H3` (the H3 averaging remainder, hand proof in
`r2-g1-drift-averaging-remainder-h3`). The other 16 theorems rest only on their `given`
assumptions. `ruff check` and `ruff format --check` pass.
