# b4-x-integration-fix-r-m0-m2 (v2): R, M0 and M2 reconciled with the sibling groups

Group **x-integration** (coverage completion), residual IDs **r42-r51, r58-r60**. Serves node **R**
and nodes **M0** and **M2** of [`LEAF_B.md`](../../LEAF_B.md). Files: this note and
[b4-x-integration-fix-r-m0-m2.chem.py](b4-x-integration-fix-r-m0-m2.chem.py)
(`uv run chemlean FILE` prints `not finished (21 theorems; resting 8 on sorry, 9 on assumptions)`;
`--sorries` lists eight).

**Status: reduced.** The parent ("close R, M0, M2") is **not closed** and no rational start is
decided. This is **version 2** and it does not repeat the v1 reduction. v1 left ten sorries and
seven open residuals on the unrefuted route, several of which the sibling groups had already
**proved or refuted** while v1 ran. v2 reconciles the residuals with those results, **corrects two
of v1's readings**, and pins the rest to exact statements. The three genuine deep cores of node R
(`Claim (W)`, `Statement P`, `sorry C`) and the two of M2 (`Q_II` / `S4`) do not reduce to anything
easier; that is recorded, not hidden.

`status = proved` and `strict_closed = true` would need every step shown with no `sorry`, no
read-only join and no open reduction. The parent is not closed, so `strict_closed = false`.

## 0. The residual index, and what v2 does to each

Residual IDs are from [`B-NONH-AUDIT.md`](B-NONH-AUDIT.md) section 11 (lines 387-390).

| ID | Obligation | v1 | v2 |
| --- | --- | --- | --- |
| r42 | r1 parabolic asymptotics | sorry J1-J4 | **proved**; only the four analytic joins J-E remain (named) §2 |
| r43 | later crossings | sorry (reading) | **reading only**; named §2 |
| r44 | grid route dead | "closed elsewhere, cited" | **proved** by [b4-x-integration-r-node](b4-x-integration-r-node.md) §4; cited §2 |
| r45 | r5 / r6 | 3 sorries | **reduced** by r-node §5 to {W, P, sorry C}; cited §2 |
| r46 | Claim (W) | "pinned to sorry" | **proved** to be node R's arithmetic form (r-node 3.4); the *statement* (W) stays open §2 |
| r47 | r7 soft exclusion | proved | **proved** (r-node §7) §2 |
| r48 | M0 confinement | closed | **re-verified** here (program Part A) §3 |
| r49 | M0 pair floor from spin | strict form refuted; `eps<=0` open | corrected; **`eps<=0` now a theorem AT EVERY FAR TURN** (Part B); only the between-turns shape stays open §3 |
| r50 | M0 last-trip dichotomy | "sorts, does not certify" | = S2 compact tail, = **Statement P** for class K (pivot leaf); named §3 |
| r51 | M0 recurrence/virial | proved | **proved** (negative results) §3 |
| r58 | M2 frozen reduces to M1 | sorry `m1_fixed_pair_diameter` | **that statement is REFUTED as written** (c6 T10); corrected core = `Q_II`/`S4` §4 |
| r59 | M2 turn margin | sandwich, no fixed iff | **genuine iff** `margin <=> bounded turn radius` (c6 T7); improved constants §4 |
| r60 | note-107 gate | mechanics a sorry | **mechanics proved with no sorry** (m2-transfers-a4); cited + re-checked §4 |

The two v1 **errors** v2 corrects:

1. v1 treated `m1_fixed_pair_diameter` (r58) as an open *aim* to prove a common margin. It is
   **false as written** (Section 4): a no-final-departure Case II orbit can be unbounded.
2. v1 kept the note-107 mechanics (r60) and the r44/r46-route/r47 facts (r42-r47) as sorries after
   sibling leaves had discharged them. v2 verifies those leaves and cites them instead.

## 1. Sources, and joins made by reading

