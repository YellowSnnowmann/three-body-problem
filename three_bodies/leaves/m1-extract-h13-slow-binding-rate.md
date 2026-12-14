# m1-extract-h13: mechanical micro-ledger for h13-slow-binding-rate under parent H1

**Scope.** Child **h13** of node **H1** under **H** (and hence under **M1**), with the
statement in [`h13-slow-binding-rate.md`](h13-slow-binding-rate.md) and its power count in
[`h13-slow-binding-rate.chem.py`](h13-slow-binding-rate.chem.py). This is a ledger, not a proof:
it writes no chemlean program, edits no existing file, and closes no node. h13 stays
**conditional**. Nothing here declares a strict closure.

**The remaining claim, exactly.** Fix the mass setup of note 183. Let `B` be the osculating
outer energy, `x = -ρB/p²` the scaled binding, `p` the small parameter, `w = 1/|Y|`. The child
claims a chain of scalar bounds ending in

    |dx/dt| ≤ C p⁷,      C = (1/ν) √(6K) · 81 F₀ = O(1) in p,

and, as consequences, `|dx| ≤ 2π C p⁷` over one inner revolution and `|dx| ≤ C M p⁴` over one
outer window of length `M p⁻³`. The arithmetic half is machine-checked in the `.chem.py`; the
physical inputs are read joins. A separate hand correction (section 4 of the child) swaps two
window figures of the task wording. The task wording is not the child's claim; the child's
corrected claim is what this ledger covers.

**Joins made by reading (no program checks these).**

- J1, the Jacobi-form equations of motion, with the masses of note 183.
- J2, `|q| ≤ qbar` on the trapped set (notes 183, 184 s.1).
- J3, `h = Y × V`, `H = √K/p + O(1)`, so `p²Q = 1 + O(p)` for `Q = H²/K` (note 184 s.1).
- J4, `B < 0` on the trapped set.
- J5, the absolute constant `C3` in `|D³g(y)[u,u,w]| ≤ C3 |u|²|w|/|y|⁴` (existence only).

**Sources, and read status.** Read in full: `h13-slow-binding-rate.md` (167 lines) and
`h13-slow-binding-rate.chem.py` (88 lines). Read only the directly linked dependency material
needed for the blockers: note [184](../notes/184-b-polar-band.md) section 1 and note
[183](../notes/183-b-polar-torque.md) sections 1-2 (the setup, the mass dictionary and the `H`,
`Q`, `p` definitions). Not read, not used: note 89 (the child says nothing rests on it), notes
52, 95, 99, 100, 101, 104, 105, and any outside paper. The child uses no outside paper.

**Method.** Each eligible row is one self-contained elementary implication: exact hypotheses,
one exact conclusion, exactly one proof step. The step is a finite polynomial identity, an
order or quotient comparison, a substitution, or a reciprocal/square step. A row names the
routine that checks it (`show`, `change`, `given`, `exact`). No new or lax proof rule is
proposed. A scalar or geometric hypothesis is admitted only as the exact antecedent of the
implication; no desired conclusion is hidden as a hypothesis. The `.chem.py` already closes the
pure-arithmetic subset; those rows are cross-referenced in section 3.

**Legend.** ELIGIBLE = finite algebra, order, substitution or quotient that current chemlean can
check and that needs none of the excluded inputs. DROPPED = needs A06 (FTC2), A15 (symbolic
trigonometry), wave-integral composition, a cited source, an unproved read-only join, external
analysis, or numerical evidence, or is the open dynamical conclusion itself.

## 1. The exact remaining claim, split

The child's claim decomposes into five physical joins (dropped), one hand Taylor step (dropped),
and the arithmetic chain `w → V → force → B-rate → x-rate → windows`. Only the arithmetic chain
is eligible. The chain has these links:

1. `w ≤ 3p²` from the outer-periapse lower bound on `|Y|`.
2. `w⁴ ≤ 81p⁸`.
3. `|V|² ≤ 6K p²`, then `|V| ≤ √(6K) p`.
4. `|∇_Y Ψ| ≤ 81 F₀ p⁸` from `|∇_Y Ψ| ≤ F₀ w⁴`.
5. `|dB/dt| ≤ 81 F₀ S p⁹` from force × speed, with `S = √(6K)`, `K/γ` factored.
6. `|dx/dt| ≤ C p⁷` by dividing by `p²` and using `ρK/γ = 1/ν`.
7. One outer window `M p⁻³` moves `x` by ≤ `C M p⁴`.
8. One inner revolution of length ≤ 7 moves `x` by ≤ `7 C p⁷`.
9. A traverse of width `d` needs `C p⁷ T ≥ d`.

