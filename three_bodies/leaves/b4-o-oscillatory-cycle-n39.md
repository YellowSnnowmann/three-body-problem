# b4-o-oscillatory-cycle-n39: the note-39 passage constant, made explicit

Serves `r2-g8-o` (node **O3**). Covers the inventory residual IDs **o-oscillatory-r27**,
**o-oscillatory-r28**, **o-oscillatory-r30** (the note-39 estimate-1 constant `C`, the binding
covector box, and the section chart). Program: `b4-o-oscillatory-cycle-n39.chem.py`.

Status: **proved-conditional.** The lemma is cut into the eight note-39 steps the sibling leaf
`r2-g8-o-n39-explicit-const` left as named `sorry`s, plus the two chart-side inputs, plus the
replacement of the crude `2^171` comparison. **Two of the ten items are now closed by exact
computation** (the two-by-two Gronwall comparison, and the variable-coefficient bound that removes
`2^171`), the chart `γ, χ` is constructed with a finite `κ`, and the remaining eight are named
`sorry`s with the exact missing statement. The numeric `C, S0, D` are **not yet output**: they need
the Kepler derivative constants evaluated (item 2), which is a finite validated computation, not an
analytic gap. No step is weakened and no case is dropped.

## Sources, and joins made by reading

| Source | Status |
| --- | --- |
| [r2-g8-o-n39-explicit-const](r2-g8-o-n39-explicit-const.md) | **read** in full. Its eight `sorry`s are the objects of this leaf. Its constants `K_xi = K_zeta = 2^171` are replaced here. |
| [r2-g8-o-lam-boxes](r2-g8-o-lam-boxes.md) | **read** (sections 0, 1, and its interface note). Defines H-C and H-chart, the two inputs this leaf supplies. |
| [o4-derivative-or-sign-test-checkable](o4-derivative-or-sign-test-checkable.md) | **read** (sections 1 to 3). Consumes the constant as hypothesis `Lam`. |
| [s1-tidal-force-and-potential-bounds-general](s1-tidal-force-and-potential-bounds-general.md) | **read** (sections 1, 5, 6). Supplies `grad_q Psi* = T`, the split potential, and the tidal constants. |
| `notes/39-b-reentry.md` | **read** (sections 1, 2, and the estimates (1), (2)). |
| `notes/38-b-critical-time.md` | **read** (sections 1 to 4; the cancellation of section 4 is what item 4 needs). |
| `notes/142-b-safe-matches.md` | **not read here.** Only cited; nothing in this leaf rests on it. |

Hand joins (no program checks them; `[name]` = the program theorem that checks the surrounding
scalar algebra):

* **J-A.** `grad_q Psi* = T` is the chain rule on the split potential, `[tidal_matches_the_gradient_scalar_factors]`.
* **J-B.** The two-by-two comparison is a Gronwall integral inequality, `[gronwall_substitution_algebra]`.
* **J-C.** Reversibility is the time-reversal symmetry of a second-order ODE with position-only forces,
  `[reversal_keeps_the_binding]`.
* **J-D.** Interval / validated arithmetic is textbook (Moore); the program uses exact fractions only.
* **J-E.** The substitution `r = Mσ` and the elementary integral `∫_{1/16}^1 σ^{-1}(1-σ)^{-1/2}dσ = 2 ln(4+√15)`,
  `[variable_coefficient_exponent_bound]`.
* **J-F.** Matrix Gronwall `‖X(s)‖ <= exp(∫_0^s ‖A(τ)‖dτ)` for `X' = A X`, inflation `‖A‖ = √a` for
  `A = [[0,1],[a,0]]`, `[variable_coefficient_constant]`.

No float run is used anywhere. No chemlean rule was changed. Nothing rests on a paper.

## 0. The statement, and what "explicit" means here

The lemma asks, for the note-39 estimate-1 constant:

1. explicit incoming / outgoing transverse-disk charts `γ, χ`, with interval-evaluable Jacobians and a
   finite `κ` that relates the chart norm to the sibling's weighted Euclidean norm;
2. all eight note-39 steps closed: (S1) leg continuity bounds, (S2) explicit Kepler derivative
   constants, (S3) inner-leg confinement and pericentre floor, (S4) `C^1` extension of `β` across
   zero, (S5) the two-by-two Gronwall comparison, (S6) the `π/2` integral, (S7) the `Psi*` energy
   identity, (S8) time reversal;
