# b4-x-integration-assemble-t-rm: the T composition, and R & M <-> bounded diameter

Group `x-integration` of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 11, residuals **r7** and **r8**.
This is the integration node proper: it adds no dynamics. It states the two top-level implications
that turn the separate non-H leaves into a decision procedure, and it states the
`R & M <-> bounded diameter` equivalence of [LEAF_B.md](../../LEAF_B.md) with ONE margin, in a
corrected form. Program:
[b4-x-integration-assemble-t-rm.totum.py](b4-x-integration-assemble-t-rm.totum.py)
(33 theorems; `--sorries` lists 7 direct sites, 10 resting on sorry, 10 on assumptions).

**Status: proved-conditional. `strict_closed = false`.** This file does not repeat the previous
attempt's reduction. It makes **two precise corrections** to it, and it reduces the equivalence to
the repo's own theorem with **one** residual instead of two bespoke ones.

The previous attempt (`proved-conditional`, eight named sorries) has two problems, both now fixed:

* **C1. `T` is not a per-start predicate.** The previous attempt read `D = F u Q u T` as a union of
  *start-sets* and checked that identity over truth assignments. `T1`, `T2`, `T3` quantify over the
  whole promise set `X` and every witness string (`t3-necessary-semidecidability` Theorem 1: a
  decision method exists iff `B, P, O` are each r.e. relative to `X`; a certificate scheme is
  complete and sound on `X`). So `T` is a global condition, not a subset of starts, and the union
  reading is a category error whose truth-table check is vacuous. Section 2 gives the corrected
  reading.
* **C2. The previous `BD` was inconsistent.** It defined `BD` as `R_n <= Dmax` **at every far turn**
  (a turn-level bound) and then used `BD => RETURN`, which only holds for `BD` = the **all-time**
  diameter bound. The equivalence is true, but it splits into two links that must not be conflated;
  Section 3 separates them and cites the repo theorem that proves the all-time form.

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J-tree.** A node IS the conjunction of its `LEAF_B.md` children. `D`'s **per-start** children are
  `F` and `Q` (with `Q = X`); `T` is a global condition on the method, not a start-set (C1).
  `Q = B u P u O`.
* **J-S.** `T1` is `S+(V) = S(V) and C(V)`: the total reading. Under the promise, `NOHIT(x, d)` is
  itself a floor, so the floor rows are `DOM` (t1 Lemma U); under the total reading they are the
  clearance obligation `C` (t1 Lemma 4, `V_BAD`). The reconciliation is t1's, imported here.
* **J-dovetail.** The schedule is `t2-dovetail-semidecision`'s. "`V_j` accepts within `s` steps" is a
  bounded simulation of a universal machine with a fuel counter (taken as given); the cost is t2's.
* **J-def.** A **far turn** is a time with `R' = 0`, `R'' <= 0` for the nearest pair, beyond the
  section `S1 = 8 P/e`, `e = -E`. `u = E_pair - E` is the ONE margin. `R` = `RETURN` (no final
  outward leg); `M` = one `u_* > 0` at every far turn; `TBD` = turn radii bounded; `BD` = sup over
  ALL `t` of the diameter `< inf`. `B_k = G m_k (M - m_k)`, `B_min <= B_k <= B_max`,
  `P = m1 m2 + m1 m3 + m2 m3`.
* **J-lift (link II).** `BD <=> (R and TBD)`: `R` is largest at a turn, so the turn bound lifts to
  all `t` (`c2-m1-a1` section 5, J-time), and `a_far_body_goes_out_or_turns_back`
  (`fact_what_is_left`, no `sorry`) forbids a final outward leg from a bounded orbit.
* **J-cite.** The equivalence `R & M <=> BD` IS the repo theorem
  `the_end_state.staying_is_the_margin_at_every_turn` (see Section 3).
* **J-two-readings.** `S+ = S and C`, and the promise reading is not enough (`V_BAD`). Imported.

