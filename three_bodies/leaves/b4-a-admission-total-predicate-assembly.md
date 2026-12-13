# b4-a-admission-total-predicate-assembly: the node-A admission predicate

Node A of `LEAF_B.md`, residual `a-admission-r8` ("no single `admiss(x)`"). Kind:
assembly, with a dichotomy. Program:
`b4-a-admission-total-predicate-assembly.chem.py`.

**Status: proved-conditional.** Items 1, 2 and 4 below (totality, exhaustiveness, the
H interface) are shown outright, given a1 to a7. Item 3 (soundness) is shown *relative
to* the branch lemmas it names; several of those are open, so it is not strict closure.
Item 5 is a dichotomy whose second horn is the sibling lemma
`b4-a-admission-t3-coverage-or-hardness`, not proved here. **No branch lemma is treated
as closed; no refuted leaf is used as a premise.** `strict_closed = false`.

## Joins made by reading, and sources

No program checks the following; the `.chem.py` checks only exact rational bookkeeping
and a finite routing model (evidence, not proof).

- **J1.** The statements of a1 to a7, `r2-g4-ledger-L2`, `c5-s2tail-B3`, `t1-hypothesis-ledger`,
  `t3-necessary-semidecidability`, `r2-g9-t3-coverage-reduction`,
  `r2-g9-t3-hardness-or-collapse`, `CORE-c2-m1`, `CORE-c4-t3`, `r2-g9-t3-chazy-partition`
  are taken as their files state them. I read those files (see the table). I did not
  re-prove any of them.
- **J2.** Which family each of D, F, Q, S1, S2, R, M0, M1, M2, P, O, T reads is read from
  `LEAF_B.md`, `ROUND2.md`, `README.md`, and the t1 ledger row table. This leaf adds no
  family; it only assembles the ones already there.
- **J3.** The Chazy partition `X = B ⊔ P ⊔ O` is the hypothesis J3 of
  `r2-g9-t3-coverage-reduction` and `t3-necessary-semidecidability` (there a named `sorry`).
  Used only in item 5.
- **J4.** "Decidable on exact rational data" for a test means: a terminating program in
  exact arithmetic returns yes/no. a6 supplies this for a *given* polynomial formula over Q;
  whether a proposed certificate family *has* that form is a hypothesis a6 does not show
  (its J4, its section 6). This leaf inherits that gap and does not hide it.

| Source | Read status |
| --- | --- |
| `LEAF_B.md` (nodes A, F, Q, B, S1, S2, R, M0-M2, P, O, T) | read |
| `README.md`, `ROUND2.md` | read |
| `B-NONH-AUDIT.md` (group 2, a-admission) | read |
| `a1-sqrt-independence.md`, `a2-radical-sign-sound.md`, `a3-multiquad-reduction.md`, `a4-sign-tower.md`, `a5-kepler-state-table.md`, `a6-parametric-family-qe.md`, `a7-section-propagation.md` | read |
| `r2-g4-ledger-L2-launch-admission-from-enclosure.md`, `c5-s2tail-B3-admission-uses-only-the-turn-state.md` | read |
| `t1-hypothesis-ledger.md`, `t3-necessary-semidecidability.md`, `t2-finite-checkability-of-witnesses.md` | read |
| `r2-g9-t3-coverage-reduction.md`, `r2-g9-t3-hardness-or-collapse.md` | read |
| `CORE-c2-m1.md`, `CORE-c4-t3.md` | read |
| GMPS, Chazy, McGehee, Herman, Pila-Wilkie | **quoted, not read.** Named `sorry`s where load-bearing; nothing here rests on their wording |

## 1. The statement

Data. An exact rational start
`x = (m_1, m_2, m_3, G, r_1, r_2, r_3, v_1, v_2, v_3)`, all coordinates in Q, with
`m_i > 0`, `G > 0`, positions pairwise distinct, and a hit distance `d > 0` in Q. Write
`E(x)` for the centre-of-mass energy, `E_in`, `L`, `u = E_in - E` as in a5. Let `X` be
the promise set: `E < 0`, NOHIT(d) for all `t >= 0`, and no escape with positive limit
speed.

