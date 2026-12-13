# b4-o-oscillatory-b6-hn2-compact-certificate: deciding HN2 of the O3 passage

Lemma `b4-o-oscillatory-b6-hn2-compact-certificate`, group `o-oscillatory` (node O; O1, O2, O3).
Covers the inventory residual **o-oscillatory-r31** (HN2 of `r2-g8-o-close-encounter-transitions`,
the safety hypothesis of the compact passage). Program:
`b4-o-oscillatory-b6-hn2-compact-certificate.chem.py`.

**Status: reduced.** HN2 is not decided either way here, and the FIRST decision of this leaf
("refuted") is corrected: HN2 as posed is false **exactly when** its phase-saturated set `Q` meets
the collision set (`Q ∩ Sigma_c ≠ ∅`), which is a dynamical fact about the explicit rule and is
**not** established by the deep-encounter heuristic. What is new and rigorous in this revision:

* **A positive route to HN2 (new).** The only gap identity that is exact for the real field, the
  triangle inequality `|x3 - xi| >= R - c|q|`, turns the clearance of the two outer gaps into the
  **width** `R - c|q|`. If the certified flow gives `R >= rho`, `|q| <= Qb` with `rho - c Qb > d`,
  and the inner gap `|q| >= q_lo > d`, on a finite box cover of `Q`, and the passage exits (J-exit),
  then HN2 **holds**; the outer-gap argument never mentions `Sigma_c`. The inner-gap floor is a
  separate premise: J-drift supplies it on the excursion (`R >= S1`) only, not on the compact
  passage (item I1 below).
* **A precise, rigorous failure locus for the outer gaps (new).** An **outer** collision (body 3
  with body 1 or 2) forces the width to vanish: `R <= c|q| <= c Qb` at the collision instant. So
  every HN2 failure realised by an outer collision is a *deep* passage that drives body 3 inside
  the pair band; outside that band no outer collision occurs. The converse direction for the
  **inner** gap (an inner collision) and for a **non-exit** is not reached by this argument and
  needs I1 and J-exit (section 4, remark).
* **A correction.** The first decision's "the phase fibre is forced to collide (winding)" and
  "no finite phase-sliced partition" claims are downgraded: the winding join is unproved and the
  finiteness claim is false in general (section 5).

The residual of the lemma is now an **explicit finite computation on the rule** (`min_Q (R - c|q|)`
from the same validated flow the certificate uses) **in the forward direction only**, plus the deep
dynamical join J-cross and the open inner-gap and non-exit cases of the converse; the interface
`sorries` (J-Q, J-exit, J-closed, T3/T6 genericity, J-wind, O1/O3) are unchanged.
`strict_closed = false`; no node O1, O2 or O3 is closed.

## Sources, and what was read

| Source | Status |
| --- | --- |
| [r2-g8-o-close-encounter-transitions](r2-g8-o-close-encounter-transitions.md) | **read in full.** (HN1) to (HN3), Theorem U, section 7 (the codimension-1 correction: HN2 may be unsatisfiable) and section 8. The object this leaf decides. |
| [b4-o-oscillatory-cycle-saturated-cover](b4-o-oscillatory-cycle-saturated-cover.md) | **read in full.** Propositions 1 to 5. The first reduction; this leaf keeps it and adds the width split. |
| [o4-derivative-or-sign-test-checkable](o4-derivative-or-sign-test-checkable.md) | **read in full.** The T1 to T6 certificate of section 3. Reused as the interface. |
| `b4-o-oscillatory-b6-hn2-compact-certificate.md` (first decision of this leaf) | **read in full.** Theorems A to F. Superseded where section 5 says so. |
| [b4-o-oscillatory-cycle-drift](b4-o-oscillatory-cycle-drift.md) | **read in full.** The uniform-in-`B` drift, the strict floor `q >= q0 - C_q S1^(-3/2)`, and the far-gap ordering `\|x3 - xi\| >= R - r` on the excursion. Supplies J-drift and J-wide. |
| [r2-g8-o-validated-flow](r2-g8-o-validated-flow.md) | **read** (sections 1, 2, 9; headings of 3 to 6). Theorem S and the ODE substrate Q1 to Q4. Quoted, not reproved. |
| `LEAF_B.md` (node O, "D to Q", "B to the encounter problems"), `CONTINUE.md`, `leaves/README.md` | **read.** The tree, the status words, the residual index. |
| `notes/142`, `notes/143`, `notes/41` | **quoted through the sibling leaves above, not opened.** Nothing here rests on their wording. |
| Hartman, Hirsch-Smale, Coddington-Levinson (Q1 to Q3); Moore, Lohner, Tucker (Q4) | **quoted from memory, NOT read.** No page opened. Nothing rests on one. |

