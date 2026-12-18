# b4-a-admission-assembled-predicate: the node-A predicate, assembled over a1-a7

Node A of [`LEAF_B.md`](../LEAF_B.md), residual **a-admission-r8** ("no leaf assembles a1-a7
with the node leaves; each family test has a different input class; several component tests are
open or refuted"). Program:
[`b4-a-admission-assembled-predicate.totum.py`](b4-a-admission-assembled-predicate.totum.py).

**Status: proved-conditional for the assembled predicate. The coverage conjunct of the lemma is
NOT proved; it is false under the acceptance reading and vacuous under the definedness reading, and
the genuine coverage of `D` is the tree's T3 (OPEN, Section 6, "Remaining gap").** The predicate
`admiss(x)` is assembled as the disjunction of the seven family tests. The four *effective* tests
are shown to be *terms over the exact primitives of a1-a7* (Section 3); the other three are named
open placeholders, because their leaves prove the underlying question is not decided by these
primitives. Given the component statements (J1) the file proves: the reconciliation is one total map
that commutes with the primitives; the disjunction is total and single-valued over every verdict
assignment; each branch emits exactly its downstream node's hypotheses; and the procedure is *total
on D* (the definedness reading of coverage). **The lemma's other coverage reading, "every `x in D` is
accepted by some branch", is FALSE** and is refuted in Section 6 by an argument about the accept-sets
themselves, not by a feature model.

This file **supersedes** the previous attempt of the same stem (a 108-cell feature model), the
earlier [`b4-a-admission-total-predicate-assembly`](b4-a-admission-total-predicate-assembly.md),
and the assembly section of
[`b4-a-admission-cross-interface-closure`](b4-a-admission-cross-interface-closure.md). It edits
none. The correction to the previous attempt is Section 0. `strict_closed = false`.

## 0. The correction: what the previous attempt got wrong

The previous attempt modelled `D` as an arbitrary product `(energy, dyn, chazy, cls)` of features
and *defined* its accept predicate with a clause `dyn == "nohit"`. From that clause it concluded
that the **hit / positive-speed escape** starts and the **O** class lie outside the seven families.
That clause is not a hypothesis of any family test. Reading the leaves (J1):

- The **Kepler-table branch** ([`kepler-total-table`](b4-a-admission-kepler-total-table.md)) is a
  *total* decider: it computes the exact start table for **every** start (its degenerate branches
  `Y = 0`, `h2 = 0`, `eps = 0` return "no far body" or "no value", not a rejection), so a hit or a
  positive-speed-escape start is still inside its domain and is decided by the table's other
  fields. The previous model's `dyn == "nohit"` clause is not in the leaf. F2 is a tree branch
  reached *after* admission, not a family node A tests.
- The **O** class is likewise a tree branch (node O, decided by O1-O3), not one of the seven
  families. Saying it is "outside the seven" is true but says nothing about the seven *tests*, and
  the previous attempt's witnesses `(neg, hit, B, dec)` and `(neg, nohit, O, dec)` are artefacts of
  the feature product (`dyn == "nohit"`), not lemmas about the leaves.

So the previous "refutation by example" does not establish what it claims. Section 6 replaces it
with a proof about the accept-sets that needs no model.

## Joins made by reading, and sources

No program checks the following. The `.totum.py` checks the finite bookkeeping of Sections 2 to 5
and the sample evidence of Section 6 (evidence, not proof of the prose).

- **J1 (component statements and their term tables).** The seven family leaves are taken as their
  files state them; none is re-proved. Read this repair round: the statements and the decidability
  status of kepler-total-table, effective-gmps-rational-membership (it states no decision procedure
  from the published theorems), rational-thin-floored-points (P(x0) is Pi-1),
  tight-invariant-admission (kind (V) is an exact finite test), launch-chain-grazing,
  tail-spin-boundary (NB is Pi-1), central-start-classification. The earlier round of this file
  recorded reading them in full. The program's `TERM_OF` and `EMITS` tables are read from them.
- **J2 (a1-a7, with their own corrections).** a3's eight monomials are a spanning set, a basis only
  at rank 3 (the d-form is used); a2 accepts `Fraction` only; a5 puts `v*` in the P2 decider, not
  the table; a6's Tarski-Seidenberg is unread; a7's reading (a) is false. These are the component
  leaves' *own* corrections, inherited here, not new claims.
- **J3 (Chazy partition).** `X = B ⊔ P ⊔ O` (`LEAF_B.md` node Q; a `sorry` in the O/T leaves). Used
  only to name the fate classes the seven families do not admit.
- **J4 (accept-condition).** The accept-condition of each family is its named membership set (the
  Kepler-critical locus `{v = v*}`, the launch set `{rho = 0, mu >= u}`, the central-configuration
  equations, the (V)-variety of `K`). This is J1. Section 6 separates the two readings it admits.
- **J-an (analytic facts).** A real-analytic function on the start manifold that is not identically
  zero has a zero set with empty interior (identity theorem); this covers the algebraic residuals
  `rho`, `moulton` and the (V)-variety. The critical-speed locus `{Rdot = v*}` is thin by the P2
  core (`CORE-c3-p2`), not by the identity theorem. Also: a finite union of closed sets with empty
  interior has empty interior. Elementary; used only in Section 6.

| Source | Read status |
| --- | --- |
| `LEAF_B.md` (nodes A, D, F, Q, B, S1, S2, R, M0-M2, P, O, T) | read |
| `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md`, `B-NONH-AUDIT.md` section 2, `leaves/ROUND3.md` | read |
| the seven family leaves named in J1; the a1-a7 leaves | statements and decidability status read this round; the earlier round recorded full reads |
| `CORE-c3-p2.md` (the P2 thinness used in §6b) | read (headline); the kepler-total-table leaf read it in full |
| `b4-a-admission-total-predicate-assembly`, `b4-a-admission-cross-interface-closure` (superseded here) | read |
| GMPS (2207.14351), Chazy, McGehee, Herman, Pila-Wilkie, Fenichel, Tarski-Seidenberg | **quoted by the leaves, not read here.** Each is a named `sorry` in its leaf |

No float run is used; the program is exact (`Q` arithmetic and `sorry`).

## 1. Data and the statement

**Data.** An exact start `x = (m_1, m_2, m_3, G, r_1, r_2, r_3, v_1, v_2, v_3)`, all coordinates in
`Q`, `m_i > 0`, `G > 0`, positions pairwise distinct, a hit distance `d > 0` in `Q`, and the
centre-of-mass energy `E(x)` with the family's extra datum `W(x)` given by rational brackets
(refined on demand). The canonical object of `x` is the tuple of tower elements
`(E, crit, rho, mu_u, moulton)` and the flags `(k_atoms, f3_open)` that the leaves supply (§3).

**Theorem A (assembly).** There is one predicate
`admiss(x) = acc_Kep ∨ acc_GMPS ∨ acc_Floored ∨ acc_K ∨ acc_S1 ∨ acc_Tail ∨ acc_F3` whose
disjuncts are the seven family tests. Four of them (Kepler, K, S1, F3) are terms over the a1-a7
primitives (Section 3, checked); the other three are named open placeholders, because their leaves
prove the underlying question is not decided by these primitives. The predicate is total and
single-valued, forwards each positive branch to its downstream node, and emits exactly that node's
hypotheses (Sections 3-5). This is the exact form of the assembly: complete for the four effective
families, open for the three the leaves leave open.

**Theorem B (definedness coverage).** For every `x in D` the procedure returns a verdict in
`{accept, reject, open}` (Section 6a).

**Theorem C (acceptance coverage is false).** `D` is not contained in the union of the seven
accept-sets (Section 6b).

## 2. The a1-a7 primitives

The engine is four exact routines. Each is total and terminates on every input (the program
implements them; a1-a4 are the leaves' proofs of the underlying arithmetic).

| Primitive | Leaf | What it decides |
| --- | --- | --- |
| `field_reduce` (a3, `merge`) | a3 | send a polynomial in inverse pair distances to the d-form: a list of `(coeff, squarefree rad)`, equal radicals merged |
| `sign_zero` (a1+a2+a4) | a1, a2, a4 | the exact sign `-1/0/+1` of a tower element; a1 gives zero iff the merge is empty, a2's stop test separates a nonzero value, a4 carries it up the tower |
| `bracket_sign` (a2) | a2 | a sound rational bracket; equals the sign where it decides and returns `None` when the bracket straddles `0` (at `0`, and at any nonzero element small relative to `2^{-bits}`) |
| `qe_decide` (a6) | a6 | membership in a polynomial formula over `Q`, by quantifier elimination (Tarski-Seidenberg, a named `sorry`) |

**Why each terminates.** `merge` is a finite fold. `sign_zero` returns `0` on the empty merge and
otherwise loops with the a2 stop test; a1 (radical independence) says a nonempty merge is *nonzero*,
so the test's bracket separates it from `0`; the loop bound `b <= 256` is never reached on a
well-formed element. `bracket_sign` is one pass. `qe_decide` is a6's algorithm. The textbook `sorry`
of a1 sits under `sign_zero`; it does not change termination.

**a2's stop test is sound (grid check).** For every bracket `[lo, hi]` with `-8 <= lo <= hi <= 8`,
if `decided_sign(lo, hi)` is not `None` it is the true sign of every `v` with `lo <= v <= hi`
(`the_bracket_never_lies_on_the_grid`).

## 3. The seven tests: four terms, three named open placeholders

r8's second finding is that the family tests "diverge": each reads a different input class. Where the
question is decided at all, they do not diverge as *computations*: the four effective tests are terms
over the primitives (program:
`the_effective_family_tests_are_terms_and_the_open_ones_are_named_placeholders`). The check is not
the old table-only test: each effective test is run over `BRANCH_BATTERY`, a list of starts that
reaches every return branch, while the primitives record their own calls; the record must equal the
test's declared row exactly, and the rows together use all four primitives. So the program checks
that the *implemented* test is composed of exactly those primitives. The row itself — that the leaf's
test is this term — is read from the family leaf (J1).

The remaining three disjuncts are **not** terms over a1-a7, and the program proves the implemented
placeholders call no primitive. This is not a gap that an assembly can close: the leaves prove that
the underlying question is not decided by these primitives.
- GMPS X: the gmps leaf proves no decision procedure from the published GMPS theorems, and names the
  missing effective `Theta*`; there is no term to write.
- Floored `P(x0)`: the floored leaf proves `P(x0)` is `Pi-1`; it is not a semialgebraic membership.
- Tail `NB(d,S1)`: the tail leaf proves `NB` is `Pi-1` and semi-decidable, not decidable.

So the assembly is complete for the four effective families and explicitly open, not silently a
term, for the other three. For K, `k_atoms` is the per-start flag the tight-invariant leaf supplies
(J1); the assembly's K term is the a6 projection of that kind-(V) atom, so its row is `qe_decide`
alone. The leaf's internal exact evaluation of the (V) polynomials is not re-run here, and is part of
the J1 read.

| Disjunct | Native class | Term over the primitives | Accepts when | Forwards |
| --- | --- | --- | --- | --- |
| `acc_Kep` | algebraic | `field_reduce`, `sign_zero` | `crit = 0` (the critical locus `v = v*`) | F1 |
| `acc_GMPS` | rational | none: named open placeholder | never as implemented; no decision procedure known | M1 |
| `acc_Floored` | semialgebraic | none: `P(x0)` is `Pi-1` | never as implemented; the statement is undecided | S2, M0 |
| `acc_K` | semialgebraic | `qe_decide(K_V)` | kind (V) variety membership holds; other kinds open | T1 |
| `acc_S1` | algebraic | `field_reduce`, `sign_zero`, `bracket_sign` | `rho = 0` and `mu >= u`; the grazing band is where the bracket is silent | S1 |
| `acc_Tail` | semialgebraic | none: `NB` is `Pi-1` | never as implemented; semi-decidable only | S2, M0 |
| `acc_F3` | algebraic | `field_reduce`, `sign_zero` | the Moulton quintic vanishes (Euler homothetic) | F3 |

The native classes stay distinct (`NATIVE`): `rational`, `algebraic`, `semialgebraic`.

**The reconciliation is a homomorphism.** Each native class injects into one canonical class —
`rational ↦ tower`, `algebraic ↦ tower`, `semialgebraic ↦ tree`. It is not just a map of *classes*
but of *computations*: a rational test computed in `Q` agrees with the same test computed on the
tower image, and `sqrt(2) - sqrt(2) + 1` reduces (a3, `merge`) to the rational `1`
(`the_reconciliation_commutes_with_the_primitives_on_a_sample`). So no test needs data outside the
canonical object, and the three input classes coexist in one procedure.

The data `E`, `W` are read as tower elements with rational brackets: `sign_zero` decides the exact
algebraic value (a1-a4), and `bracket_sign` is a sound fallback that returns `None` only when the bracket straddles `0` (a2). This is
exactly a2's parts 3 and 4 and a1's zero test.

## 4. `admiss`: total, terminating, single-valued

**Definition.** `admiss(x) = ∨_i acc_i(x)`, with the convention that a disjunct whose test is open
on `x` counts as not-accept and whose value is outside its native class counts as reject. `route(x)`
is the first downstream node of the first accepting family in the canonical order of Section 3 (a
family such as Floored or Tail feeds a second downstream node later; both are listed in Section 5).

**Theorem 4.1.** Every assignment of the seven verdicts yields one boolean `admiss` value and at
most one forwarded node (`the_disjunction_is_total_and_single_valued_over_all_verdicts`, over all
`3^7` assignments). `admiss` is true on exactly the union of the seven accept-sets — no eighth test
is consulted (`the_positive_branch_is_exactly_the_union_of_the_seven_accept_sets`).

**Termination.** Each disjunct is a finite term over the four primitives (§2), each primitive
terminates, and a disjunct that is open returns `open` at once rather than running. So `admiss`
terminates on every start. The open verdicts are the declared *absence* of an effective test, not a
search that runs.

## 5. Forwarding soundness

**Theorem 5.1.** For every family `f`, the emitted hypothesis set equals the downstream node's set,
and each is non-empty; the forwarded node is one of the D-tree nodes
(`each_branch_emits_exactly_its_downstream_hypotheses`). The emitted set (`EMITS`) and the downstream
row (`DOWNSTREAM_HYP`) are two separately written literals, both read from the family leaves and node
rows (J1); the theorem now compares them, instead of the previous `DOWNSTREAM_HYP = dict(EMITS)`,
whose comparison was a tautology. It also checks the seven sets are distinct and hold 24 names in
all. The set is *the right* set by J1: read from the source leaf and the node row, not invented.
This is the exact bookkeeping of "each branch's hypotheses are exactly the downstream node's",
relative to J1.

| Family | Emitted = read by | Node |
| --- | --- | --- |
| Kepler | `E_sign`, `apsides`, `Rdot`, `vstar_call` | F1 |
| GMPS | `X_membership`, `uniform_control_U`, `symbol_size_LS`, `conjugacy_J5` | M1 |
| Floored | `P_x0`, `H0_Mc`, `class_K_cert` | S2, M0 |
| K | `admission_datum`, `boundary_invariance`, `least_return_time`, `tail_clause` | T1 |
| S1 | `A_u_nonempty`, `theta_R_sign`, `grazing_equality` | S1 |
| Tail | `NB_floor`, `spin_floor_sigma0`, `statement_P` | S2, M0 |
| F3 | `central_config_class`, `euler_rational_root`, `cp_stable_manifold` | F3 |

## 6. Coverage: the two readings, both settled

The lemma asks to "prove the branch union covers every case of `D`". The phrase has two readings,
and they do not agree. Both are settled.

### 6a. Definedness coverage: PROVED

For every `x in D`, `admiss(x)` returns one verdict per family in `{accept, reject, open}`
(`the_procedure_is_total_on_D_definitions_reading`). This follows from Section 4: the procedure is
total on *all* starts, so in particular on `D = {E <= 0}`. In this sense the seven branches cover
`D`: no start falls outside the procedure, because the Kepler-table branch alone is a total decider.

### 6b. Acceptance coverage: REFUTED, with proof

The stronger reading — every `x in D` is *accepted* by some branch — is false. Take accept to mean
membership in the named family (J4). The accept-set of each branch is a *proper* subset of the
start space:

1. `acc_Kep = {crit = 0}`, the critical-speed locus `{Rdot = v*}`. It is an equality set; its
   empty interior is the thinness the P2 core already uses (`CORE-c3-p2`: no interval test accepts
   a P2 start, `Sigma` has empty interior). In the model the residual `crit` is checked to take the
   value `0` (KEPLER_CRITICAL) and a nonzero value (GENERIC)
   (`each_family_accept_set_is_a_proper_subset_its_defining_function_is_not_identically_zero`).
2. `acc_S1 = {rho = 0, mu >= u} ⊆ {rho = 0}`, and `rho` is an algebraic function not identically
   zero (checked): by the identity theorem its zero set has empty interior.
3. `acc_F3 =` the central-configuration equations, a proper algebraic set: empty interior.
4. `acc_K =` the (V)-variety, a proper algebraic set: empty interior.
5. `acc_GMPS = acc_Floored = acc_Tail = ∅`: as *procedures* they return `open`, never `accept`.

**Lemma (finite unions lose interior).** If `A, B` are closed with empty interior then so is
`A ∪ B`: if `U` open non-empty were contained in `A ∪ B`, then `U \ A` is open (A closed) and
non-empty (else `U ⊆ A`, contradicting empty interior), hence a non-empty open subset of `B`,
contradicting empty interior. By induction the union of the seven accept-sets has empty interior.

**`D` has interior.** Fix masses and positions and vary one velocity over a small interval on which
`E < 0`; that is a non-empty open set of starts in `D`. A set with empty interior cannot contain it.
Hence the union of the seven accept-sets is a **proper** subset of `D`. Concretely, the model's start
GENERIC is checked to lie in `D` and to be rejected or open on all seven branches
(`the_generic_start_is_in_D_and_accepted_by_no_branch`), while KEPLER_CRITICAL is accepted and
forwarded to F1 (`the_kepler_critical_start_is_accepted_and_forwarded`).

**The precise obstruction.** Acceptance coverage fails for a structural reason, independent of the
earlier feature model: the four non-empty accept-sets are proper algebraic sets (level sets
`{crit = 0}`, `{rho = 0}`, `{moulton = 0}`, and the (V)-variety), the other three are empty as
procedures because no decision procedure is known for them (three of the five opens: GMPS, Floored,
Tail), so the union of the seven as currently *implemented* is not all of `D`. Whether resolving
those three opens could restore coverage is not shown here and is not claimed; if it could, the
refutation above would no longer apply. The true replacement of the lemma's headline is:

> `admiss` is a total, terminating, sound admission decider for the seven named families; and `D`
> is **not** covered by their accept-sets. Coverage of `D` by *admission* families would require
> either (i) a family whose accept-set has interior — which the named memberships do not provide —
> or (ii) treating the Kepler table's *definedness* as an accept, in which case every start is
> "admitted" to F1 and the other six branches are redundant. The genuine coverage of `D` by
> *certificates* is the tree's T3 (t-termination, hard core c4, OPEN), which is not node A's
> obligation: node A's row says decide membership "with its actual hypotheses" and "does not prove
> a suitable set exists".

Under the definedness reading of `acc_Kep` (accept iff the table is defined), reading 6b collapses
to 6a: the claim "the seven cover `D`" is then vacuously true and carries no information. So the
phrase is ill-posed until `acc_Kep`'s accept-condition is fixed; both fixings are settled here.

**Remaining gap, stated exactly.** The lemma's conjunct "prove the branch union covers every case of
`D`" is **not proved**, and this leaf does not close it. Read as acceptance, it is false (6b); read as
definedness, it is true but vacuous (6a), because the Kepler table is a total decider on all starts.
There is no third reading in which the seven named *admission families* are known to cover `D`: that
is the tree's T3 (node `T`, "coverage of every remaining rational input", hard core c4), which is
OPEN and is not node A's obligation — node A only decides membership in a specified family
(`LEAF_B.md`, node A row, read). The leaf therefore remains proved-conditional with an open
reduction on coverage; it is not, and cannot honestly be made, `strict_closed`.

## 7. The open and refuted disjuncts, named

**Open (five, each a named `sorry` in the program, `the_open_disjuncts_are_named`).**

- **GMPS effective `Theta*`.** The first non-effective constant is `C(i, j)` of GMPS Prop 4.2; the
  uniform control `U`, the symbol size `LS` and the conjugacy `J5` are open (gmps leaf 2-3).
- **Floored `P(x0)` and `H0(M_c)`.** The explicit off-family rational start is a `Pi-1` statement,
  and the Zariski-dense exceptional analogue is open (floored leaf, Theorems 1 and 4).
- **F3 non-homothetic CP.** A rational point of `W^s(N) \ {N}`, or a proof none exists
  (central-start leaf, section 6).
- **K transcendental boundary H-bd.** A rational start on a KAM torus / invariant graph / stable
  manifold (tight-invariant leaf, section 10).
- **Tail spin floor.** `NB(d, S1)` and the all-time spin floor `sigma_0` (tail leaf, statement P).
  Since 2026-12-18 this is no copy: it calls the leaves that own it (join J6 of the program),
  `NB_the_floor_on_the_compact_tail` of
  [`b4-s2-tail-b4-analytic-total-s2-and-parent-assembly`](b4-s2-tail-b4-analytic-total-s2-and-parent-assembly.md)
  (all gaps `>= d` and `R <= S1` for `t >= t0`), `the_open_core` of
  [`m0-tail-spin-floor`](m0-tail-spin-floor.md) (a floor from exact data for the close pair's
  spin at every near-encounter on `[t0, infinity)`), and statement P of the same b4-s2 leaf
  (`the_pivot_P_decides_the_rational_kind_O_question`). The tail leaf's section 1 defines
  `sigma_0` as that M0 floor and its section 7 reduces the deciding to statement P; the Tail
  branch emits all three (Section 5), so the call covers the disjunct on either reading.

**Inherited component `sorry`s (one theorem, `the_component_stack_sorries_are_inherited_not_hidden`):**
a1 (radical independence), a4 (the tower induction), a6 (Tarski-Seidenberg), and the `v*` call
(a5/kepler-total-table). Each is owned by its own leaf; none is hidden. Since 2026-12-17 the
first three are no copies: the theorem calls a1's `sqrt_independence`, a4's
`the_decision_is_correct_for_every_tower` and a6's `tarski_seidenberg` (join J5 of the program:
each states the step it replaces), so `--sorries` lists their sorries at their own places. Since
2026-12-18 the `v*` call is a call too: a5's `the_critical_speed_is_not_in_the_table` (join J6:
`v*` is a limit of the flow, so it is P2's comparison and not a table entry, which is J2's a5
correction).

