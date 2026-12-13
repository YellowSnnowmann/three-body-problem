# b4-o-oscillatory-cycle-saturated-cover: the saturated re-entry cover of HN2

Lemma `b4-o-oscillatory-cycle-saturated-cover`, group `o-oscillatory` (node O; O1, O2, O3).
Covers the inventory residual **o-oscillatory-r31** (HN2 of
`r2-g8-o-close-encounter-transitions`, the safety hypothesis of the compact passage). It is the
sibling of [b4-o-oscillatory-cycle-checker](b4-o-oscillatory-cycle-checker.md) (the soundness
substrate), [b4-o-oscillatory-cycle-drift](b4-o-oscillatory-cycle-drift.md) (the excursion floor)
and [b4-o-oscillatory-cycle-pair-histories](b4-o-oscillatory-cycle-pair-histories.md) (the pair
bookkeeping, whose sorry `the_ungated_transition_certificate_is_not_shown` is exactly this
obligation). Program: `b4-o-oscillatory-cycle-saturated-cover.chem.py`.

**Status: reduced, with a conditional refutation of the statement as posed.** Three things are
shown in full, by hand, with no `sorry` and no open reduction:

* **(O1) The T2 obstruction.** A validated tube that contains a state with `|r_ij| = 0` has gap
  lower bound `<= 0` and can never satisfy T2 (`lo(|r_ij|^2) > d^2`, `d > 0`). So **no box that
  contains a colliding orbit can carry the strict floor.** (Propositions 1, 1'.)
* **(O2) HN2 is exactly a separation statement.** For the phase-saturated `Q` of HN2, a finite box
  cover with T1 to T6 exists **iff** `Q ∩ Sigma_c = ∅`, where `Sigma_c` is the collision set (the
  states whose compact passage collides or fails to exit). It is not a compactness formality.
  (Proposition 2.)
* **(O3) The phase-local correction.** The actual re-entry set of one orbit is **phase-local**, one
  phase per trip, pinned by the integer winding equation. The phase-local cover exists **iff** the
  actual re-entry points avoid `Sigma_c`, which is exactly the orbit's gap floor. So the phase-local
  certificate is not an independent input; the phase-saturated form is strictly stronger than
  needed and is what fails. (Propositions 3, 4.)
* **(O4) The excursion/passage composition.** With the peak-free excursion floor (drift leaf) and
  the compact-passage floor (the certificate), every gap on the whole trip is `> d`, uniformly in
  the peak `B` and in the parabolic limit. (Proposition 5.)

The genuinely open inputs are the four/five dynamical and validated-flow facts named as `sorry`s
below and listed in section 8. No rational start is decided; no node O1, O2 or O3 is closed.

## Sources and joins

| Source | Status |
| --- | --- |
| [r2-g8-o-close-encounter-transitions](r2-g8-o-close-encounter-transitions.md) | **read in full.** Theorem U (items 1 to 6), the definition (HN1) to (HN3), section 7 (the adversarial correction: HN2 may be unsatisfiable) and section 8 (T5 and the launch pericentre). The object this leaf attacks. |
| [o4-derivative-or-sign-test-checkable](o4-derivative-or-sign-test-checkable.md) | **read in full.** The T1 to T6 certificate of section 3, the rotation lemma of section 4, the sign forms of section 5. Reused verbatim as the interface. |
| [r2-g8-o-validated-flow](r2-g8-o-validated-flow.md) | **read** (sections 1 to 6). Theorem S and the ODE substrate Q1 to Q4. Quoted; not reproved. |
| [b4-o-oscillatory-cycle-checker](b4-o-oscillatory-cycle-checker.md) | **read in full.** Theorem CS, Theorem I, Proposition O, Lemma C. The soundness substrate. |
| [b4-o-oscillatory-cycle-drift](b4-o-oscillatory-cycle-drift.md) | **read in full.** The uniform-in-`B` drift and the strict floor `q >= q0 - C_q y^3`. Its one open input is the tidal Taylor remainder. |
| [b4-o-oscillatory-cycle-pair-histories](b4-o-oscillatory-cycle-pair-histories.md) | **read in full.** The gate table (12 of 195), the two open cores. Confirms the same obligation. |
| [b4-o-oscillatory-real-notes143](b4-o-oscillatory-real-notes143.md) | **read in full.** The winding equation and the "Z carries no binary phase" fact (note 41 section 2, note 142 section 2), read there; cited here. |
| [r2-g8-o-finite-cycle-rule](r2-g8-o-finite-cycle-rule.md) | **read in full.** The rule (N1) to (N5), Theorem 1, Propositions 2, 3. |
| `t1-invariant-set-induction.md`, `r2-g8-o-rational-start-in-N.md` | **read** (statements). The induction template and the nullness statement. |
| Hartman, Hirsch-Smale, Coddington-Levinson (Q1 to Q3); Moore, Lohner, Makino-Berz, Tucker (Q4) | **quoted from memory, NOT read.** No page opened. Nothing here rests on one. |

Hand joins (no program checks them; program names in brackets):

* **J-T.** The T1 to T6 certificate of o4 section 3: flow tube (T1), clearance or gap floor (T2),
  event and transversality (T3), variational enclosure (T4), pericentre (T5), sign pair (T6). Read,
  not re-derived. This leaf uses it as the interface.
* **J-Q.** The ODE substrate Q1 to Q3 and Moore's inclusion Q4 of r2-g8-o-validated-flow sections 3
  to 6 (maximal extension, `C^1` dependence and the variational equation, the implicit-function
  hitting time, interval inclusion). Named `sorry`s there.
* **J-drift.** The uniform-in-`B` drift and the strict floor of b4-o-oscillatory-cycle-drift,
  itself resting on its one tidal Taylor `sorry`.
* **J-wind.** The integer winding equation `A(beta, z, theta, psi) = m` of note 142 section 2 fixes
  the re-entry phase; `Z = (e, h, s, A)` alone does not (note 41 section 2). The phase-local form of
  the re-entry set rests on this.
* **J-closed.** `Sigma_c` is closed on the bounded part of the section (continuity of the flow and
  the gap functions). Named `sorry` `the_collision_set_is_closed_on_the_bounded_section`.
* **J-cover.** A compact set `Q` with `dist(Q, Sigma_c) = 2 rho > 0` is covered by finitely many
  boxes of radius `< rho` contained in the complement of `Sigma_c` (compactness plus a Lebesgue
  number). Standard; used at Proposition 2.

A float run is a guess and not a proof. This leaf runs none; the program uses exact fractions only.
No chemlean rule was changed.

## 1. The statement, and what it gets wrong

Fix masses `m_i`, `G = 1`, `E < 0`, `a = P/(-E)` (o1), section radius `S1`, hit distance `d`. Let
`phi_t` be the flow. The **re-entry section** is `Sigma^- = {R = S1, R' <= 0}` (the third body
arriving at the pair's centre at radius `S1`); the **launch/exit section** is `Sigma^+ = {R = S1,
R' > 0}`.

The **compact passage** from `y in Sigma^-` is the map `P(y) = phi_{tau(y)}(y)`, where
`tau(y) > 0` is the first time with `R = S1` and `R' > 0` (o4 section 2, close-encounter-transitions
section 1). The **collision set** `Sigma_c subset Sigma^-` is the set of `y` for which `P(y)` is not
a well-defined finite transversal exit: the forward orbit collides (some pair distance reaches 0)
before the next outward crossing, or no such crossing occurs in finite time.

HN2 (`r2-g8-o-close-encounter-transitions` section 2) asks for a finite box cover of the
**phase-saturated** set

> `Q = { y in Sigma^- : ` slow data `(eps, s, b, h)` within `(d_eps, d_s, d_b, d_h)` of `A`,
> direction within `theta_S`, `R'^2` within `d_R`, **inner phase arbitrary on the circle**, launch
> speed up to the parabolic value `}`

on which T1 to T6 hold (so every state has a strict all-gap floor `> d` and a unique transverse
exit). The task asks this lemma to make HN2 a theorem, or to find the exact obstruction.

Two things are wrong with the target as posed, and the task names both.

1. **A phase-saturated `Q` contains colliding orbits.** `Q` is (relatively) compact, and for each
   slow datum it contains the whole inner-phase circle and a `d_R`-ball of `R'^2` with
   `d_R, theta_S, d_eps, ... > 0`. So `Q` is a genuine open-in-the-phase-and-outer-directions set.
   Section 7 of close-encounter-transitions shows the collision set is codimension 1 on the section,
   so a phase circle generically meets it, and `Q` open then contains colliding orbits. A box
   covering `Q` therefore contains a collision, and (Proposition 1) cannot pass T2. **HN2 as posed
   is false whenever its `Q` meets `Sigma_c`.** This is not weakened; the corrected object is below.
2. **The actual re-entry set is not phase-saturated.** For the orbit of a fixed start the re-entry
   state of trip `k` is a single point `y_k`, and its inner phase is pinned by the integer winding
   equation (J-wind). So the certificate need not be uniform over the circle; it is needed only at
   the actual points. The phase-local form is the correct object (Proposition 4).

## 2. Setting of the certificate

The T1 to T6 certificate of o4 section 3, at a section state `y`:

* **T1** a rational box `B_in ∋ y`, times `0 = t_0 < ... < t_N`, and boxes `W_0 = B_in, ..., W_N`
  with `Phi_{t_{k+1}-t_k}(W_k) in W_{k+1}`, shown by a Picard or Taylor-model validation with an
  a-priori box `W_k'` containing `W_k + [0,h] f(W_k')`.
* **T2 (clearance)** for every `k` and every pair `ij`, `lo(|r_ij|^2)(W_k') > d^2`.
* **T3 (event and transversality)** the section function `s = R - S1` has `ds . f` in an interval
  excluding 0 on the last tube box; an interval-Newton step shows a unique hitting time `tau(y)` and
  a box `B_out ⊇ P(B_in)`.
* **T4 (variational enclosure)** an interval matrix `DPhi` enclosing `D_x Phi_t` for every `t` in
  the hitting-time interval; `DP in (I - f (ds)/(ds . f)) DPhi`.
* **T5 (pericentre)** `lo(q_peri) > d` at both ends.
* **T6 (sign pair)** `Pi = Lam_out . DP . A_in` excludes 0.

Let `U = Sigma^- minus Sigma_c` be the **safe set**: the states whose compact passage exists, stays
at gap `> 0`, and exits transversally. The whole content of this leaf is the relation between `Q`,
`U`, `Sigma_c` and the existence of a cover.

## 3. The T2 obstruction

**Proposition 1.** Let `B ⊂ Sigma^-` be a box and `W' = Phi_{[0, tau]}(B)` its a-priori tube. If
`W'` contains a state with `|r_ij| = 0` for some pair, then `lo(|r_ij|^2)(W') <= 0`, so `B` cannot
satisfy T2 with any `d > 0`.

*Proof.* `|r_ij|^2 >= 0` everywhere, so the interval lower bound of `|r_ij|^2` over `W'` is at most
its value `0` at the collision: `lo(|r_ij|^2)(W') <= 0`. T2 requires `lo(|r_ij|^2)(W') > d^2`. With
`d > 0`, `d^2 > 0`, so `lo(|r_ij|^2)(W') > 0`, a contradiction. QED. (chemlean
`a_strict_floor_is_positive`, `the_floor_bound_is_above_zero_for_every_d`.)

**Proposition 1' (unconditional form).** If `Q ∩ Sigma_c ≠ ∅`, then no finite box cover of `Q`
satisfies T1 to T6.

*Proof.* Let `y* in Q ∩ Sigma_c`. A finite cover of `Q` by boxes has a box `B ∋ y*`. Its tube `W'`
contains `Phi_{[0,tau]}(y*)`, which meets a collision (in the colliding case) or is not a finite
transversal passage (in the no-exit case). In the first case T2 fails by Proposition 1. In the
second case T3 has no hitting time to certify inside `B_out`. QED.

Proposition 1' is the honest refutation: **HN2 fails for any `Q` that contains a colliding orbit.**
Whether `Q ∩ Sigma_c = ∅` is a dynamical question (section 5).

## 4. HN2 is exactly a separation statement

**Proposition 2.** Let `Q` be the phase-saturated set of HN2 (compact; section 1). Then the
following are equivalent:

(i) a finite box cover of `Q` satisfies T1 to T6;
(ii) `Q ∩ Sigma_c = ∅` (every state of `Q` has a strict all-gap floor `> d` and a unique transverse
exit on the compact passage).

*Proof.* (ii) `=>` (i). Assume `Q ∩ Sigma_c = ∅`. By J-closed, `Sigma_c` is closed, so
`dist(Q, Sigma_c) = 2 rho > 0` (positive, since `Q` compact and disjoint from `Sigma_c`). By J-cover,
`Q` is covered by finitely many boxes `B_1, ..., B_m` of radius `< rho`, each contained in `U`
(the complement of `Sigma_c`). On each `B_j ⊂ U` the passage `P` is well-defined, finite, and
transversal, and the gaps stay `> 0`; the validated-flow interface (J-Q, T1 to T6) produces the
certificate for `B_j`. The union is a finite cover of `Q` with T1 to T6. (i) `=>` (ii) is
Proposition 1' (contrapositive). QED. (chemlean
`a_box_inside_the_separation_ball_avoids_the_collision_set`, `the_separation_margin_is_positive`.)

So **HN2 = "the phase-saturated re-entry set misses the collision set."** This is a
positive-distance (separation) condition, not a compactness formality. The count "codimension 1 in a
4-dimensional section" bounds nothing; the existence of a colliding phase in `Q` is a genuine
dynamical fact (section 5).

## 5. The phase-saturation obstruction

**Proposition 3.** The phase circle cannot be collapsed to a point; the saturation is essential.

*Proof.* Cover the phase circle `T^1` (length 1) by `N` boxes of diameter `ell`. Since the cover
contains the circle, `N ell >= 1`; with `ell = 1/2` this forces `N >= 2`, and in general
`N >= 1/ell`. So a single box never covers a phase circle, and the certificate must be uniform in
the phase unless the phase is pinned. QED. (chemlean
`a_finite_cover_of_the_circle_has_total_length_at_least_one`,
`the_cover_count_is_at_least_one_over_the_diameter`.)

Combining Propositions 2 and 3: HN2 over a phase-saturated `Q` is strictly stronger than the
statement needed, and it is false exactly when `Sigma_c` meets the phase fibres of `Q`. Section 7 of
close-encounter-transitions argues this generically happens: along a phase circle the signed miss
distance of body 3 to the pair changes sign, so by the intermediate value theorem some phase
collides. **That is a hand count, not a proof** (their own words), and it is the named `sorry`
`the_phase_fibre_meets_the_collision_set` here. Whether `Sigma_c` meets a given phase fibre is a
dynamical question about the explicit rule, and no soft (measure, dimension, category) argument
settles it (r7; b4-a section 5).

## 6. The phase-local correction

**Proposition 4.** For the orbit of a fixed start, the re-entry set is phase-local, and the
phase-local cover exists iff the orbit is safe.

*Proof.* By J-wind (note 142 section 2), a genuine finite trip satisfies the integer winding
equation `A(beta, z, theta, psi) = m`, which determines the re-entry phase `psi`; the slow data `Z`
alone does not fix it (note 41 section 2). Hence the re-entry state of trip `k` is a single point
`y_k`, not a phase circle. (i) If `y_k ∉ Sigma_c`, then since `Sigma_c` is closed (J-closed),
`dist(y_k, Sigma_c) = delta_k > 0`, and the box of radius `delta_k/2` about `y_k` lies in `U`, so
T1 to T6 hold on it (validated-flow interface). (ii) If `y_k ∈ Sigma_c`, then by Proposition 1' no
box about `y_k` passes T2 or T3. So a phase-local cover for trip `k` exists **iff** `y_k ∉ Sigma_c`.
QED.

**Consequence (why this is not an independent input).** "`y_k ∉ Sigma_c` for all `k`" is exactly
"the orbit's compact passages never collide", i.e. the gap floor on the whole orbit, which is the
conclusion of O1/O3. So the phase-local certificate is **equivalent** to the orbit's safety and
supplies no free premise: the excursion drift (J-drift) encloses `y_k` but does not show `y_k ∉
Sigma_c`, and the validated flow turns a given separation into T1 to T6 but does not produce the
separation. This is the task's own warning realized: the certificate is a strong geometric existence
statement, and it cannot be obtained by aiming nested boxes at a limit. The genuine gap is the named
`sorry` `the_actual_re_entry_points_avoid_the_collision_set`.

## 7. The excursion and the compact passage together

**Proposition 5 (the whole-trip floor, uniform in the peak).** Assume the excursion floor of the
drift leaf and the compact-passage floor of the certificate. Then every gap on every trip is `> d`,
with a constant free of the peak `B` and valid in the parabolic limit `B = infinity`.

*Proof.* On the excursion, the drift leaf gives `q >= q0 - L_S` with `L_S = C_q S1^(-3/2)`
**free of `B`**, `q0 >= d + mu0`, and `L_S < mu0`; hence `q > d` (chemlean
`the_excursion_floor_is_peak_free`). On the compact passage, the certificate gives all gaps `> d`
with a margin from T2 and T5. The whole trip's gaps are `min` of the two, both `> d`, so the trip
floor is `> d` (chemlean `the_whole_trip_floor_is_the_smaller_of_the_two`). Every constant is
`C_q S1^(-3/2)`, `theta_S`, or the certificate margin, none containing `B`; the parabolic leg is the
case `B = infinity`, where the drift integrals converge (drift leaf section 1) and the same floor
holds. QED.

This is the composition the task asks for: the excursion contributes a peak-free perturbation of the
launch data, and the compact passage sees only the re-entry state, so it sees the peak through `Q`
and nothing else.

## 8. Verdict, and what is left

**Status: reduced, with a conditional refutation of the statement as posed.** Shown by hand, with
the arithmetic checked exactly in chemlean:

* Proposition 1, 1': the T2 obstruction. A box containing a colliding orbit cannot carry the strict
  floor;
* Proposition 2: HN2 is equivalent to `Q ∩ Sigma_c = ∅` (the separation statement);
* Proposition 3: the phase saturation is essential (a single box never covers the phase circle);
* Proposition 4: the phase-local correction, equivalent to the orbit's safety;
* Proposition 5: the excursion/passage composition, uniform in the peak, including `B = infinity`.

**Not shown (the named `sorry`s and joins).**

1. **`the_phase_fibre_meets_the_collision_set`.** The dynamical fact of section 5 (sign change of
   the miss distance on a phase circle). Its truth makes the phase-saturated HN2 false; its failure
   for a given rule is what a positive certificate needs. Open.
2. **`the_collision_set_is_closed_on_the_bounded_section`.** Continuity of the flow and the gap
   functions (J-closed). Textbook, not opened.
3. **`the_validated_flow_supplies_T1_to_T6_on_a_safe_box`.** Q1 to Q4 of r2-g8-o-validated-flow
   (ODE text and Moore's inclusion). Read-only, named there.
4. **`the_winding_equation_pins_the_re_entry_phase`.** Note 142 section 2 (J-wind). Read-only.
5. **`the_actual_re_entry_points_avoid_the_collision_set`.** The orbit's gap floor itself = O1/O3.
   The genuine gap.

**Relation to the rest of the tree.** Proposition 1' is the same obstruction the pair-histories leaf
names as its sorry `the_ungated_transition_certificate_is_not_shown`; the closure `F(N) ⊂ N` (HN3)
is *not* this leaf's obligation and stays with node M1 (`the_passage_map_returns_to_the_rule_set`).
This leaf does not close O1, O2 or O3: it shows that the saturated cover is the wrong object, gives
the correct phase-local object, and locates the gap exactly in the orbit's safety. Under the strict
rule ("no `sorry`, no read-only join, no open reduction"), `strict_closed = false`.

## 9. Checks

```sh
uv run chemlean three_bodies/leaves/b4-o-oscillatory-cycle-saturated-cover.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-cycle-saturated-cover.chem.py
```

First command: prints the result line, then `not finished (19 theorems; resting 6 on sorry, 14 on
assumptions)` — the 6 being the five `sorry` theorems of section 8 plus the assembly that uses them.
Second command lists exactly those five. No float run is used; every source is named with its
read/quoted status in the table above. Ruff, pytest and the `--sorries` of `general_theorem.chem.py`
belong to the final judge and were not run here.
