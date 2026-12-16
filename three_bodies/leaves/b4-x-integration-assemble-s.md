# b4-x-integration-assemble-s (second pass): node S assembled — the composition is a phase cover
# (definitional) plus an admission cover (base case, handover, terminal), and the reading reconciled

Group **x-integration** (cross-node completeness). Inventory residual **x-integration-r3**, the
third of the nine assembly implications of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 11:
**S1 & S2 => S**. Program: [b4-x-integration-assemble-s.totum.py](b4-x-integration-assemble-s.totum.py)
(`uv run totum`: prints "Node S assembly: phase cover is definitional, admission cover needs a
base (A), a handover and a terminal piece", then "not finished (20 theorems; resting 9 on sorry, 2
on assumptions)", exit 0, no error; `--sorries` lists the seven named steps of section 5).
`ruff check` and `ruff format --check` pass.

**Status: proved-conditional (assembly). `strict_closed = false`.** This pass does **not** repeat
the first pass's reduction (which rested the implication on three bare sorries — S1, S2, the
cover — and omitted the base case). It splits the implication into two covers and shows that only
one of them is trivial; it identifies a **base case the first pass omitted** (node A); it folds in
the **terminal piece** the first pass ran in finite rounds only; and it **corrects the S1 status**
(the first pass called S1 conditional on H1/H2 and the true clock, but
[b4-x-integration-s1-drift](b4-x-integration-s1-drift.md) now proves the S1 floor in-file). The
residual is one named `sorry` each for the two node outputs, the base case, and the handover, plus
the reading and the H interface. Nothing weakens a theorem, widens a bound, drops a case, or treats
a refutation as closure. No node of the tree is closed; `D` remains open.

## Joins made by reading, and sources

Joins no program checks (each argued here; where load-bearing it is a named `sorry`):

* **J1. `NOHIT`.** `NOHIT(x, d)` means `r12, r13, r23 >= d` for all `t >= 0`: the text of
  [the_end_state](../the_end_state.totum.py) line 11 and
  [negative_energy_tree](../negative_energy_tree.totum.py) line 9, read. So `NOHIT(x, d)` and the
  node-S predicate `S(x, d)` are **one predicate**, with the same `d`. This is the fact behind
  [t1-hypothesis-ledger](t1-hypothesis-ledger.md) Lemma U.
* **J2. The official reading.** That D's parent quantifies over *every* exact start of energy 0 or
  below, so the floor is a conclusion, is a reading of
  [general_theorem.totum.py](../general_theorem.totum.py) line 328 and of the repo's verdicts
  (`any_start`'s STAY verdict "no two are ever within `size`"; the `negative_energy_tree` decision
  table listing "hit"). The named `sorry` `the_parent_is_over_every_exact_start`.
