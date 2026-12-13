# b4-x-integration-fix-t-interface-clearance: the T assembly, the outside-H M1 interface, and clearance C

Group `x-integration` of the non-H fleet. Serves nodes **T1, T2, T3** of
[LEAF_B.md](../../LEAF_B.md), the **M1 outside-H interface**, and **clearance C**. Covers the
inventory residuals the task labels **x-integration-r7** (the T assembly `T1 & T2 & T3 => T`,
composed with the F/Q split into a total decider on X), **-r10** (the outside-H M1 / H
interface) and **-r11** (clearance C) of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 11.
Companion program:
[b4-x-integration-fix-t-interface-clearance.chem.py](b4-x-integration-fix-t-interface-clearance.chem.py).

**Status: proved-conditional. `strict_closed = false`.** This is the second pass. The first
pass reduced the lemma to a truth table and a list of five open rows; this pass **corrects and
sharpens** it. Three claims are proved here, each conditional on named inputs:

1. **The dovetail decides X iff soundness (T1) and coverage (T3) hold**, given that acceptance
   is a halting event on a finite witness (T2). Kind disjointness `H_X` is **not** an input: it
   is the definition of the kinds, and the deterministic dovetail never needs it. (This corrects
   `t2-dovetail-semidecision` (iv), the verifier ledger and the first pass, which all list
   `H_X`.) The three inputs are each necessary (tightness).
2. **At the format level, T1 and T2 are discharged**, not open: if the verifiers are the t2
   witness formats `F_B, F_P, F_O`, then `accept => kind` is t2 Theorem 5, `accept => NOHIT`
   (clearance `C`) is t2 Theorems 3 and 4, and halting is t2 Theorem 6 — all conditional on
   t2's three interval sorries and the width recursion (textbook facts t2 names). So the
   composition's **sole open three-body input is T3** (existence).
3. **The outside-H M1 interface is proved self-contained** (no GMPS, no H): the per-start
   trichotomy, the routing, and the margin only in case (i), with `U` and `LS` the only
   external inputs.

No node closes and no rational start is decided. The obstruction is precise: T3's named P and
O formats are provably incomplete unless `L5'` holds (P) or `H_O` fails (O).

This file **supersedes**, without editing, the clearance-C and T-join sections of
[b4-x-integration-verifier-ledger.md](b4-x-integration-verifier-ledger.md) (residuals r11, r81,
r84) and the H-interface statement of
[b4-x-integration-uniform-margin.md](b4-x-integration-uniform-margin.md) (residual r10), and
the whole of the first-pass file of this stem. It duplicates no proof; where it leans on a
reading it names it.

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J-ledger.** Each ledger row's status is my reading of `LEAF_B.md`, the sibling leaves and
  the CORE notes. The program checks only the shape (the ids, the 15/5 split, the seven
  classes, the clearance split over the three verifiers). Inherited from `t1-hypothesis-ledger`.
* **J-nohit.** `NOHIT(x, d)` means `r12, r13, r23 >= d` for every `t >= 0`; read in
  `the_end_state.chem.py` line 11 and `negative_energy_tree.chem.py` line 9. It is itself a
  floor, so the floor rows are clearance, not a hypothesis.
* **J-def.** `B` is `limsup_t S(t) < inf`; `O` is `limsup = inf, liminf < inf`; `P` is
  `liminf = inf`. Under these definitions the three are disjoint and cover by logic alone
  (`limsup >= liminf`), so `H_X` is definitional. Read in `c2-m1-c4` section 1 and
  `r2-g9-t3-chazy-partition`.
* **J-dovetail.** `t2-dovetail-semidecision` (i), (ii), (iii), (iv) is read. Its (iv) states
  `H_X`; I read that as making the answer *order-independent*, not as a condition for the
  deterministic dovetail to be correct. Correctness needs `H_S` alone; totality needs T3.
