# b4-m2-transfers-b10-parent-assembly: the parent assembly for M2

Group **m2-transfers**, residual ids **m2-transfers-r40** (the parent `the_end_state` turn step)
and **m2-transfers-r41** (the general theorem). Kind: integration (a routing theorem, up to named
hand joins). Files: this note and
[`b4-m2-transfers-b10-parent-assembly.totum.py`](b4-m2-transfers-b10-parent-assembly.totum.py)
(10 theorems, **no `sorry`**; `--sorries` lists nothing).

**Status: proved-conditional.** The first pass stated the parent as a seven-fold conjunction
`A ∧ S1 ∧ S2 ∧ R ∧ M0 ∧ (same⇒M1) ∧ (change⇒M2)` and called **each** conjunct necessary. This
leaf sharpens it, but **not** to an exact equivalence. What is exact is one direction:

    obj(x0)   =>   leaf_b(x0),

where `obj(x0)` is node A's object: a set `J` of states, **given by finitely many exact numbers**,
with `x0` in `J`, never left by the motion, compact, and with every gap `>= d` there. On such a `J`
the margin is **free** (the label-independent pinch), the reach is **free** from invariance, and the
floor is the hypothesis on `J`, so `obj` gives the six dynamical leaves and the whole open content is
node A — Herman's question — and the six leaves are overlapping *routes* to the object, not
requisites.

**The converse `leaf_b => obj` is not exact as the parent is written.** `leaf_b`'s carry is
turn-to-turn, and a finite-exact `J` that is only turn-carried (for instance the set of turn states,
`Rmax' = 0` beyond `S1`) satisfies the parent while not being flow-invariant, which `obj` demands. So
`obj` is **strictly stronger** than `leaf_b`; the two coincide only under the flow-invariance reading
of the carry (join J-obj, section 2). This is a reading, not a proof, and it is the one place the
"exact equivalence" of the first pass's correction is itself overstated.

`strict_closed` is **false**: the assembly rests on the named hand joins J-obj, J-margin, J-turn,
J-cont of the cited siblings, and `obj` (node A) is open for every start. **No node closes, and no
rational start is decided.** No `sorry` remains in the program (the first pass had eight).

## 1. The two parent theorems, quoted exactly

`leaf_b_the_step_from_turn_to_turn` in
[`the_end_state.totum.py`](../../the_end_state.totum.py) is the sole `sorry` of that file:

> B, for an exact start with `E < 0` that has no symmetry: a set `J`, given by finitely many exact
> numbers, with `x0` in `J`, such that from each state of `J` the motion reaches its next turn beyond
> `S1` (or never passes `S1` again) and is in `J` there, and `C` holds on `J`.

Its docstring adds: "What is missing is not a calculation but a kind of object. `J` has to be made of
whole motions, so it needs a kept number other than energy, momentum, and spin, on a region round
`x0`, or a surface of motions that `x0` is exactly on. Neither is known for any start of the 195."

`what_is_left_is_open` in
[`general_theorem.totum.py`](../../general_theorem.totum.py) is the general theorem's sole `sorry`:

> open: a finite calculation that tells, for every exact start with energy of 0 or below, whether the
> three stay within some size, or one leaves with no speed to spare, or one swings out for ever

The tree of `the_end_state` splits `leaf_b` into three leaves `A`, `B`, `C`: **A** `x0` in `J`;
**B** the motion carries `J` from a turn to the next (or never passes `S1` again) and lands in `J`;
**C** on `J` at a turn, `E_pair - E >= e > 0` and every gap `>= d`. The parent r40 is `B`; r41 is how
the leaves feed the general theorem. This leaf states that assembly.

## 2. The assembly: r40 reduces to node A

Fix `G = 1`, exact rational masses, the centre-of-mass frame, `E = -W < 0`, `NOHIT(d)` (every gap
`>= d > 0` for all `t >= 0`), the section `S1`, and a far turn with radius `R_n` and margin
`u_n = E_pair(n) - E`.

Define, with `obj(x0)` node A's exact demand:

> **obj(x0).** There is a set `J` of states, **given by finitely many exact numbers**, with `x0` in
> `J` by a finite exact test, such that the motion from every state of `J` never leaves `J`, `J` is
> compact, and every gap is `>= d` on `J`.

