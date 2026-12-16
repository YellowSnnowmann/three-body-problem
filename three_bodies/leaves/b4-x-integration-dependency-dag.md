# b4-x-integration-dependency-dag: a checked non-H dependency DAG and correction replay

Group x-integration. Kind: integration / coverage insurance. Residuals covered:
`x-integration-r93` (round-1 omission risk), `r94` (21 set-aside leaves), `r95` (prefix triage
H/non-H), `r96` (CORE-c1 handoff), `r97` (no synthesis file), `r98` (four leaves without
programs), `r99` (stale corrections).

Status: **reduced.** This file is a checked index, not a proof. It proves nothing about the
motion. It (i) inventories every non-H leaf and residual group against the indexes and the
directory, (ii) builds the node DAG and checks it is acyclic with `D` as the single sink,
(iii) records the exact H exclusion, including the H-owned same-numbered `r2-g1..g6` files,
(iv) records every stale correction with its carrier and its dependent leaves and defines the
replay fixed point, and (v) independently checks `o1`, `o2`, `r2-hypotheses` and
`s2-transversal-exit`. It does **not** re-derive the consumers of the corrections, and it
closes no node. Strict closure requires that replay, which belongs to each consumer's owner.

Program: [b4-x-integration-dependency-dag.totum.py](b4-x-integration-dependency-dag.totum.py)
(25 theorems, all true, no `sorry`). Run:
`uv run totum three_bodies/leaves/b4-x-integration-dependency-dag.totum.py`.

## 0. What the task asked for, and what this file is

The task asks for a checked non-H dependency DAG and correction replay generated from
`B-NONH-AUDIT.md`, covering the whole non-H obligation set, encoding the H exclusions for the
same-numbered `r2-gN` files, recording the `c1` handoff and retirement, checking `o1`, `o2`,
`r2-hypotheses`, `s2-transversal-exit`, and propagating every stale correction. The audit
(`B-NONH-AUDIT.md`) is now present in the worktree; this file generates the still-missing
closure/dependency synthesis rather than claiming one already existed. The task's own framing —
"a corrected index alone is not closure" — is the shape of the result: the DAG is a coverage
statement, and the corrections stay stale until their consumers are re-run.

## 1. Sources and whether read

Read in full for this file: `LEAF_B.md`, `CONTINUE.md`, `three_bodies/leaves/README.md`,
`ROUND2.md`, `B-NONH-AUDIT.md`, `CORE-c1-drift.md` through `CORE-c5-s2tail.md` (all five),
`o1-rational-peak-obstruction.md`, `o2-visit-peak-time-lower-bound.md`,
`r2-hypotheses-at-later-crossings.md`, `s2-transversal-exit-section.md`, and
`totum/docs/specs/language.md`.

| Source | Status |
| --- | --- |
| `H-README.md`, `H-ROUND2.md`, `ROUND3.md` | headers and tables only; used to delimit H ownership |
| GMPS arXiv:2207.14351, Fejoz, Zhao, Herman, Pila-Wilkie, Julliard-Tosel, Moeckel, Chazy, McGehee, BFM | **quoted**, not read; each is a leaf's `sorry`, nothing here rests on their wording |
| Notes 15, 16, 41, 132, 178, 179, 182 | read here only through the four leaf bodies in section 7; **not reopened** |
| `r1`, `the_end_state.totum.py`, `fact_what_is_left.totum.py`, `general_theorem.totum.py` | statement only, via the indexes; **not reopened** |

Joins made by reading (no program checks them): J1 the parent/child reading of the tree;
J2 the residual counts are the audit's; J3 the leaf counts are the indexes' rows; J4 the
correction/consumer pairs are read off `CONTINUE.md` and `ROUND2.md`; J5 the H-owned
`r2-gN` lists are the directory minus the non-H index lists.

## 2. The inventory (checked against the directory and the indexes)