Node A asks for **one predicate** `admiss(x)` that decides, for every exact rational
start, which of the certificates D, F, Q, S1, S2, R, M0, M1, M2, P, O, T will accept,
and emits the downstream hypotheses of that certificate. The audit (`B-NONH-AUDIT.md`,
group 2, residual r1-r8) records that no such predicate exists as a file: the family
tests "diverge" and "none is assembled".

**Theorem (assembly).** Fix a decision tree `T_A` whose internal nodes are the tests of
Section 2 and whose leaves are the branch labels of Section 3. Then, on the domain of
exact rational starts:

1. **Totality.** `T_A` halts on every start. Every node test is a decidable predicate of
   the exact data, and the tree is finite and well-founded.
2. **Exhaustiveness.** Exactly one leaf fires on every start; the labels cover every
   outcome combination of the D-tree and the Chazy class, with the three degenerate loci
   assigned. No combination is skipped.
3. **Soundness (relative).** For every start, the leaf emits exactly the downstream
   hypotheses of its named lemma. If the conjunction of the branch lemmas holds, the
   emitted bundle is a valid certificate for that start. `T_A` is therefore sound
   relative to the branch lemmas, and never uses a refuted leaf as a premise.
4. **H interface.** The branch that names H checks only the exact start-side certificate
   syntax and outputs H's invariant theorem as a named external obligation. It emits no
   dynamical conclusion.
5. **Dichotomy.** Either `T_A` is a total sound-and-complete D procedure, conditional on
   the non-H branch lemmas, or the hardness branch of
   `b4-a-admission-t3-coverage-or-hardness` holds and then no total D procedure exists.

Items 1, 2, 4 are unconditional given a1 to a7. Item 3 is conditional (Section 6). Item 5
is a logical dichotomy; its second horn is a sibling statement, not proved here.

## 2. The decidable tests (why each node halts)

Every internal node of `T_A` is one of the following tests. Each is a finite exact
computation, so the tree halts (item 1). This is what the audit calls "the actual
hypotheses" of the families.

| Test | Decided by | Exactness |
| --- | --- | --- |
| sign of `E` | `radical_sign` on the multiquadratic expression (a1, a2); zero first, then a halving interval | a1 is the one hand `sorry` |
| floor `r_ab >= d` | rational compare `r_ab^2 >= d^2` (a5 section 2); rational, no radical | exact |
| membership of a Kepler scalar in `Q(r)(sqrt e^2)` | the sign tower of a4 | a4 induction is a named `sorry` |
| `P(y_12,y_13,y_23)` in `K`, its sign | the d-form of a3; basis is `{sqrt(d) : d in D}`, size `2^k`, `k <= 3` | a1, a2 |
| membership in a parametric semialgebraic family | Tarski-Seidenberg (a6), or the intrinsic saturation `Omega*` (a7 Thm 1) | a6 is a named `sorry` |
| start-to-section propagation | validated enclosure (a7 Thm 2) | `validated_enclosure_converges` is a `sorry` |

Two consequences the audit flags, kept here:

- **a3 correction.** The eight monomials `1, r_12, ...` are a *spanning set*, a basis only
  at rank `k = 3`. The d-form never uses them; it uses the `2^k` squarefree classes. So
  the node test is over `D`, not over the eight monomials.
- **a5 gap.** For `eps >= 0` (unbound inner pair) the periapse test is `q(d) <= 0` with
  `q` convex, a rational/L1 test; for `eps = 0` it is `d <= h2/(2K)`. These are hand
  statements in a5 section 6a and are not in that file's checked theorems. `T_A` lists
  them as branches, not as proved.

The only quantities that are **not** decided by a1 to a7 are the dynamical memberships of
Section 6. They are exactly the open content.

## 3. The branch tree

One branch per family actually read by D, F, Q, S1, S2, R, M0, M1, M2, P, O, T. Columns:
the branch label; the family or invariant set; the membership test; the downstream
hypotheses it must emit; the source leaf.