> **Theorem (assembly, one direction exact).** `obj(x0)` implies `leaf_b(x0)`. The converse holds
> only under the flow-invariance reading J-obj (below); read literally, `obj` is strictly stronger.

**Proof, `obj => leaf_b`.** `obj` supplies the two things `leaf_b` asks, and they are its two
properties:

* *The reach clause.* From a state `y` of `J` the motion stays in `J` (never left), so it is bounded
  and collisionless. It either reaches its next far turn beyond `S1`, or it never passes `S1` again;
  in both cases the state at the next turn (if any) is in `J` by invariance. So `B`'s parenthetical
  holds. Reading J-turn (section 9).
* *`C` on `J`.* The gaps are `>= d` by hypothesis. The margin is **free**: since `J` is compact, its
  diameter `D(J) = sup_{y in J} diam(y) < infinity`, so `R_n <= D(J)` at every turn of `x0`, and the
  label-independent pinch

      c B_k <= u_n R_n <= C B_k,   c = 104/441, C = 2,  B_k = m_k (m_i + m_j),

  gives `u_n >= 104 B_min / (441 D(J)) =: e > 0` at every turn, whatever the nearest pair and
  however often the pair changes. Program `B1` (`the_margin_is_free_from_the_object`) checks the
  constants and the sample `u* = 13/294`. This is the J-margin of
  [b4-r-return-diameter-trichotomy-assembly](b4-r-return-diameter-trichotomy-assembly.md) §6
  (Lemma 6.1) and of
  [b4-m2-transfers-turn-induction-object](b4-m2-transfers-turn-induction-object.md) §3(e). Reading
  J-margin.

**Proof, `leaf_b => obj` (under the reading J-obj).** `leaf_b` gives a finite-exact `J` with `x0` in
`J`, carried from turn to turn, and `C` on it. `C`'s margin `e > 0` at every turn, together with the
same pinch (`MAC => BR`), bounds every turn radius by `C B_max / e < infinity`; and `leaf_b`'s carry
already rules out a last outward leg with no return, so `J` is bounded. `C`'s gaps `>= d` keep it off
collisions, so it is closed and bounded, hence compact. **The step that is not forced by the parent**
is `never left`: the carry is a statement about the turn map, and a finite-exact set of turn states
(`Rmax' = 0` beyond `S1`) is turn-carried and satisfies `C` while the motion leaves it between turns.
So `obj` follows only when the carry is *read* as flow-invariance (join J-obj); read literally, this
direction fails and `obj` is strictly stronger than `leaf_b`. `[]`

**So r40 reduces to node A (under the J-obj reading).** The parent reduces to the finite-exact
description of the invariant object; it is not a separate summability or carry problem. This is
`B-NONH-AUDIT.md` §7's "M2 reduces to bounded diameter" seen at the level of the whole parent.

## 3. Correction: the six dynamical leaves are not independent (program `B2`)

The first pass wrote `leaf_b = A ∧ S1 ∧ S2 ∧ R ∧ M0 ∧ (same⇒M1) ∧ (change⇒M2)`, with each conjunct
called necessary (its program `A2`). That is a case logic of an encoding, and it is **not** the exact
assembly, for two reasons.

**(a) The object supplies the six.** On the object `J` of section 2:

