# b4-t-termination-ledger-k: class K, the sharp two-sided pin, and why K is the fate question

Group **t-termination**, strategy "T1 soundness ledger and clearance". Class K is the obligation:
**one `u > 0` and one set of constants bounding every turn, for every trip index, across pair
changes.** It owns the three ledger rows

    M1.MARGIN_COMMON    one u > 0 with u_turn >= u at every turn of every trip
    M1.TRIP             the same margin at every trip index, through re-entry and the next launch
    M2.FINITE_CHANGES   the pair identity carried across every change of the nearest pair

of [t1-hypothesis-ledger](t1-hypothesis-ledger.md) section 5. Inventory residual
**t-termination-r4** (the `r1-r9` line of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 10, `r4` =
class K). It supplies the `K` conjunct of the `V_B` soundness join `S+(V_B) = L_B and K and Rt
and Z and C_B` of [b4-x-integration-verifier-ledger](b4-x-integration-verifier-ledger.md)
section 4. Program: [the checks](b4-t-termination-ledger-k.chem.py) (20 theorems; `--sorries`
lists three; `ruff check` and `ruff format --check` clean).

**This pass is not the earlier reduction.** The earlier leaf said "the margin is the margin face
of a bounded diameter", from a **one-sided** K3 bound `u >= 104 B/(441 R)`, and left class K as a
three-way disjunction (I-K-H, or an exact certificate, or K4.F). This leaf proves the **two-sided**
form from `c2-m1-a1`, which is an equivalence, and draws the consequence the earlier leaf left
implicit: the two margin rows *are* the fate-B statement, so class K is not an independent
conjunct of the ledger at all. The pair-change clause is shown to be free for the margin rows,
which removes the earlier leaf's K4 summable-loss detour for them. What remains separate is the
**change count**, and that is K4.F.

**Status: reduced. `strict_closed = false`.** What is shown, conditional only on the named hand
joins below:

1. **The sharp two-sided pin** (sections 2, Theorem P1, from `c2-m1-a1` / K6). At a **far turn**
   of the nearest pair (`R >= 8 r`), with `w = B/R`, `B = m_k M_p`,
   `(275/686) w <= u <= (345/343) w`, i.e. `u R / B` lies in `[0.4008, 1.0059]`. The earlier leaf's
   lower constant `104/441 = 0.2358` was one-sided and weaker; the upper side is what makes the
   next item an equivalence. **Correction kept:** the pin holds at a *far* turn only; a turn with
   `R < 8 r` (inside the section) is not covered, and the earlier statement "at every turn" was
   too wide. The trip turns are far turns, since `R >= S1 = 8P/e` gives `R >= 8 r` by K3 (F3).
2. **The margin rows are equivalent to a bounded turn radius** (section 3, Theorem P2).
   Pointwise: `u >= u* > 0` gives `R <= C B/u*`, and `R <= D` gives `u >= c B_min/D`. Hence
   `M1.MARGIN_COMMON` **iff** `sup_n R_n < infinity`, and — because the constant `c B_min/D_max`
   carries no index and nothing is summed — `M1.TRIP` is the *same* statement, not a second row.
3. **A pair change is free for the margin** (section 4, Theorem P3). `B` takes at most three
   values, all in `[B_min, B_max]`, so at every far turn of whatever pair is nearest
   `u >= c B_min/D_max`. So the "across pair changes" clause of class K adds nothing to the two
   `M1` rows; no loss is carried and nothing is summed.
4. **The precise obstruction** (section 5, Theorem P4). With (2), `M1.MARGIN_COMMON` is exactly
   the statement "the far turns are bounded", which by J-DIAM is exactly the **kind-B** property
   for a `NOHIT` start with infinitely many trips. So the `K` conjunct of `S+(V_B)` is not
   independent of the conclusion: it *is* the conclusion. A pinned row with unbounded radius has
   no margin floor, and a finite prefix cannot decide the row: no local, per-trip or prefix test
   closes it. By `c1-c4` (cited) a total margin procedure is a decision of `B_strict`.