| Source | Status |
| --- | --- |
| `LEAF_B.md`; `CONTINUE.md`; `leaves/README.md`; `B-NONH-AUDIT.md` section 11 | **read** |
| `t1-hypothesis-ledger.md` (whole; Lemma U, Lemma 4, the classes L,K,Rt,Z,E,W,C) | **read** |
| `t2-dovetail-semidecision.md` (whole; the schedule, H_S, H_X, the cost correction) | **read** |
| `t3-necessary-semidecidability.md` (whole; Theorem 1, the classes, the corrections) | **read** |
| `r2-g9-t3-coverage-reduction.md` (sections 1-2; Theorem A); `r2-g9-t3-chazy-partition.md` (head, s.1) | **read** |
| `r2-g4-ledger-K3-margin-from-diameter-bound.md` (whole; (F1)-(F5), (K), joins) | **read** |
| `c2-m1-a1-margin-iff-bounded-apocentres.md` (whole) and its `.totum.py` | **read** |
| `c1-a2-uniform-margin-iff-bounded-with-strict-floor.md` (whole) | **read** |
| `the_end_state.totum.py` (lines 1-100, 130-260; `staying_is_the_margin_at_every_turn`) | **read** |
| `what_staying_rests_on.totum.py` (sections 7-8); `fact_what_is_left.totum.py` (560-660) | **read** |
| `general_theorem.totum.py` (300-347); `CORE-c2-m1.md` head; `CORE-c4-t3.md` head | **read** |
| Chazy 1922, Marchal-Saari 1976, McGehee, Herman, GMPS, Rogers, Sipser | **named, not read.** Nothing here rests on them. |

No float run is used as proof. Every number in the program is an exact fraction.

## 1. Setting

As in `general_theorem.totum.py`: any three masses above 0, any exact rational places and velocities,
any `G`, any hit distance `d > 0`. `S(t)` is the largest of the three gaps. The promise set is

    X = { x : E(x) < 0, NOHIT(x, d), no escape with positive limit speed },

with `NOHIT(x, d)` meaning `r12, r13, r23 >= d` for every `t >= 0` (t1 Lemma U). By
`r2-g9-t3-chazy-partition`, `X = B ⊔ P ⊔ O` (limsup finite / limsup infinite and liminf finite /
liminf infinite). The parent `what_is_left_is_open` asks for a decision method on every exact start
with `E <= 0`.

## 2. Part I: `T1 & T2 & T3 => T`, composed with the F/Q split (correction C1)

**The three premises (all global).**

* **T1** is `S+(V_j)` for each composite verifier `V_B, V_P, V_O`: every accepted pair has the true
  kind AND `NOHIT(x, d)`. In the total reading it is the conjunction of the seven obligations
  `L, K, Rt, Z, E, W` and the clearance `C` (t1 section 6).
* **T2** is the finite witness format and its checking: each `V_j` halts on every pair with an
  explicit operation bound, so "`V_j` accepts within `s` steps" is total and decidable; the kinds are
  exclusive (`H_X`).
* **T3** is coverage: for every `x` in `X` of every kind there is a witness `w` accepted by `V_j`.
  This is the open half (`c4-t3`).

**Lemma 1 (dovetail; machine-checked on a finite shape).** The schedule `D(x)`: for `s = 1, 2, ...`;
for `j <= min(n, s)`; for each witness `w` of code length `<= s` in shortlex; run `V_j(x, w)` for `s`
steps; return the first accepted pair. Over every acceptance table of the shape (3 verifiers;
witnesses `""`, `"0"`, `"1"`; times `1..3`), `D` halts iff some pair accepts, at the stage
`s* = min max(j, |w|, t)`. Chem: `the_dovetail_halts_exactly_on_an_accepted_pair`. (General: t2.)

**Lemma 2 (the three flags; machine-checked).** Model `X` as two points, each with a true kind in
`{B, P, O}`; verifier `j` (`j = 1, 2, 3`) has a decidable acceptance time on each point or `None`.
Over every such model, if (H_S) every accepted `(K, x)` has kind `K` and (T3) every `x` has some
accepting `K`, then on every `x` the dovetail halts and returns the true kind. Chem:
`sound_and_complete_finite_verifiers_decide_every_start`. This is `r2-g9-t3-coverage-reduction`
Theorem A on a finite model: cover gives totality, soundness gives correctness.

