# f2-strict-assembly: canonical parent F, child F2

Node **F** of [LEAF_B.md](../../../LEAF_B.md), canonical child **F2** ("Hit or positive-speed
escape"). Source leaves: [b4-f-foundations-three-kinds-and-search-joins](b4-f-foundations-three-kinds-and-search-joins.md)
(the inventory's F2 leaf) and its canonical focused form [b6-focus-f-f2](b6-focus-f-f2.md) (the
twelve-join statement). Reviewed against [M2-PARENT-INVENTORY.md](M2-PARENT-INVENTORY.md),
[M2-STRICT-REGISTRY.md](M2-STRICT-REGISTRY.md) and [CHEMLEAN-GAP-MAP.md](CHEMLEAN-GAP-MAP.md).

**Classification: `missing-chemlean-feature`. No consumer program is written.**

`f2-strict-assembly.chem.py` is deliberately absent. The whole child cannot be turned into a
strict consumer by composing existing strict results. What stops it is not open mathematics and
not a missing leaf: it is a rule of proof that chemlean does not have, the **model-to-code
adequacy (refinement) rule**. The two source leaves say so in their own words
([b4 section 6](b4-f-foundations-three-kinds-and-search-joins.md), [b6 section 8](b6-focus-f-f2.md)),
and `CHEMLEAN-GAP-MAP.md` tags F2 with `program-formula` (plus `integers` and `events-happen`).
Writing a `.chem.py` here would either restate the arithmetic already checked, which is another
micro-leaf and not the child, or carry the twelve code/read joins as `given`s, which would
disguise a model-to-code read as composition. Both are refused by the task and by `CLAUDE.md`.

## 1. The exact child statement

LEAF_B states F2 as: *for a valid exact start the finite-time theorem supplies the finite checks;
under a hit or a positive-speed escape from a bound pair, the corresponding search ends; preserve
the repository's hit reporting convention.* The branch reading, which is the canonical statement
([b6](b6-focus-f-f2.md) Theorem W), is:

1. **HIT.** If some pair's gap is at most the exact size `d` at a finite time, then the method
   `any_start.what_happens_to(rows, d)`, with no time and `first=False`, terminates with
   `kind = "hit"`, a pair, a time, and bounds on that pair's gap whose upper end is at most
   `(101/100) d`.
2. **ESC, bound pair.** If no pair comes within `d` and one body leaves two bound bodies with a
   positive limiting speed, then the method terminates, with either `kind = "leaves"` and
   `final = True` or a `hit`. In the first case it names the leaver and a speed `w > 0` that it
   keeps: for every `B` there is a time after which the leaver is farther than `B` from both pair
   bodies.
3. **Scope.** If the remaining pair is loose (kind 3 at `E > 0`), the default call may not
   terminate; `first=True` terminates with `leaves` (or `part`). The qualifier "from a bound pair"
   excludes this case and F2 does not silently cover it.

The universal reading ("every exact start returns such a witness") is false and is not F2; the
mirror start refutes it. The exact-HIT reading ("a reported `hit` certifies a gap at most `d`") is
also false; the code's 1% report convention is the right one. Both refutations are checked in
[b6-focus-f-f2.chem.py](b6-focus-f-f2.chem.py).

## 2. Remaining clauses, and why each is not a strict composition

**C1. HIT.** The arithmetic is strict: the step lower bound, the `257/255 < 101/100` and
`255/256 > 100/101` margins, the endpoint report, the halving budget and the bit restart are all
checked (b4 A1-A5, b6 section A). What is not strict is the bridge from the checked formula to the
executed walk: joins S1-S4 (the walk `settled_by._walk`/`_advance` is the one `any_start` uses; the
tests read `run.now()`; the whole-step lower bound plus halving/bit retry misses no hit; samples are
asked every fourth step), N2 (`hit` means within `1.01 d`), E1 (the executed `settled_by` is the
algorithm proved in `settled_by_proof`) and B2 (the two executed `sorry`s are discharged by
`fact_what_settled_by_rests_on`, whose own lower bound is "checked by reading, line by line").
The reachability step (endpoint reaches the first time `t*`) is real analysis: chemlean has no
general continuity theorem for the gap, so it is shown in words, not checked (b6 B3). That is the
`events-happen`/`ode-flow` feature, not a false step.

**C2. ESC, bound pair.** The persistence, the loner naming, the inequality and the `E <= 0`
bound-pair sign are strict (b4 B1-B4, b6 section B). What is not strict is E2 (`_one_that_leaves`
passes the same `now`, `strength`, `leaver`, `total`; `run.loner()` computes the named formula),
N3 (`leaves` means the leaver keeps `w > 0`), and the inherited code join of
`the_loner_is_found` (that `three_body_ellipsoid._Run.loner` computes the named formula). These are
statements about which Python object is passed and what a Python body computes.

**C3. Scope.** The kind-3 split and the `first` table are checked (b6 section F). The scope claim
itself is a property of the executed `_search.ask`, so it carries the same read joins as C1.

**C4. The r17-r19 joins of the inventory leaf.** [b4](b4-f-foundations-three-kinds-and-search-joins.md)
section 6 lists them exactly: J18.1 (the tests read `run.now()`), J18.2 (one `near` passed to hit,
clearance and stay), J18.4 (the 3000-digit cap is not in the served chain), J19.1 (the names
`x = R - A`, `v = R'`, `a = R''`) and the `v >= w` half of J19.4. All are "the Python function `f`
at call site `s` is passed the object `o`". Plus the definitional half of J17.3 and the physical
`given` of J17.1 (`R'' = j^2/R^3 - g`, Newton's law as a modelling hypothesis). None is
mathematics that is missing; the `given` is a hypothesis, the rest are reads.

## 3. The strict micro-leaves that feed F2

**The mechanical registry has no F2 rows.** [M2-STRICT-REGISTRY.md](M2-STRICT-REGISTRY.md) records
437 strict micro-obligations. Its branch column has **zero** rows for `F`, `F1`, `F2` or `F3`
(verified by matching the branch prefixes); the only kinds-partition row, `g0005`, is tagged `T, T2`,
not F. So no strict registry leaf feeds F2, and none can be composed into it.

The closest checked pieces are the source leaves' own theorems, not registry rows:

- [b4-f-foundations-three-kinds-and-search-joins.chem.py](b4-f-foundations-three-kinds-and-search-joins.chem.py):
  22 theorems, no `sorry` (A1-A5, B1-B4, C1-C5). These check the arithmetic and the partition and
  call the parent theorems again. They are strict as individual theorems, but the leaf is
  `proved-conditional` because of the read joins above; the theorems do not state the child.
- [b6-focus-f-f2.chem.py](b6-focus-f-f2.chem.py): 36 theorems, no `sorry`. The algebra of all twelve
  joins is checked. The joins themselves are reads.
- [b7-f2-model-code-step.chem.py](b7-f2-model-code-step.chem.py): the floor-restart arithmetic is
  strict; one model-to-code naming remains. It is not in the registry and does not close a join.
- [b4-f-foundations-leaver-pair-return-joins](b4-f-foundations-leaver-pair-return-joins.md): the r15
  and r16 siblings; same status, same model-to-code boundary.

Composing these would not reach the child. They supply the algebra the child already uses; they do
not and cannot state "the executed method returns the checked witness". Importing them into a
consumer and marking the code joins as `given` would not be composition, it would be a disguised
read join. The theorem rule and the tasks forbid that.

## 4. The features that would close F2

1. **Model-to-code adequacy (refinement) rule** (`program-formula`). A certificate that relates an
   executable function's returned record, on given bounds, to the formula of a stated theorem, with
   its checker in `chemlean/src/chemlean/certificates.py`, its tests and an ADR, as a pull request.
   This is the one feature that turns the twelve joins (S1-S4, C1-C2, N1-N3, V1, E1-E2) into
   checkable steps. Without it no amount of extra algebra removes them.
2. **Continuity / first-event rule** (`events-happen`, `ode-flow`). A checked statement that a
   continuous gap reaches a threshold, and that a continuous motion has a first time at a bound.
   This covers the compactness step b6 B3 and the "first time" wording, today shown in words.
3. **Whole-number predicate and floor** (`integers`). `bits * 3 // 2` and the `40 + bits//16`
   budget are handled by concrete execution for the reachable values; a general unknown-integer
   predicate would let the floor quotients be stated for every bit count.
4. **Vector naming** (`vectors`). The Lagrange identity and its four exact states are checked as
   scalars plus samples; the naming `Y''.N = -g` is a read. A vector-typed layer would let the
   naming be a step, though the physics stays a `given`.

Feature 1 is necessary and sufficient for the code side; features 2-4 are small and do not touch
the core blocker. None of them is open mathematics.

## 5. Sources, and whether they were read

**Read this session, in this repo.** `LEAF_B.md` (F node and D-to-Q text); `CONTINUE.md` (F2
semantic-repair entry); `M2-PARENT-INVENTORY.md`; `M2-STRICT-REGISTRY.md` (437 rows, branch scan);
`CHEMLEAN-GAP-MAP.md` (F2 row and feature names); `m1-micro-inventory.md` (F2 row,
`b4-f-foundations-three-kinds-and-search-joins`); `b4-f-foundations-three-kinds-and-search-joins.md`
and `.chem.py` (whole); `b6-focus-f-f2.md` and `.chem.py` (whole, plus `--sorries` run);
`b7-f2-model-code-step.md` (whole); `b4-f-foundations-parent-d-assembly.md` (frame and style).

**Quoted, not read.** Newton (1687), the law of gravitation carried as a `given`; Chazy (1922),
Marchal and Saari (1976), McGehee (1974), Painleve (1895), Weierstrass, named in the parents. None
rests on a paper's text here; each enters only as a `given` or through a named repository theorem.

**No float run is used as proof.** Every number cited above is exact.

## 6. Checks run

No new program was written, so there is no new chemlean target. The existing leaves were re-run
fresh to confirm the obstruction is a read, not a `sorry`:

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves"
uv run chemlean --sorries three_bodies/leaves/b4-f-foundations-three-kinds-and-search-joins.chem.py
uv run chemlean --sorries three_bodies/leaves/b6-focus-f-f2.chem.py
uv run ruff check         three_bodies/leaves/b4-f-foundations-three-kinds-and-search-joins.chem.py
uv run ruff format --check three_bodies/leaves/b4-f-foundations-three-kinds-and-search-joins.chem.py
```

Recorded:

- `b4`: `ok (22 theorems; resting 19 on assumptions)`, no `to show:`.
- `b6`: `ok (36 theorems; resting 18 on assumptions)`, no `to show:`.
- `ruff check`: All checks passed. `ruff format --check`: 1 file already formatted.

`--sorries` is clean on both, so the child is not blocked by a missing mathematical `sorry`. It is
blocked by the model-to-code rule of section 4.

## 7. What is not claimed

- No node is closed. `strict_closed = false` for F2.
- No statement is weakened: the canonical branch statement (Theorem W) is the target, unchanged.
- No existing proof, leaf, registry or chemlean file is edited by this note.
- No consumer is faked. The honest result for this child is `missing-chemlean-feature` until the
  model-to-code adequacy rule lands in chemlean.
