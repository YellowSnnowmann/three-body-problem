# b4-x-integration-assemble-top: the two top-level implications, the semantic cover, and the obstruction

Group **x-integration** of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 11. Residual id
**x-integration-r1** (the first of the nine assembly implications; touches **r2** and **r23**).
This is the top of the assembly: it states the two implications that turn the separate non-H
leaves into a proof of every non-H `LEAF_B` obligation, and proves them **by calling the
already-proved facts**, so that the only step not shown is the one open parent,
`what_is_left_is_open`. Program:
[b4-x-integration-assemble-top.chem.py](b4-x-integration-assemble-top.chem.py). Kind:
integration / assembly. It adds no dynamics.

**Status: proved-conditional. `strict_closed = false`.** The two implications are stated and proved:
`F1 & F2 & F3 => F` by the AND-node identity with the three route facts called as proved theorems,
and `F u Q => D` by the sub-cover `(F or Q) -> (F or Q or T)` with F and Q called and D called as the
parent `sorry`. The program has **no `sorry` of its own**; `--sorries` lists exactly one step,
`what_is_left_is_open` (the parent). This revision goes beyond the first version in three ways that
the first version hid, and none of them closes a node:

1. **F1 is split honestly.** F1 = (exact-sign decider) & (finite tracking). The tracking is called
   (proved); the decider is the a1-a4 field-sign programme, **open**, and is carried as a named input
   atom rather than falsely claimed by calling the route facts (join J2). Implication I is therefore
   *not* overstated.
2. **The semantic cover is proved.** Every E <= 0 start is decided by the F2 route or lies in the
   residual where `fact_what_is_left` gives the three kinds (E < 0) or all-part (E = 0). The spine
   kept this cover as a named `sorry`; at the semantic level it is the law of excluded middle plus the
   two called facts, and section 5 machine-checks it.
3. **The precise obstruction is proved.** The sub-cover schema `(F or Q) -> (F or Q or T)` does
   **not** entail D's content `(F and Q and cover) -> D` (section 6, a machine-checked
   counterexample). So `F u Q => D` is reached **only by calling D**, and the assembly is a
   bookkeeping layer: D's content — an effective cover and the clearance C — is exactly what stays
   open.

## Sources, and whether read

| Source | Status |
| --- | --- |
| `LEAF_B.md` (tree lines 27-57; "D to Q"; B/M/P/O/T rows) | **read** (whole) |
| `CONTINUE.md`; `three_bodies/leaves/README.md`; `B-NONH-AUDIT.md` section 11 and the closing | **read** |
| `three_bodies/general_theorem.chem.py` | **read** (whole) |
| `three_bodies/fact_what_is_left.chem.py` | **read** (whole) |
| `t1-hypothesis-ledger.md`; `t1-hypothesis-ledger.chem.py` (Lemma U, Lemma 4, the `V_BAD` model) | **read** (whole) |
| `b4-x-integration-spine.md`; `b4-x-integration-assemble-top.{md,chem.py}`; `b4-x-integration-fix-d-b-top.md` | **read** |
| `chemlean/docs/specs/language.md`; `chemlean/docs/specs/sorry.md` | **read** (whole) |
| Chazy 1922, Marchal-Saari 1976, McGehee, Herman, GMPS, Turing 1936 | **quoted / cited, not read** in this session. Nothing here rests on them: the obstruction's recursion-theoretic content is a named known fact, and only its propositional shadow is machine-checked. |

No float run is used as proof. Every number in the program is an exact fraction or a truth value.

## Joins made by reading

No program checks these; the program checks the identities, the theorem calls, and the models.

* **J1. Each node IS the conjunction (resp. union) of its `LEAF_B.md` children.** The program checks
  the resulting propositional identities over every truth assignment; it does not check that the
  reading of the tree is right. Source: `LEAF_B.md` lines 27-57. Child lists: `F = F1 & F2 & F3`,
  `D = F u Q u T`, `Q = B u P u O`.
* **J2. F1's exact-sign decider is a join by reading.** The sign of `E` is decided by clearing the
  square roots and grouping by square-free part (a1 `sqrt_independence`), with the multiquadratic
  reduction (a2-a4) and the finite tracking (a1-a7/t1). Those leaves are **conditional on their own
  open textbook `sorry`s** (a1 `sqrt_independence`, a6 Tarski-Seidenberg, a7 validated enclosure), so
  the program does **not** call them: it carries the decider as the named atom `F1_DECIDER` and calls
  only the tracking (`by_any_time_there_is_an_answer`, `above_zero_energy_the_method_ends`). The
  exact-sign decider stays an input of the F node, named here.
