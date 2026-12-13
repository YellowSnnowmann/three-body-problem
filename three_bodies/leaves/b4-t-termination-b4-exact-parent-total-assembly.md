# b4-t-termination-b4-exact-parent-total-assembly: the total method, assembled

Node T of `LEAF_B.md`, residual ids `t-termination-r1` (the total method), `t-termination-r13`
(coverage of every rational input), `t-termination-r26` (the zero-measure correction). Kind:
cross-node assembly. Program:
`b4-t-termination-b4-exact-parent-total-assembly.chem.py`.

**Status: reduced. `strict_closed = false`.** The mechanical substrate is proved, but only
*conditional on three named inputs*: T1 soundness (`S+`), T3 completeness, and the Chazy
partition `J3`. Completeness is the hard core `c4`; it is **not** shown here and this leaf
does **not** claim that the mechanical lemmas imply T3. The parent T is therefore **not
closed**. This file prevents the mechanical and conditional T1/T2/T3 lemmas from being
misreported as the total method: it states exactly what the method is, proves the composition
that turns sound complete certificates into a decision, and isolates the one open input
(coverage) plus its two smaller companions.

## Joins made by reading, and sources

No program checks the following. The `.chem.py` checks only (i) a finite model of the assembly
composition, (ii) exact arithmetic for the zero-measure correction, and (iii) the grid rank that
leaves a Zariski-dense set uncovered by any proper algebraic set. A finite model is evidence, not
proof.

- **J1.** The statements of `t1-hypothesis-ledger`, `t2-dovetail-semidecision`,
  `t2-finite-checkability-of-witnesses`, `t3-necessary-semidecidability`,
  `r2-g9-t3-coverage-reduction`, `r2-g9-t3-chazy-partition`,
  `r2-g9-t3-rational-points-on-thin-sets`, `t3-negative-energy-zero-measure-exceptional-set`,
  `r2-g9-t3-hardness-or-collapse`, `CORE-c4-t3` are taken as those files state them. Read,
  not re-proved here.
- **J2.** The finite verifier list of Section 3 is read off the T2 witness formats and the
  `LEAF_B.md` T-node rows. This leaf invents no format.
- **J3.** The Chazy partition `X = B ⊔ P ⊔ O` is the hypothesis `J3` of
  `r2-g9-t3-coverage-reduction` and `t3-necessary-semidecidability` (there a named `sorry`).
  Used in Sections 5 and 6.
- **J4.** "Decidable acceptance" means: a terminating exact-arithmetic program returns
  accept/reject on `(x, w)`. This is `t2`'s hand join 1 and Theorem 6.
- **J5.** Textbook recursion theory: a step-bounded universal simulation is total and
  computable; `Sigma_1 = r.e.`; a finite list of programs dovetails. Quoted from memory
  (Rogers, Sipser), no text opened. Nothing rests on their wording.
- **J6.** The 40-row ledger of `t1-hypothesis-ledger` section 5 is **rechecked by reading**
  here (Section 5). Its statuses are that file's readings, not re-derived.

| Source | Read status |
| --- | --- |
| `LEAF_B.md` (tree, D, Q, P, O, T nodes) | read |
| `CONTINUE.md`, `three_bodies/leaves/README.md`, `ROUND2.md` (g9-t3), `B-NONH-AUDIT.md` (group 10) | read |
| `CORE-c4-t3.md` (whole) | read |
| `t3-necessary-semidecidability.md`, `r2-g9-t3-coverage-reduction.md` | read |
| `t2-dovetail-semidecision.md`, `t2-finite-checkability-of-witnesses.md` | read |
| `t1-hypothesis-ledger.md` | read |
| `r2-g9-t3-rational-points-on-thin-sets.md`, `t3-negative-energy-zero-measure-exceptional-set.md` | read |
| `r2-g9-t3-hardness-or-collapse.md`, `r2-g9-t3-chazy-partition.md` | headers and status read |
| `b4-a-admission-total-predicate-assembly.md` (sibling, format) | read |
| Herman, Julliard-Tosel, Pila-Wilkie, Chazy, McGehee, GMPS | **quoted, not read.** Named only; nothing here rests on them |

## 1. The statement

Data. `X ⊆ Q^N` is the promise set: exact rational starts with `E < 0`, `NOHIT(d)` for all
`t >= 0`, and no escape with positive limit speed. `B, P, O` are the bounded, escaping and
remaining classes, by the limsup and liminf of the size (`r2-g9-t3-chazy-partition`).