**Refuted raw statements, excluded as premises** (corrected forms used,
`the_refuted_raw_statements_are_excluded`): `s1` `d <= 2a` (true: `d <= a`); the re-entry loss
`S^-2` (true: `S^-3/2`); "one fixed order decides every launch" (true: three-valued test); "the
eight monomials are a basis" (true: a spanning set, basis only at rank 3); a7's reading (a) (false);
and the previous attempt's "the accept predicate excludes hit/escape" (false: the Kepler table is
total).

## 8. What is shown and what is not

**Shown, given J1-J4:** the class reconciliation is a homomorphism (Section 3); each of the four
effective tests calls exactly its declared primitives over a branch-covering battery, and the three
open tests call none and return `open` (Section 3); the disjunction is total and single-valued
(Theorem 4.1); the forwarding table (Theorem 5.1), compared against an independently written
downstream row; definedness coverage (6a) and the refutation of acceptance coverage (6b).

**Not shown:** three of the seven disjuncts are not terms over a1-a7 and are named open placeholders
(GMPS has no decision procedure from the published theorems; Floored `P(x0)` is `Pi-1`; Tail `NB` is
`Pi-1`), so the "assemble all seven as terms" reading of r8 is only met for the four effective
families; the lemma's literal coverage conjunct of `D` by the seven admission families (Section 6,
"Remaining gap": false under acceptance, vacuous under definedness); the five open disjuncts and the
four inherited component `sorry`s (since 2026-12-18 the Tail disjunct and a5* call their owners); the identity theorem and the union-of-interiors facts of Section 6
are hand joins (J-an), not machine-checked; every component lemma of the seven leaves that is itself
conditional or open; a6's family-form hypothesis (whether a proposed certificate *has* the form
"exists c. phi(x, c)" is a6's own gap). The term check is over `BRANCH_BATTERY`, which reaches every
return branch of the implemented tests but does not run the leaves' own programs.

