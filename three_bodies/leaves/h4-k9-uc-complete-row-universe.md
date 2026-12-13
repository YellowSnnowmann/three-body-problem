# h4: the complete row universe at Delta <= 10 (k9-uc, U_b)

Program: [h4-k9-uc-complete-row-universe.chem.py](h4-k9-uc-complete-row-universe.chem.py)
(17 theorems, 15 assertions, 5 named `sorry`). Serves k9-uc, kind computation.

**Status: reduced.** The budget, the level filtration, the corrected V2, the V4 counting and the
census of the classes that have been killed are proved or machine-checked. The lemma as asked
("a complete finite enumeration of every contribution of Delta <= 10") is **not** complete: two
classes are missing from every earlier enumerator and are named as `sorry` in section 10. So the
completeness theorem is reduced to those classes, not closed. Strict closure is false.

This is the third pass on the row universe. It repairs the level error of the old Q10 route by
splitting the t-degree from the p-adic digit (section 4), settles the V2/R7c loss dispute
(section 6), and proves V4 from the same Neumann recursion (section 7). It also finds that the
earlier enumerators are incomplete in a third place, besides V1 and V2: the octupole family was
enumerated only with one octupole and jet degree one, and the tilt rows with `L = p+2` were
removed by the leaf's own `alive_a0` although the same leaf says they are live.

## 1. What is claimed, stated exactly

Fix the s^5 band of note 129 section 2 (initial inner perturbation of order `s^5`; the s^3 band
of note 129 section 7 and the fractional band of note 130 section 1 change only the coefficient
of `a`). A **row** is a term of the Neumann recursion of note 129 section 2. Its data are

    (r, b, a, Lp, k, loss, x, d, e),

with `r` initial tides of multipole sum `L = p + Lp`, `b` remaining (mean) tides outside the
initial term, `a` the Taylor degree in `Q,U`, `k` the jet degree, `loss` the extra power of `p`
in the initial component, `x` the excess of `f B` brackets over `j + loss`, `d` the number of
outer brackets between two tide-bearing terms, and `e = 2 sum (l_i - 2)` the surcharge of the
remaining tides above quadrupoles (J5 of the order-ten leaf). The claim is a finite list of all
rows with `Delta <= 10`, each with its p-adic valuation and its t-degree, relative to both `j`
and `j+1`.

## 2. Sources, and whether they were read

* **Note 129 sections 1, 2, 3, 4, 5, 7: read in full in this session.** The series, the order
  bound, the counts, the vanishing rules, the rows (3) and (4), the lifting, and the a > 0 rows.
* **Note 187 sections 1, 2, 4: read in full.** The chart `Y(u) = (1-u^2)N + 2uP`, `R = 1+u^2`,
  `a T = u + u^3/3`, the weights `A = N.g+`, `C = N.g-`, and the fifth-order pole.
* **Note 130 sections 1, 2: read in full.** The a > 0 list and the forms `A_a`, `B_a`.
* **Leaf `r3-k9-uc-ub-lucas-drop-J3-proof`: read in full.** The Legendre drop
  `P_l = P_(p-1-l) mod p` for every odd prime, with its own all-p hand step and its H3 join.
* **Leaf `r3-k9-uc-ub-v4-outer-bracket-rule`: read in full.** The V4 algebra and counting, and
  the hand lemmas S1 to S3. V4 is reproved here from the recursion; the leaf is the cross-check.
* **Leaves `r2-g6b-order-seven-row`, `r2-g6b-ub-seventh-pole-nonvanishing`,
  `r3-k9-uc-ub-order-ten-row-J5`, `r3-k9-uc-ub-order-eight-nine-rows`,
  `r3-k9-uc-ub-order-ten-pole-not-in-span`: read in full.** Their enumerations are the objects
  this leaf audits.
* **J5 (a reading of note 129 section 2, stated in the order-ten leaf):** a remaining tide of
  multipole `l` costs `2l + 2`, i.e. `3 + 2(l-2)` in `Delta`. Note 129 needs only `l = 2`, so
  the surcharge `2(l-2)` is a reading, not a derivation.
* **Quoted only, nothing rests on them:** notes 74, 126, 127, 128, 181. Note 127 is not needed:
  the drop is proved in the Lucas leaf. Note 126 is quoted by 129 for the series.

No float run is used anywhere. Every number in the program is an exact integer.

## 3. The budget and the t-degree (proved)

Note 129 section 2 gives, for a contribution that survives multiplication by `p^j`,

    J0 + b >= j + loss,        2L + 2r + 6b + 3 J0 + d + 5a + e <= 2p + 6 + 3j,     (1)

