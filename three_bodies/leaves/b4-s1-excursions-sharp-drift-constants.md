# Leaf b4-s1-excursions-sharp-drift-constants: the matched constants of the S1 excursion drift

Serves node S1 (inner passages during an excursion). Kind: computation. Covers the inventory
residuals s1-excursions-r3 (H3), r5 (Corollary C), r17 (pointwise inputs), r18 (Theorem B
inputs), r20 (uniform `|h|`).

**Status: proved-conditional.** The scalar arithmetic of every constant is shown and checked in
`b4-s1-excursions-sharp-drift-constants.totum.py` (23 theorems; the only two resting on a `sorry`
are the two analytic inputs of section 8, which are hand steps, not computations). The four
drift statements (Theorem A, H3, the two-sided `|s|`, Corollary C), the pointwise DR inputs, the
sharpness statements and the constant's monotone dependence on a general height `H` are shown with
**matched** constants, so the four statements can be used with one `H` and one `S*(H)`. This is
**not** strict closure: the two analytic inputs of section 8 stay `sorry`.

## Joins made by reading, and sources

| Source | Read? | Used for |
| --- | --- | --- |
| `s1-spin-and-energy-drift-whole-excursion.md` s.0-4 | **read in full** | Lemma I, Theorems A and B, the bootstrap |
| `r2-g1-drift-averaging-remainder-h3.md` | **read in full** | the re-derivation of H3 via the Kepler primitive `W` |
| `r2-g1-drift-scaling-general-range.md` | **read in full** | the sharp `7950`, the `e0 = 0` vector form, the `rho = max(1,(H+1)/5)` height |
| `r2-g1-drift-pointwise-from-integrals.md` | **read in full** | the three DR inputs and the `da`, `ds` constants |
| `r2-g1-drift-true-exponent-sharp.md` | **read in full** | the exponent-`3/2` lower bound and the failure of `5/2` |
| `r2-g1-drift-h-and-outer-bound-uniform.md` | **read in full** | Theorem U: uniform `|h|` at every launch |
| `b4-s1-excursions-tidal-source-audit.totum.py` (sibling) | read | the scalar coefficient sums used by section 8 |
| `notes/87-b-grazing.md`, `notes/18-b-kepler-mean.md` | **quoted only, not read** | the constants of H1 and N18, the two `sorry` inputs |
| `LEAF_B.md`, `CONTINUE.md`, `B-NONH-AUDIT.md` | read | the residual index (s1-excursions r3, r5, r17, r18, r20) |

Joins made by reading (no program checks them):

- **J1.** The Newtonian equations in Jacobi variables; `eps = |u|^2/2 - kappa/r = -kappa/(2a)`;
  `s = q x u`, `b = u x s/kappa - q/r`, `e = |b|`. Textbook.
- **J2.** The identity `d(v^2/2) = Lambda d(1/R)` and `dt/R^2 = dw/Lambda` with `w = v0 - v`.
- **J3.** The exact tidal potential `Psi*` with `grad_q Psi* = T` (H2 of note 87).
- **J4.** The mean tensor `M = <qq^T>` and the primitive `W` with `LW = qq^T - M` (note 18).
- **J5.** The Kepler-flow smoothness and periodicity, and the closed form of `W` of section 8.
- **J6.** The vector identity `V = v N + (h x N)/R`, hence `|N'| = |h|/R^2` exactly.
- **J7.** Kepler scaling by `a0` (textbook), which carries every constant of this leaf from
  normalised units to physical units.

No float run is used and nothing here is a numerical claim. The sibling program
`b4-s1-excursions-tidal-source-audit.totum.py` is read for its scalar sums; its own `.md` is not
present, and its analytic Taylor step is a hand step (section 8).

## 1. Setting and notation

