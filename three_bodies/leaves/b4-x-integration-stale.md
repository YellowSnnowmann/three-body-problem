# b4-x-integration-stale: the stale corrections, carried and relinked

Group x-integration, residual `x-integration-r99` (stale corrections). Kind: integration /
coverage insurance.

**Status: proved-conditional.** The carry is done up to the reading joins listed in section 1.
The value-moving arithmetic is machine-checked ([b4-x-integration-stale.chem.py](b4-x-integration-stale.chem.py):
15 theorems, no `sorry`; `ruff check` and `ruff format --check` clean). The new content over the
earlier `reduced` version of this file is a **consumer audit**: for every enumerated correction,
each "consumer to replay" edge is re-read and classified — *already at the corrected value*,
*conservative*, or *void by refutation* — so the open set shrinks from "all 26 edges stale" to a
short named list. Nothing about the motion is proved; no node is composed or closed;
`strict_closed = false`.

Program: `uv run chemlean` and `uv run chemlean --sorries` on
`b4-x-integration-stale.chem.py` both print
`ok (15 theorems; resting 7 on assumptions)`. The 7 "resting on assumptions" are the theorems
with a `given` hypothesis, not `sorry`; `--sorries` lists nothing.

## 0. What changed since the last attempt, and why

The previous version was a flat patch list: every "consumer to replay" edge was left stale, and
the file said so. That overstates the work. The round-2 and round-3 leaves were written *after*
the corrections were found, and most of them already use the corrected value or never use it.
This version reads each consumer and records which. Where the earlier file said "stale", the
audit now says "closed: the consumer already uses X" or "closed: the consumer uses only the sign",
with a line citation. Two edges are neither: the grid route (the consumer's hypothesis is
*refuted*, so its use is void, not replayable) and c3-p2 item 18 (still open). Those, plus the
H interface, are the residual of section 6.

The dependency DAG's consumer lists (its section 5) name four consumers per correction; the audit
finds that some named consumers do not use the correction at all. The DAG propagates a stale flag;
this file resolves it.

## 1. Sources, and whether read

Read here, in full: `CONTINUE.md` (the "Corrections not yet carried" list), `LEAF_B.md`,
`three_bodies/leaves/README.md`, `CORE-c2-m1.md`, `CORE-c3-p2.md`, and the sibling integration
leaves `b4-x-integration-dependency-dag.md` and `b4-x-integration-fix-inventory-coverage-stale.md`.

Read here, carriers: `s1-far-gaps-and-pair-identity.md` and
`m1o-reentry-same-pair-gap-floor.md` (both in full); `r2-g9-t3-rational-points-on-thin-sets.md`
(status, sections A/B, Corollary B.1); `c2-m1-a1-margin-iff-bounded-apocentres.md` (the sandwich
Theorem and its constant section); `c5-s2tail-B5-what-is-left-of-the-margin-core.md` (section 7);
`r3-grid-approximation.md` (head and the `(CH)` section); `r2-g6-r-ch-exponent-chain.md`,
`r2-g6-r-ch-alpha-below-one-or-refute.md`, `r4-exponent-comparison.md` (heads);
`h41-section-chart-uniform.md` (head); `r2-g6b-ub-seventh-pole-nonvanishing.md` (head).

Read here, consumers: `s1-escape-and-return-endpoint-hypotheses.md` (the admitted-state block),
`s1-spin-and-energy-drift-whole-excursion.md`, `r2-g1-drift-uniform-S-star.md`,
`r2-g1-drift-true-exponent-sharp.md`, `r2-g4-ledger-K1-per-trip-margin-loss-true-flow.md`,
`m2-turn-margin-formula.md`, `t3-negative-energy-zero-measure-exceptional-set.md`,
`c2-m1-a4-no-open-certificate-near-the-horseshoe.md`, `c2-m1-c4-rescope-node-m1.md`,
`b4-s2-tail-cross-node-assembly.md` (the S2-interface block),
`c3-p2-s1-l3-liouville-gap-ladder.md`, `c3-p2-s3-l3-no-semialgebraic-arcs.md`.

Read here, H side: `H-ROUND2.md` (G5-p4-terms, G6a) and `ROUND3.md` (k4) — for the H-owned items.

**Quoted, not read here:** notes 183, 184, 187, 89 (all H-owned; cited through `H-ROUND2.md` /
`ROUND3.md` and the leaf carriers, never opened in this session). No outside paper is used;
nothing here rests on a quoted source.