* **J-format.** **The load-bearing reading of this file.** The composite verifiers `V_B, V_P,
  V_O` are instantiated as the t2 witness formats `F_B, F_P, F_O` of
  `t2-finite-checkability-of-witnesses` section 4. Under this reading the ledger rows are a
  *node-level refinement* of the format's checks, and t2's soundness theorems discharge them.
  Under the alternative *node-level* reading (each node uses its own leaf, e.g. `s1-far-gaps`
  bounds the osculating ellipse) the floor rows are open. The composition should use the
  format, because that is what discharges C.
* **J-t2.** The witness formats and Theorems 1 (a validated step is sound), 3 (vector barrier),
  4 (closed graph of boxes), 5 (box-and-variety dichotomy), 6 (V is total with a bound),
  7, 8, 9 and Prop 4.1 are `t2-finite-checkability`, read. Its J2, J3, J4 (Taylor recurrence,
  Picard-Lindelof, interval inclusion), the width recursion and the Metzler positivity are
  **not** re-derived; they are the named condition under which the format is sound.
* **J-trich.** The per-start trichotomy `(i)/(ii)/(iii)` is `c2-m1-c4` Theorem 1 and
  `b4-m1-margin-positive-01`; `(i) => B` is elementary, and `B => (i)` uses the six turn
  inputs of `c2-m1-c4`.
* **J-U, J-LS.** GMPS `U` (uniform pair size and gap floor on all of `X`) and `LS` (large
  symbol implies a far excursion). Extractions from GMPS proofs, **not read**.
* **J-VBAD.** The Euler start moves homothetically until its first hit (`fact_a_motion_exists`,
  by name), and every collinear start with `E < 0` collides (`for_ever_cases`, docstring read).
* **J-cover.** The temporal cover of `C`: the blocks of the orbit's legs are a partition of
  `[0, inf)`; an accumulation of cut times is closed by continuity of the gaps. The program
  checks a concrete schedule of each branch and a finite grid; the continuity step is by hand.
* **J-covers.** `F u Q u T = all starts` and `B u P u O = Q` are the two covers (the spine
  leaf). Open named inputs; needed only to upgrade "decider on X" to "decider on D".

| Source | Status |
| --- | --- |
| `LEAF_B.md`; `CONTINUE.md`; `leaves/README.md`; `ROUND2.md`; `B-NONH-AUDIT.md` section 11 | read |
| `t1-hypothesis-ledger.{md,chem.py}` | read in full |
| `t2-finite-checkability-of-witnesses.md` sections 1 to 8 | read |
| `t2-dovetail-semidecision.md`; `r2-g9-t3-coverage-reduction.md`; `r2-g9-t3-chazy-partition.md` | read |
| `t3-necessary-semidecidability.md` | read in full |
| `c2-m1-c4-rescope-node-m1.md`; `c2-m1-a2-gmps-dictionary.md`; `c2-m1-b4-audit-where-gmps-use-n3.md` | read |
| `b4-x-integration-verifier-ledger.md`; `b4-x-integration-uniform-margin.md`; `b4-x-integration-spine.md`; `b4-x-integration-fix-t1-ledger-rows.md` | read |
| `CORE-c1-drift.md`, `CORE-c2-m1.md`, `CORE-c3-p2.md`, `CORE-c4-t3.md`, `CORE-c5-s2tail.md` | read |
| `general_theorem.chem.py` (`what_is_left_is_open`, the classification); `the_end_state.chem.py` line 11; `negative_energy_tree.chem.py` line 9 | read |
| GMPS arXiv:2207.14351: abstract, sections 1 to 4, 6.1, 9.1, 9.2, Appendix C | read |
| GMPS sections 5, 7, 10 to 12, Appendices A, B (the proofs of `U` and `LS`) | **not read.** Named `sorry`. |
| McGehee, Robinson, Baldoma-Fontich-Martin; Chazy 1922; Herman 1998 | **quoted, not read.** Nothing rests on their wording. |

No float run is used as proof. Every number in the program is an exact fraction.

## 1. Setting and the two readings