* **J3. `F u Q => D` holds as the union-node sub-cover, not as an implication to content.** D is
  *defined* as `F u Q u T`, so `(F or Q) -> (F or Q or T)` is valid; but section 6 shows this schema
  does not entail D's content, so the call of D is load-bearing. The full cover `F u Q u T` needs the
  effectiveness of the cover (T3), and that is open.
* **J4. The clearance `C` is inside D.** The hidden obligation C (that an accepting verifier prove
  `NOHIT(x, d)` for all `t >= 0`) is the total reading of T1; it is part of D's own words ("a finite
  calculation that **tells**"), not a separate premise of this file. Section 7 gives its model.

## 1. The tree, and the two implications

`LEAF_B.md`'s root is `D` ("Decide every required fate in finite time"), the parent `sorry`
`what_is_left_is_open`. Its children are `F`, `Q`, `T`; `Q`'s children are `B`, `P`, `O`; `F`'s
children are `F1`, `F2`, `F3`. The two top-level implications are

    (I)   F1 & F2 & F3  =>  F
    (II)  F u Q         =>  D.

The neighbour files state these only as propositional identities over truth assignments
(`b4-x-integration-spine` section 2) or with local named `sorry`s for the premises
(`b4-x-integration-assemble-t-rm` part II, `b4-x-integration-assemble-poq`,
`b4-x-integration-fix-d-b-top`). This file *calls* the proved theorems.

## 2. The facts the two implications call

| Node | Statement | The proved fact it calls | Rests on `sorry`? |
| --- | --- | --- | --- |
| F1-tracking | finite tracking | `general_theorem.by_any_time_there_is_an_answer` (part 1) and `...above_zero_energy_the_method_ends` (part 2) | no |
| F1-decider | exact sign of `E` | the a1-a4 field-sign programme | **open input** (J2), carried as `F1_DECIDER`, not called |
| F2 | hit or positive-speed escape | `general_theorem.a_hit_or_a_leaver_with_speed_to_spare_is_always_found` (part 3) | no |
| F3 | zero-energy classification | `fact_what_is_left.what_is_left_at_zero_energy` | no |
| Q | negative-energy three kinds B, P, O | `fact_what_is_left.the_three_kinds_below_zero` | no |

* **F2.** Part 3 rests, exactly as the general theorem names them, on the `fact_*` programs:
  `fact_someone_leaves`, `for_ever_escapes`, `the_loner_is_found`, `for_ever_parting`,
  `fact_the_pair_returns`, and the search facts `settled_by`/`for_ever_time`. It rests on no `sorry`.
* **F3.** `what_is_left_at_zero_energy` is the `E = 0` half: no hit, no positive-speed escape, all
  three part, all speeds from the common centre tending to 0. No `sorry`. The *clearance* half of F3
  (`f3_clearance_of_parabolic_orbits`, open) is the hidden obligation C, inside D (J4).
* **Q.** `the_three_kinds_below_zero` is the `E < 0` half: bounded (B), a leaver with speed tending
  to 0 (P), or oscillatory (O). No `sorry`. So the residual **partition** `Q = B u P u O` is proved;
  only the **decision** among B, P, O is open, and that decision is D.

## 3. Implication I: `F1 & F2 & F3 => F`