Joins by reading (no program checks them): **J1** the attribution of each old text to its carrier
leaf; **J2** the consumer audit of section 2 (which consumer uses the corrected value, read off the
consumer's body); **J3** the H-owned interface items of section 3. The arithmetic of section 4 is
checked; J1–J3 are not.

## 2. The patch list (carrier, old -> new, consumer audit)

Each item gives the target, the old text, the replacement, the carrier, and the audit of the
consumers the DAG names. "Closed" means the edge needs no replay.

### 2.1 S1 far-gap: the side condition is `d <= a` (or `d < a(1+e)`), not `d <= 2a`

* **Old.** "for `d <= 2a`, `r_min >= d` iff `J >= 0`."
* **Replacement.** "for `d <= a` (or `d < a(1+e)`), `r_min >= d` iff `J >= 0`."
* **Carrier.** `s1-far-gaps-and-pair-identity.md` (part (b) false, corrected form proved; no
  `sorry`). It proves: `J = (kappa/a)(p-d)(P-d)`; `J >= 0` iff `d <= p` or `d >= P`; the far branch
  `d >= P` has `J >= 0` yet `r_min = p < d`; and the corrected directions `d < P => p >= d` and
  `d <= a => p >= d`.
* **Consumer audit.** *Closed on all four.*
  * `s1-escape-and-return-endpoint-hypotheses.md` (the admitted-state block) uses `d <= a_lo` and
    states the correction itself: "the pericentre test `J >= 0` is correct only for `d <= a` (that
    leaf proves `d <= 2a` is not enough)". Already at the corrected value.
  * `r2-g1-drift-uniform-S-star.md` uses "`J >= j_*/2 >= 0`, `d <= a(t)`, `0 <= e < 1` give
    `inner_gap_from_margin`". Already at the corrected value.
  * `s1-spin-and-energy-drift-whole-excursion.md` never states the `J`-test (grep: no `J`, no
    `d <= 2a`); it inherits note 87's use of the true direction, which the carrier checked.
  * `r2-g1-drift-true-exponent-sharp.md` does not invoke the `J`-test either (grep: no `J`, no
    `d <= 2a`); its far-gap use is part (a) (`R >= c r_max + d`), unaffected by the correction.
* **Program.** `apsidal_factorisation`, `corrected_direction_below_apocentre`,
  `corrected_direction_at_most_a`, `necessary_direction_holds_for_every_d`,
  `false_branch_is_nonempty_for_every_eccentricity`, `false_branch_point_has_J_positive_and_r_min_below_d`,
  `round1_counterexample_at_the_apocentre`. These are GENERAL (unknown `a, e, d`), not instances:
  for every `0 < e < 1` the far branch is nonempty and `P = a(1+e) < 2a`, so `d <= 2a` never
  excludes it.

### 2.2 M1 re-entry loss: `S^-3/2`, not `S^-2`

* **Old.** "the claimed loss `d - C S^-2`."
* **Replacement.** `d' = d - C S^-3/2` (Theorem A), with the sharp constant
  `c_* = (9/40) mu a0^2 e0 |s0| / (kappa sqrt Gamma)` (Theorem B).
* **Carrier.** `m1o-reentry-same-pair-gap-floor.md` (refuted as stated, corrected proved; 3 named
  `sorry`s; one float run, marked evidence).