The eleven non-H groups and their residual counts are `B-NONH-AUDIT.md`'s Totals table:

    f 58, a 37, s1 34, s2 64, r 28, m1 53, m2 41, p 106, o 53, t 64, x 99,   total 637.

Program: `the_eleven_groups_sum_to_the_audit_total`. The audit marks coverage "complete" in
every group; the program records all eleven names (`every_group_is_covered`).

The leaf inventory, counted from the index files:

| Round | Count | Source |
| --- | ---: | --- |
| Round 1, non-H | 64 | `README.md` table rows (A, S1, S2, M0, M1, M2, R, P, O, F3, T) |
| Round 1, set aside | 21 | `ROUND2.md` "Lemmas set aside in round 1" |
| Round 1 total | **85** | 64 + 21 |
| Round 2, non-H | 120 | `ROUND2.md` result table |
| Hard core (c1..c5) | 75 | `CORE-c1..c5` splits 15 + 14 + 15 + 16 + 15 |
| Non-H leaves total | **280** | 85 + 120 + 75 |

Program: `the_leaf_inventory_counts_are_what_the_indexes_report`. **Residuals are not
leaves.** The 637 residual IDs are obligation lines grouped by the eleven groups; the 280 are
files. A complete leaf set does not by itself give a complete residual cover (`residuals_are_not_leaves`).
Note the task text says "85 round-one leaves, the 21 set-aside leaves" as if separate: the 21
are already inside the 85, so the round-1 total is 85, not 106.

## 3. The node DAG

Children are `LEAF_B.md`'s tree. AND nodes (parent holds iff every child holds):
`D ← F, Q, T`; `F ← F1, F2, F3`; `B ← A, S, R, M`; `S ← S1, S2`; `M ← M0, M1, M2`;
`P ← P1, P2, P3`; `O ← O1, O2, O3`; `T ← T1, T2, T3`. UNION node (parent holds iff some
child holds): `Q ← B, P, O`. `M1` also lists the extern node `H`.