## 9. Checks

```sh
uv run totum three_bodies/leaves/b4-a-admission-assembled-predicate.totum.py
uv run totum --sorries three_bodies/leaves/b4-a-admission-assembled-predicate.totum.py
```

Results, recorded exactly:

- `uv run totum ...` → exit 0, `not finished (15 theorems; resting 2 on sorry)`, no false claim.
  It prints `D starts sampled: 2`; `KEPLER_CRITICAL: {... 'Kepler': 'accept' ...} route F1`;
  `GENERIC: {... all reject/open ...} in D: True route None`;
  `coverage: definedness holds True | acceptance fails True`.
- `--sorries` → the five open disjuncts of Section 7 plus the four inherited component `sorry`s.
  Since 2026-12-18 (totum 0.6.0, 167 s, most of it loading node F2's leaf through b4-s2):
  `not finished (15 theorems; resting 2 on sorry)`, with
  four places of its own (GMPS, Floored, F3, K) and, at their owners, a1:95, a4:233, a5:287,
  a6:69, b4-s2-tail-b4-analytic-total-s2-and-parent-assembly (its NB floor and statement P)
  and m0-tail-spin-floor's `the_open_core`.
- `uv run ruff check` and `uv run ruff format --check`: clean.

No float run is used. No file outside the two owned files was edited; the superseded r8 leaves are
superseded, not modified. `--sorries three_bodies/general_theorem.totum.py` was not run: nothing
there changed. **No node closes. `strict_closed = false`.**
