# Mechanical shard blocker tally

Post-tally update: the late `g2032` and `g3567` repairs passed independent rechecks and fresh
coordinator checks. Both are now strict. The current registry is **438 = 192 H + 246 non-H**, the
overall count is **465 = 219 H + 246 non-H**, and 72 of the 510 attempted obligations remain
non-strict. The tables below are the 436-row taxonomy snapshot; its `g2032` finite-sum feature and
`g3567` failing-fuel residuals are now closed.

Snapshot: 2026-12-14, after the four bounded mechanical-proof workflows returned and after the
coordinator's resolution of the strict registry. This file was recomputed from the run journals,
the shard queues, the frozen strict registry, and the leaf `.md` / `.review.md` evidence. It is a
report only: no proof, claim, or ledger row was edited.

## Final returns by shard

Source: `.../subagents/workflows/{wf_09a5c4a3-871,wf_803b9e74-23b,wf_85c01d73-010,wf_46181d6e-253}/journal.jsonl`
and the matching `workflows/wf_*.json` run records.

| Shard | Workflow | Queue | Loaded | Proof returns | Check returns | Coordinator strict | Counted non-strict |
|---|---|---:|---:|---:|---:|---:|---:|
| s0 | `wf_09a5c4a3-871` | 200 | 200 | 200 | 200 | 171 | 29 |
| s1 | `wf_803b9e74-23b` | 200 | 200 | 200 | 200 | 175 | 25 |
| s2 | `wf_85c01d73-010` | 200 | 100 | 100 | 100 | 82 | 18 |
| s3 | `wf_46181d6e-253` | 200 | 10 | 10 | 10 | 8 | 2 |
| **Total** | | **800** | **510** | **510** | **510** | **436** | **74** |

Every loaded obligation returned both an author proof and an independent check. The four runs
also started 48 repair and 45 recheck agents; 45 repairs and 44 rechecks returned. Four agent
calls started and never returned (timeouts): `s0:repair:g3567`, `s0:repair:g2032`,
`s0:recheck:g3441`, `s2:repair:g2675`.

The coordinator's registry resolution adds `g0645`, `g1589` and `g3441` and removes `g0477` and
`g0953`. The resulting non-strict count is **74**, not 76: 510 attempted minus 436 strict is 74.
The 76 figure would add `g0477`/`g0953` without removing `g0645`/`g3441`; both were in the earlier
74 and are now strict. The registry-consistent count is used here, and the 2-ID ambiguity is
flagged rather than double-counted.

### The expected 200/200/200/13 returns are not supported by the journals

The journals hold final obligation returns of **200/200/100/10**:

- `wf_85c01d73-010` loaded 100 of the 200 groups in `shard-2.json`, proved all 100, and reported
  `returned: 100`.
- `wf_46181d6e-253` loaded 10 of the 200 groups in `shard-3.json`, proved all 10, and reported
  `returned: 10`.
- A global scan of every `journal.jsonl` in the project store finds exactly 200, 200, 100 and 10
  distinct `s0`–`s3` proof gids. There is no continuation run for s2 or s3.
- The unloaded groups are not a tail: s2 omits 100 scattered gids (first `g0125`, last `g1944`);
  s3 omits 190 (first `g2668`, last `g3209`). The exact lists are `shard-2.json` minus the 100
  loaded gids and `shard-3.json` minus the 10 loaded gids.

So **290 of the 800 queued obligations were never attempted**. This is a load-stage provenance
loss, not a proof failure. No count of 13 appears in any s3 journal; s3 returned 10 obligations
(plus one repair and one recheck agent), and no other s3 run exists.

## Strict-ID reconciliation (coordinator resolution)

The journals are at
`.../c0a0e58a-a6c3-4591-8dd5-4d68e4912d94/subagents/workflows/<runid>/journal.jsonl`, as
corrected.

- **438** distinct gids have at least one `strict_closed=true` result (author, repair, check or
  recheck). Before the two removals this candidate union has 192 H + 246 non-H rows; it is not the
  current strict count in `SHARED-JOIN-AUDIT.md`.
- The coordinator's full reconciliation found exactly **three** gids missing from the original
  435 manifest: `g0645`, `g1589`, `g3441`. There is no set of 15. All three were fresh-passed and
  added; `g1589` is no longer a stale candidate.
- The coordinator then removed `g0477` and `g0953`, whose latest independent verdicts are
  `strict_closed=false`.