Program: `the_dag_is_acyclic` (Kahn orders all 29 nodes), `every_leaf_reaches_d` (`D` is the
unique sink: all 18 non-H leaves reach it by walking up the parent map),
`the_child_lists_are_leaf_b_nodes` (the child lists equal `LEAF_B.md`'s). The reading that
`D = (F ∨ Q) ∧ T` — `F ∨ Q` is the method split, `T` the termination layer — is J1, the same
join `b4-x-integration-spine.totum.py` records as the named sorry `f_and_q_cover_every_start`.

The cross-node assembly implications the task lists (`F1&F2&F3 ⇒ F`, `F∨Q ⇒ D`,
`A&S&R&M ⇒ B`, `S1&S2 ⇒ S`, `M0&M1&M2 ⇒ M`, `P1&P2&P3 ⇒ P`, `O1&O2&O3 ⇒ O`, `T1&T2&T3 ⇒ T`,
`R&M ⇔ bounded diameter`) are exactly the edges above plus the `R&M ⇔ diameter` equivalence.
That equivalence is proved on numbers in `b4-x-integration-spine.totum.py`
(`r_and_m_are_equivalent_to_bounded_diameter`); this file only checks the DAG reachability.

## 4. The exact H exclusion

Three levels are recorded, so a non-H consumer can name the exact H interface it leaves open:

1. **Nodes.** `H, H1..H7, H771..H774` (12 names). No H node is a non-H leaf; `H` enters only
   as the extern interface of `M1` (the polar band, `LEAF_B.md` node H).
2. **File prefixes.** `h-`, `h4-`, `r3-k`, `CORE-H-` (the H round-1, H round-2 and H
   strict-closure files).
3. **Same-numbered `r2-gN` files.** The H round 2 wrote files in the `r2-g1..g6` numbering
   alongside the non-H ones. For each group the non-H index list and the H-owned list
   partition the files on disk: counts 9, 9, 9, 10, 10, 0 (H-owned, total 47) against
   8, 11, 9, 10, 9, 11 (non-H, total 58). Program: `the_r2g_partition_is_exact` reads the
   directory and checks the partition; `the_h_owned_r2g_counts_are_exact` checks the counts.

The H-owned `r2-gN` files are the H21/H22 constants (`r2-g1-h21-*`, `r2-g1-h22-*`), the
annulus/graph/barrier construction (`r2-g2-*`, `r2-g3-*`), the Herman/stokes/annulus leaves
(`r2-g4-*`), and the multipole/torque-weight leaves (`r2-g5-*`). None is a child of a
non-H node. Program: `no_h_node_is_a_non_h_leaf`, `the_h_exclusion_covers_nodes_files_and_prefixes`.

## 5. The correction replay

Each stale correction moves a downstream NUMBER. A corrected index alone is not closure: a DAG
edge through a consumer is valid only once that consumer is replayed. The program records the
correction, its carrier leaf, and its consumers (`every_recorded_correction_has_a_carrier_and_consumers`,
`the_value_moving_refutations_are_present`), and the replay fixed point.

| id | carrier leaf | old → new | consumers to replay |
| --- | --- | --- | --- |
| `s1-far-gap` | `s1-far-gaps-and-pair-identity` | `d<=2a` → `d<=a` | `s1-escape-*`, `s1-spin-*`, `r2-g1-drift-uniform-S-star`, `r2-g1-drift-true-exponent-sharp` |
| `reentry-loss` | `m1o-reentry-same-pair-gap-floor` | `S^-2` → `S^(-3/2)` | `r2-g4-ledger-K1`, `r2-g1-drift-true-exponent-sharp`, `r2-g1-drift-uniform-S-star`, `m2-turn-margin-formula` |
| `spin-exponent` | `r2-g1-drift-true-exponent-sharp` | `5/2` → `3/2` sharp | `s1-spin-*`, `s1-escape-*` |
| `sandwich-constant` | `c2-m1-a1-*` | `2325/4802` → `275/686` | `c2-m1-a4-*`, `c2-m1-c4-*` |
| `j4-order-count` | `r2-g2-m1-circular-launch-j4-order-audit` | poles `34,37,40` → `26,29,32` | `m1o-equal-mass-circular-launch`, `r2-g4-ledger-K6` |
| `c3-l4-l5` | `c3-p2-s1-l4-exceptional-variety` | `a_5≠0`, uniform order ≤8 → `a_5=0`, exact `a_4=…=a_8=0` point; l5 point may lie outside H16 | `c3-p2-s1-l3`, `c3-p2-s1-l5`, `c3-p2-s3-l3` |
| `b5-only-nb-left` | `c5-s2tail-B5-*` | "only NB(d,S1) left" → ID and the S1 turn-margin feed also left | `c5-s2tail-C4-*`, `t2-finite-checkability-of-witnesses`, `r2-g4-ledger-L4` |
| `grid-route-dead` | `r2-g6-r-ch-exponent-chain` | affine `C(H)` → `C(H)>2H+5` | `r3-grid-approximation`, `r4-exponent-comparison` |
| `t3-zero-measure-row` | `r2-g9-t3-rational-points-on-thin-sets` | "zero measure can hold every rational" → "only if not open" | `t3-negative-energy-zero-measure-exceptional-set` |
| `m2-frozen-diameter` | `m2-frozen-reduces-to-M1` | frozen Case II has a diameter bound → Case II is M1 for a fixed pair | `r2-g3-s2-caseII-restated-trichotomy`, `c5-s2tail-A2-*` |
| `octupole-survives` | `m1o-equal-mass-octupole-vanishing` | octupole vanishes → hexadecapole survives | `r2-g4-ledger-K6` |

**Replay fixed point.** A consumer is valid iff it is in the replayed set; a carrier that is
itself a consumer (`r2-g1-drift-true-exponent-sharp` consumes `s1-far-gap` and `reentry-loss`,
and carries `spin-exponent`) must be replayed before its own dependents. Program:
`the_shared_consumers_are_propagated_once`, `a_corrected_index_is_not_closure` (with an empty
replayed set every correction has a stale consumer, so an index alone is not closure).

**Honest scope.** The program does NOT re-derive any consumer. It propagates the flag. The
replay of each consumer — re-running the dependent argument with the corrected value — is the
work of that leaf's owner and is outside this file. Until then every listed edge through a
consumer is **stale**, and the DAG does not certify it. This is the coverage insurance the task
asks for, not the closure.

## 6. The c1 handoff and retirement

`c1` (drift and one margin for all trips) has a positive side and a negative side. The positive
side in the spatial isosceles family lives in the polar band (`Theta = 0`), which is subtree
H's domain (`CORE-c1-drift.md` section 4.3, from the cone argument of `c2-m1-c2` and `c1-b1`
section 8). Therefore:

