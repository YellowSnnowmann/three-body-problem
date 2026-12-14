# M1-EXTRACT-O3: mechanical micro-ledger for child O3 under parent O

Parent **O** = "the oscillatory route: an exact start and a proposed infinite itinerary"
(OPEN, `LEAF_B.md` node O). Child **O3** = "**Verify the transitions through close
encounters**" ("Validate all compact transitions including changes of pair", `LEAF_B.md` row
O3). The child leaf is
[b4-o-oscillatory-b8-gate-pairchange.md](b4-o-oscillatory-b8-gate-pairchange.md) and its
program `b4-o-oscillatory-b8-gate-pairchange.chem.py`. This is a read-only extraction: it
writes no proof program and edits no existing file. It splits the child's exact remaining
claim into one-step obligations, returns only the ones that are self-contained elementary
implications current chemlean can check, and records every excluded piece with the category
that excludes it. **No self-declared strict closure.** The eligible rows are conditional
rational algebra and order. By themselves they do **not** close O3 or O, and O3's own header
already says `strict_closed = false`.

## Sources read

Read: the child leaf `b4-o-oscillatory-b8-gate-pairchange.md` (full) and its program
(full); [LEAF_B.md](../../LEAF_B.md) rows O, O1, O2, O3 and the tree block; the header and
joins section of the directly linked dependency
[b4-o-oscillatory-b6-hn2-compact-certificate.md](b4-o-oscillatory-b6-hn2-compact-certificate.md)
(the section-4 HN2 correction and Theorem E' dependency; joins J-T, J-Q, J-drift, J-wide,
J-exit, J-cross/J-sign); and the format of the existing extracts
[m1-extract-p2](m1-extract-p2.md), [m1-extract-what-is-left-is-open](m1-extract-what-is-left-is-open.md).

The child program was run read-only: `uv run chemlean ...` reports
"not finished (44 theorems; resting 2 on sorry, 34 on assumptions)", and `--sorries` lists
exactly one, `the_real_symmetric_passage_is_not_a_wrong_side_maximum` at line 605 (the
assembly waits on it). Every eligible row below is an `@theorem` the current prover checks
except the four `sorry`-free pieces named by their checking theorem; none was re-proved here.

**Joined by reading, not by program.** The child's own header lists the joins J-inertia,
J-contra, J-tie, J-chan, J-route, J-HN2 and the sorry r36-occ. The physical identifications
(`K`, `W`, `U`, `T`, `L`, `I` are the real energies and momenta, `y = r_jk/p` the real ratio,
and the band is the real compact passage) and the claim that the algebra of O3-17/O3-18 *is*
the Jacobi change map of `s2-jacobi-change-map` are read joins. No paper is used; notes 107,
143, 39 and 41 are quoted only through leaves, and nothing below rests on them.

## Case decomposition (every case of O3's claim; see the dropped table for the rest)

O3's claim has five stated parts plus the section-4 statewise-floor correction:

1. **Gate r33**: the note-107 chain `K <= g(y)` on the band, the band maximum at an endpoint,
   and the conclusion `r_jk < t p`. Eligible pieces O3-01..O3-16; the final inequality and the
   contrapositive are dropped (D2), as is J-inertia as a proved fact (D1) and the level table (D3).
2. **No gated switch**: the arithmetic of the tie obstruction. Eligible O3-15, O3-16; the
   time-continuity tie-existence is dropped (D4).
3. **One Jacobi factor, no additive loss (r34)**: the isometry algebra and the factor
   arithmetic. Eligible O3-17..O3-22; the isometry/enclosure reading (D6), the no-compounding
   structural claim (D7) and the statewise floor (D5, D8) are dropped.
4. **Next-launch pair (L4)**: routing arithmetic and the exhibited rational start. Eligible
   O3-23..O3-30; routing-as-applied (D9) and the pair identity (D10) are dropped.
5. **Wrong-side tangency (r36)**: the scalar sign facts behind the section-7 test. Eligible
   O3-31..O3-35; the finite mesh (D11), the neighbourhood step (D12), the occurrence sorry
   (D13) and the note-143 classification (D14) are dropped.
6. **Statewise-floor correction (section 4)** and the assembly are entirely dropped (D5, D8,
   D15); the H interface, HN3 and O1/O2 are outside the child (D16).

## Eligible ledger (dependency order)