**Read this session, in this worktree.** `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`;
`notes/107-b-handover-gate.md`, `notes/41-b-matched-limits.md`; the leaves
[r1](r1-parabolic-asymptotics.md), [r5](r5-circular-limit.md), [r6](r6-forced-eccentricity.md),
[m0-confinement-bound](m0-confinement-bound.md),
[m0-pair-floor-from-spin](m0-pair-floor-from-spin.md),
[m0-dichotomy-last-trip](m0-dichotomy-last-trip.md),
[m0-recurrence-excludes-nothing](m0-recurrence-excludes-nothing.md),
[m2-turn-margin-formula](m2-turn-margin-formula.md),
[m2-frozen-reduces-to-M1](m2-frozen-reduces-to-M1.md),
[m2-gate-exact-decision](m2-gate-exact-decision.md); and the sibling leaves
[b4-x-integration-r-node](b4-x-integration-r-node.md),
[b4-m2-transfers-a4-gate-mechanics](b4-m2-transfers-a4-gate-mechanics.md),
[b4-m1-margin-c6-radial-mirror-and-fixed-pair-diameter](b4-m1-margin-c6-radial-mirror-and-fixed-pair-diameter.md),
[b4-m2-transfers-b4-caseii-diameter](b4-m2-transfers-b4-caseii-diameter.md),
[b4-m2-transfers-b3-trichotomy](b4-m2-transfers-b3-trichotomy.md),
[b4-m2-transfers-b1-carry-iff-diameter](b4-m2-transfers-b1-carry-iff-diameter.md),
[b4-s2-tail-b4-algebraic-statement-p-pivot](b4-s2-tail-b4-algebraic-statement-p-pivot.md).
**Read in the code:** `three_bodies/fact_what_is_left.chem.py` (lines 315-420: `rho`, `C`, `jm^2`,
`S1`).

**Quoted, not read.** Notes 132, 178, 179, 180, 182 are used only as quoted inside the leaves;
nothing here rests on them directly. Outside papers (Chazy, Alekseev, McGehee, Marchal-Saari, GMPS,
Herman) are **not read**; named only where a leaf names them. No float run is used as proof; every
number in the program is exact.

Joins made by reading, checked by no program (named `J` in the program header):

* **J-A** (r48). `U = T - E >= e`; a pair body is within its gap of the pair centre; the triangle
  inequality; the diameter is the largest gap. Textbook.
* **J-B** (r48). `fact_what_is_left` lines 315-420: `Tbar = G P / d`, `rho = 2 G P / W`,
  `jm^2 = (2 L^2 + 4 mu12 rho^2 Tbar)/muf^2`, `C = 6 K rho + jm^2`, `S1 = max(8 rho, 2C/K)`; every
  input is start data. Read line by line.
* **J-C** (r49, r59). The Jacobi energy split, `E_pair = E + u_k` at a turn, and the far-turn
  sandwich `cB <= u R <= CB`, `c = 275/686`, `C = 345/343`
  ([b4-m1-margin-a1](b4-m1-margin-a1-turn-sandwich-jacobi-split.md), read). *Different leaves carry
  different sandwich constants (v1 used `74/100`, `101/100`); v2 uses the sharper `275/686`,
  `345/343`.*
* **J-D** (r58). The trichotomy `(limsup R, liminf R)` -> bounded / OS+ / escape, and "an unbounded
  turn radius gives no common margin" (c6 T7, T8, T9). Read.
* **J-E** (r60, r42). The note-107 gate mechanics (re-derived with no sorry in
  [m2-transfers-a4](b4-m2-transfers-a4-gate-mechanics.md), read in full); r1's joins J1-J4.
* **J-F** (r43). Notes 132/178/182 checked by hand; the note-179 audit for equal masses. Reading
  only; no program checks a note.

## 2. Node R on the note-178..182 route (r42-r47)

Node R is **per-start** (a launch reached by the same orbit orders a return or a global radius
bound); the universal form is false because positive-speed escapes have a final outward leg
([b4-x-integration-r-node](b4-x-integration-r-node.md) §1). The sibling leaf **v2** proves the
route's structure; v1 did not have it, so v2 (this file) cites it rather than re-deriving it.