## 2. Case coverage

Every case of the child's claim is assigned eligible rows or entered in section 4. No case is
omitted.

| case | exact case | disposition |
| --- | --- | --- |
| C01 | The Jacobi-form setup and mass dictionary | joins J1; mass algebra H13-E01 |
| C02 | The tide expansion, dipole term | cancellation H13-E02 |
| C03 | The tide expansion, quadrupole term | coefficient H13-E03; integral remainder dropped (D06) |
| C04 | The `D³g` bound and `C3` | dropped (D05); `F₀ > 0` H13-E19 |
| C05 | `|q| ≤ |Y|/4` pointwise separation | dropped (D08); not needed once `F₀` is a hypothesis |
| C06 | Lower bound `|Y| ≥ 1/(3p²)`, `w ≤ 3p²` | derivation dropped (D07); the reciprocal step H13-E06 |
| C07 | Speed bound `V² ≤ 6K p²` and `|V| ≤ √(6K) p` | H13-E08, H13-E09 |
| C08 | Force bound `≤ 81 F₀ p⁸` | H13-E10 |
| C09 | The product force × speed `≤ 81 F₀ S p⁹` | H13-E11 |
| C10 | The `B`-rate `≤ (K/γ) S 81 F₀ p⁹` | derivation dropped (D09); the product H13-E13 |
| C11 | The `x`-rate `≤ C p⁷`, either sign of the rate | H13-E14, absolute value covers both signs |
| C12 | One outer window of length `M p⁻³` | H13-E15; window length from the period dropped (D11) |
| C13 | One inner revolution of length `2π` | H13-E16 conditional on `W ≤ 7`; `2π < 7` dropped (D10) |
| C14 | A traverse of width `d`, time `T` | H13-E17; the real-motion application dropped (D13) |
| C15 | Both time directions (time reversal) | the absolute-value rows are symmetric; the symmetry claim dropped (D12) |
| C16 | The constant `C` is `p`-independent and positive | H13-E20; the uniformity selection dropped (D16) |
| C17 | The corrected window figures (task `C p⁴` vs. revolution `2π C p⁷`) | H13-E15, H13-E16 |
| C18 | Canonically changed (averaged) coordinates | dropped (D14) |
| C19 | The float run | dropped (D15) |
| C20 | The final "there is `C` with `|dx/dt| ≤ C p⁷`" for a real orbit | dropped (D17); only the conditional arithmetic is eligible |
| C21 | Any route through A06, A15, or wave-integral composition | excluded (D18) |
| C22 | Cited sources | none used; note 89 dropped (D19) |

## 3. Eligible obligations

**H13-E01. The mass product is positive.**
*Hypotheses:* `α > 0`, `β > 0`, `α + β = 1`, `ν = αβ`.
*Conclusion:* `ν > 0`.
*Step:* a product of two positives is positive; `ν = αβ`.
*Route:* `show`; order.

**H13-E02. The dipole term cancels.**
*Hypotheses:* `m₁ = α`, `m₂ = β`, `s₁ = β`, `s₂ = -α`.
*Conclusion:* `m₁s₁ + m₂s₂ = 0`.
*Step:* substitute to get `αβ + β(-α)`; the two terms are equal and opposite.
*Route:* `show(alpha*beta + beta*(-alpha) == 0)`; polynomial identity.

**H13-E03. The quadrupole coefficient is `ν`.**
*Hypotheses:* `m₁ = α`, `m₂ = β`, `s₁ = β`, `s₂ = -α`, `α + β = 1`, `ν = αβ`.
*Conclusion:* `m₁s₁² + m₂s₂² = ν`.
*Step:* substitute: `αβ² + βα² = αβ(α+β) = αβ = ν`.
*Route:* `show`; factor and substitute `α+β == 1`.

**H13-E04. The reduced-mass coefficient.**
*Hypotheses:* `γ > 0`, `ν > 0`, `K = 1 + γ`, `ρ = γ/(Kν)`.
*Conclusion:* `ρK/γ = 1/ν`.
*Step:* substitute `ρ`; the `γ` and `K` cancel.
*Route:* `show`; quotient algebra.

**H13-E05. The scaled-rate coefficient.**
*Hypotheses:* `ρ > 0`, `γ > 0`, `ν > 0`, `K > 0`, `p > 0`, `ρK/γ = 1/ν`.
*Conclusion:* `ρK/(γp²) = 1/(νp²)`.
*Step:* substitute `ρK/γ = 1/ν` and divide the result by `p²`.
*Route:* `show`; substitution and quotient.

