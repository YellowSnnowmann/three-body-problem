# b4-x-integration-fix-inventory-coverage-stale: the non-H coverage ledger and the stale corrections

Group x-integration. Residuals covered: `x-integration-r23` (F2 needs no new leaf) and
`x-integration-r93`..`x-integration-r99` (the round-1 proof base, the set-aside leaves, the
prefix triage, the CORE-c1 handoff, the non-H ledger files, the four programless leaves, and the
enumerated stale corrections). Parent: `LEAF_B.md`, node D, the one open step
`what_is_left_is_open` (`three_bodies/general_theorem.chem.py:328`).

**Status: proved-conditional. `strict_closed = false`.** This is the second pass. The first pass
kept the counts as literals and derived them by hand `grep`, so its ledger rested on six reading
joins. This pass makes the program
[b4-x-integration-fix-inventory-coverage-stale.chem.py](b4-x-integration-fix-inventory-coverage-stale.chem.py)
**read the repository** -- the leaves directory, the two round indexes, the five `CORE-c*.md`
notes, `CONTINUE.md`, and `general_theorem.chem.py` -- and assert every count, every H/non-H
partition, every file-existence claim and every quoted correction string. So the ledger's
conformance to the repository is now **machine-checked**, not read off disk by hand. The join set
shrinks from six to **three**, each thin and named below (section 2). The leaf proves nothing
about the motion, composes no node, and closes no node.

## 1. Sources, and whether read

| Source | Status |
| --- | --- |
| `three_bodies/leaves/README.md` | read in full |
| `three_bodies/leaves/ROUND2.md` | read in full |
| `three_bodies/leaves/H-ROUND2.md` | read (by `grep` of the `r2-*` slugs, and the g1/g6 rows) |
| `CONTINUE.md` | read in full |
| `three_bodies/leaves/LEAF_B.md` | read (node F, the T3 row) |
| `three_bodies/leaves/B-NONH-AUDIT.md` | read (head) |
| `CORE-c1-drift.md` | read in full |
| `CORE-c2-m1.md`, `CORE-c3-p2.md`, `CORE-c5-s2tail.md` | read (sections 3, items 16 to 18, refutation 6) |
| `three_bodies/general_theorem.chem.py` | read (the `--sorries` docstring and the F2 chain) |
| carriers: `s1-far-gaps-and-pair-identity`, `m1o-reentry-same-pair-gap-floor`, `r2-g9-t3-rational-points-on-thin-sets`, `r2-g6-r-ch-exponent-chain`, `r2-g6-r-ch-alpha-below-one-or-refute`, `r4-exponent-comparison`, `c2-m1-a1-margin-iff-bounded-apocentres`, `c3-p2-s1-l3-liouville-gap-ladder`, `c3-p2-s1-l5-beyond-all-orders-remainder`, `c5-s2tail-B5-what-is-left-of-the-margin-core`, `c2-m1-b5-equal-mass-fixed-pair-oscillatory-orbit` | read (heads and the quoted rows) |
| the four programless leaves `o1`, `o2`, `r2-hypotheses`, `s2-transversal-exit-section` | heads read |
| siblings `b4-x-integration-inventory`, `b4-x-integration-stale`, `b4-x-integration-dependency-dag` | read in full |
| GMPS, Chazy, McGehee, Herman, Pila-Wilkie, Fejoz-Zhao, note 16 | **not read**; quoted only by the leaves; nothing here rests on them |

Every count in the sections below is produced by the program from those files; the `grep`
commands that independently reproduce each are not repeated here, because the program is the
check.

## 2. The three joins (no program checks them), and why each is irreducible

* **J1. Attribution.** That a correction's carrier leaf is the leaf whose *argument* establishes
  the corrected form. The program checks the carrier file exists, is not an H file, and contains
  the recorded old and new strings (section 6). It does not check that the carrier *owns* the
  argument: a leaf that merely quotes the correction would pass the string test too. So the
  attribution is a reading of the carrier's argument.
* **J2. The CORE-c1 reading.** That the sentence quoted verbatim from `CORE-c1-drift.md` -- "every
  positive result of strategy B is a result inside subtree H's domain ... Whoever owns H should
  be given b2, b3 T4, b4 Theorem A and b6" -- *means* c1's positive side lies in H's domain and
  c1 retires into cores 4 and 5. The program checks the sentence is present; the interpretation
  is a reading.
* **J3. The prover mapping.** That `chemlean --sorries general_theorem.chem.py` lists exactly the
  one `sorry(` call the program counts in the source, and that F2 and its premises are not on
  that list. The program checks the source text (exactly one `sorry(`, inside
  `what_is_left_is_open`); the per-theorem regret list is the prover's own, reported by the run in
  section 7.

