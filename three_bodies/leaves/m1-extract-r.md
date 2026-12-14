# m1-extract-r: mechanical micro-ledger for node R under parent B

**Scope.** Child **R** of [`LEAF_B.md`](../../LEAF_B.md) ("Exclude a last outward leg with no
return"), under parent **B** ("Safe and bounded"). This is a ledger, not a proof: it writes no
chemlean program, edits no existing file, and closes no node. R stays **OPEN**. Nothing here
declares a strict closure.

**Sources, and read status.**

- Read in full: `LEAF_B.md` (tree lines 28-57; the B table lines 95-112, R row line 109; the
  equal-mass and H-scope remarks lines 128-162) and
  [`three_bodies/notes/180-b-moving-masses.md`](../notes/180-b-moving-masses.md), the one
  dependency ledger linked directly from R's row (read in full, 178 lines).
- Read to pin the exact statement and to locate the already-checked arithmetic, not as a source
  of any proof: `three_bodies/leaves/b4-r-return-bounded-diameter-equivalence.md` and its
  `.chem.py` (the child's own prior formalisation). The program runs `ok` (25 theorems; 7 named
  rests). The node-R target is one of its named open rests.
- Not read, not used: notes 126, 127, 128, 131, 177, 179 (note 180's upstream), notes 16 and
  183-187, and any paper. No eligible row below rests on them.

**Method.** Each eligible row is one self-contained elementary implication with exact
hypotheses, one exact conclusion, and exactly one proof step. The step is a finite polynomial
identity, an order/quotient comparison, a substitution, or a finite enumeration. A row names
the existing chemlean construct that checks it (`show`, `exact`, `unknown` + `given` + `show`).
No new or lax proof rule is proposed. A scalar hypothesis is admitted only when it is the exact
antecedent of the implication; no desired conclusion is hidden as a hypothesis.

**Legend.** ELIGIBLE = the row is a finite algebra/order/substitution step chemlean can check
and needs none of the excluded inputs. DROPPED = the piece requires A06, A15, wave-integral
composition, a cited source, an unproved read-only join, external analysis, or numerical
evidence, or is the open dynamic conclusion itself.

## 0. The exact remaining claim

Setting, as LEAF_B and the R reduction state it. `G = 1`; masses `m_1, m_2, m_3 > 0`;
centre-of-mass frame; `E = -e < 0`; **NOHIT(d)**: every pair distance is `>= d > 0` for all
`t >= 0`, so the motion is global and smooth. At a time, `{i,j}` is a nearest pair with gap
`g = r_ij`, `c_ij` its mass-weighted centre, `Y = x_k - c_ij`, `R = |Y|`, `u = E_pair(i,j) - E`
(the inner-pair energy minus the total energy), `B_k = m_k(m_i + m_j)`, and
`P = m_1 m_2 + m_1 m_3 + m_2 m_3`, `S1 = 8P/e`. A **turn** has `R >= S1`, `R' = 0`,
`R'' <= 0`. A **trip** is a maximal interval of `{t : R(t) > S1}`. **RETURN** means no trip is
unbounded above; the opening leg is the stated exception.

R's exact claim, from the R row and the B preamble:

> Let a launch be a trip of the given orbit whose outward leg has no return (a final outward
> leg), reached by the same orbit at any trip index. Under `E < 0` and NOHIT(d), either the
> launch returns at a finite time, or a global radius bound `sup_t R(t) < infinity` already
> holds.

Equivalently, R asks for RETURN for the exact rational start. It does not assume RETURN.
Parent B's use: under NOHIT, **R and M together are equivalent to bounded diameter**. The
direction the tree needs is `RETURN + inf_n u_n > 0` gives `sup_t diam(t) < infinity`; the
converse needs the deep-turn kinetic bound (K) and the trip-maximum fact (T). Neither is
supplied here.

## 1. Case coverage of R's claim

Every case below is either assigned eligible rows or entered in section 3. No case is omitted.

| case | exact case | disposition |
| --- | --- | --- |
| C0 | A global radius bound already holds (R's second disjunct) | arithmetic only: R-E05 to R-E08, R-E12, R-E13; confinement input dropped (D14) |
| C1 | No global bound; launch at trip index 1; note 180's height, eccentricity, spin-slack, velocity-box hypotheses hold; unequal inner masses | forced return dropped (D2) |
| C2 | No global bound; launch at a later trip index `k >= 2`, where note 180's hypotheses are missing | dropped, open (D3) |
| C3 | Equal inner masses (`Delta = 0`) | arithmetic is mass-independent (R-E01 to R-E13); dynamics dropped (D9) |
| C4 | Unequal inner masses | arithmetic as stated; dynamics dropped (D2, D3) |
| C5 | Far-body choice `k` in `{1,2,3}` (all three nearest-pair choices) | R-E16 finite min/max; `B_k` in R-E04, R-E09, R-E10 |
| C6 | Positive-speed escape or fast escape from the launch | dropped (D7), belongs to F2 |
| C7 | A hit | out of scope by NOHIT; dropped (D8), belongs to F2 |
| C8 | Zero total energy | out of scope under Q; dropped (D8), belongs to F3 |
| C9 | Opening leg (the trip begins at `t = 0`) | order comparisons R-E15, R-E16; exhaustiveness dropped (D11) |
| C10 | The launch is reached by the same orbit at an arbitrary trip index | structural/definition only; dropped (D10) |
| C11 | Return versus no return at the launch | boolean case split R-E14; finite-time return itself dropped (D1) |
| C12 | Direction `<=`: RETURN plus margin gives bounded diameter | R-E05, R-E06, R-E07, R-E08, R-E12, R-E13; the turn fact (T) dropped (D5) |
| C13 | Direction `=>`: diameter bound gives the margin | R-E09, R-E10, R-E11 conditional on (K); (K) dropped (D4) |

## 2. Eligible obligations

**R-E01. Jacobi kinetic split.**
*Hypotheses:* `m_i, m_j, m_k > 0`; `M_p = m_i + m_j`; `M = M_p + m_k`; `n = m_i m_j / M_p`;
`f = m_k M_p / M`; `q = x_j - x_i`; `Y = x_k - (m_i x_i + m_j x_j)/M_p`; velocities
`u_a = x_a'`; centre-of-mass condition `m_i u_i + m_j u_j + m_k u_k = 0`.
*Conclusion:* `m_i|u_i|^2 + m_j|u_j|^2 + m_k|u_k|^2 = n|q'|^2 + f|Y'|^2`.
*Step:* expand both sides in the three components; the cross term vanishes by the
centre-of-mass condition and the coefficients of the quadratic form agree. This is a polynomial
identity in the components.
*Route:* `show(lhs == rhs)` with the centre-of-mass condition as `given`, as
`the_jacobi_split_of_the_motion`; no calculus.

**R-E02. Energy split gives the margin.**
*Hypotheses:* `E = T_total - U_total`; `T_total = T_pair + T_Y`; `U_total = U_pair + pot`;
`E_pair = T_pair - U_pair`; `u = E_pair - E`; `T_Y >= 0`.
*Conclusion:* `u = pot - T_Y`, and in particular `u <= pot`.
*Step:* substitute `E_pair` and `E`; cancel `T_pair` and `U_pair`; then `T_Y >= 0` gives
`u <= pot`.
*Route:* `show(u == pot - T_Y)` and `show(u <= pot)`, as `the_energy_split_gives_the_margin`.

**R-E03. Pair-end distance sandwich.**
*Hypotheses:* `q = x_j - x_i`, `r = |q|`, `c = (m_i x_i + m_j x_j)/M_p`, `Y = x_k - c`,
`R = |Y|`, `w_i = x_i - c`, `w_j = x_j - c`, `|w_i| <= r`, `|w_j| <= r`, `r < R`,
`d_i = |x_i - x_k|`, `d_j = |x_j - x_k|`.
*Conclusion:* `R - r <= d_i <= R + r` and `R - r <= d_j <= R + r`.
*Step:* `x_i - x_k = w_i - Y` and `x_j - x_k = w_j - Y`; the Lagrange identity gives
`|Y.w| <= R|w| <= R r`; hence `(R - r)^2 <= d^2 <= (R + r)^2`, and square monotonicity with
nonnegative sides gives the unsquared bounds.
*Route:* `show` with the Lagrange identity `(Y.w)^2 <= R^2 |w|^2` and the square-comparison
lemma `a_smaller_square_is_a_smaller_number`, as `the_pair_end_sits_between_R_minus_r_and_R_plus_r`;
finite algebra.

**R-E04. Potential upper bound from the near-side distances.**
*Hypotheses:* `R > r >= 0`; `d_i >= R - r`; `d_j >= R - r`; `m_i, m_j, m_k > 0`;
`B_k = m_k(m_i + m_j)`; `pot = m_k(m_i/d_i + m_j/d_j)`.
*Conclusion:* `pot <= B_k/(R - r)`.
*Step:* `1/d_i <= 1/(R - r)` and `1/d_j <= 1/(R - r)` because all denominators are positive and
the `d`'s are at least `R - r`; multiply by `m_k m_i > 0` and `m_k m_j > 0` and add;
`m_k(m_i + m_j) = B_k`.
*Route:* `show`, as the potential step inside `the_upper_sandwich_holds_at_every_far_time`;
order/quotient algebra.

**R-E05. Upper sandwich at every far time.**
*Hypotheses:* `u = pot - T_Y`; `T_Y >= 0`; `pot <= B_k/(R - r)`; `R > r`.
*Conclusion:* `u <= B_k/(R - r)`.
*Step:* `u = pot - T_Y <= pot`, then transitivity with `pot <= B_k/(R - r)`.
*Route:* `show`, as `the_upper_sandwich_holds_at_every_far_time`; pure order.

**R-E06. Margin to radius excess.**
*Hypotheses:* `u > 0`; `u <= B_k/(R - r)`; `R > r`; `B_k > 0`.
*Conclusion:* `R - r <= B_k/u`.
*Step:* multiply `u <= B_k/(R - r)` by `(R - r)/u > 0`.
*Route:* `show`, as inside `a_common_margin_bounds_every_turn_radius`; quotient/order.

**R-E07. Excess to the uniform excess.**
*Hypotheses:* `u >= u* > 0`; `R - r <= B_k/u`; `B_k <= B_max`.
*Conclusion:* `R - r <= B_max/u*`.
*Step:* `B_k/u <= B_max/u*` because `B_k <= B_max` and `u >= u* > 0`; transitivity.
*Route:* `show`; order/quotient.

**R-E08. Radius bound by adding the nearest gap.**
*Hypotheses:* `R - r <= B_max/u*`; `r <= P/e`.
*Conclusion:* `R <= P/e + B_max/u*`.
*Step:* `R = r + (R - r) <= P/e + B_max/u*`.
*Route:* `show`, last step of `a_common_margin_bounds_every_turn_radius`; addition/order.

**R-E09. Potential lower bound from the far-side distances.**
*Hypotheses:* `R > 0`; `r >= 0`; `d_i <= R + r`; `d_j <= R + r`; `m_i, m_j, m_k > 0`;
`B_k = m_k(m_i + m_j)`; `pot = m_k(m_i/d_i + m_j/d_j)`.
*Conclusion:* `pot >= B_k/(R + r)`.
*Step:* `1/d_i >= 1/(R + r)` and `1/d_j >= 1/(R + r)`; multiply by the positive masses and add.
*Route:* `show`, as the potential step inside `the_lower_turn_sandwich_from_the_deep_turn_bound`;
order/quotient.

**R-E10. Turn lower sandwich, conditional on the deep-turn scalar bound.**
*Hypotheses:* `R >= 8r >= 0`; `R > 0`; `B_k > 0`; `u = pot - T_Y`;
`pot >= B_k/(R + r)`; `T_Y <= B_k/(4R)`.
*Conclusion:* `u >= 23 B_k/(36 R) > 0`.
*Step:* `R + r <= 9R/8` gives `pot >= 8B_k/(9R)`; subtract `T_Y <= B_k/(4R)`;
`8/9 - 1/4 = 23/36`.
*Route:* `show`, as `the_lower_turn_sandwich_from_the_deep_turn_bound`. This is eligible only
as a conditional implication: the hypothesis `T_Y <= B_k/(4R)` is the deep-turn kinetic bound
(K), and its physical instantiation is dropped (D4).

**R-E11. Diameter bound to the common margin, conditional on R-E10.**
*Hypotheses:* `B_k >= B_min > 0`; `R <= D_max`; `u >= 23 B_k/(36 R)`;
`u* = 23 B_min/(36 D_max)`.
*Conclusion:* `u >= u* > 0`.
*Step:* replace `B_k` by `B_min` and `R` by `D_max` in the positive quantity `23B_k/(36R)`;
monotonicity.
*Route:* `show`, as `a_diameter_bound_gives_the_common_margin`; order. Conditional on R-E10,
hence on (K).

**R-E12. A turn-radius bound bounds every gap.**
*Hypotheses:* `g <= P/e`; `R <= S`; `d_ij = g`; `d_ik <= R + g`; `d_jk <= R + g`;
`c = S + P/e`.
*Conclusion:* `d_ij <= c`, `d_ik <= c`, `d_jk <= c`.
*Step:* three order substitutions: `d_ij = g <= P/e <= c`; `d_ik <= R + g <= S + P/e = c`;
`d_jk <= R + g <= c`.
*Route:* `show`, as `a_radius_bound_gives_a_diameter_bound`; pure order.

**R-E13. Strict-nearest-pair regime.**
*Hypotheses:* `g = |x_i - x_j|`; `r = g`; `e > 0`; `P > 0`; `g e <= P`; `8P/e <= S`;
`S <= R`; `d_ik >= R - r`; `d_jk >= R - r`.
*Conclusion:* `R >= 8r`; `d_ik > r`; `d_jk > r`; `d_ik >= 7R/8`.
*Step:* `8r = 8g <= 8P/e <= S <= R`; hence `R - r >= 7R/8 > r`, so
`d_ik, d_jk >= R - r >= 7R/8 > r`.
*Route:* `show`, as `the_distance_bounds_beyond_a_strict_nearest_pair`; order.

**R-E14. Boolean case split of R's disjunction.**
*Hypotheses:* `GB` is the proposition "a global radius bound holds"; `RET` is "the launch
returns at a finite time"; R's claim is `GB or RET`.
*Conclusion:* `(R's claim and not GB) implies RET`; hence proving `RET` under `not GB` covers
both disjuncts.
*Step:* case analysis on `GB`: if `GB`, the disjunction holds; if `not GB`, the disjunction
reduces to `RET`. A four-row truth table.
*Route:* finite boolean truth table over `(GB, RET)`, the pattern checked as
`the_equivalence_holds_on_the_four_patterns`; structural, not a mathematical join.

**R-E15. Opening-leg point below the section radius.**
*Hypotheses:* `R_t <= R_0`; `R_0 <= S`.
*Conclusion:* `R_t <= S`.
*Step:* transitivity.
*Route:* `show`, as `an_opening_leg_point_below_the_start_radius_is_below_S`; order.

**R-E16. Opening-leg turn peak below the section radius.**
*Hypotheses:* `R_t <= C_rad`; `C_rad <= S`.
*Conclusion:* `R_t <= S`.
*Step:* transitivity.
*Route:* `show`, as `an_opening_leg_peak_at_a_turn_is_below_S`; order.

**R-E17. Finite per-far-body minimum and maximum.**
*Hypotheses:* `m_1, m_2, m_3` are exact positive rationals; `B_1 = m_1(m_2 + m_3)`,
`B_2 = m_2(m_1 + m_3)`, `B_3 = m_3(m_1 + m_2)`;
`B_min = min(B_1, B_2, B_3)`; `B_max = max(B_1, B_2, B_3)`.
*Conclusion:* `B_min <= B_k <= B_max` for each `k` in `{1, 2, 3}`.
*Step:* evaluate the three rationals; compare them pairwise; read off the definition of the
three-element minimum and maximum.
*Route:* `exact` rational comparisons plus the min/max definition; finite enumeration.

## 3. Dropped pieces, with reasons

- **D1. RETURN for the exact rational start (the node-R target itself).** "No trip is
  unbounded above." It is the open dynamical conclusion; no finite algebra, order, or
  substitution step establishes it. Taking it as a hypothesis would disguise the desired
  conclusion. It is the named open rest `return_for_rational_starts_is_open`. Ineligible.
- **D2. Note 180's uniform exterior test on one outward leg.** It uses Laurent and residue
  expansions, arc parametrisation, a least-order descent over the mass difference, and joins to
  notes 126, 127, 128, 131, 177 and 179; the constants and `alpha` are ineffective. That is
  external analysis and cited internal sources, not finite algebra. Its chemlean program
  (`b_axis_parabola.chem.py`) checks only the velocity identity, the fourth-power coefficient
  and some determinants; those do not state an R obligation. Ineligible.
- **D3. The later-crossing case, `k >= 2`, where note 180's hypotheses are missing.** LEAF_B's
  R row says the extra height and eccentricity hypotheses are missing at later crossings;
  note 180 section 4 says the same. Any proof here needs a new dynamical argument. Ineligible:
  missing hypotheses plus external analysis.
- **D4. The deep-turn kinetic bound (K): `T_Y <= B_k/(4R)` at a deep turn, equivalently
  `spin^2 <= GMR/2`.** It relies on the global spin bound `j^2 <= jm^2` and the size threshold
  `S1 >= 2 jm^2/(GM)`. It is an unproved read-only join, not arithmetic. Only the conditional
  arithmetic of R-E10 and R-E11 is eligible. Ineligible as a fact about the orbit.
- **D5. The trip-maximum fact (T): a bounded far trip attains its maximum at an interior time
  with `R' = 0`.** This is the extreme value theorem plus Fermat, together with continuity of
  `R` and the trip-boundary analysis. External real analysis and a read-only join. Ineligible.
- **D6. The bounded-diameter equivalence as a single claim,
  `sup_t diam(t) < infinity` iff `RETURN and inf_n u_n > 0`.** It requires (K), (T), the
  definitional and geometric joins, and the truth-table wiring. As one claim it is a logical
  and dynamical join, not an elementary step. Only its arithmetic halves (R-E05 to R-E13) are
  eligible. Ineligible as a single obligation.
- **D7. Fast escape or positive-speed departure from the launch.** A positive-speed escape is
  not a return; it belongs to F2 and needs the escape analysis. Note 180's "up to re-entry or
  fast escape" branch is external analysis. Ineligible for R.
- **D8. Hit and zero-energy cases.** R is under NOHIT(d) and `E = -e < 0`. A hit is excluded by
  NOHIT and handled by F2; zero energy belongs to F3. Out of R's case set, so no obligation.
- **D9. Equal-inner-mass dynamics (`Delta` identically zero).** Note 180 handles it through
  note 179, an external analytic argument and cited source. The arithmetic rows are
  mass-independent, but the return proof is not mechanical. Ineligible.
- **D10. The structure "a launch reached by the same orbit at any trip index".** This is the
  definition of a trip and of a launch, together with the fact that the orbit is global. It is
  structural; the eligible rows take the turn/trip vocabulary as given. Not a mathematical
  obligation.
- **D11. Trip and RETURN exhaustiveness, including the opening-leg exception.** "A trip is a
  maximal interval of `{R > S1}`" and "every opening-leg point is one of the two cases" are set
  and continuity facts about maximal intervals, not finite algebra. The two order comparisons
  on the cases are R-E15 and R-E16; the exhaustiveness itself is a structural join. Ineligible.
- **D12. Uniformity over the compact mass range and the ineffective thresholds.** Note 180
  claims uniformity for positive masses, spin slack, an outward velocity box and polynomial
  input height, with two numbers and `alpha > 0` ineffective. Deciding whether those
  hypotheses hold at a later crossing would need an effective threshold or numerical evidence.
  Ineligible: ineffective constants and external analysis.
- **D13. Wave-integral composition.** Any route to R through H's averaged torque (notes 183 to
  187, H3/H4) needs the wave-integral rule. R's arithmetic does not use an integral. Ineligible.
- **D14. The confinement input `g <= P/e` and the far-side bounds `d_ik, d_jk <= R + g`.**
  These are read from the energy identity and the confinement bound; their arithmetic
  consequences are eligible (R-E12, R-E04, R-E09), but the inputs themselves are unproved
  read-only joins. Ineligible as facts.
- **D15. Any step needing A06 or A15.** R's eligible rows use squares and order only: no
  fundamental theorem of calculus, no integral term, and no trigonometric parametrisation. A
  route through A06 or A15 (for example a periapsis-angle argument) would be ineligible.
- **D16. Numerical or float evidence for return on sample starts.** A float run is a guess and
  not a proof. Excluded as numerical evidence.
- **D17. Cited mathematical sources for the return theorem.** No eligible row cites a paper.
  Any appeal to a published theorem for RETURN is ineligible as a cited source not shown here.

## 4. What the eligible rows give, and what they do not

- They give the **arithmetic halves** of the bounded-diameter equivalence: the upper sandwich
  (R-E04, R-E05), the margin-to-radius chain (R-E06 to R-E08), the gap bound from a radius
  bound (R-E12), the strict-pair regime (R-E13), the conditional lower sandwich and margin
  (R-E09 to R-E11), and the finite far-body bookkeeping (R-E17). The opening-leg order
  comparisons are R-E15 and R-E16; the disjunction split is R-E14.
- They do **not** prove RETURN, and so do not prove R. The missing inputs are exactly the
  dropped ones: (K), (T), note 180's later-crossing hypotheses, the confinement joins, and
  RETURN itself.
- The arithmetic alone provably does not force a positive margin: the existing program's
  obstruction family is a realisable far-turn state, over a real (not rational) mass choice,
  with `u = eps` for any `eps > 0`. That is evidence that (K) is not replaceable by algebra;
  it is not an R case and is not used as an obligation here.
- **No strict closure.** `strict_closed` is not asserted. R remains OPEN; the eligible rows
  are the mechanical part only, recorded so a reviewer can see exactly what is left.