Normalised units: `a0 = 1`, `G` times total mass `= 1`, pair mass fraction `kappa in [1/4, 1)`,
`mu = 1 - kappa`. Write `y = S^(-1/2)`, so `1/S = y^2` and `S >= 10^12` is `y <= 10^-6`. Inner
pair `q, u` (`r = |q|`, `eps`, `a`, `e`, `s = q x u`); far body `Y, V` (`R = |Y|`, `N = Y/R`,
`v = R'`, `h = Y x V`). Launch axes `i = b0/e0`, `k = s0/|s0|`, `j = k x i`.

**Height.** Let `H` bound the normalised outer angular momentum, `|h0| <= H`, and put

        rho = max(1, (H + 1)/5),       so |h| <= 5 rho on the excursion.

**Excursion.** Start at `R = S`, `v0 >= 0`; run until the first return of `R` to `S` (time `T`),
or for all `t >= 0`. The apogee `B` and the duration are free, and the outer energy is free.

**Threshold.** `S >= S*(H) := 10^12 rho^2`, i.e. `rho y <= 10^-6`. `S*(H)` is nondecreasing in `H`.

**The drift integral.** `G(t) = int_0^t (N.i)(N.j) dt'/R^3` along the true motion.

## 2. The consolidated statement

Fix `kappa in [1/4, 1)` and a height `H`, and take `S >= S*(H)`. For every such excursion, and
every `t` on it (a sup bound over the whole interval):

- **(TA) Energy.** `|eps(t) - eps0| <= 270 S^-3`.
- **(H3) Spin square.** `| |s(t)|^2 - |s0|^2 - 15 mu |s0| e0^2 G(t) | <= 7950 S^(-5/2)`.
- **(B) Two-sided spin.** If `|s0| >= S^(-1/2)`:
  `| |s(t)| - |s0| - (15/2) mu e0^2 G(t) | <= 17000 S^(-5/2)`, so `|s(t)|` is pinned to
  `|s0| + (15/2) mu e0^2 G(t)` from both sides.
- **(C) Quartic.** With `w = v0 - v(t)` and `Q(w) = int_0^w P(z)(F + z F1) dz` as in note 87 eq.
  (1), and using `v0 W <= 5/S`:
  `| 15 mu |s0| e0^2 G(t) - 15 mu |s0| e0^2 Q(w(t)) | <= 2.2*10^5 S^(-5/2)`.
- **(DR)** The three pointwise inputs: (a) `eps` by (TA); (b)
  `|a(t) - a(t0)| <= 540 a_hi^2 S^-3 / kappa` when `a <= a_hi`; (c)
  `| |s|(t) - |s|(t0) | <= 160 S^(-3/2)`.
- **(Sh) Sharpness.** The exponent `3/2` is attained: there are excursions with
  `| |s|(T) - |s0| | >= 3 m S^(-3/2)`, `m = |mu| e0^2 |c0|`, `c0 = (N0.i)(N0.j)`. The exponent
  `5/2` is **false** for the net change.

**The three pointwise-DR inputs**, supplied here: (1) H1/H2 (section 8, the named `sorry`);
(2) Lemma I with general `H` (section 3); (3) Theorem A (section 4). Their consequences are (a),
(b), (c) above.

**The Theorem-B / Lemma-I inputs for sharpness**, supplied here: (1) Lemma I (I0) monotone legs,
(I3) upper bound `I3 <= 3.3 y^3`, (J2) the speed identity and its cap `|v| <= 1.52 y` on a turn
(section 3, theorem `speed_cap_on_excursion`); (2) the `I3` lower bound `>= 0.49 y^3` (theorem
`i3_lower_constant`); (3) Theorem B two-sided, i.e. (B) above; (4) `|mu| <= 1`, `e0 <= 1`,
`|c0| <= 1/2`. Sharpness is then sections 9 below.

All four constants `270, 7950, 17000, 2.2*10^5` are unchanged from the `H = 5` case; the only `H`
dependence is `S >= S*(H)`. Section 7 gives the explicit monotone formulas outside this range.
The five residual IDs are covered: r3 by (H3), r5 by (C), r17 by (DR), r18 by (B), r20 by the
height `rho`.

