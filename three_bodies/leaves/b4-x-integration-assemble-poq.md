# b4-x-integration-assemble-poq: Q = B ⊔ P ⊔ O is imported and proved, and the two class shapes composed

Group **x-integration** (cross-node completeness), the content companion of
[b4-x-integration-spine](b4-x-integration-spine.md). Serves node **Q** of
[LEAF_B.md](../../LEAF_B.md), "Separate the remaining negative-energy motions" (children B, P, O),
and the two assembly implications **P1 & P2 & P3 => P** and **O1 & O2 & O3 => O**. Program:
[b4-x-integration-assemble-poq.totum.py](b4-x-integration-assemble-poq.totum.py) (runs;
`uv run totum` prints `not finished (22 theorems; resting 11 on sorry, 13 on assumptions)`;
`--sorries` lists exactly the 6 named sorries of section 6). `ruff check` and `ruff format --check`
pass.

**Status: proved-conditional.** The partition Q = B ⊔ P ⊔ O is **proved** — and this time also
**imported** (`use("../fact_what_is_left")`, whose theorem has no `sorry`), not quoted. The two
compositions are proved **as content**, uniform in the bound, conditional on the six named
`sorry`s of the open node-P and node-O clauses and the read joins listed below. **No node is
closed**, and no start is decided. `strict_closed = false`.

This file supersedes the earlier version of the same leaf id. What changed against it, and what
is new, is in section 9.

## 0. Joins made by reading, and sources

No program checks these.

| Source | Read status |
| --- | --- |
| `LEAF_B.md` (tree lines 27-57; node rows Q, P, O); `CONTINUE.md`; `leaves/README.md`; `ROUND2.md`; `B-NONH-AUDIT.md` (sections 1, 10, 11, closing) | **read** |
| `three_bodies/fact_what_is_left.totum.py` | **read** (whole); imported by `use`; `--sorries`: 0 sorry |
| `three_bodies/general_theorem.totum.py` lines 318-346 (the sole `sorry` `what_is_left_is_open`) | **read** |
| `r2-g9-t3-chazy-partition.md` and `.totum.py` | **read** (whole); status **proved** |
| `b4-x-integration-spine.md`; `b4-x-integration-fix-poq-assembly.md`; `b4-x-integration-p-node.md`; `b4-x-integration-o-node.md` | **read** (whole) |
| `t1-hypothesis-ledger.md` (sections 1, 2, 5, 6) | **read** |
| `p1-zero-speed-iff-gap-zero.md`, `p3-strict-limit-clearance.md`, `o1-rational-peak-obstruction.md`, `o2-visit-peak-time-lower-bound.md` | **read** (bodies, cited) |
| Chazy 1922, Marchal-Saari 1976, Alekseev, Sitnikov, McGehee, GMPS, Herman | **quoted, not read.** Nothing here rests on them; each is a leaf's own named `sorry` |
| notes 15, 16, 41, 143 | not opened here; used only through the leaves above |

Joins that no program checks:

* **J-A. The classes are the cases of (limsup, liminf) of the size.** The size `S = max(r12, r13,
  r23)` is continuous on a half line, and B, O, P are `limsup S < ∞`, `limsup S = ∞ and liminf S <
  ∞`, `liminf S = ∞`. This is J-A of `r2-g9-t3-chazy-partition`; the program checks only the
  finiteness case split (a model), not that these are the limits of `S`.