Joins made by reading (no program checks them; program names in brackets):

* **J-T.** The T1 to T6 certificate of o4 section 3: flow tube (T1), clearance (T2), event and
  transversality (T3), variational enclosure (T4), pericentre (T5), sign pair (T6).
  (`the_validated_flow_supplies_T1_to_T6_on_a_safe_box`, `the_generic_exit_and_sign_pair_hold`.)
* **J-Q.** The ODE substrate Q1 to Q3 and Moore's inclusion Q4 (or Theorem S) of
  r2-g8-o-validated-flow. Read-only, named there.
* **J-drift.** The uniform-in-`B` drift and the strict floor of b4-o-oscillatory-cycle-drift,
  itself resting on its tidal Taylor `sorry`. Supplies the inner floor `q >= q0 - L_S` (item I1)
  **on the excursion** (`R >= S1`), which is the leg the drift leaf proves; the compact passage
  (`R <= S1`) is not reached by it.
* **J-wide.** The far-gap order `|x3 - xi| >= R - r`, `r < 2 a_hi`, on the excursion
  (drift leaf section 6; s1-far-gaps part (a)). Made exact here as `c = max(m1, m2)/kappa < 1`
  (R1): the per-gap coefficient of `|q|` is `m_other/kappa`, and the width uses the larger of the
  two, as in s1-far-gaps part (a).
* **J-exit.** `R` bounded below and `C^2` has a turning point and returns to `R = S1`: the exit
  exists. Named `sorry` `the_passage_exits_while_the_width_stays_positive`.
* **J-cross / J-sign.** The deep join (section 5): a third body whose pericentre is inside the
  body-1 ellipse crosses it, so a phase collides; and the general sign change of the miss on the
  phase circle. Named `the_pair_ellipse_is_met_by_a_deep_third_body`,
  `the_miss_distance_changes_sign_on_the_phase_circle`.
* **J-wind.** The integer winding equation `A(beta, z, theta, psi) = m` (note 142 section 2) fixes
  the re-entry phase; `Z` alone does not (note 41 section 2). Read-only.
* **J-closed.** `Sigma_c` is closed on the bounded part of the section. Named `sorry`.
* **J-part.** A finite partition of a set is a cover, so a point of the set lies in some piece.

A float run is a guess and not a proof. This leaf runs none; the program uses exact fractions only.
No chemlean rule was changed, and nothing rests on an unopened page.

## 1. What HN2 asks, and the two decisions

Fix masses `m_i`, `G = 1`, energy `E < 0`, section radius `S1`, hit distance `d > 0`. Let `phi_t`
be the flow, `Y` the pair centre, `R = |x3 - Y|`, `q = x1 - x2`, `|q|` the pair gap. The
**re-entry section** is `Sigma^- = {R = S1, R' <= 0}`, the **exit section** `Sigma^+ = {R = S1,
R' > 0}`, and the **compact passage** from `y in Sigma^-` is `P(y) = phi_{tau(y)}(y)`, `tau(y)` the
first time with `R = S1, R' > 0`.

