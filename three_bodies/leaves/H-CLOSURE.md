# H-CLOSURE.md: whole-H completeness and closure verdict

**Counting correction:** under the chemlean-only rule, four older entries in the former 26 are
reviewed hand proofs, not strict: extended Poisson weights, tie-clock evenness, graph separation,
and Jacobi canonicity. The pre-K7 total was therefore **215 H / 462 overall**, not 219/465. The
later non-H A3 scalar package raises only the overall pre-K7 comparison to **463**. Earlier
incremental totals below are historical; `STRICT-COUNT-AUDIT.md` is authoritative for this audit.
No mathematical verdict is withdrawn and no parent is closed.

Final judge pass on node **H** of [LEAF_B.md](../../LEAF_B.md) (and its extensions **H6** and
**H7/H771-H774**). Written by the last reviewer of the run. It reads
[H-ROUND3.md](H-ROUND3.md) and all nine [CORE-H-k\*](CORE-H-k1-data.md) verdicts, spot-checks the
underlying files and programs, runs the repo checks, and decides whether H is strictly closed.

**Strict closure rule.** A node is closed only if its whole argument is assembled and a *second
agent* checked it sound: no `sorry`, no join made only by reading, no open reduction, no missing
case. A stack of conditional leaves, however deep, is not closure. A float run is evidence only.

**Historical repair checkpoint, 2026-12-13 (counting superseded above).** Of 138 H repairs, three leaves are independently
strict: the extended Poisson weight class, intrinsic tie-clock evenness, and
`h4-k8-topology-graph-separation-elementary`. The graph-separation leaf's old
self-read blocker is retired. Another 133 remain non-strict and are parked;
two model-routing failures were moved to dedicated recovery agents. The
bottom-up graph returned no ready parents. The workflow's final summary had a
null-filter error after that graph result; it is not a mathematical failure.
The exact reciprocal-rate rewrite `h6-rewrite-k3-k7-return-inv` later passed independent review
and fresh checks. It adds one strict mechanical leaf but no strict parent. Eight shared exact-join
obligations then passed independent review and fresh coordinator checks: Jacobi canonicity, physical
energy, monotonicity, the corrected xi-power row, the start band, telescoping, chart coefficients,
and the Lambda bounds. The strict leaf total was then 25. The pointwise vector-tide micro-obligation
`h9-i-vector-tide` later passed independent review and fresh coordinator checks, bringing the total
to **26**. Averaging and consumer composition remain open; no parent is assembled or closed. The
bounded mechanical shard then independently closed `m2-g2911`, the exact lambda-row exponent
identity `p^41 / p^6 / p^27 = p^8` for `0 < p <= 1`, bringing the total to **27**. Four further exact H41 exponent rows,
`m2-g3036`, `m2-g3037`, `m2-g3528`, and `m2-g3979`, passed the same review and fresh checks,
bringing the H total to **31**. A later shard-3 review batch independently closed 30 more exact
H43, H72, and H77 micro-obligations, all fresh-checked by the coordinator, bringing the H total to
**61**. The exact common-threshold scalar action package `h9-i-scalar-action-package` then passed
independent review and fresh checks, bringing the H total to **62**. The current frozen coordinator
manifest verifies 439 unique independently strict mechanical obligations, of which 192 are in H and
247 outside H. With the 22 retained older chemlean-checked H leaves and the scalar package, the
corrected pre-K7 totals before the later non-H A3 package are **215 H / 462 overall**. Geometry, averaging, reciprocal-package
derivation, and consumer inputs remain open. No
parent is closed.
This does not change the whole-H verdict below.

## 1. Exact checks run

In `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`, branch `h-polar-leaves`,
HEAD `e3fcd35`.

| Check | Result |
|---|---|
| `uv run chemlean --sorries three_bodies/general_theorem.chem.py` | **exit 0**, `not finished (10 theorems; resting 1 on sorry, 9 on assumptions)` |
| `uv run ruff check .` | **FAIL, exit 1**: 9855 errors |
| `uv run ruff format --check .` | **FAIL, exit 1**: 412 files would be reformatted, 1787 already formatted |
| `uv run pytest` | **PASS**: `852 passed in 641.61s (0:10:41)`, exit 0 |