Same data as `general_theorem.chem.py`: any three masses above 0, any exact rational places and
velocities, any `G`, any hit distance `d > 0`. Let `S(t)` be the largest of the three gaps.

* `X = { x : E(x) < 0, NOHIT(x, d), no escape with positive limit speed }` (the promise set).
* `B`: `limsup_t S(t) < inf`; `O`: `limsup = inf`, `liminf < inf`; `P`: `liminf = inf`. By
  J-def, `X = B |_| P |_| O`.

The three outputs are `STAY, PARTING, SWINGING`. Three composite verifiers `V_B, V_P, V_O` run
the thirteen components `A, S1, S2, R, M0, M1, M2` / `P1, P2, P3` / `O1, O2, O3` and accept
when all their components pass. The 40-row ledger of `t1-hypothesis-ledger` has one row per
hypothesis; its status is a reading (J-ledger).

**The two readings** (t1 section 1):

* `S(V)`: for every `x in X` and every witness `w`, `V(x, w) = accept(k)` implies `kind k`. The
  task's statement. A promise problem: `NOHIT` is in the domain.
* `C(V)`: for every exact `x` with `E(x) < 0`, `V(x, w) = accept(k)` implies `x in X`, that is
  `NOHIT(x, d)` for all `t >= 0` and no positive-speed escape. Clearance.
* `S+(V) = S(V) and C(V)`. What `D` needs.

The program checks that the twenty rows open under `S+` are the fifteen of `S` plus the five
clearance rows `C = {S1.TRUE_ORBIT, S2.FLOOR_TAIL, R.FLOOR_UNIFORM, M0.FLOOR_TAIL,
P3.FLOOR_TAIL}`, and that `C` splits 4 to `V_B` (S1, S2, R, M0), 1 to `V_P` (P3), and 0 to
`V_O` (an itinerary carries its own floor).

## 2. The composition, corrected: `T1 & T2 & T3 => T`