* **Handoff to H.** `c1-b2`, `c1-b3`, `c1-b4`, `c1-b6` go to the H fleet. Their results are
  stated here as the exact H interface, not proved here and not used as an H proof.
* **Retirement of outside-H c1.** Outside the band, `c1` is not a separate problem: by
  `c1-a2`/`c1-a3`/`c1-c4`, a margin uniform in `n` is bounded diameter plus a strict gap
  floor — i.e. `B_strict` certification restricted to `M1` — together with the `c5` compact
  floor. So outside-H `c1` retires into those two obligations, never into a proof of H and
  never into a proof of `c1` for an asymmetric rational start.

Program: `the_c1_handoff_is_four_leaves`. This records the interface; the H dependency itself
is left to the separate H fleet, as the task directs.

## 7. Independent checks of o1, o2, r2-hypotheses, s2-transversal-exit

### 7.1 o1-rational-peak-obstruction — **proved** (sound)

Claim 1 (`|D(t) - R(t)| <= r < a`): the centre `c` of the nearest pair lies on the segment, so
`|c - x_i|, |c - x_j| <= r`; the triangle inequality gives `R - r <= |x_k - x_i| <= R + r`, and
`D = max(r, |x_k-x_i|, |x_k-x_j|) <= R + r`. Hence `R` and `D` share a limsup and a liminf.
Theorem A (trichotomy) then splits on `(limsup D finite?, liminf D finite?)` into exactly
`B / E / W`. Lemma B's equivalence of (a)–(e) is proved under `Ret(S)`; the one gap it names —
that without `Ret(S)` case (E) breaks the equivalence — is correctly identified and repaired.
The proof is a correct real-analysis argument; rationality is used nowhere (as the file says).
The trichotomy partition is fenced in the program (`o1_trichotomy_partitions_the_four_cases`).
Verdict: **sound**; `proved`.

### 7.2 o2-visit-peak-time-lower-bound — **proved** (sound)

With `-2/R^2 <= R'' <= -1/(2R^2)`, step 2 gives `(1/R - 1/M) <= v^2 <= 4(1/R - 1/M)`; step 3
gives `T_up = ∫_S^M dR/v` between `I/2` and `I`, `I = M^(3/2) F(S/M)`. The Kepler integral
`F(y) = ∫_y^1 sqrt(x/(1-x)) dx` has `F(0) = B(3/2,1/2) = π/2` (hand join). For `M >= 2S`,
`G(y) <= (2√2/3) y^(3/2)` gives `T_up >= (π/4) M^(3/2) - (√2/3) S^(3/2)`; for `S < M < 2S`,
`c1 M^(3/2) < C0` makes the lower bound trivial. So `c1 = π/4`, `c2 = π/2`, `C0 = (π√2/2) S^(3/2)`.
I re-did the substitution `R = Mx` and the Beta value; both are correct. Program checks the
`3/2` exponent arithmetic and `c2 = 2 c1`. Verdict: **sound**; `proved`.

### 7.3 r2-hypotheses-at-later-crossings — **proved-conditional**