5. **`M2.FINITE_CHANGES` is the one separate unit** (section 6). Under "carry the margin across
   each change" it is free (item 3). Under "the change count is finite / computable" it is *not*
   implied by a bounded turn radius (a model, checked) and is open (K4.F); the figure-eight
   refutes the universal form.
6. **The summation route is dead** (section 7, from K1). A constant per-trip bound `C S^-3` sums
   to infinity, so the margin cannot come from carrying per-trip losses.

The **H interface I-K-H** (section 8) states the one input class K still needs and leaves its
derivation to the H fleet. The three named sorries are in section 9. No node closes and no
rational start is decided either way.

## Sources, and whether I read them

| Source | Status |
| --- | --- |
| [c2-m1-a1-margin-iff-bounded-apocentres](c2-m1-a1-margin-iff-bounded-apocentres.md) (the sandwich, its section 3 sorries, J-seq, J-time) | **read in full.** The pin and the equivalence are its; the two fractions are re-derived here |
| [c2-m1-c4-rescope-node-m1](c2-m1-c4-rescope-node-m1.md) (the per-start trichotomy), [c1-c4-margin-procedure-decides-B-on-M1](c1-c4-margin-procedure-decides-B-on-M1.md) (Theorems 1 to 4, the models of its section 9) | **read in full** (c1-c4 read to its section 10). Cited for J-FATE |
| [CORE-c2-m1.md](CORE-c2-m1.md), [CORE-c1-drift.md](CORE-c1-drift.md) (verdicts: "M1 holds exactly when `sup_n R_n < infinity`"; "c1 is the B-certification problem") | read |
| [r2-g4-ledger-K1](r2-g4-ledger-K1-per-trip-margin-loss-true-flow.md), `-K2`, `-K3`, `-K4`, `-K5`, `-K6` | **read in full** (K6 as cited inside c2-m1-a1). The sum route (K1) and the change count (K4) are used |
| [t1-hypothesis-ledger](t1-hypothesis-ledger.md), [b4-x-integration-verifier-ledger](b4-x-integration-verifier-ledger.md), [b4-x-integration-fix-t1-ledger-rows](b4-x-integration-fix-t1-ledger-rows.md) | **read in full** |
| [m1o-no-summable-shortcut](m1o-no-summable-shortcut.md), [r2-g4-ledger-L4](r2-g4-ledger-L4-reentry-pair-identity-handoff.md) | read (used as cited) |
| `LEAF_B.md`; `CONTINUE.md`; `leaves/README.md`; `B-NONH-AUDIT.md` sections 10, 11 | read |
| `the_end_state.chem.py` line 11; `m2-turn-margin-formula.md`, `m0-confinement-bound.md` (via c2-m1-a1) | read at the citations, as `c2-m1-a1` reads them |
| Hessian of `1/abs(z)`, Taylor remainder, mean value inequality, spectral theorem (the three sorries of c2-m1-a1) | **not read**; textbook, and only inside J-PIN |
| GMPS, Chazy, Herman, Chenciner-Montgomery figure-eight | **not read**; quoted in K4 / c2-m1-a1. Nothing here rests on their wording |
| notes 107, 108, 109, 132, 178, 182 | **not read**; only as quoted in K1/K4 |

Nothing rests on a source only quoted: each load-bearing step is a named join, and `c2-m1-a1`,
`c1-c4`, the K1 to K6 leaves and the ledger leaves were read.

## Joins made by reading (no program checks them)

* **J-ROW.** Each row (id, status in both readings, class) is my reading of
  `t1-hypothesis-ledger.md` section 5 and `B-NONH-AUDIT.md` section 10; the program checks the
  shape only (the ids, the class partition, the open lists).
* **J-NOHIT.** `NOHIT(x, d)` is `r12, r13, r23 >= d` for all `t >= 0` (`the_end_state.chem.py`
  line 11). Used in the words of the rows and in the far-turn hypothesis.
* **J-PIN.** At a far turn `u = w - motion + tide` with `w = B/R`, `motion = (f/2)|Y'|^2 >= 0`,
  `|tide| <= (2/343) w` for `R >= 8 r`, and `motion <= w/2 + (32/343) w` at an apocentre. These
  are the hand steps of `c2-m1-a1` section 3 (its J-link, and its three named textbook sorries:
  the Hessian bound, the Taylor remainder, the mean value inequality). The program re-derives only
  the two fractions `1/2 - 34/343` and `1 + 2/343`. `B = m_k M_p`.
