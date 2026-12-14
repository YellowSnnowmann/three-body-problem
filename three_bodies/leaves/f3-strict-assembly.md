# f3-strict-assembly: canonical parent F, child F3

Date: 2026-12-14. Sole assembly author for F3 under parent F.
This file is a classification, not a proof file. It was written after reading the child, its
dependency leaves, the strict registry and the gap map. No chemlean file, existing proof, ledger
or other leaf was edited. Nothing is committed.

**Classification: `math-open`. `strict_closed = false`. No consumer program is written.**

The reason is simple. The exact child is a per-start decision problem. Its decisive clause is not
proved for a general rational start by any known method, and no existing strict result reaches it.
A consumer proof that imported every strict theorem in the repository would still leave the
decisive clause open, so building one would be a fake consumer.

## 1. The exact child

From [LEAF_B.md](../../LEAF_B.md) node F3 and the canonical judge's synthesis
[b6-focus-f-f3](b6-focus-f-f3.md):

> **f3.** On rational zero-energy starts that the parent has not resolved as a hit or as a
> positive-speed escape, decide clearance.

In exact words, with rational masses, `G = 1`, rational places and speeds, `E = T - U = 0`, and the
repository hit distance `d > 0`:

> For every exact rational `E = 0` start with no collision and no positive-speed escape, decide
> whether some pair gap is at most `d` at a finite time; equivalently decide the attained
> minimum-gap comparison `m(x) > d`.

`CLEAR(d)` is "every gap is `> d` for all time". `HIT(d)` is its negation. `m(x)` is
`inf_{t >= 0} min_{i<j} r_ij(t)`.

The two readings matter. The literal reading ("not yet HIT") is vacuous: a start with `not HIT(d)`
clears by definition. The taken, procedural reading is the per-start decision above. The canonical
synthesis and the prior leaf both use the procedural reading. This file keeps it.

## 2. Strict micro-leaves that feed this child: none

The frozen strict manifest [M2-STRICT-REGISTRY.md](M2-STRICT-REGISTRY.md) has **437** rows. None
of them is under F3 or under any leaf this child consumes:

| search in M2-STRICT-REGISTRY.md | rows found |
| --- | ---: |
| `b4-f` | 0 |
| `foundations-f` | 0 |
| `clearance` | 0 |
| `homothetic` | 0 |
| `parabolic` (other than the separate P2 leaf) | 0 |
| branch label `F`, `F1`, `F2`, `F3` | 0 |

The other F3-side leaves are equally absent from the strict manifest:
`b4-f-foundations-euler-cc-and-homothetic-clearance`, `b4-f-foundations-rational-cp-and-pericentre`,
`b4-f-foundations-euler-clearance-and-u1`, `b4-f-foundations-cp-structure-and-pair-tails`,
`b4-f-foundations-allpart-fails-at-central-configs`, `b4-f-foundations-limit-binary-and-asymptotics`
all have zero rows.