where `J0` is the number of `f B` brackets in the whole expression and `e` is the surcharge of
the remaining tides above quadrupoles (a remaining tide of multipole `l` costs `2l + 2`, i.e.
`3 + 2(l-2)`). Put `x = J0 + b - j - loss >= 0` and

    Delta = 2 Lp + 2r + 3b + 5a + 3 loss + d + e + 3x.

Then (program, `delta_is_order_minus_N_plus_six`)

    ord := 2L + 2r + 6b + 3 J0 + d + 5a + e = 2p + 3j + Delta,
    ord - N(j) = Delta - 6,        N(j) = 2p + 6 + 3j.

So `Delta <= 10` is exactly the t-degree window `ord <= N(j) + 4`. The t-degree is `l · ord`
(note 129 section 5, `s = t^l`). The p-adic valuation of the row in `p^j J` is `j - v` with
`v = J0 + b - loss = j + x`, i.e. `-x` (program,
`the_p_adic_valuation_in_p_to_the_j_J_is_minus_x`). Rows with `x = 0` are the leading integral
layer; rows with `x > 0` have a negative valuation and must vanish first.

**Relative to `j` and `j+1`.** The same physical row has `x_{j+1} = x_j - 1` and
`Delta_{j+1} = Delta_j - 3` (both `J0` and `ord` are fixed). A row with `x_j = 0` has
`x_{j+1} = -1` and is killed by the factor `p^{j+1}`. The t-degree window `ord <= N(j)+4` is the
same as `ord <= N(j+1)+1`, so "`Delta <= 10` relative to `j`" and "`Delta <= 7` relative to
`j+1`" describe the same window. This is the reconciliation that the earlier leaves state loosely.

## 4. The level filtration (proved)

Write `Delta0 = 2Lp + 2r + 3b + 5a + 3loss + d + e`, so `Delta = Delta0 + 3x`. At a fixed
t-degree, `Delta` is fixed and `x = (Delta - Delta0)/3`. A row with **smaller** `Delta0` has
**larger** `x`, a more negative `p^j J` valuation, and is forced first
(`at_a_fixed_t_degree_the_larger_x_layer_is_forced_first`). At `Delta = 10` the layers are

    x = 2 (Delta0 = 4),   x = 1 (Delta0 = 7),   x = 0 (Delta0 = 10).

The `x = 0` equation is the **last** one. This is the repair of the old Q10 route, which treated
all `Delta = 10` rows as one level. The `x = 1` layer at `ord = N(j)+4` is the next p-adic digit
of the `x = 0` rows at `ord = N(j)+1`: an extra `f B` bracket acts as `-B0` (note 129 section 4),
so the `x = 1` time function is `-B0` applied to the `x = 0` one, with the same scalar. Hence the
scalars of `R7c` and `O7` (which sit at `ord = N(j)+1`) control the `x = 1` layer at
`ord = N(j)+4`, and must vanish mod `p` one by one before the `x = 0` layer (Q10) is reached.

## 5. The census

The program enumerates the row data under the death rules below. The rules are hand steps of
note 129 section 3, note 130 section 1, the Lucas leaf and the V4 leaf; the program applies them
and checks the resulting lists.

**Rules.**

* **V0 (frequency).** `k <= b + a`; `L + k >= p`; `L ≡ p - k mod 2`; `r >= 1`. For `a = 0` and
  `k = 0` this is `Lp >= 0` and `Lp` even.
* **V1 (ideal).** At `a = 0`, `L < p`, with every remaining tide even in the eccentricity, the
  initial component lies in the ideal of functions vanishing at `e = 0` (note 129 section 3).
  **Corrected:** the rule fails when a remaining tide is the odd mean octupole `Z3`; that is the
  `O7` family of section 5.2.
* **V2 (corrected).** `r = 2, L = p, k = 0`: with `loss = 0` the Legendre drop kills the
  frequency-`p` component (section 6); with `loss = 1` the row is `R7c` and is live.
* **V3 = V4.** `b = 0, x = 0, d > 0` is zero (section 7).
* **V5 (parity and drop).** `L = p` with `r = 1` has `M_p ≡ 0 mod p`, so `loss = 0` is zero;
  `r = 1, L < p` needs `loss = 1`; `r = 2, Lp <= 1, loss = 0` dies by the drop.
* **V6 (jets).** For even-tide rows `k = 0`; a `k >= 1` eccentricity jet is never differentiated
  (`Z2` is even in `e`), and the tilt part of a `Z2` bracket vanishes at `L = p` and is only
  live at `L = p+2` after a `B0` (order-ten leaf section 5.1). The `k = 1, L = p+2` tilt row is
  therefore **live** and is listed separately in section 10.