**Lemma 3 (each flag is necessary).** Coverage: the all-`None` table is sound but not complete, and
the dovetail does not halt (`without_coverage_the_dovetail_does_not_halt`). Soundness: with only
`V_P` accepting a point of true kind `B`, the dovetail returns `P`
(`without_soundness_the_dovetail_can_return_a_wrong_kind`). Disjointness: with two sound verifiers
accepting one point, the scan order, not `x`, decides the answer
(`disjointness_makes_the_answer_independent_of_the_scan_order`); `H_X` removes that.

**Theorem A (`T1 & T2 & T3 => T`).** `T` is the conjunction `T1 & T2 & T3` (a GLOBAL flag; not a
start-set). Given the three premises, Lemmas 1-2 make the dovetail a total, correct decision method
on `X`, with a unique answer. Chem: `the_T_assembly_T1_and_T2_and_T3_give_T`. This is a reduction:
the premises are the named sorries.

**Theorem B (the composition with the F/Q split).** One start is described by the booleans `(inX,
Fsettles, Fcorrect, Tcorrect)`. The cover is `Fsettles or inX`: every start with `E <= 0` has a
finite witness or a settled energy sign (`F`), or lies in `Q = X`. `F` is sound on its cases
(`Fsettles => Fcorrect`); `T` decides `X` (`inX => Tcorrect`). Then the method (the `F` verdict if
`Fsettles`, else the dovetail on `X`) is total and correct. Chem:
`the_D_composition_with_the_F_Q_split`, over all 16 values. The only pattern the cover leaves
undecided is `(Fsettles, inX) = (False, False)`
(`the_only_d_uncoverable_pattern_is_the_double_failure`).

**Why C1 is a correction, not a quibble.** The corrected reading is checked as
`the_T_node_is_a_global_flag_not_a_start_predicate`: given the cover and `T`, every start of
`{E <= 0}` has a route, with `T` used only on the `X` starts and never as a per-start case. The
previous attempt's `D = F u Q u T` truth-table is vacuous because `T` is not a start-set; the per-start
children are `F` and `Q`. So `D` is decided once `T` holds, the cover holds, and `F` is sound on its
cases. Nothing changes about which premises are open; what changes is that the composition is now
stated correctly.

## 3. Part II: `R & M <=> bounded diameter`, one margin (correction C2)

Under `NOHIT` and the section `S1 = 8P/e`, `e = -E`, with `u = E_pair - E` the ONE margin, the
equivalence splits into two links.

**Link (I): `M <=> TBD` (turn level).** From the sandwich of `c2-m1-a1` / `r2-g4-ledger-K3`,

    (275/686) B_min  <=  u_n R_n  <=  (345/343) B_max     at every far turn n.

* `M => TBD`: `u_n >= u_* > 0` gives `R_n <= (345/343) B_max/u_*`. Chem:
  `a_common_margin_bounds_the_turn_radius`.
* `TBD => M`: `R_n <= S` gives `u_n >= (275/686) B_min/S > 0`. Chem:
  `a_turn_radius_bound_gives_a_common_margin`.

Both directions use the SAME `u` at the SAME turn; one margin, nothing summed. Chem:
`the_turn_level_iff_is_the_sandwich_two_ways`, `the_equivalence_uses_one_margin`. This is exactly
`c2-m1-a1` Lemma (i) (`a_margin_bounds_the_turn_radius`, `a_radius_bound_gives_a_margin`).

The program also re-checks the two sandwich sides and the K3 direction-A chain in full, from the raw
bounds (which the previous attempt only checked at the endpoints):
`the_sandwich_lower_side` (`1/2 - 32/343 - 2/343 = 275/686`), `the_sandwich_upper_side`
(`1 + 2/343 = 345/343`), `far_means_the_two_distance_bounds` (`R >= 8r` gives `R - r >= 7R/8`,
`R + r <= 9R/8`), and `k3_direction_A_lower_side` (`8/9 - 32/49 = 104/441`).

