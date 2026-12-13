# b4-x-integration-t1-ledger-shape: the t1 ledger shape (r81), the equivalence refuted as vacuous, the soundness half, and V_BAD

Group **x-integration**. Owns the inventory residual **r81** ("t1 ledger") of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 11. Program:
[b4-x-integration-t1-ledger-shape.chem.py](b4-x-integration-t1-ledger-shape.chem.py)
(`uv run chemlean`: "ok (20 theorems; resting 1 on assumptions)"; `--sorries` lists nothing;
`ruff check` and `ruff format --check` clean). This second pass **replaces** the first pass's program
of the same name; nothing in the repo is edited.

## What this second pass changes

The first pass proved the shape and then asserted "the equivalence to the seven obligations is the
**load-bearing reduction**", concluding "T1 reduces to the seven obligations and to nothing else",
with one `sorry` (J-SOUND) for the soundness half. Two of those claims are **wrong**, and this pass
refutes them and puts the correct ones in their place:

1. **The equivalence, as computed, is vacuous.** The class lists `CLASSES` are *exactly* the OPEN
   rows, so on the ledger's actual statuses every class has an OPEN row and there is an OPEN row:
   both sides of the "iff" are the constant `False`. The check is `False == False`
   (`the_previous_equivalence_both_sides_are_false_on_the_data`). It carries no content beyond the
   partition.

2. **The equivalence *is* the partition, and nothing more.** For an *arbitrary* assignment of
   open/settled to the rows, "the ledger has no open row" equals "no obligation row is open and every
   base row is settled", because the obligation rows (the six classes and C) together with the base
   rows partition the forty rows. That is a propositional fact about a partition. The program checks
   it for a family of assignments
   (`the_corrected_equivalence_holds_for_a_family_of_assignments`); it holds for all of them because
   the partition holds
   (`the_obligation_rows_partition_the_ledger_so_the_equivalence_is_exactly_it`).

3. **T1 does *not* reduce "to the seven obligations and nothing else".** The soundness half needs the
   seven obligations **and** the audit interface: that the ledger is a *correct and complete* list of
   the three verifiers' hypotheses. That interface is a **reading** of the repo (the assembly layer
   the audit names as the largest unowned obligation), not a finite computation over 40 rows and not a
   mathematical gap chemlean could close. The first pass hid it inside the one `sorry`; here it is
   named outright (join **J-AUDIT**), and the `sorry` is gone because it named no step (the partition
   is now proved).

V_BAD is kept, with its dynamical join **J4** reduced from a hand fall-time integral to a repo
citation.

## Status

**reduced.** Proven exactly by the program (finite data, no float): the shape (section 2); the
corrected equivalence as the partition, checked away from the data (section 3); the IMP settled
closure and the truth propagation, the bookkeeping half of Lemma 2 (section 4); the arithmetic of
the Euler start and of V_BAD (section 5). By hand: **Lemma 2'** — given J-AUDIT, the seven
obligations give T1 (section 4). A reading: **J-AUDIT**, the interface itself.

Not shown, and correctly left open: the seven obligations `L, K, Rt, Z, E, W, C` on the true orbit
(their own lemmas, as the task directs), and the interface J-AUDIT. So this leaf supplies r81 and is
a **reduction**, not a closure: `strict_closed = false` (the seven rows are open and J-AUDIT is a
read join).

This leaf does not edit or contradict
[b4-x-integration-fix-t1-ledger-rows](b4-x-integration-fix-t1-ledger-rows.md) (which also cites r81
and r82), [b4-x-integration-ledger-rows](b4-x-integration-ledger-rows.md) or
[b4-x-integration-verifier-ledger](b4-x-integration-verifier-ledger.md): the four leaves agree on the
data, and the correction here is to how the equivalence is *described*, not to the data.

## Sources, and whether I read them