**Theorem A (the dovetail's exact input list).** Let the dovetail enumerate `(j, w)` by length,
run `V_j(x, w)` for `s` steps at stage `s`, and return the first acceptance. Then it is correct
and halting on `x in X` **iff** `T1` (every accepted pair names the true kind) **and** `T3`
(some pair accepts), given `T2` (acceptance is a halting event on a finite witness, so the
step-bounded test is total and decidable).

*Proof.* (i) If some pair accepts, the dovetail halts at the finite stage `s*` (t2-dovetail
(i)); (ii) the returned pair is accepted, so by `T1` its kind is true (t2-dovetail (ii));
(iii) if no pair accepts, it never halts (t2-dovetail (iii)). So correctness and halting are
exactly `T1 and T3`. `T2` is what makes "accepts within `s` steps" a total decidable predicate
(t2-dovetail hand join 1, and t2 Theorem 6). QED. Checked: the four-row truth table
(`the_dovetail_decides_exactly_when_soundness_and_coverage_hold`).

**Correction (H_X is not an input).** `t2-dovetail-semidecision` (iv) proves *uniqueness of the
answer independent of scan order* from `H_X` (the kinds are pairwise disjoint). That is a
different property from correctness: the dovetail is deterministic and returns its **first**
acceptance, so it is correct under `T1` alone. And `H_X` is not an independent hypothesis
anyway: under J-def, `B, O, P` are the patterns `(limsup fin, liminf fin) = (T,T)`,
`(F,T)`, `(F,F)`; the fourth is excluded by `limsup >= liminf`, so they are disjoint by logic.
Checked: `the_three_kinds_are_pairwise_disjoint_by_definition` and
`the_first_acceptance_is_the_true_kind_under_soundness_alone`. This drops `H_X` from the
dovetail's input list, which the verifier ledger and the first pass both carried.

**Theorem B (tightness).** Each of `T1`, the halting-event property (`T2`), and `T3` is
necessary. Drop `T1`: the first acceptance may be false — `V_BAD` (section 4) accepts `STAY` on
a start that hits. Drop `T3`: no pair accepts, the dovetail passes every stage and never
returns. Drop the halting-event property: a verifier that "accepts iff a limit condition holds"
is seen at no finite stage. Checked: `dropping_soundness_returns_a_wrong_answer`,
`dropping_coverage_the_dovetail_does_not_halt`,
`dropping_a_halting_acceptance_event_hides_the_witness`. So `{T1, T2, T3}` is exactly the
input list, and none is redundant.

**The F/Q split.** `D` is `F u Q u T`; `Q` is `B u P u O`. Theorem A decides `X`; upgrading to
every start at `E <= 0` needs the two covers (J-covers), which the spine leaf owns and this
file leaves open. The first pass listed the covers as part of the T composition; they are part
of the *upgrade to D*, not of `T1 & T2 & T3 => T`.

## 3. T1 and T2 are discharged at the format level

This is the sharpening. Under J-format the verifiers are the t2 formats `F_B, F_P, F_O`, and
each format's checks include a **kind** check and a **floor** check.

**Theorem C (the format supplies `S+`).** If `V_k` is the format `F_k`, then
`accept => true kind` and `accept => NOHIT`.

*Proof.* `accept` is "every check passes". t2 Theorem 5 (box-and-variety dichotomy): an
accepted start `x` with answer `a` lies in the answer set `A_a` (the set of starts of kind
`a`), so `accept => kind` — this is `S`. t2 Theorems 3 and 4 (vector barrier; closed graph of
boxes): an accepted certificate's conclusion **is** "all gaps `>= d` for all `t >= 0`" — this
is `C`. Together `S and C = S+ = T1`. Checked over every pass/fail pattern:
`an_accepting_format_entails_the_kind_over_every_pass_pattern`,
`an_accepting_format_entails_the_floor_over_every_pass_pattern`.

**Theorem D (the format supplies T2).** `V_k(x, W)` halts on every pair with an explicit
operation bound (t2 Theorem 6), so "`V_k` accepts within `s` steps" is total and decidable.
Checked: `the_format_is_total_with_a_finite_bound_per_check`.

**What Theorem C costs.** t2 Theorem 5 rests on t2 Theorems 1, 3, 4, which rest on t2's J2
(Taylor recurrence), J3 (Picard-Lindelof), J4 (interval inclusion), the width recursion and
the Metzler positivity — all named sorries of `t2-finite-checkability`, not re-derived here
(`the_t2_interval_sorries`). So `T1` and `T2` are **proved-conditional on t2**, not open.

**The two levels.** The t1 ledger's rows `L, K, Rt, Z, E, W` (owned by
`b4-x-integration-fix-t1-ledger-rows`) are the **node-level** refinement of the format's
checks: `S1, S2, R, M0` are the finite chains and the compact-tail barrier, `M1, M2` the
closed-graph margin, `P2, P3` the invariant-variety part. At the node level each row is its own
proof obligation and is open; at the format level t2's theorems discharge the same checks.
Since the composition needs `S+`, and only the format gives `C`, **the composition must use
the format**. This resolves the apparent conflict in the verifier ledger, which lists `C` as
open while also recording that the format discharges "floor for all `t`".

**The residual is T3.** With `T1` and `T2` supplied, Theorem A leaves exactly `T3`: every
`x in X` has an accepted witness. That is the sole open three-body input
(`T3_covers_every_rational_start`), and section 6 states the obstruction.

## 4. Clearance C

**Lemma 1 (the seven obligations, as before).** `S+(V_j)` is equivalent to the conjunction of
`V_j`'s open rows under the total reading: its kind-class rows (`L, K, Rt, Z` for `V_B`; `L, E`
for `V_P`; `W` for `V_O`) and its clearance rows (`C` for `V_B` and `V_P`, none for `V_O`).