**Link (II): `(R and TBD) <=> BD` (temporal lift).**

* `R and TBD => BD`: every trip ends in a turn, and turn radii are `<= S`; the max of `R` on a trip
  is at its turn, off trips `R <= S1`, so `R <= max(S1, R(0), S)` at all `t`, and the diameter
  `<= R + P/e`. The all-time bound needs `R` is largest at a turn (J-lift).
* `BD => R and TBD`: `BD` gives `R_n <= BD` at every turn (so `TBD`), and a bounded orbit has no
  final outward leg (`BD => R`), by the dichotomy `a_far_body_goes_out_or_turns_back`.

Both are J-lift, by hand; the program checks only the logic
(`the_equivalence_decomposes_into_the_turn_iff_and_the_temporal_lift`).

**Theorem C (the equivalence).** Given link (I) and link (II), over all boolean values of
`(R, M, TBD, BD)`,

    R & M   <=>   BD,

with ONE margin `u`. Chem: `the_equivalence_decomposes_into_the_turn_iff_and_the_temporal_lift`,
`the_equivalence_R_and_M_iff_bounded_diameter`. The program also shows `R` is NOT redundant:
`M` alone (via link I, `M <=> TBD`) does not give `BD`, because a final outward leg has bounded
earlier turn radii but unbounded diameter (`the_margin_alone_does_not_bound_the_diameter`).

**Why C2 is a correction, not a re-derivation.** The previous attempt defined `BD` at turns, then
used `BD => RETURN` (J-RET-from-BD), which needs the all-time bound — an inconsistency. It also
re-derived the all-time statement with K3's cruder constants (`104/441`, `B_k/(R - r)`) and TWO
bespoke sorries (J-sandwich, J-RET-from-BD). Both are repo content. The all-time equivalence is the
repo theorem:

> **`the_end_state.staying_is_the_margin_at_every_turn`.** Given `E < 0` and no hit:
> `STAY` exactly if each trip beyond `S1` ends in a turn, with `E_pair(n) >= E + e` at each turn `n`
> for one `e > 0`.

With `STAY = BD`, "each trip beyond `S1` ends in a turn" `= R`, and `e = u = E_pair(n) - E` `= M`,
this is verbatim `R & M <=> BD`, with the SAME margin in both directions (J-cite). It rests on the
chain `at_a_turn_the_pair_keeps_back` (margin `B/(4S)`), `a_pair_that_keeps_back_holds_the_third`
(size `B/e`), and `a_far_body_goes_out_or_turns_back` — all of `what_staying_rests_on.totum.py` and
`fact_what_is_left.totum.py`, which have **no `sorry`** (checked: `--sorries` empty). Its ONE residual
is the textbook step `what_staying_needs.staying_is_to_be_in_a_bounded_set_that_is_never_left`
(Weierstrass: a bounded never-left closed set has a positive gap floor), plus its docstring's reading
join "R is largest at a turn". So this file keeps the repo's one residual instead of the previous
attempt's two bespoke sorries, and re-checks the turn-level arithmetic here.

## 4. The outside-H M1 interface, H left open

Stated exactly (as in `b4-x-integration-fix-t-interface-clearance` section 3). Fix `G = 1`, rational
masses, `E < 0`, `d > 0`, `NOHIT(d)`, a fixed inner pair `{i, j}` at every far turn, the start
outside the polar band, and no positive-speed escape. Then exactly one of: **(i)** bounded diameter
(node `B`); **(ii)** fixed-pair oscillatory (node `O`); **(iii)** `S -> infinity` (nodes `R`, `P`).
The margin `u_*` is asked for **only in case (i)**; (ii) routes to `O`, (iii) to `R` and `P`. So M1
outside H is a per-start question, not an all-orbit lemma. Case (i) is exactly what Theorem C
certifies. Its two unread GMPS inputs `U` and `LS` are that file's named sorries; subtree H (the
polar band, `H1`-`H7`, `H771`-`H774`) is NOT assumed and stays with the H fleet. Where an outside-H
theorem needs H, only this interface is stated; nothing imports an H theorem silently.

