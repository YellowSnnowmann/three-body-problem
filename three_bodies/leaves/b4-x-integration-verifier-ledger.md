# b4-x-integration-verifier-ledger: the T1/T2 ledger in the total reading

Integration leaf for nodes T1 and T2 of [LEAF_B.md](../../LEAF_B.md). Covers the inventory
residuals **x-integration-r11** (clearance C), **-r81** (the T1 ledger) and **-r84** (the T2
finite check) of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 11. Companion program:
[b4-x-integration-verifier-ledger.chem.py](b4-x-integration-verifier-ledger.chem.py).

**Status: reduced.** This is the soundness join that turns the separate certificates into a
method, and it is not finished. It binds the three composite verifiers `V_B, V_P, V_O` to the
witness formats of [t2-finite-checkability-of-witnesses](t2-finite-checkability-of-witnesses.md),
proves that the soundness statement each verifier needs is **exactly** the conjunction of the
seven open obligations `L, K, Rt, Z, E, W, C` of [t1-hypothesis-ledger](t1-hypothesis-ledger.md),
shows the five floor rows are the clearance obligation `C` and can never be hidden as DOM, and
shows that the named P and O formats cannot be shown complete — that residual is passed to the
T3 alternative, not claimed as T2 closure. No node T1, T2 or T3 closes. `status=proved` and
`strict_closed=true` would need every obligation shown with no `sorry` and no read-only join;
that is false here and is reported false.

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J-ledger.** Each status in the 40-row ledger is my reading of `LEAF_B.md`, the sibling
  leaves' statements and the CORE notes; the program checks only the shape (ids, the IMP links,
  the OPEN lists, and the class partition). This is inherited from `t1-hypothesis-ledger`, not
  re-derived.
* **J-nohit.** `NOHIT(x, d)` means `r12, r13, r23 >= d` for all `t >= 0`; read in
  `the_end_state.chem.py` line 11 and `negative_energy_tree.chem.py` line 9. It is itself a
  floor, so the floor rows are clearance, not a hypothesis.