**Theorem `F1_and_F2_and_F3_give_F`.** F is the AND node `F1 & F2 & F3`, so the implication is the
node identity (`every_and_node_is_the_conjunction_of_its_children`, checked over every truth
assignment) together with the three route facts, each a call of a proved theorem. **Proved**, up to
J1 (the tree reading) and J2 (F1's decider, which is not called but named). The decider being open is
why this is conditional, not closed.

## 4. Implication II: `F u Q => D`, and where its content ends

**Theorem `F_union_Q_gives_D`.** The route cases F hold (implication I), the negative-energy partition
Q holds (`the_three_kinds_below_zero`), the sub-cover `(F or Q) -> (F or Q or T)` is checked, and D is
the one open parent, called here. Read as a propositional schema, `F u Q => D` is the tautology
`(F or Q) -> (F or Q or T)` (D is the union `F u Q u T`); its content is not that tautology but the
parent D, whose statement (a finite method that decides the residual, covering every start and
proving its own clearance) is exactly the one open step. So the implication reduces to
`what_is_left_is_open`, and nothing else of it is unshown — **but** the reduction is a call, not a
derivation, and section 6 makes that precise.

## 5. The semantic cover (new)

**Theorem `the_e_zero_domain_is_covered_by_the_routes_or_the_residual`.** Every exact start with
`E <= 0` lies in one of:

* the **F2 route** — a hit or a positive-speed escape is found, which ends the method
  (`a_hit_or_a_leaver_with_speed_to_spare_is_always_found`, called);
* the **residual with E < 0** — the three kinds B, P, O (`the_three_kinds_below_zero`, called);
* the **residual with E = 0** — all three part (`what_is_left_at_zero_energy`, called).

The split between the first and the rest is the sentence `found := a hit or a positive-speed escape is
found`; the two branches are exhaustive and disjoint because `{found, not found} = {False, True}`,
checked here for both truth values. In the residual branch the two called facts apply. This is the
**semantic** cover: it says the alternatives exhaust the domain, not that any branch is **decidable**.
The spine named this cover a `sorry` (`f_and_q_cover_every_start`, `b_p_o_partition_the_residual`); at
the semantic level it is proved here (law of excluded middle plus the two called facts). What is
**not** proved is effectiveness.

## 6. The precise obstruction (new)

**Theorem `the_subcover_schema_does_not_entail_d`.** Write the sub-cover schema proved in section 4 as
`SC(f, q, t) := (not (f or q)) or (f or q or t)`. It does **not** entail D's content, written
`(f and q and cover) -> d`:

* `SC(True, True, True)` holds (checked);
* the assignment `f = q = t = cover = True, d = False` satisfies `SC` and falsifies the content
  (checked: a counterexample assignment exists).

So `F u Q => D` is reached **only by calling D** (`D_what_is_left`). It is not a consequence of the
assembly identities. This is the exact sense in which the first version's "file with a single open
step" is true as bookkeeping and empty as content: the assembly is a bookkeeping layer, and what D
actually needs — an **effective** cover (a finite calculation telling which branch a start is in) and
the clearance C — is outside it. In particular the recursion-theoretic content is the classical one:
a partition into kinds does not entail a decider among them (Turing 1936; the general statement is
`t3-necessary-semidecidability` Theorem 1, which characterises a decision method as exactly the
r.e.-ness of B, P, O). Only the propositional shadow is machine-checked here; that named fact is
**cited, not read**, and nothing else rests on it.

**The honest reduction (`the_assembly_reduces_to_the_named_open_inputs`).** D holds once the four
open inputs hold, each named and none claimed:

| Open input | Where it lives |
| --- | --- |
| F1's exact-sign decider (the a1-a4 field-sign programme) | J2; a1, a2-a4, a6, a7 |
| the decision among B, P, O at E < 0 (the partition is proved) | node Q; the leaves of B, P, O |
| the T layer — T1 (soundness, with C), T2 (finiteness), T3 (coverage) | node T; t1, t2, t3 |
| the effective cover (a finite calculation telling the branch) | T3; `t3-necessary-semidecidability` |

## 7. The NOHIT / S(V) / DOM conflict and the clearance C (new)

**Theorem `the_promise_reading_admits_a_wrong_accept_and_the_total_reading_excludes_it`.**
Under this repository's reading `NOHIT(x, d)` already says every gap is at least `d` at every
`t >= 0` (`the_end_state.chem.py` line 11), so every floor row is `DOM` by definition: that is
t1 Lemma U, and under the promise reading S(V) node S has nothing to prove. But the repository's
verdicts are **not** promise verdicts. Model two starts: `a` in `D0` (true kind STAY) and `b` outside
`D0` (true kind HIT), and a verifier `V_bad` that answers STAY on both, ignoring its witness.

* `S(V_bad)` — every accepted kind on an in-`D0` start is right — **true** (only `a` is in `D0`, and
  its answer is right);
* `C(V_bad)` — every accepted start is in `D0` — **false** (`b` is accepted and is not in `D0`);
* `S+(V_bad) = S and C` — **false**; and a dovetailer that runs `V_bad` answers STAY on `b`, whose
  true kind is HIT: wrong.

So the promise reading S(V) does not make the method right, and the **total reading** `S+ = S and C`
is what D needs. `C` — that an accepting verifier prove `NOHIT(x, d)` for all `t >= 0` — is the
hidden obligation, and it is inside D (J4). The general statement is `t1-hypothesis-ledger` section 1
and Lemma 4 (read); this is its checked model (the ledger's own `V_BAD` is the Euler start, section 3
of that file).

## 8. What is shown, and what is not

| Piece | Status |
| --- | --- |
| F1-tracking, F2, F3, Q hold, by calling the proved facts | **proved** (theorem calls, no `sorry`) |
| F = F1 & F2 & F3; D = F u Q u T; Q = B u P u O (the identities) | **checked** (truth assignments) |
| `F1 & F2 & F3 => F` | **proved** (identity + the called facts) |
| `F u Q => D` as a sub-cover schema; D = the parent `sorry` | **proved** (sub-cover) / **called** (D) |
| the semantic cover of the E <= 0 domain | **proved** (LEM + the called facts) |
| the obstruction: the sub-cover schema does not entail D's content | **proved** (counterexample) |
| the NOHIT / S(V) / C reconciliation | **proved** (finite model) |
| F1's exact-sign decider (a1-a4) | **open input** (J2); its own leaves carry open `sorry`s |
| the parent `what_is_left_is_open` | **open** (the one `sorry`) |
| the effective cover (T3) and the clearance C | **open**, inside D (J4) |

**Not shown.** The parent `what_is_left_is_open`; F1's exact-sign decider a1-a4 (join J2); the
effective cover and the clearance C; the decision among B, P, O; and every leaf obligation under F1's
decider. **No node closes and `D` is still open.** `status = proved-conditional`,
`strict_closed = false`. Nothing here weakens a theorem, widens a bound, drops a case, or treats a
refutation as closure of a refuted parent (the obstruction refutes only the *reading* of the sub-cover
as a proof of D's content, not D).

## 9. Checks

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b4-x-integration-assemble-top.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-assemble-top.chem.py
uv run ruff check three_bodies/leaves/b4-x-integration-assemble-top.chem.py
uv run ruff format --check three_bodies/leaves/b4-x-integration-assemble-top.chem.py
```

Exact results:

* `ruff check`: **all checks passed**; `ruff format --check`: **1 file already formatted**.
* `chemlean`: `not finished (14 assertions, 15 theorems; resting 7 on sorry, 18 on assumptions)`,
  exit 0, no error. Nothing is false; the "on sorry" count (7) is the claims that call the parent
  (`D_what_is_left`, `F_union_Q_gives_D`, `the_two_top_implications`,
  `the_assembly_reduces_to_the_named_open_inputs`, and the three asserts that call them), and the "on
  assumptions" count (18) is the `given(...)` hypotheses of the called facts.
* `--sorries` lists exactly **one** step, the parent itself:

  ```text
  three_bodies/general_theorem.chem.py:328: theorem 'what_is_left_is_open'
    to show: open: a finite calculation that tells, for every exact start with energy of 0 or below,
      whether the three stay within some size, or one leaves with no speed to spare, or one swings
      out for ever
    waiting for it: assert F_union_Q_gives_D(), assert the_two_top_implications(),
      assert the_assembly_reduces_to_the_named_open_inputs(), theorem 'D_what_is_left',
      theorem 'F_union_Q_gives_D', theorem 'the_two_top_implications',
      theorem 'the_assembly_reduces_to_the_named_open_inputs'
  ```

  So the program has no `sorry` of its own, and the only step it leaves is the one open parent
  `what_is_left_is_open` (line 328 of `general_theorem.chem.py`). This is the task's check, and it
  holds.

Not run (as instructed): `pytest`, and `--sorries` on `general_theorem.chem.py` (no file there was
changed). No chemlean file and no old leaf was edited; only the two files of this stem were written.
Nothing is committed.

## 10. Residual IDs

**Covered: x-integration-r1** — the assembly implication `F1 & F2 & F3 => F`, proved by calling the
proved facts (F1's decider named open), plus the top implication `F u Q => D` identified with the
parent `sorry` and its content boundary made exact by the obstruction.

**Also touched: x-integration-r2** (`F u Q u T => D`, the full cover): the semantic cover is proved
and the missing piece is named as the **effective** cover (T3); and **x-integration-r23** (the
zero-sorry F2 search and the F3 classification are called as the F node's premises).

**Left open, named:** the parent `what_is_left_is_open`; the exact-sign decider a1-a4 (join J2); the
effective cover (T3); the clearance C (J4); the decision among B, P, O. The remaining x-integration
residuals (r3-r22, r24-r99) are the leaf obligations themselves, held open and listed in
`B-NONH-AUDIT.md` section 11.