* **J-SEQ.** The step from the pointwise pin to `(exists u>0 for every far turn) iff
  sup_n R_n < infinity` is `c2-m1-a1` J-seq (by hand); the program checks the two pointwise
  directions.
* **J-DIAM.** `sup_t (diameter) < infinity` iff `sup_n R_n < infinity` on a `NOHIT` orbit with
  `E < 0`: `diameter <= R + r` with `r <= P/e` (K3 F3), and `R` is largest at a turn (`c2-m1-a1`
  J-time). Used to read the margin floor as the kind-B statement.
* **J-FAR.** A trip turn is a far turn: `R >= S1 = 8P/e` and `r <= P/e` give `R >= 8r` (K3 F3,
  `m0-confinement-bound`). Used in section 2.
* **J-TRIP.** A "trip" is a launch to the next launch of the same orbit; its turns are the far
  apocentres of the held pair (`t1-invariant-set-induction` section 1, `LEAF_B.md`). M1.MARGIN_COMMON
  quantifies over trip turns; turns inside the section are M0/class-C business.
* **J-CERT.** The other route to class K — an exact invariant certificate — is the K5 reduction
  "one finite certificate keeps the margin at every trip index" (K5 Theorem 2); cited, not
  re-derived.
* **J-FATE.** A total margin procedure on the M1 class is a decision of `B_strict`, and the soft
  properties (scaling, semicomputability, hit-search) do not give it: `c1-c4` Theorems 1 to 4 and
  its models A, B, C in section 9, read. Cited in section 5.
* **J-join.** Class K is one conjunct of `S+(V_B)` (b4-x-integration-verifier-ledger section 4).
  This leaf supplies the `K` conjunct up to I-K-H and the change count; it does not supply `C`.

## 1. Class K, stated precisely, and what the earlier leaf got right

Fix `G = 1`, exact rational masses, energy `E < 0`, hit distance `d > 0`, and `NOHIT(x, d)`. Let
`P = m1 m2 + m1 m3 + m2 m3`, the section `S1 = 8P/e` with `e = -E`, and `B_k = m_k (M - m_k)` for
the far body `k`. At a time let `u = E_pair - E` be the margin of the nearest pair and `R = |Y|`
the far-body radius. A **far turn** is a time with `R' = 0`, `R'' <= 0` at the held pair and
`R >= 8r`; a trip turn is one such (J-FAR). Class K is: one `u* > 0` and one constant set — a gap
floor `d`, a diameter `D_max`, a least trip time `tau0` — such that at **every far turn of every
trip, across every change of the nearest pair,** `u >= u*`.

The program checks that class K is exactly the three rows, that they are among the 15 promise-open
rows and stay OPEN in the total reading, and that the six kind classes plus the clearance class
partition the 20 OPEN rows (`class_k_is_the_three_margin_rows_open_in_both_readings`).

**Kept from the earlier leaf, restated.** The refuted reading is not repeated: `S(V)` alone does
not suffice for `D` (`t1-hypothesis-ledger` Lemma 4, `V_BAD`). Class K is a **kind** obligation,
not the clearance `C`; it supplies the `B` answer, and `C` is owned elsewhere.

## 2. The sharp two-sided pin (replaces the earlier one-sided K3 bound)

**Theorem P1 (`c2-m1-a1` sections 2 to 3; J-PIN).** At a far turn of the nearest pair, with
`w = B/R`,

    (275/686) w  <=  u  <=  (345/343) w,      275/686 > 0.4008,  345/343 < 1.0059.

*Proof.* `c2-m1-a1` writes the margin at a turn as `u = w - motion + tide`, the Kepler term `w`
minus the outer radial motion plus the tidal correction. For `R >= 8 r` the tide obeys
`-(2/343) w <= tide <= (2/343) w`, and at an apocentre `0 <= motion <= w/2 + (32/343) w`. Lower:
`u >= w - (w/2 + 32w/343) - 2w/343 = (1/2 - 34/343) w = (275/686) w`. Upper:
`u <= w + 2w/343 = (345/343) w`. ∎ (Program: `the_pin_constants_...`,
`a_far_turn_margin_is_at_least_...`, `a_far_turn_margin_is_at_most_...`,
`the_far_turn_margin_is_pinned_to_the_kepler_term`.)

