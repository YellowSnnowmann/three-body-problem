# m1-extract-h: mechanical micro-ledger for node H under parent M1

**Scope.** Child **H** of [`LEAF_B.md`](../../LEAF_B.md) ("High angular momentum,
unequal pair", under **M1**, "Same inner pair on consecutive trips"), with the
precise statement in [note 184](../notes/184-b-polar-band.md) section 1 and the
torque input in [note 183](../notes/183-b-polar-torque.md). This is a ledger,
not a proof: it writes no chemlean program, edits no existing file, and closes
no node. H stays **OPEN**. Nothing here declares a strict closure.

**Sources, and read status.**

- Read in full: `LEAF_B.md` (the tree lines 27-57; the B and M tables lines
  95-112; the H section lines 128-162) and the two dependency ledgers linked
  directly from H, [`three_bodies/notes/183-b-polar-torque.md`](../notes/183-b-polar-torque.md)
  (238 lines) and [`three_bodies/notes/184-b-polar-band.md`](../notes/184-b-polar-band.md)
  (443 lines).
- Read only to name the existing machine checks and constructs, not as sources
  of proof: `three_bodies/b_polar_shadow.chem.py`, `three_bodies/b_polar_torque.chem.py`,
  `three_bodies/b_shrinking_band.chem.py`.
- Not read, not used: notes 52, 89, 95, 99, 100, 101, 104, 105 (the upstream
  inputs that notes 183 and 184 cite), notes 185, 186, 187 (the separate H6/H7
  extensions), `b_polar_averages.py`, and the paper cited in note 184
  (Lazzarini, Marco and Sauzin). Note 184 says its author read only the
  statement of that theorem; no row below rests on it. Nothing here imports a
  cited result.

**Method.** Each eligible row is one self-contained elementary implication with
exact hypotheses, one exact conclusion, and exactly one proof step. The step is
a finite polynomial identity, an order or quotient comparison, a substitution,
or a finite enumeration. A row names the existing chemlean construct that checks
it (`show`, `change`, `exact`, `given`). No new or lax proof rule is proposed. A
scalar or geometric hypothesis is admitted only as the exact antecedent of the
implication; no desired conclusion is hidden as a hypothesis.

**Legend.** ELIGIBLE = a finite algebra, order, substitution or quotient step
that current chemlean can check and that needs none of the excluded inputs.
DROPPED = the piece requires A06 (FTC2), A15 (symbolic trigonometry),
wave-integral composition, a cited source, an unproved read-only join, external
analysis, or numerical evidence, or it is the open dynamical conclusion itself.
A06 and A15 are the named missing certificates of the H5 mechanical rounds.

## 0. The exact remaining claim

Setting, from notes 183 and 184. Units: distance floor one, inner gravitational
parameter one, `G = 1`. Inner masses `m_1, m_2 > 0`, third mass `m_3 > 0`;
`α = m_1/(m_1+m_2)`, `β = m_2/(m_1+m_2)` so `α+β = 1`; `δ = α−β`; `ν = αβ`;
`γ = m_3/(m_1+m_2)`; `K = 1+γ`; `ρ = γ/(Kν)`; `w = 5δ/4`. The total spin vector
is `L`, the inner spin `s`, the conserved spin `h` with `L = s + ρh`; `H = |h|`;
`Q = H²/K`; `p = ρ√K/|L|`; the inner action `I = √a` with `a` the inner
semimajor axis; `t = (I−1)/p²`. The total energy is `E = −1/(2I²) + ρB − Ψ`,
with `B` the outer binding and `Ψ` the tide term, and `e = −E > 0`. The outer
semimajor axis is `a_out`, so `B = −K/(2a_out)`. Write `D` for the diameter
(largest pairwise distance), `M = m_1+m_2+m_3`, `P = m_1m_2+m_1m_3+m_2m_3`,
`V` for a speed bound, and `Λ = (15−35ν+w²)/32`.

H's exact claim (note 184, section 1):

> Fix unequal inner masses (`δ ≠ 0`) and `b₀ > 0`. There exist `η > 0`,
> `p₀ > 0` and `C₀` such that if initially the pair 12 is closest, all gaps are
> `≥ 1`, `0 < p < p₀`, `|E+1/2| ≤ η p²`, and `−ρB ≥ b₀ p²`, then `D ≤ C₀/p²`
> throughout every safe prefix. In particular, under NOHIT in this range,
> neither an escape nor unbounded returns are possible.

It does not establish NOHIT, and it gives no effective `p₀`. Parent M1's use is
that this supplies the diameter bound (and hence both R and M conditional on S,
per the B preamble) for the high-angular-momentum, unequal-pair case only. H does
not supply S, T2 or T3. Outside the band, and for equal inner masses, the
general M1 problem stays open.

## 1. Case coverage of H's claim

Every case below is assigned eligible rows or entered in section 3. No case is
omitted.

| case | exact case | disposition |
| --- | --- | --- |
| C01 | Initial data satisfies all five hypotheses of the claim | parameter rows H-E01 to H-E11; band-entry rows H-E19, H-E20 |
| C02 | Far body `k` in `{1,2,3}` (all nearest-pair choices) | H-E28 finite min/max; `B_k` algebra in H-E09, H-E10 |
| C03 | Unequal inner masses (`δ ≠ 0`) | rows H-E01 to H-E05 are mass algebra; equal case dropped (D16) |
| C04 | A finite safe prefix | pointwise rows; uniformity over `t` dropped (D15) |
| C05 | An infinite safe prefix | dropped (D15): supremum over all times |
| C06 | The diameter already obeys the bound, or the orbit never enters the band | H-E27 assembly; the no-entry alternative dropped (D17) |
| C07 | Binding above the band (small outer radius) | outside band; dropped (D17) |
| C08 | Binding below the band (large outer radius) | H-E09, H-E10 turn large `R` into small `−ρB/p²`; the traversal existence dropped (D15) |
| C09 | Band interior `d ≤ −ρB/p² ≤ 6d` | H-E19, H-E20 |
| C10 | Central portion `2d ≤ t ≤ 5d` | H-E20, H-E21 |
| C11 | Alignment `φ = 0` | multiplier algebra H-E22; alignment limit dropped (D08) |
| C12 | Alignment `φ = π` | same as C11 |
| C13 | A fast direction (expanding or contracting) | H-E23, H-E25, H-E26 |
| C14 | A slow direction | H-E24 |
| C15 | Traverse of fixed or arbitrary length | scalar rows only; envelopes and series dropped (D11) |
| C16 | The chosen traverse endpoints (first lower, last upper) | order rows H-E11, H-E20; existence/continuity dropped (D15) |
| C17 | Conclusion: outer radius bound and inner shell bound give the diameter | H-E27 |
| C18 | "In particular no escape, no unbounded returns" | definitional corollary; dropped (D22) |
| C19 | Positive-speed or fast escape at the launch | out of H's case set; belongs to F2 (D18) |
| C20 | A hit | excluded by NOHIT; belongs to F2 (D18) |
| C21 | Zero total energy | excluded under Q; belongs to F3 (D18) |
| C22 | The limits `p → 0` and the diagonal choice of `d`, `p`, order | dropped (D14) |
| C23 | Effective constants `η`, `p₀`, `C₀` | dropped (D14) |
| C24 | Equal inner masses, and the region outside the band | open under M1; dropped (D16, D17) |

## 2. Eligible obligations

**H-E01. The mass fractions lie in the open unit interval.**
*Hypotheses:* `α > 0`, `β > 0`, `α+β = 1`, `ν = αβ`.
*Conclusion:* `0 < α < 1`, `0 < β < 1`, and `ν > 0`.
*Step:* `β = 1−α > 0` gives `α < 1`; symmetrically `β < 1`; a product of two
positives is positive.
*Route:* `show` with `given(alpha+beta == 1)`; order.

**H-E02. Discriminant identity and the mass-fraction bound.**
*Hypotheses:* `α > 0`, `β > 0`, `α+β = 1`, `δ = α−β`, `ν = αβ`.
*Conclusion:* `ν ≤ 1/4` and `δ² = 1−4ν`.
*Step:* `(α−β)² ≥ 0` and `(α−β)² = (α+β)² − 4αβ = 1−4αβ`, so `1−4ν ≥ 0`;
the same expansion gives `δ² = 1−4ν`.
*Route:* `show(nu <= 1/4)` and `show(delta**2 == 1-4*nu)`; polynomial identity
plus order.

**H-E03. The twist coefficient and the instability rate in terms of ν.**
*Hypotheses:* `δ² = 1−4ν`, `w = 5δ/4`, `Λ = (15−35ν+w²)/32`.
*Conclusion:* `w² = 25(1−4ν)/16` and `Λ = (265−660ν)/512`.
*Step:* substitute `δ²` into `w² = 25δ²/16`; then `15 + 25/16 = 265/16` and
`−35ν − 100ν/16 = −660ν/16`; divide the sum by `32`.
*Route:* `change` to substitute `delta**2`, then `show`; finite rational algebra.

**H-E04. The slow rate is strictly positive.**
*Hypotheses:* `0 < ν ≤ 1/4`, `Λ = (265−660ν)/512`.
*Conclusion:* `Λ ≥ 25/128 > 0`.
*Step:* `660ν ≤ 165`, so `265−660ν ≥ 100`, so `Λ ≥ 100/512 = 25/128 > 0`.
*Route:* `show`; order with exact fractions.

**H-E05. Positivity of the mass constants.**
*Hypotheses:* `γ > 0`, `ν > 0`, `K = 1+γ`, `ρ = γ/(Kν)`, `σ = ν√K/(2γ)`,
`a₀ = 3γ/(4√K)`, `(√K)² = K`, `√K > 0`.
*Conclusion:* `K > 1 > 0`, `ρ > 0`, `σ > 0`, `a₀ > 0`.
*Step:* `K = 1+γ > 1`; products and quotients of positive quantities are
positive.
*Route:* `show`; order. `√K` is carried as an atom with `k > 0`, `k² = K`, so
no inexact root enters.

**H-E06. The small parameter and the conserved spin.**
*Hypotheses:* `ρ > 0`, `K > 0`, `|L| > 0`, `p = ρ√K/|L|`.
*Conclusion:* `p > 0` and `|L| = ρ√K/p`.
*Step:* a quotient of positives is positive; multiply the definition of `p` by
`|L|/p`.
*Route:* `show`; quotient algebra.

**H-E07. The spin sandwich for H.**
*Hypotheses:* `L = s+ρh`, `H = |h|`, `|s| ≤ S_s`, `|L| = ρ√K/p`, `ρ > 0`,
`p > 0`, `√K > 0`.
*Conclusion:* `√K/p − S_s/ρ ≤ H ≤ √K/p + S_s/ρ`.
*Step:* `h = (L−s)/ρ`; the triangle inequality gives `|L|−|s| ≤ ρH ≤ |L|+|s|`;
divide by `ρ > 0`.
*Route:* `show`; triangle inequality and order. `S_s` is a fixed bound (`1` in
note 183's range).

**H-E08. The reduced spin identity and its bound.**
*Hypotheses:* `C = (|L|²−1−ρ²H²)/(2ρH)`, `|L|² = ρ²K/p²`, `Q = H²/K`,
`ρ,K,p,H > 0`, `pH ≤ B₁`, `|C| ≤ C₁`, `B₁,C₁ > 0`.
*Conclusion:* `p²Q = 1 − p²/(ρ²K) − 2p²HC/(ρK)`, and
`|p²Q − 1| ≤ (1/(ρ²K) + 2B₁C₁/(ρK)) p²`.
*Step:* the definition of `C` gives `2ρHC = |L|²−1−ρ²H²`; substitute
`|L|² = ρ²K/p²` and `H² = KQ`; rearrange to `p²Q = 1 − p²/(ρ²K) − 2p²HC/(ρK)`;
then bound `|2p²HC/(ρK)| ≤ 2p²B₁C₁/(ρK)`.
*Route:* `show` the identity (exact rational algebra); `show` the bound by order.

**H-E09. Binding versus radius for a bound outer orbit.**
*Hypotheses:* `B = −K/(2a_out)`, `K > 0`, `a_out > 0`, `R > 0`, `R ≤ 2a_out`.
*Conclusion:* `−B ≤ K/R`.
*Step:* `R ≤ 2a_out` gives `1/(2a_out) ≤ 1/R`; multiply by `K > 0`.
*Route:* `show`; quotient and order.

**H-E10. The scaled binding is bounded by the scaled inverse radius.**
*Hypotheses:* `−B ≤ K/R`, `ρ > 0`, `p > 0`, `R > 0`, `K > 0`.
*Conclusion:* `−ρB/p² ≤ ρK/(Rp²)`.
*Step:* multiply `−B ≤ K/R` by `ρ/p² > 0`.
*Route:* `show`; order.

**H-E11. The band-width bookkeeping.**
*Hypotheses:* `b₀ > 0`, `ρ > 0`, `K > 0`, `d > 0`, `6d < b₀`, `12d < ρK`.
*Conclusion:* `d < b₀/6` and `6d < ρK/2`.
*Step:* divide the two strict inequalities by the positive numbers `6` and `2`.
*Route:* `show`; order.

**H-E12. The potential sum is bounded by the floor.**
*Hypotheses:* `G = 1`, `m_i > 0`, all pair distances `r_ij ≥ 1`,
`U = Σ_{i<j} m_i m_j / r_ij`, `P = m_1m_2+m_1m_3+m_2m_3`.
*Conclusion:* `U ≤ P`.
*Step:* `1/r_ij ≤ 1`; multiply by `m_i m_j > 0` and add the three terms.
*Route:* `show`; order and finite sum.

**H-E13. The potential dominates its inner term.**
*Hypotheses:* `m_1,m_2 > 0`, `r_12 > 0`, `U = Σ_{i<j} m_i m_j / r_ij`.
*Conclusion:* `U ≥ m_1m_2/r_12`.
*Step:* the other two terms are positive.
*Route:* `show`; order.

**H-E14. The nearest gap has a positive lower bound.**
*Hypotheses:* `U ≤ P`, `U ≥ m_1m_2/r_12`, `r_12 > 0`, `m_1,m_2 > 0`, `P > 0`.
*Conclusion:* `r_12 ≥ m_1m_2/P`.
*Step:* `m_1m_2/r_12 ≤ U ≤ P`; multiply by `r_12/P > 0`.
*Route:* `show`; transitivity and quotient.

**H-E15. Kinetic energy and speed bound.**
*Hypotheses:* `E = −e`, `e > 0`, `T = E+U`, `U ≤ P`, `P > e`,
`T = Σ_i ½ m_i |v_i|²`, `m_i > 0`, `m_min = min_i m_i`.
*Conclusion:* `T ≤ P−e`, and for every `i`, `|v_i| ≤ V` where
`V² = 2(P−e)/m_min`.
*Step:* `T = −e+U ≤ P−e`; each `½ m_i|v_i|² ≤ T`; solve for `|v_i|`; use
`m_i ≥ m_min`.
*Route:* `show`; order.

**H-E16. In the centre-of-mass frame every body is within the diameter.**
*Hypotheses:* `Σ_i m_i x_i = 0`, `M = Σ_i m_i > 0`, `m_i > 0`,
`D = max_{p,q} |x_p−x_q|`.
*Conclusion:* `|x_i| ≤ D` for each `i`.
*Step:* `x_i = Σ_j (m_j/M)(x_i−x_j)` is a convex combination; each
`|x_i−x_j| ≤ D`; the triangle inequality and `Σ_j m_j/M = 1` give `|x_i| ≤ D`.
*Route:* `show`; finite sum and convexity.

**H-E17. The angular momentum is bounded by `M D V`.**
*Hypotheses:* `L = Σ_i m_i x_i × v_i`, `|x_i| ≤ D`, `|v_i| ≤ V`, `m_i > 0`,
`M = Σ_i m_i`.
*Conclusion:* `|L| ≤ M D V`.
*Step:* `|x_i × v_i| ≤ |x_i| |v_i| ≤ DV`; sum with the positive weights `m_i`.
*Route:* `show`; triangle inequality and finite sum.

**H-E18. The spin forces a large diameter.**
*Hypotheses:* `|L| = ρ√K/p`, `|L| ≤ M D V`, `M > 0`, `V > 0`, `p > 0`,
`ρ,K > 0`.
*Conclusion:* `D ≥ ρ√K/(p M V)`.
*Step:* `ρ√K/p ≤ M D V`; multiply by `1/(MV) > 0` and by `p > 0`.
*Route:* `show`; quotient and order.

**H-E19. The action–energy identity with an explicit error.**
*Hypotheses:* `E = −1/(2I²) + ρB − Ψ`, `I = 1+p²t`, `u = p²t`, `0 ≤ u ≤ 1`,
`p > 0`.
*Conclusion:* `−ρB/p² = t − (E+1/2)/p² + ε₁ − Ψ/p²` with
`ε₁ = −t u(3+2u)/(2(1+u)²)`, and `|ε₁| ≤ 2 p² t²`.
*Step:* `1/2 − 1/(2I²) = (2u+u²)/(2(1+u)²)`; divide by `p² = u/t` to get
`t(2+u)/(2(1+u)²)`; subtract `t` and factor:
`t(2+u)/(2(1+u)²) − t = −t u(3+2u)/(2(1+u)²)`; for `0 ≤ u ≤ 1` the factor
`u(3+2u)/(2(1+u)²) ≤ 2u`.
*Route:* `show` the exact identity by `change`/fraction algebra; `show` the
bound by order.

**H-E20. The binding range puts the action in a fixed interval.**
*Hypotheses:* `−ρB/p² ∈ [d,6d]`, `|(E+1/2)/p²| ≤ η`, `|ε₁−Ψ/p²| ≤ ρ₁`,
`0 < d`, `η > 0`, `ρ₁ > 0`.
*Conclusion:* `t ∈ [d−η−ρ₁, 6d+η+ρ₁]`.
*Step:* H-E19 gives `t = (−ρB/p²) + (E+1/2)/p² − (ε₁−Ψ/p²)`; bound each of the
three terms from above and below.
*Route:* `show`; order and substitution. The existence of the uniform `ρ₁` is
the diagonal choice, dropped (D14).

**H-E21. The eccentricity range on the band.**
*Hypotheses:* `e² = 1−2t/(ρK)`, `ρ > 0`, `K > 0`, `t > 0`, `10d < ρK`,
`t ≤ 5d`.
*Conclusion:* `0 < e² < 1` and `0 < e ≤ 1`.
*Step:* `0 < 2t/(ρK) ≤ 10d/(ρK) < 1`; hence `0 < 1−2t/(ρK) < 1`; take the
positive square root.
*Route:* `show`; order.

**H-E22. The two in-plane multipliers cannot both vanish.**
*Hypotheses:* `c` real.
*Conclusion:* not both `1−5c² = 0` and `11−15c² = 0`; and if `c² = 1` then
`1−5c² = −4 ≠ 0`.
*Step:* `(11−15c²) − 3(1−5c²) = 8`, so the first zero forces the second to be
`8`; at `c² = 1` the first is `−4`.
*Route:* `show`; polynomial identity and finite case check.

**H-E23. The fast pair of eigenvalues.**
*Hypotheses:* `a > 0`, `a < 1`.
*Conclusion:* `(1−a)(1+a) = 1−a² < 1`, `0 < 1−a < 1 < 1+a`.
*Step:* difference of squares; subtract and add inequalities.
*Route:* `show`; polynomial identity and order.

**H-E24. The slow pair of eigenvalues.**
*Hypotheses:* `0 < b < 1`.
*Conclusion:* `(1−b)(1+b) = 1−b² < 1`, `0 < 1−b < 1 < 1+b`.
*Step:* difference of squares; order.
*Route:* `show`; polynomial identity and order.

**H-E25. The reciprocal of an expanding factor contracts.**
*Hypotheses:* `κ > 0`, `p > 0`, `0 < κp⁵ ≤ 1`, `a ≥ κp⁵`.
*Conclusion:* `1/(1+a) ≤ 1 − κp⁵/2`.
*Step:* `1/(1+a) ≤ 1/(1+κp⁵) = 1 − κp⁵/(1+κp⁵)`, and `1+κp⁵ ≤ 2` gives
`κp⁵/(1+κp⁵) ≥ κp⁵/2`.
*Route:* `show`; order.

**H-E26. The graph norm does not grow in one step.**
*Hypotheses:* `p > 0`, `κ > 0`, `M > 0`, `N > M+5`, `C_a,C_b ≥ 0`,
`C_a p⁹ + C_b p^(N−M) ≤ κ p⁵`.
*Conclusion:* `(1−κp⁵+C_a p⁹) p^M + C_b p^N ≤ p^M`.
*Step:* divide by `p^M > 0`; the left over `p^M` is
`1 − κp⁵ + C_a p⁹ + C_b p^(N−M) ≤ 1` by the smallness hypothesis; multiply back.
*Route:* `show`; substitution and order.

**H-E27. An outer bound and an inner shell bound give the diameter.**
*Hypotheses:* `d_12 = r ≤ Q`, `d_13 ≤ R+r`, `d_23 ≤ R+r`, `R ≤ C/p²`,
`Q ≤ C′/p²`, `p > 0`, `C,C′ ≥ 0`.
*Conclusion:* `max(d_12,d_13,d_23) ≤ (C+C′)/p²`.
*Step:* `d_12 ≤ Q ≤ C′/p² ≤ (C+C′)/p²`; `d_13,d_23 ≤ R+r ≤ (C+C′)/p²`.
*Route:* `show`; addition and order. This is the arithmetic core of H5's
"convert binding to a radius bound".

**H-E28. The finite far-body bookkeeping.**
*Hypotheses:* `m_1,m_2,m_3 > 0`; `B_k = m_k(m_i+m_j)` for `{i,j,k} = {1,2,3}`;
`B_min = min_k B_k`, `B_max = max_k B_k`.
*Conclusion:* `B_min ≤ B_k ≤ B_max` for each `k`.
*Step:* evaluate the three rationals; compare them pairwise; read the definition
of a three-element minimum and maximum.
*Route:* `exact` rational comparisons and finite enumeration.

## 3. Already machine-checked, not open obligations

These are the existing checks the notes link. They are not re-listed as
obligations.

- `b_polar_shadow.chem.py`: `diagonal_rate_gap_gives_strict_contraction_factor`,
  `one_row_dominates_under_componentwise_coupling`,
  `geometric_shadow_injection_is_bounded`,
  `row_error_after_normalization_has_the_shadow_factor`, and
  `every_length_of_the_normalized_comparison_has_the_same_bound`. They cover the
  scalar shadow recurrence and the row domination used in H44/H5. H-E25 and
  H-E26 are the two further scalar pieces not in that file.
- `b_polar_torque.chem.py`: the three exact circle-mean identities of note 183
  (the zero mean, the `w²xy/32` mean, and the two cubic derivative values). They
  are finite polynomial averages and are closed. The *derivation* that these
  means are the torque is a hand join, dropped (D06).
- `b_shrinking_band.chem.py`: the exact fraction identities for the centred
  action, the strict twist sign, and the launch projection. They are closed;
  their physical reading is dropped (D13).

## 4. Dropped pieces, with reasons

- **D01. The all-time diameter bound itself, and the traverse-exclusion
  contradiction.** "There exist `η,p₀,C₀` with `D ≤ C₀/p²`" and "a finite
  traverse cannot pass" are the open dynamical conclusions. No finite algebra
  establishes them; taking either as a hypothesis would assume the conclusion.
  Ineligible.
- **D02. H1's nearest-pair trap.** "Two closest pairs cannot tie for small `p`"
  and "pair 12 remains closest" are dynamical read joins. Ineligible as facts;
  only the mass bookkeeping H-E28 is eligible.
- **D03. H2 averaging and normal form to arbitrary fixed order (note 183 §1).**
  The equivariant canonical changes, the periodic primitive of note 52, the
  differentiated remainder `O(p^N)`, and smooth dependence over a revolution are
  wave-integral composition and external analysis (and use A06). Ineligible.
- **D04. H21's removal of the inner phase and the Kepler circle action.** It
  rests on note 52 and on an averaging (wave-integral) construction. Ineligible:
  cited internal source plus wave-integral composition.
- **D05. H22's orientation and spin rates (note 183 §2).** The equations
  `D₀u₁ = 2u₂+wY₁/4+O(p)`, `D₀u₂ = 3u₁+O(p)`, `D₀φ = p²v+O(p³)`, the frame
  rotation, and `c = σp+p²v+O(p³)` come from notes 95, 100 and 101 by hand
  differentiation. External analysis and read joins. Ineligible.
- **D06. H23 and H24's averaged torque and slower instability (note 183 §3-4).**
  The circle means are machine-checked (section 3), but the identification of
  the means with the torque, the drift `D₀C`, and the restricted field
  `φ′=v, v′=ΛXY₁` are hand joins with differentiated estimates. Ineligible as
  dynamical steps; the algebraic consequence `Λ > 0` is H-E04, and the
  multiplier nonvanishing is H-E22.
- **D07. H3/H31's "seven inner time units" and `|b| ≤ C d p²` (note 184 §1).**
  They cite note 89 equation (3) and a closest-approach test. Cited source and
  read join. Ineligible.
- **D08. H32/H33's alignment limits (note 184 §2).** `b/p² → 0`, `|A| → 1`,
  `c → 0` with `k` approaching the line of `A`, and the uniform-convergence
  argument on finite windows, are dynamical and external. Ineligible; only the
  finite multiplier algebra H-E22 is eligible.
- **D09. H41's invariant surface (note 184 §3).** The implicit-function zero
  `z_*(t)`, the exact eigenbasis, the `C⁷` remainder estimates, the graph
  iteration and its `C⁵` compactness limit, and the extension off the band are
  external analysis. Ineligible; only the scalar rows H-E23 to H-E26 are
  eligible.
- **D10. H42/H43's invariant circle (note 184 §4).** The symplectic restriction,
  the Stokes/area argument, the Jordan-curve separation, the existence of a
  separating invariant circle, and the application of the cited invariant-curve
  theorem are cited sources and external analysis. Ineligible.
- **D11. H44/H5's envelopes and series (note 184 §5).** The exponential envelope
  `|w_j| ≤ C exp(−κ₂p⁵ min(j,n−j))`, the infinite geometric series for the
  accumulated base error, and the compactness step are A06-external analysis
  (`exp` is an inexact wave in chemlean). Ineligible; only the algebraic
  recurrence rows (section 3) and H-E25/H-E26 are eligible.
- **D12. The physical identifications behind H-E09.** `B = −K/(2a_out)` and
  `R ≤ 2a_out` for a bound Kepler ellipse are a physics read join and an
  ellipse-geometry fact. Ineligible as facts; the order step from them (H-E09)
  is eligible only as a conditional implication.
- **D13. The tide size `|Ψ| ≤ ψ p⁶` and the reading of the action.** `I = 1+p²t`
  is exact by the definition of `t`; the physical bound on `Ψ` and the
  identification of `t` with an action are read joins. Ineligible as facts; the
  exact identity and its error bound (H-E19) are eligible.
- **D14. The diagonal choice of `d`, `p` and averaging order (note 184 §2), and
  the ineffective thresholds.** Producing a uniform `ρ₁` in H-E20, choosing
  `p` after `d`, and the numbers `η, p₀, C₀` are ineffective analytic
  constants. Instantiating them would need numerical evidence. Ineligible.
- **D15. Uniformity over all safe prefixes, and the traversal's existence.**
  The supremum over `t`, continuity and the intermediate-value selection of the
  first lower and last upper endpoint are external real analysis. Ineligible.
- **D16. Equal inner masses (`δ = 0`).** H is stated for unequal inner masses;
  LEAF_B line 161-162 records the equal case as open under M1. Out of H's case
  set. Ineligible.
- **D17. The region outside the band and the general M1 problem.** LEAF_B says
  these are open; H addresses only one crossing of the fixed interval.
  Ineligible.
- **D18. Hit, positive-speed escape, and the zero-energy branch.** H is under
  NOHIT and `E = −e < 0`; these belong to F2 and F3. Out of H's case set.
  Ineligible.
- **D19. Safety `S`, `T2` and `T3`.** H does not supply them (LEAF_B line
  160-161). Ineligible.
- **D20. H6 and H7 (notes 185 to 187).** Separate hand-proposal nodes, not
  children of H and not part of H's claim. Ineligible here.
- **D21. Numerical order tests and float runs.** Note 183 says the numerical
  order tests and the hand proofs are distinct; a float run is a guess, not a
  proof. Ineligible as numerical evidence.
- **D22. The definitional corollary and the trip vocabulary.** "A diameter
  bound rules out escape and unbounded returns", and the definitions of a safe
  prefix, a trip and a turn, are structural or logical, not mathematical
  obligations. Ineligible (no row needed).
- **D23. Any route through A06, A15, or wave-integral composition.** No
  eligible row uses a definite integral, a symbolic angle, a trigonometric
  parametrisation, or a phase average. Such a route is excluded by the round
  rule.
- **D24. Cited mathematical sources.** The invariant-curve theorem of
  Lazzarini–Marco–Sauzin (note 184 read only its statement) and the
  badly-approximable lower bound for the golden ratio from its quadratic minimum
  polynomial are cited results. A paper that was only quoted supports nothing
  here. Ineligible.

## 5. What the eligible rows give, and what they do not

- They give the **arithmetic skeleton** of H: the mass-parameter chain and the
  positivity of the slow rate (H-E01 to H-E05); the spin sandwich and the
  reduced spin identity (H-E06 to H-E08); the binding-to-radius comparison
  (H-E09, H-E10) and the band bookkeeping (H-E11); the floor consequences
  `U ≤ P`, `r_12 ≥ m_1m_2/P` (H-E12 to H-E14); the speed, centre-of-mass and
  angular-momentum bounds that force `D ≥ c/p` (H-E15 to H-E18); the exact
  action–energy identity and the action and eccentricity ranges in the band
  (H-E19 to H-E21); the multiplier algebra at alignment (H-E22); the scalar
  eigenvalue, contraction and one-step norm bounds (H-E23 to H-E26); and the
  final diameter assembly and finite far-body bookkeeping (H-E27, H-E28).
- They do **not** prove H. The missing inputs are exactly the dropped ones: the
  averaging and normal form (D03 to D06), the closest-approach and alignment
  dynamics (D07, D08), the invariant surface and circle (D09, D10), the finite
  traverse comparison (D11), the ineffective diagonal choice (D14), and the
  external analysis of uniformity and traversal existence (D15). No eligible
  row establishes that a traverse exists, that an invariant circle exists, or
  that any orbit stays in a tube.
- The scalar files already closed (section 3) do not change this: they check
  consequences of hand-supplied row inequalities, not the inequalities
  themselves.
- **No strict closure.** `strict_closed` is not asserted. H remains OPEN, and
  the eligible rows are only the mechanical part, recorded so a reviewer can see
  exactly what is left.