HN2 (r2-g8 section 2) asks for a finite box cover of the **phase-saturated** set `Q = {y in
Sigma^- : slow data within `(d_eps, d_s, d_b, d_h)` of the rule set `A`; direction within
`theta_S`; `R'^2` within `d_R`; **inner phase arbitrary on the whole circle**; launch speed up to
and including the parabolic value}`, with T1 to T6 on every box. To **decide** HN2 is to decide
whether that finite cover exists, and if not, what replaces it.

The **collision set** `Sigma_c ⊂ Sigma^-` is the set of `y` whose passage collides (a pair distance
reaches 0) or fails to exit in finite time; the **safe set** `U = Sigma^- minus Sigma_c`.

*Numbering.* The task says "T1 to T5"; the certificate of o4 is T1 to T6, the sixth the sign pair.
The obstruction below is **T2, the clearance floor**, present under either numbering.

**Two decisions.** The first decision of this leaf reduced HN2 to the separation `Q ∩ Sigma_c = ∅`
(section 2) and argued the deep encounters force a collision. That reduction is kept and is exact;
the second decision here splits the clearance into a **wide** part that is decided rigorously and a
**deep** part that is not.

## 2. The obstruction that is unconditional: T2, and the separation theorem

**Theorem A (unconditional).** Let `B` be any certified piece on `Sigma^-` and `W'` its a-priori
tube. If `W'` contains a state with `|r_ij| = 0`, then `lo(|r_ij|^2)(W') <= 0 < d^2`, so `B` cannot
satisfy T2, at any `d > 0`.

*Proof.* `|r_ij|^2 >= 0` everywhere, so its lower bound over `W'` is at most the value `0` at the
collision. T2 needs `lo > d^2 > 0`. QED. (chemlean `a_strict_floor_is_positive`,
`the_floor_bound_is_above_zero_for_every_d`,
`a_piece_with_a_colliding_state_fails_the_strict_floor`.)

**Corollary A'.** If `Q ∩ Sigma_c ≠ ∅`, no finite box cover of `Q` satisfies T1 to T6.

*Proof.* A finite cover of `Q` has a box `B ∋ y*` for any `y* in Q ∩ Sigma_c`. Its tube `W'`
contains `phi_{[0,tau]}(y*)`, which meets a collision (colliding case) or is not a finite
transversal passage (no-exit case). First case: T2 fails by Theorem A. Second: T3 has no hitting
time. QED.

**Theorem B.** A finite box cover of the saturated `Q` satisfies T1 to T6 **iff**
`Q ∩ Sigma_c = ∅`, modulo J-closed and J-cover.

*Proof.* `<=`: `Sigma_c` is closed (J-closed), so `dist(Q, Sigma_c) = 2 rho > 0`; by J-cover `Q` is
covered by finitely many boxes inside `U`, and the validated-flow interface (J-Q, T1 to T6) gives
the certificate. `=>`: Corollary A'. QED. (chemlean
`a_box_inside_the_separation_ball_avoids_the_collision_set`, `the_separation_margin_is_positive`,
`HN2_is_exactly_the_separation_of_Q_from_the_collision_set`.)

So HN2 is a positive-distance **separation** statement, not a compactness formality. Everything
below is about deciding that separation.

## 3. The width test, and the wide route (new, rigorous)

The one identity that is exact for the real three-body field is the triangle inequality in the
pair frame. Since `Y = (m1 x1 + m2 x2)/kappa` (`kappa = m1 + m2`),

    x1 - Y = (m2/kappa) q,   x2 - Y = -(m1/kappa) q,   q = x1 - x2,

so, with `c := max(m1, m2)/kappa < 1`,

    |x3 - x1| >= R - (m2/kappa)|q| >= R - c |q|,   |x3 - x2| >= R - c |q|.        (W)

This is (W), the **width identity**. The outer gaps are the outer distance `R` minus the pair size.
Define the **width** `w := R - c|q|`; it is a lower bound for both outer gaps and is a strict lower
bound **exactly when** body 3 lies outside the pair band `{|x| <= c|q|}`.

**Theorem W1.** With `R >= rho` and `|q| <= Qb` and `c > 0`, every outer gap is `>= rho - c Qb`.
If in addition `rho - c Qb > d > 0`, then every outer gap is `> d`. (chemlean
`the_triangle_gives_the_outer_gap_floor`, `the_wide_passage_keeps_every_gap_above_d`.)