- The registry is therefore **436 = 192 H + 244 non-H**. With the older 27 H strict leaves, the
  overall audited count is **463 = 219 H + 244 non-H**. The prior 477/450 summary is 12 too high.
- `g0645` and `g3441` are independently strict after their repairs even though their literal
  ledger rows still omit definitional positivity (`B_min > 0`, `kappa > 0`). Those row omissions
  are ledger-text defects, not open proof blockers.
- `/tmp/verified-strict-gids.txt` now has 436 IDs, matching the registry: it includes `g0645`,
  `g1589`, `g3441` and excludes `g0477`, `g0953`. No journal-derived strict ID is missing from
  it. This tally does not edit or mark that file.
- `g2032` has a late repair under a fresh independent recheck. It is left as a `gap` here and must
  be revisited if that recheck returns.

Verdicts among the 74 counted non-strict residuals: `sound` 36, `gap` 28, `sound-with-fixes` 8,
`refuted` 2. The latest independent check or recheck supersedes every author verdict. A timed-out
repair leaves the last returned check standing.

## Ranked residual categories

The five primary categories partition the 74. Overlap is preserved in the second table.

| Rank | Primary category | Count | Gids |
|---:|---|---:|---|
| 1 | Missing chemlean feature | **34** | see feature families below |
| 2 | Model/code or definitional join | **26** | `g0137 g0138 g0931 g0935 g0986 g1065 g1222 g1494 g1606 g1739 g1859 g1992 g2021 g2133 g2134 g2249 g2390 g2499 g2796 g2798 g2844 g3070 g3202 g3568 g3856 g3919` |
| 3 | Intrinsic micro-proof blocker | **8** | `g0006 g2291 g2292 g2536 g2538 g2675 g3567 g3614` |
| 4 | Actual falsehood / missing antecedent | **5** | `g0477 g1594 g2290 g2845 g3892` |
| 5 | Missing proof / ledger-provenance loss | **1** | `g0118` |
| | **Total** | **74** | |

Concise evidence for the primary categories:

- **Missing chemlean feature (34).** The exact statement cannot be written, or the missing step
  needs a new rule, in the current language. Examples: symbolic exponents (`g1171`, `g1452`,
  `g2507`, `g2927`), floor/integer/divisibility (`g0600`, `g0648`, `g1380`, `g1626`, `g3947`),
  finite sums (`g1891`, `g2032`, `g2861`), finite sets/cardinality (`g2540`, `g2659`, `g3802`),
  rational membership (`g2992`, `g3600`), irrational-only `given` witnesses (`g0793`, `g3409`),
  and distance/infimum over a set (`g0953`).
- **Model/code or definitional join (26).** The mathematics is sound but the obligation is
  reached only through a declared encoding or definitional reading that no program checks.
  Examples: finite-model extrapolation (`g0138`, `g2249`, `g2798`, `g3919`), set-membership
  unfolding (`g0137`, `g1222`, `g1606`, `g2021`, `g2844`, `g3202`), indicator/table encodings
  (`g0935`, `g1065`, `g2134`, `g2390`, `g3568`), dual readings of min/max or product sets
  (`g1739`, `g1992`, `g2133`).
- **Intrinsic micro-proof blocker (8).** A mathematical step inside the leaf is missing even
  after allowing the language. `g0006` never states the final no-function clause; `g2291`
  assumes the `C/2` block bound; `g2292` replaces the total-sum hypothesis by a per-step budget;
  `g2536` uses the `∀`-elimination as a given; `g2538` never composes the capstone; `g2675`
  never instantiates the order decision; `g3567` omits the failing-fuel case; `g3614` hands the
  `A7→A8` composition to `given`.
- **Actual falsehood / missing antecedent (5).** `g2845` and `g3892` are `refuted` by exact
  counterexamples. `g0477`, `g1594` and `g2290` are literal rows that are false because a
  load-bearing hypothesis is missing; the repaired theorem adds it, but the row still omits it.
- **Missing proof / ledger-provenance loss (1).** `g0118` has no `.md` and no `.chem.py` in the
  worktree, HEAD, branches, history, dangling objects, or origin. Its review exists; the proof
  does not.

### Overlapping categories

