# Continue here: Leaf B

This file is for the next agent. Read [CLAUDE.md](CLAUDE.md) first,
then [LEAF_B.md](LEAF_B.md). Last updated 2026-12-14. Focused parent, shared-join,
and chemlean-certificate work is listed under "Current work" below.

## Where things stand

One theorem of the general theorem waits on open steps:
[`what_is_left_is_open`](three_bodies/general_theorem.chem.py). It
asks for a finite method that decides the fate of every exact
rational start at energy 0 or below. `LEAF_B.md` is the proof tree
for it. **D is still open. No tree node is closed.**

On 2026-12-13 a fleet of agents broke the tree into about 300 leaf
lemmas in [`three_bodies/leaves/`](three_bodies/leaves/). Each leaf
has a `.md` proof and usually a `.chem.py` program.

**The sorry tree (2026-12-14).** The tree is now code, in
[`three_bodies/tree/`](three_bodies/tree/). `what_is_left_is_open`
returns `node_d`, and each node calls its children down to the
leaves. So `--sorries` on the general theorem lists every open step,
each a named `sorry` in a leaf. **Chasing those `sorry`s is the work
list.** Read the rules in [AGENTS.md](AGENTS.md), "The sorry tree".
Print the frontier by node with:

```sh
uv run python three_bodies/tree/frontier.py          # counts by node
uv run python three_bodies/tree/frontier.py --list   # and each step
```

First run (2026-12-14, after merging main at ff9c7b2): **347 open
steps**, 324 in leaf programs and 23 in `sorry` leaves of the tree.
By node: F 26 (F1 7, F2 1, F3 18); Q 288, that is B 256 (A 20,
S 40, R 23, M 173: M0 9, M1 149 with H 95, H6 6, H7 14, M2 15),
P 17 and O 15; T 33 (T1 7, T2 12, T3 14). `--sorries` on the general
theorem took about 10 minutes, the frontier script about 7. Leaves
with no program `sorry` (for example `s2-jacobi-change-map`) show 0:
what keeps them open is a join by reading, listed in their `.md`.

| Index | Covers |
| --- | --- |
| [leaves/README.md](three_bodies/leaves/README.md) | Round 1, every node except H |
| [leaves/ROUND2.md](three_bodies/leaves/ROUND2.md) | Round 2, every node except H |
| [leaves/H-README.md](three_bodies/leaves/H-README.md) | Round 1, subtree H (polar band) |
| [leaves/H-ROUND2.md](three_bodies/leaves/H-ROUND2.md) | Round 2, subtree H |
| [leaves/H-ROUND3.md](three_bodies/leaves/H-ROUND3.md) | Round 3 synthesis for H |
| [leaves/H-CLOSURE.md](three_bodies/leaves/H-CLOSURE.md) | Round 4 H verdicts and open dependencies |
| [leaves/B-NONH-AUDIT.md](three_bodies/leaves/B-NONH-AUDIT.md) | Complete non-H residual inventory |
| `leaves/CORE-c*.md` | Hard-core verdicts outside H |

### Status words

- **proved**: every step shown, up to hand joins the file lists.
- **proved-conditional**: rests on named `sorry` steps or joins made
  by reading.
- **reduced**: only cut into smaller open statements.
- **refuted**: the claim as stated is false. The file usually proves
  a corrected version.

**Strict rule for "closed".** A node is closed only if every leaf
under it was checked by a second agent and found sound, with no
`sorry`, no join made only by reading, and no open reduction. Keep
this rule. Most leaves are "proved-conditional" and "sound with
fixes". That is progress on the pieces, not a closed node.

### Rough totals after rounds 1 and 2

303 leaves: 26 proved, 183 conditional, 77 reduced, 17 refuted.
Checkers found 9 real gaps. Python grew from
96k to 153k lines.

## The hard core

Nearly every conditional leaf rests on one of these. **Work only on
these** until the user says otherwise. Everything else (textbook
`sorry`s, audits, edge cases) can wait.

### Outside H

1. **c1. Drift and one margin for all trips** (S1, M1, ledger K).
   Each trip loses a constant times `S^(-3/2)`, so summing the
   losses diverges. The averaging remainder H3 is proved for one
   excursion only. Need a mechanism other than summing: cancellation
   across trips, a conserved or monotone quantity, a renormalised
   margin. Or a rational start with no uniform margin.