* `S1`, `S2` (the gap floor on excursions and on the compact tail) are `C`'s floor clause, which is
  a hypothesis on `J`: if the motion never leaves `J` and every gap is `>= d` on `J`, the floor holds
  at all times. (If `J` is read as turn-invariant only, the all-time floor is not free and stays a
  separate obligation; this is the one place the first pass's `S1`, `S2` survive.)
* `R`, `M0` (every launch returns, or there is no further excursion) are free from invariance and
  boundedness: a bounded orbit either keeps turning or stops passing `S1` (§2, reach clause).
* `M1`, `M2` (a common margin on same-pair and on changed-pair transfers) are **free** from the
  compactness of `J`, by the pinch: the margin `e = 104 B_min/(441 D(J))` is uniform over the pair
  label (section 2). The pair label enters only through `B_k`, so no separate carry across a change
  is needed.

So `obj => S1 ∧ S2 ∧ R ∧ M0 ∧ M1 ∧ M2`. Program `B2` (`the_object_implies_the_six_leaves`) only
records the case logic with the six *set equal to* `obj`; it is a tautology and does **not** prove the
implication, which is the prose argument above. Therefore the claim "each of the seven is necessary"
is false **once `obj` is in hand**: the object — not `A` alone, which is only membership — implies the
other six. The six leaves are *sufficient, overlapping routes* to the object's properties — how one
would establish the required properties for a given start when `J` is not yet known — and they remain
the obligations that `LEAF_B.md`'s tree (`B = A ∧ S ∧ R ∧ M`, `S = S1 ∧ S2`, `M = M0 ∧ M1 ∧ M2`) and
the sibling [b4-m2-transfers-general-fate-assembly](b4-m2-transfers-general-fate-assembly.md) §5
(`A ∧ S1 ∧ S2 ∧ R ∧ M0 ∧ M1 ∧ M2 => B`) keep them as. The leaf's point is only that they are not
*logically independent* of `obj`, not that they are discharged.

**(b) The reach clause is a disjunction, not a conjunction (program `B3`).** The parent says
"reaches its next turn beyond `S1` **(or** never passes `S1` again**)**". The clause is `R or M0`.
The first pass wrote `R and M0`, which is strictly stronger: a bounded orbit that keeps turning has
`R` true and `M0` false and satisfies the parent, but not `R and M0`. Program `B3`
(`the_reach_clause_is_a_disjunction`) checks that `(R and M0)` implies `(R or M0)` and that the
reverse fails at `(R, M0) = (true, false)`. So the first pass's "exact seven-fold conjunction" was
not exact even as a case logic.

## 4. The turn induction is checked, not joined (program `B4`)

`leaf_b`'s carry over the turns is the induction "a number that no trip lowers, started at the
margin, holds at every turn". The first pass listed this as a read join. It is proved here:
program `B4` (`the_turn_induction_holds_at_every_turn`) shows it with `repeats`, the library's
induction, and `a_margin_on_j_gives_the_pair_margin` shows the margin clause of `C`. This is the
same induction as `the_end_state.a_number_that_no_trip_lowers_holds_at_every_turn`, re-derived
locally so that it rests on no `sorry` of that file. The step "the object carries the margin from
turn to turn" is
[b4-m2-transfers-turn-induction-object](b4-m2-transfers-turn-induction-object.md) §4.

## 5. M2's exact role, and its open core (program `B6`, `B7`)

The M2 content is `M2.MARGIN_ACROSS_CHANGES`: one common margin across every change of the nearest
pair, over all changes including infinitely many. Three exact facts fix it.

**(a) It is the bounded-diameter (B) side of the B/O trichotomy.** By
[b4-m2-transfers-b1-carry-iff-diameter](b4-m2-transfers-b1-carry-iff-diameter.md) (proved, no
`sorry`),
`MARGIN_ACROSS_CHANGES <=> sup_n R_n < infinity <=> bounded diameter`; the gate of note 107
supplies only Case I (`2 W d > m_i m_j`), and Case II is exactly `Q_II` (open, `CORE-c5-s2tail`).
So M2 is not a separate summability problem; and by section 3 it is **free** once the compact
object `J` is in hand.

**(b) It is orbit-level, not a state function (program `B6`).** The exact state of
`m2-band-transfer` §3 has `u_ij = 22489313/20800000 > 0` and `u_ik = -286713/12350000 < 0` at once,
with `E = -132727/2600000`. Program `B6` (`the_state_level_carry_is_false`) recomputes every number
exactly in the centre-of-mass frame, including `T_j = 618404577/494000000`. So no constant depending
on the state alone bounds the new pair's margin.

**(c) Case II is not absorbed (program `B7`).** The exact Case-II start of
`m2-frozen-reduces-to-M1` §5 (`m_i = m_j = 1`, `m_k = 1/100`, `d = 1/1000`, collinear) is safe for
all time with `R(t) >= 1 + 3t/2`, so it is kind O, not B. Program `B7`
(`the_frozen_case_two_start_is_not_bounded`) checks its exact constants. So no inequality on
`(masses, W, L, d, gate)` alone bounds Case II; what remains is `Q_II`.

## 6. The feed into what_is_left_is_open (r41), and what must still close

The general theorem's tree is `D = F ∧ Q ∧ T`, `Q = B ∨ P ∨ O`, with `F` the terminal cases (exact
energy sign; a hit or a positive-speed leaver), `T = T1 ∧ T2 ∧ T3`, and `B` the object branch of
section 2, `P = P1 ∧ P2 ∧ P3`, `O = O1 ∧ O2 ∧ O3`.

