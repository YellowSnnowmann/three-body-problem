# b4-x-integration-fix-poq-assembly: the Q relabel, and the P and O compositions proved

Group **x-integration** (cross-node completeness). Serves the three residuals the task assigns:
**x-integration-r9** (`Q = B ⊔ P ⊔ O` and the relabel of Q's OPEN badge), **-r5**
(`P1 & P2 & P3 => P`) and **-r6** (`O1 & O2 & O3 => O`). These are three of the "nine assembly
implications plus the H interface" of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 11 (r1-r10).

Program: [`b4-x-integration-fix-poq-assembly.totum.py`](b4-x-integration-fix-poq-assembly.totum.py).

**Status: proved-conditional.** The partition and the relabel are proved. The two compositions are
proved **as class-level implications** (no `sorry` in either), and the two corrections below are
proved. What is conditional is the child facts and the completeness cores, which are the
obligations of OTHER leaves and are named. `strict_closed = false`: the compositions rest on H16
(note 16) and note-41's `H`, both joins made by reading, and the children are open.

## What this pass changes (it does not repeat the earlier reduction)

The earlier version of this leaf called the child steps as `sorry`s, so each composition rested on
the very leaves it was meant to join, and it waited on the checker `CS`. This pass does three
things the earlier one did not.

1. **The compositions are proved, not assembled from `sorry`s.** Each composition is an implication
   whose hypotheses are the child *conclusions*; the only analytic step in each is one scalar
   glue, machine-checked. The child *facts* are separated out as the open conditions of section 6,
   and no composition calls them.
2. **Two corrections.** (a) The O composition is **definitional** at the class level and needs no
   checker `CS` (the earlier version waited on `CS`; `r2-g8-o-finite-cycle-rule` Theorem 1 is a
   theorem on `(N1)`-`(N5)` and `CS` is the separate certification step, o-node C1). (b) `P3`'s
   floor and `P1`'s certified prefix are **certificate-only**, not class content (the earlier
   version bundled them into the class; p-node Theorem A uses no hypothesis A).
3. **The structural point.** The two compositions are **not parallel**: the P cell is not the
   child's words, so the P composition carries the note-16 dynamics; the O cell *is* the child's
   words, so the O composition is definitional and its content is the certification.

## Joins made by reading (no program checks these)

* **J-A.** "B, O, P" are the three joint values of `(limsup S finite?, liminf S finite?)`, with `S`
  the largest distance. This is J-A of [r2-g9-t3-chazy-partition](r2-g9-t3-chazy-partition.md). The
  program checks the four-case table; that the table is about that `S` is by reading.
* **J-B.** The partition's two textbook `sorry`s (`a_connected_half_line_has_one_close_pair`,
  `the_jacobi_split_of_the_energy`) are in `r2-g9-t3-chazy-partition`; `fact_what_is_left.totum.py`
  proves the three kinds with **zero** `sorry` (its run: `ok (45 theorems; resting 44 on
  assumptions)`). Neither is reproved here.
* **J-C.** `fact_what_is_left` kind 1/2/3 are B/P/O with the same `S` (its docstring).
* **J-D.** H16, notes 15 and 16: for `S >= S0` the critical speed `v*` exists, is unique and
  continuous; the shot with `R' = v*` is the critical shot (unresolved, `R -> infinity`,
  `R' -> 0`, inner pair in the compact family, `R'^2 >= 1/R`). A hand proof whose header says it
  needs review; **the notes were not read here** (reached through `p1`, read).
* **J-E.** `p1` part (a): a crossing with `g = 0` has for its tail the critical shot
  ([p1-zero-speed-iff-gap-zero](p1-zero-speed-iff-gap-zero.md), read; its join J4 is determinism).
* **J-F.** `o1` Claim 1: `abs(D - R_k) <= r_p < a`, so the size and the leaver's distance share
  limsup and liminf ([o1-rational-peak-obstruction](o1-rational-peak-obstruction.md), read in full).
* **J-G.** `o1` Theorem A: `(limsup D infinite, liminf D finite)` is case (W) = class O (o1, read).
* **J-H.** The O rule: `(N1)`-`(N5)` give items 3 and 4 of
  [r2-g8-o-finite-cycle-rule](r2-g8-o-finite-cycle-rule.md) Theorem 1 (returns at divergent times,
  divergent peaks) with **no** checker (read; o-node C1).

## Sources, and whether read