2. **c2. A structural argument for M1** (same inner pair on
   consecutive trips, outside the polar band, including equal inner
   masses). **Ruled out:** error control alone
   (`m1o-no-summable-shortcut`), the planar slow reduction, the
   adiabatic energy defect, the leg as a secular flow, Moser
   trapping, the J4 order audit. Need an invariant, a Lyapunov
   function, a twist barrier, or an orbit where M1 fails.
3. **c3. Exact equality in P2** (final escape at exactly zero
   speed). No interval test can certify equality. The set Sigma has
   empty interior. Open: does such an escape happen from any
   rational start? If yes, what finite certificate proves it
   (stable manifold of parabolic infinity, McGehee coordinates)?
4. **c4. T3: a certificate for every input.** L5' for kind P and the
   thin-set leaves (`r2-g9-t3-*`) are open. Alternatives: reduce D
   to a known undecidable problem, or prove that one of B, P, O has
   no semi-decision.
5. **c5. S2 compact tail.** A spin floor for all time on an infinite
   compact tail. Case II of `m2-frozen-reduces-to-M1`. A margin on
   the 183 ungated levels that is not a function of the state alone.

### Inside H (polar band)

6. **H21 bounds uniform as the band shrinks.** The data bounds
   D1 to D4 and the complex tube N0 need constants free of d. The
   graph construction and shear chart fail for small d as posed.
   Decide between `d >= p^s` and a relative drift hypothesis, and
   reach `d = exp(-a/p^3)` or show where it fails. Also settle the
   twist error: `O(p^4 + p^2 d)` or `O(p^4/d)`.
7. **Invariant circle and barrier.** Herman's theorem is a single
   `sorry`. Use the corrected constants (5.8, 0.081, threshold
   29/80). Extend the circle to a barrier on the whole cylinder
   (Z4), and prove exactness (zero flux) of the return map. The
   Jordan and Schoenflies facts used there need a source you have
   read.

Round 3 and round 4 on H worked on 6 and 7 and on the move to `C_new`.
Read `H-ROUND3.md` and `H-CLOSURE.md` before starting there. The licensed
Herman constants are `(5, 0.154)` with threshold `5/16`, not the older
`(5.8, 0.081)` and `29/80` application.

## Hard-core verdicts outside H (2026-12-13)

An Opus judge wrote one file per core problem. Read the file before
working on that problem. **No core problem is closed, and no rational
start was decided either way.** Each one is sharper.

| Core | Verdict file | Where it stands | Next step |
| --- | --- | --- | --- |
| c1 drift | [CORE-c1-drift.md](three_bodies/leaves/CORE-c1-drift.md) | Not a separate problem: on M1 it is B-certification plus the c5 floor. | First rational start provably in M1 with certified uniform margins (`c1-b7-nearly-circular-pair-traps-M1-starts`). |
| c2 M1 | [CORE-c2-m1.md](three_bodies/leaves/CORE-c2-m1.md) | Unequal pair written on top of Guardia-Martin-Paradela-Seara (GMPS), conditional on U and LS. Equal pair reduced to one second-order splitting estimate. | Read GMPS sections 5, 7, 9 to 12 to discharge U and LS (`c2-m1-a6-gmps-uniform-control-and-symbol-size`). |
| c3 P2 | [CORE-c3-p2.md](three_bodies/leaves/CORE-c3-p2.md) | Decidable iff a computable separation exists. No robust (interval) verifier can accept a P start. Existence not reached. Base leaf l1 unreviewed. | Prove `abs(Phi - d_4 S^-2) <= C_5 S^-3` with explicit rational `C_5` (`c3-p2-s1-l6-first-rung-with-explicit-remainder`). |
| c4 T3 | [CORE-c4-t3.md](three_bodies/leaves/CORE-c4-t3.md) | Conditional obstruction for semialgebraic verifiers, if Herman's question holds on the level of all integrals. Picard VI refutes the finiteness principle A1. | Exact planar equal-mass rational start whose orbit is Zariski-dense in the level, or a proof none exists (`c4-t3-s2-l7`). |
| c5 S2 tail | [CORE-c5-s2tail.md](three_bodies/leaves/CORE-c5-s2tail.md) | Reduced to one question. | Is every rational start with an all-time gap floor homographic? Yes means a finite search decides the tail. |