**H13-E06. The inverse separation is at most `3p²`.**
*Hypotheses:* `p > 0`, `Y > 0`, `w = 1/Y`, `Y ≥ 1/(3p²)`.
*Conclusion:* `w ≤ 3p²`.
*Step:* invert the positive inequality `Y ≥ 1/(3p²)`.
*Route:* `show`; quotient and order.

**H13-E07. The fourth power is `p⁸`.** (closes `inverse_fourth_power_of_separation_is_p_eight`)
*Hypotheses:* `p > 0`, `w > 0`, `w ≤ 3p²`.
*Conclusion:* `w⁴ ≤ 81p⁸`.
*Step:* raise both sides of `w ≤ 3p²` to the fourth power; `3⁴ = 81`.
*Route:* `show`; order with exact `81`.

**H13-E08. The speed squared is `p²`.** (closes `speed_squared_is_p_squared`)
*Hypotheses:* `p > 0`, `K > 0`, `w > 0`, `w ≤ 3p²`, `B ≤ 0`, `V₂ = 2B + 2Kw`.
*Conclusion:* `V₂ ≤ 6Kp²`.
*Step:* `V₂ = 2B + 2Kw ≤ 2Kw ≤ 6Kp²`, since `B ≤ 0` and `w ≤ 3p²`.
*Route:* `show`; substitution and order.

**H13-E09. The speed is at most `√(6K) p`.**
*Hypotheses:* `p > 0`, `K > 0`, `V ≥ 0`, `V² = V₂`, `V₂ ≤ 6Kp²`, `S > 0`, `S² = 6K`.
*Conclusion:* `V ≤ S p`.
*Step:* `V² ≤ 6Kp² = S²p² = (Sp)²`, and both `V, Sp ≥ 0`; take positive square roots.
*Route:* `show`; order. `S` is carried as an atom with `S² = 6K`, so no inexact root enters.

**H13-E10. The force is at most `81 F₀ p⁸`.**
*Hypotheses:* `F₀ > 0`, `p > 0`, `f ≥ 0`, `f ≤ F₀w⁴`, `w⁴ ≤ 81p⁸`.
*Conclusion:* `f ≤ 81 F₀ p⁸`.
*Step:* substitute the `w⁴` bound into `f ≤ F₀w⁴`.
*Route:* `show`; substitution and order.

**H13-E11. The product force × speed is `p⁹`.** (closes `force_times_speed_is_p_nine`)
*Hypotheses:* `p,F₀,S > 0`, `f ≥ 0`, `f ≤ F₀w⁴`, `w⁴ ≤ 81p⁸`, `s ≥ 0`, `s ≤ Sp`.
*Conclusion:* `f·s ≤ 81 F₀ S p⁹`.
*Step:* `f·s ≤ (81 F₀ p⁸)(Sp) = 81 F₀ S p⁹`.
*Route:* `show`; multiplication of nonnegative inequalities.

**H13-E12. Dividing by `p²` gives `p⁷`.** (closes `dividing_by_p_squared_gives_p_seven`)
*Hypotheses:* `p > 0`, `ρ > 0`, `c > 0`.
*Conclusion:* `(ρ/p²)(c p⁹) = ρc p⁷`.
*Step:* `p⁹/p² = p⁷`.
*Route:* `show`; quotient identity.

**H13-E13. The `B`-rate is `p⁹`.**
*Hypotheses:* `K > 0`, `γ > 0`, `S > 0`, `F₀ > 0`, `p > 0`, `Vₘ ≥ 0`, `fₘ ≥ 0`,
`|Ḃ| ≤ (K/γ)Vₘfₘ`, `Vₘ ≤ Sp`, `fₘ ≤ 81 F₀ p⁸`.
*Conclusion:* `|Ḃ| ≤ (K/γ) S · 81 F₀ p⁹`.
*Step:* multiply the two bounds and the positive factor `K/γ`; `p·p⁸ = p⁹`.
*Route:* `show`; substitution and order.

**H13-E14. The scaled rate is `p⁷`.**
*Hypotheses:* `ρ > 0`, `γ > 0`, `ν > 0`, `K > 0`, `S > 0`, `F₀ > 0`, `p > 0`,
`|ẋ| ≤ (ρ/p²)|Ḃ|`, `|Ḃ| ≤ (K/γ) S · 81 F₀ p⁹`, `ρK/γ = 1/ν`.
*Conclusion:* `|ẋ| ≤ C p⁷` with `C = (1/ν) S · 81 F₀`.
*Step:* substitute `|Ḃ|` and `ρK/γ = 1/ν`; `p⁹/p² = p⁷` (H13-E12).
*Route:* `show`; substitution.