`--sorries` lists exactly **one** sorry, and it is the open problem itself:

```
three_bodies/general_theorem.chem.py: not finished (10 theorems; resting 1 on sorry, 9 on assumptions)
  three_bodies/general_theorem.chem.py:328: theorem 'what_is_left_is_open'
    to show: open: a finite calculation that tells, for every exact start with energy of 0 or below,
    whether the three stay within some size, or one leaves with no speed to spare, or one swings out for ever
```

So the general theorem imports **none** of the H leaves' dynamics: its 12 `use(...)` imports are
`for_ever_parting`, `settled_by_proof`, `tree_escapes_sooner`, `for_ever_after`, `for_ever_escapes`,
`fact_someone_leaves`, `fact_the_pair_returns`, `fact_what_is_left`, `the_loner_is_found`,
`fact_stay_is_true`, `for_ever_time`, `the_method_ends_by_logic`. The H subtree is a separate
branch (under M1 under B under Q of D) and is not wired into the general theorem.

**Ruff.** The 9855 findings are repo-wide and pre-existing, dominated by `E501` (7548, lines over
100), `SIM300` (1266), `E741` (352), `B905` (212), `RUF059` (128), then `E702`, `SIM117`, `RUF005`,
`I001`, `F841`, and about 25 other rules. `ruff format --check` wants 412 files rewritten. Neither
result is caused by this pass; both are reported faithfully and **no test or check was weakened**.

**Speed note.** `chemlean --sorries general_theorem.chem.py` needs several minutes here (the
imported module `for_ever_parting` alone runs past 60 s); the foreground 120 s limit kills it
(exit 124 / 144), so it must be given a long timeout. It does complete.

**Leaf-program runs** (checked by the core judges; spot-checked by me). I reproduced directly:
`h4-k1-data-angle-regularized-atlas.chem.py:147` TypeError `dict ** int`; the four failing k2
programs `graph-transform:127`, `centered-twist:463` (false theorem) and `:603` (arithmetic),
`lambda-tube:107` (a second false theorem the k2 report omits) and `:193` TypeError,
`return-comparison:61`; and the k1/k5 refutation prints (`{Lambda,Z_6}_p` mode 2 at `p^7`,
`{v,Z_6}_p` at `p^4`, `Delta v` support `{4,6}`; `clock-t-even-intrinsic`, `frequency-swap`,
`complex-arc-no-witt` all `ok` with no sorry; `symmetry-verdict` resting 2 on sorry).

Counts the core reports give for programs run differ from the tree (e.g. k1 "31" vs 33 present,
k2 "28" vs 27 present, k4 "fifteen" vs 27 present, k8 "19" vs 28 present): **the nine cores judge
a subset**. No core invalidates H by itself, but the audit does not cover every `h4-*` program.

## 2. Node-by-node verdict