* **V7 (octupole).** `Z3` is odd in `e`, so it acts only through `d/de` at `e = 0`; `n3`
  octupoles consume `n3` eccentricity factors and saturate `Lp = -n3`. A `d > 0` outer bracket
  needs an `f B` inside the initial term (the V4 counting), so `d <= x`; at `Delta <= 10` this
  admits no extra octupole row. The case `n3 = 1, Lp = 1` (Lucas `P_(p+1) = X^p P_1`) is also
  admitted.

**The census contains note 129's own list (proved in the program).** Note 129 section 4 lists the
`b = 0` rows, as `(r, L−p, loss) = (1, 0, 1)` at `N−1` and `(1, 2, 0)`, `(3, 0, 0)` at `N`; section
3 lists the `b > 0` rows `(r, b, L−p, k, loss) = (1, 1, −1, 1, 1)`, `(2, 1, −1, 1, 0)`,
`(2, 2, −2, 2, 0)`; section 7 lists the `a > 0` rows. Mapping order to `Delta` and applying
`J0 + b = j + loss` on these rows, each lands in the census below (program,
`the_census_contains_every_row_note_129_lists`). So the enumeration is **bounded below** by note
129's own surviving-row list: no row note 129 keeps is missing. What is open is only which of the
listed rows are genuinely live. In particular the third `b > 0` row of note 129 is exactly the
`b = 2`, `L = p−2`, `k = 2` row that section 10 item 1 cannot kill — note 129 **lists its data**
and asserts it vanishes, so the row is not new: note 129's assertion is.

**Even family (`Z2` only), `a = 0`.** Counts by `Delta`: 1, 2, 1, 5, 7, 9 for `Delta = 5..10`.
The `Delta = 5, 6` rows are the two orders of note 129 section 4. `Delta = 7` is `R7c` alone.
`Delta = 8` is the four rows of the order-ten leaf plus the `loss = 2` row `M_p/p^2` that the
order-eight-nine leaf found. `Delta = 10` is the nine rows of the order-ten leaf.

**Octupole family, `a = 0`.** Counts by `Delta`: 0, 0, 0, 1, 1, 2, 4 for `Delta = 4..10`.
`Delta = 7`: `O7 = (r=2, Lp=-1, loss=0)`. `Delta = 8`: `(r=1, Lp=-1, loss=1)`. `Delta = 9`:
`(r=1, Lp=1, loss=0)` and `(r=3, Lp=-1, loss=0)`. `Delta = 10`: `(r=2, Lp=-1, x=1)` and
`(r=2, Lp=-1, loss=1)`, plus the two `b = 2` rows of section 10.

**a > 0 family.** Four rows at `Delta <= 10` (section 8).

## 6. V2 and R7c (settled)

Note 129 section 2's budget at index `j` is `Delta <= 6`, so the rows at `Delta = 7` are one
order above the note-129 truncation at index `j`. The row `r = 2, L = p, k = 0` has
`Delta0 = 4`. With `loss = 0` its two tides split `L = p`, one multipole lies strictly between
`(p-1)/2` and `p`, and the Legendre drop lowers the total angular degree below `p`; the initial
component is zero mod `p` (Lucas leaf, all odd primes). With `loss = 1` the row costs exactly
`2·0 + 2·2 + 3·1 = 7` and is `R7c`. So:

* the first pass's **V2** ("remove `r = 2, L = p, k = 0` for both values of `loss`") is **wrong**;
* the corrected V2 removes `loss = 0` only; `loss = 1` is `R7c`, live at `Delta = 7`, `x = 0`,
  `ord = N(j)+1`;
* relative to `j+1` the same row has `x = -1` and is killed, so it is not in the index-`(j+1)`
  leading equation.

**Consequences to carry.** Order seven (`a = 0`) is **not** empty: it contains `R7c` (pole 4)
and `O7` (pole 5). The seventh-pole leaf's consequence "`Q7 ≡ 0`, order seven empty" is
withdrawn; its corrected statement (use `Q10`) is also not leading, by section 4. The V4 leaf's
consequence "(C) at `Delta = 7` exactly `R7a`, `R7b`" is stale, as the order-ten leaf already
says. The parent `U_b` case stays open.

## 7. V4 from the same recursion (proved, given the reads)

V4: with `b = 0` and `x = 0`, every row with `d > 0` is zero. Proof from the recursion of R1.

