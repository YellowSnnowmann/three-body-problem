# b4-x-integration-o-node

Group x-integration (cross-node completeness). Node **O** of `LEAF_B.md` (O1, O2, O3).
Kind: cross-node assembly + new-math + source audit. Residuals of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 11 (r71-r80: `o1`; `o2`; `o3`; `o4`; `o6`; `o5`;
`o7`; `o8`; the close-encounter passage; the `r2-g8-o` machinery). Files: this note and
[`b4-x-integration-o-node.chem.py`](b4-x-integration-o-node.chem.py).

**Status: reduced, corrected and sharpened.** This pass supersedes the earlier reduction in
four places (C1 to C4 below) and leaves the hard core open. `strict_closed = false`. The sound
half (*a certified O cycle implies kind O*) is a **pure theorem** on the rule hypotheses
`(N1)`-`(N5)` and does **not** rest on the checker `CS` (C1). O2 is exactly *the binding tends to
zero* (C2). **New precise obstruction:** every finite-cycle rule with a fixed ratio `lambda > 1`
certifies **geometric** peak growth, hence geometric decay of the binding, which is **strictly
stronger** than O2 (which needs any divergence); so the rule form is complete only if every
rational kind-O start has that geometric strengthening, an unproved strengthening of kind O (C3).
The compact-passage certificate `HN2` is a **safety** obligation (gaps `> d`), not part of the
peak-divergence content; the closure `HN3` is the invariant-set induction, not the `M1` margin
node (C4). No rational start is decided either way.

## 0. What this pass changes, and what it keeps

| | Item | Effect |
| --- | --- | --- |
| **C1** | The earlier "Theorem 1 (assembly)" bundled the checker `CS` into the soundness theorem. Corrected: `(N1)`-`(N5) => kind O` uses no checker; `CS` is a *separate* certification step. | correction; the sound half does not rest on `CS` |
| **C2** | O2 (peaks unbounded) is shown to be exactly "the o6 binding `beta_k` tends to 0" (both pointwise halves of `3/4 <= beta M <= 1`). | new reformulation; O2 becomes a statement about one scalar |
| **C3** | A fixed-ratio rule forces `M_k >= lambda^k M_0`, i.e. **geometric** peak growth, hence `beta_k <= beta_0 lambda^{-k}`. Kind O needs only `M_k -> infinity`. A sub-geometric decay beats every fixed ratio. | **new precise obstruction** to the rule form |
| **C4** | `HN2` (compact-passage gap floor) is a *safety* obligation, not part of the peak divergence (O2). `HN3` (closure `F(N) in N`) is the membership-propagation (same pair, one common constant) that LEAF_B calls `M1`, on the O-side rule set; it is needed for O1's "every chosen excursion returns safely", not for O2. | clarification; separates the divergence content from the safety/return content |
| keeps | The certified O cycle implies kind O; the `Pi^0_2` / measure-blind / `HN2`-false obstruction; the dimension counts; the open inputs (`CS`, existence of `N`, `E*`, `F*`, `HN2`, `HN3`, `T`, `E-sym`). | unchanged |

## 1. The obligation, exactly

`LEAF_B.md` node O: *recognise arbitrarily large returns* — O1 certify infinitely many returns,
O2 certify a subsequence of peaks diverges, O3 verify the transitions through close encounters.
The parent needs this only as kind 3 of
`general_theorem.what_goes_on_for_ever_is_one_of_three_kinds`:

> "One goes out farther than any size, and comes back below some size each time."

With `D` the diameter (largest gap) and `R` the distance of the far body to the nearest pair's
centre, `o1` Claim 1 gives `|D - R| <= r < a`, so `R` and `D` share limsup, liminf and
boundedness. Hence

> **kind 3  <=>  limsup D = infinity and liminf D < infinity  <=>  case (W) of o1 Theorem A.**

This equivalence is **J1** (definitional; uses `o1` Claim 1). Node O is therefore: produce a
*sound, complete* method that, on a rational start of kind 3, returns "O" with a finite
certificate. The two halves are separate (sections 2 and 6).

## 2. C1: the sound half is a pure theorem; `CS` is a separate certification step

The certificate form is the finite cycle rule of
[`r2-g8-o-finite-cycle-rule`](r2-g8-o-finite-cycle-rule.md): a set `N` of section states at
`R = S1`, constants `S1 >= 1`, `d > 0`, `lambda > 1`, `T0 > 0`, and finite validated boxes
witnessing

* **(N1) leg.** each `y in N` has a time `sigma(y)` with `R > S1` inside, `R = S1` at the ends,
  and hypothesis `H` on the visit (note 41: `-2/R^2 <= R'' <= -1/(2 R^2)`);