* **J-B. `S` is within `a` of the far body's distance `R_k`.** `a = G P0 / |E|` with `P0 = m1m2 +
  m1m3 + m2m3`; `fact_what_is_left.with_a_great_size_the_other_two_are_far` gives `S - a <= R_k <=
  S + a`. The program checks the two scalar transfers `S >= R_k - a` and `S <= R_k + a`, not the
  geometry.
* **J-C. The sub-node conclusions are the substantive ones of their leaves.** P1/P2/P3 and
  O1/O2/O3 are the clauses of the p-node and o-node leaves (`b4-x-integration-p-node`,
  `-o-node`), read; the program does not follow their proofs.
* **J-D. The clearance reading.** In the promise reading `S(V)` of `t1-hypothesis-ledger`, NOHIT
  is in the domain and every floor row is DOM (Lemma U); in the total reading `S+(V)` the
  certificate must *produce* NOHIT. See section 5.
* **J-E. Non-H absorption.** Neither composition uses H. H's only meeting with M/P/O is the
  `HN3 = M1` row of the O node and the M node's diameter bound; the P/O class shapes do not need
  it. The interface is left to the H fleet.

## 1. The partition is imported, and Q's OPEN badge is the decision, not the partition

`fact_what_is_left.what_goes_on_for_ever_is_one_of_three_kinds` proves the three kinds below zero
with **no `sorry`** (that file's `--sorries` is empty). For `E < 0` and no hit and no positive-speed
escape the motion is exactly one of: bounded (B), a leaver with relative speed tending to 0 (the
chazy leaf's kind 2), or oscillatory (O, kind 3). This leaf **imports** it
(`use("../fact_what_is_left")`; the theorem `the_three_kinds_are_proved` calls it), so the
partition is not a fresh quote or a fresh `sorry`.

`r2-g9-t3-chazy-partition` states and proves the same split for the promise set `X = {E < 0,
NOHIT(d), no escape with positive limit speed}` as **B ⊔ P ⊔ O**, by hand, Chazy's list *not
used*. Its status is **proved**; it holds two textbook `sorry`s (a connected half line has one
close pair; the Jacobi split of the energy). Those two are the *cover* mechanism (its Steps 3 and
4), independent of the verdicts, and they are that leaf's, not re-carried here.

**Readings fixed in section 1 of the chazy leaf** (needed for the statement to be well-posed):
"size" is the largest distance; "escape with positive limit speed" is a leaver `k` whose speed
relative to the centre of a bounded pair has a limit `l > 0`; "bound pair" means the pair energy
`E_pair(t)` is below a negative number from some time on. Under these readings exactly one of B,
O, P holds. The program checks the four-case cover-and-disjointness model
(`the_partition_is_the_limsup_liminf_split`).

**The relabel.** `LEAF_B.md` line 33 marks `Q` **OPEN**. The partition is not open; only the
*decision* is. Q is open as the task "a finite method that tells, for every exact rational start
with energy 0 or below, which kind holds" — the promise part of it being `X = B ⊔ P ⊔ O`. So the
badge should read "PARTITION PROVED; DECISION OPEN". A proposed replacement line is in section 8.
With this relabel, and the spine's `B ∪ P ∪ O = Q` (its r9) and `F ∪ Q ∪ T = D` (r2), the only open
leaf of `what_is_left_is_open` is the decision itself.

## 2. P1 & P2 & P3 => P, with the shape fixed

The class **P** is `liminf S = ∞`, i.e. `S(t) -> ∞`. The chazy leaf's (b),(c) proves that, on `X`,
this is the same as: **one fixed body leaves a fixed bound pair, with relative speed tending to
0**. That equivalence is a *characterization* (cited, J-A/J-C), not needed to place the
certificate in the class: the class is `liminf S = ∞`.

**The three clauses, in the reading the shape needs:**

* **P1** (`p1-zero-speed-iff-gap-zero`): the orbit has an admissible outward crossing of `R_k = S
  >= S0` with inner gap `r <= a`, for the pair `{i,j}` that is bound at late times (hypothesis A).
  Open.
* **P2** (`p2-equality-is-stable-manifold`, H16): at that crossing `Delta = R_k' - v* = 0`. By H16
  this makes the shot the **critical shot**: `R_k -> ∞`, `R_k' -> 0`, and the pair stays in the
  note-16 compact family with `r <= a`. Open (a hand proof under review).
* **P3** (`p3-strict-limit-clearance`): the tail past the crossing clears the floor `d` (every gap
  `> d` for all `t`). This is the **hidden clearance obligation C** — `t1-hypothesis-ledger` row
  `P3.FLOOR_TAIL`, class C, OPEN.