**M2 is one route into the `B` disjunct, and only `B`.** Program `B5`
(`m2_feeds_only_the_B_branch`) checks the routing: with `B` false, `D` can still hold through `P` or
`O`, and `D` needs `T` regardless. Program `the_B_O_P_partition_is_total_and_exclusive` checks that
exactly one of `B`, `O`, `P` holds for each orbit, over the three order patterns of
`(sup diam, liminf diam)`, matching `what_goes_on_for_ever_is_one_of_three_kinds`. So closing M2 (or
the object) alone leaves `Q`, `D`, `P`, `O`, `T` open.

**The independent leaves that must also close, with the exact interface.** Section 3 sharpens the
first pass's list:

| Leaf | Is it a separate obligation, given the object? |
| --- | --- |
| **A** (the object: finite-exact, compact, never-left `J` with gaps `>= d`) | **Yes** — it is the whole of r40, and it is open for every start (Herman's question, section 7). |
| **S1**, **S2** (the all-time gap floor, and the S2 admission/ID data) | The floor is a **hypothesis on `J`** if `J` is flow-invariant; separate only under the turn-invariant reading. The S2 next-launch/ID data stays as `J`'s carried data. |
| **R**, **M0** (reach) | **No** — free from invariance and boundedness (section 3). |
| **M1**, **M2** (the margin) | **No** — free from the compactness of `J` (section 3); M2's open core is `Q_II` (section 5). |
| **P**, **O**, **T** (r41) | **Yes** — other nodes: `P` needs the equality at the escape threshold (c3), `O` a rational kind-O start, `T3` a certificate for every rational input (c4). |

So r40 is not "M2 plus a formality": it reduces to node A (under the reading J-obj; read literally,
node A is strictly stronger), and M2 is one free consequence of it (and
one of the three routes to `B` at the orbit level, with open core `Q_II`). The H interface is only
in M1's same-pair re-entry inside the polar band (H supplies a family diameter bound); by section 3
the object route does not use H, and M2 does not use H. That interface is left to the H fleet.

## 7. Herman's question and the kept number

`what_j_has_to_be` of `the_end_state` states the obstruction, all shown elsewhere:

* The kept numbers known for **every** start are energy, momentum, and spin. In two or three
  directions with `E < 0` they reach states of every size (`energy_and_spin_wall_in_no_start`), so
  `J` is not a level set of them.
* A finite-exact `J` with interior would be a compact forward-invariant set with interior, which by
  Liouville and Baire forces an open set of non-wandering points (`c2-m1-c4` Theorem 2c; a local
  negative answer to Herman's question, not known). Near the GMPS set `X` no open certificate can
  exist at all (`c2-m1-c4` Theorem 3, conditional on `c2-m1-a4`).
* The remaining route is a **non-open** finite-exact object: an exact periodic orbit, an exact
  torus, or an explicit bounded part of a hyperbolic set. None is known for any of the 195
  non-symmetric starts.

So the honest statement is: **no kept number other than energy, momentum and spin is known for any
start**, and no finite-exact `J` is known for any start. This is node A, and by section 2 the parent
r40 **reduces to** it under the reading J-obj — it is not one conjunct among seven. Proving M2, or
all six dynamical leaves,
does not close `leaf_b`; the object's finite-exact description is the whole open content
(`CONTINUE.md`, c1/c2 and c5; `CORE-c2-m1`; `b4-m2-transfers-turn-induction-object` §6). This leaf
does not claim otherwise, and it does not treat `B`, `P`, `O`, `D` or `H` as proved.

## 8. The program: what is checked, and its exact results

```
$ uv run totum three_bodies/leaves/b4-m2-transfers-b10-parent-assembly.totum.py
parent assembly: ok
three_bodies/leaves/b4-m2-transfers-b10-parent-assembly.totum.py: ok (10 theorems; resting 3 on assumptions)

$ uv run totum --sorries three_bodies/leaves/b4-m2-transfers-b10-parent-assembly.totum.py
parent assembly: ok
three_bodies/leaves/b4-m2-transfers-b10-parent-assembly.totum.py: ok (10 theorems; resting 3 on assumptions)

$ uv run totum --no-sorry three_bodies/leaves/b4-m2-transfers-b10-parent-assembly.totum.py
parent assembly: ok
three_bodies/leaves/b4-m2-transfers-b10-parent-assembly.totum.py: ok (10 theorems; resting 3 on assumptions)
```

`--sorries` lists **nothing**: the program has no `sorry` (the first pass had eight). The three
"resting on assumptions" are the `given` hypotheses of `B4` (the induction and the margin clause);
they are hypotheses, not unshown steps. Checked exactly, no `sorry`, no float:

* `B1`: the pinch constants `104/441 = 8/9 - 32/49 > 0`; the far-pair constants `B_k = 3/8, 5/8, 3/4`
  for masses `(1, 1/2, 1/4)`, `B_min = 3/8`; `u* = 104 B_min/(441 D) = 13/294 > 0` at `D = 2`.
* `B2`: the case logic with the six set equal to `obj` — a tautology, not a proof of the implication
  (the implication is the prose argument of section 3(a)).
* `B3`: the reach clause is `R or M0`; `(R and M0)` implies it and the reverse fails.
* `B4`: the turn induction by `repeats`, and the margin clause `E_pair >= E + e` from `j >= e`.
* `B5`: `M2` feeds only the `B` branch; `D` needs `T`; `B`, `O`, `P` are total and exclusive.
* `B6`: the exact state-level refutation (`u_ij > 0 > u_ik`), every published rational reproduced.
* `B7`: the exact frozen Case-II start is an escape; its constants are reproduced.

`ruff check` and `ruff format --check` are clean on the file.

## 9. Sources, with read status

| Source | Status |
| --- | --- |
| [`the_end_state.totum.py`](../../the_end_state.totum.py) (full: `leaf_b_the_step_from_turn_to_turn`, `what_j_has_to_be`, `staying_is_the_margin_at_every_turn`, the family table) | **read in full** |
| [`general_theorem.totum.py`](../../general_theorem.totum.py) (parts 3 and 4, `what_goes_on_for_ever_is_one_of_three_kinds`, `what_is_left_is_open`) | **read in full** |
| `LEAF_B.md`, `CONTINUE.md`, `three_bodies/leaves/README.md`, `B-NONH-AUDIT.md` §7 | **read** |
| `ROUND2.md` (the M0/M1/M2 and g2 rows) | **read in part** |
| [b4-m2-transfers-turn-induction-object.md](b4-m2-transfers-turn-induction-object.md) (the object, the induction, the one gap S1) | **read in full** |
| [b4-m2-transfers-b1-carry-iff-diameter.md](b4-m2-transfers-b1-carry-iff-diameter.md) / `.totum.py` | **read in full** |
| [b4-r-return-diameter-trichotomy-assembly.md](b4-r-return-diameter-trichotomy-assembly.md) (Lemma 6.1 the J-margin, sections 2 to 6) / `.totum.py` | **read in full** |
| [b4-m2-transfers-general-fate-assembly.md](b4-m2-transfers-general-fate-assembly.md) | **read in full** |
| `m2-band-transfer.md`, `m2-frozen-reduces-to-M1.md`, `m2-infinite-switches-time.md` | **read in full** |
| [CORE-c5-s2tail.md](CORE-c5-s2tail.md) (sections 1 to 2), [CORE-c2-m1.md](CORE-c2-m1.md) (the rows) | **read in part** |
| totum `docs/specs/language.md`, `every-case.md`, `each-n.md`, `sorry.md` | **read** |
| note 107 (handover gate), GMPS (arXiv 2207.14351), Herman (ICM 1998), Zhao, Fejoz, Chazy, Liouville/Baire | **quoted, not read in this leaf.** Each is named where an open item lives (sections 5, 6, 7); that item is a named `sorry` or a join of a leaf that read it. Nothing here rests on an unread source. |

No outside paper is used. No float run is used in any claim.

## 10. Joins no program checks

1. **J-def.** `J`, `turn`, `trip`, `R_n`, `u_n`, `S1`, `diam`, `B`, `NOHIT(d)`, `RETURN` are as
   `LEAF_B.md`, `the_end_state` and `b4-r-return-diameter-trichotomy-assembly` define them.
2. **J-obj.** The object of node A is read as a set the motion never leaves (flow-invariant), so the
   gap floor on `J` is the all-time floor. Under the turn-invariant reading the all-time floor is the
   separate `S1 ∧ S2` of section 6.
3. **J-margin.** The compactness of `J` gives `D(J) < infinity`, and the label-independent pinch
   gives the common margin `104 B_min/(441 D(J))` at every turn. This is
   `b4-r-return-diameter-trichotomy-assembly` Lemma 6.1 and `b4-m2-transfers-turn-induction-object`
   §3(e), read, not re-proved.
4. **J-turn.** A far trip turns (`R' = 0`, `R'' <= 0`) or goes out for ever, and a bounded trip
   with no turn is the opening leg only; so a bounded orbit either keeps turning or stops passing
   `S1`. Reading of `a_far_body_goes_out_or_turns_back` and `m0-dichotomy-last-trip`.
5. **J-cont / Liouville.** The closure of a bounded collision-free forward orbit is compact and
   invariant, and the flow is complete there. Textbook; the named `sorry` `J-cont` of
   `c2-m1-c4` and `b4-m2-transfers-turn-induction-object` §3(b).
6. **J-D.** The general theorem's kinds (part 4) map onto `B`, `P`, `O`, and its terminal cases `F`
   and `T` are as stated. Reading of `general_theorem.totum.py` and
   `b4-m2-transfers-general-fate-assembly` §5.
7. **J-Herman.** The kept-number statement and the Liouville/Baire/GMPS bars of section 7 are read
   joins from `the_end_state.what_j_has_to_be` and `c2-m1-c4` Theorems 2c and 3.
8. **J-H.** The H interface: M1's same-pair re-entry inside the polar band is supplied by the H
   fleet through its stated family diameter bound; the object route and M2 do not use H.

## 11. Verdict

**Shown.** The implication `obj(x0) => leaf_b(x0)`: node A's finite-exact invariant object supplies
the parent. The six dynamical leaves are **not logically independent of `obj`** — the object supplies
the floor (its hypothesis) and the reach and the margin (its consequences by the label-independent
pinch and invariance) — and the reach clause is a disjunction `R or M0`. The margin is free on a
compact object (`u >= 104 B_min/(441 D(J)) > 0`), the turn induction is checked by `repeats`, and the
routing into `what_is_left_is_open` (M2 feeds only `B`; `B/O/P` total and exclusive) is checked. The
exact state-level carry refutation and the frozen Case-II escaping start are reproduced.

**Not shown: the converse.** `leaf_b => obj` holds only under the flow-invariance reading J-obj;
read literally `obj` is strictly stronger (a finite-exact turn-carried `J` need not be flow-invariant).
So r40 is *reduced to* node A, not proved *equal* to it, and the sibling
[b4-m2-transfers-general-fate-assembly](b4-m2-transfers-general-fate-assembly.md) §5 keeps
`A ∧ S1 ∧ S2 ∧ R ∧ M0 ∧ M1 ∧ M2 => B` as the sufficient assembly with those leaves as obligations.

**Open, named.** `A` / Herman's question (the finite-exact object; open for every start); `S1`, `S2`
(the all-time gap floor and the S2 admission/ID data, under the turn-invariant reading); `P`, `O`,
`T3` for r41; `Q_II` as M2's open core. The `P`, `O` branches and the `F` terminal cases are other
nodes.

**Strict closure fails.** The assembly rests on the hand joins J-obj, J-margin, J-turn, J-cont (from
the cited siblings, not re-proved), and `obj` is open for every start. No node closes; no rational
start is decided. If M2 were proved tomorrow, by section 2 `leaf_b` would still need the object (node
A), and `what_is_left_is_open` would still need `P`, `O` and `T3`. That is the exact status this leaf
records.