## 3. Lemma I with a general height (the radial clock)

`R'' = -Lambda/R^2` with `Lambda = 1 - |h|^2/R - R^2 N.U`. By J6 and H1,
`|Lambda - 1| <= |h|^2/S + 60/S^2 <= (H^2+1) y^2 <= 26 rho^2 y^2` (theorem
`angular_momentum_height_bound` uses `rho >= (H+1)/5`, so `H^2+1 <= 26 rho^2`). Hence
`Lambda >= 1 - 26 rho^2 y^2 >= 1/2 > 0`: `v' < 0`, `R` has at most one turn, each leg is
monotone.

- **Speed drop.** `(v^2/2)' = Lambda rho'` (J2), so over `[0,t]`,
  `|v^2 - v0^2 - 2(1/R - 1/S)| <= 4 * 26 rho^2 * y^4 = 104 rho^2 y^4` (the variation of `1/R`
  is `< 2/S` per leg). Then, as in the leaf, `W = v0 - v(t)` satisfies
  `W v0 <= 2 y^2 + 104 rho^2 y^4` in all three cases (no turn / turn and return / read early),
  and `rho y <= 10^-6` gives `W <= (3/2) y` (theorems `speed_drop_general_h`,
  `lambda_slack_general_h`). This holds for every `v0 >= 0`; a fast launch has a small `W`.
- **Clock.** `dt/R^2 = dw/Lambda`, so `I2 := int dt/R^2 <= W/(1 - 26 rho^2 y^2) <= 3.3 y`
  (theorem `angular_clock_general_h`). No apogee, no duration.
- **Moments.** `R >= S` gives `I3 <= y^2 I2 <= 3.3 y^3` and `I4 <= 3.3 y^5`
  (theorem `moments_general_h`).
- **Radial integral.** On a monotone leg `|v| dt = |dR|`, so `int |v| dt/R^4 <= 2/(3S^3)`.

The bootstrap (first-failure) of the leaf then closes with `|h - h0| <= 60 I3 <= 200 y^3`, and
`H` replaces the literal `5` everywhere. This is the content of r20: the only `H`-dependence is
`rho` in the `Lambda` line, and `S >= S*(H)` pays for it.

## 4. Theorem A (energy), constant 270

`eps' = u . T = u . grad_q Psi*` (the Kepler part cancels), and `T = grad_q Psi*` (J3). So
`d/dt Psi*(q,Y) = u.T + grad_Y Psi* . V`, whence

        |eps(t) - eps0| <= 64 S^-3 + 300 int |V| dt/R^4.

`|V| <= |v| + |h|/R` (J6). By section 3, `int |v| dt/R^4 <= 2/(3S^3)` and
`int |h| dt/R^5 <= H S^-3 I2`. Hence the bracket is
`64 y^6 + 300 (2/3 y^6 + H I2 y^6)`. With `I2 <= 3.3 y` this is `264 y^6 + 990 H y^7`, and
`990 H y <= 6` (true for `rho y <= 10^-6`, since `H < 5 rho` gives `H y < 5*10^-6`) makes it
`<= 270 S^-3` (theorem `theorem_A_constant_general_h`). No apogee, no duration.

## 5. H3, the `|s|^2` remainder, sharp constant 7950

`|s(t)|^2 - |s0|^2 = 2 s0 . Delta + |Delta|^2` with `Delta = int q x T dt`. Write `T = T0 + T1`,
`T0 = mu(3 N N^T - I) q/R^3`, `|T1| <= 300/R^4` (H1). The steps (hand, as in
`r2-g1-drift-scaling-general-range` s.4):

1. **Octupole/higher.** `|int q x T1| <= r |T1| I4 <= 4*300 I4 <= 1200 * 3.3 y^5 <= 3960 y^5`
   (theorem `h3_component_octupole`).