**The composition (machine-checked arithmetic, uniform in the bound).** With `R_k -> ∞` (P2) and
the pair within `a`, the size `S >= R_k - a` goes to infinity
(`the_size_is_within_a_of_the_far_body_distance`,
`a_far_body_leaving_a_bound_pair_takes_the_size_past_every_bound`; uniform in the bound `B`), so
`liminf S = ∞`: class P. The pair is bound: `E_pair = E - h + c <= E/2 < 0` once the far body
recedes (`the_bound_pair_has_a_negative_pair_energy`). The relative speed goes to 0:
`|v_rel|^2 = R_k'^2 + j^2/R_k^2`, with `R_k' -> 0` and the bounded spin over `R_k -> ∞`
(`a_bounded_spin_and_a_vanishing_radial_speed_vanish_the_relative_speed`), and `E_pair -> E`
(`with_zero_limit_speed_the_pair_energy_tends_to_E`). By the chazy (b),(c) that is the shape of
kind P.

**The shape being fixed, and which clause is load-bearing.**

1. **P2 is what upgrades the crossing to a leaver.** P1 alone says only that there is an
   admissible outward crossing; it does not say `R_k -> ∞`. `Delta = 0` is "the radial speed at the
   crossing equals the critical value `v*`", and H16 converts it to the critical shot with `R_k ->
   ∞` and `R_k' -> 0`. Without it a certificate that stopped at "a last outward leg" would not know
   the far body recedes, hence not the class. This is the P2 core of `b4-x-integration-p-node`
   Theorem A.