| id | exact hypotheses | exact conclusion | one proof step | checked by |
|---|---|---|---|---|
| O3-01 | reals `A,B,y,h`; `g(y) = (A + B y)^2 (A y^2 + B h^2)` | `y g'(y) - 2 g(y) = 2 A B (A + B y)(y^3 - h^2)` | differentiate the polynomial `g` and reduce both sides to normal form; the difference is zero | `the_gate_function_has_the_note_107_derivative_sign` |
| O3-02 | `A>0`, `B>0`, `h>=1`, `t<=y`, `y^3<=h^2`, `t^3<=h^2` | `g(y) <= g(t)` | `y g' - 2 g` has the sign of `y^3 - h^2`, so `g' <= 0` on the interval and `g` is nonincreasing | `the_gate_function_is_decreasing_before_its_minimum` |
| O3-03 | `A>0`, `B>0`, `h>=1`, `y<=1+h`, `y^3>=h^2`, `(1+h)^3>=h^2` | `g(y) <= g(1+h)` | the same sign identity with `y^3 >= h^2` gives `g' >= 0`, so `g` is nondecreasing | `the_gate_function_is_increasing_after_its_minimum` |
| O3-04 | `A>0`, `B>0`, `h>=1`, `t<1`, `t<=y`, `y<=1+h`, `g(t)<K`, `g(1+h)<K` | `g(y) < K` | split on `y^3<=h^2`; apply O3-02 or O3-03, then transitivity with the strict endpoint test | `the_band_values_of_the_gate_function_are_all_below_K` |
| O3-05 | `W = U - T`, `L2 <= 2 T I`, `T>0`, `I>0`, `M>0`, `W>0`, `U>0` | `2 W M L2 <= M I U^2` | substitute `L2 <= 2 T I`; then `4 T (U - T) <= U^2` since `(U - 2T)^2 >= 0`; multiply by `M>0` | `the_energy_split_bounds_K_by_the_inertia` |
| O3-06 | `m = mj + mk`, `mi + m = M`, `(mj^2 p^2 + mk^2 h^2 p^2 + 2 mj mk D)/m^2 = S`, `p^2 (1+h^2) - l^2 = 2 D` | `S + (mj mk/m^2) l^2 = p^2 (mj + h^2 mk)/m` | substitute `2D` and clear the nonzero `m^2`; both sides coincide | `the_far_position_identity` |
| O3-07 | `m = mj + mk`, `mi + m = M`, `(mj^2 rij^2 + mk^2 rik^2 + 2 mj mk D)/m^2 = S`, `rij^2 + rik^2 - l^2 = 2 D` | `S + (mj mk/m^2) l^2 = (mj rij^2 + mk rik^2)/m` | substitute `2D` and clear `m^2`; both sides coincide (the every-state form of O3-06) | `the_far_position_identity_general` |
| O3-08 | `m = mj + mk`, `mi + m = M`, `h>=1`, `l>0`, `S + (mj mk/m^2) l^2 = p^2 (mj + h^2 mk)/m`; `A = mj mk`, `B = mi m` | `A (M/m) l^2 + B S <= A l^2 + B h^2 p^2` | substitute the identity and `h>=1`; collect the difference as `B (h^2 p^2 - S) >= 0` | `the_inertia_is_at_most_the_band_value` |
| O3-09 | as O3-08 but with the general identity `S + (mj mk/m^2) l^2 = (mj rij^2 + mk rik^2)/m`, plus `rij <= h p`, `rik <= h p` | `A (M/m) l^2 + B S <= A l^2 + B h^2 p^2` | use the general identity and the two band bounds `mj rij^2 + mk rik^2 <= h^2 p^2 (mj + mk)` | `the_inertia_is_at_most_the_band_value_general` |
| O3-10 | `A/l + mi mj/rij + mi mk/rik = U`, `mi (mj + mk) = B`, `l = y p`, `rij>=p`, `rik>=p` | `(A/y + B)/p >= U` | each term is bounded by its `p`-form: `A/l = A/(y p)`, `mi mj/rij <= mi mj/p`, `mi mk/rik <= mi mk/p`; add | `the_potential_is_at_most_its_band_value` |
| O3-11 | `(A/y + B)/p >= U`, `U > 0` | `((A/y + B)/p)^2 >= U^2` | squaring preserves order between nonnegative reals; the left side is `>= U > 0` | `the_square_of_an_upper_bound` |
| O3-12 | `p^2 (A y^2 + B h^2) >= MI`, `((A/y + B)/p)^2 >= U2`, `MI>=0`, `U2>=0` | `(A/y + B)^2 (A y^2 + B h^2) >= MI U2` | multiply the two nonnegative inequalities; `p^2` cancels the `/p^2` | `the_product_of_the_inertia_and_potential_bounds` |
| O3-13 | `K <= MIU2`, `(A/y + B)^2 (A y^2 + B h^2) >= MIU2` | `(A/y + B)^2 (A y^2 + B h^2) >= K` | transitivity of `<=` | `the_chain_gives_K_at_most_g` |
| O3-14 | `h>=1`, `0<=t<1` | `h^2>=1` and `(1+h)^3>=h^2` and `t^3<h^2` | `h>=1` gives `h^2>=1`; `(1+h)^3 - h^2 = 1+3h+3h^2+h^3-h^2 > 0`; `t<1<=h` gives `t^3<1<=h^2` | `the_critical_point_lies_inside_the_band` |
| O3-15 | `p>0`, `0<t<1`, `rjk >= p` | `rjk > t p` | `rjk >= p > t p` since `0<t<1` and `p>0` | `a_gated_tie_is_impossible` |
| O3-16 | `p>0`, `0<t<1` | `t p < p` | factor `p(1-t) > 0` | `a_gate_forbids_the_switch_through_the_gated_body` |
| O3-17 | `mi>0`, `mj>0`, `mk>0`; `kappa=mi+mj`, `kapp=mi+mk`, `M=mi+mj+mk`; `n=mi mj/kappa`, `f=kappa mk/M`, `n'=mi mk/kapp`, `f'=kapp mj/M`; `q'=Y+(mj/kappa) q`, `Y'=mi M/(kappa kapp) q-(mk/kapp) Y` | `n q^2 + f Y^2 = n' q'^2 + f' Y'^2` | substitute the definitions and expand; every cross term cancels | `the_change_map_carries_the_weighted_form` |
| O3-18 | `mi>0`, `mj>0`, `mk>0`; `a=mj/kappa`, `b=mi M/(kappa kapp)`, `c=mk/kapp`; `n,n',f,f'` as in O3-17; `e11=n' a^2+f' b^2`, `e12=n' a - f' b c`, `e22=n'+f' c^2` | `e11 = n` and `e12 = 0` and `e22 = f` | expand the three entries and clear the positive denominators; each reduces to the target | `the_weights_satisfy_the_matrix_identity` |
| O3-19 | `mi>0`, `mj>0`, `mk>0`; `a,b,c` as in O3-18 | `a^2 + b^2 + c^2 <= 2` | clear the common positive denominator `kappa^2 kapp^2` and reduce to a sum of squares | `the_frobenius_square_is_at_most_two` |
| O3-20 | `s>0`, `s>=1`, `s*s + 1 <= 3 s` | `s <= 3` | `s^2 - 3s + 1 <= 0` gives `s(s-3) <= -1 < 0`; divide by `s>0` to get `s < 3`, hence `s <= 3` | `the_euclidean_factor_is_below_two` |
| O3-21 | `phi > 1` | `phi^2 > phi` | `phi^2 - phi = phi(phi-1) > 0` | `one_application_is_one_factor_and_two_would_compound` |
| O3-22 | `e>0`, `c>0`, `m c >= e` | `e - m c <= 0` | subtract `m c >= e` from `e = e` | `an_additive_per_change_loss_uses_up_any_margin` |
| O3-23 | `r>=0`, `s>=0`, `r^2 < s^2` | `r < s` | `s^2 - r^2 = (s-r)(s+r) > 0` with `s+r > 0`, so `s-r > 0` | `squares_order_gives_gap_order` |
| O3-24 | `rL>=0`, `ro>=0`, `rL^2 < ro^2` | `rL < ro` | same as O3-23 on the two nonnegative gaps | `the_launch_pair_certified_strictly_nearest_has_no_tie_involving_it` |
| O3-25 | `Lp <= r2`, `r2 <= Uo` | `Lp <= Uo` | transitivity of `<=` | `a_tie_is_never_certified` |
| O3-26 | `rL>=0`, `ro>=0`, `rL^2 >= LL`, `Uo < LL`, `ro^2 <= Uo` | `ro < rL` | `ro^2 <= Uo < LL <= rL^2`, then O3-23 | `route_marks_the_launch_pair_not_nearest_when_an_upper_bound_is_below_its_lower` |
| O3-27 | exact rationals `a=(-8,0)`, `b=(8,0)`, `c=(0,15)`; `rab2=256`, `rac2=289`, `rbc2=289` (squared gaps) | `rab2 = 256` and `rac2 = 289` and `rbc2 = 289` and `rab2 < rac2` and `rab2 < rbc2` | evaluate each squared gap by exact integer arithmetic; compare the three integers | `the_rational_start_launches_the_pair_ab_strictly_nearest` |
| O3-28 | `E = 4/25 + 1/7500 - 1/16 - 2/17` (exact rational) | `E < 0` | put over the common denominator `4^2 5^4 17` and add the numerators; the exact sum is negative | `the_rational_start_has_negative_energy` |
| O3-29 | `r>0`, `R>0`, `3 r^2 >= 4 R^2` | `R^2 + r^2/4 <= r^2` | divide by 4: `R^2 <= 3 r^2/4`; add `r^2/4` | `the_isosceles_tie_is_below_the_third_gap_iff_three_r2_ge_four_R2` |
| O3-30 | `r >= 19`, `R = 15` | `3 r^2 >= 4 R^2` and `r^2 - (R^2 + r^2/4) > 0` | substitute `R=15`, `r>=19`: `3*361=1083 >= 900`, and `(3/4) r^2 - 225 >= (3/4)*361 - 225 > 0` | `at_the_re_entry_the_two_smallest_gaps_are_equal_and_below_the_third` |
| O3-31 | real `p` | `-p^2 <= 0` | `p^2 >= 0` by the sign rule for squares | `a_wrong_side_tangent_maximum_has_no_positive_value_at_all` |
| O3-32 | real `p`, `p != 0` | `-p^2 < 0` | `p^2 > 0` for `p != 0`; negate | `a_wrong_side_tangent_maximum_is_strictly_negative_off_the_reference_phase` |
| O3-33 | real `p`, `p != 0` | `p^2 > 0` | a nonzero real has positive square | `a_tangent_minimum_is_positive_off_the_reference_phase` |
| O3-34 | `c>0`, `p>0` | `c p > 0` | a product of two positive reals is positive | `a_regular_zero_is_positive_on_the_incoming_side` |
| O3-35 | `p>0` | `p^3 > 0` | `p^3 = p*p^2` with `p>0` and `p^2>0` | `a_degenerate_odd_zero_is_positive_on_one_side` |