2. **Averaging the quadrupole.** `q x T0 = B[qq^T]` with `B[Q] = (3 mu/R^3)(Q N) x N`. By N18,
   `qq^T = M + W1' - D1`; integrate `int B[W1'] dt` by parts using `LW1 = qq^T - M` (J4) and the
   bounded primitive (section 8). The `M`-for-`M0` cost, the `D1` cost and the `W1'` boundary
   term are all `<= |s0| * 7920 y^5` (their coefficient bounds are the `m', w1, d1` of N18).
3. **Only `G` remains.** What survives is `6 mu int phi(M0, N) dt/R^3` with
   `phi(Z,N) = s0.((Z N) x N)`. In the launch axes the diagonal moments of `M0` differ by
   `(5/2) e0^2`, so this is exactly `15 mu |s0| e0^2 G(t)`.
4. **Assemble.** `|s0| (7920+1) y^5 + 25091 y^6 <= 7950 y^5` for `|s0| <= 1`, `y <= 10^-6`
   (theorems `h3_remainder_sharp_constant`, `h3_component_squared_increment`).

This is H3. The constant `7950` replaces note 87's `10^5`; the `7920` is the octupole-plus-
averaging budget, and `25091 = (48*3.3)^2` is `|Delta s|^2`.

## 6. Two-sided `|s|`, constant 17000

Put `x = |s|^2 - |s0|^2`, `|x - A| <= 7950 y^5` by H3, `A = 15 mu |s0| e0^2 G`. Then
`|s| = sqrt(|s0|^2 + x) = |s0| + A/(2|s0|) + rho'` with

        |rho'| <= |x - A|/(2|s0|) + (|x - A| + |A|)^2/(2|s0|^3).

With `|x - A| <= 7950 y^5`, `|A| <= 25 |s0| y^3`, and `|s0| >= y` (the extra floor the `|s|` form
needs), the arithmetic is `(7921/2) y^5 + (25091/2) y^6/|s0| + (25 y^3)^2 |s0|^2/(2|s0|^3) <=
17000 y^5` (theorem `two_sided_s_sharp_constant`). The two-sided pin is on `|s|`; the sign of
`A` is not controlled here (it is the hit question of note 87 s.7-8).

## 7. Constants as monotone functions of `H`

For each constant the explicit `H`-dependence, before the smallness `rho y <= 10^-6` is imposed,
is nondecreasing:

| Quantity | General-`H` value | With `rho y <= 10^-6` |
| --- | --- | --- |
| `Lambda` slack | `(H^2+1) y^2 <= 26 rho^2 y^2` | `26 rho^2 y^2` |
| speed drop `W` | `<= (3/2) y` | `(3/2) y` |
| `I2, I3, I4` | `3.3 y, 3.3 y^3, 3.3 y^5` | same |
| Theorem A | `264 + 990 H y` (times `y^6`) | `270` |
| H3 | `7921 |s0| + 25091 y` (times `y^5`) | `7950` |
| `|s|` two-sided | `3960.5 + 12545.5 y/|s0| + 312.5 y/|s0|` (times `y^5`) | `17000` |
| Corollary C | `15 mu |s0| e0^2 * 14550` (times `y^5`) | `2.2*10^5` |

Each formula is a nondecreasing function of `H` (through `rho`), and `S*(H) = 10^12 rho^2` is
nondecreasing, so a single `H` serves every statement. For one orbit `H = h_max/sqrt(GM a_lo)` is
one number (Theorem U: `|h| <= (|L| + mu_in sqrt(kappa a_hi))/mu_out` at every launch), so DR is
uniform over the trips with constants depending on `L`, not on the trip index.

## 8. Corollary C and the explicit zero-mean Kepler primitive