* **J-formats.** The witness formats `F_B` (D3/D4), `F_P` (D2/D3 inside `V0`), `F_O` (D4') and
  the infeasibility theorems 5, 6, 7, 8, 9 and Prop 4.1 are taken from `t2-finite-checkability`
  as written. I re-read its sections 1 to 8. The three-body lift being polynomial (its J1) and
  the Taylor recurrence (its J2) are **not** re-derived.
* **J-cost.** The per-check operation counts (a Taylor step at most `n m p (N+2)^3` interval
  operations; an identity at most `C(n+deg, deg)`; an LDL^T `O(r^3)`; a box inclusion
  `O(k log k)` per coordinate; bit size `(3N+4)` times the witness's) are `t2` Theorem 6, read.
  The program checks only that each is finite and positive.
* **J-classes.** That the six kind classes `L, K, Rt, Z, E, W` and the clearance class `C` are
  seven separate obligations, and that no `sorry` discharges `C`, is a reading.
* **J-dovetail.** `t2-dovetail-semidecision` is read: `D` is a semi-decision whose only two
  inputs are `H_S` (soundness of every accepted pair) and `H_X` (disjointness of the answers).
  This file supplies `H_S` as a reduction; `H_X` is the kind split of section 4. Textbook joins
  1 and 2 there (a step-bounded simulation is decidable; the witness lists are finite) are not
  re-proved.
* **J-chazy.** That `B, P, O` partition the promise set `X` is `r2-g9-t3-chazy-partition`,
  read (its two textbook sorries not re-derived).
* **J-impossibility.** `Q_P` and `Q_T` (parabolic infinity; quoted, **not read**) and `H_O`
  (empty interior of `A_O`; open, **not read**) are used only inside the P and O impossibility
  and are named as such.

| Source | Status |
| --- | --- |
| `LEAF_B.md`, all of it; `CONTINUE.md`; `leaves/README.md`; `B-NONH-AUDIT.md` section 11 | read |
| `t1-hypothesis-ledger.{md,chem.py}` | read in full |
| `t2-finite-checkability-of-witnesses.md`, sections 1 to 8 | read |
| `t2-dovetail-semidecision.md` | read |
| `r2-g9-t3-coverage-reduction.md`, `r2-g9-t3-parabolic-witness-L5prime.md`, `r2-g9-t3-chazy-partition.md` | read (statements and joins) |
| `CORE-c4-t3.md`, `CORE-c3-p2.md` (verdicts) | read |
| `b4-x-integration-zero-energy.md`, `b4-s2-tail-b4-finite-m0-ledger-join.md`, `c5-s2tail-B3/B5` | read |
| `general_theorem.chem.py` (`what_is_left_is_open`, the classification docstring), `the_end_state.chem.py` line 11, `negative_energy_tree.chem.py` line 9 | read |
| notes 15, 16, 41, 143, 178, 182 | **not read**; only as quoted by the leaves above |
| McGehee, Robinson, Baldoma-Fontich-Martin (parabolic infinity); Chazy 1922 | **quoted, not read.** Only inside the P/O impossibility |

No float run is used as proof. Every number in the program is an exact fraction or an integer.

## 1. The lemma, stated precisely

The task asks to close the T1/T2 ledger in the total reading: for each of the three composite
verifiers prove `accept(k) => NOHIT(x,d) for all t >= 0`, exclusion of a positive-speed escape,
and the kind implication `accept(k) => kind k`; discharge the clearance obligation `C` and all
20 OPEN rows through `L, K, Rt, Z, E, W`; specify decidable finite witness formats and their
checking costs; prove witness existence on every rational start of each fate (including `L5'`
for P and a non-bounding itinerary for O); and if a named format is incomplete, prove that
impossibility and pass it to T3 rather than claim T2 closure.

The honest reading of "close" is a **soundness join**: give the three verifiers, prove that each
one's acceptance implies a true answer given the seven named obligations, and prove that
completeness (witness existence) is exactly the open half T3, with a proof of impossibility for
the P and O formats as named. That is what this file does.

Fix a start `x` (exact rational masses, places, velocities), `G = 1`, hit distance `d > 0`, and
energy `E(x) <= 0`. Let `S(t)` be the largest of the three gaps. Define

* `X = {x : E(x) < 0, NOHIT(x,d), no escape with positive limit speed}` (the promise set);
* `B`: `limsup_t S(t) < infinity`; `O`: `limsup_t S(t) = infinity`, `liminf_t S(t) < infinity`;
  `P`: `liminf_t S(t) = infinity`.

By J-chazy, `X = B |_| P |_| O`. The three outputs are `STAY, PARTING, SWINGING`.

## 2. The three verifiers

A verifier is a machine `V(x, W)` on a pair (start, finite witness string). Three composites,
each running its components in order and accepting when all pass:

| Verifier | Answer | Components | Note |
| --- | --- | --- | --- |
| `V_B` | `STAY` (kind B) | A, S1, S2, R, M0, M1, M2 | safe and bounded |
| `V_P` | `PARTING` (kind P) | P1, P2, P3 | final zero-speed escape |
| `V_O` | `SWINGING` (kind O) | O1, O2, O3 | arbitrarily large returns |

The program checks (`the_three_verifiers_partition_the_thirteen_components`,
`every_row_belongs_to_exactly_one_verifier`) that the thirteen components are partitioned among
the three verifiers and that every one of the 40 rows carries a component of exactly one
verifier. So an accepted answer of `V_j` is assembled only from rows of `V_j`.

There are **two readings**, as in `t1-hypothesis-ledger`:

* `S(V_j)`: for every `x in X_0` (the promise) `V_j(x,W) = accept(k)` implies `kind k`. This is
  the task's statement; it is a promise problem.
* `S+(V_j) = S(V_j) and C(V_j)`, where `C(V_j)`: for every exact `x` with `E(x) < 0`,
  `V_j(x,W) = accept(k)` implies `x in X_0`, i.e. `NOHIT(x,d)` and no positive-speed escape.
  This is what the decision procedure `D` needs.

The program checks the two readings agree off the floor rows:
`under_the_promise_the_open_rows_are_the_declared_fifteen` (15) and
`under_the_total_reading_the_open_rows_are_those_and_the_five_clearance_rows` (20). The extra
five are `CLEARANCE = {S1.TRUE_ORBIT, S2.FLOOR_TAIL, R.FLOOR_UNIFORM, M0.FLOOR_TAIL,
P3.FLOOR_TAIL}`; `the_five_clearance_rows_are_open_only_under_the_total_reading` checks that
these are exactly the rows that are not OPEN under the promise but are OPEN under the total
reading (one DROP, four DOM).

## 3. The seven obligations

The 15 promise-OPEN rows state six obligations `L, K, Rt, Z, E, W`; the 5 clearance rows state
`C`. They are the classes of `t1-hypothesis-ledger` section 6. The program checks the partition
(`the_six_kind_classes_partition_the_fifteen_promise_open_rows`,
`the_seven_classes_partition_the_twenty_open_rows_of_the_total_reading`).

| Class | Rows | What it needs |
| --- | --- | --- |
| **L** next launch admitted | S2.NEXT_LAUNCH, M1.REENTRY_LAUNCH, P1.LAUNCH | a finite exact certificate that the next outward launch is in the admitted set |
| **K** one margin for every trip | M1.MARGIN_COMMON, M1.TRIP, M2.FINITE_CHANGES | one `u > 0` and one constant set bounding every turn, across pair changes (no summing of per-trip losses) |
| **Rt** R at every crossing | R.TRIP, R.SPACE_EQUAL_MASS | the note 132/178/182 hypotheses at every later crossing, and the equal-mass space case |
| **Z** no more excursions | M0.RADIUS_ALL_TIME | a finite check that no later passage beyond `S1` happens |
| **E** zero-speed departure | P2.EQUALITY, P2.EXACT_STATE | an exact test of equality at the critical speed, or another finite proof of speed tending to 0 |
| **W** exact infinite itinerary | O1.ITINERARY, O1.RETURNS, O2.PEAKS_UNBOUNDED, O3.TRANSITIONS | a finite rule forcing infinitely many returns with unbounded peaks |
| **C** clearance (TOTAL only) | S1.TRUE_ORBIT, S2.FLOOR_TAIL, R.FLOOR_UNIFORM, M0.FLOOR_TAIL, P3.FLOOR_TAIL | inside each accepting `V`, `NOHIT(x,d)` for all `t >= 0` |

The program checks how the 20 open rows split over the verifiers
(`the_twenty_open_rows_split_twelve_four_four_over_the_three_verifiers`: `V_B` 12, `V_P` 4,
`V_O` 4) and that the clearance class splits 4 to `V_B` and 1 to `V_P` with none to `V_O`
(`the_clearance_class_splits_four_to_v_b_and_one_to_v_p`): an itinerary certificate carries its
own floor, so O has no separate clearance row.

## 4. The soundness join

**Theorem (verifier soundness as a reduction).** For each `j in {B, P, O}`, `S+(V_j)` is
equivalent to the conjunction of the obligations carried by `V_j`'s rows:

* `V_B`: `L_B and K and Rt and Z and C_B`, where `L_B, C_B` are the `V_B` shares of `L, C`;
* `V_P`: `L_P and E and C_P`;
* `V_O`: `W`.

*Proof.* `S+(V_j)` says every accepted pair has the true kind and `NOHIT`. `V_j` accepts when
all its components pass, and each component's hypotheses are its rows. The rows of `V_j` under
the total reading are, by section 3, the disjoint union of its kind-class rows and its clearance
rows. The kind-class rows of `V_j` are `L_B, K, Rt, Z` (for `V_B`), `L_P, E` (for `V_P`), `W`
(for `V_O`); the clearance rows are `C_B, C_P`. The program checks the two set identities
(`v_b_open_rows_are_its_kind_classes_plus_its_clearance_rows`,
`v_p_open_rows_are_e_and_l_plus_its_clearance_row`,
`v_o_open_rows_are_exactly_the_itinerary_class_w`) and that the joined rows are all 20
(`the_kind_implication_for_each_verifier_is_the_conjunction_of_its_open_rows`). So `S+(V_j)` is
exactly its conjunction. QED.

The kind implication is the `L, K, Rt, Z, E, W` part; clearance is `C`. The exclusion of a
positive-speed escape is part of `x in X_0`: for `STAY` and `SWINGING` it is the definition
(kind B has finite limsup, kind O has finite liminf), and for `PARTING` it is
`negative_energy_tree` 4.3 (a found escape is `HE`, never `PE` or `OS`), read. So no verifier
needs a separate escape row.

**What this does and does not give.** It gives the join: *given* the seven obligations, each
`V_j` is sound in the strong (`S+`) sense. It does **not** prove any obligation; they are the
named open rows. In particular it does not hide the floor rows: they are `C`, shown next.

## 5. Clearance `C` is a real obligation; the floor rows are not DOM

`t1-hypothesis-ledger` Lemma 4 refutes the promise reading as sufficient. The program re-checks
its counterexample exactly. `V_BAD` accepts `STAY` iff every place and velocity is collinear
with the first two places; it reads `x` only. Every start it accepts is collinear with `E < 0`,
hence collides (read), hence is not in `X_0`, so `S(V_BAD)` holds vacuously. The Euler start
(masses `1,1,1` at `-1,0,1`, at rest, `G = 1`, `d = 1/1000`) is valid, has gaps `1,2,1 > d`,
energy `-5/2`, and is central with pull `5/4`; it is homothetic, and its scale falls through `d`
before `t = 2` (`4/(2 lambda) = 8/5 < 4`). The program checks all of this
(`the_euler_start_is_valid_at_rest_with_negative_energy_and_gaps_above_the_hit_distance`,
`v_bad_accepts_the_euler_start`, `the_euler_start_hits_before_time_two`,
`accept_does_not_imply_nohit_for_a_promise_sound_verifier`). So a promise-sound verifier accepts
a start that hits: `accept` does **not** imply `NOHIT`, `C` is a separate obligation, and
`the_floor_rows_cannot_be_reclassified_as_dom` records that no correct total reading can turn the
five clearance rows into DOM — doing so makes `C` vacuous and readmits `V_BAD`.

This is the point the task names: clearance becomes an explicit theorem of the method, and no
floor row is hidden as DOM.

## 6. The witness formats and their checking cost

Each verifier reads a finite witness string over `Q`, parses it, and runs a fixed finite list of
checks (`t2-finite-checkability` Theorem 6, read).

| Verifier | Witness fields | Infinite-time part discharged by | Checking cost |
| --- | --- | --- | --- |
| `V_B` (`F_B`) | family label; start box `Y_0`; either a closed graph of boxes (D4) with floor and diameter checks, or a barrier (D3) with polynomials and Gram matrices | floor for all `t` (S), bounded diameter (R, M) | one Taylor step `<= n m p (N+2)^3` interval ops; identity `<= C(n+deg,deg)`; LDL^T `O(r^3)`; inclusion `O(k log k)` per coord |
| `V_P` (`F_P`) | chain P1 to the crossing tube; exact part P2 (D2 Darboux identity, or exact state); tail certificate P3 (a D3 barrier on `Omega_out`, a rational bound on the radial speed, a floor for the remaining pair) | whole future | as `V_B`, plus one polynomial identity for P2 |
| `V_O` (`F_O`) | chain to the first return section; itinerary rule (D4' contracting family); floor on every tube; Jacobi change-of-pair map per transition | infinitely many returns, peaks diverge | as `V_B` per tube, times the number of tubes in the finite description |

The program checks that each per-check bound is finite and positive and rises with the witness
size (`one_validated_step_costs_at_most_nmpN_cubed_interval_operations`,
`a_chain_costs_at_most_steps_times_the_step_bound`,
`the_bit_size_of_a_check_does_not_accumulate_over_the_chain`,
`the_cost_of_a_parse_a_identity_an_ldlt_and_a_box_inclusion_is_finite`,
`the_verifier_is_total_with_the_product_bound_of_the_theorem_six`). So `V_j(x, W)` halts on
every pair and `"V_j accepts within s steps"` is a total, decidable predicate of `(j, x, W, s)`.
The bit size of every number `V_j` handles is at most `(3N+4)` times the largest bit size in `W`,
so the cost is a product, not a sum: no accumulation over the chain.

## 7. Completeness is T3; the P and O formats cannot be shown complete here

Sections 4 to 6 give the checking half. The **existence** half — every rational start of each
fate has a witness — is T3 and is open ([CORE-c4-t3.md](CORE-c4-t3.md)). For the named P and O
formats an impossibility holds, so T2 closure is impossible for them and the residual passes to
T3:

* **O (robust format).** If a `F_O` witness has full boxes (a family `Z(b)`) whose chain enters
  the interior, then `A_O` has nonempty interior (`t2` Theorem 9); `H_O` (open) says `A_O` has
  empty interior. Both premises cannot hold, so the robust format accepts nothing
  (`the_robust_o_format_accepts_nothing_under_empty_interior`). A finite graph of boxes never
  certifies O either: it bounds the diameter (`t2` Prop 4.1;
  `a_finite_graph_of_boxes_never_certifies_o`). The only finite O format left is the
  non-bounding itinerary (D4').
* **P.** `t2` Theorem 8 (from `Q_P`) makes `A_P` empty-interior; Theorem 7 (from `Q_P, Q_T`)
  rules out every invariant hypersurface. So a P witness needs an invariant algebraic variety
  `V0` of codimension at least 2 through `x` lying in `W^s`. Whether one exists for a rational
  start is `L5'`, open ([r2-g9-t3-parabolic-witness-L5prime](r2-g9-t3-parabolic-witness-L5prime.md)).
  The program records both exclusions in one truth table
  (`the_p_format_needs_a_codimension_two_variety_and_the_hypersurface_part_accepts_nothing`).

So `the_named_p_and_o_formats_are_incomplete_unless_the_open_inputs_hold` records: for these
formats, completeness for P and O is not shown, and is shown impossible unless `L5'` holds (P)
or `H_O` fails (O). That is passed to the T3 alternative (a different format, or a hardness
result), **not** claimed as T2 closure. `Q_P, Q_T, H_O` are quoted, not read; nothing else rests
on them.

## 8. The join to the proved dovetail

`t2-dovetail-semidecision` proves a semi-decision `D` that enumerates `(j, W)` by length, runs
each `V_j(x,W)` for `s` steps, and returns the first acceptance. Its claims (halts iff some pair
accepts; correct answer when it halts; answer independent of scan order) rest on exactly two
inputs: `H_S`, soundness of every accepted pair, and `H_X`, disjointness of the answers. The
program shows the conjunction structure (`the_dovetail_needs_exactly_the_soundness_join_and_the_kind_split`).

* `H_S` is this file's section 4: `accept => NOHIT and not-ESC and kind`, reduced to
  `L, K, Rt, Z, E, W, C`.
* `H_X` is the kind split of section 9: `(ls fin, li fin) -> B`, `(ls inf, li fin) -> O`,
  `(ls inf, li inf) -> P`, and the fourth pattern is impossible
  (`the_kind_split_is_exhaustive_and_exclusive`). Given `H_S`, no start is accepted by two
  verifiers (`a_sound_verifier_cannot_certify_two_kinds_on_the_same_start`).

So with `H_S` and `H_X` the method is a sound semi-decision, and it is a decision exactly when
T3 supplies totality. `D` never waits for one failed search to delay another: a failed search of
`V_j` is cut off at each stage and another `V_j'` that has a witness is found.

## 9. What is shown, and what is not

| Piece | Status |
| --- | --- |
| Verifier partition, row counts, two readings | **checked** (program) |
| The seven classes partition the 20 open rows; the 15/5 split | **checked** (program) |
| `C` is real; the floor rows cannot be DOM | **checked** + read (`V_BAD`, Euler start) |
| The soundness join `S+(V_j)` = its obligation conjunction | **proved** as a reduction (section 4) |
| The kind split is exhaustive and exclusive (`H_X`) | **checked** (program) |
| Witness formats and finite checking cost (Theorem 6) | **read**; finiteness **checked** (program) |
| P/O impossibility for the named formats | **checked** truth tables on the **read** t2 theorems |
| The join to the dovetail (`H_S`, `H_X`) | **proved**; `D` is a semi-decision |
| `L, K, Rt, Z, E, W, C` (the seven obligations) | **open** |
| T3 completeness; `L5'`; a non-bounding O itinerary | **open** (T3 alternative) |

`status = reduced`, `strict_closed = false`. The join, the bookkeeping, the cost finiteness and
the impossibility are shown; the seven obligations and T3 are the named open inputs. Nothing
here weakens a theorem, widens a bound, drops a case, or treats the impossibility as closure of
a parent.

## 10. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-x-integration-verifier-ledger.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-verifier-ledger.chem.py
uv run ruff check three_bodies/leaves/b4-x-integration-verifier-ledger.chem.py
```

Recorded exactly:

* `uv run chemlean`: `not finished (35 theorems; resting 1 on sorry, 5 on assumptions)`, no
  error. The 5 on assumptions are the five `given` blocks of the cost model (section 6).
* `--sorries`: lists exactly one `sorry`, `the_verifier_ledger_is_sound_conditional_on_the_seven_open_obligations`, whose text names the seven obligations and T3.
* `--evidence`: 24 of the 35 theorems rest on nothing but their own numbers (the ledger and
  partition checks, the kind split, the `V_BAD`/Euler counterexample, the cost arithmetic, the
  P/O truth tables). No float run.
* `ruff check`: all checks passed.

Not run (as instructed): `pytest`, and `--sorries` on `general_theorem.chem.py` (no file there
was changed). No chemlean file and no old leaf was edited; only the two files of this stem were
written. Nothing is committed.
