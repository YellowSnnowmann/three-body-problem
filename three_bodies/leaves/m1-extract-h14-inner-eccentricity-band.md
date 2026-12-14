# m1-extract-h14-inner-eccentricity-band: mechanical micro-ledger for child h14 under parent H1

**Scope.** Child **h14-inner-eccentricity-band** of the [proof tree](../../LEAF_B.md)
(node H1 under H, "Trap the identity of the nearest pair and find a compact
band"), with its statement in [h14](h14-inner-eccentricity-band.md) section 2 and
its reading-joins J1, J2, J4. This is a ledger, not a proof: it writes no
chemlean program, edits no existing file, and closes no node. h14 stays
**conditional** on J1, J2, J4. Nothing here declares a strict closure.

**Sources, and read status.**

- Read in full: `three_bodies/leaves/h14-inner-eccentricity-band.md` (278 lines)
  and `three_bodies/leaves/h14-inner-eccentricity-band.chem.py` (146 lines).
- Read as the directly linked dependency for the claim's parent context:
  `three_bodies/notes/184-b-polar-band.md` section 1 (lines 37 to 81), and
  `LEAF_B.md` the H tree and the H1 line.
- Read for standing only, not as a source of proof: `H-README.md` lines 87 and
  193 to 210, `H-ROUND2.md` lines 300 to 330, `H-ROUND3.md` lines 320 to 350.
- Not opened here: notes 89, 95, 183, 185 (quoted through h14's own text). Note
  89 (3) is the one cited mathematical source; it is dropped as a fact (D01) and
  only its contrapositive algebra is a row (E20). Note 184 line 57 to 59 quotes
  `|b| <= C d p^2`; h14 corrects that. Nothing here rests on a paper.

**Method.** Each eligible row is one self-contained elementary implication with
exact hypotheses, one exact conclusion, and exactly one proof step. The step is
a finite polynomial identity, an order or quotient comparison, a substitution,
or a finite enumeration. A conditional implication whose antecedent is a scalar
or geometric fact is admitted only as the exact antecedent of the implication,
never as a desired conclusion. No new or lax proof rule is proposed.

**Legend.** ELIGIBLE = a finite algebra, order, substitution or quotient step
that current chemlean can check and that needs none of the excluded inputs.
DROPPED = the piece needs A06 (FTC2), A15 (symbolic trigonometry), wave-integral
composition, a cited source, an unproved read-only join, external analysis, or
numerical evidence, or it is the open conclusion itself.

## 0. The exact remaining claim

Notation is h14's, from notes 95 and 184. Masses give `alpha, beta, gamma, nu,
K, Lambda = gamma/nu, rho = Lambda/K`, with `alpha+beta = 1`, `nu = alpha beta`,
`gamma = Lambda nu`. Let `S_0 = 3(1+Lambda)`, `S = S_0 sqrt(2(1+Lambda))`,
`kappa1 = gamma (1024 S_0^2 + 1286144)`, `d1 = 1/60`, and
`P = p^2`. The scaled variables are `x = -rho B/p^2`, `Delta = (E+1/2)/p^2`,
`sigma = eps + 1/2`, related exactly by `sigma = (x+Delta) p^2 + Psi`.

h14's exact claim (h14 section 2):

> There is `p1 > 0` depending only on the masses such that, for `0 < d <= 1/60`,
> `0 < p <= p1`, `kappa1 p^4 <= d`, at a point of a safe prefix (pair 12
> closest, all gaps `>= 1`) with `d <= x <= 6d`, `|Delta| <= d`, and a safe
> window of 20 physical time units on one side (J4):
> (a) `|sigma| <= 8 d p^2`;  (b) `|Psi| <= (kappa1/2) p^6 <= d p^2 / 2`;
> (c) `|b| <= 15 d p^2`.

The constant 15 depends on nothing. The only place `d` meets `p` is
`kappa1 p^4 <= d`. The conditions `6d < b0` and `12d < rho K` are not used.

## 1. Case coverage of h14's claim

Every case is assigned eligible rows or entered in section 3. No case is omitted.

| case | exact case | disposition |
| --- | --- | --- |
| C01 | `0 < d <= 1/60` | E08, E18; domain of E08/E15/E23 |
| C02 | `0 < p <= p1` | `p > 0` used in E11/E17; the existence of `p1` dropped (D08) |
| C03 | `kappa1 p^4 <= d` | E17, E19 |
| C04 | mass constants `alpha,beta,gamma,nu,K,Lambda,rho` | E01, E02, E05, E09, E25 |
| C05 | `d <= x <= 6d` | E14, E15, E23 |
| C06 | `|Delta| <= d` | E08, E14 |
| C07 | safe prefix: pair 12 closest, gaps `>= 1` | dropped as a fact (D17); scalar uses E09, E24 |
| C08 | safe window of 20 physical units (J4) | dropped (D03); only arithmetic E27 |
| C09 | part (a) `|sigma| <= 8 d p^2` | E15, E16 |
| C10 | `sigma <= 1/4`, `a <= 2` | E18, E19 |
| C11 | part (b) `|Psi| <= (kappa1/2)p^6 <= d p^2/2` | E03, E04, E05, E17; Taylor step dropped (D06) |
| C12 | part (c) `|b| <= 15 d p^2` | E20, E21, E22, E23; `b = e` dropped (D05); note 89 (3) dropped (D01) |
| C13 | either sign of `sigma`; velocities reversed | dropped (D11) |
| C14 | fixed `eta` variant (h14 section 6) | arithmetic E25; the conclusion dropped (D10) |
| C15 | `t` traverses `[2d,5d]` (h14 section 5) | scalar E26; the rest dropped (D09) |
| C16 | existence and effectivity of `p1` | dropped (D08) |
| C17 | axis rescaling; floor `1/a` | E24 |
| C18 | note 89 (3) as the source of the hit condition (J1) | dropped (D01) |
| C19 | the note 95 definitions (J2) | dropped (D02) |
| C20 | `|b|` equals the eccentricity | dropped (D05) |
| C21 | numerical constants `2512`, `1024`, `1286144` | E06, E07 |
| C22 | float or order tests | dropped (D12) |

## 2. Eligible obligations

**H14-E01. The tide's first-order terms cancel.**
*Hypotheses:* `alpha, beta` real.
*Conclusion:* `alpha*beta - beta*alpha = 0`.
*Step:* multiplication commutes, so the two linear coefficients are equal.
*Route:* `show`; ring identity. Feeds E02.

**H14-E02. The Taylor weights reduce to `alpha beta`.**
*Hypotheses:* `alpha > 0`, `beta > 0`, `alpha+beta = 1`.
*Conclusion:* `(alpha*beta^2 + beta*alpha^2)/2 * 2 = alpha*beta` and
`alpha*beta <= 1/4`.
*Step:* factor `alpha*beta*(alpha+beta) = alpha*beta` using E01 and
`alpha+beta = 1`; `(alpha-beta)^2 >= 0` gives
`alpha*beta <= ((alpha+beta)/2)^2 = 1/4`.
*Route:* `show`; polynomial identity and order
(`taylor_weights_give_the_tide_constant`).

**H14-E03. The denominator floor cubes.**
*Hypotheses:* `R > 0`, `r > 0`, `2r <= R`.
*Conclusion:* `R - r >= R/2` and `8 (R-r)^3 >= R^3`.
*Step:* `2r <= R` gives `r <= R/2`, so `R-r >= R/2`; cube the positive sides and
multiply by `8`.
*Route:* `show`; order (`tide_constant_after_halving_the_distance`).

**H14-E04. The tide constant in scaled units.**
*Hypotheses:* `|Psi| <= 8 gamma r^2/R^3`, `0 < r <= S_0`, `R > 0`,
`R^-3 <= 64 p^6`, `gamma > 0`.
*Conclusion:* `|Psi| <= 512 gamma S_0^2 p^6`.
*Step:* `r^2 <= S_0^2` and `R^-3 <= 64 p^6`; multiply the bounds into
`8 * 64 = 512`.
*Route:* `show`; order and substitution.

**H14-E05. `kappa1` dominates the tide term.**
*Hypotheses:* `kappa1 = gamma (1024 S_0^2 + 1286144)`, `gamma > 0`, `S_0 > 0`.
*Conclusion:* `512 gamma S_0^2 <= kappa1/2`, hence
`|Psi| <= (kappa1/2) p^6` from E04.
*Step:* `kappa1 >= 1024 gamma S_0^2` since the added term is positive; halve.
*Route:* `show`; order.

**H14-E06. The `157 * 16` constant.**
*Hypotheses:* none.
*Conclusion:* `157 * 16 = 2512`.
*Step:* exact integer product.
*Route:* `exact` (`the_constant_of_note_89_section_5`).

**H14-E07. The tail arithmetic.**
*Hypotheses:* none.
*Conclusion:* `2 * 8 * 64 = 1024` and `2512 * 8 * 64 = 1286144`.
*Step:* exact integer products.
*Route:* `exact` (`the_explicit_tail_constant`).

**H14-E08. The energy clearance keeps `-E` above `1/3`.**
*Hypotheses:* `E = -1/2 + D P`, `0 <= D P <= d`, `d <= 1/60`, `P >= 0`.
*Conclusion:* `E < 0` and `-E >= 29/60 >= 1/3`.
*Step:* `E <= -1/2 + 1/60 = -29/60 < 0`.
*Route:* `show`; order. Feeds E09.

**H14-E09. The closest gap from the energy.**
*Hypotheses:* `r > 0`, `Lambda >= 0`, `mE >= 1/3`, `r*mE <= 1+Lambda`.
*Conclusion:* `r <= 3 (1+Lambda)`.
*Step:* divide by `mE >= 1/3`: `r <= (1+Lambda)/mE <= 3(1+Lambda)`.
*Route:* `show`; quotient and order (`a_closest_gap_bound_from_energy`).

**H14-E10. The outer floor squares to one half.**
*Hypotheses:* `0 <= y <= 29/100`.
*Conclusion:* `(1-y)^2 >= 1/2`.
*Step:* `1-y >= 71/100`; square both sides: `71^2/100^2 = 5041/10000 >= 1/2`.
*Route:* `show`; order (`the_outer_distance_floor`).

**H14-E11. The outer floor cubes to `64 p^6`.**
*Hypotheses:* `R > 0`, `p > 0`, `R >= 1/(4 p^2)`.
*Conclusion:* `R^-3 <= 64 p^6`.
*Step:* `1/R <= 4 p^2`; cube the positive sides.
*Route:* `show`; quotient and order.

**H14-E12. The half-distance condition holds.**
*Hypotheses:* `r <= S_0`, `p > 0`, `R >= 1/(4 p^2)`, `p^2 <= 1/(8 S_0)`,
`S_0 >= 0`.
*Conclusion:* `2 r <= R`.
*Step:* `1/(4 p^2) >= 2 S_0 >= 2r`, so `R >= 2r`.
*Route:* `show`; order. Feeds E03.

**H14-E13. The `sigma` identity.**
*Hypotheses:* `eps = -1/2 + D P + x P + Psi`, `sigma = eps + 1/2`.
*Conclusion:* `sigma = (x+D) P + Psi` and `-2 eps = 1 - 2 sigma`.
*Step:* substitute and add `1/2`; the second form subtracts from `1`.
*Route:* `show`; substitution (`inverse_axis_from_energy_identity`).

**H14-E14. The band puts `x+Delta` in `[0,7d]`.**
*Hypotheses:* `d > 0`, `d <= x <= 6d`, `-d <= D <= d`, `P >= 0`.
*Conclusion:* `0 <= (x+D) P <= 7 d P`.
*Step:* add the bounds `0 <= x+D <= 7d`; multiply by `P >= 0`.
*Route:* `show`; order.

**H14-E15. `sigma` lies in `[-dP/2, 7.5 dP]`.**
*Hypotheses:* `sigma = (x+D) P + Psi`, `0 <= (x+D) P <= 7 d P`,
`|Psi| <= d P/2`, `P >= 0`.
*Conclusion:* `-d P/2 <= sigma <= 7.5 d P`.
*Step:* add `-dP/2 <= Psi <= dP/2` to `0 <= (x+D)P <= 7dP`.
*Route:* `show`; order.

**H14-E16. Part (a): `|sigma| <= 8 d P`.**
*Hypotheses:* `-d P/2 <= sigma <= 7.5 d P`, `d > 0`, `P >= 0`.
*Conclusion:* `|sigma| <= 8 d P`.
*Step:* `7.5 <= 8` and `0.5 <= 8`, so both sides are within `8 d P`.
*Route:* `show`; order (`the_sigma_range_when_energy_clearance_is_at_most_d`).

**H14-E17. The tide comparison gives `|Psi| <= d P/2`.**
*Hypotheses:* `|Psi| <= (kappa1/2) p^6`, `kappa1 p^4 <= d`, `p > 0`,
`P = p^2`.
*Conclusion:* `|Psi| <= d p^2 / 2`.
*Step:* `kappa1 p^6 = (kappa1 p^4) p^2 <= d p^2`; halve.
*Route:* `show`; substitution and order. Gives part (b)'s right inequality.

**H14-E18. `sigma` is at most `1/8 < 1/4`.**
*Hypotheses:* `sigma <= 7.5 d P`, `0 <= P <= 1`, `d <= 1/60`.
*Conclusion:* `sigma <= 1/8 < 1/4`.
*Step:* `7.5 * (1/60) * 1 = 1/8 < 1/4`.
*Route:* `show`; order. Feeds E19.

**H14-E19. The semimajor axis is at most two.**
*Hypotheses:* `a > 0`, `a (1 - 2s) = 1`, `s <= 1/4`.
*Conclusion:* `a <= 2`.
*Step:* `1 - 2s >= 1/2 > 0`, so `a = 1/(1-2s) <= 2`.
*Route:* `show`; quotient and order (`semi_major_axis_at_most_two`).

**H14-E20. The note 89 contrapositive gives `e <= 2 sigma + mu`.**
*Hypotheses:* `inv = 1 - 2s`, `1 - e >= inv - mu`.
*Conclusion:* `e <= 2 s + mu`.
*Step:* `e <= 1 - inv + mu = 2s + mu`.
*Route:* `show`; substitution
(`pericentre_floor_gives_the_eccentricity_bound`). Conditional only: the
antecedent is the dropped J1 fact (D01).

**H14-E21. `a^3 <= 8`.**
*Hypotheses:* `0 < a <= 2`.
*Conclusion:* `a^3 <= 8`.
*Step:* cube the monotone bound.
*Route:* `show`; order.

**H14-E22. The `2512` term is at most `1286144 gamma p^6`.**
*Hypotheses:* `0 < a <= 2`, `R > 0`, `R^-3 <= 64 p^6`, `gamma > 0`,
`e <= 2s + 2512 gamma a^3/R^3`.
*Conclusion:* `2512 gamma a^3/R^3 <= 1286144 gamma p^6`.
*Step:* `a^3 <= 8` (E21), `R^-3 <= 64 p^6` (E11), and `2512 * 8 * 64 = 1286144`
(E07); multiply.
*Route:* `show`; substitution and order.

**H14-E23. The assembled eccentricity is at most `15 d P`.**
*Hypotheses:* `d > 0`, `P >= 0`, `0 <= x <= 6d`, `-d <= D <= d`,
`|Psi| <= psi`, `mu >= 0`, `mu + 2 psi <= d P`, `e <= 2 sigma + mu`,
`sigma = (x+D) P + Psi`.
*Conclusion:* `(x+D) P <= 7 d P` and `e <= 15 d P`.
*Step:* `e <= 2(x+D)P + 2|Psi| + mu <= 14 d P + d P = 15 d P`.
*Route:* `show`; order (`the_eccentricity_constant_is_fifteen`).

**H14-E24. Safe physical units are safe in axis units.**
*Hypotheses:* `g >= 1`, `a > 0`.
*Conclusion:* `g/a >= 1/a`.
*Step:* divide `g >= 1` by `a > 0`.
*Route:* `show`; quotient (`safe_in_physical_units_is_safe_in_axis_units`).

**H14-E25. Fixed `eta` gives the `1/d` factor.**
*Hypotheses:* `d > 0`, `eta > 0`.
*Conclusion:* `(12 d + 2 eta)/d = 12 + 2 eta/d` and `2 eta/d > 0`.
*Step:* split the fraction; a quotient of positives is positive.
*Route:* `show`; rational identity and order
(`a_fixed_clearance_eta_gives_a_constant_with_one_over_d`).

**H14-E26. A traverse of `x` gives a traverse of `t`.**
*Hypotheses:* `d > 0`, `-d <= D <= d`, `x = t - D`.
*Conclusion:* `6d + D >= 5d` and `d + D <= 2d`.
*Step:* add the two bounds on `D` to `6d` and `d`.
*Route:* `show`; order
(`traverse_of_x_gives_traverse_of_t_when_the_offset_is_at_most_d`).

**H14-E27. Seven axis units are under twenty physical units.**
*Hypotheses:* `k^2 = 8`, `k > 0`, `a <= 2`, physical time `= sqrt(a^3) * axis`.
*Conclusion:* `7 sqrt(8) < 20`, so `7` axis units cost `< 20` physical units.
*Step:* `sqrt(8) < 20/7` because `8 < 400/49` (`392 < 400`); `sqrt(a^3) <= sqrt(8)`.
*Route:* `show`; exact rational order with the root carried as an atom `k`.

## 3. Dropped pieces, with reasons

- **D01. J1: note 89 equation (3) and its hypothesis (1) at `D = R/(2a)`.**
  The sufficient hit condition, and its use as the source of the pericentre
  floor, is a cited result read, not re-derived. Ineligible as a fact. Only its
  contrapositive algebra, E20, is eligible, and that row takes the inequality as
  a hypothesis.
- **D02. J2: the note 95 definitions and energy bounds.**
  `E = eps + rho B - Psi`, the closest-gap bound `r <= (1+Lambda)/(-E)`, the
  speed bound `|u|^2/2 <= 1+Lambda`, `|s| <= r|u|`, `L = s + rho h`, and
  `|h| <= R|V|` are read joins. Ineligible as facts. E09, E13 and E23 are the
  scalar consequences, taken only as conditional implications.
- **D03. J4: the 20-physical-unit safe window.**
  `|dx/dt| = O(p^7)` from an outer perturbation `O(p^8)` and speed `O(p)` is a
  read rate bound and a compact-band dynamical statement. Ineligible. E27 is
  only the arithmetic `7 * 2^(3/2) < 20`.
- **D04. Part (c) as an unconditional fact.**
  `|b| <= 15 d p^2` needs J1, J2 and the `b = e` identification. Only the
  assembled implication E23 is eligible. The conclusion is not assumed.
- **D05. The identification `|b| = e`.**
  "The inner gravitational parameter is one, so `b = u x s - q/r` has length
  `e`" is read from note 89 section 2. Ineligible as a fact; no row uses it as
  an antecedent, and part (c) is recorded only through E23.
- **D06. The Taylor formula and the Hessian norm.**
  Taylor's formula with the second derivative along `q`, the Hessian bound
  `2/|z|^3`, and `|Y + s q| >= R - r >= R/2` are external calculus. Ineligible.
  E03 is the algebraic reduction of the denominator, E04 the scaled constant.
- **D07. The scaled energy bookkeeping.**
  `x = -rho B/p^2`, `Delta = (E+1/2)/p^2`, `sigma = eps + 1/2`, and the exact
  identity `E = eps + rho B - Psi` rest on J2. Ineligible as facts; E13 is the
  conditional substitution.
- **D08. Existence and effectivity of `p1`.**
  The limit in `p` of the four explicit inequalities of sections 3 and 4, and
  the claim that `p1` depends only on the masses, are ineffective analytic
  constants. Ineligible; instantiating `p1` would need numerical evidence.
- **D09. The section 5 traverse and the diagonal sequence.**
  `t = x + Delta + O(d^2 p^2)`, the continuity selection of `[2d,5d]`, and the
  sequence `d_n -> 0` with `p_n^4 <= d_n/kappa1` are external analysis and an
  ineffective diagonal choice. Ineligible. E26 is the scalar traverse algebra.
- **D10. The section 6 conclusion about a fixed `eta`.**
  "No `C d p^2` bound holds in general" and the expectation that data with
  `|b|` near `2 eta p^2` exist are a conjecture, not proved either way, and lean
  on data. Ineligible. E25 is the arithmetic constant `13 + 2 eta/d`.
- **D11. The two-sided window and velocity reversal.**
  Reversing velocities to cover the past side, and the claim that the argument
  holds for either sign of `sigma`, are dynamical symmetry steps. Ineligible as
  proof steps; no scalar row needs them.
- **D12. Float runs and order tests.**
  A float run is a guess, not a proof. h14 states no float run is used. Recorded
  as ineligible evidence, and no row rests on one.
- **D13. The outer ellipse's compactness.**
  "The outer ellipse is compact in scaled coordinates" is geometric analysis of
  the rescaled flow, not a finite scalar fact. Ineligible.
- **D14. Any route through A06, A15, or wave-integral composition.**
  No eligible row uses a definite integral, a symbolic angle, a trigonometric
  parametrisation, or a phase average. Such a route is excluded by the round
  rule.
- **D15. The safe prefix and the floor as proved facts.**
  "Pair 12 closest, all gaps `>= 1`" is a hypothesis of the lemma, not derived
  here. Ineligible as a fact; only its arithmetic consequences E09 and E24 are
  eligible, conditionally.
- **D16. Cited sources and papers.**
  Note 89 (3) is the only quoted result; notes 95, 183, 184 and 185 are read
  through h14's text. h14 states no outside paper is used. A quoted result
  supports no row except the conditional algebra E20.
- **D17. The conditions `6d < b0` and `12d < rho K`.**
  h14 states these are not used. They are a comment, not an obligation.
- **D18. The claim itself, `|b| <= 15 d p^2` and part (a) as facts.**
  These are the statements to be proved; taking any as a hypothesis would
  assume the conclusion. Only the stepwise implications E14 to E23 are eligible.

## 4. What the eligible rows give, and what they do not

- They give the **arithmetic skeleton** of h14: the tide weight and denominator
  reduction (E01 to E04); the constant bookkeeping `kappa1` (E05 to E07); the
  energy clearance and closest-gap consequence (E08, E09); the outer floor
  (E10 to E12); the exact `sigma` identity, its band range and the axis bound
  (E13 to E19); the note 89 contrapositive algebra and the `15 d p^2` assembly
  (E20 to E23); the unit change, the fixed-`eta` factor, the traverse algebra
  and the window arithmetic (E24 to E27).
- They do **not** prove h14. The missing inputs are exactly the dropped ones:
  the cited pericentre condition (D01), the note 95 definitions and energy
  bounds (D02), the safe window rate (D03), the `b = e` identification (D05), the
  Taylor step (D06), the ineffective `p1` (D08), and the traverse and diagonal
  analysis (D09).
- The chemlean file already checks E02, E03, E06, E07, E09, E10, E13, E16, E19,
  E20, E23, E24, E25 and E26 as scalar theorems; h14's `sorry` steps are exactly
  J1, J2 and J4. The other rows here are the same kind of step, stated so the
  partition is visible.
- **No strict closure.** `strict_closed` is not asserted. h14 remains
  conditional on J1, J2 and J4, and parent H1 remains open.