* **Consumer audit.** *Closed on all four.*
  * `r2-g4-ledger-K1-per-trip-margin-loss-true-flow.md` uses exponent `3/2` throughout ("the margin
    loss is `S^{-3/2}`"; K1-sharp). Already at the corrected value.
  * `r2-g1-drift-true-exponent-sharp.md` proves the `3/2` exponent ("`3/2` is sharp"). Carrier of
    the sibling `spin-exponent` correction.
  * `r2-g1-drift-uniform-S-star.md` uses "Given DR with a loss `C_L S^-3/2`". Already corrected.
  * `m2-turn-margin-formula.md` does not use the re-entry loss at all (grep: no `S^-2`, no `3/2`);
    the DAG's edge is spurious.
* **Program.** `reentry_leading_coefficient_is_double_the_reviewed_constant` (the draft `c_* = 9/20`
  is twice the reviewed `9/40`), `corrected_floor_is_lower_than_the_claimed_floor`,
  `correction_is_not_conservative_for_the_reentry_floor`. The last is the important one: for
  `k >= 2`, `S = k^2`, the corrected loss `1/k^3` exceeds the claimed `1/k^4` by the factor
  `k = S^(1/2)`. **This correction strictly weakens every consumer's floor**, so unlike the
  sandwich constant it *cannot* be discharged by a sign argument; the audit shows the consumers
  were replayed, and the program shows why the replay was necessary.

### 2.3 T3 row: a zero-measure set cannot hold every rational of an open piece

* **Target.** `LEAF_B.md` line 126, the T3 row.
* **Old.** "Exceptional sets of zero measure can contain every rational point."
* **Replacement.** Corollary B.1 of the carrier: "`X` null in `U`" and "`X` contains all rationals
  of `U`" are incompatible for `U` open; a null `X` can hold a Zariski-dense set of rationals only
  on a non-open (nowhere-dense) piece.
* **Carrier.** `r2-g9-t3-rational-points-on-thin-sets.md` (status reduced; Theorem B and Corollary
  B.1; the correction is its section G / Corollary B.1).
* **Consumer audit.** *Closed.* `t3-negative-energy-zero-measure-exceptional-set.md` already carries
  the corrected statement: it has Lemma 1 (rationals are dense, so a set with interior has rational
  points), Proposition A, and Theorem C ("no finite scheme covers a Zariski-dense set of rational
  points"), and states that the exceptional set "need not be null". Already at the corrected value.

### 2.4 The grid route to node R is dead: `(CH)` is refuted and circular

* **Old.** `(CH)`: an affine upper bound `C(H) < H` for some `H` from notes 125/131/132.
* **Replacement.** `(CH)` fails for every `C` that chain can give: `C(H) > 2H + 5` (plane),
  `> 2H + 6` (space). For `C < H`, `(H132)` is equivalent to node R itself, so the route is
  circular.
* **Carrier.** `r2-g6-r-ch-exponent-chain.md` (refuted), `r2-g6-r-ch-alpha-below-one-or-refute.md`
  (refuted: "the r3 grid route cannot close node R"), `r4-exponent-comparison.md` (refuted).
* **Consumer audit.** *Void by refutation, not replay.* `r3-grid-approximation.md` still treats
  `(CH)` as an open join ("`C(H) < H` is the real content and is not proved here"; "not visible from
  note 132") and builds its section 3 on `(H132)` and `(CH)`. Since `(CH)` is refuted, that use is
  void: `r3-grid`'s grid argument contributes nothing to node R. Withdrawing that contribution is an
  edit to `r3-grid` and `r4`, owned by those leaves; it is not a "replay with a new value". This is
  residual R1 of section 6.
* **Program.** `the_grid_hypothesis_is_vacuous` (`2H + 5 > H` for every `H > 0`, so `(CH)` cannot
  hold against the chain's bound).

### 2.5 The superseded sandwich constant

* **Old.** K6's lower constant `2325/4802` (about `0.484`).
* **Replacement.** `c2-m1-a1`'s `275/686` (about `0.4008`), with `(275/686) B <= u_n R_n <=
  (345/343) B`.
* **Carrier.** `c2-m1-a1-margin-iff-bounded-apocentres.md` (the sandwich Theorem).
* **Consumer audit.** *Conservative; cosmetic edit only.* `c2-m1-a4-no-open-certificate-near-the-horseshoe.md`
  still prints `0.484` and `u_n >= (2325/4802) B/S`; `c2-m1-c4-rescope-node-m1.md` still prints
  `u > 0.484 B/R`. `CORE-c2-m1.md` section 3: "Only positivity is used anywhere, so no conclusion
  changes." The program confirms both constants lie in `(0, 1/2)` and agree within the factor
  `93/77 < 2`, so a consumer that used only "there is a positive lower bound" is unaffected; only
  the printed number is stale and should be changed to `275/686` when `a4`/`c4` are next touched.
* **Program.** `both_sandwich_constants_are_positive_and_below_a_half`,
  `the_two_constants_agree_within_a_factor_two`, `sandwich_decimal_is_a_truncation`.

### 2.6 H-owned items (interface only; not applied here)

Notes 183/184 (`C` must be `C_new`; `O(p^5)` -> `O(p^6)` for the in-plane rate), note 187 (the
order-seven pole pair is empty at `a = 0`; `c_+ - c_- != 0` fails), note 89 (`tau1 = 40` not
needed), and the H41 chart (not uniform in `d`) are H-owned. The consumers are H3, H4, H772/H773,
the h12 clock, and H42/H43. This file states the interface and edits no `h-*`, `r3-*`, `h4-*` or
`CORE-H-*` file. See section 3.

## 3. The H-owned interface (outside-H statement; H dependency left open)

For the H fleet, and for any outside-H leaf that must consume an H result, the exact interface is:

* **Notes 183/184, the torque coefficient.** `H-ROUND2.md` G5-p4-terms, "Refutation (source
  ledger)": `D0 C_old - D0 C_new = p^4 J + O(p^5)`, `J` nonzero when the inner phase advances a
  quarter turn mod `pi`; "H3 and H4 must use `C_new`." `ROUND3.md` k4 confirms: the section shift
  "(b) is false for the physical `C_old` and true for `C_new`" (`r3-k4-cnew-section-shift`). The
  outside-H dependency is: no outside-H leaf may cite the round-1 statement `D0 C = p^4[T + O(p)]`
  for the physical `C`; it is refuted.
* **Note 187.** `r2-g6b-ub-seventh-pole-nonvanishing.md`: "refuted, conditionally" (on the open rule
  V4 and joins J1–J3) — at `a = 0` the order-seven row is empty, so `Q7 = 0` at every point of
  `U_b`, and the exceptional set is all of `U_b`; the correction uses the order-ten tide.
  `r2-g6b-cplus-minus-nonzero-A-a-B1.md` refutes the second claim with corrected statements.
* **Note 89 / the clock window.** `H-ROUND2.md` G6a: "the statement '`tau1` must be 40' is
  refuted"; window geometry and the inner-floor leaf show `tau1 = 20` works and in the end no fixed
  window is needed. The eccentricity form `e <= C p^2` fails at an apoapsis start (`r2-g6a-window-geometry`,
  `r3-k7-clock-apoapsis-counterexample`).
* **H41.** `h41-section-chart-uniform.md`: "reduced; the statement as given is false in one clause"
  — "all constants are uniform in `d`" fails for the physical return time; H42/H43 must carry
  explicit powers of `1/d`.

The dependency left open: the H fleet owns the repair (the `r3-k4-cnew-*` leaves, `r2-g6a`, the
`h41`/`h42`/`h43` chain). This file supplies the outside-H consumers' obligation to *not* use the
refuted forms, and no more.

## 4. Machine-checked, and what is only read

Checked in `b4-x-integration-stale.chem.py` (exact fractions, no `sorry`):

* the general apsidal criterion: `J = (kappa/a)(p-d)(P-d)`; the corrected directions; the far branch
  nonempty for every `0 < e < 1`; the two round-1 counterexamples;
* the re-entry factor-two correction, the lower true floor, and the unbounded non-conservativity
  (`loss_corrected = k * loss_claimed`);
* the sandwich bracket `0 < 275/686 < 1/2`, `0 < 2325/4802 < 1/2`, ratio `93/77`, and the `0.484`
  truncation;
* the c5-s2tail-B5 arithmetic `8/9 - 32/49 = 104/441`;
* the grid hypothesis `2H + 5 > H`.

Only read (no number): the T3 sentence replacement, the grid-route refutation, the H-owned items,
and every consumer-audit line of section 2. None of these is re-derived here.

## 5. The cross-leaf conflicts (consumer audit)

Source: `CORE-c3-p2.md` section 3 items 16 to 18; `CORE-c2-m1.md` section 3.

* **`c3-p2-s1-l3` leans on the refuted `l4`.** l3 hopes `N* <= 8` from l4's "`a_8 != 0` on the
  circular magic angle"; l5 has an exact point with `a_4 = ... = a_8 = 0`. **Audit:** l3 itself
  flags the doubt ("if l4's `a_8` is the full coefficient") and keeps `(C)` open
  (`c3-p2-s1-l3-liouville-gap-ladder.md`). The conflict is carried *inside* l3, not stale across
  leaves. `c3-p2-s3-l3-no-semialgebraic-arcs.md` was replayed in its second pass (it read l5 and
  drops the beyond-all-orders route). Open piece: whether l5's point is in the H16 family (below).
* **`l4`'s uniform order is about the multipole means only.** l1 puts the first phase term at
  order 7, l5 a torque term at order 8, so `J-AV-high` fails as stated. **Audit:** l4's own leaf
  doubts `J-AV-high` (`c3-p2-s1-l4-exceptional-variety-codimension.md`); carried there.
* **`l5`'s counterexample point may lie outside H16.** The cancelling `h` puts the outer periapse
  inside the binary. **Audit:** open. Nobody has checked whether the point lies in note 16's family.
  This is residual R2 of section 6. Carrier: `c3-p2-s1-l5-beyond-all-orders-remainder.md`;
  `CORE-c3-p2.md` item 18.
* **`c5-s2tail-B5` refutes "only `NB(d, S1)` is left of S2".** **Audit:** *closed.* The consumers
  the DAG names (`c5-s2tail-C4`, `t2-finite-checkability-of-witnesses`, `r2-g4-ledger-L4`) do not
  restate the claim. The leaf that framed it, `b4-s2-tail-cross-node-assembly.md`, already lists
  `ID` as a separate open row ("pair identity at the launch | S2's `ID` row | **OPEN**") and treats
  the S1 feed as internal to node S1 (its section 8). Already at the corrected position.
  *Label note.* The task lists this as "`c2-m1-b5` refutes 'only NB left of S2'". The carrier is
  `c5-s2tail-B5` (its section 7); `c2-m1-b5` is the equal-mass fixed-pair oscillatory-orbit leaf and
  does not state the claim.
* **The superseded sandwich constant.** See 2.5; conservative.

## 6. Residual: the open items and their precise obstruction

1. **R1. The grid route (section 2.4).** `r3-grid`'s `(CH)` is refuted, so its grid use is void.
   The *edit* — withdrawing the grid contribution to node R in `r3-grid` and `r4` — belongs to
   those leaves and is not a numeric replay. Precise obstruction: the correction removes a
   hypothesis; the consumer's argument is invalidated, not re-valued, and only its owner may mark
   it void.
2. **R2. c3-p2 item 18.** Whether l5's exact point (`a_4 = ... = a_8 = 0`, circular inner orbit,
   `cos^2 i = 1/3`, `h^2 = 49/3456`) lies in the H16 family (where `Sigma` is defined). This
   decides whether the l4 refutation lands on the set c3-p2 is about. It is an
   algebraic-geometry membership question about note 16's family; no program here decides it, and
   note 16 is a hand proof under review. Left open.
3. **R3. The H interface (section 3).** Notes 183/184, note 187, note 89 and H41 are repaired by
   H-owned leaves; this file states the interface and edits none of them.
4. **R4. The cosmetic constant.** `c2-m1-a4` and `c2-m1-c4` should print `275/686` in place of
   `0.484`; the verdict is unchanged.

Strict closure needs R1–R4 done and a second-agent sound check; neither is in this file.

## 7. Relation to the sibling integration leaves

`b4-x-integration-dependency-dag.md` section 5 tabulates ten corrections with a replay fixed point
and keeps four items (`spin-exponent`, `j4-order-count`, `m2-frozen-diameter`, `octupole-survives`)
this file does not restate; it propagates a stale flag without resolving it. This file is the r99
leaf of record and resolves the flag: it re-reads the consumers and shows most are already at the
corrected value. `b4-x-integration-fix-inventory-coverage-stale.md` section 7 is the r99 ledger of
counts; this file agrees with its carriers and adds the consumer audit. `spin-exponent` and
`j4-order-count` remain the DAG's, as there noted.

## 8. Checks

    uv run chemlean three_bodies/leaves/b4-x-integration-stale.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-x-integration-stale.chem.py
    uv run ruff check three_bodies/leaves/b4-x-integration-stale.chem.py
    uv run ruff format --check three_bodies/leaves/b4-x-integration-stale.chem.py

All four pass. The chemlean lines read `ok (15 theorems; resting 7 on assumptions)`; `--sorries`
lists nothing, because the program has no `sorry`. `ruff check` prints "All checks passed!";
`ruff format --check` prints "1 file already formatted".

Not run for this file: `pytest` and `chemlean --sorries` on `three_bodies/general_theorem.chem.py`
(belong to the final judge). This leaf changes no program under `general_theorem.chem.py`, so its
sorry list (the single `what_is_left_is_open`) is unchanged.