Common thread: c1, c4 and c5 all meet Herman's question (invariant
circles) and the question of which rational starts lie on special
strata. Many leaves in these runs lack an independent check; each
verdict file lists which.

## Corrections not yet carried into the old notes

These were found by the leaves. The notes and `LEAF_B.md` still say
the old thing. Fix them in a branch, citing the leaf.

- `LEAF_B.md`, T3 row: "exceptional sets of zero measure can contain
  every rational point" is false for open sets. See
  `r2-g9-t3-rational-points-on-thin-sets`.
- S1: the distance test holds for `d <= a`, not `d <= 2a`
  (`s1-far-gaps-and-pair-identity`). Notes 87 and 89 use only the
  true direction.
- Re-entry loss is `S^(-3/2)`, not `S^(-2)`
  (`m1o-reentry-same-pair-gap-floor`).
- Notes 183 and 184: the physical torque coefficient `C` fails at
  order `p^4`. H3 and H4 must use `C_new`. Note 183 section 3 has
  `O(p^5)` where `O(p^6)` holds for the in-plane rate.
- Note 187: two claims refuted (`r2-g6b-ub-seventh-pole-nonvanishing`,
  `r2-g6b-cplus-minus-nonzero-A-a-B1`). The sign in the symmetric
  case is unsettled; the two conventions give opposite answers.
- Note 89: `tau1 = 40` is not needed (20 works, and no fixed window
  is needed in the end). The eccentricity bound fails at apoapsis
  starts.
- The H41 chart is not uniform in d. H42 and H43 must carry powers
  of `1/d`.
- The grid route to node R fails (`r3-grid-approximation`, condition
  CH).

## Current work on 2026-12-14

**Current strict count: 468 leaves, 0 tree nodes.** Two hundred twenty are in H and 248 are
non-H micro-obligations. A frozen manifest of 439 unique mechanical obligations passed independent
review and fresh coordinator chemlean/`--sorries` checks; see `M2-STRICT-REGISTRY.md`. Together with
the 22 retained older chemlean-checked H leaves, the scalar action package, the five-leaf K7 batch
(I01a, I06a, I07a, I08a, I11a), and the independently reviewed six-obligation A3 scalar package,
this gives the total. The A3 package is one non-H micro-leaf; its parent retains three sorries. Their explicit hypotheses are
part of the exact obligations. Do not count a verdict that still lists a sorry, open reduction, or
hand join.

The final four-shard audit is in `m2-blocker-tally.md`. The journals contain 510 attempted and
independently checked obligations, not all 800 queued rows: shard 2 loaded 100/200 and shard 3
loaded 10/200, leaving 290 unattempted. Among attempted rows, 439 are strict after removing the
later-refuted `g0477` and `g0953` and independently closing the repaired finite-sum row `g2032`;
71 remain non-strict. The taxonomy snapshot's main primary blockers were 34 missing chemlean
features (now 33 after `g2032`), 26 model/definitional joins, six remaining intrinsic proof gaps
(after `g3567` and `g2675`), five false
or missing-antecedent rows, and one missing proof. No residual needs A06/A15/composition.
The late repair `g2675` adds one strict non-H row: all fifteen pairwise order decisions are now
machine-instantiated at the six actual values. It promotes no consumer or parent. The reviewed
hand proof `h5-extended-cylinder-lipschitz` removes J3's mathematical smoothing gap, but is
**not strict**: chemlean does not check its vector calculus. The strict-count audit also moved four
older hand-proof H entries out of the count: extended Poisson weights, intrinsic tie-clock evenness,
elementary graph separation, and Jacobi canonicity. See `STRICT-COUNT-AUDIT.md`. These five remain
reviewed mathematical results, not strict leaves. The H5 child and all parents remain open.

