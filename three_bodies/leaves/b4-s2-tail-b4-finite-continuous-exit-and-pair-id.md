# Leaf b4-s2-tail-b4-finite-continuous-exit-and-pair-id

Serves node S2 of `LEAF_B.md`. Residual ids covered: **s2-tail-r22** (H-jump) and
**s2-tail-r18** (ID pair identity). Kind: new math (finite exit engine + routing).
Program: `b4-s2-tail-b4-finite-continuous-exit-and-pair-id.chem.py`
(`uv run chemlean`: 3 assertions, 25 theorems; resting 4 on sorry, 11 on assumptions;
no false theorem. `--sorries` lists the four named below).

**Status: proved-conditional.** The two residual ids are addressed as follows.

* **s2-tail-r22 (H-jump) is discharged.** The discontinuous hysteresis radius `R_far`
  is replaced by a continuous, label-free envelope. A label switch only relabels which
  pair is called "far"; it does not change the envelope. So the section has no jump
  crossing and the old hypothesis (H-jump) is not needed. This is unconditional.
* **s2-tail-r18 (ID pair identity) is reduced to one named all-time input.** The routing
  that returns M1 / M2-with-every-tied-candidate / refine is proved sound and total, and
  an exact launch-pair tie is handled by exact polynomial equalities and a joint M2
  continuation (no waiting). What is left is only the all-time pair identity (the pair at
  the next outward crossing after the whole compact phase, `next_launch_pair_is_the_s2_
  all_time_conclusion`), which is the open core of S2 itself.

The finite part — the exit engine on one bounded leg — is closed. The all-time part is
not, and is named.

## Joins by reading, and sources

Joins checked by no program (hand joins):

* **J1.** Vectors are one Cartesian component. The scalar theorems are about components;
  the vector case, plane or space, follows by summing. Read.
* **J2.** The calculus: the flow is real analytic in `(t, y)` on its open domain; the
  analytic implicit function theorem; a non-constant analytic function has finitely many
  zeros on a compact interval; the extension theorem for maximal solutions. Textbook,
  **NOT read**, quoted from memory. Named sorries.
* **J3.** Bounded flight time: on a compact launch box the time to the first outward
  crossing is bounded, so its crossing set is compact. The m0 confinement input
  (`m0-confinement-bound`, `m0-dichotomy-last-trip`, read at header level). Named sorry.
* **J4.** The M2 gate is sufficient for admission (`m2-gate-exact-decision`, which rests
  on the note 107 mechanics; note 107 **NOT read**). The gate reads masses, `W`, `L^2`.
  Named sorry.
* **J5.** The time derivative of a gap is bounded by the relative speed (mean value
  theorem). Read.
* **J6.** `route` and the scalar tests in the program are read against the proved interval
  cases (as in `r2-g4-ledger-L4-reentry-pair-identity-handoff`). No program checks that the
  code matches the cases.

Sources (read status):

| Source | Status |
| --- | --- |
| `s2-transversal-exit-section.md` | read in full (statement, Claim A correction, Parts B to D) |
| `r2-g4-ledger-L4-reentry-pair-identity-handoff.md` | read in full |
| `r2-g3-s2-inertia-section.md` | read in full (the label-free section) |
| `CORE-c5-s2tail.md` | read in full |
| `B-NONH-AUDIT.md` section 4 (s2-tail, 64 residuals) | read (r18, r22 rows) |
| `LEAF_B.md` S2 row, `leaves/README.md` | read |
| Notes 105, 107, 108 | **not read.** J4 and nothing else rests on 107. |
| GMPS, Fejoz, Zhao | **not read.** Not used here. |

No outside paper was read. No float run is used as proof. There is no H dependency; any
outside-H S2 piece that feeds a claim inside H is left to the separate H fleet (interface
stated in section 10).

## 1. What the two residual ids ask

* **r22 (H-jump).** `s2-transversal-exit-section.md` sections "Adversarial correction" and
"Part D1" show that the assigned far distance `R_far`, when chosen by a hysteresis rule
that switches at `g_P = h g_Q`, jumps by the factor `h` at each switch. Then the section
`{R_far = S}` has jump crossings, and Claim A only excludes the two end values; the open
interval `J_k` between them is crossed by a jump, with no derivative. For a long orbit
the union of the `J_k` may cover `[S1, 2 S1]`, so no `S` is good and the hypothesis
**(H-jump)** ("`[S1, 2 S1]` is not covered by the `J_k`") is needed. The leaf itself
suggests the repair: "taking the section on a continuous function (for example the gap of
the fixed binary, or min of the three gaps) instead of `R_far`."