| Source | Status |
| --- | --- |
| `LEAF_B.md`; `CONTINUE.md`; `leaves/README.md`; `B-NONH-AUDIT.md`; `ROUND2.md` | **read** |
| `r2-g9-t3-chazy-partition.md`; `fact_what_is_left.totum.py`; `p1-zero-speed-iff-gap-zero.md`; `p3-strict-limit-clearance.md`; `o1-rational-peak-obstruction.md`; `o2-visit-peak-time-lower-bound.md`; `r2-g8-o-finite-cycle-rule.md`; `r2-g8-o-close-encounter-transitions.md` | **read in full** |
| `b4-x-integration-spine.md`, `-p-node.md`, `-o-node.md` | **read** |
| notes 15, 16, 41, 143 | **not read**; used only through the leaves above (J-D, J-H) |
| Chazy 1922, Marchal-Saari 1976, McGehee, Herman, GMPS, Alekseev, Sitnikov | **quoted, not read**; nothing here rests on them |

## 1. r9. The partition is proved; Q's badge is the decision

Fix the residual `Q = {E < 0, NOHIT(x, d), no positive-speed escape}` and let `S(t) = max(r12, r13,
r23)`, the size. The classes (r2-g9-t3 section 1): **B** `limsup S < infinity`; **O** `limsup S =
infinity` and `liminf S < infinity`; **P** `liminf S = infinity`.

**Theorem 1 (partition; r2-g9-t3 (a) + J-A + J-B).** Exactly one of B, O, P holds for every forward
orbit in `Q`. The proof is a tautology on `S`: over the four pairs `(limsup finite?, liminf
finite?)`, `liminf <= limsup` rules out `(limsup finite, liminf infinite)`, and the three feasible
pairs give B, O, P. The program checks the table (`the_partition_is_the_case_split_of_the_size`)
and that the class is a function of the two limits
(`the_class_of_the_size_is_a_function_of_the_two_limits`). The only non-logical inputs are the two
textbook `sorry`s of J-B; `fact_what_is_left` proves the same three kinds with no `sorry` (J-C).

**Relabel.** `LEAF_B.md` line 33 marks Q `OPEN`. The open part is **not** the partition — the
partition is proved — but the **decision**: a finite method that, for a rational start in `Q`,
decides which of B, P, O it is. That is the object `what_is_left_is_open` asks for on this branch.
So the correct badge is:

```text
Q   Separate the remaining negative-energy motions   DECISION-OPEN (partition PROVED: Q = B ⊔ P ⊔ O)
```

`LEAF_B.md` is not edited here (the task forbids it); this is the recorded correction. The program's
`a_partition_is_not_a_decision` shows the two properties are different: a finite model where the
cells are a partition and a candidate acceptance test still fails (it accepts a point of the wrong
cell). The model does not claim the leaves' procedures are the only ones; it shows that "the cells
are a partition" does not by itself give a decision.

## 2. r5. The P composition `P1 & P2 & P3 => P`

Setting (p1, read): positive masses, `G = 1`, `E < 0`, NOHIT with floor `d`, NOPOS; `S0` the
note-16 section, `S0 >= 4a`, `a = G P0/|E|`, `P0 = m1m2 + m1m3 + m2m3`. Fix a far body `k` and its
inner pair `p`; `R_k` is the distance of `k` to the centre of `p`. A crossing of `R_k = S >= S0` is
admissible when the inner state is in the note-16 compact family with `r_p <= a`. `g = v* - R_k'`,
`v*` the critical speed (J-D). The children: **P1** an admissible outward crossing exists, with a
certified prefix (hypothesis A; `p1-certified-prefix`, status gap); **P2** `g = 0` there; **P3** the
tail clears `d`.

**Theorem 2 (composition).** `P1 & P2 & P3` for the far body `k` imply the start is of kind `P`.

*Proof.* `P2` (`g = 0`) is `R_k' = v*`. By **J-D** (H16) and **J-E** (determinism), the tail from
`t_c` is the critical shot: `R_k -> infinity`, `R_k' -> 0`, and the inner pair stays in the compact
family, so `r_p <= r` for a fixed `r`. By **J-F** (`D >= R_k - r_p`), for every bound `B`, once
`R_k >= B + r` the size `D >= B`. So `liminf D = infinity` (and `limsup D = infinity`): the cell is
`(limsup infinite, liminf infinite)`, which is class `P`. QED.

The analytic step is the glue `a_bound_pair_under_a_leaver_pushes_the_size_past_any_bound`:
`D >= R_k - r_p`, `R_k >= B + r`, `r_p <= r` give `D >= B`. Its hypotheses mention `D, R_k, r_p, B`
only. The program checks the glue and lands it in the cell (`the_P_composition_lands_in_class_P`),
with no `sorry`.

**Correction (P3 is certificate-only).** `the_P_class_ignores_the_floor_and_the_prefix` writes the P
certificate as four bits `(adm, eq, floor, prefix)` — `adm` = P1's admissible crossing, `eq` = P2's
`g = 0`, `floor` = P3's tail clearance, `prefix` = P1's certified prefix — and checks that the class
letter depends only on `adm & eq`: flipping `floor` and `prefix` never changes it. So dropping `P3`
or the prefix does not change the class; they only make the certificate finite and self-contained
(NOHIT is a `Pi^0_1` fact about the whole orbit and cannot be tested by a finite verifier, so the
total reading must carry the floor explicitly). This matches p-node Theorem A, which uses **no**
hypothesis A. So the composition is a reduction to P2's `g = 0` (the hard core c3) and to H16 — not
to the floor or the prefix.