All thirty-five rows are exact rational/order implications already checked by the child program
(`uv run chemlean ...chem.py` exit 0 for each; the only unproved theorem is the r36 occurrence).
They are the *only* mechanical content of the child's claim.

**Note on O3-20.** The checked bound is `s <= 3`, not the leaf's `sigma_1 < 2`. The literal
`< 2` needs the spectral-norm identification, which is dropped (D6); this ledger records the
proved statement, not the stronger narrative one.

## Dropped pieces, and why each is ineligible

| id | piece of the child's claim | ineligibility |
|---|---|---|
| D1 | **J-inertia** `L^2 <= 2 T I` (Cauchy-Schwarz on the centre-frame angular momentum and inertia) as a *proved* input | unproved read-only join; it is only an explicit hypothesis of O3-05, never proved here |
| D2 | The **r33 conclusion** `r_jk < t p`, the band assembly (`the_note_107_gate_band_assembly`, `the_note_107_gate_chain` as unconditional), the contrapositive **J-contra**, and the triangle bound `y <= 1+h` | unproved read-only join (the header says no program checks the contrapositive); the two halves are kept as O3-04 and O3-13 |
| D3 | The note-107 level table `(t, eta, G0)`, "12 of 195 gated levels, 26 level-body pairs", the quoted table of notes/107 | cited-source data quoted, not derived, plus a numerical level enumeration |
| D4 | **J-tie**: "the nearest pair is continuous in time, so a change needs a tie `r_ij=r_ik=p` with `r_jk>=p`", and the no-switch conclusion | external analysis (continuity of distances in time) / unproved join; the arithmetic is kept as O3-15, O3-16 |
| D5 | **HN2 statewise certificate** (b6 Theorem E'), the T1-T6/T2 floor on the actual re-entry box, and "the label-free floor covers the state" | unproved read-only join + external analysis; its existence is the orbit's safety O1 |
| D6 | **J-chan**: that O3-17/O3-18 *is* the Jacobi change map `q'=Y+(m_j/kappa)q`, `Y'=...`, the vector case by polarisation, the "weighted-width enclosure keeps its width" isometry, and the spectral-norm factor `sigma_1` | unproved read-only join (`s2-jacobi-change-map`) + external analysis (enclosure widths, polarisation, eigenvalues) |
| D7 | The **no-compounding** claim: "the factor is applied once when the exit box is described; the next passage starts from the stored set `N`" | structural/model claim about the rule, not an equality; external |
| D8 | The **HN2 failure/wide-regime results** (b6 Theorems A, A', C, W2: HN2 fails iff `Q` meets the collision set, holds in the wide regime) | cited read source (b6 read) + external analysis; a decision about the rule, not an obligation of O3 |
| D9 | **J-route**: the three-way routing of `r2-g4-L4` as applied to the rule ("the launch pair is certified strictly nearest at launch in the rule") | unproved read-only join; the arithmetic is kept as O3-23..O3-26 |
| D10 | The **next-launch pair identity** (the S2 conclusion, item II), and that the exhibited rational start is O1's prescribed start | external / open; explicitly not claimed by the child |
| D11 | The finite **`PHASES` mesh** witnesses (`a_regular_zero_passes...`, `a_tangent_minimum_passes...`, `a_degenerate_odd_zero_passes...`, `a_wrong_side_tangent_maximum_fails...`, `the_wrong_side_tangency_is_the_only_local_zero_that_fails`) | finite-model / numerical evidence over six phases; the all-phase facts O3-31..O3-35 replace them |
| D12 | The step "positive at some `psi != 0` implies positive **arbitrarily near** `psi_0`" | external analysis (punctured neighbourhoods, limits) |
| D13 | The **r36 occurrence** `the_real_symmetric_passage_is_not_a_wrong_side_maximum` (the one `sorry`), and that the real symmetric passage is/is not a wrong-side maximum | open; gated by `E*` (r23) and equal to the `F*` sign question (r24); unproved read-only join |
| D14 | The **note-143 section-7** classification of the matching-function zero and the local forms `c psi, psi^2, psi^3, -psi^2`, and that `M`'s zero is one of these | cited mathematical source (note 143 via leaves); not an elementary implication |
| D15 | The lemma **assembly** `b4_o_oscillatory_b8_gate_pairchange_assembly` and the "proved-conditional" verdict | structural assembly; rests on D1-D14; not a one-step obligation |
| D16 | The **H interface**, HN3 (`F(N) in N`, the next trip), O1/O2 (the itinerary and divergent peaks), and the `beta = 0` boundary | outside this child (parent-level or explicitly not claimed) |
| D17 | The **physical identification** of `K = 2 W M L^2`, `W = U - T`, `U`, `T`, `L`, `I`, the ratio `y = r_jk/p`, and that the band `max(r_ij,r_ik) <= h p` is the real compact passage | physical-modelling read join (external); the algebra O3-05..O3-13 is conditional on it |

**Explicit check against the forbidden categories.** Child O3 uses **no** A06 (definite
integral / FTC2), **no** A15 (symbolic trigonometry) and **no** wave-integral composition: the
leaf is exact rational algebra, order and one finite polynomial-derivative identity. Its
non-mechanical parts are the read joins above (J-inertia, J-contra, J-tie, J-chan, J-route,
J-HN2), the cited sources (notes 107 and 143 via leaves, b6 read), the open existence `E*`, and
the finite-mesh evidence — each tagged D1-D17 with the category that excludes it.

## What this reduces to

The mechanical part of O3 is exactly O3-01..O3-35: conditional rational algebra and order,
already checked by current chemlean. It covers the gate chain's algebra (with J-inertia as an
explicit hypothesis), the band maximum, the gated-tie arithmetic, the Jacobi isometry algebra
and factor arithmetic, the routing arithmetic and the exhibited rational start, and the
all-phase scalar sign facts behind the section-7 test. It does **not** prove the gate
`r_jk < t p` (needs J-contra and J-inertia), does not prove the pair-change bookkeeping's
floor existence (needs the b6 statewise certificate = O1 safety), and does not decide the r36
occurrence (the one `sorry`, gated by `E*`). What remains and blocks parent O is non-mechanical:
the read joins, the open existence `E*`/`F*`, and the itinerary O1/O2. Hence `strict_closed`
stays **false**; this ledger claims no closure.