A **certificate scheme** is a finite list `L = {V_1, ..., V_n}` of decidable relations
`V_j(x, w)` on (start, witness), each tied to a kind `a_j ∈ {B, P, O}`. Write
`Acc_j = { x ∈ Q^N : ∃w V_j(x, w) accepts }`.

- **Sound on X (`S+`)**: for every `j`, `x ∈ X ∩ Acc_j` implies `x` has kind `a_j`.
- **Complete on X for kind k**: every `x ∈ X` of kind `k` lies in `Acc_j` for some `j` with
  `a_j = k`.
- **Total method**: a program `D`, total on `X`, with `D(x) =` the kind of `x` for every
  `x ∈ X`.

`T = T1 ∧ T2 ∧ T3` is the demand: `T1` = soundness `S+` of every accepted pair; `T2` = a finite
witness and a dovetail; `T3` = coverage of every input. The assembly lemma asks: combine
`T1, T2, T3` into one finite verifier list, prove that for every `x ∈ X` exactly one kind has an
accepting witness, that every acceptance implies `S+`, that the checker is total, and that the
dovetail returns the true kind; and close the parent only with no `sorry`, open reduction or
unproved H dependency.

**Answer.** The composition is a theorem (Section 4), its three inputs are named (Section 5),
and one of them — completeness — is the open hard core. So the parent does **not** close. That
is the honest reading; the mechanical lemmas do not imply T3.

## 2. Why the task's phrasing already needs care

Two things the task text states must be separated, or the mechanical work is misread as closure.

1. **"Exactly one of B, P, O has an accepting witness."** This is *not* a consequence of soundness
   alone; it needs the partition `J3` (Section 6). Under `S+` alone a start could in principle be
   accepted by two schemes, and the dovetail would still be *sound* (it returns a true kind) but the
   output would depend on scan order. `t2-dovetail-semidecision` (iv) shows this precisely.
2. **"the checker is total"** has two readings. The *bookkeeping* (one stage ends; the dovetail's
   stage arithmetic) is total and is proved (`t2` sections (i), (iii), Theorem 6). *Termination on
   X* (the dovetail returns) needs completeness: on an `x ∈ X` with no witness it runs for ever.
   The finite model checks the bookkeeping; it does not supply coverage. Conflating the two is the
   exact error this leaf is meant to prevent.

## 3. The finite verifier list

The list is **finite**; the witness set of each machine is countably infinite. One machine per
certificate format, read from `t2-finite-checkability-of-witnesses` section 4 and the `LEAF_B.md`
T-node rows (J2):