1. **Counting.** `x >= Ji`, where `Ji` is the number of `f B` leaves inside the initial term
   `T_init` (program, `extra_bracket_count_is_at_least_the_fB_leaves_inside_the_initial_term`).
   The recursion gives one `Z0` factor per exceptional division, and each factor holds an `f B`
   leaf or a tide (hand lemma S3), so `Jz + bz >= n_div >= j + loss`; with
   `J0 = Ji + Jz + Jr` and `b = bz + br`, `x = J0 + b - (j+loss) >= Ji`. Hence `x = 0` gives
   `Ji = 0` and `Jr + br = 0` (`x_zero_forces_no_fB_leaf_inside_the_initial_term`).
2. **`b = 0`.** No tide outside `T_init`. By S3 every `Z0` factor of the chain is `f B` itself,
   and there are no brackets with low generators after `T_init`.
3. **`x = 0`.** `Ji = 0`: `T_init` is built from `Hi` and tides only. By the hand lemma S2
   (closure: sums, products, the inner bracket, `delta^-1`, the mean, the projection, the chart
   changes and the Taylor jets all map `V`-free functions to `V`-free functions) both operands of
   every node inside `T_init` are `V`-free.
4. **Vanishing.** The outer part of the Poisson bracket of two `V`-free functions is zero
   (program, `outer_bracket_of_two_velocity_free_functions_is_zero`; the Jacobi split is in the
   V4 leaf section 3.1). Each `d`-node lies inside `T_init` (step 2), so it is zero.

Both hypotheses are used: with `b >= 1` a `Z0` factor can be a mean tide, and with `x >= 1` an
`f B` can sit inside `T_init`. This is the V4 leaf's proof, reproved here from the same recursion.
The hand lemmas S2 and S3 and the reads R1 to R5 are joins; they are named in section 10.

## 8. a > 0 rows

Note 130 section 1 gives the complete a > 0 list (its band `s^(2+lambda)`, `0 < lambda <= 1`):
`r = 1, b = 0, k = a, L = p - a, loss = 1` and `r = 2, b = 0, k = a, L = p - a, loss = 0`.
`b = 1` dies by the mean-quadrupole ideal, which preserves the vanishing order `a+1` in the
eccentricity; `r >= 3` is impossible; an outer bracket within the initial two tides is a bracket
of static terms, hence zero. In the s^5 band the Taylor cost is `5a`, so at `Delta <= 10` the
rows are (program, `positive_a_rows`)

    Delta 7:  (r=2, a=1, Lp=-1, k=1, loss=0, x=0)   A_1 = 1/G_sigma
    Delta 8:  (r=1, a=1, Lp=-1, k=1, loss=1, x=0)   B_1 = B0(R/G_sigma)
    Delta 10: (r=2, a=1, Lp=-1, k=1, loss=0, x=1)   the next digit of A_1
    Delta 10: (r=2, a=2, Lp=-2, k=2, loss=0, x=0)   A_2 = R^2/G_sigma^2.

In the s^3 band (note 129 section 7) the same row data sit at `Delta = 4+a` and `5+a`; the
s^5 band shifts them by `2a`. The poles at `u = +-i` are not computed (section 10).

## 9. Scalar kinds

**Fixed, nonzero off a finite excluded set of primes:** `D = 3c M_(p+2)/4` (note 129 section 4),
the order-ten unit `-c M_(p+4)` with `M_(p+4) = alpha gamma (alpha^2-gamma^2)(alpha^2+gamma^2)`
mod `p` (nonzero for `alpha != gamma`), and the mean-octupole scalar
`M_3 = alpha gamma (alpha^2-gamma^2)` (program, `mass_moment_identities_are_algebra`).
**Unknown:** the `r = 3` and `r = 5` tide coefficients, the octupole coefficients, `c7/p` (R7c)
and `M_p/p^2` (the `loss = 2` row).
**Known to vanish mod `p`:** `M_p/p` (note 129 section 5), which removes the `r = 1, L = p,
loss = 1` rows from the leading equation.

## 10. What is not complete (named sorries)

The program's `--sorries` lists exactly these five. They are the honest boundary of the
completeness theorem.