## 5. What is shown, and what is not

| Piece | Status |
| --- | --- |
| The dovetail schedule: halts iff an accepted pair, stage `s*` | **checked** (finite shape) |
| `H_S` + `T3` => total, correct dovetail on `X`; `H_X` => unique | **checked** (finite model) |
| Coverage, soundness, disjointness each necessary | **checked** (three models) |
| `T = T1 & T2 & T3`; `Q = B u P u O`; `D`'s per-start children are `F, Q` | **checked** (truth assignments) |
| `T` with the F/Q split decides `D` on `{E <= 0}` | **proved** as a reduction (per start) |
| Link (I) `M <=> TBD`, one margin; sandwich both sides; K3-A chain | **proved** (arithmetic) |
| Link (I) `+` link (II) => `R & M <=> BD`; `R` not redundant | **proved** (boolean) |
| `S+ = S and C`; `S` alone insufficient | **checked** (booleans, `V_BAD`) |
| `R & M <=> BD` all-time (the repo theorem `staying_is_the_margin_at_every_turn`) | **proved** (J-cite; one textbook residual) |
| `T1`, `T2`, `T3`; the cover `F u X = {E <= 0}` | **open** (named `sorry`s) |
| The textbook floor step (Weierstrass); the reading join "R largest at a turn" | **open** (named `sorry`s) |

**Not shown.** `T1`, `T2`, `T3`; the cover; the textbook floor step; the reading join. **No node
closes; `D` is still open** (the parent `what_is_left_is_open` remains the sole direct sorry of
`general_theorem.totum.py`). `status = proved-conditional`, `strict_closed = false`. Nothing here
weakens a theorem, widens a bound, drops a case, or treats a refutation as closure of a refuted
parent.

## 6. Checks

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves" && \
uv run totum three_bodies/leaves/b4-x-integration-assemble-t-rm.totum.py && \
uv run totum --sorries three_bodies/leaves/b4-x-integration-assemble-t-rm.totum.py && \
uv run ruff check three_bodies/leaves/b4-x-integration-assemble-t-rm.totum.py && \
uv run ruff format --check three_bodies/leaves/b4-x-integration-assemble-t-rm.totum.py
```

Exact results:

* `totum`: `not finished (33 theorems; resting 10 on sorry, 10 on assumptions)`, no error.
* `--sorries` lists seven direct sites: `T1_soundness_S_plus`, `T2_finite_check`, `T3_coverage`,
  `the_F_Q_cover`, `the_textbook_floor_step`, `the_turn_is_the_maximum_of_the_radius`,
  `what_is_left_for_the_T_assembly_and_the_margin_equivalence`. The three assembly theorems
  (`the_T_assembly_T1_and_T2_and_T3_give_T`, `the_equivalence_R_and_M_iff_bounded_diameter`,
  `the_integration_assembles_T_and_D_and_the_equivalence`) rest on them, making 10 on sorry. The
  previous attempt had eight direct sites (the two now-replaced are `the_sandwich_joins` and
  `bounded_diameter_returns`); this file has seven, because the turn-level sandwich is machine-checked
  and the equivalence's residual is the repo's single textbook step.
* `--evidence`: 15 theorems rest on nothing but their own numbers (the constants, the dovetail
  lemma, the flag model and the two necessity checks, the disjointness check, the node identities,
  the global-flag check, the D composition, the cover pattern, the two boolean links, `S+ = S and C`,
  and `V_BAD`); 8 rest on their stated `given`s only (the sandwich sides, the K3-A chain, the two
  turn-iff directions, and the theorems that call them); 10 rest on `sorry`.
* `ruff check`: all checks passed. `ruff format --check`: already formatted.

Not run (as instructed): `pytest`, and `--sorries` on `general_theorem.totum.py` (no file there was
changed). The repo files cited (`the_end_state.totum.py`, `what_staying_rests_on.totum.py`,
`fact_what_is_left.totum.py`, `c2-m1-a1-...totum.py`) were read and run for checking, not edited. Only
the two files of this stem were written; no totum file and no old leaf was edited; nothing is
committed.