**Lemma 2 (`V_BAD`; t1 Lemma 4, re-checked).** `S(V)` alone does not make a dovetailing method
right. Let `V_BAD` accept `STAY` iff every place and every velocity is collinear with the first
two places; it reads `x` only and is an exact rational test. Every start it accepts is collinear
with `E < 0`, hence collides (J-VBAD), hence is not in `X`, so `S(V_BAD)` holds vacuously. The
Euler start (masses `1, 1, 1` at `-1, 0, 1`, at rest, `G = 1`, `d = 1/1000`) has gaps `1, 2, 1
> d`, energy `-5/2`, is central with pull `5/4`, and is homothetic: `rho'' = -(5/4)/rho^2`,
`rho(0) = 1`, `rho'(0) = 0`, so the scale falls through `d` before `t = 2` (the fall-time square
is `4/(2 * 5/4) = 8/5 < 4`). `V_BAD` accepts it, yet it hits. So `accept` does **not** imply
`NOHIT`, and `C` is a real obligation. Checked exactly:
`the_euler_start_is_valid_at_rest_with_negative_energy_and_gaps_above_the_hit_distance`,
`v_bad_accepts_the_euler_start`, `the_euler_start_hits_before_time_two`,
`accept_does_not_imply_nohit_for_a_promise_sound_verifier`.