* **r42 (r1).** `r1-parabolic-asymptotics` is **proved** with no `sorry`. Its four analytic joins
  J1-J4 (tidal Taylor bound with the constant `6`, the `R`-integrals and limits, the concavity
  giving `s_inf != 0`, the planar-to-spatial extension) are **not program-checkable** in chemlean
  (no reals, no vectors). Named `sorry r1_analytic_joins_J1_to_J4` (program). The one algebraic
  constant r1 also checks, `(3/2)^2 * 2K = 9K/2`, is in r1's own program.
* **r43 (later crossings).** `r2-hypotheses-at-later-crossings` checks notes 132/178/182 **by
  reading**; equal inner masses in space go through note 179. Nothing here re-derives a note. Named
  `sorry the_later_crossing_hypotheses_hold_by_reading` (program); join J-F.
* **r44 (grid route dead) — PROVED.** [b4-x-integration-r-node](b4-x-integration-r-node.md) §4
  proves Theorem 4.1 (`2H+5 > H`) and Theorem 4.2 (box vacuity: the rounding grid refutes `Ex(C)`
  exactly when `C < H`, so r3's route is vacuous there while the chain's `C > 2H+5` is not
  refuted). I **ran** its program: `not finished (26 theorems; resting 3 on sorry, 16 on
  assumptions)`, three sorries. r44 is closed as a citation with a verified program.
* **r45 (r5/r6) — reduced to three cores.** r-node §5 records that r5's four steps are L, Q, A/B,
  O; L and Q are in `b4-r-return-tail-calculus`, A/B is r6, and O is one nonvanishing coefficient
  (covered by Statement P). The order `R^-5/2` rests on r6's sorries A, B; equal masses is sorry C.
  Named `sorry statement_P_...` and `sorry sorry_C_...` (program).
* **r46 (Claim (W)) — the route circularity is PROVED.** r-node Theorem 3.1 corrects the exponent
  dichotomy: `App(A)` and `Ex(C)` conflict **iff `A >= C`** (the direct reading is
  `R^-C < dist < R^-A`, nonempty iff `A < C`). Theorem 3.4: the route closes node R **iff** it
  proves an approximant at exponent `>= C`, i.e. **iff it proves (W)**. So (W) is node R's
  arithmetic form, not a smaller step. The *statement* (W) stays open (named).
* **r47 (r7 soft exclusion) — PROVED.** r-node section 7 proves the nullness cover arithmetic (a countable
  set is null; the classes null / measure-zero / Hausdorff-dimension / first-category are closed
  under countable change) and the finite model; the meta-step "no null-type proof can exclude
  `Q_data`" is hand (r7 itself, proved). Recorded as proved; program cross-checks the cover.

**Node R is thereby reduced to exactly three open statements: `Claim (W)` (non-circular departure),
`Statement P` (circular first leg), and `sorry C` (equal-mass circular order).** The positive-speed
escape and the return cases belong to F2 and O, not to R.

## 3. M0 (r48-r51)

### 3.1 r48 — confinement, and S1 is start data (CLOSED)

`m0-confinement-bound` proves, with J-A: `g < a` for every `a > P/(-E)`, and if `R <= S1` for all
`t >= t0` then the diameter is `< S1 + a`; with `a = 2P/(-E)`, `diameter < S1 + 2P/(-E)`. Its one
open check was whether `rho` and `C` are fixed in advance. **Closed by J-B**: `fact_what_is_left`
lines 315-420 define `Tbar`, `rho`, `jm^2`, `C`, `S1` from `W = -E` (conserved), `L` (conserved),
the NOHIT floor `d`, masses and `G` only — no `R(t)`, no trip index, no later state. So `S1` is one
fixed number for the orbit. Program Part A re-checks the chain `muf^2 jm^2 >= 2 L^2`,
`C >= 6 K rho`, and `R >= S1` giving `8 rho <= R` and `R K >= 2 C` (the explicit-size hypothesis).

### 3.2 r49 — the pair floor, corrected, and the `eps <= 0` shape at every far turn