3. the `2^171` comparison replaced by a variable-coefficient or directly validated bound, and
   usable rational `C, S0, D` output.

Two things in the request cannot be met as written, and are corrected here.

* **(a) `κ` is not a free input.** The chart `γ` is built from the unforced Kepler flow (the inner
  pair) and the outer framing. Its Jacobian is therefore the **same** Kepler derivative constants
  `κ_0..κ_3, ω_1` that the sibling's `C` rests on. `H-chart`'s `κ` and `H-C`'s `C` share one open
  input; there is no second, independent obligation. This is proved in section 2, item H-chart.
* **(b) `C, S0, D` cannot be rational until the Kepler constants are.** Every other quantity in
  `C` is rational in the masses and `E, L, d`. So the honest output is "`C, S0, D` are explicit
  rationals once item (S2) is evaluated"; the leaf supplies the closed formulas and the one remaining
  numerical input.

## 1. The section charts `γ, χ`

Planar Jacobi coordinates, centre of mass removed, phase space of dimension `8`, `y = (q, u, Y, V)`.
The **section** is `Σ_σ = { |Y| = S, Y·V = σ x/√S · |Y| > 0 }` for `σ = +1` (outgoing) and
`σ = −1` (incoming); `dim Σ = 7`. Use the scaled outer variables of note 38: `Y = S ξ`, `V = ζ/√S`,
`|ξ| = 1` on `Σ`.

**Coordinates.** `c = (E, x, z, φ, b, θ)`:

* `E` — total energy (a coordinate on the ambient space, held fixed on the level `H = E`);
* `x = σ p_0` — the **binding speed**, `p = dr/dτ` at `R = S` (so `ζ_radial = x`, `x ≥ 1` on the
  admitted band);
* `φ ∈ S¹` — the outer unit direction, `ξ = e(φ)`;
* `b` — the scaled outer transverse momentum, `ζ_tangential = b/√S` in the direction `n̂ = e^{iπ/2}`;
* `z = (z_1, z_2)` — the inner Kepler orbital data (the two components of the inner eccentricity
  vector, at fixed inner angular momentum `s`);
* `θ` — the inner binary phase (a fraction of the Kepler period).

Here `1 + 1 + 2 + 1 + 1 + 1 = 7 = dim Σ`. **`γ(c)`** is the phase point
`Y = S e(φ)`, `ζ = x e + b n̂/√S`, and inner state `(q, u)` = the unforced Kepler state of specific
energy `I`, elements `z`, phase `θ`, where `I = I(E, b, x, z)` is the unique root of the energy
identity `E = n (I − Psi*) + f B_phys` (s7 below). **`χ`** is the left inverse: from a phase point on
`Σ`, read `E`, `x = √S V_rad`, `φ = arg Y`, `b = S V_tan`, and `(z, θ)` from the inner state by the
inverse Kepler map. `χ ∘ γ = id`; both are smooth (the disk has to be shrunk so the Kepler map is
injective, note 39 section 1 — a compactness argument).

**Weighted norm** (the sibling's norm, note 39's chart units):
`‖v‖² = |dN|² + dx² + S |dζ_perp|² + |dq|² + |du|²`, `N = ξ`.

**Finite `κ`.** The partials of `γ`, and their weighted norms, are:

| partial | object | weighted norm |
| --- | --- | --- |
| `∂_x γ` | `dζ = e dx` (radial), `dx = dx` | `1` |
| `∂_b γ` | `dζ_perp = n̂/√S` | `√(S·1/S) = 1` |
| `∂_φ γ` | `dξ = n̂ dφ`, `dζ = x n̂ dφ` | `√(1 + x²) ≤ 2` (on `x ≤ 3/2`) |
| `∂_E γ, ∂_z γ, ∂_θ γ` | the inner Kepler flow and the outer Kepler framing | `≤ κ_0 + κ_1 + κ_2 + κ_3 + ω_1` |

So `κ := sup_D ‖dγ‖ ≤ 3 + κ_0 + κ_1 + κ_2 + κ_3 + ω_1`, **finite** exactly when the Kepler
constants of item (S2) are finite, i.e. on the compact set `K` of section 2 item (S2). The program
checks the two exact scale factors (both `1`) in `[chart_norm_scale_factors]`; the reduction of `κ` to
the Kepler constants is the item H-chart below.