## 3. r6. The O composition `O1 & O2 & O3 => O`

Setting (o1, read in full): `E < 0`, a gap floor `d` giving global existence, a section `S1 >= 1`,
the close-pair bound `a`. Children: **O1** the orbit returns to the section at times `s_k ->
infinity` with `D(s_k) <= S1 + a`; **O2** there are peaks `p_k -> infinity` with `D(p_k) >= M_k - a`,
`M_k -> infinity`; **O3** the transitions are validated (Theorem U of
[r2-g8-o-close-encounter-transitions](r2-g8-o-close-encounter-transitions.md)).

**Theorem 3 (composition).** `O1 & O2 & O3` imply the start is of kind `O`.

*Proof.* At a return, `D <= S1 + a` with `S1 > 0`, so `D < S1 + a + S1`, a fixed finite bound: along
the divergent return times `liminf D <= S1 + a < infinity`
(`a_return_to_the_section_keeps_the_size_finite`). At a peak, `D >= M_k - a`; for every bound `B`,
once `M_k >= B + a` the size `D >= B`, so `limsup D = infinity`
(`a_divergent_peak_pushes_the_size_past_any_bound`). The cell is `(limsup infinite, liminf finite)`,
which is class `O` (Theorem A of o1; J-G). QED.

The program checks both glues and lands them in the cell
(`the_O_composition_lands_in_class_O`), with no `sorry`, and **no checker**.

**Correction (O is definitional; `CS` and `O3` are not class content).**
`the_O_class_is_the_returns_and_peaks_cell` checks that class `O` **is** the cell `(limsup infinite,
liminf finite)` — a single cell of the lattice. This cell is exactly O1 & O2 read literally
(divergent returns give liminf finite; divergent peaks give limsup infinite). So the O composition
has **no** analytic content at the class level, unlike the P composition.
`the_O_class_ignores_the_transitions_and_the_checker` writes the O certificate as `(ret, pk, tr,
cs)` — returns, peaks, O3's transitions, the checker `CS` — and checks that the class letter depends
only on `ret & pk`. So the class never waits on `CS` (correcting the earlier version) nor on `O3`;
those are the soundness of the certificate (o-node C1, C4). The certified form is still the rule of
`r2-g8-o-finite-cycle-rule`: `(N1)`-`(N5)` give the returns and the peaks (J-H), `CS` certifies
`(N1)`-`(N5)` from boxes, and the existence of `N` is the completeness core.

## 4. The two compositions are not parallel

`the_two_compositions_are_not_parallel` checks that the P cell is `(limsup infinite, liminf
infinite)` and the O cell is `(limsup infinite, liminf finite)` — different cells. The structural
consequence:

* **P carries the dynamics.** The child's words are "an admissible outward crossing" and `g = 0`,
  not "`liminf D = infinity`". The step from `g = 0` to the cell is exactly note-16 (H16, J-D): the
  `g = 0` crossing is the critical shot. So the P composition is where the motion enters.
* **O is definitional.** The child's words (returns, divergent peaks) *are* the cell. The O
  composition's content is entirely in the certificate: that the returns and peaks are genuine (O3)
  and certified (`CS`, the rule).

This is why the two residuals have different cores (section 5): P's is an existence/dynamical
question (c3, H16); O's is a certification and membership question (the rule, `N`).

## 5. The precise obstruction

**Soundness is not completeness.** The two compositions prove SOUNDNESS: children => class. The
node needs COMPLETENESS: every rational start of kind P (resp. O) has a certificate. The program's
`soundness_does_not_give_completeness` shows the two are independent in a finite model: the empty
method is sound and not complete; the accept-all method is complete and not sound; the truth-table
method is both. So the compositions do not close the node, and the residual is the completeness
half, which is a separate obligation of the child leaves.

**P's completeness core is a computable separation.** c3-p2-s2-l1 (read): on the family `W`,
"`Delta = 0` is decidable at the crossing state" iff a computable separation `phi` exists with
`Delta != 0 => abs(Delta) >= phi`. The program's
`the_P_completeness_core_is_a_computable_separation` checks the arithmetic obstruction: on the
`d_4 -> 0` stratum (`abs(Delta_n) = 1/n`, p-node Theorem Ds) the infimum of the nonzero
`abs(Delta)` is `0`, so for every rational `phi > 0` there is an `n` with `1/n < phi` — no uniform
`phi` works. So the core is an existence question on the whole family, not a search. This is the
hard core c3.