1. **`the_two_remaining_tide_rows_are_not_killed`.** At `Delta = 10` the census admits two
   `b = 2` octupole rows:
   `(r=2, b=2, L=p-1, Z3+Z2, k_e=1, loss=0)` and `(r=2, b=2, L=p-2, two Z3, k_e=2, loss=0)`.
   The second is note 129 section 3's third `b > 0` case `(r, b, L−p, k) = (2, 2, −2, 2)`, whose
   data note 129 **does** list and asserts is zero by the mean-quadrupole ideal; the `r2`/`r3`
   enumerators drop it silently. The load-bearing claim is therefore note 129's "all must be
   quadrupoles": if a remaining tide is the odd octupole `Z3`, the ideal is not preserved and the
   row can survive. The first row (`Z3 + Z2`) is killed by that same dichotomy written the other
   way — an **even** remaining tide `Z2` contributes at `a = 0` only through an outer bracket
   (`d >= 1`; inner part zero at `e = 0`, tilt part the bracket of two functions of `k·Y`), so
   with `V4` forcing `d <= x = 0` it is zero — but for a clean statement this must still be written
   out. The second row has a **fixed nonzero scalar** `(M_3)^2` and its pole at `u = +-i` is not
   computed; if that pole is at least 9 it sits in the same `x = 0` layer as `Q10` and changes the
   order-ten obstruction. Until this is settled, "the complete row universe" is not established,
   and the order-ten `Q10` calculation is conditional on it.
2. **`the_tilt_rows_at_L_equal_p_plus_two_are_not_pole_counted`.** The `k = 1` tilt row
   `(r=1, b=1, L=p+2, k=1, loss=0)` at `Delta = 9`, and its `d = 1` companion at `Delta = 10`,
   are live by the order-ten leaf's own section 5.1, but that leaf's `alive_a0` removes every
   `k != 0`, so they are absent from its census. Their poles are not computed.
3. **`the_a_positive_pole_shapes_are_not_computed`.** The four a > 0 rows are enumerated and
   costed; their poles at `u = +-i` and their behaviour at the zeros of `G` and `F` are not.
4. **`arc_variations_are_not_meromorphic_yet`.** An arc variation is not new row data: a
   datum-differentiation along the algebraic arc keeps `(r, b, Lp, loss, x, d)` and the t-degree,
   and multiplies the time function by a derivative. Their meromorphy at the zeros of `G` and `F`,
   and the assembly of all rows into one identity in `(t, T)`, are not written out (gap G2 of the
   order-seven leaf, its join 6).
5. **`v4_reads_are_joins`.** V4 is proved from the recursion, but the recursion itself (R1, R2),
   the row functions (R4), the chart (R5) and the remaining-tide surcharge J5 are read from
   notes 129 and 187. The hand lemmas S2 and S3 are also joins. These are joins made by reading,
   not shown here.

**A third source of disagreement.** The task's premise is that the earlier enumerators disagree
because V1 assumed even remaining tides and V2 deleted `R7c`. Both are confirmed. This leaf adds
that the `r2`/`r3` enumerators kept only one octupole with jet degree one, dropping the `b = 2`,
`k = 2` case that note 129 section 3 had listed, and that the tilt rows at `L = p+2` were removed
by the order-ten leaf's own `alive_a0` although the same leaf says they are live. So the
completeness theorem has three holes, not two. The census is nevertheless complete as a *list*: it
contains every row note 129 lists, and the only open content is whether note 129's even-quadrupole
ideal really kills the odd-octupole rows it was invoked against (item 1) and the pole orders of the
surviving rows (items 2 to 4).

## 11. Consequences for the parent

* `U_b` is **not** excluded. The sequential pole filtration of section 4 is the plan: at
  `ord = N(j)+4` solve the `x = 2` layer (empty at `a = 0`), then the `x = 1` layer (the
  `B0`-derivative of `R7c` and `O7`, same scalars), then the `x = 0` layer (`Q10`).
* The old route "`Q10` is the leading obstruction" is withdrawn: `Q10` is the **last** layer at
  its t-degree, not the first.
* The old route "order seven is empty, so `Q7 ≡ 0`" is withdrawn: `R7c` and `O7` are live.
* The order-ten single-tide algebra (`F10`, `Q10± = -4 n^4 N1`, the `R^-9` coefficient
  `105 c M_(p+4) n^4 N1`) is unaffected as algebra, but its use as an obstruction waits on
  section 10 items 1 to 4.

## 12. Checks run

    uv run chemlean three_bodies/leaves/h4-k9-uc-complete-row-universe.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k9-uc-complete-row-universe.chem.py

The first reports "not finished (15 assertions, 17 theorems; resting 5 on sorry, 7 on
assumptions)" and no false claim. The second lists the five `sorry` of section 10. On this one
program, `uv run ruff check` passes and `uv run ruff format --check` reports it formatted. I did
not run the full-repo `ruff`, `pytest`, or `--sorries` on `general_theorem.chem.py`; no file other
than this leaf's two was edited. The one addition in this pass is the cross-check theorem
`the_census_contains_every_row_note_129_lists`, which machine-checks that note 129 sections 3, 4
and 7's surviving-row lists are contained in the census.