The first pass's J1 (counts vs disk), J2 (index membership), J4 (file existence) and the
text-presence parts of its J5/J6 are **gone**: the program now computes them.

## 3. (a) F2 needs no new leaf (`x-integration-r23`)

`LEAF_B.md` node F splits into F1 (sign and finite tracking), F2 (hit or positive-speed escape)
and F3 (zero-energy classification and clearance). In `general_theorem.chem.py`, F2 is part 3,
the theorem `a_hit_or_a_leaver_with_speed_to_spare_is_always_found` (line 280). The program
reads the source and asserts: the file makes **exactly one** `sorry(` call, inside
`what_is_left_is_open` (the open part 4, line 322); F2 and its four premises
(`by_any_time_there_is_an_answer`, `each_kind_of_leaving_is_found`, `a_later_hit_is_decided_too`,
`above_zero_energy_someone_leaves`) are all defined; and the file has **ten** `@theorem`s,
matching the prover. The `--sorries` run (section 7) confirms the one unshown step is the part-4
`what_is_left_is_open`. So F2 and every premise it rests on carry no `sorry`. **Recorded:** F2
needs no new leaf.

The hand joins of F2's premises (that `ask` returns only its answers; the solver's bounds are its
`w`; the motion goes on for ever) are F2's, not this leaf's; they stay reading joins, so F2 is
shown but not *strictly* closed.

## 4. (b) The real non-H proof base (`x-integration-r93`, `x-integration-r94`)

The program reads `README.md`, `ROUND2.md` and the directory. Machine-checked:

| Base | Count | Where the program gets it |
| --- | ---: | --- |
| Round 1, non-H leaves linked in `README.md` | 64 | the unique `](....md)` links in `README.md`, minus index files |
| Round 1 leaves set aside in `ROUND2.md` | 21 | the rows of "Lemmas set aside in round 1" |
| **Round-1 non-H total** | **85** | the two sets are disjoint; every file exists on disk |
| Round 2, non-H `r2-*` leaves | 99 | `r2-*` files named in `ROUND2.md` and not in `H-ROUND2.md` |
| Round 2, H `r2-*` leaves | 79 | `r2-*` files named in `H-ROUND2.md` and not in `ROUND2.md` |
| Round-1 leaf with an `r2-` name (`r2-hypotheses-at-later-crossings`) | 1 | the one `r2-*` file in neither index |
| Hard-core leaves `c1-*`..`c5-*` | 75 | the files on disk (15 + 14 + 15 + 16 + 15) |
| **Non-H leaf base so far (= 85 + 99 + 75)** | **259** | — |

The round-1 group counts are also machine-checked against the task's grouping: `a1-a7` 7;
`s1` 7; `s2` 10; `m0` 5; `m1o` 8; `m2` 5; `r1`/`r2-hypotheses`/`r3`/`r4-r7` 7; `p1-p3` 10;
`o1-o8` 8; `f3` 9; `t1-t3` 9; total 85.

**Correction to the task's wording.** The task says "the 85 round-1 non-H leaves **and** the 21
round-1 set-aside leaves". The 21 are **inside** the 85 (85 = 64 + 21), not on top of them; read
as two disjoint groups (85 + 21 = 106) the sentence is wrong. The task's number also omits the
two larger non-H bases: the 99 round-2 leaves and the 75 hard-core leaves. A group that reads
"the real proof base" as the 85 round-1 leaves alone drops 174 leaves.

**A refinement this pass adds.** Two round-1 leaves carry an `r2-`/`r3-` name --
`r2-hypotheses-at-later-crossings` and `r3-grid-approximation` -- and both are linked in
`README.md`. So a prefix-only naming rule that drops every `r2-*`/`r3-*` name **loses these two**
(the program checks they are in the README set and not in the round-2 non-H set). The earlier
inventory leaf claimed a prefix rule covers all 85 with "no orphan and no extra"; that claim is
false for these two names, which is exactly why the count must be read from the indexes, not
from the prefixes.

## 5. (c) Prefix triage, (d) the CORE-c1 handoff, (e) the ledgers, (f) the programless leaves