* **r18 (ID pair identity).** The nearest pair at the **next** outward crossing, after the
compact phase. `r2-g4-ledger-L4` shows this is not a function of the re-entry enclosure
`B`: it needs the whole compact phase, so it is S2's conclusion, held there as the sorry
`next_launch_pair_is_the_s2_conclusion`. The routing `route(B, L)` decides M1 / M2 /
undecided at the re-entry, with one remaining failure: an exact launch-pair tie.

## 2. Setting

Planar or spatial three-body problem, `G = 1`, rational masses `m_1, m_2, m_3 > 0`,
`M = m_1 + m_2 + m_3`, centre of mass 0, energy `E = -W < 0`. Gaps
`r_ij = |x_i - x_j|`. **Two continuous label-free envelopes:**

* `I(q) = sum_i m_i |x_i|^2`, the **inertia**. It is a polynomial in the coordinates, so
  analytic in `t` (J2), label-free, and strictly positive off triple collision.
* `r_near(q) = min_{i<j} r_ij`, the **continuous nearest-pair radius** (min of three
  continuous functions; 1-Lipschitz). Label-free. `R_far(q) = max_{i<j} r_ij` likewise.

The assigned hysteresis label is an artifact: at a switch the three gaps are the *same
three numbers*, only their names change. So neither `I` nor `r_near` sees the switch.

## 3. Part A: the envelope has no jump (closes r22)

**Lemma A (Lipschitz min).** For real `a_1, a_2, b_1, b_2`,
`min(a_1,a_2) - min(b_1,b_2) <= max(a_1-b_1, a_2-b_2)` and the mirror
`min(b_1,b_2) - min(a_1,a_2) <= max(b_1-a_1, b_2-a_2)`. Together,
`|min(a_1,a_2) - min(b_1,b_2)| <= max(|a_1-b_1|, |a_2-b_2|)`.

*Proof.* For the first: on the path `min(b_1,b_2) = b_1` we have `min(a_1,a_2) <= a_1`,
so the difference is `<= a_1 - b_1`. On the path `min(b_1,b_2) = b_2` we have
`min(a_1,a_2) <= a_2`, so it is `<= a_2 - b_2`. Both are `<=` the max of the two. The
mirror is the same. Checked (`the_minimum_does_not_move_more_than_its_arguments_upward`,
`..._downward`). Applying it to `a_i = r_i(t)`, `b_i = r_i(t')` with J5 gives that
`r_near` moves by at most the largest gap change (checked,
`the_minimum_gap_changes_by_at_most_the_largest_gap_change`).

**Lemma B (no jump crossing).** Let a switch `t_k` satisfy `g_P(t_k) = h g_Q(t_k)`. The
three gaps just before and just after are the same three numbers; a hysteresis switch
renames them. So `r_near` before equals `r_near` after, and `I` before equals `I` after.
There is no instant at which the section value `S` is crossed with no derivative.

*Proof.* `r_near` is `min` of the three (physically unchanged) gaps; `I` is the same
polynomial. Checked for `r_near` (`a_switch_relabelling_leaves_the_nearest_pair_radius_
unchanged`) and `I` is a function of the state alone. Also a window that holds every gap
holds `r_near` (checked, `a_window_that_holds_every_gap_holds_the_nearest_pair_radius`).

**Consequence (r22 discharged).** For the section `{r_near = S}` or `{I = S}`, every
crossing of a level is an honest crossing of a continuous function; the jump intervals
`J_k` of the old leaf are empty. The hypothesis **(H-jump) is unnecessary**. The old
leaf's `R_far` discontinuity is the only reason it was needed; the label-free envelope
removes the cause, not just the symptom.

Note the difference in regularity: `I` is analytic (used for the exit *derivative* in
Part D), while `r_near` is only Lipschitz — it has a kink where the nearest pair changes.
That kink is exactly the "pair change", and it is harmless for `r_near` by Lemma A: the
crossing count and the identity are label-free. Part D uses `I`, whose derivative exists.