Two corrections of the earlier leaf, kept:

* **One-sided, then weak.** The earlier leaf used only `u >= 104 B/(441 R) = 0.2358 B/R`, about
  1.7 times weaker than `c B/R`, and it gives no upper side. The upper side is not decoration:
  without it there is no *converse* (a margin forces a small radius), and the reduction is not an
  equivalence.
* **"Every turn", not only far turns.** The pin holds where `R >= 8 r`. The earlier statement "at
  every turn of every trip" is right because trip turns are far turns (J-FAR), but the earlier
  program smuggled the far-turn bound in as a `given` and did not say so. A turn inside the
  section (`R < 8 r`) is not covered and the margin there may be negative; that case is M0/class C.

The upper side `u <= (345/343) w` needs only `motion >= 0`, so it holds at every time with
`R >= 8 r`, not only at a turn (`c2-m1-a1` section 1).

## 3. The margin rows are equivalent to a bounded turn radius

**Theorem P2 (`c2-m1-a1` Lemma, J-PIN, J-SEQ).** On the domain of class K, for the far turns
`n`:

    (exists u* > 0 with u_n >= u* for every n)   iff   sup_n R_n < infinity.

Quantitatively, `u_n >= u*` gives `R_n <= C B_max/u*` and `R_n <= D` gives
`u_n >= c B_min/D`, with `c = 275/686`, `C = 345/343`.

*Proof.* Pointwise from P1: `u R / B` lies in `[c, C]`, so `u <= C B/R` gives `R <= C B/u` and
`u R >= c B >= c B_min` with `R <= D` gives `u >= c B_min/D`. The two directions as statements
about sequences are J-SEQ. ∎ (Program: `a_margin_floor_bounds_the_turn_radius_at_one_turn`,
`a_turn_radius_bound_gives_the_margin_floor_at_one_turn`,
`the_far_turn_margin_floor_and_the_radius_bound_are_equivalent`.)

**Consequence for the ledger (`a_bounded_turn_radius_gives_one_margin_at_every_turn_with_no_index`).**
The constant `c B_min/D_max` carries **no trip index** and nothing is summed: it is the same at
turn 0 and at turn `n`. So `M1.MARGIN_COMMON` and `M1.TRIP` are **one** statement, namely
`sup_n R_n < infinity`, not two independent rows. The earlier leaf treated `M1.TRIP` as a second
induction over the trip index (its Theorem K2); that induction is only needed on the certificate
route (J-CERT), not on the pin route.

## 4. A pair change is free for the margin (new)

**Theorem P3 (J-PIN, section 2).** `B = m_k M_p = m_k (M - m_k)` takes at most three values, one
per far-body choice, all in `[B_min, B_max]` (`the_pair_change_factor_is_one_of_three_...`). The
pin at a far turn of the *new* nearest pair is `c B_new/R <= u <= C B_new/R`; since
`B_new >= B_min`, `u >= c B_min/R >= c B_min/D_max`. So

    at every far turn, for every choice of nearest pair, u >= c B_min / D_max,

with one constant, and nothing carried across the change. The program checks the three-value fact
and the assembly (`class_K_carries_the_margin_across_every_pair_change_without_a_sum`).