**The primitive (the new device).** `K = {x : a in [1/2,2], e in [.05,.95]}`; `Omega = {eps < 0,
s != 0}`. On `Omega` the Kepler flow is complete, smooth and periodic with smooth period
`P(x) = 2 pi sqrt(a^3/kappa)`. For `g = qq^T - M` (zero mean) put

        W(x) = (1/P) int_0^P tau g(Phi_tau x) d tau.

Then `LW = g`: differentiate `W(Phi_sigma x)` in `sigma` (J5). In eccentric-anomaly coordinates
`(x,y) = (cos E, sin E)` the fourth-degree polynomial `P` of note 18 has `DP = (1-h)(qq - M)`, and
its coefficient sum is `1/2 + 2 + 4 + 1 + 5/3 < 10`, so `|W1| = a^(3/2)|P|/sqrt(kappa) <=
10 a^{7/2}/sqrt(kappa) <= 227` on `K` (kappa >= 1/4, a <= 2). This is the **explicit** primitive
that replaces "`C_W` not explicit" of `r2-g1-drift-averaging-remainder-h3`. The special-scalar
sums are checked in the sibling program; the closed-form integral is the hand step named below.

**Corollary C.** With `w = v0 - v`, `dt/R^3 = dw/(R Lambda)` and `d(1/R)/dw = -(v0-w)/Lambda`.
Three pieces, each a scalar bound:

- (i) `1/Lambda` for `1`: `27 y^2 * (1/2) I3 <= 50 y^5` (theorem `corollary_C_piece_clock`).
- (ii) `1/R` for `P(w)`: `|1/R - P| <= 300 y^4`, cost `(1/2) 300 y^4 W <= 500 y^5` using
  `v0 W <= 5/S` and `W <= 3.2 y` (theorem `corollary_C_piece_radial`). This is the new point
  versus note 87 s.4: `v0 W <= 5/S` replaces `v0 <= 2/sqrt(S)`.
- (iii) `(N.i)(N.j)` for `F + w F1`: `N - N0 - w D = O(1/S)`, cost `4000 y^2 I3 <= 1.4*10^4 y^5`
  (theorem `corollary_C_piece_angle`).

The sum `50 + 500 + 14000 = 14550`, times `15 mu |s0| e0^2 <= 15`, is `<= 2.2*10^5 y^5`
(theorem `corollary_C_total_constant`). The **endpoint matching** of note 87 (predicted final `w`
versus the true one) is *not* needed for a statement at every `t`.

## 9. The pointwise DR inputs and sharpness

**DR.** (a) is Theorem A (`270 S^-3`). (b) from `eps = -kappa/(2a)`:
`kappa(a - a0) = 2 a a0 (eps - eps0)`, so `|a - a0| <= 2 a_hi^2 * 270 S^-3/kappa =
540 a_hi^2 S^-3/kappa`. (c) `| |s|(t) - |s|(t0) | <= 48 I3 <= 158.4 S^(-3/2) <= 160 S^(-3/2)`
(theorem `pointwise_dr_inputs`). The constant `158.4 = 48 * 3.3`.

**Sharpness.** Grant H3 and (B). A pure radial launch has a turn with `B >= 2S`; Lemma I gives
`|v| <= 1.52 y` on the excursion and each leg crosses `[S,2S]`, so
`I3 >= 2 (3/8) / 1.52 y^3 >= 0.49 y^3` (theorems `speed_cap_on_excursion`, `i3_lower_constant`).
With `|h0| = 0`, `|N - N0| <= 660 y^4`, so the integrand `(N.i)(N.j)` has the sign of `c0` and
`|G| >= 0.49 (|c0| - 1320 y^4) y^3`. By (B),
`| |s|(T) - |s0| | >= (15/2) m y^3 - 3*10^5 y^5 - 4851 y^7 >= 3 m y^3` for `m >= 10^6 y^2`,
`y <= 10^-6` (theorem `spin_lower_bound_sharp`). Hence `3/2` is **attained**. Conversely, for any
`C` and `m`, `C y^2 < 3 m` gives `3 m y^3 > C y^5`, so no bound `C S^(-5/2)` holds: `5/2` is
**false** (theorem `five_halves_is_false`). Averaging removes only the inner phase; the surviving
secular torque is `A(t)`, of exact size `S^(-3/2)`.

