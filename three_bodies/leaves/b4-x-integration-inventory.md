# b4-x-integration-inventory: the coverage ledger for non-H Leaf B

Serves the x-integration group of the non-H fleet ("compose D and close the
coverage ledger"). It is the inventory lemma: it records what the real proof base
is, how the leaf names split between H and non-H, and where each part is indexed.
It adds no dynamics and closes no node. Parent: `LEAF_B.md` node D, the one open
step `what_is_left_is_open` (`three_bodies/general_theorem.totum.py:328`).

Program: `b4-x-integration-inventory.totum.py` (9 theorems, no `sorry`). Unlike the
first attempt, the program **reads the files**: it parses `README.md`, `ROUND2.md`,
`H-ROUND2.md`, lists `three_bodies/leaves/`, and parses `general_theorem.totum.py`
as Python. So the index-to-disk correspondence is a computation here, not a join
made by reading. The joins that do remain are listed below.

## Status

**proved-conditional. `strict_closed = false`.** Every count and every set the
ledger states is now machine-checked against the actual files by the program (the
first attempt copied the numbers in by hand). The joins that remain are listed below:
J1 (the convention for what a leaf is), J2 (which index is authoritative for which
node), J3 (the transitive `--sorries` claim behind (a)), J4 (the `CORE` notes' short
codes), and J5 (the cross-cutting pointers). No node of `LEAF_B.md` is closed, and no
`sorry` is discharged. Strict closure also needs a second-agent sound check, which
this leaf has not had.

The first attempt claimed its counts were joins J1-J5 and reported the same
status. What changed: the hand-read counts (its J1 and J4) are now computed, two of
its claims are corrected (see (b) and (c)), and the four non-H leaves with no program
are re-checked.

## Sources, and whether read

| Source | Status |
| --- | --- |
| `three_bodies/leaves/README.md` | read in full |
| `three_bodies/leaves/ROUND2.md` | read in full |
| `three_bodies/leaves/H-ROUND2.md` | read in full |
| `CONTINUE.md`, `LEAF_B.md` | read in full |
| `three_bodies/leaves/B-NONH-AUDIT.md` | read in full (this fleet, earlier stage) |
| `three_bodies/leaves/t1-hypothesis-ledger.md` | read in full |
| `three_bodies/leaves/r2-g9-t3-chazy-partition.md` | read in full |
| `three_bodies/leaves/CORE-c2-m1.md` | read in full |
| `three_bodies/leaves/CORE-c1-drift.md`, `CORE-c3-p2.md`, `CORE-c4-t3.md`, `CORE-c5-s2tail.md` | head, statement and status sections read |
| `three_bodies/general_theorem.totum.py` | read in full |
| GMPS, Chazy, Herman, Pila-Wilkie, Marchal-Saari | **not read**, only quoted by the leaves. Nothing here rests on them. |

## Joins made by reading

No program checks these; the program checks the counts and the sets.

* **J1.** What a "leaf" is. The program takes the leaf set to be the `.md` files
  an index links, minus the index and note files. It does not independently decide
  whether some other `.md` is a leaf. This is the ledger's convention, stated.
* **J2.** Which index is authoritative for a node: `README.md` for round 1,
  `ROUND2.md` for round 2 outside H, `H-ROUND2.md` for round 2 on H. The program
  reads the two `r2-*` lists and checks they partition the disk; it does not check
  that the split matches a reading of the tree.
* **J3.** The transitive `--sorries` claim behind (a). The program checks the
  file-local structure of `general_theorem.totum.py` (the only `sorry` is in
  `what_is_left_is_open`, and F2 does not reach it). That the programs it `use`s
  carry no `sorry` either is the recorded run below, not re-derived here.
* **J4.** The five `CORE-c*.md` notes name their 75 leaves by short code
  (`c1-b4`, `c4-t3-s1-l2`, ...), not by filename. The program counts the
  `c1-*`..`c5-*` files; that these are the leaves the notes mean is by reading
  the notes.
* **J5.** The cross-cutting obligations in the last section are read from
  `t1-hypothesis-ledger.md`, `r2-g9-t3-chazy-partition.md`, `CONTINUE.md` and the
  five `CORE` notes. They are pointers to other leaves' obligations, not results
  of this leaf.

## (a) F2 needs no new leaf

`LEAF_B.md` node F splits into F1, F2 (hit or positive-speed escape) and F3. In
`general_theorem.totum.py`:

* F2 is the theorem `a_hit_or_a_leaver_with_speed_to_spare_is_always_found`
  (line 280). Its body calls the same-file theorems `by_any_time_there_is_an_answer`,
  `each_kind_of_leaving_is_found`, `a_later_hit_is_decided_too`, and the used
  programs `settled_by_proof`, `for_ever_time`, `the_method_ends_by_logic`.
* The program parses the file and finds that the **only** theorem whose body calls
  `sorry(...)` is `what_is_left_is_open` (part 4, the parent). F2's same-file call
  graph is `{F2, what_is_final_is_true, by_any_time_there_is_an_answer,
  each_kind_of_leaving_is_found, a_later_hit_is_decided_too}` and never reaches
  `what_is_left_is_open`.

**Recorded run (join J3).** `check_file` on `general_theorem.totum.py` (the same
transitive work the `--sorries` command does, since `Result.unproved` gathers the
steps missing here *and* in every used theorem) returns, verbatim:

    unproved count: 1
      sorry: /.../three_bodies/general_theorem.totum.py 328 open: a finite calculation that tells, for every exact start
    F2 found: 1 F2 sorries: 0

The one `sorry` is the part-4 parent; F2 is part 3, so it is not in the list, and
its own evidence carries zero `sorry`. So F2 needs no new leaf. The transitive part
(the `use`d programs) is what this run confirms and is join J3.

## (b) The real non-H proof base

The round-1 and round-2 leaves are not in the `general_theorem.totum.py` dependency
graph; they are separate proven files, indexed only in the round indexes. Every
count below is computed by the program from the files:

| Base | Count | Where it is indexed |
| --- | ---: | --- |
| Round 1, non-H leaves linked in `README.md` | 64 | README.md |
| Round 1 leaves set aside in `ROUND2.md` | 21 | ROUND2.md ("set aside in round 1") |
| **Round-1 non-H total** | **85** | README + ROUND2 |
| Round 2, non-H `r2-*` leaves | 99 | ROUND2.md |
| Round 2, H `r2-*` leaves | 79 | H-ROUND2.md |
| Round-1 leaf with an `r2-` slug | 1 | README.md |
| Hard-core `c1-*`..`c5-*` leaves | 75 | the five `CORE-c*.md` notes |
| **Non-H leaf base so far** | **259** | — |

The program checks: README has 64 distinct leaf links; ROUND2 has 21 distinct
non-`r2-` leaf links besides README; the two are disjoint and their union has 85
members, each on disk. ROUND2's `r2-*` links (99) and H-ROUND2's (79) are disjoint,
and together with `r2-hypotheses-at-later-crossings.md` they are exactly the 179
`r2-*.md` files on disk. The `README ∪ ROUND2` leaf count is 184 = 64 + 99 + 21.

**Correction 1 (the task's wording).** The task says "the 85 round-1 non-H leaves
**and** the 21 round-1 set-aside leaves". The 21 are *inside* the 85 (85 = 64 + 21),
not on top of them; read as two disjoint groups (85 + 21 = 106) the sentence is
wrong. The task's number also omits the 174 other non-H leaves that appear only in
`ROUND2.md` (99) and the `CORE` notes (75). A group that reads "the real proof base"
as the 85 round-1 leaves alone drops 174 leaves. Corrected total: 259.

## (c) Prefix triage: which `r2-*` leaves are H and which are non-H

The round-2 leaves share group numbers `g1`..`g10`. For each group the program
checks, leaf by leaf against the two indexes, that the non-H members are exactly the
ones whose slug carries a topic marker and the H members are the rest:

| Group | Non-H marker (in ROUND2) | H (in H-ROUND2) |
| --- | --- | --- |
| g1 | `r2-g1-drift-` (8) | `r2-g1-h21-` (8) + `r2-g1-h22-` (1) |
| g2 | `r2-g2-m1-` (11) | `r2-g2-` other (9) |
| g3 | `r2-g3-s2-` (9) | `r2-g3-` other (9) |
| g4 | `r2-g4-ledger-` (10) | `r2-g4-` other (10) |
| g5 | `r2-g5-p2-` (9) | `r2-g5-` other (10) |
| g6 | `r2-g6-r-` (11) | `r2-g6a/b/c-` (10+10+12) |
| g7 | `r2-g7-f3-` (10) | none |
| g8 | `r2-g8-o-` (10) | none |
| g9 | `r2-g9-t3-` (11) | none |
| g10 | `r2-g10-textbook-` (10) | none |

The task's four markers are exactly right: `r2-g2-m1`, `r2-g3-s2`, `r2-g4-ledger`,
`r2-g5-p2` are non-H, and every other `r2-g2`/`g3`/`g4`/`g5` leaf is H. The program
also confirms the extension to g1 (`r2-g1-h21-`/`h22-` are H) and g6
(`r2-g6a/b/c-` are H), and that no `r2-*` leaf is in both indexes. The only `r2-*`
file in neither index is `r2-hypotheses-at-later-crossings`, a round-1 leaf in
README.

**Correction 2 (the first attempt's rule).** The first attempt wrote that the
naming-based round-1 non-H file set — "every `*.md` whose name starts with none of
`r2-`, `r3-`, `b4-`, `h<digit>`, `c1-`..`c5-`, nor an index name" — "is exactly the
union of the 64 README links and the 21 set-aside names; `comm` gives nothing on
either side". That is false. Three round-1 non-H leaves have slugs that collide with
later prefixes: `r2-hypotheses-at-later-crossings`, `r3-grid-approximation` and
`r4-exponent-comparison`. The naive filter gives 83, not 85. The base must be read
from the indexes, not from a prefix filter. (The program checks this: the colliding
set is exactly those three, and the rest is 82.)

## (d) The non-H ledgers that exist

* No `B-NONH-CLOSURE.md` and no `CORE-B-*.md` is on disk (the program checks).
  So there is no closure file and no `CORE-B-*` synthesis.
* What does exist as a non-H ledger: `README.md` (round 1), `ROUND2.md` (round 2
  and the set-aside), and the five `CORE-c*.md` notes (`CORE-c1-drift`,
  `CORE-c2-m1`, `CORE-c3-p2`, `CORE-c4-t3`, `CORE-c5-s2tail`) — 75 leaves between
  them. Plus this fleet's own `B-NONH-AUDIT.md`, an audit, not a closure file.
* The five notes name their 75 leaves by short code, not by filename (join J4).
  There is no complete index for them and no single non-H closure file yet.

## (e) The four non-H leaves with no program

Over every leaf named by README or ROUND2, the program finds exactly **four** with
no same-stem `.totum.py`:

| Leaf | Why it matters |
| --- | --- |
| `o1-rational-peak-obstruction` | README marks it "proved"; a hand proof with no program. |
| `o2-visit-peak-time-lower-bound` | README marks it "proved"; takes note 41's bounds as hypothesis. |
| `r2-hypotheses-at-later-crossings` | round-1 leaf; checks notes 132/178/182 by reading. |
| `s2-transversal-exit-section` | README review gap; Claim A false as written, needs H-jump. |

These four must be hand-checked; no `totum` run can check them.

## Cross-cutting obligations recorded for the group

These are the other items the group's strategy names. They are pointers to other
leaves' obligations (join J5), not results of this leaf.

* **The hidden clearance obligation C.** `t1-hypothesis-ledger.md` (section 1(c),
  section 6) shows the task's soundness statement `S(V)` is a promise statement and
  is **too weak** for D: an exact `V_BAD` satisfies `S(V)` yet a dovetailing method
  answers STAY on a start that hits (Lemma 4). What D needs is
  `S+(V) = S(V) and C(V)`, where `C(V)` is "accepted implies NOHIT for all `t >= 0`".
  The five clearance rows are `S1.TRUE_ORBIT`, `S2.FLOOR_TAIL`, `R.FLOOR_UNIFORM`,
  `M0.FLOOR_TAIL`, `P3.FLOOR_TAIL`. Neither `ROUND2.md` nor the `LEAF_B.md` tree
  names C.
* **The NOHIT/S(V) DOM conflict (Lemma U).** In this repo `NOHIT(x, d)` already is
  the floor ("every gap is at least `d` at every `t >= 0`"), so the infimum of the
  gaps is at least `d > 0` (`t1`, Lemma U, proved). Under the promise reading every
  floor row is DOM and node S looks empty; under the reading D needs, every floor row
  is the clearance row C. The two readings differ on exactly `A.DOM`, the floor rows
  and `S2.LAUNCH_IN`.
* **No synthesis, no assembly.** No leaf file imports another, and
  `general_theorem.totum.py` calls none of them. The node-composition implications the
  group must machine-check (`F1&F2&F3=>F`, `F&Q=>D`, `A&S&R&M=>B`, `S1&S2=>S`,
  `M0&M1&M2=>M`, `P1&P2&P3=>P`, `O1&O2&O3=>O`, `T1&T2&T3=>T`, `R&M<=>bounded
  diameter`, and the clearance/ledger ones) are the group's main target; sibling
  leaves `b4-x-integration-assemble-*` and `b4-x-integration-spine` attempt them.
* **Stale corrections to record.** `CONTINUE.md` (lines 122-147) lists corrections
  the leaves found but the old notes still deny. The **non-H** ones, each with the
  correcting leaf: the T3 "zero measure" sentence is false for open sets
  (`r2-g9-t3-rational-points-on-thin-sets`); the S1 distance test holds for `d <= a`,
  not `d <= 2a` (`s1-far-gaps-and-pair-identity`); the re-entry loss is `S^-3/2`, not
  `S^-2` (`m1o-reentry-same-pair-gap-floor`); no per-trip lower bound exists
  (`r2-g4-ledger-K1-per-trip-margin-loss-true-flow`); J4's pole order is false — first
  poles at 26, 29, 32, not 34, 37, 40 (`r2-g2-m1-circular-launch-j4-order-audit`);
  the grid route to R fails, `(CH)` never holds (`r2-g6-r-ch-exponent-chain`,
  `r2-g6-r-ch-alpha-below-one-or-refute`, `r4-exponent-comparison`); the literal
  enclosure-width bound is false (`r2-g10-textbook-validated-enclosure-width`). The
  **H** corrections (notes 183/184, 187, 89, the H41 chart) are out of scope here.
* **The outside-H M1 interface, with H left open.** Node M1 (`LEAF_B.md`) needs "one
  common margin on all turns for the same inner pair". Outside the polar band this is
  open (`CONTINUE.md`, hard core c2; `CORE-c2-m1.md`, statements (P) and (N)); inside
  the band it is node H, owned elsewhere. The interface the non-H side must use, from
  `t1-hypothesis-ledger.md` rows `M1.MARGIN_COMMON` and `M1.TRIP` (class K) and
  `CORE-c2-m1.md` section 1: M1 holds for one orbit iff `sup_n R_n < infinity`, where
  `R_n` is the far turn radius. A non-H lemma may assume node-M1's hypothesis (same
  nearest pair at every turn, NOHIT, one `u >= m > 0`) and must leave "H supplies a
  route for the high-angular-momentum unequal-pair case" as an open dependency. No
  non-H leaf may discharge H.

## What this leaf does and does not do

* It **does**: fix the real non-H proof base (259 leaves so far) by reading the
  files; give the exact round-1 reconciliation (85 = 64 + 21); record the prefix
  collision that a naive filter misses; give the exact H/non-H `r2-*` triage for all
  ten groups; record the absence of a closure file; list the four programless leaves;
  and record the cross-cutting obligations C and the M1/H interface.
* It **does not**: prove the 259 leaves, compose any node, or close any node. The
  one open step of `general_theorem.totum.py` stays `what_is_left_is_open`. The group's
  remaining work is the assembly layer above, not an inventory item.

## Check

    uv run totum three_bodies/leaves/b4-x-integration-inventory.totum.py
    uv run totum --sorries three_bodies/leaves/b4-x-integration-inventory.totum.py

Both print `ok (9 theorems)`; `--sorries` lists nothing, since the program has no
`sorry` and no `use`. The recorded `check_file` run behind (a) is in section (a).