*Why this is new.* The earlier leaf put the pair-change margin on the K4 route ("a summable loss
below the margin", K4 B6, open). Theorem P3 shows the margin rows do not need that route at all:
the pin restores the margin at every turn from the radius bound, so a change of `B` (a factor at
most `B_max/B_min`) cannot drop it. The K4 summable-loss statement stays the route for a
*different* reading — carrying the previous turn's margin through the change as a plain
sequence — and that reading is not the ledger's. This removes the pair-change clause from
`M1.MARGIN_COMMON` and `M1.TRIP`.

*Caveat.* The pin speaks at a far turn, a smooth local maximum. A maximum that sits on a switch of
the nearest pair is a kink, not a far turn, and is not covered: that is exactly `M2` (K3 join 3,
K4-kink). Theorem P3 covers the turns before and after a change, which is where `M1.MARGIN_COMMON`
and `M1.TRIP` read, not the kink instant.

## 5. The precise obstruction: the K margin rows are the fate question

**Theorem P4 (P2, J-DIAM, J-FATE).** For a `NOHIT` start with `E < 0` and infinitely many far
turns, the margin floor `u_n >= u* > 0` is equivalent to `sup_n R_n < infinity`, which by J-DIAM is
equivalent to a bounded diameter, which is the definition of **kind B**. Hence:

1. **The `K` margin rows are the conclusion, not a conjunct.** `S+(V_B)` is `L_B and K and Rt and
   Z and C_B`; but the `K` half (its two `M1` rows) is logically equivalent to `kind B`, the very
   answer `V_B` gives. So no discharge of `L_B`, `Rt`, `Z`, `C_B` supplies the margin rows: they
   stand for the whole fate question on `B`-starts.
2. **No local, per-trip or prefix test closes it.** A pinned row with unbounded radius has no
   margin floor (`a_pinned_sequence_with_unbounded_radius_has_no_margin_floor`), and a finite
   prefix cannot tell a bounded row from an unbounded one
   (`a_finite_prefix_cannot_decide_the_margin_row`, a model: two radius rows agree on the first
   five turns and differ after). This is the same shape as row `Z`
   (`a_finite_prefix_certificate_cannot_decide_row_Z`).
3. **A total margin procedure is a decision of `B_strict`** (J-FATE, `c1-c4` Theorem 1). And by
   `c1-c4` section 9, none of scaling, semicomputability of the floor or the hit search gives it
   (models A, B, C). So any proof or refutation of class K must use a specific fact of the
   Newtonian flow beyond the soft properties.

*Proof.* 1: the first equivalence is P2; the second is J-DIAM; "bounded diameter" *is* kind B. 2:
the two program models. 3: cited, `c1-c4`. ∎
(Program: `the_margin_row_is_the_bounded_turn_question_not_an_independent_conjunct`.)

This is the obstruction the earlier leaf left as "it is the margin face of bounded diameter". The
addition is that this makes the `K` conjunct **circular** (it is the conclusion) and **non-local**
(it is not a prefix property), which is why the ledger cannot discharge it row by row.

## 6. `M2.FINITE_CHANGES`: the one genuinely separate unit

The row's words are "the pair identity carried across every change of the nearest pair", and the
task's gloss is a computable bound on the changes. Two readings, and they split:

* **(a) carry the margin across each change.** This is **free**: Theorem P3 gives the floor at
  every far turn whatever the pair, so the margin is carried across any number of changes with no
  loss and nothing summed.
* **(b) the change count is finite / computable.** This is **not** implied by a bounded turn
  radius. A model (`bounded_turns_do_not_bound_the_number_of_pair_changes`): all far-turn radii
  `= 1` and the nearest pair cycles `12, 13, 23, 12, ...`, a change at every turn. The true orbit
  of the same shape is the **figure-eight** (K4 section 4: a bounded `NOHIT` orbit that changes
  pair six times a period), so no argument from `E < 0`, `NOHIT` and bounded diameter bounds the
  count. On the 7 fully gated levels the note-107 gate rules changes out (K4 Sharpe A); on the 183
  ungated levels (b) is open — K4.F.

The program records both (`the_two_readings_of_M2_finite_changes_and_which_is_free`). So class K is
the conjunction of exactly two open statements: the fate-B question (the two `M1` rows, item 4 of
section 5) and the change count (b). Reading (a) is not an obligation.

## 7. The summation route is dead (from K1)

**Theorem (`r2-g4-ledger-K1`, section 3; J-CERT).** The available per-trip upper bound on the
energy change is `C S^-3`, **constant in the turn radius**, so `sum_{n=1}^N C S^-3 = N C S^-3`
passes any `u_0`: for `u_0 = 1, S = 30, C = 1` the first `N` with `N C S^-3 > u_0` is `27001`
(`a_constant_per_trip_bound_has_a_divergent_sum`). And K1-zero shows the per-trip loss has no
positive lower bound. So the margin cannot come from carrying and summing per-trip losses: it must
come from the pin (a radius bound, section 3) or an exact invariant (J-CERT). ∎

## 8. The H interface (named, not assumed): I-K-H

Where a class-K orbit enters the **polar band** (the H family: high angular momentum, unequal inner
pair), the radius bound of Theorem P2 is H's all-time bound.

**Interface I-K-H.** Given the H-fleet result that `sup_n R_n < infinity` on the polar-band family
— equivalently a uniform bound `D_max` on every safe prefix, which is H5 ("exclude a crossing and
convert binding to a radius bound", via the H4 invariant circle and the notes 183/184 torque/band
arguments) — Theorem P2 supplies one `u* = (275/686) B_min / D_max > 0` at every far turn of every
trip of that family, so `M1.MARGIN_COMMON` and `M1.TRIP` hold there.

The H derivation of the radius bound is **left to the H fleet**. This leaf does not prove, assume,
edit or rest on any `h-*`, `r3-*`, `h4-*` or `CORE-H-*` file, and does not prove I-K-H. Outside the
polar band — including the equal-inner-mass case (`CONTINUE.md` c2) — the radius bound is open, and
class K is open with it.

## 9. Sorries, checks, and verdict

`--sorries` lists exactly three theorems:

* `a_bounded_far_turn_radius_holds_for_every_stay_start` — the **existence** half, I-K-H: a uniform
  bound `D_max` on the far-turn radius (equivalently the diameter on every safe prefix) for every
  `B`-start with infinitely many far turns. The same input as node `B`, `R.TRIP`,
  `R.SPACE_EQUAL_MASS` and `M0.RADIUS_ALL_TIME`; the H5/H4 route is for the polar band only.
* `the_pair_change_count_is_finite_on_every_ungated_level` — `M2.FINITE_CHANGES` reading (b),
  K4.F, on the 183 ungated levels. The gate closes 7; the figure-eight refutes the universal form.
* `class_K_is_open_and_this_leaf_is_an_equivalence_not_a_closure` — the honest status.

The `10 on assumptions` are the `given` blocks of sections 2, 3 and 4; `chemlean --evidence` names
each. No float run is used.

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean       three_bodies/leaves/b4-t-termination-ledger-k.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-t-termination-ledger-k.chem.py
uv run ruff check     three_bodies/leaves/b4-t-termination-ledger-k.chem.py
uv run ruff format --check three_bodies/leaves/b4-t-termination-ledger-k.chem.py
```

Results:

* `uv run chemlean`: `not finished (20 theorems; resting 3 on sorry, 10 on assumptions)`, exit 0,
  no false theorem, no error.
* `uv run chemlean --sorries`: lists exactly the three sorries of this section.
* `uv run ruff check`: `All checks passed!`; `uv run ruff format --check`: `1 file already
  formatted`.

`--sorries` on `general_theorem.chem.py` was **not** run: no chemlean file and no old leaf was
edited, and the full suite belongs to the final judge. Nothing is committed.

**Verdict: reduced.** Class K is the two-sided equivalence "the two `M1` rows hold iff the far-turn
radius is bounded by one `D_max`" (Theorems P1, P2), which is the fate-B statement (P4) and is not
an independent conjunct of the ledger; a pair change is free for those rows (P3); and
`M2.FINITE_CHANGES` is the change count (section 6), which a bounded radius does not bound. The `K`
conjunct of `S+(V_B) = L_B and K and Rt and Z and C_B` is thereby reduced to I-K-H (the fate-B
question, owned in part by the H fleet) and K4.F (the change count). No node closes, no rational
start is decided, and no claim is weakened: the class-K statement as the ledger words it (one
`u > 0` and one constant set for every turn of every trip, across pair changes) is exactly the
equivalence above. The earlier leaf's one-sided K3 bound and its K4 summable-loss route for the
margin rows are superseded by Theorem P1 and Theorem P3, and the earlier reduction is not repeated.