## 4. Part B: exact comparability of I and the gaps

**Lemma C (Lagrange-Jacobi).** `M I = m_1 m_2 r_12^2 + m_1 m_3 r_13^2 + m_2 m_3 r_23^2`
(centre of mass 0). Checked (`the_lagrange_jacobi_identity`).

**Lemma D (envelope bound).** Let `mm > 0` be a lower bound on the three mass products
`m_i m_j`, and each gap square nonnegative. Then `M I >= 3 mm r_near^2`, so
`r_near <= sqrt(M I/(3 mm))`. Consequently a level `{I <= S}` bounds `r_near` and hence
every gap.

*Proof.* By Lemma C, `M I = sum m_i m_j r_ij^2 >= mm sum r_ij^2` (each mass product
`>= mm`), and `sum r_ij^2 >= 3 r_near^2` (each gap square is at least the min). Checked
(`the_mass_products_bound_the_gap_squares_sum`, `the_gap_squares_sum_bounds_three_near_
squares`, `the_identity_bounds_the_nearest_pair_square_by_I`). No square root is taken:
the comparison is between squares. This is the exact conversion the old leaf's part (d)
needed, and it is what makes a compact launch box a compact set of gaps.

## 5. Part C: a pair change is a relabelling of I

**Lemma E.** For every labelling `(ij; k)` of the three bodies, with the pair centre
`c_ij = (m_i x_i + m_j x_j)/(m_i + m_j)` and `R_k = |x_k - c_ij|`,
`I = mu_ij r_ij^2 + mu_k R_k^2`, where `mu_ij = m_i m_j/(m_i+m_j)` and
`mu_k = (m_i+m_j) m_k / M`.

*Proof.* Parallel-axis rule (the split of the old leaf `r2-g3-s2-inertia-section`). The
program checks it for two labellings of one configuration
(`the_pair_split_is_the_same_number_for_two_labellings`): `mu_ab r_ab^2 + mu_c R_c^2 = I`
and `mu_ac r_ac^2 + mu_b R_b^2 = I`.

**Consequence.** A pair change inside the leg picks a different labelling of the *same* `I`.
So the exit function `I` carries across all pair changes: the sequence of crossings of
`{I = S}` is one sequence, with no dependence on which pair is named nearest. This is the
"validate the first outward crossing across all pair changes" of the task.

## 6. Part D: the exit derivative (finite substrate)

`I` is analytic (J2), so `I' = 2 sum_i m_i x_i . v_i`. Start at `t_0` with `I(t_0) = S`,
`I'(t_0) < 0` (an admitted inward crossing). Let `T_out = inf{t > t_0 : I(t) = S}`, `inf
empty = T*` (the first outward crossing).

**Lemma F (grazing is exact).** The exit is non-transversal (grazing) exactly when
`I'(T_out) = 0`, which is the exact rational-polynomial condition
`sum_i m_i x_i . v_i = 0` in the state. Checked (`grazing_is_the_exact_polynomial_
condition_I_prime_zero`, `the_second_derivative_of_I_is_two_T_minus_two_W` for the
identity behind it).

**Lemma G (trichotomy, one orbit).** Exactly one of: (1) `T_out < T*`, then `I' > 0`
there (transversal outward); (2) `T_out = T* = infinity`, the compact tail `I < S` forever;
(3) `T_out = T* < infinity`, a collision. This is `r2-g3-s2-inertia-section` part (c),
which is the label-free restatement of the old Part B; the program re-checks the
alternation sign (`an_inward_crossing_is_followed_by_an_outward_one`).

**Lemma H (uniform positive exit derivative on a compact launch box).** Let `K` be a
compact launch box (positions and velocities bounded, `r_near >= d_0 > 0`, `I` in a
compact range) and let the flight time to the first outward crossing be bounded by `T`
(J3). Fix a **finite** list of candidate section levels `S_1 < ... < S_N` (the levels a
certificate actually tests on the leg). Then:

1. For each `k`, the level `S_k` is **bad** exactly if some orbit in `K` grazes
   `{I = S_k}` on `[t_0, t_0+T]` at its crossing, i.e. `I' = 0` there (Lemma F). This is a
   closed condition, certified by exact rational interval tests on the finite set of
   crossings.