**Lemma 3 (clearance C is the format's floor check plus the temporal cover).** Inside each
accepting verifier, `NOHIT(x, d)` holds for all `t >= 0`. Proof. By Theorem C, `accept => the
floor check passed`; by t2 Theorem 4 the floor check's conclusion is "all gaps `>= d` for all
`t >= 0`". The floor check is realised by the five node blocks:

* `V_B`: `S1.TRUE_ORBIT` floors the launch legs of the **true** flow; `S2.FLOOR_TAIL` floors
  the compact segments and the compact tail; `R.FLOOR_UNIFORM` floors the final leg;
  `M0.FLOOR_TAIL` is the same tail as `S2.FLOOR_TAIL`. The blocks `[0, c1), [c1, c2), ...` are
  adjacent, start at `0`, and end at `+inf`, so they tile `[0, inf)`; a floor `>= d` on each is
  a floor `>= d` for all `t >= 0`.
* `V_P`: `P3.FLOOR_TAIL` floors the binary left by the zero-speed leaver, including the case
  where its limiting periapse equals `d`; with the past certified by `P1`, the floor covers
  `[0, inf)`.
* `V_O`: an itinerary certificate carries its own floor on every tube, so `W` already contains
  the floor; `O` has no separate clearance row.

The temporal cover (J-cover) is the only structural step: adjacent blocks starting at `0` and
ending at `+inf` cover the line; an accumulation of cut times is closed by continuity of the
gaps. The program checks the tiling on a concrete schedule of each branch and over a finite
grid (`the_two_branches_tile_the_line_with_floored_blocks`,
`every_time_of_the_model_lies_in_exactly_one_block`,
`a_floor_on_every_block_is_a_floor_for_all_time`). So Lemma 3 reduces `C` to the five blocks
plus the temporal cover — and by Theorem C the blocks *are* the format's floor check, which t2
Theorem 4 proves sound. **`C` is therefore not five independent open rows**; it is the format's
floor check, proved-conditional on t2's interval sorries. The node-level reading of the same
rows is open only because each node's own leaf bounds the **osculating ellipse**, not the true
flow (`t1-hypothesis-ledger` row `S1.TRUE_ORBIT`) — that is an *existence* gap (no true-flow
bound without a witness), which is `T3`, not a separate soundness gap.

**Remark (the tail is one block twice).** `S2.FLOOR_TAIL` and `M0.FLOOR_TAIL` are the same
tail; the cover does not double-count it.

## 5. The outside-H M1 interface

This states residual r10 exactly: what node M1 outside subtree H asks for, what it needs from
the H fleet, and what it does not assume.

**Interface M1 (outside H).** Fix `G = 1`, rational masses, `E < 0`, hit distance `d > 0`,
`NOHIT(d)` for all `t >= 0`, and a fixed inner pair `{i, j}` at every far turn, with the start
outside the polar band `Z_delta` and no positive-speed escape. Let `ls = limsup_t S(t)` and
`li = liminf_t S(t)`.

**Theorem E (per-start trichotomy, `c2-m1-c4` Thm 1).** Exactly one of:

* **(i)** `li <= ls < inf`: bounded diameter. The closure `J = cl{phi_t(x)}` of the forward
  orbit is compact, forward invariant, has all gaps `>= d`, and there is a common margin
  `u_* > 0` with `u >= u_*` at every turn of every orbit of `J`. This is node `B`.
* **(ii)** `ls = inf`, `li < inf`: fixed-pair OS+. This is node `O`.
* **(iii)** `li = inf`: `S(t) -> inf`. This is node `R`, and to recognise it node `P`.

The fourth pattern `(ls fin, li inf)` is impossible since `li <= ls`. Checked:
`the_M1_trichotomy_is_exhaustive_and_exclusive`.

**Routing.** The margin is asked for **only in case (i)**; case (ii) is routed to node `O`, case
(iii) to nodes `R` and `P`. So M1 outside H is **not an all-orbit lemma** (false: the GMPS set
`X` holds a fixed-pair bounded point and a fixed-pair `OS+` point, `CORE-c2-m1`), but a
per-start question: a non-open certificate in case (i), or a hand-over to `O`, `R`, `P`, `T3`.
Checked: `the_margin_is_asked_only_in_case_i_and_cases_ii_and_iii_are_routed_away`.

**The two unread GMPS inputs.** Case (i) is the certificate side of `P` in `CORE-c2-m1`, and
its negative side is written in the repo's terms in `c2-m1-a2` **conditional on**:

* **U.** On every orbit of the GMPS set `X`, for all time, `|q0 - q1|` lies in `[c1 L0^2,
  c2 L0^2]` and `|Q| >= 2 |q0 - q1|`.
* **LS.** An orbit of `X` with an unbounded symbol has apocentres tending to infinity.

Both are extractions from GMPS sections 5, 7, 9 to 12 and Appendices A, B, which **no leaf
read**. Named `sorry`s (`gmps_uniform_control_U`, `gmps_large_symbol_ls`). `c2-m1-a5` shows
every GMPS threshold is existential, so the regime test decides no exact rational start: no
effective `Theta*` is printed.

**The H interface, left to the H fleet.** The polar band `Z_delta` and subtree H are **not**
assumed here. No clearance row names an H node; the program checks that
(`no_subtree_H_row_is_in_the_ledger_so_no_H_theorem_is_imported_silently`). The H branch emits
only `H_invariant_theorem`, consumed by the H fleet; the outside-H route to M1 uses the polar
band only as the excluded region, and for a start outside `Z_delta` it never invokes H.
`H1` to `H7` and `H771` to `H774` stay with the H fleet; nothing here imports them silently.

**The precise obstruction at M1.** Case (i)'s certificate is **non-open**: an open (interval or
ball) test that accepts a box around `x` and is sound for every point of the box cannot certify
(i) unless a compact forward-invariant set with interior exists (`c2-m1-c4` Thm 2c, from
Liouville and Baire), and near `cl(X)` it cannot exist at all (`c2-m1-c4` Thm 3, from
`c2-m1-a4`). So the outside-H M1 interface can be met only by a non-open, per-start
certificate, or by a hand-over to `O`, `R`, `T3`.

## 6. The precise obstruction: T3, `L5'`, `H_O`

The composition closes iff `T3` holds, and `T3`'s named formats are **provably incomplete** off
two open inputs:

* **P.** `t2` Theorem 8 (from the quoted `Q_P`) makes `A_P` empty-interior; Theorem 7 (from the
  quoted `Q_P, Q_T`) rules out every invariant hypersurface. So a P witness needs an invariant
  algebraic variety `V0` of codimension at least 2 through `x` lying in `W^s`. Whether one
  exists for a rational start is **`L5'`**, open.
* **O.** Under `H_O` (empty interior of `A_O`, open) the robust `F_O` format accepts nothing
  (`t2` Theorem 9); a finite graph of boxes never certifies O (`t2` Prop 4.1). The only finite
  O format left is the non-bounding itinerary (`D4'`).