| Node | Verdict | Why (blocker) |
|---|---|---|
| **H1** trap pair, compact band | NOT CLOSED | k7-clock is the nearest core: the clock `(I)(II)(III)` is a complete hand proof with no program sorry, but it rests on a named unshown analysis base, no second agent checked it, and `direct-anchor-conversion` 3d is circular as written. h11/h312 carry hand joins; h13/h15/h16 conditional. |
| **H2** one revolution in band | NOT CLOSED | k1-data: D1-D4 conditional, **N0 false as written**, **S4a `p^(n-3)`/`p^6` refuted** (corrected `S4a'` only proved-conditional on the open H1/H2); D4/S1/S2 repair unwritten; reality on five read joins. k4-cnew: rows 1-4 reduce to the open `S_avg`; `ROWS` read. |
| **H3** force long crossing | NOT CLOSED | k4-cnew: `S_avg`, `S-freeze`, `S-c`, `S-j2`; `J-conj` an open reduction. h314/h321/h322/h323/h331/h332 conditional. |
| **H4** invariant surface, comparison | NOT CLOSED | k2-graph: `S4/EXCL` open on `ROWS`+`CH-lambda`, four programs fail. k6-herman: the invariant-curve theorem rests on an **unread source** (Herman Annexe A.2; Rüssmann unobtainable); constants settled at `5/16`, `(5,0.154)`, not `29/80`. k8: clause 1 needs the open H1 (`CH-lambda`) and the new H6. |
| **H5** exclude a crossing | NOT CLOSED | k8-topology: graph separation, the barrier and side preservation are proved, but clause 1 (the real lift is a homeomorphism with `Lip b < 1` uniformly in `d`) needs H1 or the read Strategy B; the joins `(S)` shadow-is-an-exact-orbit, `(C)` `f(C)=C`, `(R1)` `f=G` are read (and `(R1)` is provably not entailed). k4-cnew: `J-conj`. |
| **H6** keep the barrier as width shrinks | NOT CLOSED | k2-graph `S4(EXCL)` open on `ROWS`; k3-twist decides the differentiated twist as a chart dichotomy but the parents (contract `C0`/`REM_C8`, p0-ledger (i)/(ii-b), `TWIST-ERR`, h64 width) are **not re-based**; k6-herman `FZQ`/`BUD` open; `ROWS`. |
| **H7** rational launches | NOT CLOSED | k5-tie: the tie doubles on `Sigma` only conditionally (joins `Id`, `K2`, `I`); the character-0 pole comparison is complete but the `F_p` transfer, `c1,c2 != 0`, `Q-fixed` and `IH` at difference 7 are read/open; `U_a/U_b/U_c` open. k9-uc: `U_b` exclusion open on the second-digit census/assembly; `U_c` open. |
| **H771** reflect signed branches | nearest, NOT CLOSED | pole-order table proved and CAS-checked, but join 1 is by hand and `c+ - c-` is open. |
| **H772** poles at distinct zeros | NOT CLOSED | no dedicated leaf; covered only by the h771 table and k5's pole-comparison leaves (read). |
| **H773** fifth pole determinant | NOT CLOSED | one sorry; five joins; form of `F6` from note 129 read. |
| **H774** apsidal angle | NOT CLOSED | `J1` (note 100 alignment at the launch) and `J5` (launch reaches the window) open. |
| **H** (root) | **NOT CLOSED** | depends on all of the above. H also does not supply S, T2 or T3. |

Every one of the nine CORE-H verdicts returns `closed = false`; H-ROUND3 says "none of k1 to k9 is
closed, and no H node is closed". The two strongest single results are the k7 clock family (a
complete hand proof barred from closure only by the analysis base and the missing second-agent
check) and k8's graph separation (a complete topological hand proof, again self-checked only).

## 3. Refutations carried to the parents, and two that are not

**Carried.**
1. **N0 false as written** (counterexamples A, B, C): only the forward statement on `sigma <= sigma_F d`
   and the inverse `(I)` survive; the consumer `r2-g2-normal-form-domain-contains-arc` is satisfied
   only through that correction.
2. **S4a `p^(n-3)`/`p^6` false** (exact algebra: `v`-row loses two `p`-powers); corrected to
   `p^(n-5)`/reindex `n+5`/`p^4`. The `d`-ledger `b0 = 36` survives; the contract must re-base on
   `S4a'`, and the original core S4a clause cannot be supplied.
3. **Physical `C_old` false** → H3/H4 use `C*`/`C_new`; the first-order `C_new` fails under two
   derivatives.
4. **Old shear chart false** as posed → H42/H43 use area+zero-flux or an exponentially small `C^5`
   error.
5. **Herman `29/80` / `(5.8,0.081)` not licensed** → H43 must cite `5/16` with `(5,0.154)`.
6. **"Order seven empty on `U_b`" false** (`O7` exists) → parent `U_b` case stays open.
7. **Unconditional `e <= C p^2` false** (apoapsis counterexample) → h14/h311 must use the window
   clause.
8. **The previous centred-chart `lambda`-row step refuted** → the new input H6 is required.
9. **`j = t/d` and `T = t/p^12` charts fail A2** → the graph must be built in the `eps^12` chart.
10. **`graph-to-error-transfer` false** → `(GRAPH)` and `(ERR)` are independent inputs.