**H13-E15. One outer window costs `p⁴`.** (closes `one_outer_window_costs_p_four`)
*Hypotheses:* `p > 0`, `c > 0`, `M > 0`, `W ≥ 0`, `Wp³ ≤ M`, `dx ≥ 0`, `dx ≤ c p⁷ W`.
*Conclusion:* `dx ≤ c M p⁴`.
*Step:* `dx ≤ c p⁷ W ≤ c p⁷ (M/p³) = c M p⁴`.
*Route:* `show`; order and quotient.

**H13-E16. One inner revolution costs `p⁷`.** (closes `one_inner_revolution_costs_p_seven`)
*Hypotheses:* `p > 0`, `c > 0`, `W ≥ 0`, `W ≤ 7`, `dx ≥ 0`, `dx ≤ c p⁷ W`.
*Conclusion:* `dx ≤ 7 c p⁷`.
*Step:* `dx ≤ c p⁷ W ≤ 7 c p⁷`.
*Route:* `show`; order.

**H13-E17. A traverse of width `d` needs time `d/(c p⁷)`.** (closes `a_traverse_of_width_d_needs_long_time`)
*Hypotheses:* `p > 0`, `c > 0`, `d > 0`, `T ≥ 0`, `dx ≥ d`, `dx ≤ c p⁷ T`.
*Conclusion:* `c p⁷ T ≥ d`.
*Step:* chain `d ≤ dx ≤ c p⁷ T`.
*Route:* `show`; transitivity.

**H13-E18. The quadrupole potential is `p⁶`.**
*Hypotheses:* `γ > 0`, `ν > 0`, `qbar ≥ 0`, `p > 0`, `w > 0`, `w ≤ 3p²`,
`Ψ ≥ 0`, `Ψ ≤ γν qbar² w³`.
*Conclusion:* `Ψ ≤ 27 γν qbar² p⁶`.
*Step:* `w³ ≤ 27p⁶`; substitute into `Ψ ≤ γν qbar² w³` and multiply by `γν qbar² ≥ 0`.
*Route:* `show`; order with exact `27`.

**H13-E19. The force constant is positive.**
*Hypotheses:* `γ > 0`, `ν > 0`, `C3 > 0`, `qbar ≥ 0`, `F₀ = γν (C3/2) qbar² (4/3)⁴`.
*Conclusion:* `F₀ > 0`.
*Step:* a product of positives is positive; `γν(C3/2) > 0` and `qbar², (4/3)⁴ ≥ 0`.
*Route:* `show`; order. Only the positivity of `F₀` is used; the value of `C3` is dropped (D05).

**H13-E20. The rate constant is positive and `p`-free.**
*Hypotheses:* `ν > 0`, `S > 0`, `F₀ > 0`, `C = (1/ν) S · 81 F₀`.
*Conclusion:* `C > 0`.
*Step:* a product of positives is positive; `C` is written only in terms of the `p`-free
constants `ν, S, F₀`.
*Route:* `show`; order. That `C` does not contain `p` is a definitional reading, not a claim
about a limit; the uniformity selection is dropped (D16).

## 4. Already machine-checked, not open obligations

The child's `.chem.py` already closes H13-E07, H13-E08, H13-E11, H13-E12, H13-E15, H13-E16 and
H13-E17 as the theorems `inverse_fourth_power_of_separation_is_p_eight`,
`speed_squared_is_p_squared`, `force_times_speed_is_p_nine`,
`dividing_by_p_squared_gives_p_seven`, `one_outer_window_costs_p_four`,
`one_inner_revolution_costs_p_seven`, and `a_traverse_of_width_d_needs_long_time`. The remaining
eligible rows (H13-E01 to H13-E06, H13-E09, H13-E10, H13-E13, H13-E14, H13-E18, H13-E19,
H13-E20) are elementary implications of the same kind, not yet written as programs. None is an
open dynamical claim.

## 5. Dropped pieces, with reasons

- **D01. J1, the Jacobi-form equations of motion.** A read join from note 183. The child says no
  program checks it. Ineligible.
- **D02. J2, `|q| ≤ qbar` on the trapped set.** A read join (notes 183, 184 s.1). Ineligible.
- **D03. J3, `h = Y × V`, `H = √K/p + O(1)`, `p²Q = 1 + O(p)`.** A read join; the identification
  of `h` is read from note 183, not rederived. Ineligible.