`M2-PARENT-INVENTORY.md` recomputes the graph against the strict-leaf registry; its earlier 465-leaf
checkpoint is superseded by the current 468. All 24 parents remain
blocked; none is ready or strict, and all 143 canonical direct children remain non-strict. The
nearest parent is still S with two children. S1 now has a hand proof of uniform DR at exponent
`3/2`, conditional on joins J1-J5; its strict consumer `sorry`, grazing-band and degenerate cases,
and the P2/P3 interface remain open. S2 lacks the spin-floor certificate and Q_II, the corrected
switch gate and transversal exit, and the compact-tail arguments. Micro-leaves do not promote their
consumers. The K1 reverse-time tube repair is conditionally sound but its start width is about
`10^-4914`, far below the consumer's `1/24`. The dedicated width analysis in
`h4-k1-width-mismatch.md` also gives a structural bound: any admissible Gronwall ball has physical
radius below `6.4e-4`, against a consumer data radius of `0.0704`. The obstruction is over 110-fold
even without the crude `Lambda <= 900`; shrinking the tube loses the fixed-width conclusion.
The H7 effective-tree reduction still lacks the subpower real estimates. A new independently
reviewed conditional hand proof, `h7-node-search`, supplies B2-G's finite local certificates and
rational prime-avoidance combination without a boundedness restriction. It is **not strict**, and
B2-L now also has an independently reviewed conditional hand proof in `h7-local-unit-existence`;
its remaining input is the complex algebraic no-arc premise CNA and the per-series presentation
checks. Both implications are non-strict. Herman density is reduced in
`h4-herman-density`, also independently reviewed and non-strict, to the full-strip pairing estimate
`|Q| < 2*pi*p^2`; `h4-herman-section-shell-pairing` independently proves that estimate
conditionally from SC1--SC3 and R1--R3 with sufficiently high averaging/graph orders. The uniform
section inverse and fixed chart costs remain open analytic joins.
The independently reviewed Herman audit now uses the recomputed `(5,0.154)` and threshold `5/16`,
because the printed `(5.04,0.153)` conflicts with Herman's displayed formulas. The one-signed
density hypothesis covers the whole swept strip, and current H42's canonical lift/J6 replaces the
obsolete winding J3. Herman's theorem, formula-chain/monotonicity, physical normal form,
exactness, density, and transport joins remain open: `strict_closed=false`. Its explicit-model
review workflow `wf_d3b6421a-bd0` ran no agent work: the gateway rejected `claude-sonnet-5-5` as
an unknown ladder. The `sonnet` alias also failed before review because `surclaude-fast` is
unavailable. The default-model fallback completed the actual source review; neither failed run
counts as a review.

Whole-child assembly for S, F, H5 and T closed no child. The consolidated, independently reviewed
classification is `three_bodies/leaves/ASSEMBLY-BLOCKER-TABLE.md`. F2 is feature-blocked on
`program-formula`, `events-happen` and `integers`; the two discrete H5 children need exp/log,
symbolic exponents and finite-family support. The other eight assembled children remain math-open.
The feature-retry workflow `wf_d78bdf41-092` independently closed zero of eleven targeted children
on chemlean `6f04e153`: polynomial Taylor/MVT, fixed-rise `hits`, and explicit finite lists do not
express the actual sine/traverse/inverse-distance/general-family claims. Exact blockers are in
`FEATURE-RETRY-6f04e153.md`. Its only strict addition is the separate A3 scalar package above.
The five K7 micro-parents I01a, I06a, I07a, I08a and I11a are strict on merged chemlean #122 and
were freshly rechecked at `6f04e153`.
I01 is wired into the direct Sundman consumer. I06/I07/I08 are wired into both lifted consumers,
reducing their sorry counts to 8 and 1 respectively; I11 then reduces lifted-hit to 7. These
are exact micro-obligation imports, not parent promotions. The direct Sundman consumer retains
its explicit analytic assumptions.

Fresh checks on 2026-12-14: `uv run pytest` passed **852 tests**. The general theorem then still
listed only `what_is_left_is_open` (before the sorry tree; see above). Repo-wide Ruff remains red on pre-existing `scratch-hj/`
and older leaf files; every newly counted strict program passes its own Ruff and format checks.

**The old broad attack fleets are stopped.** Do not resume them unless
the user reverses that decision. Current workflows only repair existing
verdicts, prove elementary mechanical obligations, and assemble ready
parents. The merged files remain the evidence base, not a closed proof.

- H round 4 wrote `h4-*`, `CORE-H-k*.md`, `H-ROUND3.md`, and
  `H-CLOSURE.md`. Every H core and node is open. The original S4a
  exponents are refuted; the corrected S4a' remains conditional. Read
  `H-CLOSURE.md` for the full dependency and refutation ledger.
- The non-H fleet wrote `b4-*` and `B-NONH-AUDIT.md`. Its inventory has
  637 residual IDs, all assigned to planned attacks. It reached the
  workflow agent cap before group and whole-tree closure judging. No
  non-H group is closed.
