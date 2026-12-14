# t1-strict-assembly: child T1 cannot be made strict, and is math-open

Consumer assembly attempt for canonical **child T1** ("Every accepted certificate implies its
stated answer") of canonical **parent T** ("Combine sound certificates with a proof of
termination") in [LEAF_B.md](../../LEAF_B.md). Canonical leaf:
[b4-t-termination-soundness-ledger.md](b4-t-termination-soundness-ledger.md) and its program
[b4-t-termination-soundness-ledger.chem.py](b4-t-termination-soundness-ledger.chem.py).
Micro-ledger: [m1-extract-t1.md](m1-extract-t1.md). Strict manifest:
[M2-STRICT-REGISTRY.md](M2-STRICT-REGISTRY.md). Gap map: [CHEMLEAN-GAP-MAP.md](CHEMLEAN-GAP-MAP.md).

**No consumer program is written.** `t1-strict-assembly.chem.py` does not exist. The exact child
statement cannot be composed from the strict micro-leaves with actual chemlean theorem reuse, and
the missing part is not a chemlean feature alone. This file records the classification and the
remaining clauses.

## Classification

**`math-open`.** Secondary: `missing-chemlean-feature` (`program-formula`, the model-to-code
join). The child stays `strict_closed = false`.

`math-open` is the primary label because both of these are true and neither is a language gap:

1. `sigma(V_j)`, that the repo's three composites implement sound witness formats, is the one
   `sorry` of the canonical program. It rests on an open dynamical statement and on
   [t2-finite-checkability-of-witnesses](t2-finite-checkability-of-witnesses.md), whose own three
   textbook sorries and unshown J6 are taken as stated, not proved here.
2. With the repo's actual osculating floor `S1.TRUE_ORBIT`, `S+(V_STAY)` is **false** (the
   program's `the_osculating_floor_format_breaks_clearance_and_so_soundness`). So the child as
   stated for the actual composite is false until the floor format is replaced by a validated
   enclosure. A language feature cannot repair a false statement.

The `program-formula` gap is real and independent: the exact statement quantifies over exact
starts, orbits and the repo's verifier code, which is not a comparison of chemlean unknowns.

## The exact child statement

For each composite `V_k`, `k in {B, P, O}`: for every exact start `x` with `E(x) < 0` and every
finite witness `w`, if `V_k(x, w) = accept(k)` then `x in X` and `kind(x) = k`. Equivalently
`S+(V_k) = S(V_k) and C(V_k)`, with `sigma` (format soundness), `alpha` (the assembly) and the
capstone `sigma and alpha => S+` (ledger sections 1, 2; rows T1-03, D08).

## Strict micro-leaves consumed

The strict set is the 12 `non-H: T1` rows of [M2-STRICT-REGISTRY.md](M2-STRICT-REGISTRY.md).
Each was re-run fresh; all pass. Each carries an independent `strict_closed = true` verdict in
its `.review.md`.

| Strict leaf | Row in m1-extract-t1 | What it supplies |
| --- | --- | --- |
| [g2110](m2-g2110.md) | T1-00 | `GOOD[B], GOOD[P], GOOD[O]` partition `X`; `X cap HITS = empty` |
| [g3800](m2-g3800.md) | T1-01/02 | `A_1 subset Q_1`, `A_2 subset Q_2` give `A_1 cap A_2 subset Q_1 cap Q_2` |
| [g2380](m2-g2380.md) | T1-04 | `alpha` alone does not give `S+` (`sigma` is a separate obligation) |
| [g0478](m2-g0478.md) | T1-08 | a redundant unsound support component keeps `S+` |
| [g3801](m2-g3801.md) | T1-09 | an unsound conclusion-asserting or floor component breaks `S+` |
| [g2797](m2-g2797.md) | T1-10 | `Q_assert cap Q_support subset GOOD[k]`: `alpha` is carried by the asserting property |
| [g2539](m2-g2539.md) | T1-11 | two-element order: `not (M = finite and L = infinite)` |
| [g1597](m2-g1597.md) | T1-12 | finite fate table forcing `kind` by one asserting property |
| [g0936](m2-g0936.md) | T1-13 | conditional finite failure of `S+` for the osculating floor accept set |
| [g1200](m2-g1200.md) | T1-14 | conditional success of `S+` for validated-floor data by `sigma` and `alpha` |
| [g1465](m2-g1465.md) | T1-07 | `(S+, EX)` takes all four values: soundness is independent of completeness |
| [g3686](m2-g3686.md) | T1-06 | accept-everything has `EX` and not `S+` |

Adjacent leaves **not** consumed, because they are not in the frozen strict registry (no
independent `strict_closed = true` verdict): [m2-g1066](m2-g1066.md) (T1-02),
[m2-g2538](m2-g2538.md) (T1-03), [m2-g2796](m2-g2796.md) (T1-05). They are candidate evidence
only.

Together the 12 strict leaves give exactly the finite set-algebra skeleton of T1: the
decomposition `sigma and alpha => S+` on a six-state model, the support/floor split, the fate
table, and the independence of `S+` from completeness. **None of them mentions a verifier
`V_k`, a kind of a true orbit, `NOHIT`, `E(x) < 0`, or a repo component.** They are statements
about named finite sets (`GOOD[B] = {B0}` and so on), not parametric lemmas over a composite.

## Why no consumer with actual chemlean reuse can be written

1. **The leaves are closed, not parametric.** Every T1 leaf but g2539 creates its unknowns
   *inside* each theorem body (`a = unknown("a")` under `given`/`show`). chemlean's reuse route
   `theorem.where([(x, 2 * y)])` substitutes only for unknowns a consumer can name, and
   `show(..., using=[...])` re-checks the called theorem's `given` against the caller. With the
   unknowns unexposed, a consumer cannot instantiate a leaf on its own quantities. Only g2539
   exposes module-level `L, M, t`, and its claim is the pure order fact, not the child.
2. **The model does not reach the flow.** Even with substitution, the leaves speak of a fixed
   six-state abstraction. The exact statement speaks of exact starts, orbits, and the repo's
   three composites. Identifying the abstraction with the flow, and the composites with the
   model, is the read-only join J-model and J-ledger. It is `program-formula`: chemlean has no
   theorem about two files' variable names, so it cannot express "component `S1` of the repo is
   the floor row of the model".
3. **The capstone needs `sigma`, and `sigma` is not in any strict leaf.** `sigma and alpha => S+`
   (the program's `the_soundness_decomposes_into_format_soundness_and_the_assembly`) is only the
   conditional implication. The repo instantiation needs `sigma(V_j)`, the program's one `sorry`.
4. **The actual floor makes the statement false.** `the_osculating_floor_format_breaks_clearance_and_so_soundness`
   proves `S+(V_STAY)` fails with `S1.TRUE_ORBIT`. So the child is not merely unassembled; it is
   false for the current composite.

A consumer that imported the 12 leaves and restated the finite model would add no strict
content and would disguise the joins above as composition. That is why none is written.

## Remaining clauses (from m1-extract-t1 section 3)

| Clause | Status | Why it blocks |
| --- | --- | --- |
| D01 `sigma(V_j)` for the repo's three composites | open | the one `sorry`; needs t2 Theorems 1-4 and unshown t2 J6 |
| D02 component-to-verifier split and claimed properties | read join | reading of t1-hypothesis-ledger and b4-x-integration-verifier-ledger |
| D03 osculating floor sound at `H1`; real confined-but-hitting start | read join + math | true statement is its negation; needs validated enclosure |
| D04 `NOHIT(x,d)` is all-time gap floor | definitional read | all-time quantifier is not a finite statement |
| D05 `X` is the disjoint union of `B, P, O` (Chazy partition) | cited source | read through r2-g9-t3-chazy-partition |
| D06 fate table read as `B, P, O` | read join | dynamics reading of the finite table |
| D07 positive-speed escape automatic for `B, O` | read join | physical reading of `liminf` |
| D08 conclusion `S+(V_j)` for the repo's verifiers | open | needs D01, D02, D03 |
| D09 `E(x) < 0` sign decision | external | belongs to the F1 line |
| D11 which floor rows are clearance | read join | reading of the component ledger |
| D12 dovetail needs exactly `S+` | cited source | t2-dovetail-semidecision, read |
| D13 T1 prose clauses on "this exact input" | program property | not a finite implication |

## Needed features

Chemlean features (necessary, not sufficient):

- **program-formula.** A checked way to bind a repo verifier component and its claimed property
  to a model row, so the model identification is a step and not a read join. CHEMLEAN-GAP-MAP
  rates this the T1 `PF` gap; it cannot be skipped if D is ever closed.
- **Parametric, reusable lemmas.** The T1 leaves should expose their set unknowns at module
  level so a consumer can use `theorem.where([...])`; today they are closed over private
  unknowns. This is a convenience, not the blocker.

Mathematical content (the actual blocker):

- **`sigma(V_j)`** for the repo's three composites, or a proof that each accept set is inside
  its claimed true-orbit property, with t2's three textbook steps (Taylor recurrence,
  Picard-Lindeloef, interval arithmetic) discharged and t2 J6 shown.
- **A validated-enclosure floor** replacing `S1.TRUE_ORBIT`, so `A_floor = Q_floor` and the
  osculating counterexample cannot occur.
- **The definitional and partition joins** D04-D07 made machine steps, which needs an all-time
  floor predicate and the Chazy partition, neither of which chemlean has today.

## Joins made by reading, and sources

Hand joins, none checked by a program: J-model (six states abstract exact starts), J-ledger (the
component-to-verifier split), J-t2 (witness formats sound), J-nohit (all-time gap floor),
J-osc (the osculating floor has no bound to the true flow), J-assembly (the kind comes from the
conclusion-asserting property). These are exactly D01-D14 of m1-extract-t1.

| Source | Status |
| --- | --- |
| [t1-hypothesis-ledger](t1-hypothesis-ledger.md) `.md` and `.chem.py` | read |
| [b4-x-integration-verifier-ledger](b4-x-integration-verifier-ledger.md) | read |
| [t2-finite-checkability-of-witnesses](t2-finite-checkability-of-witnesses.md) | header, section 0-1 read; Theorems 1-5 and J6 taken as stated |
| [CORE-c4-t3.md](CORE-c4-t3.md) | read |
| `r2-g9-t3-chazy-partition` | read through another leaf |
| notes 41, 132, 178, 182; Chazy 1922; Herman 1998; GMPS; McGehee; Robinson; Baldoma-Fontich-Martin | **not read**, quoted only; nothing here rests on them |

## No new chemlean rule

No chemlean rule, file or test is added. No K7 integral or wave-integral rule is used; litmas
#122 is unmerged and none is needed here. No existing proof is edited or weakened. No float run
is used; every number cited is an exact fraction or integer stated in the source leaves.

## Checks run

```sh
# canonical program: status and the one sorry
uv run chemlean --sorries three_bodies/leaves/b4-t-termination-soundness-ledger.chem.py

# all 12 strict micro-leaves, fresh
uv run chemlean three_bodies/leaves/m2-g0478.chem.py   # ok (7 theorems)
uv run chemlean three_bodies/leaves/m2-g0936.chem.py   # ok (10 theorems)
uv run chemlean three_bodies/leaves/m2-g1200.chem.py   # ok (14 theorems; resting 8 on assumptions)
uv run chemlean three_bodies/leaves/m2-g1465.chem.py   # ok (10 theorems)
uv run chemlean three_bodies/leaves/m2-g1597.chem.py   # ok (9 theorems)
uv run chemlean three_bodies/leaves/m2-g2110.chem.py   # ok (8 theorems)
uv run chemlean three_bodies/leaves/m2-g2380.chem.py   # ok (10 theorems)
uv run chemlean three_bodies/leaves/m2-g2539.chem.py   # ok (7 theorems; resting 6 on assumptions)
uv run chemlean three_bodies/leaves/m2-g2797.chem.py   # ok (5 theorems)
uv run chemlean three_bodies/leaves/m2-g3686.chem.py   # ok (8 theorems)
uv run chemlean three_bodies/leaves/m2-g3800.chem.py   # ok (6 theorems; resting 2 on assumptions)
uv run chemlean three_bodies/leaves/m2-g3801.chem.py   # ok (9 theorems)

# Ruff and format over the same 12 files
uv run ruff check three_bodies/leaves/m2-g0478.chem.py ... m2-g3801.chem.py   # All checks passed!
uv run ruff format --check ...                                              # 12 files already formatted
```

Recorded exactly:

- `uv run chemlean --sorries` on the canonical program: `not finished (12 theorems; resting 1 on
  sorry)`. The one sorry is
  `the_residual_of_soundness_is_the_witness_format_not_the_seven_true_orbit_classes`, whose text
  names `sigma`, the osculating `S1`, and `status=proved-conditional, strict_closed=false`.
- All 12 strict leaves report `ok`; Ruff and format are clean.
- No new program, so no chemlean or `--sorries` check is owed for one. Only this `.md` is added;
  no existing file is edited. Nothing is committed.

**Nothing here closes T1 or T, and no rational start is decided either way.**