`m0-pair-floor-from-spin` proves: `eps <= 0` gives `r >= s^2/(2 kappa)` (non-strict), strictly if
`eps < 0`. The task's **strict** form `r > s^2/(2 kappa)` at `eps <= 0` is **false** at a
parabolic pericentre (`u` perpendicular to `q`, `|u|^2 = 2 kappa/r` gives `s^2 = 2 kappa r`
exactly). Program Part B checks the corrected non-strict form, the strict-when-bound form, and the
exact witness (`kappa=1, r=2, u^2=1, s^2=4`).

**New in v2 (program Part B).** v1 called `eps <= 0` over the excursion "a hypothesis, not
derived". At a **far turn** it *is* derived. By J-C, `E_pair = E + u_k = -W + u_k` at a turn; the
far-turn sandwich gives `u_k <= (345/343) B_k/R`; so `E_pair <= -W + (345/343) B_k/R <= 0` once the
turn radius exceeds the explicit size `R >= (345/343) B_k / W`. The program checks
`the_turn_energy_is_nonpositive_beyond_a_size` and the size arithmetic
`the_size_that_makes_the_turn_energy_nonpositive`. **What stays open** is `eps <= 0` on the whole
excursion *between* turns (a bound on the pair's `d(eps)/dt` over the visit is not in the leaves),
named `sorry the_eps_nonpositive_hypothesis_off_turns`.

### 3.3 r50 — the last-trip dichotomy sorts but does not certify (OPEN)

`m0-dichotomy-last-trip` shows the three-way split is exhaustive and exclusive: (i) infinitely many
turns, (ii) a final unbounded trip (case P, outside M), (iii) a bounded tail (case M0); in case
(iii) it gets STAY given NOHIT, with margin `e = B/(4S)`. But the split **sorts** orbits; it does not
decide a given start. To prove M0 for a start one must exhibit a forward-invariant set inside `X0`
with `R <= S1`, carrying the state at `T0`, and NOHIT on it — the S2 compact tail. For class K that
set is **exactly Statement P** ([b4-s2-tail-b4-algebraic-statement-p-pivot](b4-s2-tail-b4-algebraic-statement-p-pivot.md)
Theorem 4.1: `Dec_K(d,S1) <=> P(d,S1)`, read). Named `sorry the_m0_tail_is_a_forward_invariant_set`
(program). r50 stays open, and it meets r45's Statement P.

### 3.4 r51 — recurrence and virial exclude nothing (PROVED)

`m0-recurrence-excludes-nothing` proves: recurrence on a finite-measure invariant set says nothing
about one rational start (a countable set is null); and the Lagrange-Jacobi identity
`I'' = 4E + 2U` holds for every orbit, giving a lower bound on `I` but no upper bound without a
`U`-bound. So neither tool distinguishes a confined from an unconfined start. The negative results
hold; the strong "one confined, one not" pair stays open in that leaf. No program here.

## 4. M2 (r58-r60)

### 4.1 r58 — `m1_fixed_pair_diameter` is FALSE as written; the core is `Q_II` / `S4`

`m2-frozen-reduces-to-M1` §4 states the residual as: *a Case II orbit with no final departure has a
common margin.* **That statement is false.** [b4-m1-margin-c6](b4-m1-margin-c6-radial-mirror-and-fixed-pair-diameter.md)
proves (T9) the reachable classes by `(limsup R, liminf R)` are exactly bounded `(T,T)`, fixed-pair
OS+ `(F,T)`, escape `(F,F)`; so "no final departure" (`RET`, `liminf R` finite) is
`bounded ∪ OS+`, and **OS+ is RET and unbounded**. By c6 T8 an unbounded turn radius gives no
common margin. Hence `m1_fixed_pair_diameter` fails for the OS+ orbit (c6 T10, conditional on the
GMPS join its `S3` names). I **ran** c6's program: `not finished (16 theorems; resting 5 on sorry,
2 on assumptions)`; its sorries are `S1, S2, S3, S4` and `T10`.

**The corrected M2 core.** [b4-m2-transfers-b3-trichotomy](b4-m2-transfers-b3-trichotomy.md) proves
the B/O trichotomy for all pair histories and reduces M2 to **`Q_II`** (is kind O empty in Case
II?); [b4-m2-transfers-b1-carry-iff-diameter](b4-m2-transfers-b1-carry-iff-diameter.md) proves
`MAC <=> BR <=> BD` (a margin across changes iff bounded turn radii) with no `sorry`. The
frozen-Case-II residual is **`S4`**: the Case II gate excludes the OS+ branch. Named
`sorry q_ii_kind_O_is_empty_in_case_II` (program). v1's `m1_fixed_pair_diameter` sorry is replaced
by this refutation plus the corrected residual.

*Correction to v1's r58 record.* v1 called the remainder "exactly M1 for the fixed pair" — true as a
*routing* only after the OS+ branch is removed; the gate alone does not remove it (`S4` open).

### 4.2 r59 — the turn margin: the genuine iff, and the improved constants

[b4-m1-margin-c6](b4-m1-margin-c6-radial-mirror-and-fixed-pair-diameter.md) T7 proves the **iff**:
for a fixed-pair NOHIT `E < 0` orbit, `(exists u_* > 0, for all turns n: u_n >= u_*) <=> sup_n R_n <
infinity`. The far-turn sandwich is `cB <= u R <= cB` with `c = 275/686`, `C = 345/343`
([b4-m1-margin-a1](b4-m1-margin-a1-turn-sandwich-jacobi-split.md), read). Program Part C checks
`c < C` and the two directions: `size gives margin` (`R <= cB/e` gives `u >= e`) and `margin gives
size` (`u >= e` gives `R <= CB/e`). **A fixed-turn iff is impossible** because `c != C` (the two
thresholds differ; program checks `c < C`). What **is** an iff is the statement over **all** turns,
which is T7. This sharpens v1 (which used `74/100`, `101/100` and only "not an iff at one turn").

### 4.3 r60 — the note-107 gate: the mechanics is proved with no sorry

[b4-m2-transfers-a4-gate-mechanics](b4-m2-transfers-a4-gate-mechanics.md) **re-derives** the
note-107 mechanics from `L^2 <= 2TI`, `K <= M I U^2`, the band bounds and the Cauchy step, with
**no `sorry`**: (1) excludes the band `y in [t, 1+h]` (its Theorem 2.4), (2) gives `l <= G0` (its
Theorem 3.1), and the order is frozen when the gate holds and `d > G0` (its Theorem 3.2). I **ran**
its program: `ok (52 theorems; resting 36 on assumptions)`, `--sorries` prints nothing. So r60's
v1 sorry `note_107_mechanics_and_frozen_order` is **dischargeable by verified citation**; v1's
separate arithmetic checks (the derivative identity, the closed forms, `G0` monotonicity) are kept
and re-checked in Part D/E of the program.

Program Part D checks the gate endpoint comparison, which is the whole arithmetic of the gate at
`h = 1`: `F_1(2) - F_1(1) = A B (5A/4 + 2B) > 0`, so the gate is exactly
`K > F_1(2) = (A/2+B)^2(4A+B)`. Part E checks the derivative identity `y f' - 2f =
2AB(A+By)(y^3 - h^2)`, which makes `F_h` fall then rise so its maximum on `[t, 1+h]` is an endpoint.
The census (0 frozen, 26 gate on 12 starts, 183 `neither` at `d = 1/1000`) is a4's exact
computation, cited and not repeated here.

## 5. What the program checks, and the eight sorries

**Shown exactly (rest on nothing but their own numbers):** the strict-form falsity witness; the
sandwich constants `275/686 < 345/343` (with `125/256 > 275/686`, `197/196 < 345/343`); the gate
closed forms `F_1(1) = (A+B)^3`, `F_1(2) = (A/2+B)^2(4A+B)`; the gate derivative identity.

**On assumptions (the `given`s of the analytic steps):** the `S1` start-data chain; the pull bound
beyond `S1`; the corrected pair floors; the new turn-energy reduction and its size arithmetic; the
two margin conversions; the endpoint comparison `F_1(2) > F_1(1)`.

**Eight named sorries (`--sorries`):**

1. `the_later_crossing_hypotheses_hold_by_reading` (r43) — notes 132/178/182 by hand.
2. `claim_W_is_node_R_in_arithmetic_form` (r46) — Statement (W).
3. `statement_P_the_sub_threshold_circular_first_leg` (r45, r50) — Statement P.
4. `sorry_C_is_cut_to_N1_and_N2` (r45) — equal-mass circular order.
5. `q_ii_kind_O_is_empty_in_case_II` (r58) — `Q_II` / `S4`.
6. `the_eps_nonpositive_hypothesis_off_turns` (r49) — `eps <= 0` between turns.
7. `the_m0_tail_is_a_forward_invariant_set` (r50) — the S2 compact tail.
8. `r1_analytic_joins_J1_to_J4` (r42) — r1's analytic joins.

## 6. What closes, what remains, and the assembled status

**Closed in this leaf (verified citation, or proved here).**

* **r44** (grid route dead) — r-node §4. **r46-route** (the route circularity is a theorem) —
  r-node 3.4. **r47** (nullness impossibility) — r-node §7. **r60** (note-107 mechanics) —
  m2-transfers-a4, no sorry. **r59** (the margin iff) — c6 T7, a1. All re-checked by running the
  sibling programs.
* **r48** (S1 is start data) — re-verified here. **r49** (the at-turn `eps <= 0`) — **new**,
  proved here. **r51** (recurrence/virial give nothing) — proved in its leaf.

**Refuted.** **r58**: `m1_fixed_pair_diameter` as written (c6 T10). **r49** (strict form at
`eps = 0`, already in its leaf).

**Open, pinned to exact statements.** r42 (r1's joins J1-J4), r43 (the note readings), r45/r46/r50
(Claim (W); Statement P; sorry C), r49 (the between-turns `eps <= 0`), r58 (`Q_II`/`S4`).

**Assembled status of the parent.**

* **Node R** reduces to `{Claim (W), Statement P, sorry C}` (r-node §8) — no smaller.
* **Node M0** reduces to the S2 compact tail (= Statement P for class K), with confinement closed
  and the dichotomy proved.
* **Node M2** reduces to `Q_II` (b3), i.e. `Q_II` confined to the single Case II window `2 W d <=
  Q_2` ([b4-s2-tail-trichotomy-pair-changes](b4-s2-tail-trichotomy-pair-changes.md) §6), with the
  gate mechanics proved and the 183 `neither` starts routed to the B/O split.

**Detected omissions in the other groups (from the indexes).** The residuals r42-r51 are owned by
this node and by [b4-x-integration-r-node](b4-x-integration-r-node.md); r58-r60 by the
`b4-m2-transfers-*` group. No leaf *closes* the deep cores: `Claim (W)`, `Statement P`, `sorry C`
and `Q_II`/`S4` recur as named sorries across many leaves (r-node; b3; b4; the pivot leaf). The H
interface (M1 outside the polar band) stays with the H fleet and is not touched here.

## 7. Checks run

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b4-x-integration-fix-r-m0-m2.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-fix-r-m0-m2.chem.py
uv run ruff check --output-format concise three_bodies/leaves/b4-x-integration-fix-r-m0-m2.chem.py
uv run ruff format --check three_bodies/leaves/b4-x-integration-fix-r-m0-m2.chem.py
```

Recorded exactly: `uv run chemlean` prints the `@main` line
`M0 confinement, r49 turn energy, r59 sandwich, r58 gate and refutation, r60 gate ok` then
`not finished (21 theorems; resting 8 on sorry, 9 on assumptions)`, no error; `--sorries` lists the
eight above; `--evidence` reports four theorems resting on nothing but their own numbers, nine on
assumptions, eight on sorry. Ruff check and format pass. Sibling programs re-run this session:
[b4-x-integration-r-node](b4-x-integration-r-node.md) (3 sorries),
[b4-m2-transfers-a4-gate-mechanics](b4-m2-transfers-a4-gate-mechanics.md) (no sorry),
[b4-m1-margin-c6](b4-m1-margin-c6-radial-mirror-and-fixed-pair-diameter.md) (5 sorries). `--sorries
three_bodies/general_theorem.chem.py` was not run: no file there changed. **No node closes.** This
leaf supersedes v1 of itself; it edits no old leaf.