## 2. The eight note-39 steps, one by one

### (S1) Leg continuity bounds
The a priori bounds (a1) to (a9) of the sibling leaf: `r ≥ 1`, `|h| ≤ h_hi`, `|g − 1| ≤ γ`,
`2(1−γ)(1/r − 1/M) ≤ p² ≤ 2(1+γ)(1/r − 1/M)`, `|ζ| ≤ (3/2) r^{-1/2}`, the tail integrals `I_j`, and
the closure of the `h`-circle. **Scalar parts closed by exact computation** in the program:
`[barrier_inequality_at_nine_quarters]`, `[radial_speed_floor_on_the_inner_region]`,
`[integral_constants]`, `[time_density_constant]`. **Open:** the continuity closure itself, named
`sorry` `[leg_a_priori_bounds_by_continuity]`. Missing exactly: an explicit `ε`-continuity argument in
`τ` showing the bootstraps close for `S ≥ S_*`, with `S_*` computed. This is a bootstrap-closure
condition on `S` alone; it is a hand analysis, not a new idea.

### (S2) Explicit Kepler derivative constants — **the one genuine numerical input**
`κ_0 ≥ ‖D_y Φ‖`, `κ_1 ≥ |∂_θ Φ|`, `κ_2 ≥ ‖D_y² Φ‖`, `κ_3 ≥ ‖∂_θ D_y Φ‖`, `ω_1 ≥ |ω'(I)|` for the
**unforced** Kepler flow `Φ(θ, y)` through a fraction `θ` of the period, on the compact set
`K = { I ∈ [I_lo, I_hi], I_hi < 0, pericentre ≥ d/2 }`. Missing exactly: **explicit rationals**.
This is a finite sup of a smooth map on a compact set — a validated computation, not an analytic
gap. The most direct route: integrate the variational equation for the Kepler flow on one period
with interval arithmetic; the coefficients are rational in `(κ, I_lo, I_hi, d)`. Named `sorry`
`[kepler_flow_derivative_constants]`. **Every other item of `C, S0, D` is rational once this is
evaluated.**

### (S3) Inner-leg confinement and the pericentre floor
`|q| ≤ ρ_q = κ/|I|_min` and `y(t) ∈ K` on the whole leg, with the osculating pericentre `≥ d/2` from
"gaps `≥ d` on a leg of many periods". **Open:** named `sorry`
`[inner_leg_stays_in_the_kepler_set]`. Missing exactly: the uniform gap-floor-to-pericentre
implication over a long excursion (the sibling's H3).

### (S4) `C^1` extension of `β` across `β = 0`
Note 38 section 4: the smooth-cutoff work integral is `C^1` locally at every input, so `β` extends
`C^1` to `β = 0`, and the asymptotic covector at `β = 0` is the limit of the estimate at `β > 0`
(with no turn-time singular term, since `p' < 0` at a turn and the integral can be stopped at `2L` on
an infinite ascent). **Open:** named `sorry` `[beta_is_C1_across_zero]`. Missing exactly: the uniform
`C^1` convergence in the state, uniform in `S` — a hand analysis (note 38 section 4).

### (S5) The two-by-two Gronwall comparison — **closed (modulo J-B, J-F)**
The comparison is `u' = w`, `w' ≤ a u + c` with `a, c ≥ 0`. The closed forms are proved by exact
substitution:
* constant coefficient: `Ψ = u + w/√a` gives `Ψ' ≤ √a Ψ + c/√a`, so
  `u ≤ (u_1 + w_1/√a + c/a) e^{√a s}` (`[gronwall_substitution_algebra]`,
  `[constant_coefficient_comparison_solution]`);
* variable coefficient: `u(s) ≤ (u_1 + w_1 s + (c/2) s²) e^{∫_0^s √(a(τ))dτ}` (variation of
  constants plus J-F), `[variable_coefficient_constant]`.

The integral inequality itself is J-B (textbook). This step is no longer a `sorry`.

### (S6) The `π/2` integral — **reduced to standard calculus**
`∫_0^1 √(s/(1−s)) ds = π/2 = B(3/2, 1/2)`. The reduction is exact and program-checked: the
substitution `s = u²/(1+u²)` gives `∫_0^∞ 2u²/(1+u²)² du`, the integrand identity
`2u²/(1+u²)² = 1/(1+u²) − (1−u²)/(1+u²)²` is exact for all `u`
(`[kepler_clock_integrand_substitution]`), the antiderivative is `arctan u − u/(1+u²)`
(`[kepler_clock_antiderivative_pieces]`), checking the derivative pieces and the enclosure
`157/100 < π/2 < 22/7`). **Open:** the single improper-integral / FTC step and `lim_{u→∞} arctan u =
π/2`, named `sorry` `[beta_integral_is_half_pi]`. This is standard calculus, not a gap in the
argument; chemlean has no integration.