**Not carried (an unfixed false statement remains in a surviving leaf).**
- **The two-curve frontier clause is false and still in both parents.** CORE-H-k8 §6.3 refutes
  "`delta` not in `cl U_lo`, `gamma` not in `cl U_hi`" (counterexample `gamma={j=0}`, `delta={j=-1}`),
  but [r3-k8-topology-two-curves-three-components](r3-k8-topology-two-curves-three-components.md)
  lines 60-61 and
  [h4-k8-topology-read-mayer-vietoris-two-curves](h4-k8-topology-read-mayer-vietoris-two-curves.md)
  lines 103-105 still state it. The barrier does not use it; the correct form is "`Fr_A(U_lo)` is
  exactly one of `gamma, delta` and `Fr_A(U_hi)` the other". This is a documented, un-applied edit.
- **k3's parents still carry the physical-chart forms.** The centred re-basing is *written* in
  `h4-k3-twist-parent-rebasing` but **not applied** (`PARENT-WRITE` open): contract `C0`/`REM_C8`,
  p0-ledger (i) `2 C_B p^4 <= d` and (ii-b) `TWIST-ERR`, h41 (B), and h64's width exponent still
  read in `t_B`, which is empty for `exp(-a/p^3) <= d < C_B p^4`. The barrier result therefore does
  not yet reach H6 by a proved route.

Two more carried-but-unverified items: the k5 `a-a-b1` "no `A_a` below difference 6" refutation had
its adversarial check **cancelled**, so it is unverified; and the k5 near-`U_b` strip's conditional
"closure" rests on the read sign structure `S-O7pair`, which a checker found unsupported and which
k9's own `R^-6` integral contradicts.

**If cited, they would mislead.** The k1 `majorant-s4a` leaf claims the **original, false** S4a; it
is superseded and false as written for the contract's reduced-action row. The k4 `hamilton-rows`
leaf types `ROW1`/`ROW2` in and only checks the Hamilton-equation form (a checker gap).

## 4. Missing dependencies, unread sources, joins and sorries

- **The nine cores do not cover every H leaf.** Whole families of `h4-*` programs are unjudged:
  the k4 `map-*`/`transfer-*`/`exact-*`/`exhaustive-*`/`hamiltonian-*`/`scalar-*`/`cohomology-*`
  set (12 programs beyond the 15 read) and the k8 `read-*`/`degree-one-*`/`classical-*` set.
- **Nodes with no dedicated leaf:** H772 (only the h771 table); the `A_a`/`B_1` family of note 187
  section 4 and the `c+ - c-` check; H61-H66 beyond note 185; H71-H73/H75/H76 beyond note 186.
- **Unread sources, resting on nothing but a named join:** Herman's proof (read to the **unread
  Annexe A.2**; Rüssmann's two sources unobtainable); the topology proofs (Jordan/Schoenflies/
  invariance-of-domain read as page images in some leaves, statement-only in others; the k8
  `graph-separation-elementary` and k7 `element-tube` "second agent" passes are self-reads);
  Arnold-Kozlov-Neishtadt, Neishtadt, Sanders-Verhulst-Murdock, Hirsch-Pugh-Shub, Fenichel;
  notes 41, 87, 101, 105, 122, 124, 127, 128.
- **Read joins that no program checks:** note 52's construction (TENSOR/AVG/TUBE), note 89 (3),
  note 95, note 100, notes 129/130/181, notes 183-187, and `ROWS`, `CH-lambda`, `JQ`, `S_avg`,
  `J-conj`, `Id`, the second-digit census/assembly. `ROWS` is the single most load-bearing read
  (the sole physical input of the d-uniform graph, shared by k2 and k6).
- **Program sorries:** every k1-k6 central program rests on 1 to 4 named sorries; the k2
  `graph-transform`, `centered-twist`, `lambda-tube`, `return-comparison` programs **fail**; the k1
  `angle-regularized-atlas` program **fails**. No whole core has a sorry-free chain.
- **H-README is stale** where it says "each leaf was re-checked by a second reader". The round-4
  cores find **no genuine second-agent check of any core**; the two `strict_closed = true` claims
  (k7 `element-tube`, k8 `graph-separation-elementary`) are single leaves certified by the author's
  own re-read, and the k7 k8 reports both say a real third party is still needed.

## 5. Is H strictly closed?