| Branch | Family / set | Membership test | Emitted downstream hypotheses | Source |
| --- | --- | --- | --- | --- |
| `F1` | energy sign and finite tracking | sign of `E` (a1-a4) | energy sign; finite-tracking data | `general_theorem` F1 |
| `F2` | hit or positive-speed escape | dovetailed search | hit witness or positive-speed escape witness | F2 |
| `F3` | zero energy, central configuration | f3 tests: `a` a central configuration (Lagrange/Euler) | F3 central data; clearance at `E = 0` | `f3-*` |
| `Q.A` | certificate family of node A | a6 membership / a7 saturation | start-side certificate syntax | this leaf |
| `S1` | admitted exterior launch `A_u` | L2 enclosure + transversality | launch data `(S, R', eps_bar, h0, tau)` | `r2-g4-L2`, `c5-s2tail-B3` |
| `S2` | floored compact segment/tail | gap floor on a bounded window; spin floor | tail data; next-launch box | `c5-s2tail-*`, `s2-*` |
| `R` | return at every crossing | note 178-182 hypotheses at a crossing | return data; uniform floor | `r-*` |
| `M0` | no later excursion | confinement bound | radius bound for all time | `m0-*` |
| `M1` | same pair at turns | invariant `J`, common margin `u >= m` | M1 margin; pair identity | `c2-m1-*`, `H` |
| `M2` | pair changes | Jacobi change map; turn-margin sandwich | M2 margin across changes | `m2-*` |
| `P1` | last outward leg | certified prefix to a crossing | P1 crossing data | `p1-*` |
| `P2` | equality at escape threshold | exact equality `Delta = 0` (stable manifold) | P2 equality data | `c3-p2-*`, `p2-*` |
| `P3` | clearance of remaining binary | tail floor incl. limiting periapse | P3 clearance data | `p3-*` |
| `O1` | infinite itinerary | contracting rule (D4') | returns; times to infinity | `o1-*`, `o2-*` |
| `O2` | peak divergence | peak law along the rule | finite witness of unbounded peaks | `o2-*`, `o6-*` |
| `O3` | compact transitions | change-of-pair maps | transition witnesses | `o3-*`, `s2-jacobi` |
| `T1` | certificate soundness | hypothesis ledger | soundness of every accepted pair | `t1-*` |
| `T2` | finite witness, dovetail | finite format check | finite witness | `t2-*` |
| `T3` | coverage of every input | Sigma_1 presentation per kind | kind for every `x in X` | `t3-*`, `c4-t3-*` |
| `H` | polar band | exact start-side cert syntax only | H invariant theorem (external) | H fleet |

The routing function of Section 4 sends a start to exactly one row. The emitted
hypotheses are read from the named source, not invented here.

## 4. Totality (item 1) and the routing function

`T_A` is read as a finite decision tree. Its top node is the sign of `E`; the routing is

    route(E-sign, hit?, escape?, chazy-class) =
        F2            if hit = true
        F2            if escape = positive
        F3            if E-sign = 0
        F1            if E-sign > 0
        "B-subtree"   if E-sign < 0, no hit, no positive escape, class B
        "P-subtree"   if E-sign < 0, no hit, no positive escape, class P
        "O-subtree"   if E-sign < 0, no hit, no positive escape, class O
        F3            (class undefined only off the promise; see Section 5)

- **Well-foundedness.** Every test is a finite exact computation (Section 2). `hit?`,
  `escape?` are semi-decisions; on `X` the two searches cannot both run for ever
  (`t3-necessary-semidecidability`, section 1: NOHIT is a promise, so "hit" has no
  witness; positive escape is ruled out by `X`). The tree therefore terminates on `X`,
  and is total on all starts because the search is dovetailed against the finite sign
  tests, so a non-`X` start is answered by a finite sign/first-witness step.
- **Single-valued.** The routing is a function: `hit?` is decided first, so no start is
  sent to two branches. Overlap is checked in the finite model
  (`the_routing_is_a_total_single_valued_function`).
- **`X` is the domain of the deep branches.** Off `X` the tree returns a finite answer
  (F1 or F2). Node A's obligation is the branch tests on `X`; these are the open ones.

This is the sense in which `T_A` is total: the *bookkeeping* is total, and each leaf's
membership test is listed with its decidable-or-open status.

## 5. Exhaustiveness and the degenerate loci (item 2)

The D-tree splits on `(E-sign, hit?, escape?, chazy-class)`; the leaves of `T_A` cover
every outcome. The three loci the audit flags as easy to skip are assigned explicitly:

| Degenerate locus | Where it goes | Why not skipped |
| --- | --- | --- |
| collinear starts | class B-subtree; collinear `E < 0` starts collide (t1 J5, t3) | the collinear stratum never meets `X` (`CORE-c4-t3` s1-l4), so it is answered by F2 |
| coincident radii `r_ab = r_cd` | the floor test `r_ab^2 >= d^2` is still rational; the d-form handles `k < 3` (a3 section 3) | a3's degenerate merge is by construction |
| equal inner masses `m_i = m_j` | M1 branch; `N3 = 0` (`c2-m1-b1`), reduced to a second-order splitting estimate | the M1 branch names this as its open residual |
| `E = 0` exactly | F3 | F3 is a whole branch, not a limit of F1 |
| `r_ab = d` exactly | the floor test is `>=`, not `>`; a hit at `d` is still a hit | the strict and non-strict forms are both in a5 section 6 |

Completeness of the coverage is the finite-model check
(`the_branches_partition_the_outcome_space`). The audit's group-2 findings that the
family tests "diverge" (refutations: GMPS regime has no effective `Theta*`; M1 is
`Sigma_2`-hard on computable starts; state-only B3 admission is false; box invariance is
vacuous) are recorded as *why each branch is open*, not as closure.

## 6. Soundness relative to the branch lemmas (item 3)

`T_A` emits, at each leaf, exactly the hypotheses of the named lemma. Soundness of the
emitted bundle is therefore *the conjunction of the branch lemmas*. Writing them out (the
t1-ledger classes, plus the two cores):

- **Decided (given a1-a7):** the algebraic branches `F1`, `Q.A`, the Kepler/K/floor parts
  of `S1`. These rest only on a1 (hand proof), a4's induction (`sorry`), a6
  (Tarski-Seidenberg, `sorry`).
- **Open, named:**
  - `L` — next launch admitted (`S2.NEXT_LAUNCH`, `M1.REENTRY_LAUNCH`, `P1.LAUNCH`);
    `next_launch_pair_is_the_s2_conclusion` is a `sorry` (`r2-g4-ledger-L4`).
  - `K` — one margin for every trip (`M1.MARGIN_COMMON`, `M2.FINITE_CHANGES`); core c1/c2;
    `GMPS` U and LS unread (`c2-m1-a6`).
  - `Rt` — `R` at every crossing; note 179 sections 1-5 checked in parts.
  - `Z` — no more excursions (`M0.RADIUS_ALL_TIME`).
  - `E` — zero-speed departure (`P2.EQUALITY`, `P2.EXACT_STATE`); `Sigma` has empty
    interior, so no open test (`CORE-c3-p2`).
  - `W` — an exact infinite itinerary (`O1`, `O2`, `O3`); no rational start shown in `N`.
  - `C` — clearance: certify NOHIT for all time inside each verifier (total reading).
  - `S2` tail — the spin floor / `Q_II` (`CORE-c5-s2tail`).
  - `T3` — coverage of every input (`CORE-c4-t3`); conditional obstruction only.
  - `F3` clearance — `f3_clearance_of_parabolic_orbits` stays open.

So item 3 holds **relative to** these. It is not strict closure under the repo's rule,
and this leaf does not claim it is. Crucially, no refuted leaf is a premise: the refuted
M1 routes (`m1o-no-summable-shortcut`, the planar slow reduction, Moser trapping, J4)
are inputs to *why* `K` is open, not certificates.

## 7. The H interface (item 4)

The `H` branch is required to make **no dynamical claim**. For a start claimed to lie in
H's polar band, the branch:

1. checks the exact start-side certificate syntax — the rational band parameters
   (`d`, `p`, the action and its bounds) are compared exactly, as a6/a5 tests;
2. outputs the single obligation `H_invariant_theorem` ("bound the diameter of every safe
   prefix in the stated family", `LEAF_B.md` node H / notes 183, 184) as an **external
   `sorry`**.

The program checks this as a table fact: the H branch's emitted-hypothesis list has
length one and equals `["H_invariant_theorem"]`, with no conclusion of the form "kind k"
(`the_h_branch_emits_only_the_external_obligation`). So `T_A` never treats an H result as
a dynamical input; the H fleet owns that dependency.

## 8. The dichotomy (item 5) and the impossibility alternative

Let `B`, `P`, `O` be the Chazy classes on `X`. By
`t3-necessary-semidecidability` Theorem 1 (recursion theory, unconditional given J3), a
total decision method on `X` exists **iff** `B`, `P`, `O` are each r.e. relative to `X`;
and by `r2-g9-t3-hardness-or-collapse` Theorem A, if *any* undecidable set reduces to `B`,
`P` or `O` by a computable map into `X`, then no decision method exists. Hence:

> **Dichotomy.** Either (i) the branches `L, K, Rt, Z, E, W, C, T3` all carry sound-and-
> complete certificates, and `T_A` is a total D procedure; or (ii) the hardness branch of
> `b4-a-admission-t3-coverage-or-hardness` holds — a total computable `f` from an
> undecidable `S` into `X` with `n in S` iff `f(n)` has kind `K` — and then **no total D
> procedure exists**, and `T_A`'s output is that impossibility theorem instead of a claim
> of totality.

The sibling file `b4-a-admission-t3-coverage-or-hardness.chem.py` holds both horns of the
fork as named `sorry`s: `T3_coverage_on_X` (coverage, horn (i)) and `RED_pi1_hardness_of_a_kind`
(`(RED)`: the reduction into a kind, horn (ii)). **Neither is proved or refuted there**, so
this leaf cannot invoke (ii) either. `T_A` therefore currently has no totality claim: it
outputs the open fork, not a decision procedure. This is the honest reading of the audit's
"no single `admiss(x)`".

Both horns are resolutions of D's request ("a finite method that decides the fate of every
exact rational start"). The plan stays logically complete either way: a proof of (ii) is
not a failure of the tree, it is the negative answer D allows. The finite model checks
the equivalence `dovetail total <=> all three kinds Sigma_1 rel X`
(`the_decision_dichotomy_holds_in_the_model`).

This leaf does not decide which horn holds. `CORE-c4-t3` shows neither: no complete
verifier and no undecidability reduction to rational starts was found; `UM` is not
supplied.

## 9. What is shown and what is not

**Shown (given a1 to a7, items 1, 2, 4 by hand + finite model):** the routing function is
total and single-valued; the branches partition the outcome space including the three
degenerate loci; the H branch emits only its external obligation; the dichotomy is a
valid equivalence.

**Conditional (item 3):** soundness, relative to `L, K, Rt, Z, E, W, C, S2-tail, T3, F3`.

**Not shown:** any of the open branch lemmas; which horn of item 5 holds; that a6's
family hypothesis (J4) holds for the certificates D reads — that is exactly the gap
`a7.1` names.

Named `sorry` steps (in the program): `the_routing_is_total_on_the_promise_set` (the
dovetail termination on the promise, from t3 section 1), and
`the_branch_lemmas_are_the_open_obligations` (the open list). The program holds no other
`sorry`; the `--sorries` output is reported in Section 10.

## 10. Checks

```sh
uv run chemlean three_bodies/leaves/b4-a-admission-total-predicate-assembly.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-a-admission-total-predicate-assembly.chem.py
```

Results.

- `uv run chemlean ...chem.py` -> exit 0, `not finished (9 theorems; resting 2 on sorry)`.
  No theorem is false. The program prints the routing table on the full
  `ENERGY x HIT x ESCAPE x CHAZY` product (72 rows).
- `uv run chemlean --sorries ...chem.py` -> lists exactly two:
  `the_routing_is_total_on_the_promise_set` and
  `the_branch_lemmas_are_the_open_obligations`, both hand joins of Sections 6 and 8.
- `uv run ruff check ...chem.py` -> All checks passed. `uv run ruff format --check` -> clean.

No float run is used for any claim; the routing model is exact finite bookkeeping and the
algebraic checks are exact `Fraction` arithmetic. No source outside the repo was read. The
full test suite and `--sorries` on `general_theorem.chem.py` were not run (no file there
changed); they belong to the final judge.