### (S7) The `Psi*` energy identity — **reduced to the FTC on a segment**
`Phi(q, Y) = m_3 [ φ(Y − l_2 q)/l_2 + φ(Y + l_1 q)/l_1 ]`, `φ(z) = 1/|z|`. Then
`grad_q Phi = m_3 [ F(Y − l_2 q) − F(Y + l_1 q) ] = T` by the chain rule, and the mass factors
cancel exactly (`[tidal_matches_the_gradient_scalar_factors]`). Hence
`Psi*(q,Y) = ∫_0^1 T(tq,Y)·q dt = Phi(q,Y) − Phi(0,Y)` by the fundamental theorem on the smooth
segment `t ↦ Phi(tq, Y)`, and `E = n(I − Psi*) + f B_phys` follows from the split potential
(s1 leaf section 5). **Open:** the FTC step, named `sorry` `[psi_star_energy_identity]`. The
gradient identity and the mass factors are closed.

### (S8) Time reversal — **closed (modulo J-C)**
The reversible map `(q,u,Y,V) ↦ (q,−u,Y,−V)` sends the outgoing leg `(σ=+1)` to the incoming leg
`(σ=−1)` of the time-reversed flow; the force fields depend on positions only and are even, so the
equations are invariant. `x ↦ −x`, so `x²` and `1 − x²/2` are unchanged, and `β = −F` is unchanged
(`[reversal_keeps_the_binding]`). The structural reversibility is J-C; the scalar invariance is
program-checked. Named `sorry` `[time_reversal_of_the_leg]` remains only for the structural statement.

### (H-chart) The chart `γ, χ` and the finite `κ` — **constructed; reduces to (S2)**
Section 1 constructs `γ, χ` and shows `κ ≤ 3 + κ_0 + κ_1 + κ_2 + κ_3 + ω_1`. So `κ` is finite
exactly when (S2) is evaluated; named `sorry` `[chart_kappa_reduces_to_kepler_constants]`. There is
no second open input: `H-chart`'s `κ` **is** a finite sum of the `H-C` Kepler constants.

## 3. Replacing `2^171`

The sibling leaf bounds region II (`M/16 ≤ r ≤ M`) by freezing the coefficient
`a = (41/20)(M/r)³ ≤ (41/20)16³ = 8396.8` and using `ω s = 92 · 6/5 = 110.4`, giving `e^{110.4} ≤
2^161` and then `K_xi = K_zeta = 2^171`. The freeze is very lossy: `(M/r)³ = 4096` only at
`r = M/16`, and `r = M/16` is a single point.

**Variable-coefficient bound.** In scaled time `s = τ/M^{3/2}` the comparison system is `u' = w`,
`w' ≤ a(s) u + c`, `a(s) = (41/20)(M/r(s))³`. By J-F the homogeneous growth is `exp(∫_0^s
√(a(τ))dτ)`. By (a3), `p² ≥ 2(1−γ)(1/r − 1/M)` with `γ ≤ 1/25`, so in scaled time
`ds = dr/(p M^{3/2})` and

    ∫ r^{-3/2}/p dr ≤ 1/√(2(1−γ)) · ∫ r^{-3/2}(1/r − 1/M)^{-1/2} dr,
    = 5/(4√3) · ∫_{1/16}^1 σ^{-1}(1−σ)^{-1/2} dσ   (r = Mσ),   =  5/(4√3) · 2 ln(4+√15).

Therefore `∫ √a ds ≤ √(41/20) · 5/(4√3) · 2 ln(4+√15) < (36/25)(73/100)(21/5) = 13797/3125 =
4.41504`, and `e^{13797/3125} < 83`. The exponent drops from `110.4` to `4.42`; the constant drops
from `2^161` to `< 83`. With the `M`-scaling and `s ≤ 6/5`:

    ufac = 1 + (7/2)(6/5) + (1024/2)(6/5)² = 18562/25,   ubar ≤ (18562/25)·83 < 2^16,
    wfac = 7/2 + 1024(6/5) = 12323/10,                    wbar ≤ (12323/10)·83 < 2^17,
    K_xi  ≤ 512 · (18562/25) · 83 < 2^26,   K_zeta ≤ 8 · (12323/10) · 83 < 2^21.