So `T2`'s named formats do not close `T3`: they are incomplete unless `L5'` holds (P) or `H_O`
fails (O). This is the exact obstruction, and it is recorded
(`the_named_P_and_O_formats_are_incomplete_unless_the_open_inputs_hold`). The three-body `T3`
alternative (a different format, or a hardness result) is `CORE-c4-t3`.

## 7. What is shown, and what is not

| Piece | Status |
| --- | --- |
| The dovetail's input list: correctness and halting iff `T1 and T3`, given `T2` | **proved** (truth table) |
| `H_X` is definitional, not a dovetail input | **proved** (the four limsup/liminf patterns) |
| Tightness of `{T1, T2, T3}` | **proved** (three separators) |
| The format supplies `S+ = T1` (kind by t2 Thm 5; floor by t2 Thm 3/4) | **proved-conditional** (t2 interval sorries) |
| The format supplies `T2` (halting, t2 Thm 6) | **proved-conditional** (t2 interval sorries) |
| Clearance `C` = the format's floor check + the temporal cover | **proved-conditional**; cover **checked** on the model |
| The temporal cover (blocks tile `[0, inf)`; continuity closes accumulation) | **checked** (model) + hand join |
| Theorem E: the per-start M1 trichotomy (exhaustive, exclusive) | **proved** (elementary limsup/liminf) |
| The M1 routing; margin only in (i); H not imported | **proved / stated** (reading of `c2-m1-c4`) |
| `V_BAD`/Euler: `C` is real; floor rows are not `DOM` | **checked** exactly + read |
| `T3` (existence); `L5'`; `H_O`; the two covers | **open** (named `sorry`s) |
| `U`, `LS` (unequal pair); t2's interval sorries | **open** (source unread / named) |

**Not shown.** `T3` coverage (the sole heavy input); `L5'` for P and a non-bounding itinerary
for O; GMPS `U` and `LS`; the two covers `F u Q u T` and `B u P u O`; t2's interval sorries.
**No node closes; `D` is still open.** `status = proved-conditional`, `strict_closed = false`.
Nothing here weakens a theorem, widens a bound, drops a case, or treats a refutation as closure
of a refuted parent.

## 8. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-x-integration-fix-t-interface-clearance.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-fix-t-interface-clearance.chem.py
uv run chemlean --evidence three_bodies/leaves/b4-x-integration-fix-t-interface-clearance.chem.py
uv run ruff check three_bodies/leaves/b4-x-integration-fix-t-interface-clearance.chem.py
uv run ruff format --check three_bodies/leaves/b4-x-integration-fix-t-interface-clearance.chem.py
```

Exact results:

* `chemlean`: `not finished (29 theorems; resting 7 on sorry, 1 on assumptions)`, no error. The
  `@main` prints the four lines recorded above it.
* `--sorries` lists exactly seven: `T3_covers_every_rational_start`,
  `the_named_P_and_O_formats_are_incomplete_unless_the_open_inputs_hold`, `the_t2_interval_sorries`,
  `gmps_uniform_control_U`, `gmps_large_symbol_ls`, `the_two_covers_F_u_Q_u_T_and_B_u_P_u_O`,
  `the_T_assembly_M1_interface_and_clearance_C_are_conditional_on_the_named_inputs`.
* `--evidence`: 21 of the 29 theorems rest on nothing but their own numbers (the dovetail truth
  table, the H_X removal, tightness, the format checks, the interval-cover model, the
  `V_BAD`/Euler counterexample, the M1 trichotomy, the H non-import). One rests on assumptions
  (`a_floor_on_every_block_is_a_floor_for_all_time`, `given d > 0`). Seven rest on `sorry`.
* `ruff check`: all checks passed. `ruff format --check`: already formatted.

Not run (as instructed): `pytest`, and `--sorries` on `general_theorem.chem.py` (no file there
was changed). No chemlean file and no old leaf was edited; only the two files of this stem were
written. Nothing is committed.