* **(N2) trip and clearance.** `F(y) = phi_tau(y)(y) in N`, every gap `>= d` on `[0, tau(y)]`;
* **(N3) growth.** `M(F y) >= lambda M(y)`, where `M` is the peak of the leg;
* **(N4) time.** `tau(y) <= T0 M(y)^(3/2)`;
* **(N5) entry.** `phi_t*(x0) in N` for the rational start `x0`.

**Theorem 1 (assembly, `node_o_assembly_sound`).** Assume `(N1)`-`(N5)` with `H`, `S1 >= 1`,
`lambda > 1`. Then the orbit of `x0` exists for all `t >= 0`, every gap is `>= d`, it returns to
the section `R = S1` at times tending to infinity, and its peaks are unbounded. Hence
`limsup D = infinity`, `liminf D <= S1 + a`, and the orbit is in case (W): **kind O**, for any
`E < 0` within the general theorem's standing assumption (no hit and no leaver with speed to
spare).

*Proof.* `r2-g8-o-finite-cycle-rule` Theorem 1, joined to `o1` Theorem A and Lemma B by **J1**.
The arithmetic core is re-checked exactly here: `binding_contraction_forces_peak_growth`,
`the_peak_lower_bound_after_k_trips`, `any_ratio_above_one_crosses_any_bound`,
`a_small_T0_forces_a_bounded_number_of_trips`, `the_trip_times_diverge`. ∎ **J2.**

**Correction (C1).** The earlier version of this leaf wrote the assembly as
`... and the_checker_is_sound_CS()`. That conflates two different statements:

* the **semantic theorem** `(N1)-(N5) => kind O`, which is about hypotheses on real states and
  uses no checker (Theorem 1 above, `node_o_assembly_sound`);
* the **certification step** `CS`: a finite box/validated-enclosure certificate implies
  `(N1)-(N5)` for real states (leaves `a6`, `a7`), `node_o_certification`.

`CS` is needed to *run* a rule, never to *draw* kind O from one. The corrected program separates
them, and `node_o_assembly_sound` no longer waits on `CS`. It still rests on `H`
(`note_41_visit_bounds`, via o6's two joins) and on `J2` (finite-cycle-rule Theorem 1 is a hand
proof, not rechecked here). This is the whole of the sound half: it is **not** a new closure, and
it does not touch completeness.

### 2.1 The one route to O2 (`(N3)`) not refuted: per-start binding arithmetic

`(N3)` in certified form is `lambda > 1`. Section 1 of `o6` shows the two naive routes fail: `H`
alone forbids nothing (the factor-4 window is too wide), and the binding measured at `S` carries
an `S^-3` error. The sound route is the binding **at the peak**: with
`beta = 1/M - h^2/(2 M^2)` and `h^2 <= H^2 < S/2 <= M/2` (o6 J1, J2),
`3/4 <= beta M <= 1`. A contraction `beta(F y) <= beta(y)/mu` then gives
`M(F y) >= (3 mu/4) M(y)`, so `(N3)` holds with `lambda = 3 mu/4 > 1` **iff `mu > 4/3`**
(checked: `the_binding_contraction_threshold`). This route is not a function of the state alone:
it is a comparison of two algebraic numbers along one orbit. It is *not* circular but it *is* a
genuine extra hypothesis (section 4, C3), and it does not require an invariant over an open set
(`r2-g8-o-rational-start-in-N` Theorem 1 shows no rule set with an interior can exist).

## 3. C2: O2 is exactly "the binding vanishes"

O2 asks that the peaks be unbounded. By o6, at every peak `3/4 <= beta_k M_k <= 1`. Reading the
two halves pointwise gives: for `X > 0`, `beta_k <= 3/(4X)` forces `M_k >= X`
(`a_binding_below_three_over_four_X_needs_a_peak_above_X`), and `M_k <= X` forces
`beta_k >= 3/(4X)` (`a_peak_at_or_below_X_needs_a_binding_at_least_three_over_four_X`). Hence

> **O2  <=>  `beta_k -> 0`**  (`o2_is_exactly_the_binding_vanishing`), where `beta_k` is the o6
> binding at the k-th peak.