| Source | Status |
| --- | --- |
| `LEAF_B.md`, whole file | read |
| `t1-hypothesis-ledger.md` and `.chem.py`, whole files | read |
| `b4-x-integration-fix-t1-ledger-rows.md` and `.chem.py`, whole files | read |
| the first pass's `b4-x-integration-t1-ledger-shape.md` and `.chem.py` | read (superseded here) |
| `B-NONH-AUDIT.md`, section 11 and the totals | read |
| `leaves/README.md`, `ROUND2.md`, `CONTINUE.md` | read |
| `t1-invariant-set-induction.md`, whole file | read |
| `general_theorem.chem.py` lines 1 to 120 and 300 to 340 | read |
| `the_end_state.chem.py` lines 1 to 40 (the NOHIT convention, line 11) | read |
| `tree_shapes_that_stay.chem.py` header, `what_happens`, `with_no_spin_they_all_meet`, `an_exact_start_gets_its_answer` | read; the basis of J4 |
| `for_ever_cases.on_a_line_with_energy_below_zero_they_collide` | docstring read, proof not (J5) |
| `settled_by_proof.c_says_nothing_after_T` (a worked collinear example) | read, as a check on J5 |
| `fact_what_is_left` (energy 0 grows without bound) | quoted from `general_theorem`, not re-read (J-E0) |
| `fact_a_central_motion_exists`, `fact_a_motion_exists` | headers read; **not used** now (the first pass's hand integral is dropped) |
| notes 132, 178, 182 (the Rt rows), GMPS, Herman, Chazy, McGehee | **not read**, quoted by `LEAF_B.md` / the siblings; nothing here rests on them |
| chemlean `docs/specs/language.md`, `sorry.md`, `every-case.md` | read |

## Joins made by reading, not by any program

* **J-ROW.** Each row `(id, promise status, total status)` is a reading of `LEAF_B.md`, of
  `t1-hypothesis-ledger.md` and of the siblings' headers; a status is a claim about the repo, not a
  theorem. Which rows state one obligation (`CLASSES`) is likewise a reading. The program checks only
  the shape: ids, IMP links, counts, the partition and the corrected equivalence.
* **J-NOHIT.** `NOHIT(x, d)` is `r12, r13, r23 >= d` for all `t >= 0` (`the_end_state.chem.py`
  line 11). The task's domain is `D0 = {E < 0, NOHIT, no positive-speed escape}`. By
  `t1-hypothesis-ledger` Lemma U, NOHIT is itself a floor, so under the promise every floor row is
  DOM and the five floor rows of the total reading are the clearance obligation C.
* **J-AUDIT.** The interface the soundness half needs and does not show: the forty rows are a
  correct and complete list of the hypotheses of the three composite verifiers' soundness proofs,
  with the stated statuses (a CHK row is a check on *this* x, a DOM row holds on the domain, a CON
  row sits inside a valid proof by contradiction, a LEAF row is a sibling leaf's claim, an IMP row
  follows from an earlier settled row). This is exactly the x-integration assembly obligation
  (B-NONH-AUDIT r1-r10): a reading of `general_theorem.chem.py`, not a finite step. The first pass's
  `sorry` J-SOUND was this reading *plus* the partition; the partition is proved here, so nothing is
  left to mark.
* **J4.** The Euler start hits before `t = 2`. Its algebraic facts are checked; that it *hits* is read
  from the repo's own shape theorem — the at-rest Euler line (equal masses at -1, 0, 1, mass ratio 1
  = Euler's ratio, no spin) is a shape start with `e < 0`, `h = 0`, so
  `tree_shapes_that_stay.with_no_spin_they_all_meet` gives that all three meet at once, hence the
  smallest gap falls below `d`. This replaces the first pass's hand homothetic reduction and fall-time
  integral, which is not used.
* **J5.** Every collinear start with `E < 0` collides
  (`for_ever_cases.on_a_line_with_energy_below_zero_they_collide`; docstring and the worked example in
  `settled_by_proof` read, the proof not). Only the repo's collinear V_BAD needs it; the
  point-verifier `V_BAD^pt` does not.
* **J-E0.** Energy exactly 0 gives a size that grows without bound, hence not STAY
  (`fact_what_is_left`, quoted). Only the last refinement of V_BAD needs it.

## 1. The ledger, as data

Forty rows, each a hypothesis of a component of one of the three composite verifiers of T1 (a `stay`,
a `parting`, an `oscillating` verifier; `t1-hypothesis-ledger` section 1(a)). Columns: the id; the
status under the promise reading `S(V)`; the status under the total reading `S+(V)`. Statuses as in
`t1-hypothesis-ledger` section 1(b): CHK a check on this exact x is in the repo; LEAF a sibling leaf
claims it; IMP the row is implied by an earlier settled row; DOM true on the domain of the soundness
statement; CON the hypothesis of a proof by contradiction; DROP no soundness proof uses it; OPEN no
check is known. "Only assumed" means **OPEN**. The data is the list `ROWS` in the program, copied from
`t1-hypothesis-ledger.chem.py`; it matches `b4-x-integration-fix-t1-ledger-rows.chem.py`.

## 2. The shape, exactly

The program computes, over the data and nothing else:

* `the_ledger_has_forty_rows_with_unique_ids_and_every_component_has_a_row` — 40 rows, unique ids,
  the component set `{A,S1,S2,R,M0,M1,M2,P1,P2,P3,O1,O2,O3}` covered.
* `in_both_readings_every_imp_row_points_back_to_an_earlier_settled_row` — every `IMP:t` names a row
  **above** it that is not OPEN, CON or DROP: no circular implication, none leaning on an open row.
* `the_promise_open_rows_are_the_declared_fifteen` — the promise-open set is exactly `OPEN_PROMISE`
  (15).
* `the_total_open_rows_are_those_fifteen_and_the_five_clearance_rows` — the total-open set is
  `OPEN_PROMISE + CLEARANCE` (20).
* `the_two_readings_differ_only_in_the_domain_row_and_the_floor_rows` — the columns differ only in
  `A.DOM`, `S1.FLOOR_LEG`, `S2.FLOOR_FINITE`, `S2.LAUNCH_IN` and the five clearance rows.
* `the_six_letters_and_clearance_partition_the_twenty_open_rows` and
  `the_promise_open_rows_are_exactly_the_six_letters` — L, K, Rt, Z, E, W together are the 15
  promise-open rows, and with `CLEARANCE` the 20 total-open rows, with no overlap.

## 3. The equivalence is the partition — and the computed "iff" is vacuous

The first pass's two theorems `the_ledger_statement_holds_in_the_promise_reading_iff_the_six_letters_hold`
and `..._in_the_total_reading_...` compared `_no_row_only_assumed(col)` with
`all(_holds(col, CLASSES[k]) ...)`. Both are boolean functions of the *statuses*, and the class lists
are exactly the OPEN rows, so:

* `the_previous_equivalence_both_sides_are_false_on_the_data` — `_no_row_only_assumed` is `False`
  (there are OPEN rows) and `all(_holds(col, CLASSES[k]))` is `False` (every class has an OPEN row),
  in both readings. The "iff" is the constant `False == False`. **This is the refutation of the first
  pass's framing**: the equivalence, as computed, says nothing about the obligations.

The correct statement is a statement about *goals* (= sets of rows), not about the data:

> **The corrected equivalence.** For every assignment of open/settled to the forty rows, "the ledger
> has no open row" **iff** "every obligation row is settled and every base row is settled", where the
> obligation rows are the six classes and `C`, and the base rows are the rest.

*Proof.* The obligation rows and the base rows are disjoint and cover the forty rows
(`the_obligation_rows_partition_the_ledger_so_the_equivalence_is_exactly_it`). A conjunction over a
disjoint cover is the conjunction of the parts; so `all rows settled` is `all base settled and all
classes settled and all C settled`. QED. The program checks the partition and checks the identity on a
family of assignments — nothing open, all obligation rows open, every single row open, every class
open, `C` open, the promise and total data, a base row open with a class
(`the_corrected_equivalence_holds_for_a_family_of_assignments`). At the all-settled assignment both
sides are `True`, so the check is not vacuous; and it holds for *all* assignments by the partition.
The identities are exact because the partition is exact.

The consequence is sharp: the equivalence carries the *content of the partition* and nothing about
the orbit. So the "load-bearing reduction" is the **partition**, not the identity; and the partition
is a reading of the repo's obligation structure (J-ROW), which the program only verifies internally
(the lists are the data).

## 4. The soundness half (Lemma 2), with its interface named

**Lemma 2'.** *Assume J-AUDIT (the ledger is a correct and complete list of the verifiers'
hypotheses, with the stated statuses) and that the seven obligations `L, K, Rt, Z, E, W, C` hold.
Then T1's soundness half holds: every accepted certificate implies its stated answer.*