2. If no `S_k` is bad, then `delta = min |I'| at the crossings > 0`, attained, because
   `|I'|` is continuous and nonzero on the compact crossing set `K x [t_0, t_0+T] x
   {S_1..S_N}` slice. Checked for a finite set of positive values
   (`a_finite_set_of_positive_derivatives_has_a_positive_minimum`).

So on a compact launch box, after excluding finitely many certified bad levels, the exit
derivative is bounded below by `delta > 0`: the exit is transversal with a uniform
margin. The bad levels are "certified" because the grazing condition is exact (Lemma F).

*What is conditional.* Item 2 uses J3 (bounded flight time on a compact box) and J5. The
continuum part of item 2 (that `|I'|` restricted to the crossing set is continuous) is J2.
Neither is shown here. Lemma H is proved from these.

## 7. Part E: routing the launch-pair identity (closes r18's finite part)

At an outward crossing, decide the pair identity. With a box `B` of rational intervals for
the three positions, form squared-gap intervals `[L_p, U_p]` for each pair `p` (interval
arithmetic, sound; `L4` sections 2 and 7) and route:

* **M1** with margin `m`, if the launch pair `L` is certified strictly nearest:
  `min_{o!=L} L_o - U_L > 0`. Sound (checked, `the_strict_test_is_sound`).
* **M2** with the candidate list, if some other pair `o` has `U_o < L_L`: then `L` is not
  nearest (checked, `the_not_nearest_test_is_sound`). The candidates are the pairs the box
  cannot exclude from the minimum, `{p : L_p <= min_q U_q}`. Every candidate is passed to
  the M2 gate (which already runs for every choice of middle body); no choice between tied
  candidates is needed.
* **refine**, otherwise: the enclosure is too wide to separate; subdivide (or use a smaller
  box). This is finite work, not an infinite wait, provided the validated enclosures
  converge (an input).

**Lemma I (routing is sound).** Under the true state in `B`, M1's output implies `L` is
strictly nearest with margin `m`; M2's output implies `L` is not nearest and the true
minimum is one of the candidates. Checked (`the_strict_test_is_sound`,
`the_not_nearest_test_is_sound`, `a_tie_is_never_certified_by_a_strict_test`).

**Lemma J (routing is total).** For every box `B`, `route` returns exactly one of M1 / M2
/ refine, and these three cover all cases: `min_{o!=L} L_o - U_L > 0` (M1);
`U_o < L_L` for some `o` (M2); or neither (refine). The function never loops: at a tie
neither M1 nor M2 fires, so it returns refine. Checked by running `route` on the M1, M2 and
refine examples (assertions in the program).

**Lemma K (exact launch-pair tie).** At an exact tie `r_L = r_o` (both the smallest gap),
the tie is the exact polynomial equality `r_L^2 - r_o^2 = 0` in the state (a nonzero
polynomial, `L4` section 7). `route` returns M2 with both tied candidates; the **joint M2
continuation** runs the gate for both, and is sound: the gate reads only masses, `W` and
`L^2`, which are first integrals fixed by the start, so it does not depend on which tied
candidate is the true minimum. Checked (`joint_M2_continuation_is_sound`). So the routing
never waits for the tie to break; it decides with the exact equalities or refines.

## 8. Part F: the known rational persistent-tie example

`L4` section 6: masses `1, 1, 1`; `a = (-8,0)`, `b = (8,0)`, `c = (0,15)`;
velocities `a' = (-2/5, -1/150)`, `b' = (2/5, -1/150)`, `c' = (0, 1/75)`; `S = 15`.
At the start `r_ab = 16 < r_ca = r_cb = 17`, `R' = 1/50 > 0`, `E < 0`: an outward launch
of the pair `{a,b}`. Checked
(`the_rational_start_is_an_outward_launch_of_ab_with_negative_energy`). The leg increases
`r_ab` past `19`, so at the re-entry the two equal gaps `r_ca = r_cb` are the two smallest
(`3 r_ab^2 > 4 S^2`; checked `at_the_re_entry_the_equal_pair_gaps_are_the_two_smallest`
and the criterion `the_tie_criterion_is_three_r_squared_at_least_four_R_squared`). At that
re-entry `route` gives M2 with candidates `{c,a}` and `{c,b}`, and both are gated by the
joint M2 continuation (Lemma K). This is the concrete tie that the old `L4` left
"not shown, not refuted".