Correction 1 (E is not rational): `r_ij = sqrt(rational)`, so `E ∈ Q(sqrt(r12), sqrt(r13),
sqrt(r23))`, degree at most `2^3 = 8` over `Q` — algebraic, which is all notes 132/178 need.
Correct (`r2_hypotheses_energy_field_degree`). Correction 2: `C` depends on the fixed data
(`E, L, d`, the clock order `p`, `C > p+3` plane / `p > p+4` space), not on `(η,H,D,masses)`
alone — correct. The file rests on four reading joins J1–J4 into notes 41/132/178/182, which are
hand arguments; note 179's proof is unread (open item S5). So: **proved-conditional**, sound.

### 7.4 s2-transversal-exit-section — **conditional, genuine gap**

Claim A as first written excludes only the two end values at a switch, but a hysteresis switch
jumps `R` by a factor `λ > 1`, so every `S` in the open interval between the before and after
values is crossed by the jump, non-transversally. The file finds this itself ("Adversarial
correction") and marks itself **gap**. The repair needs `(H-jump)` (unread) plus the named
`sorry(uniform_transversality_bound_for_family_of_launches)` (D2/D3). Parts B (three-way
dichotomy), C (analytic exit map) and D1 (one `S` per orbit, under H-jump) stand under their
hypotheses. So: **conditional**, and the gap is real, not cosmetic. Program fences the jump
interval (`s2_transversal_jump_covers_an_open_interval`).

Program: `the_four_checks_and_their_status`. None of the four is closed unconditionally by this
file: `s2-transversal-exit` in particular is a gap, so any DAG edge through it carries that
gap.

## 8. Omissions and stale hypotheses found

* **Four leaves without programs** (residual r98): `o1`, `o2`, `r2-hypotheses`,
  `s2-transversal-exit` — checked in section 7; each says why no `.totum.py` fits (real
  analysis / hypothesis reading), and none is silently treated as program-backed.
* **The synthesis file** (r97): `B-NONH-AUDIT.md` is present; its residual index is the file
  index per group. This file is the dependency/closure synthesis that the audit says is
  missing ("no leaf imports another; no assembly exists").
* **No node is closed** under the strict rule: every group has at least one conditional,
  reduced, refuted or missing leaf, and no assembly program existed before this group. The
  parent `what_is_left_is_open` remains the sole direct `sorry` of `general_theorem.totum.py`.
* **Stale status headers**: older headers in `README.md`/`ROUND2.md` were checked against the
  program bodies and the five CORE verdicts, not trusted; the corrections in section 5 are the
  ones that disagree with the headers.

## 9. Checks run

`uv run totum three_bodies/leaves/b4-x-integration-dependency-dag.totum.py`:
"ok (25 theorems)". All 25 are true. `--sorries`: the same line; **the program has no `sorry`.**
Its output:

    groups: 11  residuals: 637
    leaves: r1 85 (=64+21)  r2 120  hard 75  total 280
    dag: 29 nodes, acyclic, D sink reached from 18 leaves
    H exclusion: 12 nodes, 4 prefixes, 47 r2-gN files
    corrections: 11; stale consumers at index-only: 26
    o1 partition ok, o2 ratio ok, r2 degree ok, s2 jump ok

The program rests on J1–J5 (section 1), which are reads of other files, not missing steps of
its arithmetic. It adds no totum rule and edits no checker.

Not run, as instructed: ruff, pytest, `general_theorem.totum.py --sorries`. Nothing here touches
`general_theorem.totum.py`, so its sorry list is unchanged (sole sorry `what_is_left_is_open`).

Verdict: **reduced.** The DAG, the inventory, the H exclusion and the correction replay are
checked and complete as an index. The four independent checks are sound: `o1`, `o2` proved,
`r2-hypotheses` proved-conditional, `s2-transversal-exit` conditional with a real gap. No node
is closed: the corrections stay stale until their consumers are replayed, and that replay is
not part of this file.