**No.** Under the strict rule H is **not closed**, and no sub-node H1-H5, H6, H7, H771-H774 is
closed either. The reasons are structural, not cosmetic: (a) the original S4a clause of the core is
**false** and the corrected `S4a'` is only conditional; (b) every core is a stack of
proved-conditional/reduced leaves resting on read joins; (c) several programs that are meant to
check the load-bearing rows **fail**; (d) no core has a genuine second-agent check; and (e) at least
one refuted statement remains unfixed in a surviving parent. H additionally does not supply S, T2
or T3, so even a closed H would not finish D.

## 6. Minimal precise unresolved obligations

Ranked by how many nodes each unblocks.

1. **ROWS** — derive from the explicit Hamiltonian (the two Legendre inner means and the averaged
   torque) the leading divided return field of note 183, `(2 u2 + w Y1/4, 3 u1, v, Lambda X Y1)`,
   `Lambda = (15-35nu+w^2)/32`, with its differentiated corrections, and repair the failing
   `centered-twist` program. It is the sole physical input of `S4(EXCL)` (k2, k6), hence of `E2`,
   `FZQ` and the graph half.
2. **The d-free normal-form chart** — H1 (the d-free weighted induction `|Z_a| <= C_a p^a |y|^-3`
   on the anisotropic Cartesian tube, open at `r3-k1-data-d-free-induction-constants` with a gap in
   hypothesis S) and H2 (the corrected inverse outer chart with collected `C_I, sigma_I` and the
   `Lambda` band on `K`), plus the **S1/S2 reverse-time-Gronwall repair** `g_-t = g_(2pi-t)`. This
   makes `S4a'` unconditional in the `d`-power (k1, k8; feeds H6).
3. **S_avg** — the first-order averaging/normal-form bridge of note 183 (1):
   `D0 H = -p^4 [T/rho + O(p)]`. Rows 3 and 4, S7a, S2 and S3 reduce to it, and the `C*` row is
   equivalent to it (k4).
4. **Re-base the five parents on the centred chart** (contract `C0`/`REM_C8`, p0-ledger (i)/(ii-b),
   `TWIST-ERR`, h41 (B), h64 width) so the barrier reaches H6 (k3).
5. **Join `Id`** (the order-`N_j` residue is the frequency `+-p` part of `p^j J`) with its row-table
   companion (k5) and the **second-digit census/assembly** (k9 B1: `J=0` makes the second-digit
   amplitudes finitely many and `n`-free) — the two things the `Sigma` tie and the exact-`U_b`
   exclusion rest on. Plus `U_c`'s `(KM-iv)`.
6. **A genuine independent second-agent check** of one whole chain — the k7 direct clock family is
   nearest — and fix `direct-anchor-conversion` 3d to the `tau1 = min(T*,2pi)` form.

## 7. Best next attack

**Prove ROWS.** It is the one open obligation that is finite, explicit and checkable, it is the sole
physical input shared by the two largest cores (k2's chart half and k6's `S4(EXCL)`), it feeds `E2`,
`FZQ` and the flux/intersection inputs, and doing it requires only re-deriving the leading divided
return field from the already-written Hamiltonian while repairing the `centered-twist` checking
program. That removes the largest read join in H. Pair it with the cheap, decisive second move:
**have a genuine independent agent re-derive the six-leaf k7 direct clock chain** (fixing the
circular §3d first) and record the analysis base `B1..B9` once — that is the shortest path to the
first strictly closed node in H, and it converts "the nearest core is true but unaudited" into
either closure or a named permanent obstruction.

## 8. Files read for this verdict

`LEAF_B.md` (H/H6/H7), `H-README.md`, `H-ROUND2.md`, `H-ROUND3.md`, and the nine
`CORE-H-k1-data` … `CORE-H-k9-uc` verdicts in full; the contract
`r2-g2-corrected-interface-contract`, the k1 data/refutation leaves and the k5/k6/k7/k8/k9 core
leaves cited above; `three_bodies/general_theorem.chem.py`; and the two-curves k8 parents.
No file other than this one was written; nothing was committed; no round-1/2/3 leaf, chemlean,
the main checkout or any other worktree was touched. The full-repo `ruff`, `pytest` and
`chemlean --sorries` runs above are reported as produced, with no test or check weakened.