| Machine | Format | Kind | Infinite-time part discharged by |
| --- | --- | --- | --- |
| `V_F2` | hit witness, or positive-speed escape witness | F (hit / escape) | finite |
| `V_A, V_S1, V_S2` | start box, family label, floors, next-launch box | B | D1, D3, D4 |
| `V_R, V_M` | closed graph of boxes, one margin for all trips | B | D4 |
| `V_P1` | chain to the crossing tube (certified prefix) | P | D1 |
| `V_P2` | exact equality `Δ = 0` on an invariant variety (Darboux / first integral) | P | D2 |
| `V_P3` | tail barrier `Ω_out` with a rational rate that tends to 0 and a floor | P | D3 |
| `V_O1` | parametric contracting family (rule D4') | O | D4' |
| `V_O2` | peak law along the rule | O | D4' |
| `V_O3` | change-of-pair maps on transitions | O | chain per transition |
| `V_F1, V_F3` | energy sign and zero-energy classification | F | a1 to a4 |

Every machine is total with an explicit operation bound (`t2` Theorem 6), so "accepted within
`s` steps" is a computable predicate and the dovetail needs no step-bounded fallback (J4). The
list is the union of the T1 composite verifiers `V_STAY`, `V_PARTING`, `V_SWINGING` of
`t1-hypothesis-ledger` section 1(a): `V_STAY` runs `A, S1, S2, R, M0, M1, M2`; `V_PARTING` runs
`P1, P2, P3`; `V_SWINGING` runs `O1, O2, O3`.

## 4. The assembly theorem (the mechanical composition)

**Theorem (assembly).** Assume
(H1) the list `L = {V_1, ..., V_n}` is finite and each `V_j` is total with a computable time
bound;
(H2) `S+`: every `V_j` is sound on `X`;
(H3) coverage: `B`, `P`, `O` are each complete on `X` (for each `x ∈ X` of kind `k`, some
`V_j` with `a_j = k` accepts);
(H4) `J3`: `X = B ⊔ P ⊔ O`.

Then the dovetail
`D(x)`: for `s = 1, 2, 3, ...`; for `j <= min(n, s)`; for each witness `w` with `|w| <= s` in
shortlex; run `V_j(x, w)`; return the first accepting `(j, w)` and stop
is total on `X`, returns the true kind of every `x ∈ X`, and for every `x ∈ X` exactly one kind
has an accepting witness.

*Proof.*

*Stage arithmetic (Lemma 1 of `t2-dovetail-semidecision`, restated).* `V_j(x, w)` is found at
stage `s` iff `j <= s`, `|w| <= s` and `t_j(x, w) <= s`. Stage `s` is finitely many step-bounded
runs, so it ends; this uses only (H1) and J5. ∎

*Totality.* Let `x ∈ X`. By (H4) it has a kind `k`. By (H3) some `(j*, w*)` with `a_{j*} = k`
accepts at time `t* = t_{j*}(x, w*) < ∞`. At stage `s* = max(j*, |w*|, t*)` the pair `(j*, w*)`
is tested and accepts, so `D` returns at a stage at most `s* < ∞`. Each of the finitely many
earlier stages ends. So `D` halts. ∎

*Correctness.* Suppose `D` returns `(j, w)`. Then `V_j(x, w)` accepts, so `x ∈ X ∩ Acc_j`; by
(H2) `x` has kind `a_j`. ∎

*Exactly one.* Let `(j, w)` and `(j', w')` both accept on `x ∈ X`. By (H2) `x` has both kinds
`a_j` and `a_{j'}`. By (H4) the kinds are disjoint, so `a_j = a_{j'}`. Hence the kind of the
witness is unique; the *first-found* pair is the one with least scan index among `c(j,w) = s*`,
which is deterministic, but its kind does not depend on scan order. ∎

This is `t3-necessary-semidecidability` Theorem 1, `r2-g9-t3-coverage-reduction` Theorem A, and
`t2-dovetail-semidecision` (i), (ii), (iv), combined into one statement. It is pure recursion
theory and is unconditional **given (H1) to (H4)**. The content of the assembly lemma is exactly
the reduction of `T` to `(H1) ∧ (H2) ∧ (H3) ∧ (H4)`.

## 5. The three inputs, and the 40-row recheck

The composition is proved; the inputs are not.

**(H1) Totality of the checker — proved-conditional.** Each machine in Section 3 halts with an
explicit rational-operation bound (`t2-finite-checkability-of-witnesses` Theorem 6). Conditional
on the three textbook sorries `J2, J3, J4` of that leaf (the Taylor recurrence, Picard-Lindelof,
the interval inclusion theorem). The dovetail bookkeeping is total unconditionally.

**(H2) `S+` soundness — the t1 ledger — open on 20 rows.** The ledger has **40 rows**. I rechecked
it by reading (J6). Columns: promise reading (`S`, the task's statement) and total reading
(`S+`, what `D` needs). Statuses as `t1-hypothesis-ledger` section 5:

| Class | Rows | Open rows (total reading) |
| --- | --- | --- |
| CHK / IMP (decided) | A.DOM, A.ENERGY, A.FAM, A.FLOOR0, S1.LAUNCH, S1.TRIP, S2.LAUNCH_IN | none |
| LEAF (sibling claim) | S1.FLOOR_LEG, S2.JACOBI, S2.FLOOR_FINITE, S2.MARGIN_EXIT, R.NOTES_132_178_182, M0.CONF, M1.PAIR, M2.MARGIN_ACROSS_CHANGES, M2.FROZEN, P1.PAST, O1.TIMES_TO_INFINITY | none |
| CON (contradiction hyp.) | R.NO_LAST_LEG, R.ZERO_SPEED_EINF | none |
| **OPEN — L** | S2.NEXT_LAUNCH, M1.REENTRY_LAUNCH, P1.LAUNCH | 3 |
| **OPEN — K** | M1.MARGIN_COMMON, M1.TRIP, M2.FINITE_CHANGES | 3 |
| **OPEN — Rt** | R.TRIP, R.SPACE_EQUAL_MASS | 2 |
| **OPEN — Z** | M0.RADIUS_ALL_TIME | 1 |
| **OPEN — E** | P2.EQUALITY, P2.EXACT_STATE | 2 |
| **OPEN — W** | O1.ITINERARY, O1.RETURNS, O2.PEAKS_UNBOUNDED, O3.TRANSITIONS | 4 |
| **OPEN — C** (total reading only) | S1.TRUE_ORBIT, S2.FLOOR_TAIL, R.FLOOR_UNIFORM, M0.FLOOR_TAIL, P3.FLOOR_TAIL | 5 |

Counts: 40 rows; **15 open** in the promise reading; **20 open** in the total reading (the 15
plus the 5 clearance rows C). `S(V)` of the task is too weak: `t1-hypothesis-ledger` Lemma 4
exhibits an exact rational start (`Euler`, `E = -5/2`) accepted by an exact sound-per-`S(V)`
verifier `V_BAD` that nevertheless hits. So (H2) needs `S+`, not `S`. This is `t-termination-r1`:
**open**. `L` is `t1`'s class L; `K` and `Rt` meet node H (`M1`), owned elsewhere (Section 7).

**(H3) Coverage — T3 — open, the hard core `c4`.** This is `t-termination-r13`. No complete
scheme is exhibited. By `CORE-c4-t3` (Section 4.2), no rational start outside the Kepler,
homographic and Sitnikov-type strata has a certificate for `B, P` or `O`, and no certified
invariant circle exists anywhere. The precise residual statements, quoted not proved here:

- `H0(M_c)`: no rational start of `X` has an orbit Zariski-dense in its level of all integrals.
  Under reduced Herman on `M_full` and `OC-rel`, `T3-BV` off the special strata is **equivalent**
  to `H0(M_c)` (`CORE-c4-t3` Section 4.1; `c4-t3-s3-l1` Theorem 5). Open.
- `Her(M_full)`: reduced Herman on the level of all integrals. Not the named energy-level
  question; `CORE-c4-t3` Section 4.3(2) says the one does not give the other. Open.
- Existence of a Zariski-dense rational start (`c4-t3-s2-l7`). Not known; `CORE-c4-t3` Section 6
  calls it the single most promising next step. If every lifted-rational start lies in `Z_all`,
  the conditional obstructions are vacuous.
- `L5'`: a rational start of kind `P` on a rational invariant variety of codimension `>= 2` in
  the stable manifold of parabolic infinity (`t2-finite-checkability` section 5.1). Open; under
  `Q_P, Q_T` the P branch accepts nothing for the robust formats.

None of these is proved. (H3) is the one input that blocks closure.

**(H4) `J3` Chazy partition — proved-conditional.** `X = B ⊔ P ⊔ O` by the limsup and liminf of
the size (`r2-g9-t3-chazy-partition`, proved up to two textbook sorries). The count bound
`O ∈ Pi_2` rel `X` needs the two-quantifier escape test (`J2` of `t3-necessary-semidecidability`).

**Summary.** `T = assembly ∧ (H1) ∧ (H2) ∧ (H3) ∧ (H4)`. The assembly is proved; `(H1)` and
`(H4)` are proved-conditional on named textbook sorries; `(H2)` is open on 20 ledger rows;
`(H3)` is the hard core. So `T` is **reduced**, not closed.

## 6. Exactly one kind: the partition is load-bearing

The task asks to prove "exactly one of `B, P, O` has an accepting witness". The assembly theorem
gives this **only** under `J3` (H4). Without it the statement "the dovetail returns the true kind"
is ill-posed (`t2-dovetail-semidecision` (iv), and `r2-g9-t3-coverage-reduction` section 6):

- Without **cover**, a start of `X` with no kind makes the search run for ever; `T3` is not even
  well posed.
- Without **disjointness**, two sound schemes could certify two kinds and the answer would depend
  on scan order; `Proposition C` of `r2-g9-t3-coverage-reduction` fails.

The finite model of the program checks, on 6 points, that complete-and-sound-on-`X` is equivalent
to (dovetail defined and correct) and to (exactly one `Acc_k` meets `X` at each point).

## 7. The H interface

The T-node's only dependence on H is in the ledger: `M1.MARGIN_COMMON` and `M1.TRIP` (class `K`)
have node **H** as one route (`LEAF_B.md`: "H is one route for part of it, owned elsewhere").
This leaf **states the exact interface and leaves the dependency to the H fleet**: the branch
emits the single external obligation `H_invariant_bound` and makes no dynamical conclusion. Node
`T3` coverage is **independent of H** — `CORE-c4-t3` is outside the polar band (the task excludes
`H, H1-H7, H771-H774`). So no correctness step of the assembly rests on an unproved H result;
only the eventual closure of class `K` does, and that is not claimed here.

## 8. The zero-measure correction (`t-termination-r26`)

The `LEAF_B.md` T3 row says: "Exceptional sets of zero measure can contain every rational point."
By `r2-g9-t3-rational-points-on-thin-sets` this is **false as stated**, and must be corrected:

**Correction 1 (open pieces).** Let `U` be a non-empty open subset of the level that contains a
dense set of rational starts. A certificate family is a countable list of boxes `Y` with
non-empty interior intersected with invariant real algebraic `V` (`OC`, the open-condition axiom,
from `t2` Theorem 5). If the exceptional set `X = M \ Acc` has measure zero in `U`, then
`Acc° ∩ U` (the part with `V = M`) is open and dense in `U` (`thin-sets` Theorem B). Hence **the
rationals of `U` cannot all be exceptional**: a closed null set has empty interior, so it misses
a rational dense point of `U` (`thin-sets` Corollary B.1). So the row is false for open pieces.

**Correction 2 (thin pieces need exact certificates).** For a **non-open** piece — a closed
nowhere dense null invariant set `F` — a null exceptional set **can** contain all its rationals,
even a Zariski-dense set of them (`thin-sets` Theorem C, a model with a constant field). Such
rational starts are accepted **only** through an invariant rational variety `V` of codimension
`>= 1` on which the answer is locally constant (`S3'`). A **finite** scheme of *semialgebraic*
certificates cannot cover a Zariski-dense set of rational points of a nowhere dense fate
(`t3-negative-energy-zero-measure-exceptional-set` Theorem C, Corollary D). A *countable* scheme
with a rational parameter can, by moving a hypersurface through the set, which is exactly the
`t2` `L5'` question. So:

> Thin exceptional sets require an **explicit exact certificate** through each rational start
> (`S3'`), and their coverage is open. No measure, dimension or category argument decides it
> (`thin-sets` Theorem C; `r7-soft-exclusion-impossible`, read in part).

The program checks two exact finite instances: (a) an open piece with a finite closed null
exceptional set leaves a rational of the piece unexcepted (Correction 1, finite form); (b) a
nonzero bivariate polynomial of degree `<= 2` cannot vanish on a `4 x 4` grid, so no proper
algebraic set contains the grid (Correction 2's mechanism, `J2` of `thin-sets`).

## 9. The dichotomy

As in the sibling `b4-a-admission-total-predicate-assembly`, `§8`:

> **Dichotomy.** Either (i) the ledger closes (`S+`) and `H0(M_c)` holds, so `T` is a total
> decision procedure on `X`; or (ii) some undecidable set reduces to `B`, `P` or `O` by a
> computable map into `X`, and then **no** total decision procedure exists
> (`r2-g9-t3-hardness-or-collapse`, Theorem A; `t3-necessary-semidecidability`, section 4).

By `t3-necessary-semidecidability` Theorem 1, a total method on `X` exists iff `B, P, O` are
each r.e. relative to `X`; a method forces all three to `Delta_1` rel `X`. Both horns are open:
`CORE-c4-t3` finds neither a complete verifier nor an undecidability reduction to rational starts
(`UM` is not supplied). The program's finite model checks the equivalence
`dovetail total <=> three Sigma_1 rel X` on a small universe.

## 10. What is shown and what is not

**Shown (given H1-H4):** the assembly theorem (Section 4): `D` is total on `X`, returns the true
kind, and exactly one kind has an accepting witness; the prefix "the checker is total" splits into
bookkeeping (proved) and termination-on-`X` (needs H3).

**Proved-conditional:** (H1) totality of each checker (`t2` Theorem 6, on three textbook sorries);
(H4) the Chazy partition (two textbook sorries).

**Open, named, not shown here:** (H2) `S+` on 20 ledger rows; (H3) coverage — `H0(M_c)`,
reduced Herman on `M_full`, existence of a Zariski-dense rational start, and `L5'`; which
dichotomy horn holds.

**No refuted leaf is used as a premise.** The refutations (`S(V)` too weak; dovetail runtime not
witness-length only; the zero-measure sentence false for open sets) are inputs to *why* the
inputs are open, not certificates.

Named `sorry` steps in the program: `T1_soundness_ledger_has_open_rows`,
`T3_coverage_is_open`, `chazy_partition_J3`, `flow_computable_J1`,
`escape_two_quantifier_J2`. The program has no other `sorry`; `--sorries` is reported in
Section 11.

## 11. Checks

```sh
cd -- "<worktree>" && uv run chemlean three_bodies/leaves/b4-t-termination-b4-exact-parent-total-assembly.chem.py
cd -- "<worktree>" && uv run chemlean --sorries three_bodies/leaves/b4-t-termination-b4-exact-parent-total-assembly.chem.py
cd -- "<worktree>" && uv run chemlean --sorries three_bodies/general_theorem.chem.py
```

The exact printed results are recorded in the run log for this leaf. No float is used for any
claim; the finite models and the grid rank are exact `Fraction` arithmetic. `general_theorem.chem.py`
is only run, never edited; its sole `sorry` remains `what_is_left_is_open`. No source outside the
repo was read. Full `ruff`/`pytest` and the second-agent sound check belong to the final judge.