**Theorem W2 (the wide route).** Suppose a finite box cover of `Q` carries a validated flow that
certifies `R >= rho` and `|q| <= Qb` on every tube, with `rho - c Qb > d`, and suppose the inner
pair gap satisfies `|q| >= q_lo > d` on every tube (a passage-level inner floor; only its excursion
case is read, item I1 below). Then the exit exists (J-exit), every gap is `> d`, and
`Q ∩ Sigma_c = ∅`. Hence, with the generic exit and sign pair (T3, T6),
**HN2 holds and needs no collision-set analysis at all.**

*Proof.* Theorem W1 gives the two outer gaps `> d`; the stated inner-floor premise gives the inner
gap `> d`; so no pair can reach distance 0, the field is smooth on each tube, and the validated
flow is a chain of boxes. The exit exists by J-exit (a smooth `R` bounded below in `[rho, S1]` has
a turning point and recrosses `R = S1`). So `Q ∩ Sigma_c = ∅`, and Theorem B gives HN2. QED.
(chemlean `HN2_holds_when_the_passage_stays_wide`.)

**Item I1 (inner clearance, read on the excursion only).** On the exterior leg (`R >= S1`) the
drift leaf gives `|q| >= q(t) >= q0 - C_q S1^(-3/2) = d + delta`, with
`delta := mu0 - C_q S1^(-3/2) > 0` and no `B` in any constant (J-drift). So on the **excursion**
`q_lo = d + delta > d`. The same floor is **not** established on the compact passage (`R <= S1`),
where body 3 can come close; W2 therefore carries a passage-level inner floor as an explicit
premise and does not claim I1 supplies it there. (chemlean `the_inner_gap_floor_is_the_launch_data`
is the scalar step `qa >= q_lo > d`.)

**The excursion is automatically wide (read).** On the excursion `R >= S1 >= 14 a_hi` and
`|q| < 2 a_hi` (drift leaf sections 1, 6), so `w >= S1 - 2 a_hi >= 12 a_hi > 0`. So the whole
**excursion** never collides; HN2's obstruction lives **entirely in the compact passage**, where
`R` may drop below `S1`. This is what makes "deep" the right word: it is a property of the passage,
not of the trip.

## 4. The deep locus (new, rigorous necessary form for outer collisions)

**Theorem D1.** If an outer gap is 0 at some time (a collision of body 3 with body 1 or 2), then by
(W), `R - c|q| <= 0`, i.e. `R <= c|q| <= c Qb` at the collision instant. (chemlean
`a_collision_forces_the_width_to_vanish`, `the_obstruction_lives_inside_the_pair_band`.)