**O's completeness core is the geometric strengthening.** O2 needs only `M_k -> infinity`. A
finite-cycle rule with one ratio `lambda > 1` gives `M_(k+1) >= lambda M_k`, i.e. `M_k >=
lambda^k M_0`: geometric growth. The program's
`the_O_completeness_core_is_the_geometric_strengthening` checks that a sub-geometric sequence
`M_k = k + 1` has `M_(k+1)/M_k = 1 + 1/(k+1) -> 1`, and for every rational `lambda > 1` there is a
`k` with `M_(k+1)/M_k < lambda`, so the rule's `(N3)` fails. So the rule form is complete only if
every rational kind-O start has the geometric strengthening of O2 (o-node C3), strictly stronger
than O2. The existence of `N` (with entry `N5`) is the other open input.

## 6. The child facts (open conditions of other leaves)

These are named `sorry`s in the program, and `the_child_facts_are_the_open_conditions` lists them.
**No composition calls any of them.**

1. `h16_radial_graph_and_unique_critical_speed` — H16, the one analytic input of the P composition
   (J-D); notes 15/16, a hand proof under review, not read here.
2. `the_admissible_crossing_is_located_P1` — P1 (hypothesis A; the prefix is `p1-certified-prefix`,
   status gap).
3. `the_tail_clearance_is_certified_P3` — P3 (H_conv, H_R, H_prefix).
4. `note_41_visit_bounds` — the O rule's `H` (note 41, not read here).
5. `the_rule_gives_the_returns_and_the_peaks` — `(N1)`-`(N5)` => returns + divergent peaks.
6. `the_checker_is_sound_CS` — `CS`, the separate certification step (needed to run the rule, not to
   draw the class).
7. `existence_of_a_rule_set_N_for_a_kind_O_start` — the O completeness core.

## 7. What is not shown, and not claimed

* **No node is closed** and **no rational start is decided** in either direction. `D` remains open.
* The P composition is conditional on H16 (a hand proof under review, J-D). The O composition's
  certified form is conditional on note-41's `H` and the rule.
* The completeness cores (the P separation, the O geometric strengthening and `N`) are open.
* `LEAF_B.md` and the sibling leaves are not edited; where a sibling is sharper (p-node Theorem A,
  o-node C1/C3, `r2-g8-o-finite-cycle-rule` Theorem 1) it is cited, not repeated.

## 8. Relation to the siblings

* The [spine](b4-x-integration-spine.md) proves the nine implications only as propositional
  identities over abstract child predicates; it can be misread as the analytic composition. This
  leaf supplies the analytic part for the three residuals the task assigns: the class-level
  implications for P and O and the partition with its relabel.
* The [p-node](b4-x-integration-p-node.md) Theorem A is the same P composition from the certificate
  side (its soundness half); this leaf states it at the class level and proves the P3/prefix
  correction.
* The [o-node](b4-x-integration-o-node.md) Theorem 1 is the same O composition from the rule side
  (a pure theorem on `(N1)`-`(N5)`); this leaf states it at the class level, proves it is
  definitional, and proves the `CS`/O3 correction.

## 9. Checks

```sh
uv run totum three_bodies/leaves/b4-x-integration-fix-poq-assembly.totum.py
uv run totum --sorries three_bodies/leaves/b4-x-integration-fix-poq-assembly.totum.py
uv run ruff check three_bodies/leaves/b4-x-integration-fix-poq-assembly.totum.py
uv run ruff format --check three_bodies/leaves/b4-x-integration-fix-poq-assembly.totum.py
```

Results. `totum` prints

```text
b4-x-integration-fix-poq-assembly: Q = B u P u O proved; P1&P2&P3 => P and O1&O2&O3 => O proved as
class-level implications (P carries H16; O is definitional and needs no checker); 7 named child sorries.
three_bodies/leaves/b4-x-integration-fix-poq-assembly.totum.py: not finished
  (26 theorems; resting 9 on sorry, 8 on assumptions)
```

`--sorries` lists exactly the seven child facts of section 6 plus the honest-status theorem
`what_is_left_for_the_poq_assembly`. The nine "resting on sorry" are those seven, the aggregator
`the_child_facts_are_the_open_conditions`, and the status theorem. **The two compositions, the
partition, the relabel, the corrections and the obstructions rest on no `sorry`.** The eight "on
assumptions" are the `given` hypotheses of the three scalar glues. `ruff check` — `All checks
passed!`; `ruff format --check` — `1 file already formatted`. No float is used; every number is an
exact fraction. `fact_what_is_left.totum.py` runs `ok (45 theorems; resting 44 on assumptions)`, so
its partition carries no `sorry` (J-B). `general_theorem.totum.py` was not touched; its sole `sorry`
`what_is_left_is_open` is unchanged. Full checks (ruff on the tree, pytest, its `--sorries`) belong
to the final judge.