- **D04. J4, `B < 0` on the trapped set.** A read join from the band definition. Ineligible.
- **D05. J5, the constant `C3` and its Cauchy-estimate proof.** The complex-circle Cauchy
  estimate and the polarization of `D³g` are external analysis; only existence is used and the
  value is not computed. Ineligible; H13-E19 keeps only `F₀ > 0`.
- **D06. Taylor's formula with integral remainder for `∇_Y Ψ`.** The definite integral over
  `t ∈ [0,1]` and its composition are wave-integral composition (and use A06). Ineligible.
- **D07. The lower bound `|Y| ≥ Q/(1+e) ≥ Q/2` with `e < 1`.** Kepler ellipse geometry plus
  `B < 0` (D04); a read join. Ineligible; H13-E06 keeps only the reciprocal conditional.
- **D08. The vector pointwise separation `|Y - t s_i q| ≥ 3|Y|/4` and the `(4/3)⁴` fold.** It is
  a vector-norm triangle-inequality step and folds into the uncomputed `C3` (D05); it is not
  needed once `F₀` is a hypothesis. Ineligible as a new geometry rule.
- **D09. The `B`-rate identity `dB/dt = -(K/γ) V·∇_Y Ψ`.** It differentiates `B = |V|²/2 - K/|Y|`
  along the ODE of J1: vector calculus plus the read join J1. Ineligible; H13-E13 keeps the
  product bound.
- **D10. The bound `2π < 7`.** A numerical bound on a transcendental, not finite rational
  algebra. Ineligible; H13-E16 is stated conditionally on `W ≤ 7`.
- **D11. The window length `M p⁻³` from the outer period.** A dynamical reading of the period.
  Ineligible; H13-E15 is conditional on `Wp³ ≤ M`.
- **D12. Time-reversal symmetry of the rate bound.** A dynamical symmetry argument. Ineligible;
  the scalar rows use absolute values and are sign-symmetric without it.
- **D13. The sharpening from "seven inner time units" to growth like `p⁻⁷`.** Applying
  `C p⁷ T ≥ d` to a real traverse with the open rate bound (D17) is dynamical. Ineligible; only
  the scalar implication H13-E17 is eligible.
- **D14. The comparison with the canonically changed (averaged) coordinates.** The `O(p⁷)`
  change of the scaled outer variables and its bounded oscillation are external analysis.
  Ineligible; H13 covers only the osculating `B(Y,V)`.
- **D15. The DOP853 float run of section 5.** Numerical evidence; a float run is a guess, not a
  proof. Ineligible.
- **D16. The existence of uniform `C`, and the effective threshold in `p`.** Producing a `p`-free
  `C` uniformly along the contradiction sequence and an effective `p₀` is an analytic diagonal
  choice. Ineligible; H13-E20 records only positivity of the product-defined `C`.
- **D17. The all-time dynamical claim `|dx/dt| ≤ C p⁷` for a real orbit, and its use to bound a
  traverse.** This is the open dynamical conclusion; taking it as a hypothesis would assume the
  conclusion. Ineligible. Only the conditional arithmetic chain (H13-E06 to H13-E17) is eligible.
- **D18. Any route through A06, A15, or wave-integral composition.** No eligible row uses a
  definite integral, a symbolic angle, a trigonometric parametrisation, or a phase average. Such
  a route is excluded by the round rule.
- **D19. Cited mathematical sources.** The child uses no outside paper and says nothing rests on
  note 89; the note is marked not read. A paper that was only quoted supports nothing here.
  Ineligible.

## 6. What the eligible rows give, and what they do not

- They give the **arithmetic skeleton** of h13: the mass and coefficient identities (H13-E01 to
  H13-E05); the reciprocal, fourth-power and speed bounds (H13-E06 to H13-E09); the force and
  force-times-speed bounds (H13-E10, H13-E11); the division by `p²` and the constant collection
  (H13-E12 to H13-E14); the two window counts and the traverse-time bound (H13-E15 to H13-E17);
  and the small positivity rows (H13-E18 to H13-E20). Together they turn the conditional bounds
  `w ≤ 3p²`, `f ≤ F₀w⁴`, `s ≤ Sp` into `|dx/dt| ≤ C p⁷` and its two window consequences.
- They do **not** prove h13. The missing inputs are exactly the dropped joins J1 to J5 (D01 to
  D05) and the hand Taylor step (D06), plus the dynamical reading of the rate bound on a real
  orbit (D17). No eligible row establishes that `B`, `x` or `V` actually satisfy their input
  bounds on the trapped set.
- **No strict closure.** `strict_closed` is not asserted. h13 remains conditional on J1 to J5,
  and the eligible rows are only the mechanical part, recorded so a reviewer can see exactly
  what is left.