2. **P1's hypothesis A locates the pair (the completeness clause).** For *soundness* the crossing
   and its inner pair are exhibited, and the certificate needs no A (`b4-x-integration-p-node`
   Theorem A: "no hypothesis A is used in this direction"). For *completeness* — finding that
   crossing for a given start — the certificate must know that the crossing's inner pair is the
   pair bound at late times; that is hypothesis A (P1(b')), which is *not* a consequence of `R_k ->
   ∞` and must be supplied.
3. **P3 is the clearance C, and it is needed only for the total reading.** Inside `Q` the promise
   NOHIT holds for all `t`, so P1 & P2 already give `liminf S = ∞` (the pair never hits by the
   promise). P3 is what makes the certificate **finite and self-contained**: NOHIT is a `Pi^0_1`
   fact about the whole orbit and no finite verifier can test it, so the total reading carries the
   floor explicitly. Both readings are stated in the program: `p1_and_p2_imply_p_in_the_promise_reading`
   (inside `Q`) and `p1_p2_p3_imply_p` (the total reading).

So the exact P obligation, in the total reading, is `adm_k & eq_k & tail_k` for the far body `k`,
whose clause `tail_k` *is* NOHIT on the tail.

## 3. O1 & O2 & O3 => O, with the shape fixed

The class **O** is `limsup S = ∞` **and** `liminf S < ∞`. The node certificate must produce both
halves.

**The three clauses:**

* **O1** (`o1`, `r2-g8-o-finite-cycle-rule`): the orbit returns to the section `R_k = S1` at times
  tending to infinity, with all gaps `>= d`. Open.
* **O2** (`o2`, `o6`): a subsequence of the visit peaks diverges — for every bound `B` some visit
  at a time tending to infinity has peak `M >= B`. Open.
* **O3** (`r2-g8-o-close-encounter-transitions`, `o8`): every compact transition is valid — the
  visits lie on one orbit with all gaps `>= d`, and the return times tend to infinity. Open.

**The composition (machine-checked arithmetic, uniform in the bound).**

* O1: at a return `R_k = S1` the size is `S <= R_k + a = S1 + a`, so `S <= S1 + a` at infinitely
  many times: `liminf S <= S1 + a < ∞` (`a_return_to_the_section_bounds_the_size`).
* O2: a peak `M >= B + a` with `S >= M - a` gives `S >= B`, for every bound `B`: `limsup S = ∞`
  (`a_peak_past_every_bound_takes_the_size_past_every_bound`; uniform in `B`). **The shift `a` is
  load-bearing**: the geometry gives `S >= R_k - a`, not `S >= R_k`, so the peak must clear `B + a`.
* O3 supplies that the returns are genuine and the floor holds.

Hence `limsup S = ∞` and `liminf S < ∞`: class O.

**The shape being fixed, and which clause is load-bearing.** `LEAF_B.md`'s O row says only
"Recognize arbitrarily large returns" — that is `limsup S = ∞`, which **O2 alone** gives. But the
class O also needs `liminf S < ∞`, i.e. the orbit must *come back* to a bounded size, not merely
go out. That is O1's infinite returns (to the fixed section `S1`), and O3 makes them transitions
of the same non-hitting orbit. Two sharpenings:

1. **The two clauses are separately necessary.** Over the three feasible `(limsup, liminf)`
   patterns, `limsup S = ∞` also holds for P, and `liminf S < ∞` also holds for B; so neither
   clause alone pins O (`neither_o1_nor_o2_alone_pins_the_class_o`). A certifier with only
   "arbitrarily large returns" is not a class-O certifier.
2. **O2 must carry the divergence of the times.** `limsup S = ∞` requires, for every bound `B` and
   every time `T`, a time `t > T` with `S(t) >= B`. "A subsequence of the peaks is unbounded" is
   enough only because the peak times go to infinity — that is `o2-visit-peak-time-lower-bound`'s
   content (visit times diverge when peaks do), and it is part of O2's exact statement here.
3. **O3 is needed only for soundness.** Read as exact statements about the orbit, O1 & O2 alone
   give class O (the program's `o1_and_o2_imply_o_in_the_exact_reading`); O3 is what makes the
   certified forms of O1 and O2 finite and sound.

## 4. The B side, and the third shape

The class **B** is `limsup S < ∞`, i.e. bounded diameter. Its certificate is A & S & R & M => B
(the spine's r3), and the middle equivalence is **R & M ⟺ bounded diameter** (the spine's section
3, on `r2-g4-ledger-K3`: direction A `u >= 104 B_k/(441 R)`, direction B `R <= P/e + B_max/u_*`).
This leaf does **not** redo the B composition; it records the shape `B = {limsup S < ∞}` so the
three classes are stated uniformly, and cites the spine and
[b4-x-integration-assemble-m](b4-x-integration-assemble-m.md) for the B and M compositions. The
partition's own B verdict is `fact_what_is_left`'s kind 1 ("all three distances at most `S` for
ever"), no `sorry`.

## 5. The two readings: DOM versus the hidden clearance C

`t1-hypothesis-ledger` reconciles the promise reading with what D needs:

* **The promise reading `S(V)`** hands the verifier an `x` it may assume is in the domain `D0 =
  {E < 0, NOHIT(d), no positive-speed escape}`. There NOHIT is in the domain, so the infimum of the
  gaps is at least `d > 0` (Lemma U) and every floor row is DOM: nothing is left to prove for a
  floor.
* **The total reading `S+(V) = S(V) and C(V)`** additionally requires the verifier to *produce*
  NOHIT (`C`, clearance), because the repo's verdicts are not promise verdicts and a dovetailing
  method that only proves `S` can answer wrongly (Lemma 4, the `V_BAD` counterexample).

The program checks the shape: `S+` is `S and C`, with exactly one accepting truth row and the pair
`(S true, C false)` consistent (`the_total_reading_is_the_promise_reading_plus_clearance`). In the
compositions above, the clearance `C` **is** the P certificate's P3 clause and the O certificate's
floor row (O1, O3). So the P composition holds in the promise reading with P1 & P2, and in the
total reading with P1 & P2 & P3; the O composition holds in the exact reading with O1 & O2, and in
the total reading with O1 & O2 & O3. This is exactly the task's "reconcile the NOHIT/S(V) DOM
conflict and the hidden clearance obligation C".

## 6. What the program checks, and every sorry

`uv run totum three_bodies/leaves/b4-x-integration-assemble-poq.totum.py`:

```
three_bodies/leaves/b4-x-integration-assemble-poq.totum.py: not finished
  (22 theorems; resting 11 on sorry, 13 on assumptions)
```

The 13 "on assumptions" are the `given(...)` hypotheses of the seven scalar lemmas (J-B and the
P/O arithmetic), the five theorems that call them, and the imported `the_three_kinds_are_proved`
(whose source rests on the repo's own givens); that is the intended reading — the hypotheses *are*
the premises P1/P2/P3 and O1/O2/O3 supply.

**Checked without `sorry`** (exact rational algebra, no float):

* `the_partition_is_the_limsup_liminf_split` — the four finiteness pairs of `(limsup, liminf)`;
  B, O, P cover and are disjoint (a model over the case split, as in the chazy leaf).
* `the_size_is_within_a_of_the_far_body_distance` — `S >= R_k - a`.
* `a_far_body_leaving_a_bound_pair_takes_the_size_past_every_bound` — `S >= B`, uniform in `B`.
* `the_bound_pair_has_a_negative_pair_energy` — `E_pair <= E/2 < 0`.
* `with_zero_limit_speed_the_pair_energy_tends_to_E` — `E - delta <= E_pair <= E + delta`.
* `a_bounded_spin_and_a_vanishing_radial_speed_vanish_the_relative_speed` — `R_k'^2 + j^2/R_k^2 <=
  eps1 + eps2`.
* `a_return_to_the_section_bounds_the_size` — `S <= S1 + a`.
* `a_peak_past_every_bound_takes_the_size_past_every_bound` — `S >= B`, uniform in `B`.
* `neither_o1_nor_o2_alone_pins_the_class_o` — the two-clause necessity model.
* `the_total_reading_is_the_promise_reading_plus_clearance` — the `S+ = S and C` model.
* `the_three_kinds_are_proved` — the imported partition (no `sorry` in its source).

`--sorries` lists exactly six, each a clause of the p-node or o-node leaves:

1. `p1_admissible_crossing_and_hypothesis_a` — P1 and hypothesis A;
2. `p2_delta_zero_is_the_critical_shot` — P2 = H16 (notes 15/16);
3. `p3_tail_clearance_is_the_hidden_clearance_c` — P3 = the hidden clearance C;
4. `o1_infinite_returns` — O1;
5. `o2_divergent_peaks` — O2;
6. `o3_valid_transitions` — O3.

**Open joins (no program checks them).** J-A (limsup/liminf are the limits of the size); J-B (the
geometry `S - a <= R_k <= S + a`); J-C (the sub-node conclusions are the leaves' substantive ones);
J-D (the clearance reading); J-E (non-H absorption). Each leans on the leaves named above; the flow
is not followed.

## 7. What is shown, and what is not

**Shown.** The partition Q = B ⊔ P ⊔ O is proved and imported (0 `sorry` in its source). The two
compositions are proved as content: the sub-node certificates P1 & P2 & P3 produce exactly the
class P (`liminf S = ∞`), and O1 & O2 & O3 produce exactly the class O (`limsup S = ∞` and `liminf
S < ∞`). The shapes are pinned with the load-bearing clauses named, in both readings. The
structure is uniform in the bound `B`, with no sum.

**Not shown, and not claimed.** That any rational start is in P or in O; that the certificates are
*complete* (that every kind-P / kind-O start carries one). Completeness is the open core of the
p-node and o-node leaves (P2 existence/separation is the hard core c3; O2's rule form is the
geometric-growth strengthening of `CORE-c4`). The six clauses are open; the P2 equality, the P3
`rho_inf` clearance, the O2 peak growth and the O3 passage are all open. No node is closed and the
parent `what_is_left_is_open` is the sole direct `sorry`.

## 8. Replacement rows for LEAF_B.md (for the parent to apply)

Replace the Q line (line 33) so the partition's proof and the decision's openness are separated:

```text
Q   Separate the remaining negative-energy motions          PARTITION PROVED; DECISION OPEN
```

and add to the P, O rows the shapes this leaf fixes:

| Node | Assume | Required conclusion and use |
| --- | --- | --- |
| Q | `E < 0`, NOHIT, no positive-speed escape | **Q = B ⊔ P ⊔ O is proved** (`fact_what_is_left`, imported, 0 sorry; `r2-g9-t3-chazy-partition`, proved). The OPEN part is the **decision**: a finite method for a given rational start. |
| P | P1 (admissible crossing + hypothesis A), P2 (`Delta = 0` = critical shot), P3 (tail clearance C) | Kind P = `liminf S = ∞` = **one bound pair + a leaver with relative speed -> 0** (this leaf). P2 fixes `R_k' -> 0`; P1's A fixes the pair; P3 is the clearance C. In the promise reading P1 & P2 suffice. |
| O | O1 (infinite returns), O2 (divergent peaks, times -> infinity), O3 (valid transitions) | Kind O = `limsup S = ∞` **and** `liminf S < ∞` (this leaf). O2 gives `limsup S = ∞`; O1 gives `liminf S < ∞`; O3 the floor. Neither O1 nor O2 alone pins O. |

## 9. What changed against the earlier version of this leaf

1. **The partition is imported, not quoted.** The earlier version wrote `fact_what_is_left` and
   the chazy leaf as prose quotes and carried the chazy shape equivalence as a `sorry`. This
   version calls `use("../fact_what_is_left")` (its theorem has no `sorry`), so the partition is a
   checked import plus the case-split model. One `sorry` (the chazy shape equivalence) is dropped:
   the composition into class P needs only `liminf S = ∞`, and the "bound pair + speed -> 0" form is
   the chazy leaf's characterization, cited, not a step of this file.
2. **The O peak transfer is corrected.** The earlier version's scalar lemma took `S >= peak`
   directly; the geometry gives `S >= peak - a`, so a peak must clear `B + a`. The corrected
   transfer (`a_peak_past_every_bound_takes_the_size_past_every_bound`) uses the shift.
3. **The times-divergence clause of O2 is stated.** `limsup S = ∞` needs peaks at times going to
   infinity; the earlier O2 statement omitted this, taking it from the leaves implicitly. It is now
   part of O2.
4. **The clause necessity is machine-checked.** `neither_o1_nor_o2_alone_pins_the_class_o` shows,
   over the three feasible patterns, that neither O clause alone selects O; and both readings
   (promise and total) are stated as separate theorems for P and for O.
5. **The DOM/C reconciliation is a theorem.** `the_total_reading_is_the_promise_reading_plus_clearance`
   records `S+ = S and C` and the `(S true, C false)` gap, tying P3 and the O floor row to the
   clearance C.

Nothing is weakened: P1, P2, P3, O1, O2, O3 remain the obligations of units that own them, and
none is claimed closed.

## 10. Check

```sh
uv run totum three_bodies/leaves/b4-x-integration-assemble-poq.totum.py
uv run totum --sorries three_bodies/leaves/b4-x-integration-assemble-poq.totum.py
uv run ruff check three_bodies/leaves/b4-x-integration-assemble-poq.totum.py
uv run ruff format --check three_bodies/leaves/b4-x-integration-assemble-poq.totum.py
```

Result: `not finished (22 theorems; resting 11 on sorry, 13 on assumptions)`; `--sorries` lists the
six named in section 6; `ruff check` — All checks passed; `ruff format --check` — already
formatted. No float run is used. Every number in the program is an exact fraction or a symbolic
unit; the bounds `a`, `S1`, `B`, `delta`, `eps` are kept symbolically and the results are uniform
in them.

`general_theorem.totum.py` was not touched; its sole `sorry` `what_is_left_is_open` is unchanged.
The imported `fact_what_is_left.totum.py` and the chazy leaf are read, not edited. Full checks
(ruff, pytest, that file's `--sorries`) belong to the final judge. No sibling leaf and no index
file is edited.