- **K3/K4/K7 micro-proofs: COMPLETED.** Workflow `wf_39b4a868-af7`
  closed 12 strict micro-lemmas with independent checks. A targeted thirteenth proof,
  `h5-mech-k3-f2-unsquared`, closed K3-03's unsquared distance extraction
  without a square-root rule. The rule-avoidance screen then found one exact algebraic route:
  `h6-rewrite-k3-k7-return-inv` is the independently strict fourteenth mechanical leaf. Its fresh
  check reports 18 theorems, no sorries, and clean ruff/format. The other 32 rows stay parked.
  The outcome and exact parked IDs are in `MECHANICAL-PROGRESS.md`. Do not rerun the same
  extraction. Reopen a parked row only for a new proof route or a new sound chemlean rule.
- **GMPS source closure:** one Sonnet subagent read the paper itself.
  The closure candidate and its independent reviewer both find U and
  upper LS mathematically **SOUND**, but **not strict**: J-source,
  J-ODE and J-coordinates remain hand/source joins. Read
  `c2-gmps-u-ls-closure.md` and `c2-gmps-u-ls-closure-review.md`.
  The reviewer corrected a non-load-bearing factor-of-16 equality in
  the threshold comparison; the conservative threshold remains valid.
  Equal inner masses are still excluded.
- **Herman decision:** OPEN. The explicit 3-4-5 rational start passes
  every checked prerequisite except avoidance of every proper invariant
  algebraic subvariety of its level component. That one-level case of
  Albouy-Cabral-Santos Problem 3 is the smallest deciding fact; neither
  an example nor impossibility is proved. Read the search, analysis and
  verdict files.
- **H verdict repair: COMPLETED.** Workflow `wf_43e5d341-175` produced
  three independently strict leaves, parked 133 non-strict rows, and had
  two model-routing failures that moved to dedicated recovery agents.
  Its bottom-up graph returned **no ready parents**. A null-filter error
  in the final summary occurred after that graph result and changes no
  verdict. Read `H-CLOSURE.md` for the update.
- **Non-H verdict repair: MATHEMATICAL WORK COMPLETED.** The run rechecked 198 existing
  non-strict verdicts. Its final graph agent failed on request size, and the old summary hit the
  already-fixed null-filter bug; neither is a mathematical verdict. The one claimed strict leaf,
  `b4-r-return-spin-slack-sorries`, was rejected on coordinator audit because its section 7 leaves
  MVT, Fubini and substitution unproved. It is now marked `proved-conditional`, not strict.
- **Focused runs retired:** all nine canonical F/P/R children received independent `gap` verdicts
  and no parent was assembled. The shared-join audit independently closed eight exact obligations,
  recorded in
  `SHARED-JOIN-AUDIT.md`; their consumers remain conditional. The non-H ranking in
  `B-NONH-AUDIT.md` orders validated-prefix/model-code infrastructure, exact equality/clearance,
  then return asymptotics rather than spending more identical attempts.
- **F2 semantic repair:** `b7-f2-model-code-step` caught the real-division restart model failing at
  the reachable odd bit count 1215. The canonical theorem now proves growth from the actual floored
  quotient/remainder identity. Its finite-witness wording also now allows three-integer inexact
  balls rather than falsely claiming every numeric field is an exact rational. These checks pass;
  model-to-code joins and F2 remain open, and no strict leaf is counted.
- **Draft chemlean work:** A06 definite-integral/FTC2 passed independent soundness and separate
  adversarial review. A15's structural proof-graph traversal at `1d147409` is independently **SOUND**
  and **contract CLEAN**, with no reachable adversarial break. Final nested-root hardening at
  `7285e980` passed 2550 tests and its narrow independent audit returned **SOUND**. Wave-aware FTC composition
  at `8d2094be` is independently **SOUND / CLEAN** with no adversarial break. The final combined
  branch passed 2618 tests, and all five K7 integral drafts pass in `/tmp` on that branch. A06 PR
  litmas#119 is merged. A15 #120 and composition #121 are open; the K7 drafts remain scratch and no
  canonical leaf depends on those rules until both merge.