| Category | Count | Gids |
|---|---:|---|
| Actual falsehood (all) | **6** | `g0477 g1594 g2290 g2845 g2992 g3892` |
| Source/read join | **8** | `g0118 g0170 g0477 g0953 g1859 g2149 g2536 g2992` |
| Ledger-provenance defect | **14** | `g0118 g0137 g0477 g0645 g0953 g1066 g1235 g1594 g2290 g2361 g2538 g2931 g3441 g3786` |
| Consumer/parent residual | **12** | `g0118 g0170 g0477 g0953 g1594 g2149 g2249 g2536 g2845 g2992 g3409 g3892` |
| Timeout (repair/recheck only) | **4** | `g2032 g2675 g3441 g3567` |
| Missing review | **0** | none among the 510 attempted |
| A06 / A15 / wave-integral composition | **0** | none needed by any final residual |

Notes on the overlap table:

- **Actual falsehood** adds `g2992` to the primary five. Its literal R7-E10 equality uses
  `+c_ij`; the leaf proves the signed `-c_ij` form. The downstream rational-span conclusion is
  unaffected, but the ledger row as worded is false. `g0645` and `g3441` are no longer counted
  here because the coordinator treats their repaired proofs as independently strict; their row
  text still needs the missing positivity hypotheses.
- **Source/read join** means the proof content rests on a parent prose step, a ledger reading, or
  an unfilled dependency: `g0118` (parent descent is prose), `g0170` (field-degree eligibility),
  `g0477` (row omits `S >= 0`), `g0953` (stale review plus infimum reading), `g1859` (ledger says
  `Omega ⊆ R^k`, consumer says `Sigma`), `g2149` (open dependency `g1626`), `g2536` (`T-M09` used
  as a given), `g2992` (sign correction owed).
- **Ledger-provenance defect** covers undefined ledger entries (`g1066`, `g1235`, `g2538`,
  `g2361`, `g2931`, `g3786`), an absent `shard-1.json` (`g0137`, `g2536`), stale review
  (`g0953`), and literal rows missing a load-bearing hypothesis or sign (`g0477`, `g0645`,
  `g1594`, `g2290`, `g2992`, `g3441`). `g0118` also has no proof file. `g0645` and `g3441` are
  strict proofs whose row text still needs the omitted positivity hypotheses.
- **Consumer/parent residual** means the leaf explicitly does not close its child or parent, or
  says the consumer must supply a missing bound: `g2249` (T3-10/T3/T), `g3892` (H23-E10),
  `g2845` (R3G-08), `g2992` (R7-E10), `g2536` (T-M09), `g3409` (H43H-01), `g0118` (H43NF-20),
  `g2149` (R3G-04/R3G-03), `g0170` (R3G-10 eligibility), `g1594` (R-E09 parent `NOHIT(d)`),
  `g0477` (R-E12), `g0953` (A7E-09).
- **Timeout** lists the agents that started and never returned. The obligations still have a
  final independent verdict from the earlier check, so these are not counted as missing review.
  `g3441` is strict after the coordinator's fresh check despite its timed-out recheck. Two
  unrelated `general_theorem --sorries` checks also timed out (`g0138`, `g3441` under load);
  they are house checks, not proof steps, and are not counted.
- **Missing review** is zero among attempted obligations. The 290 unloaded obligations have no
  proof and no review, but they are queue-coverage loss, not rejected reviews. `g2032` has a
  fresh recheck pending; `g0953`'s supplied review is stale but its repaired leaf is counted as a
  non-strict feature residual.
- **A06 / A15 / composition.** No final residual needs an A06 integral, A15 trigonometry, or
  wave-integral composition. Review text that mentions them is a disclaimer that they are not
  used.

## Feature families

Counts overlap; one obligation can need two features.

| Rank | Feature family | Count | Gids |
|---:|---|---:|---|
| 1 | Symbolic/unknown exponent or real power | **15** | `g0108 g0600 g1171 g1452 g1453 g1776 g2361 g2390 g2507 g2573 g2927 g2930 g2931 g3786 g3856` |
| 2 | Integer type, floor, divisibility, gcd | **14** | `g0118 g0170 g0600 g0648 g1235 g1380 g1626 g2032 g2149 g2573 g2861 g3484 g3614 g3947` |
| 3 | Finite sums, bounded induction, repeats instantiation | **11** | `g1891 g2032 g2291 g2292 g2361 g2861 g2927 g2931 g3484 g3614 g3786` |
| 4 | Finite sets, cardinality, index binders, unbounded quantifiers | **10** | `g1066 g1235 g1382 g2249 g2390 g2538 g2540 g2659 g3202 g3802` |
| 5 | Vectors and cross-product readings | **4** | `g1235 g1992 g2499 g3202` |
| 6 | Infinity / stage-limit encoding | **3** | `g3567 g3568 g3919` |
| 7 | Rational membership / field closure of Q | **2** | `g2992 g3600` |
| 8 | Irrational-only `given` witnesses | **2** | `g0793 g3409` |
| 9 | Distance / infimum over a set | **1** | `g0953` |