*Proof.* By the corrected equivalence (section 3) every one of the forty rows is discharged: the base
rows by their status (CHK a check on this x, DOM true on the domain, CON a valid assumption, LEAF a
sibling leaf's claim, DROP unused), and the obligation rows by the hypothesis. An IMP row is
discharged from its earlier settled target
(`the_imp_relation_adds_no_row_that_is_not_already_settled_in_either_reading`,
`the_truth_of_the_base_rows_propagates_to_every_imp_row`): the settled closure of the ledger is
exactly the non-OPEN rows, and truth propagates from the base rows to every settled row. So every
hypothesis of each composite verifier's soundness proof is true, and the verifier's conclusion
follows. QED. The two cited program theorems are the finite bookkeeping; the step "each status really
delivers its fact" is exactly J-AUDIT.

**What this is and is not.** It is *not* a proof that T1 holds: it is a reduction of T1's soundness
half to `(J-AUDIT) + (the seven obligations)`. The seven obligations are open and owned by their own
lemmas. It is also the place where the first pass's `sorry` went: the `sorry` was the composition of
J-AUDIT (a reading) with the partition (now proved), so it named no *step* — hence no `sorry` in this
program, and the interface appears among the joins instead.

## 5. V_BAD: the promise reading `S(V)` is not enough

The task's `S(V)` is a **promise**: for every `x` in `D0` and every witness `w`,
`V(x, w) = accept(k)` implies `kind(x) = k`. `D0` contains NOHIT. But the parent
`what_is_left_is_open` covers **every** exact start with energy 0 or below, including starts outside
`D0`, and the repo's verdicts are not promise verdicts. `V_BAD` shows `S(V)` constrains nothing off
`D0`.

**The verifier.** On an exact start `x` with `E(x) < 0`, `V_BAD(x, w)` accepts STAY iff every place
and every velocity lies on the line through the first two places; it ignores `w` and is an exact
rational test (cross products zero, `v_bad` in the program).

**`S(V_BAD)` holds (join J5).** Every start `V_BAD` accepts is collinear with `E < 0`, so two bodies
collide (`for_ever_cases`), so the smallest gap passes below `d`, so NOHIT fails and `x` is not in
`D0`. `S(V_BAD)` speaks only of `x` in `D0`, so it holds with nothing to show.

**The Euler start.** Masses 1, 1, 1 at -1, 0, 1 on one axis, at rest, `G = 1`, `d = 1/1000`. Checked
exactly: squared gaps 1, 4, 1 all above `d^2`; centre at the origin and at rest; `E = -5/2 < 0`; each
acceleration is `-(5/4)` times the place, a central configuration with pull `lambda = 5/4`; `V_BAD`
accepts it; the t = 0 gaps 1, 2, 1 are at least `d`.

**Lemma 4.** There is a verifier `V` with `S(V)` true, and an exact start `x` with `E < 0` that hits,
such that a method that runs every verifier with the empty witness before it has searched for hits up
to `t = 2` answers STAY on `x`. So "`S(V_j)` for every `j`" does not give a right decision procedure,
and `C(V_j)` is needed as well: **`S+(V)` is required**.

*The priority step, exact.* At stage 0 the dovetailer asks `V_BAD` with the empty witness: it accepts
STAY. The hit search at stage 0 reaches only `t = 0`, where the gaps are `1, 2, 1 >= d`, so it finds
nothing; the true hit is at some `0 < t < 2`, which that stage-0 search never reaches
(`v_bad_accepts_the_euler_start_and_the_time_zero_gaps_are_all_at_least_d`, with **J4** that the
Euler start hits). A "hit search first at each stage" does not save it: the stage-0 hit search is at
`t = 0`.

*Two refinements.* The **point-verifier** `V_BAD^pt` accepts STAY iff `x` is exactly the Euler start;
then `S(V_BAD^pt)` needs only **J4**, not J5, and is wrong on `x*` by the same priority step. The
**energy-0 verifier** accepts STAY iff `E(x) = 0`; on `D0` (where `E < 0`) it accepts nothing, so
`S(V)` holds with **no join**, while on an `E = 0` start with gaps at least `d` at `t = 0` it answers
STAY and the size grows without bound (J-E0) — this variant refutes only a dovetailer that does not put
the hit search first.

*Conversely.* If `S+(V_j)` holds for every `j` and the hit and escape searches are sound, then every
answer a dovetailer gives is true, whatever the order of its stages (each answer comes from a sound
search or an accepted pair). So `S+(V_j)` for every `j` is exactly what T1 must supply for D, which is
the sense in which `S+` is required.

## 6. What is shown, what is not

Shown **exactly** by the program (20 theorems; no float): the ledger shape (section 2); the corrected
equivalence as the partition, checked away from the data (section 3); the IMP closure and the truth
propagation (section 4); the arithmetic of the Euler start and of `V_BAD` (section 5); plus Lemma U
pointwise (`given`-based).

**Refuted:** the first pass's two claims — that the computed equivalence is the load-bearing reduction
(it is the vacuous constant `False == False`) and that T1 reduces to the seven obligations and to
nothing else (it needs J-AUDIT as well).

By hand: **Lemma 2'** (given J-AUDIT, the seven obligations give T1). By reading: `J-ROW`, `J-NOHIT`,
`J-AUDIT`, `J4`, `J5`, `J-E0`.

Not shown: the seven obligations `L, K, Rt, Z, E, W, C` on the true orbit; the interface J-AUDIT. No
rational start is decided either way.

## 7. Checks

* `uv run chemlean three_bodies/leaves/b4-x-integration-t1-ledger-shape.chem.py` — prints
  `t1 ledger shape (second pass): 40 rows, 15 open (promise) / 20 (total); obligation rows = 20, base
  rows = 20; previous iff is the constant False = False: True; V_BAD accepts the Euler start = STAY;
  status=reduced`, then `ok (20 theorems; resting 1 on assumptions)`.
* `uv run chemlean --sorries ...` — prints the run line and `ok (20 theorems; resting 1 on
  assumptions)`, and **no** gap entry: there are no `sorry` steps. (The one "on assumptions" claim is
  `a_gap_that_is_not_a_hit_...`, a `given`-based pointwise step, not a gap in the leaf's own
  argument.) `--no-sorry` exits 0.
* `uv run ruff check` on the program — "All checks passed"; `uv run ruff format --check` —
  "1 file already formatted".

Full ruff, pytest and `--sorries` on `general_theorem.chem.py` belong to the final judge.
`LEAF_B.md`, the README, `CONTINUE.md` and the earlier leaves were not edited.