So the whole difficulty of O2 is a statement about one scalar: *does the outer binding tend to
0 along the returns?* The binding is conserved along each far (Kepler) leg and changes only at
the close encounters, so O2 is the same statement as note 143's "choosing the bindings". The
hypothesis it rests on is `note_41_visit_bounds` (o6's J2; a named sorry).

## 4. C3: a fixed-ratio rule forces geometric growth (a new precise obstruction)

This is the new content of this pass. The rule's `(N3)` is *fixed-ratio*: `M(F y) >= lambda M(y)`
for **one** `lambda > 1` and **all** `y in N`. Iterating on the orbit of `x0`,

    M_k >= lambda^k M_0,   and, with C2,   beta_k <= 1 / M_k <= M_0^{-1} lambda^{-k}.

So the rule certifies **geometric** peak growth and **geometric** binding decay. Two exact facts
pin this down:

* `peak_growth_forces_geometric_binding_decay`: from `M2 >= lam M1` and the two sandwich halves
  `4 b1 M1 >= 3`, `b2 M2 <= 1`, one gets `3 lam b2 <= 4 b1`, i.e. `b2 <= b1 * 4/(3 lam)`.
* `the_geometric_ratio_is_below_one_when_lambda_beats_four_thirds`: `4/(3 lam) < 1` iff
  `lam > 4/3` — the same threshold as the binding-contraction route, so the two are the same
  obstruction in different coordinates.

Now the contrast with O2. Kind O requires only `M_k -> infinity`. A binding that decays
**sub-geometrically**, e.g. `beta_k = 1/(k+1)`, already gives `M_k -> infinity` (O2) but its step
ratio `k/(k+1) -> 1`, so **no fixed ratio** `rho < 1` bounds it:

* `a_subgeometric_decay_beats_every_fixed_ratio`: `rho < 1`, `rho >= 0` and
  `k(1-rho) > rho` give `k/(k+1) > rho`. For every fixed `rho < 1` there are arbitrarily high
  trips whose binding ratio exceeds `rho`.

Therefore:

> **Obstruction (`the_rule_form_needs_the_geometric_strengthening`).** A finite-cycle rule with a
> fixed `lambda > 1` certifies a property strictly stronger than O2: geometric peak growth (and
> geometric binding decay). If **any** kind-O rational start has `M_(k+1)/M_k -> 1`
> (sub-geometric growth), then **no** finite-cycle rule certifies it, because a rule with ratio
> `lambda` would need `M_(k+1)/M_k >= lambda > 1` at every trip. So the rule form is complete only
> if every rational kind-O start has the fixed-ratio strengthening of O2.

The strengthening is named and left open: `kind_o_forces_geometric_peak_growth` (a named sorry).
It is *strictly stronger* than O2 and is not supplied by anything in the tree. Consequences:

* The earlier reduction said the only O2 route is the binding contraction. This pass sharpens
  *why* the rule form needs it: the fixed-ratio form is exactly the geometric strengthening, and
  it is a real hypothesis, not a consequence of kind O.
* The rule form and the `Pi^0_2` obstruction are now linked. Dropping the fixed `lambda` (allowing
  ratios `-> 1`) gives exactly "for every bound `B` some trip has peak `> B`", a `Pi^0_2`
  statement with no finite certificate (section 6). So the rule form *can* have a finite
  certificate only by paying the geometric strengthening; without it, completeness falls back to a
  `Pi^0_2` membership. That is the precise shape of the open core.

This does **not** show the rule form is incomplete; it shows what completeness of the rule form
would require. Whether such a sub-geometric kind-O start exists is a **new named open item**, of
the same kind as note 143's "aim the construction" problem.

## 5. C4: divergence (O) versus safety (S2)

The earlier reduction called `HN3` "the only subtree-H interface" and "= M1". This pass keeps that
identification (it is the membership-propagation of LEAF_B's `M1`, on the O-side rule set) but
splits what each input is *for*.

* **`HN2` is a safety obligation.** In
  [`r2-g8-o-close-encounter-transitions`](r2-g8-o-close-encounter-transitions.md) Theorem U,
  items 1, 2, 3, 5 (excursion floor, pair label, re-entry set, peak uniformity) are proved **by
  hand, peak-free**, with no `HN2`; only item 4 (the compact passage keeps gaps `> d`) uses
  `HN2`. And O2's peak divergence uses none of `HN2`/`HN3`: peaks diverge on the excursion,
  which items 1, 2, 3, 5 control. So `HN2` (a state-wise gap floor, an S2-type safety statement)
  is not part of the divergence content of node O. Its own leaf shows it is **false** for any `Q`
  holding a colliding orbit (section 7 there). **J3.**
* **`HN3` is the return-map closure, and it is needed only for O1.** `HN3` is `F(N) in N`. It is
  the same membership-propagation (same pair, one common constant) as LEAF_B's `M1`, on the
  O-side rule set: the invariant-set induction of
  [`t1-invariant-set-induction`](t1-invariant-set-induction.md) Theorem B. LEAF_B's O1 asks for it
  ("prove every chosen excursion returns safely"); O2 (peak divergence) does **not** use it. So
  `HN3` is the one return-map/H-side interface; the rest of node O does not use H. **J4.**

So the O-specific open inputs are: the existence of `N` with entry (`N5`), the geometric
strengthening (C3), and the transition certificates (`E*`, `F*`, `E-sym`, `HN2`); the safety
content (`HN2`, and closure `HN3`) is shared with S2/the return map.

## 6. The remaining open blockers, and the impossibility redirects

1. **`CS` — checker soundness.** `the_checker_is_sound_CS`; leaves `a6`, `a7`. Needed to run a
   rule, not to draw kind O (C1).
2. **Completeness — existence of `N`, plus the geometric strengthening (C3).**
   `existence_of_a_rule_set_N_for_a_kind_O_start` and `kind_o_forces_geometric_peak_growth`. The
   real hard core, and by C3 it is **strictly stronger** than O2. Membership is `Pi^0_2` (o7 Lemma
   2; `r2-g8-o-rational-start-in-N` sec. 6(iii)), so it is not a finite condition.
3. **`(E*)` and `(F*)`.** `a_symmetric_self_return_edge_exists`,
   `the_sign_test_of_note_143_section_7`; `o5`. One concrete cycle source.
4. **`HN2`.** `the_saturated_passage_certificate_HN2`; false for a `Q` with a colliding orbit,
   otherwise open (and a safety, not a divergence, obligation, C4).
5. **`HN3`.** `the_closure_of_the_passage_map_HN3`; the return-map closure (LEAF_B's `M1`
   membership propagation), needed for O1, not for O2 (C4).
6. **`T` (Sitnikov).** `the_sitnikov_shift_theorem_T`; quoted (o3), unread as a proof. Nothing in
   the sound half rests on it.
7. **`E-sym`.** `a_symmetric_passage_exists`; transversality sec. 5.
8. **Rule hygiene.** `r2-g8-o-rational-start-in-N` sec. 5 adds `(N2')` (first return), for the
   injectivity `INJ`.

**Impossibility redirects (carried over, still valid).** (I1) measure, dimension and nullness
cannot decide whether a set meets `Q^n` (o7 Lemma 1; `r2-g8-o-rational-start-in-N` Theorem 1;
`r7`). (I2) a bounded-gap hypothesis in O3 loses the `(UG)` cases; an infinite passage does not
split into parabolic edges (o8 Parts B, C). (I3) `HN2` is false as a phase-saturated certificate
for a colliding `Q` (close-encounter sec. 7). (I4) membership of a rational start in the limit set
is `Pi^0_2`, not semi-decidable. **C3 (new)** gives the reason the finite-cycle rule cannot dodge
(I4): the fixed-ratio form it needs is exactly the geometric strengthening of O2.

No rational start is decided either way; the O branch is neither shown non-empty nor shown empty
on `Q^N`.

## 7. Sources, with read / quoted status

**Read here (bodies):** `LEAF_B.md`; `CONTINUE.md`; `README.md` (O table, "Remaining open
leaves"); `ROUND2.md` (O table, "What remains" item 8); `B-NONH-AUDIT.md` (sec. 11);
`CORE-c4-t3.md`; leaves `o1`, `o2`, `o3`, `o4`, `o5`, `o6`, `o7`, `o8`;
`r2-g8-o-close-encounter-transitions`, `r2-g8-o-rational-start-in-N`, `r2-g8-o-validated-flow`,
`r2-g8-o-finite-cycle-rule`, `r2-g8-o-transversality-m3pos`, `r2-g8-o-autonomous-shift`;
`t1-invariant-set-induction`; chemlean `docs/specs/language.md`, `sorry.md`.

**Quoted, not read by me; nothing rests on them as proof:** notes 41, 142, 143 (read only
through the leaves above); Sitnikov 1960, Alekseev 1968-69, Moser 1973, McGehee 1973,
Llibre-Simo 1980 (quoted in `o3` / `r2-g8-o-sitnikov-statement`). `o3`'s theorem `T` is a named
sorry, not used in section 2. `CORE-c4-t3`'s Herman hypothesis is quoted, not used here.

## 8. Joins made by reading (no program checks them)

* **J1.** `(W)` of o1 Theorem A is exactly kind 3 of the general theorem (definitional; uses o1
  Claim 1 to pass between `D` and `R`).
* **J2.** Section 2 is `r2-g8-o-finite-cycle-rule` Theorem 1, joined to o1. That Theorem 1 is a
  hand proof, not rechecked here; the arithmetic core is re-checked exactly.
* **J3.** Theorem U's excursion items (1, 2, 3, 5) are peak-free and independent of `HN2`; used to
  separate the O content from the safety content (C4).
* **J4.** "O1 returns" is read as `Ret(S1)`; `the_end_state.chem.py` not opened. `HN3` is read as
  the return-map closure (`t1` Theorem B; LEAF_B's `M1` membership propagation on the O rule set).
* **J5.** I1 combines o7 Lemma 1, `r2-g8-o-rational-start-in-N` Theorem 1 and `r7`; the
  combination is this leaf's.
* **J6.** C3's iteration `M_k >= lambda^k M_0` is the direct unfolding of `(N3)`; the exact
  step-ratio fact is `peak_growth_forces_geometric_binding_decay`.

## 9. Checks

```
$ uv run chemlean three_bodies/leaves/b4-x-integration-o-node.chem.py
three_bodies/leaves/b4-x-integration-o-node.chem.py: not finished
  (33 theorems; resting 14 on sorry, 18 on assumptions)        (exit 0)

$ uv run chemlean --sorries three_bodies/leaves/b4-x-integration-o-node.chem.py
  same header, then exactly 10 named sorries:
    note_41_visit_bounds                                   (line 353; o2 H and o6 J2)
    the_checker_is_sound_CS                                (line 364; waited on by
                                                            node_o_certification, node_o_closed)
    existence_of_a_rule_set_N_for_a_kind_O_start           (line 379; waited on by
                                                            node_o_completeness_open, node_o_closed)
    kind_o_forces_geometric_peak_growth                    (line 396; NEW, C3; waited on by
                                                            the_rule_form_needs_the_geometric_
                                                            strengthening)
    the_sitnikov_shift_theorem_T                           (line 419)
    a_symmetric_self_return_edge_exists                    (line 431; E*)
    the_sign_test_of_note_143_section_7                    (line 439; F*)
    the_saturated_passage_certificate_HN2                   (line 452)
    a_symmetric_passage_exists                             (line 464; E-sym)
    the_closure_of_the_passage_map_HN3                     (line 475)
```

`uv run ruff check` and `uv run ruff format --check` on this program both pass.

Exact-arithmetic theorems **re-checked** in the program (no `sorry`, no `given`): the two
dimension counts `the_e_star_count_leaves_no_free_parameter`,
`the_e_sym_count_leaves_one_parameter`, `the_planar_section_has_two_more_dimensions_than_sitnikov`.
`given`-implication theorems **re-checked** (rest on "assumptions", as before):
`binding_contraction_forces_peak_growth`, `the_binding_contraction_threshold`,
`a_binding_below_three_over_four_X_needs_a_peak_above_X`,
`a_peak_at_or_below_X_needs_a_binding_at_least_three_over_four_X`,
`peak_growth_forces_geometric_binding_decay`,
`the_geometric_ratio_is_below_one_when_lambda_beats_four_thirds`,
`a_subgeometric_decay_beats_every_fixed_ratio`, `one_step_of_the_peak_ratio`,
`the_peak_lower_bound_after_k_trips`, `any_ratio_above_one_crosses_any_bound`,
`a_small_T0_forces_a_bounded_number_of_trips`, `the_denominator_bound_cleared`; plus the
`repeats` induction `the_trip_times_diverge`. `general_theorem.chem.py` was **not touched**; its
`--sorries` (the sole `what_is_left_is_open`) is unchanged. Full checks (ruff, pytest, its
`--sorries`) belong to the final judge.

## 10. Verdict

**reduced** (corrected and sharpened). `strict_closed = false`.

* **Sound half, pure (C1).** A certified O cycle implies kind O (section 2), a theorem on
  `(N1)`-`(N5)` needing no checker. `CS` is the separate certification step.
* **O2 = binding vanishes (C2).** `o2_is_exactly_the_binding_vanishing`.
* **New precise obstruction (C3).** A fixed-ratio rule certifies geometric peak growth, strictly
  stronger than O2; completeness of the rule form requires the named strengthening
  `kind_o_forces_geometric_peak_growth`, which is open and is why the rule cannot dodge the
  `Pi^0_2` obstruction of (I4).
* **Separation (C4).** `HN2` is a safety obligation, not part of the divergence content; `HN3`
  (the return-map closure) is needed for O1, not for O2.
* **Remainder.** `CS`; existence of `N` and the geometric strengthening; `(E*)`, `(F*)`; `HN2`;
  `HN3`; `T`; `E-sym`. No rational start is decided either way.