- **Scaled round:** `wf_ace68f3a-8eb` propagated the eight strict joins across all 34 consumers
  with **0/34 promoted**. The rebuilt graph has no strict or ready tree parent. Five K7
  micro-parents remain in the A06/A15 cluster. The drafts do not finish it: A06 refuses changing
  wave antiderivatives and A15 has no integral-composition rule, so a further sound composition
  certificate is needed. Three new author strict claims were independently rejected: two
  H-J-SIGN-ORIENT attempts and one H-I-close-to-one attempt. All 75 workflow agents returned; all
  eight final canonical checks are non-strict and `strict_leaves=[]`. The bottom-up pointwise vector
  tide `h9-i-vector-tide` then passed independent review and fresh coordinator checks. The audited
  count is **26 strict leaves and 0 strict nodes**.
- **Mechanical queue repair:** `wf_aa2913c1-3fd` was stopped at the 1000-agent cap after extracting
  4318 eligible obligations and dropping 2972. Its 159 output files are salvaged. Conservative
  reconciliation produced 4015 canonical groups covering every input exactly once. Every child still
  has a dropped source/rule residual, so no child is promised closure. Four 200-obligation shards
  `wf_09a5c4a3-871`, `wf_803b9e74-23b`, `wf_85c01d73-010`, and `wf_46181d6e-253` are proving the
  fewest-total-residual queue with independent checks and one repair loop.

The independent Sonnet review of `h4-k1-data-angle-arc-interface`
verified `q_s = w^3 u`, but returned **gap**. Its report lists the
undefined `sigma_D`, symbol collisions, a false written omega interval,
an overstated docstring, unregistered hand joins, and the incomplete
6-by-6 circular-orbit Jacobian.

The K7 coordinator corrected the earlier lifted-hit bound. The sharp
construction has `t_m = 6.527494550983179...`; use `t_m <= 6.5275 < 6.53`,
not the provably too-small `6.5170`. See `MECHANICAL-PROGRESS.md` and the
refined micro-ledgers. Four `h5` programs pass with no `sorry`, but their
explicit physical `given` assumptions remain. The definite-integral
certificate is the isolated blocker for the remaining integral rows.

The latest merged-main `pytest` run passed **852 tests in 341.06 seconds**. A
fresh merged-parent `--sorries` check, before the sorry tree, listed only
`what_is_left_is_open`. Repo-wide ruff and format checks still fail in existing scratch and leaf files. A
finished workflow is not a closed theorem.

## How the fleet was run

The scripts are in
[`three_bodies/leaves/workflows/`](three_bodies/leaves/workflows/).
They are Claude Code Workflow scripts. The paths inside are absolute
to this machine; edit `W` and the chemlean path before reuse.

- `decompose-attack-verify.js`: one Sonnet agent per gap breaks it
  into 5 to 10 precise lemmas. Each lemma goes to Sonnet, stuck ones
  to Opus, then an adversarial Sonnet check. One synthesis file at
  the end.
- `hard-core.js`: one Opus planner per core problem proposes 2 or 3
  different strategies, each split into lemmas. Sonnet attacks,
  Opus takes every stuck or reduced lemma, Sonnet checks, and an
  Opus judge writes `CORE-<key>.md`.

What worked: each agent writes only its own new files
(`leaves/<id>.md`, `.chem.py`), so parallel agents never clash.
Checkers that default to "gap" when unsure caught real errors.
What to watch: one slow agent holds a whole workflow at the end;
stop it and rebuild results from `journal.jsonl`. Decomposers write
many small conditional leaves; they add volume, not closure. Push
for the deep lemma.

### Setup

- Work in `worktrees/<slug>`, from an up-to-date `main`. The
  worktree needs the symlink `worktrees/chemlean -> ../../chemlean`
  (already present). `worktrees/` is in `.git/info/exclude`.
- Never edit the shared chemlean checkout. New proof rules go to
  chemlean as a pull request (see `CLAUDE.md`).
- Run `uv run chemlean <file>` and `--sorries` on each leaf. Full
  checks (ruff, pytest, `--sorries` on `general_theorem.chem.py`)
  were deferred and have not been run on the leaves.

## Not done yet

- The leaves are joined into `general_theorem.chem.py` through
  `three_bodies/tree/`, but every join from children to parent is a
  hand step. Rounds 2 to 4 and the `b4-*` residual files are reached
  only through the canonical children of the parent inventory.
- The H judge's `pytest` run passed 852 tests. Repo-wide ruff and format
  checks fail; see `H-CLOSURE.md` for the exact counts. The merged main
  checkout needs its own final check.
- The leaves went straight to `main` at the user's request, not
  through pull requests.