**Theorem D2 (the failure locus, outer collisions).** If `Q ∩ Sigma_c ≠ ∅` (Corollary A') and the
failure is realised by an **outer** collision (body 3 with body 1 or 2), then that colliding state
of `Q` has `R <= c Qb` at its collision: the third body has entered the **pair band**
`{|x - Y| <= c Qb}`, and the width `w = R - c|q|` has changed sign.

*Proof.* Corollary A' gives a colliding `y* in Q`; D1 gives `R(y*) <= c|q| <= c Qb` at the
collision. QED. (chemlean `HN2_can_only_fail_on_a_deep_passage`,
`the_deep_encounter_is_the_only_obstruction`.)

**Remark (the cases D1 does not reach).** `Sigma_c` also contains the states whose passage has an
**inner** collision (`|q| -> 0`) or **fails to exit** in finite time. D1 says nothing about those:
an inner collision leaves `R - c|q| -> R`, which need not be `<= d`, and a non-exit need not have
`R <= c Qb`. In fact the implication "HN2 fails implies `m_Q <= d`" is **false in general**: if the
pair collapses while body 3 stays outside the band with `R - c|q| > d`, then `m_Q > d` and HN2
still fails on the inner gap. So the converse needs more than D2: (I1) to rule out the inner
collision and (J-exit) to rule out the non-exit on the compact passage, and even (I1) as read
(J-drift) is proved on the **excursion** (`R >= S1`), not on the compact
passage (`R <= S1`). The forward outer step of W2 is unaffected: `m_Q > d` alone gives the two
outer gaps `> d` by the scalar `R - c|q|` computation, and HN2 additionally takes the
passage-level inner floor and the exit as premises. So W2 and D2 **localise** the outer-gap part
of HN2, but the reduction "`m_Q` decides the clearance" is proved only in the forward direction
here. Precisely, the exact
converse is a **trichotomy**: a failure of HN2 is (i) an outer collision, localised by D2 to
`R <= c Qb`; (ii) an inner (1,2) collision (`|q| -> 0`), which D2 does not reach and which the
excursion floor does not exclude on the compact passage; or (iii) a non-exit, which D2 also does
not reach. Only case (i) is settled here.

The clearance half of HN2 is decided, **in the wide regime**, by the single continuous quantity

    m_Q := min over the passage of every y in Q of ( R(y) - c |q|(y) ),

which the validated flow already encloses: if `m_Q > d`, together with a passage-level inner floor
`|q| > d` and the exit, then HN2 holds (W2). If `m_Q <= d` the width
drops to the hit distance and the outer-gap clearance is open (section 5); whether the third body
then actually enters the pair band, and whether an inner collision or a non-exit can also fail HN2
there, is the deep question. So the **outer-gap** part of the decision reduces to **one interval
computation on the rule's explicit data** — a finite, closed-form, interval-evaluable obligation,
exactly the shape Strategy B asks for. What is *not* reduced is the deep question: `m_Q <= d` does
not by itself produce a collision (near misses are not collisions), and that is the genuine
residue. Nor does `m_Q > d` supply the inner floor on the compact passage; that is a second,
separate residue.

## 5. The deep-encounter join, and corrections to the first decision

In the deep band the third body's outer pericentre `Rstar` drops below the inner edge of the band
traced by body 1, `Rstar < c q0` (with `q0 = a(1-e)` the pair pericentre). The arithmetic part is
a theorem: `q0 <= Q0` gives `Rstar < c Q0`, so the third body reaches inside the body-1 **ellipse**
`E_1 = {c q(t)}` (chemlean `the_deep_pericentre_reaches_inside_the_body_one_ellipse`). The
genuinely dynamical step is the crossing:

**Join J-cross (the deep join, named `sorry`).** A third body whose pericentre is inside the body-1
ellipse `E_1` crosses `E_1` transversally, and during the (slowly moving) encounter the signed miss
distance of body 1 relative to body 3 changes sign, so some phase of the inner-phase circle
collides. In the frozen-pair limit the third body follows a fixed curve in the field of the two
moving pair-masses; the curve and `E_1` are two plane curves crossing transversally, and body 1
sweeps `E_1` as the phase varies; continuity of the passage in the phase then gives a phase with a
collision (`the_pair_ellipse_is_met_by_a_deep_third_body`,
`the_miss_distance_changes_sign_on_the_phase_circle`).

J-cross is the honest residue. It is exactly the sign-change argument of r2-g8 section 7 ("if along
the circle body 3 passes body 1 on one side for some phases and on the other side for others"),
which that section itself calls "a hand count, not a proof either way". It is a genuine three-body
fact (a close-encounter existence question), and no soft argument — measure, dimension, category —
supplies it. (CONTINUE.md records that "exceptional sets of zero measure can contain every rational
point" is false for open sets, so the openness of `Q` proves nothing either.)

**Corrections to the first decision of this leaf.**

1. **"HN2 is refuted" is too strong.** HN2 is false iff `Q ∩ Sigma_c ≠ ∅` (Theorem B, kept), and
   by D2 any failure realised by an outer collision lies in the deep band. But the *existence* of a
   colliding phase in the
   deep band rests on J-cross, which is unproved. Moreover section 3 gives a sufficient regime
   (wide outer gaps, `m_Q > d`, together with a passage-level inner floor and the exit) in which
   HN2 is **provably true**; the inner floor on the compact passage is not yet supplied by
   J-drift, so this is a conditional route, not a decided case. So "HN2 is false" is not a theorem;
   the correct verdict is "reduced: the wide route is sufficient and program-checked, conditional
   on a passage-level inner floor and the exit". (Note the deep band does not even require the
   rule's outer angular momentum `h` to reach 0: the slow-data box is `H`-close to `A`, and whether
   it reaches the deep band is a question about the rule's `h_max`, `a_lo`, `S1`, not computed
   here.)
2. **The first decision's Theorem E ("`pi_psi(Sigma_c)` has empty interior / its complement is a
   finite union of arcs") is not proved and is false in general.** A closed codimension-1 set can
   meet a phase circle in a whole arc (if the fibre lies inside it), and the deep band can make a
   range of slow data collide on a whole arc of phases. The correct statement is only: `pi_psi` of
   a closed set is closed, and if the intersection is transverse it is finite. The "finite
   partition of `Q`" impossibility (first decision's Theorem C) is correct but is exactly the
   contrapositive of Corollary A' (chemlean
   `no_finite_partition_of_the_saturated_set_carries_the_certificate`); it needs no separate proof.
3. **The first decision's Assembly `the_certificate_exists_iff_the_saturated_set_is_safe`** is
   Theorem B, kept. Its two winding `sorries` are replaced by the single sharp J-cross plus the
   general J-sign, and the **outer-collision** part of the deep question is now localised by the
   width computation of sections 3 and 4 rather than left to a threshold comparison of `Rstar`
   with `(m2/kappa)q0`; the inner-collision and non-exit cases remain open.

## 6. The replacement: phase-local, and why a partition of `Q` is impossible

Since a finite partition of `Q` cannot carry the certificate when `Q ∩ Sigma_c ≠ ∅` (Corollary
A' plus J-part), the phase-slicing must **exclude** `Sigma_c`. Two forms.

**Theorem E (phase-arc form, modulo J-closed, J-T).** Fix a slow datum; the fibre is a phase circle.
`pi_psi(Sigma_c)` is closed; its complement is a union of open arcs free of `Sigma_c`; each arc is
covered by boxes inside `U` carrying T1 to T6. If the intersection is transverse, the union is
finite.

**Theorem E' (phase-local form, modulo J-wind, J-T).** For the orbit of a fixed start the re-entry
state of trip `k` is a single point `y_k`, its phase pinned by the winding equation (J-wind). A box
of radius `delta_k/2` about `y_k` lies in `U` iff `y_k ∉ Sigma_c` (J-closed), and then carries T1
to T6 (J-T). So the phase-local family exists **iff** `y_k ∉ Sigma_c` for the finitely many trips
in the itinerary. (chemlean `the_phase_local_family_is_the_correct_replacement`.)

**Consequence (why this is not a free premise).** "`y_k ∉ Sigma_c` for all `k`" is exactly the
orbit's gap floor — the conclusion of O1/O3. So the replacement is **equivalent** to the orbit's
safety and supplies no free input: the drift encloses `y_k` but does not show `y_k ∉ Sigma_c`, and
the validated flow turns a given separation into T1 to T6 but does not produce it. The excluded
phases are the **colliding** ones: those orbits are hits, not returns, and lie outside the O branch
(node F handles hits). The cover-length count (chemlean
`a_finite_cover_of_the_circle_has_total_length_at_least_one`) shows the saturation is essential: a
single box never covers a phase circle.

## 7. Verdict, residual, and relation to the tree

**Decision of HN2.** Not decided in isolation. HN2 **holds** whenever the passage stays wide in
**both** gaps (`m_Q > d` for the outer gaps and a passage-level inner floor `|q| > d`) and the exit
exists (Theorem W2) — a finite interval check on the rule for `R` and `|q|`, no collision analysis.
An outer-collision failure **can only** occur on a deep passage (`R <= c Qb` at the collision,
Theorem D2); the inner-gap collision and the non-exit cases are not settled by D2 (section 4
remark) and stay open, along with the deep join (J-cross: the deep third body crosses the body-1
ellipse). The inner floor on the compact passage is likewise not supplied: J-drift proves it only
on the excursion. The task's literal replacement over a finite partition of `Q` is impossible
(Corollary A'); the correct object is the phase-local family over `Q minus Sigma_c`, which is the
orbit's safety (Theorem E').

**Proved here, program-checked, no `sorry`, no rule changed:** Theorem A (T2 obstruction) and its
scalar strictness; Theorem B (HN2 = separation, modulo J-closed, J-cover); **Theorem W1 (the width
identity and the outer-gap floor)**; **Theorem W2 (the wide route to HN2, conditional on the
passage-level inner floor and J-exit)**; **Theorem D1/D2 (an outer collision forces `R <= c|q|`;
the outer-collision failure locus is the deep band)**; item I1 (inner floor from the launch data,
read, on the excursion); the cover-length count; the deep-pericentre arithmetic.

**Not shown (the named `sorry`s, and the two genuine residues):**
1. `the_pair_ellipse_is_met_by_a_deep_third_body` and
   `the_miss_distance_changes_sign_on_the_phase_circle` — J-cross / J-sign, the dynamical fact,
   unproved (section 5). **This is the deep residue.**
2. The **inner-gap and non-exit cases of the converse** — a passage with `|q| -> 0` or no finite
   exit. They carry no named `sorry` because the leaf does not claim them; they are open. This is
   the second residue: no passage-level inner floor is available on the compact passage.
3. `the_passage_exits_while_the_width_stays_positive` — J-exit, ODE continuity (textbook, not
   opened).
4. `the_generic_exit_and_sign_pair_hold` — T3, T6 genericity.
5. `the_collision_set_is_closed_on_the_bounded_section` — J-closed.
6. `the_validated_flow_supplies_T1_to_T6_on_a_safe_box` — J-Q, Q1 to Q4.
7. `the_winding_equation_pins_the_re_entry_phase` — J-wind, note 142.
8. `the_actual_re_entry_points_avoid_the_collision_set` — the orbit's gap floor, O1/O3.

**Residual carried.** **o-oscillatory-r31 is reduced**, not closed: the outer-gap clearance
decision is now a finite interval computation (`m_Q`) in the forward direction, given a
passage-level inner floor and J-exit, and its deep part needs J-cross; the inner-gap and non-exit
cases of the converse are also still open (section 4 remark), and the passage-level inner floor
that W2 would need is not supplied. O3 stays open; its
remaining content is (a) the orbit's own safety (= the phase-local family, Theorem E'), which is
equivalent to O1, and (b) the closure `F(N) in N` (HN3), which is node M1 or the orbit-level carry
of `m2-band-transfer`. Where an O orbit enters the polar band the dependency is H's
(`s2-transversal-exit-section`, HN3), left to the H fleet as instructed.

**Why it can be parked, precisely.** The exact leaf claim is not reached: (i) the deep outer case
awaits J-cross (a genuine close-encounter existence question, r2-g8 section 7 calls its own version
"a hand count, not a proof either way"); (ii) the inner-gap and non-exit cases of the converse
await a passage-level inner floor and J-exit on `R <= S1`, neither proved nor refuted here; (iii)
the interface `sorries` (J-Q, J-closed, T3/T6, J-wind, O1/O3) are external. None is a scalar step
chemlean could check, and none is discharged by this repair. The forward wide route (W2) and the
outer-collision localisation (D1/D2) are complete and program-checked.

## 8. Checks

```sh
uv run chemlean three_bodies/leaves/b4-o-oscillatory-b6-hn2-compact-certificate.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-b6-hn2-compact-certificate.chem.py
```

First command prints the result banner, then `not finished (27 theorems; resting 13 on
sorry, 18 on assumptions)`. The 13 are the eight `sorry` theorems of section 7 plus five assemblies
that use them. The second lists exactly those eight names. Fourteen theorems rest only on their
assumptions; four more rest on a `sorry` and their assumptions (which is the 18 in the banner). No
theorem rests on a float. Ruff, pytest and the `--sorries` of
`general_theorem.chem.py` belong to the final judge and were not run here. Under the strict rule
("no `sorry`, no read-only join, no open reduction"), `strict_closed = false`, `status = reduced`.