The union of families 1–3 is **30 distinct obligations**; families 1 and 2 already union to 27.
If designed as one coherent integer/power/discrete language feature, that is the dominant new
demand. Finite-set/cardinality support is the next coherent block (10), with finite sums (11)
close to it. Rational membership, irrational-only witnesses, and distance/infimum are small but
block specific rows.

## Reproducible method

1. Read the four run records `workflows/wf_*.json` for `args.shard_id`, `result.returned`,
   `result.strict` and `result.verdicts`.
2. Read each `subagents/workflows/wf_*/journal.jsonl`. A `started` record names
   `s<shard>:<prove|check|repair|recheck>:<gid>`; a `result` record with the same `key` holds the
   structured verdict. For each gid take the last returned `check` or `recheck`; if none, the
   last returned `prove` or `repair`. This gives one latest verdict per gid.
3. Load the registry IDs from `three_bodies/leaves/M2-STRICT-REGISTRY.md`, then apply the
   coordinator resolution: add `g0645`, `g1589`, `g3441`; remove `g0477`, `g0953`. Exclude the
   resulting 436 strict IDs from non-strict blockers.
4. Read `shard-{0,1,2,3}.json` and compare each queue with the load-agent result in the journal.
   The differences are the 290 never-attempted gids.
5. Open each residual's `m2-<gid>.md` and `m2-<gid>.review.md`; classify by the blocker text.
   `g0118` has no `.md` or `.chem.py`; only its `.review.md` exists.
6. Aggregate with overlap: each of the 74 has one primary category; secondary tags are counted
   independently.

A compact re-run of steps 1–3 is possible with a short Python script over the journal paths
above. No chemlean proof was re-run for this tally; the evidence is the returned independent
review plus its fresh-check transcript, and the task forbade editing proofs or launching agents.

## Limitations

- **Queue coverage is incomplete.** s2 and s3 loaded 100 and 10 of 200. The 290 unloaded gids
  have no verdict and are absent from every count except the coverage-loss paragraph. Any claim
  that the four queues are complete would be wrong.
- **The registry resolution has two edges.** `g0477` and `g0953` were removed as non-strict;
  `g0645`, `g1589` and `g3441` were added as strict. The registry and
  `/tmp/verified-strict-gids.txt` now agree at 436. `g2032` has a fresh recheck pending.
- **One leaf is missing.** `g0118` has no proof file anywhere; its gap verdict rests on the
  absence of the file and on the parent's prose descent, not on a checked failed proof.
- **Categories are judgement calls.** The boundary between "intrinsic step" and "definitional
  join" is the reviewer's own language. The primary partition is reproducible from the blocker
  text, but a different reader could move a few gids between categories 2 and 3.
- **Reviews were not re-executed here.** Each blocker is the independent reviewer's recorded
  verdict and checks. This tally does not independently re-run chemlean; it does verify that
  each cited leaf and review file exists and that the review text matches the journal verdict.
- **Load truncation is the first defect to fix.** No feature choice repairs 290 unattempted
  obligations, the missing `g0118` proof, the `g2992` sign row, or the row-text omissions in
  `g0645`, `g1594`, `g2290`, `g3441`.

## Reading of the result

The four runs produced **510 fully checked obligations**: **436 strict** under the coordinator's
resolution and **74 non-strict residuals**. The largest coherent demand is the symbolic-exponent
and integer/floor family (30 distinct gids when combined with finite sums), followed by finite
sets/cardinality (10). Twenty-six residuals are definitional/model joins with no mathematical
error; five have a literal falsehood or missing antecedent as their primary residual, with a
sixth (`g2992`) overlapping the feature family; eight have a genuine intrinsic unproved step. Before another broad shard, fix the load truncation, settle the two registry edges, and
recover or re-issue `g0118`.