## 10. The vector form at `e0 = 0`

At `e0 = 0` the launch axes `i = b0/e0` are undefined, but the leading term is polynomial in
`b0, s0`. With `i = b0/e0`, `k = s0/|s0|`, `j = k x i`, `X = N.i`, `Y = N.j`: `N.b0 = e0 X` and
`N.(s0 x b0) = |s0| e0 Y`, so

        |s0| e0^2 X Y = (N.b0)(N.(s0 x b0)) = 15 mu Gamma_vec(t),

a polynomial that vanishes at `e0 = 0` (theorems `vector_form_is_polynomial`,
`vector_form_vanishes_at_e0_zero`). The same vector form is note 87 s.6's `c0, c1`; and it equals
`15 mu |s0| e0^2 G` for `e0 > 0`. So H3 and Corollary C need no division by `e0`.

## 11. What is shown, and what stays open

Shown (hand, scalar parts checked as listed): Lemma I with general `H`; Theorem A with `270`; H3
with `7950`; the two-sided `|s|` with `17000`; Corollary C with `2.2*10^5`; the DR inputs; the
sharpness statements; the vector form; and the monotone `H`-dependence of section 7.

Named `sorry` (the two analytic inputs; hand steps not re-run here):

- **`note_87_section_2_tidal_bounds` (H1/H2).** `|T| <= 2 m3 r/(R-r)^3`,
  `|T - T0| <= 3 m3 r^2/(R-r)^4`, `|U| <= (3/4) m_tot r^2/(R-r)^4`,
  `|Psi*| <= m3 r^2/(R-r)^3`, `|grad_Y Psi*| <= 3 m3 r^2/(R-r)^4`. Derivation: differentiate
  `F(z) = z/|z|^3` and Taylor with integral remainder on the segment `Y + s q` (three steps;
  scalar algebra in the sibling program). Not read from note 87 here; `LEAF_B` and the audit use
  the general-mass form.
- **`kepler_zero_mean_primitive_bound` (N18).** The closed-form `W1` with `LW1 = qq^T - M` and
  `|W1| <= 10 a^{7/2}/sqrt(kappa) <= 227`, plus the companion bounds `|M| <= 3 a^2`,
  `|M'| <= m'/R^3`, `|W1' - (qq^T - M)| <= d1/R^3`. The explicit `int tau (qq^T - M) d tau` is
  the hand step; the coefficient sums are checked in the sibling program.

Neither is closed here, so this leaf is **proved-conditional** and **not strictly closed**. If
either input's constants were wrong the exponent stays and only the constants change, so the four
statements of section 2 remain true with different numbers.

Not touched: the hit decision `J(t) > 0` and the sign of `A(t)` (note 87 s.7-8); the re-entry
state (S2); the literal `|h| <= 5` at heights `H > 5` needs the larger `S*(H)` above. The
sibling S1 corrections are used, not re-proved: the far-gap test holds for `d <= a` (not `2a`)
and the re-entry loss is `S^(-3/2)` (not `S^-2`) — both consistent with the `3/2` exponent proved
sharp here; those residuals (`s1-excursions-r23..r28`, `r31..r34`) belong to other leaves.

## Files

`three_bodies/leaves/b4-s1-excursions-sharp-drift-constants.totum.py` (runs; 23 theorems, 2 named
`sorry`, matching the two inputs of section 11). Related: `r2-g1-drift-*` (8 leaves),
`s1-spin-and-energy-drift-whole-excursion`, `b4-s1-excursions-tidal-source-audit.totum.py`.