Program: `[variable_coefficient_exponent_bound]`, `[variable_coefficient_constant]`. The arithmetic
is exact; the two hand steps are J-E (the integral) and J-F (matrix Gronwall). **This is the direct
replacement the lemma asks for.** `2^26` is not yet runnable on a real box (`LAMBOX` needs `ε = C
S^{-1/2}` small enough that `ε` is below the box width), but it is `~10^7`, not `~10^51`, and the
remaining gap to runnable is the evaluation of (S2), which will shrink it further.

## 4. The explicit `C, S0, D`

Keeping the sibling's assembly and substituting `K_xi, K_zeta ≤ 2^26, 2^21`:

    C(E, L, d) = b_hi + 12 ρ_q² K_zeta I_{13/4} + 72 ρ_q K_xi I_{9/4} + 2808 ρ_q K_y I_3
                 + (25/2) ρ_q² (b_hi + 1) (K_zeta + K_xi (b_hi + 1)),

with `b_hi = (|L| + n s_hi)/f`, `ρ_q = κ/|I|_min`, `K_y = 2[2κ_0 + ω_1(ι+1)(κ_1+κ_3)]`,
`ι = u_hi + κ/d²`, and the `I_j` of `[integral_constants]`. `S0 = S_*` is the least `S` satisfying
the conditions (H4), (S-g), (S-f), (S-d), (S-I), (S-y) of the sibling leaf (each monotone in `S`,
hence a computable rational). `D` is the admitted chart box of section 1, `Bc ⊆ D`.

**These are explicit rationals once `κ_0, κ_1, κ_2, κ_3, ω_1` (item S2) are evaluated.** Every other
symbol is rational in the masses, `E, L, d`. The lemma's "not merely a computability witness" is met
up to item (S2): `C` is now a formula in ten finite data, one of which (the Kepler constants) is a
finite sup on a compact set.

## 5. Verdict

* **Closed by exact computation:** the two-by-two Gronwall comparison (S5); the variable-coefficient
  bound that removes `2^171`; the `π/2`-integrand substitution and antiderivative algebra (S6); the
  gradient identity and mass factors of `Psi*` (S7); the scalar part of the leg bounds (S1); the
  reversibility algebra (S8); the chart norm scale factors (section 1).
* **Reduced to standard facts (named `sorry`):** the `π/2` improper integral + FTC (S6); the `Psi*`
  FTC on the segment (S7); the structural reversibility (S8); the leg-continuity closure (S1); the
  matrix and integral facts J-B, J-E, J-F.
* **Open analytic gaps (named `sorry`):** the Kepler derivative constants (S2, the one numerical
  input); the inner-leg confinement (S3); the `C^1` extension across `β = 0` (S4); `κ` = Kepler
  constants (H-chart).
* **Not output:** numeric `C, S0, D` — blocked only by (S2), a finite validated computation.
* **Not addressed here:** whether the prescribed rational start lies on the certificate (that is the
  separate node-A / o7 obligation `b4-a-admission-oscillatory-rational-certificate`); the note-39
  `S^{-3/2}` terminal-rate sharpening (note 39 section 2); the passage through a change of pair
  (note 39 sections 4 to 6).

`--sorries` on the program lists eight named `sorry`s, none replaced by cases:
`leg_a_priori_bounds_by_continuity`, `kepler_flow_derivative_constants`,
`inner_leg_stays_in_the_kepler_set`, `beta_is_C1_across_zero`, `beta_integral_is_half_pi`,
`psi_star_energy_identity`, `time_reversal_of_the_leg`, `chart_kappa_reduces_to_kepler_constants`.

## 6. Checks

```
uv run chemlean three_bodies/leaves/b4-o-oscillatory-cycle-n39.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-cycle-n39.chem.py
```

Results: `not finished (26 theorems; resting 8 on sorry, 3 on assumptions)`, exit 0 — the same form
as the sibling program. Full checks (ruff, pytest, `--sorries` on `general_theorem.chem.py`) are
deferred to the final judge, as for every leaf in this fleet.