The mechanical ledger [m1-extract-f3.md](m1-extract-f3.md) lists 19 eligible order, arithmetic and
scalar rows (`F3-O1` to `F3-E7`). These are **not strict registry obligations**, were never
assigned `g` IDs, and by their own text do not close F3. Their decisive row D13 ("decide `m(x) > d`
for every rational start") is listed there as dropped and open. So the exact set of strict
micro-leaves that feed F3 is the empty set.

The `M2-PARENT-INVENTORY.md` state agrees: 143 non-strict direct children, 0 strict direct
children, F3 non-strict. `CHEMLEAN-GAP-MAP.md` row F/F3 tags the child `TM` (Taylor/mean-value) and
`MO` (math-open).

## 3. The clauses, in exact form

The child decomposes into five clauses. Only clause C5 is the binding blocker.

| Clause | Exact statement | Status | What closes it |
| --- | --- | --- | --- |
| **C1. Collision is a hit.** | If some gap reaches `0`, then `m(x) <= d`, so `HIT(d)` and `CLEAR(d)` fails. | Elementary order facts; recorded as `F3-C1`/`F3-C2` in [m1-extract-f3.md](m1-extract-f3.md). The collision case of Theorem R is a read join in the prior leaf, not a program theorem. | A checked collision-case theorem; nothing mathematical is new. |
| **C2. Classification join.** | For an exact `E = 0` start, no collision and not `ESC` give `ALLPART` (= CP). | Repository theorems `F-a`, `F-b`, `F-c`; no `sorry`; called in `b6-focus-f-f3.chem.py`. The hypothesis match is a **read join**. | A model-to-code semantics for the report predicates. Not a mathematical gap. |
| **C3. Attainment.** | For a CP start, `g(t) = min_{i<j} r_ij(t)` is continuous, `g(t) -> infinity`, so `m(x)` is attained at a finite time and `m(x) > 0`. | **Hand analysis.** Shown by hand in b6 section 2, Lemma M, and in the prior leaf Theorem P. Not machine-checked. | A real-analysis layer: continuity on `[0, infinity)`, a limit at infinity, compactness / extreme value on a closed bounded interval, and infimum over a set. |
| **C4. Verdict on an attained minimum.** | On a CP start, `CLEAR(d)` iff `m(x) > d`; `m(x) = d` is a finite-time `HIT(d)`, not a tail tie. | Order facts; checked (`a_gap_at_least_the_attained_minimum_clears_the_distance`, `the_attained_minimum_at_most_the_distance_is_a_hit`, `off_the_tie_one_strict_side_holds`). | Nothing new. |
| **C5. The per-start decision.** | For every exact rational `E = 0` start, decide `HIT(d)` / `CLEAR(d)`; equivalently decide `m(x) > d` on the CP branch. | **OPEN.** Two named obstructions: CLEAR_CERT and TIE. | New mathematics. No proof-language feature supplies it. |

C1 to C4 are sound and, apart from C3's analysis and C2's code reading, machine-checked. C5 is the
child's obligation. It is where every strict result stops.

## 4. The blocker, exactly

**(a) CLEAR_CERT.** Off the homothetic slice there is no finite exact whole-future certificate for
`m(x) > d` at a non-homothetic rational CP start. `m` is an attained infimum of the motion, not a
finite-time datum. The horizon in C3 is chosen from the motion, not from the rational data, so
attainment proves the number exists but not that it is computable. There is no uniform horizon from
the coarse data: the inward homothetic scaling family `a = 10 mu^2`, `v = 1/(2 mu)`, `E = 0`, has
first hit `40 mu^3 / 3`, so for every horizon some exact start hits after it.

**(b) TIE.** At `m(x) = d` no relatively open set certifies either verdict. Under the scaling
symmetry `x_lam = (lam^2 x, v/lam)` one has `m(x_lam) = lam^2 m(x)` and every `x_lam` has `E = 0`,
so every neighbourhood of a tie contains starts with `m < d` and starts with `m > d`. This is
Theorem T of [b4-f-foundations-rational-cp-and-pericentre](b4-f-foundations-rational-cp-and-pericentre.md)
section 2d, read. The tie is **attained by rational data**: masses `2,1,2` at `-3,0,3` with
velocities `-1,0,1` have `E = 0` and minimum gap `3` at `t = 0`, so the boundary cannot be assumed
away.

Together: a strict dip `m < d` is semidecidable (a validated enclosure finds a gap `< d` while the
flow is smooth), but a strict margin `m > d` needs CLEAR_CERT, and at the tie neither side halts.
A decision exists off the tie only if the clearing starts are recursively enumerable, which is not
known. This is a per-start limit condition, not the upstream existence question r38/O1: an answer
about the set `W^s(N) \ N` decides no given start, and the per-start predicate `m(x) > 0` does not
decide `m(x) > d` when `0 < m(x) < d`.

The dependency leaf states the same three open cores: a non-trivial rational tie (r37), a rational
non-homothetic CP start (r38 / O1), and U2' off the collinear slice. Its own status is `reduced`,
`strict_closed = false`.

## 5. Why no consumer proof is written

The task allows a consumer only if existing strict results compose into the exact child with real
chemlean theorem reuse (`using`/`where`, or a join used only for its intended motion composition).

1. There are zero strict micro-leaves under F3 (section 2). There is nothing to import for the
   child's own clauses.
2. The one existing consumer program, [b6-focus-f-f3.chem.py](b6-focus-f-f3.chem.py), already calls
   `fact_what_is_left` for C2 and checks C1 and C4. Its single `sorry` is C5,
   `the_per_start_clearance_decision`. Re-importing the same theorems would reproduce that sorry,
   not remove it.
3. C3 is real analysis. It is not a chemlean theorem, so it cannot be cited with `using`; it would
   first need a new, merged rule of proof. Importing it would disguise a read assumption as
   composition.
4. C5 has no proof. Any consumer would either carry the same open `sorry` or hide it. Both are
   forbidden by the task and by the project rules.

So the honest output is this classification file. A `f3-strict-assembly.chem.py` would be a fake
consumer.

## 6. Needed features, stated precisely

These are recorded so a later pass knows what would change the classification. None of them closes
C5 by itself.

| Need | Kind | What it would buy |
| --- | --- | --- |
| Real analysis: continuity on a half-line, limit at infinity, compactness / extreme value, infimum over a set | missing chemlean feature | Turns C3 (Lemma M) from hand analysis into a machine step. This is the same family as the missing "distance / infimum over a set" noted for `g0953`. |
| Model-to-code semantics for the program's report predicates | missing chemlean feature (program-formula) | Turns C2's hypothesis matching into a theorem. Chemlean has no theory of Python programs; the mathematical implication is already checked. |
| A finite exact whole-future certificate for `m(x) > d` at a non-homothetic rational CP start | math-open (CLEAR_CERT) | The strict-margin side of C5. No method is known. |
| A decision of the tie `m(x) = d` | math-open (TIE) | The boundary of C5. Attained by rational data; no open certificate (Theorem T). |

The first two are language gaps. The last two are new mathematics. Because the last two are the
binding blockers, the child is classified `math-open`, not `missing-chemlean-feature`. A stronger
language would not decide `m(x) > d`; it would only make the surrounding lemmas stricter.

## 7. Joins made by reading

No program checks the following. Each is named where used.

- **J1 (model-to-code).** That the report's `NOHIT`, `ESC`, `ALLPART`, speeds and size are the
  hypotheses of `F-b`/`F-c`/`F-a`, and that the Python solver passes the same objects, is a
  statement about code. The mathematical implication is checked in `b6-focus-f-f3.chem.py`; only
  this reading remains. Used in C2.
- **J2 (Lemma M).** Attainment of `m` on a CP start is continuity plus compactness on `[0,T]`.
  Hand. Used in C3 and C4.
- **J3 (homothetic ansatz).** That `x_i = s(t) a_i` solves Newton when `s'' = -kappa/s^2` for a
  central configuration `a`, and that outward `lambda > 0` gives `s >= 1`, is read from
  [f3-exact-homothetic-clearance](f3-exact-homothetic-clearance.md) and its Euler splice
  [b4-f-foundations-euler-cc-and-homothetic-clearance](b4-f-foundations-euler-cc-and-homothetic-clearance.md).
  The instance arithmetic is checked.
- **J4 (sharp F-b).** That the checked zero-energy theorem uses no `d`, so under not-ESC no
  collision alone gives `ALLPART`, is a hand re-scoping. Used in C2.
- **J5 (Theorem T and Theorem A).** Read from
  [b4-f-foundations-rational-cp-and-pericentre](b4-f-foundations-rational-cp-and-pericentre.md)
  sections 2d and 3. The non-open obstruction at a strict clearing state rests on U1/U2 of
  [f3-no-open-clearance-near-euler-cp](f3-no-open-clearance-near-euler-cp.md), open there; only the
  tie case is used as proved.
- **J6 (escape branch).** The pair limits and the apsis reading belong to F2/P3, not to the literal
  not-ESC class. Recorded, not used in C1 to C5.

## 8. Sources, and whether they were read

**Read in full or in the cited sections.**

- `LEAF_B.md` (F, F3, D-to-Q).
- [b4-f-foundations-f3-clearance-of-parabolic-orbits.md](b4-f-foundations-f3-clearance-of-parabolic-orbits.md)
  and its `.chem.py` (Theorem P, Theorem R, the residual reduction, the five named sorries).
- [b6-focus-f-f3.md](b6-focus-f-f3.md) and `b6-focus-f-f3.chem.py` (the canonical synthesis).
- [b6-focus-f-f3-a1](b6-focus-f-f3-a1.md), [a2](b6-focus-f-f3-a2.md),
  [a3](b6-focus-f-f3-a3.md) (status lines; all `strict_closed = false`).
- [M2-PARENT-INVENTORY.md](M2-PARENT-INVENTORY.md), [M2-STRICT-REGISTRY.md](M2-STRICT-REGISTRY.md),
  [CHEMLEAN-GAP-MAP.md](CHEMLEAN-GAP-MAP.md), [m1-extract-f3.md](m1-extract-f3.md),
  [m2-blocker-tally.md](m2-blocker-tally.md).
- [b4-f-foundations-rational-cp-and-pericentre.md](b4-f-foundations-rational-cp-and-pericentre.md)
  (header, status, Theorem T, Lemma M, r37 and r38).
- [b4-f-foundations-euler-cc-and-homothetic-clearance.md](b4-f-foundations-euler-cc-and-homothetic-clearance.md)
  (header and status).

**Quoted, NOT read.** Marchal and Saari 1976, Chazy 1922, McGehee 1974, Saari 1971,
Fenichel/Hirsch-Pugh-Shub, Moulton, Bruns/Poincare. Nothing here rests on any of them.

No float is used. Every number above is exact.

## 9. Checks run

No new program was written, so there is no new `chemlean` or Ruff target. The two programs this
classification rests on were re-run fresh in this worktree on 2026-12-14.

```sh
uv run chemlean --sorries three_bodies/leaves/b6-focus-f-f3.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-f-foundations-f3-clearance-of-parabolic-orbits.chem.py
uv run ruff check three_bodies/leaves/b6-focus-f-f3.chem.py \
                   three_bodies/leaves/b4-f-foundations-f3-clearance-of-parabolic-orbits.chem.py
uv run ruff format --check three_bodies/leaves/b6-focus-f-f3.chem.py \
                            three_bodies/leaves/b4-f-foundations-f3-clearance-of-parabolic-orbits.chem.py
```

Recorded exactly:

- `b6-focus-f-f3.chem.py`: prints `child f3 verdict: per-start verdict and homothetic slice
  checked; HIT is not a collision; apsis bounds and threshold checked; 3D rational Lagrange config
  checked; F-a/F-b/F-c called; one open per-start clearance decision carried`, then
  `not finished (21 theorems; resting 1 on sorry, 12 on assumptions)`. `--sorries` lists exactly
  `the_per_start_clearance_decision` at line 386.
- `b4-f-foundations-f3-clearance-of-parabolic-orbits.chem.py`: prints `parabolic clearance: verdict
  is the gap comparison; 5 named sorries`, then `not finished (13 theorems; resting 5 on sorry,
  3 on assumptions)`. `--sorries` lists exactly the five named steps from the leaf's Status table.
- `ruff check`: All checks passed.
- `ruff format --check`: 2 files already formatted.

Not run here: `pytest`, because no code changed. `--sorries` on `general_theorem.chem.py` is the
parent's check, not this child's, and no file under it was changed.

## 10. What this file does not do

It writes no consumer, no new micro-leaf, no claim of closure, and no weakening of the child. It
does not edit the canonical synthesis, the prior leaf, the registry, or any proof. The four F3
clauses that are sound (C1, C2's mathematics, C3's conclusion, C4) stay where they are; only this
classification is added.

## 11. Verdict

**`math-open`. `strict_closed = false`. `status = open`, `reduced` in the canonical synthesis.**

- **Exact child not closed.** The per-start clearance decision `m(x) > d` is open for general
  rational `E = 0` starts. Blockers: CLEAR_CERT and TIE, plus the escape-branch value that belongs
  to F2/P3.
- **No strict micro-leaves consumed.** The strict registry has zero rows under F3 and its
  dependency leaves. Report `used_micro_leaves = []`.
- **No consumer program.** A consumer would reproduce the canonical child's one open `sorry`, and
  that is the whole obstruction.

The exact next steps, in order of leverage:

1. Merge a real-analysis rule for C3 (continuity, limit at infinity, compactness, infimum). This
   makes the surrounding lemmas strict but does not touch C5.
2. Merge a model-to-code semantics for the report predicates. This removes J1.
3. Find new mathematics for CLEAR_CERT and TIE. Until then the child cannot be made strict by any
   composition.