## 9. What is proved, and the named sorries

Proved (hand proofs above, given J1 to J6):

* **A:** the label-free envelope `r_near` (and `I`) has no jump; a switch is a relabelling.
  **(H-jump) is discharged, r22.**
* **B:** `M I = sum m_i m_j r_ij^2`, and `M I >= 3 mm r_near^2` (exact, no square root).
* **C:** `I = mu_ij r_ij^2 + mu_k R_k^2` for every labelling: a pair change relabels `I`.
* **D:** grazing is the exact polynomial `sum m_i x_i . v_i = 0`; the trichotomy; a finite
  set of positive exit derivatives has a positive minimum.
* **E:** routing is sound (Lemma I) and total (Lemma J); an exact launch-pair tie is an
  exact polynomial equality handled by the joint M2 continuation (Lemma K).

Program sorries (from `--sorries`), each named for what it stands for:

* `bounded_flight_time_on_a_launch_box` (J3, the m0 confinement input; makes the crossing
  set compact, so `delta = min |I'| > 0`).
* `analytic_flow_and_implicit_function_theorem` (J2; the analytic flow and IFT).
* `the_m2_gate_is_sufficient` (J4; the M2 gate admits, note 107 mechanics, not read).
* `next_launch_pair_is_the_s2_all_time_conclusion` (the all-time pair identity; the open
  core of S2, not an H dependency).

Not shown and not claimed:

* Uniformity over a **family** of starts beyond the finite window (the old D2/D3). Lemma H
  is stated for a fixed finite level list on one bounded leg; the all-time version is the
  named `next_launch_pair_...` sorry.
* Effectivity of "`S` is not in `B`" for the whole future: needs a validated lower bound on
  `|I'|` at every future crossing (old D3). On a bounded leg Lemma H gives it (the `delta`).
* That the repo's hysteresis rule is a threshold rule of the stated kind (J6/`s2-hysteresis`
  section 3; the label-free envelope does not need it).

## 10. The all-time input, and the H interface

The residual r18 is not closed, only reduced: the pair at the next outward crossing after
the **whole** compact phase is the conclusion of S2 (the infinite compact tail). It is the
single named sorry `next_launch_pair_is_the_s2_all_time_conclusion`, the same open core as
`CORE-c5-s2tail.md` section 6 (`spin_floor_for_all_time` / `NB(d, S1)`). The finite exit
engine of Parts A to F closes one bounded leg; the all-time floor is left to the two
all-time strategies.

**H interface.** This lemma has no H dependency. Where an outside-H S2 claim (for example a
margin that must hold inside the polar band) would need a floor from subtree H, the exact
interface is: `r2-g3-s2-inertia-section` and this leaf supply the label-free envelope and
the bounded-leg exit margin; any statement about the polar band (subtree H, notes 183 and
184) is left to the H fleet and is not used here. No H result rests on this leaf and this
leaf rests on no H result.

## 11. Corrected statement (the finite engine)

> Fix rational masses, `E = -W < 0`, a compact launch box `K`, a bounded leg time `T`
> (J3), and a finite list of section levels `S_1 < ... < S_N`.
>
> 1. Use the label-free continuous envelope `I` (analytic) for the section, and
>    `r_near = min_{i<j} r_ij` (Lipschitz) for the pair identity. A label switch is a
>    relabelling; there are no jump crossings, so (H-jump) is not needed.
> 2. `M I = sum m_i m_j r_ij^2` and `M I >= 3 mm r_near^2`: a level of `I` bounds every
>    gap exactly.
> 3. `I = mu_ij r_ij^2 + mu_k R_k^2` for every labelling: the exit function carries across
>    all pair changes.
> 4. Grazing is the exact rational-polynomial condition `sum m_i x_i . v_i = 0`. After
>    excluding the finitely many bad levels, the exit derivative is bounded below by
>    `delta > 0` on `K` (Lemma H).
> 5. `route` returns M1, or M2 with every tied candidate, or refine; it is sound and total;
>    an exact launch-pair tie is an exact polynomial equality handled by the joint M2
>    continuation.
> 6. The pair at the **next** outward crossing after the whole compact phase is S2's
>    all-time conclusion, and is not decided here.

No program was run for the all-time part. No other file was edited. Nothing was committed.