* **J3. The rows, and the base case.** The S / S1 / S2 rows of [LEAF_B.md](../../LEAF_B.md) (lines
  36-38 and the table at 104-112), read; and the ledger row `S1.LAUNCH = IMP:A.FAM` ("First launch
  from A") of [t1-hypothesis-ledger](t1-hypothesis-ledger.md) section 5, read. This last is why the
  **first** excursion's admission is node A.
* **J4. The infimum step of Lemma U.** Pointwise every gap `>= d` gives, by the definition of an
  infimum, `inf >= d`. Hand.
* **J5. The sibling outputs.** That [b4-x-integration-s1-drift](b4-x-integration-s1-drift.md)
  supplies the S1 output and [b4-x-integration-s2-tail](b4-x-integration-s2-tail.md) the S2 output
  are readings of those leaves; the program names them as two `sorry`s.
* **J6. No Zeno.** That the alternation of phase pieces has a least time per piece (no accumulation
  of boundaries at a finite time), so every boundary after the first has a predecessor to inherit
  admission from. Hand join; folded into `the_admission_is_handed_over_at_every_later_boundary`.

Sources, and whether read by this agent:

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `B-NONH-AUDIT.md` §1, §3, §11 | **read** (whole) |
| `general_theorem.totum.py` (line 328 and its docstring, lines 300-346) | **read** |
| `the_end_state.totum.py` lines 1-60 (`STAY`, `NOHIT`, the turn/margin reduction) | **read** |
| `negative_energy_tree.totum.py` lines 1-30 (the same `NOHIT`; the final-motion table) | **read** |
| `t1-hypothesis-ledger.md` (whole: Lemma U, the two readings, the S1.LAUNCH row) | **read** |
| `s1-far-gaps-and-pair-identity.md`, `b4-x-integration-s1-drift.md`, `b4-x-integration-s2-tail.md` | **read** (whole) |
| `b4-x-integration-compact-tail.md`, `b4-x-integration-clearance.md`, `b4-x-integration-spine.md`, `b4-x-integration-fix-s-m-assembly.md` | **read** (whole) |
| `any_start.totum.py` (the verdict line, quoted in t1) | read through t1; **not re-read** |
| `notes/87`, `notes/89`, `notes/108`, `notes/16` | **not read**; used only through the sibling leaves. Nothing here rests on them. |
| Chazy 1922, McGehee, Herman, GMPS, Zhao, Fejoz | **not read**, only quoted by the repo. Nothing here rests on them. |

No float run is used in any claim; every number in the program is an exact integer or fraction.

## 1. S IS NOHIT, and the two covers the composition needs

`NOHIT(x, d)` is *defined* as the floor at every time (J1), so node S and `NOHIT` are **one
predicate, with one `d`** (`nohit_is_the_all_time_floor`, a model over every gap triple and every
`d`). Lemma U is then immediate: a gap `>= d` with `d > 0` is positive
(`lemma_u_a_floored_gap_is_positive`); the infimum step is J4.

At every time `t` the floor needs a node that **applies** at `t`: either `t` is in an excursion
whose launch was admitted, or `t` is in a compact piece whose crossing was admitted. This splits
into two statements, and the first pass ran them together:

* **the phase cover** — every time carries a phase label `S1` (excursion) or `S2` (compact). This
  is **automatic**: the phase *is* the state, so the two labels are exhaustive by construction.
  The first pass checked exactly this half (`the_itinerary_covers_the_line`,
  `contiguous_segments_cover_their_span`).
* **the admission cover** — every phase piece is admitted. This is **not** automatic and is the
  real content. The program shows the split is exact
  (`the_phase_cover_is_automatic_but_the_admission_cover_is_not`) and quantifies the gap: among all
  (phase word, admission word) pairs of length `n`, the phase cover holds for every pair, but the
  floor is supplied only on the `2^n` all-admitted words, so `2^n (2^n - 1)` phase-covering pairs
  supply **no** floor (`the_phase_cover_alone_supplies_no_floor`). So the first pass's "cover" was
  the tautological half; the substantive half is the admission cover of section 2.

The pointwise step is the same as before (`the_pointwise_floor_composition`): if `t` is in `S1`
(resp. `S2`) then the gap `>= d` at `t`, and `t` is in one of the two, so the gap `>= d` at `t`.

## 2. The admission cover: a base case, a handover, and a terminal piece

The admission cover has three parts, and the first pass omitted the first.

1. **The base case (new).** An admission cannot be handed over by a *previous* piece at the first
   piece. The program shows base and step are both necessary
   (`the_admission_cover_needs_a_base_and_a_step`: an admission word built from a base value and a
   handover is all-admitted iff base `= 1` and the handover keeps `1`; base `= 0` never admits). The
   base case's source (`the_base_case_is_node_a_for_a_far_start_and_automatic_for_a_compact_start`):

   * a **far** start begins an excursion, and its admission is **node A** — the ledger row
     `S1.LAUNCH = IMP:A.FAM`, "First launch from A" (J3). Node A is the a-admission core and is
     **open**;
   * a **compact** start is "the initial compact state" of the S2 row, admitted by definition.

   The first pass never mentioned node A. In [LEAF_B.md](../../LEAF_B.md) the strip for node **B**
   is `A & S & R & M => B`, so A is a sibling of S, not a child: within B the base case is present,
   but node S **standalone** needs it. This is the precise sense in which `S1 & S2 => S` is not
   quite the right statement: the honest strip is **`A & S1 & S2 => S`**, with A needed only on the
   far-start branch.
2. **The handover (step).** Every later boundary carries admission: S1 hands over, at re-entry, a
   fresh admitted **inward crossing** (S2's hypothesis), and S2 hands over, at the next launch, a
   valid launch certificate (S1's hypothesis). This is the forward-invariance join of
   [t1-invariant-set-induction](t1-invariant-set-induction.md), read at the node level. It needs
   **no Zeno** — a least time per piece (J6) — or a limit boundary has no predecessor to inherit
   from; compact pieces can be short, so this is a genuine dynamical fact, not bookkeeping. Named
   `sorry` `the_admission_is_handed_over_at_every_later_boundary`.
3. **The terminal piece.** The last phase piece is infinite: an excursion to infinity (the S1
   row's "or for the entire final leg") or a compact piece to infinity (the S2 row's "including an
   infinite compact tail if there is none"). The first pass ran excursions and compact pieces in
   finite rounds `[t, t+x] ∪ [t+x, t+x+y]` with `x, y > 0`
   ([b4-x-integration-fix-s-m-assembly](b4-x-integration-fix-s-m-assembly.md) §4.1) and so did not
   fold the infinite end into the cover; the program checks both rows' last clauses cover the two
   terminal kinds and neither is dropped
   (`the_terminal_piece_is_the_s1_final_leg_or_the_s2_infinite_tail`).

**Why the phase cover is the only trivial part.** The S1 output hands over, at re-entry, an
admitted crossing, and the S2 output hands over, at the next launch, a valid certificate, so the
*handover* is propagated by the two nodes themselves (given no Zeno). What is left to the base
case is the *first* piece (node A, or automatic), and to the terminal case the *infinite* last
piece. So the assembly is

    (S1 output) and (S2 output) and (base case = A or automatic) and (handover, no Zeno)
        => S,

with the phase cover free (section 1).

## 3. Which reading is D's official one: the total reading

Because S **is** `NOHIT` (section 1), the only question is whether `NOHIT` is a hypothesis or a
conclusion. Write `D0 = {E < 0, NOHIT(x, d), no positive-speed escape}` and, for a verifier `V`,
the two soundness notions of [t1-hypothesis-ledger](t1-hypothesis-ledger.md) section 1:

* `S(V)` — the **promise** reading: for every `x` in `D0` and every `w`, `V(x, w) = accept(k)`
  implies kind `k`;
* `C(V)` — **clearance**: for every exact `x` with `E < 0`, `V(x, w) = accept(k)` implies `x` in
  `D0`;
* `S+(V) = S(V) and C(V)` — the **total** reading, what D needs.

The program proves the boolean content: the promise reading is `(NOHIT in domain, floor a
conclusion) = (yes, no)`, the total reading is `(no, yes)`, D's parent is the total one, and
`S(V)` true with `C(V)` false is consistent (`d_official_reading_is_the_total_one`); the two
readings differ only in the domain row and the floor rows
(`the_two_readings_differ_only_in_the_domain_and_the_floor_rows`, matching t1 section 5). The
argument, with proof:

1. D's parent `what_is_left_is_open` asks, in its docstring
   ([general_theorem.totum.py](../general_theorem.totum.py) line 328), about "every exact start with
   energy of 0 or below". So the method's domain is `{E <= 0}`, **not** `{E <= 0, NOHIT}`.
2. The repo treats `NOHIT` as a **conclusion**: the STAY verdict of `any_start` reads "No two are
   ever within `size`" (that is `NOHIT`); the decision table of `negative_energy_tree` lists "hit"
   as a final motion beside B, PE, OS; the target of `the_end_state` is the conjunction "STAY and
   NOHIT". A method answering STAY must have *decided* the floor.
3. Hence the floor is a conclusion: the method needs `C(V)`, i.e. the total reading `S+(V)` (the
   hidden clearance obligation C of t1 section 6, unfolded into its five floor rows by
   [b4-x-integration-clearance](b4-x-integration-clearance.md)).
4. The promise reading is insufficient: by t1 Lemma 4 the exact Euler start (masses `1,1,1` at
   `-1,0,1`, at rest, `G = 1`, `d = 1/1000`, `E = -5/2`) is accepted by the sound-in-the-promise
   verifier `V_BAD` yet hits, so `S(V)` alone answers STAY wrongly.

Steps 1-3 are the reading J2 (the named `sorry` `the_parent_is_over_every_exact_start`); step 4 is
t1 Lemma 4, imported. So, to the lemma's question: under the repo's `NOHIT(x, d)` convention the
floor node is `DOM` in the promise reading (the implication is then **vacuous** —
`the_promise_reading_makes_the_implication_vacuous`), and D's official reading is the **total**
one, where the floor is a conclusion and `S1 & S2 => S` is the genuine composition of sections 1-2.

## 4. The assembly if S is taken as real

If S is taken as real (the official reading), the assembly from the leaves is:

* **S1 up to re-entry.** [b4-x-integration-s1-drift](b4-x-integration-s1-drift.md) proves the S1
  output **in-file** (`s1_gap_floor_theorem`, resting on **no** `sorry`): from an admitted exterior
  launch (`R = S`, `R' >= 0`, the inner pair nearest, a launch margin `J(t0) >= j_l`, `a` in
  `[a_lo, a_hi]`, `e <= 1 - eta`), every gap stays `> d` up to re-entry, with `J >= 3 j_l / 4` at
  re-entry, on the true flow (exponent `3/2` uniform in the turn radius); the final leg is the same
  with the fixed loss replaced by the vanishing tail. Named `sorry`
  `s1_supplies_the_floor_on_every_excursion`.
* **S2 until the next launch / the infinite compact tail.**
  [b4-x-integration-s2-tail](b4-x-integration-s2-tail.md) proves the S2 output on the compact tail
  (the section taken on the continuous largest-gap function; switch times isolated) and reduces its
  single open core to the all-time spin floor / `NB(d, S1)`, equivalently `Q_II`, equivalently
  Statement P for rational starts. Named `sorry` `s2_supplies_the_floor_on_every_compact_piece`.
* **The base case, the handover, the terminal piece** — section 2.

**The exact outside-H M1 interface** (`the_outside_h_m1_interface`). Node S supplies the *per-trip*
distance floor; node M1 must turn it into **one common positive margin over all trips** (`u* > 0`
at every turn, [the_end_state](../the_end_state.totum.py)
`staying_is_the_margin_at_every_turn`). Where the floor on the surviving bounded set is supplied by
the polar-band subtree H, the dependency is **left open** and is owned by the separate H fleet;
this leaf neither assumes nor supplies H. This interface is stated only, not discharged.

## 5. Corrections carried in, residuals covered, and omissions detected

**Corrections carried in.**

* **S1's status was stale in the first pass.** The first pass wrote the S1 output as conditional on
  the tidal bounds H1/H2 and the true outer clock. [b4-x-integration-s1-drift](b4-x-integration-s1-drift.md)
  now **re-derives those in-file** (§3 the tidal bounds for all masses, §4 the outer clock) and
  proves the floor with no `sorry`; only its textbook joins `J-vec, J-taylor, J-ode, J-kepler`
  remain. The program records the corrected status in `s1_supplies_the_floor_on_every_excursion`.
* The far-gap test holds for `d <= a`, not `d <= 2a`
  ([s1-far-gaps-and-pair-identity](s1-far-gaps-and-pair-identity.md); `CONTINUE.md`); this leaf
  uses only the true direction. The re-entry loss is `S^(-3/2)`, not `S^(-2)`; the `5/2` net-spin
  exponent is false. None of these affects the composition.

**Residual covered.** `x-integration-r3` (S1 & S2 => S): the phase/admission split (section 1), the
base case + handover + terminal (section 2), and the reading (section 3). The two node outputs, the
base case (node A) and the handover are named and open.

**Omissions detected from the indexes (checked against leaf bodies).**

1. **The base case is unowned.** No leaf in the fleet states that the first excursion's admission
   is node A (or that a compact start is automatic). The first pass, the spine
   ([b4-x-integration-spine](b4-x-integration-spine.md), J3 "S1 and S2 cover the line") and
   [b4-x-integration-fix-s-m-assembly](b4-x-integration-fix-s-m-assembly.md) (§4.1) all start the
   alternation without saying where its first admission comes from. This leaf supplies the missing
   case and names it.
2. **The phase cover is conflated with the admission cover.** The spine's `s1_s2_cover_the_line`
   and the first pass's `the_itinerary_is_an_alternating_sequence` both present the cover as one
   hand join; the program shows it is two statements, one of which (the phase cover) is
   definitional and supplies nothing (`the_phase_cover_alone_supplies_no_floor`).
3. **The terminal piece is not folded into the round argument.** `fix-s-m-assembly` §4.1's rounds
   require `x, y > 0`; the infinite final leg / compact tail is not a finite round. This leaf
   states the two terminal clauses explicitly.
4. **`S1.TRUE_ORBIT` is `DROP` under the promise and `OPEN` in the total reading** (t1 section 2).
   The S1 output must be on the *true* flow, not the osculating ellipse, in the official reading.

## 6. Checks run

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run totum three_bodies/leaves/b4-x-integration-assemble-s.totum.py
uv run totum --sorries three_bodies/leaves/b4-x-integration-assemble-s.totum.py
uv run ruff check three_bodies/leaves/b4-x-integration-assemble-s.totum.py
uv run ruff format --check three_bodies/leaves/b4-x-integration-assemble-s.totum.py
```

Exact results:

* `uv run totum`: prints "Node S assembly: phase cover is definitional, admission cover needs a
  base (A), a handover and a terminal piece", then
  `not finished (20 theorems; resting 9 on sorry, 2 on assumptions)`, exit 0, no error. Every
  theorem is `True`; `not finished` is the expected report while `sorry` steps remain. (9 = the 7
  named `sorry` steps plus the two theorems that call them.)
* `--sorries`: lists exactly the seven named steps — `s1_supplies_the_floor_on_every_excursion`,
  `s2_supplies_the_floor_on_every_compact_piece`, `the_base_case_is_node_a`,
  `the_admission_is_handed_over_at_every_later_boundary` (each "waiting for it: theorem
  's1_and_s2_imply_s', theorem 'the_reconciliation_and_the_node_s_assembly'"), and
  `the_outside_h_m1_interface`, `the_parent_is_over_every_exact_start`, `what_is_left_for_node_s`
  (waiting on nothing).
* `ruff check`: `All checks passed!`; `ruff format --check`: `1 file already formatted`.
* `--sorries` on `general_theorem.totum.py` was **not** run: no file there was changed, and the full
  suite belongs to the final judge. No commit was made.

## 7. What is shown, and what is not

| Piece | Status |
| --- | --- |
| `NOHIT` = floor at every time (one predicate, one `d`) | **proved** (model) |
| Lemma U, pointwise (`gap >= d > 0` gives `gap > 0`) | **proved** (scalar); infimum step by hand (J4) |
| The composition splits into a phase cover and an admission cover | **proved** (model) |
| The phase cover is automatic and supplies no floor (`2^n (2^n - 1)` pairs) | **proved** (model) |
| The admission cover needs a base and a step | **proved** (model) |
| The base case is node A (far) or automatic (compact) | **proved** (model) |
| The terminal piece is the S1 final leg or the S2 infinite tail | **proved** (model) |
| The pointwise floor composition | **proved** (model) |
| D's official reading is the total reading | **proved** on J2 (read) + t1 Lemma 4 (imported) |
| Promise reading makes the implication vacuous | **proved** (model) |
| The two readings differ only in the domain and floor rows | **proved** (model) |
| S1 output (floor to re-entry; proved in-file in the sibling) | **conditional** (named `sorry`) |
| S2 output (floor to next launch / infinite tail) | **open** (named `sorry`; the spin floor `NB`) |
| The base case (node A) | **open** (named `sorry`) |
| The handover / no-Zeno forward invariance | **hand join** (named `sorry`) |
| The outside-H M1 interface | **stated, not discharged** (named `sorry`) |

`status = proved-conditional`, `strict_closed = false`. The composition is proved and its
premises are named; none of the two node outputs, node A, or the handover is shown here. Nothing
weakens a theorem, widens a bound, drops a case, or treats a refutation as closure. No node of the
tree is closed, and `D` remains open.