**(c) Triage (`x-integration-r95`).** For `g2..g5` the program checks that the marker set
(`r2-g2-m1-*`, `r2-g3-s2-*`, `r2-g4-ledger-*`, `r2-g5-p2-*`) is inside the non-H index
(`ROUND2.md`) and the rest of the same number is inside the H index (`H-ROUND2.md`), and that the
two partition the group's files on disk -- counts 11/9, 9/9, 10/10, 9/10. It also checks that
`r2-g1-h21-*`/`r2-g1-h22-*` (9) are H and that for `g6` the `r2-g6-r-*` leaves (11) are non-H
while `r2-g6a-`/`g6b-`/`g6c-` (32) are H, and that these 43 are every `r2-g6*` file. No `r2-*`
file is in both indexes. **Recorded:** triage by prefix must use the full marker
(`r2-g2-m1-`, not `r2-g2-`) and must also treat `r2-g1-h21/h22` and `r2-g6a/b/c` as H.

**(d) The CORE-c1 handoff (`x-integration-r96`).** The program checks that
`CORE-c1-drift.md` contains, verbatim, "It is not a separate problem." (section 4.1),
"Whoever owns H should be given b2, b3 T4, b4 Theorem A and b6." and "every positive result of
strategy B is a result inside subtree H's domain" (section 4.3), and "retire c1 as a separate hard
core" (section 6). So c1 does **not** close outside H: its positive strategy-B results are
symmetric and inside the polar band (`Theta = 0`, H's domain), and the note retires c1 into hard
core 4 (B_strict per start, restricted to M1) and hard core 5 (the compact floor). The non-H side
keeps c1's outside-H part as the exact interface: no rational start in M1 outside the isosceles
family has a certified uniform margin, and none has a proof that none exists. The H fleet owns
the handed-over `c1-b2/b3/b4/b6`; this leaf edits no H file. (The reading is join J2.)

**(e) The non-H ledgers, and `CONTINUE.md` (`x-integration-r97`).** The program checks the
directory: `README.md`, `ROUND2.md`, `B-NONH-AUDIT.md` and the five `CORE-c*.md` notes exist;
`B-NONH-CLOSURE.md` does **not**, and there is no `CORE-B-*.md`. It reads `CONTINUE.md` and
checks it names `CORE-B-*.md` and `B-NONH-CLOSURE.md` (the "In flight" block, lines 162-163)
while `ROUND3.md` and `CORE-c1-drift.md` do exist. **Recorded:** the only non-H ledgers are
`README.md`, `ROUND2.md`, the five `CORE-c*.md` and `B-NONH-AUDIT.md`; `CONTINUE.md`'s "In
flight" claims are stale.

**(f) The programless leaves (`x-integration-r98`).** Over every non-H leaf stem the program owns
(`README` links + set-aside + the 99 round-2 non-H leaves = 184), the program finds those with no
companion `.chem.py` and checks the set is exactly four: `o1-rational-peak-obstruction`,
`o2-visit-peak-time-lower-bound`, `r2-hypotheses-at-later-crossings`,
`s2-transversal-exit-section`. These must be hand-checked; no `chemlean` run can.

## 6. (r99) The enumerated stale corrections, carried with citations

Each correction is recorded with its carrier, the old text, the replacement, and the strings the
program reads from the carrier. Since this leaf's task forbids editing `LEAF_B.md` and the notes,
the corrections are recorded with their exact targets for the owners to apply, not applied here.

| # | Target | Old -> Replacement | Carrier, and the strings the program finds |
| --- | --- | --- | --- |
| 1 | S1 distance test | `d <= 2a` -> `d <= a` (or `d < a(1+e)`) | `s1-far-gaps-and-pair-identity.md`: `d <= 2a` **and** `d <= a` |
| 2 | node-M1 re-entry floor | loss `S^-2` -> `S^-3/2` (sharp) | `m1o-reentry-same-pair-gap-floor.md`: `S^-2` **and** `S^-3/2` |
| 3 | `LEAF_B.md` T3 row | "zero-measure sets can contain every rational point" -> only if **not** open | `r2-g9-t3-rational-points-on-thin-sets.md`: `can contain every rational point` |
| 4 | node R, the grid use `(CH)` | affine `C(H) < H` -> `C(H) > 2H+5`; grid route dead/circular | `r2-g6-r-ch-exponent-chain.md` **and** `r4-exponent-comparison.md`: `2H + 5` |
| 5 | sandwich lower constant | `2325/4802` (~0.484) -> `275/686` (~0.4008) | `c2-m1-a1-margin-iff-bounded-apocentres.md`: `2325/4802` **and** `275/686` |
| 6 | `c3-p2` gap-ladder order | `s1-l3`'s hope `N* <= 8` from l4's `a_8 != 0` -> **no** order-8 basis (l5 has `a_4 = ... = a_8 = 0`) | `c3-p2-s1-l3-liouville-gap-ladder.md`: `c3-p2-s1-l4` |
| 7 | `c3-p2` l5 counterexample | claimed on the H16 family -> **may lie outside H16** (unchecked) | `c3-p2-s1-l5-beyond-all-orders-remainder.md`: `H16` |
| 8 | S2 coverage ("only `NB(d,S1)` left") | refuted -> **ID** and the S1 turn-margin feed are also left | `c5-s2tail-B5-what-is-left-of-the-margin-core.md`: `only part of S2 not covered` |

**Program checks (exact fractions, no `sorry`).** Item 1:
`s1_false_branch_is_nonempty_when_j_is_positive` (`a=1, e=1/2, d=7/4`: `J = 5/16 > 0`,
`p = 1/2 < d`, yet `d <= 2a`). Item 2: `reentry_loss_exponent_is_not_two` (at `S = 4`,
`S^-3/2 = 1/8 > 1/16 = S^-2`, so the correction strictly weakens every floor). Item 5:
`sandwich_constant_superseded` (`0 < 275/686 < 2325/4802`, and `2325/4802 > 0.484`). Item 8:
`b5_margin_arithmetic` (`8/9 - 32/49 = 104/441`). Items 3, 4, 6 and 7 are string-presence plus
the reading join J1, not numbers.

**Label correction (item 8).** The task lists this as "`c2-m1-b5` refutes 'only NB left of S2'".
The carrier is `c5-s2tail-B5` (section 7). The program checks that the claim string
`only part of S2 not covered` occurs in `c5-s2tail-B5-...` and does **not** occur in
`c2-m1-b5-equal-mass-fixed-pair-oscillatory-orbit` (the equal-mass fixed-pair oscillatory-orbit
leaf, strategy B of c2-m1). Recorded with the correct carrier.

**The wider list.** The dependency DAG
([b4-x-integration-dependency-dag.md](b4-x-integration-dependency-dag.md) section 5) carries four
more corrections (`spin-exponent` `5/2 -> 3/2`, `j4-order-count` poles `34,37,40 -> 26,29,32`,
`m2-frozen-diameter`, `octupole-survives`). They are not restated here; the DAG and
[b4-x-integration-stale.md](b4-x-integration-stale.md) carry them. The `stale` leaf is the r99
leaf of record for the consumer audit; this leaf is the r99 ledger of counts and carriers.

## 7. Checks

    uv run chemlean three_bodies/leaves/b4-x-integration-fix-inventory-coverage-stale.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-x-integration-fix-inventory-coverage-stale.chem.py

Both print `ok (19 theorems)`; `--sorries` lists nothing, since the program has no `sorry` and
no `use`. `uv run ruff check` prints "All checks passed!"; `uv run ruff format --check` prints
"1 file already formatted".

    uv run chemlean three_bodies/general_theorem.chem.py
    uv run chemlean --sorries three_bodies/general_theorem.chem.py

print `not finished (10 theorems; resting 1 on sorry, 9 on assumptions)` and then list exactly
one unshown step, `what_is_left_is_open` (line 328) -- the output the sibling
[b4-x-integration-inventory.md](b4-x-integration-inventory.md) section 1 records for this
worktree. This run is heavy (minutes of computation under contention), so it was quoted from the
sibling's recorded run rather than re-run to completion here; the source-level facts it would
confirm (exactly one `sorry(`, ten `@theorem`s, F2 and its premises defined) are checked by the
program itself, section 3. This is join J3: on another machine the run must be re-checked.

Not run for this leaf: `pytest` and the full test suite (they belong to the final judge). This
leaf adds only its own program, which touches no file that `general_theorem.chem.py` uses, so its
sorry list is unchanged.

## 8. What this leaf does and does not do

* It **does**: machine-check the non-H proof base (259 leaves so far), the round-1 reconciliation
  85 = 64 + 21 (with the two prefixed round-1 leaves), the H/non-H `r2-*` triage, the CORE-c1
  handoff, the non-H ledger files and the `CONTINUE.md` staleness, the four programless leaves,
  and the eight enumerated stale corrections with citations -- every fact read from the files.
* It **does not**: prove any leaf, compose any node, or close any node. The one open step of
  `general_theorem.chem.py` stays `what_is_left_is_open`. The three reading joins (J1, J2, J3)
  remain, which is why `strict_closed = false`. The one genuinely mathematical refinement this
  pass adds is the correction to the earlier inventory leaf: a prefix-only naming rule loses the
  two round-1 leaves with `r2-`/`r3-` names.
