# m1-extract-b4-a-admission-assembled-predicate: mechanical micro-ledger

Workflow m1 extract step for the child `b4-a-admission-assembled-predicate` under parent `A` of
[`LEAF_B.md`](../../../LEAF_B.md). Read-only: no existing leaf, program or ledger is edited, and no
proof program is written. This file only splits the child's remaining claim into elementary
obligations and names what is ineligible. Nothing here closes `A`, `D` or the child, and no row is
a self-declared strict closure.

## Exact remaining claim of the child

`LEAF_B.md` row `A` (read): **"Exact input and a specified family or invariant set -- decide
membership with its actual hypotheses. This starts the induction, but does not prove a suitable
set exists."** The leaf
[`b4-a-admission-assembled-predicate`](b4-a-admission-assembled-predicate.md) states its residual:
`admiss` is a total, terminating, single-valued decider assembled from seven family tests, forwards
each accepting branch to its downstream node, and is *defined* on all of `D`; **acceptance**
coverage of `D` by the seven accept-sets is false, and the genuine coverage is the tree's `T3`
(open). So the exact claim to split is:

> For an exact rational start `x` with the canonical object `(E, crit, rho, mu_u, moulton;
> k_atoms, f3_open)`, each of the seven family tests returns one verdict in
> `{accept, reject, open}`; the disjunction `admiss` is one boolean and `route` forwards at most one
> node; each accepting branch emits exactly its downstream node's hypotheses; and on `D = {E <= 0}`
> the procedure returns a verdict for every family.

The mechanical part of that sentence is the finite regrouping of the merge, the conditional
soundness of the bracket stop test, the branch logic of the seven tests, the finite OR/route
algebra, the finite forwarding table, and the definedness case split. Everything that decides a
family by a flow object, a `Pi-1` statement, an identity theorem, a read join, or a sample is
dropped with its reason.

## Eligibility rule used

A row is eligible only if it is one self-contained implication whose antecedents are explicit
scalar or finite-table hypotheses and whose single step is finite algebra, order, substitution, or
finite case/quotient reasoning that current chemlean can check. No row uses `A06` (FTC2), `A15`
(symbolic trigonometry), wave-integral composition, a cited mathematical source, an unproved
read-only join, external analysis, or numerical evidence. A desired conclusion is never placed
among a row's hypotheses: the primitive outputs `sign_zero`, `bracket_sign`, `qe_decide` are used
only as *scalar hypotheses* of the branch rows, and the branch rows conclude the verdict. `sqrt`
appears only where the antecedent already gives a bound or a symbol identity.

## Notation

- A **tower element** `e` is a finite list of pairs `(c, r)` with `c in Q` and `r` a positive
  integer key; formally it stands for the finite formal sum `sum_i c_i s_{r_i}`, where `s_r` is a
  symbol indexed by `r`. The only fact about the symbols used is that equal indices combine.
- `merge(e)` groups equal `r`, adds their coefficients, sorts by `r`, and drops zero coefficients.
- `SIGN(e) = sign_zero(e) in {-1, 0, 1}`; `BR(e) = bracket_sign(e) in {-1, 0, 1, None}`;
  `QE = qe_decide(K_V, k_atoms) in {True, False, None}`.
- A **start** `c` has fields `(crit, rho, mu_u, moulton, k_atoms, f3_open)` with `k_atoms,
  f3_open in {True, False, None}`.
- `FAMILIES = (Kepler, GMPS, Floored, K, S1, Tail, F3)` in that fixed order;
  `verdicts(c) = {f: acc_f(c)}`; `admiss(c) = OR_f [acc_f(c) = accept]`;
  `route(c)` is the first element of `DOWNSTREAM[f*]` for the least accepting `f*`, else `None`.
- `EMITS` and `DOWNSTREAM_HYP` are the two literal seven-row tables of the leaf (Section 5);
  `N = {F1, F3, S1, S2, R, M0, M1, M2, P, O, T1}`.
- Status: **CHECKED-P** = the cited theorem of the child's program already proves the row in this
  form; **CHECKABLE** = no separate theorem, but the row follows by the stated one-step argument
  from its antecedents with current chemlean constructs.

## Eligible obligations, dependency order

| id | deps | exact hypotheses | exact conclusion | one proof step | status |
| --- | --- | --- | --- | --- | --- |
| B4A-01 | none | finite index set `I`; rationals `c_i`; keys `r_i`; symbols `s_r` | `sum_i c_i s_{r_i} = sum_r (sum_{i: r_i=r} c_i) s_r` | finite distributivity: regroup the finite sum by the value of `r_i` | CHECKABLE (a3 regrouping core) |
| B4A-02 | B4A-01 | as B4A-01 and `sum_{i:r_i=r} c_i = 0` for one key `r` | dropping the term of key `r` leaves the sum unchanged | `0*s_r = 0`; adding `0` changes nothing | CHECKABLE |
| B4A-03 | none | `I = emptyset` | `sum_{i in I} c_i s_{r_i} = 0` (the empty merge is zero) | definition of the empty finite sum | CHECKABLE |
| B4A-04 | B4A-01 | `pi` a permutation of the finite index set `I` | the grouped coefficient of every key is unchanged by `pi` | finite addition is commutative and associative: reorder a finite sum | CHECKABLE |
| B4A-05 | none | `c>0`, `scale>0`, integer `k`, `k/scale <= sqrt(r) <= (k+1)/scale` | `c*k/scale <= c*sqrt(r) <= c*(k+1)/scale` | multiply the two-sided inequality by the positive `c` | CHECKABLE |
| B4A-06 | none | `c<0`, `scale>0`, integer `k`, `k/scale <= sqrt(r) <= (k+1)/scale` | `c*(k+1)/scale <= c*sqrt(r) <= c*k/scale` | multiply by the negative `c`, reversing both inequalities | CHECKABLE |
| B4A-07 | B4A-05, B4A-06 | finite terms, each `c_i sqrt(r_i) in [lo_i, hi_i]`, `lo_i <= hi_i` | `sum_i c_i sqrt(r_i) in [sum_i lo_i, sum_i hi_i]` | add the finitely many two-sided inequalities | CHECKABLE |
| B4A-08 | B4A-07 | element `e in [lo, hi]`, `hi < 0` | `e < 0` and `SIGN(e) = -1` | `e <= hi < 0`, then transitivity | CHECKABLE |
| B4A-09 | B4A-07 | element `e in [lo, hi]`, `lo > 0` | `e > 0` and `SIGN(e) = 1` | `e >= lo > 0` | CHECKABLE |
| B4A-10 | B4A-07 | element `e in [lo, hi]`, `lo = hi = 0` | `e = 0` and `SIGN(e) = 0` | `0 <= e <= 0` forces `e = 0` | CHECKABLE |
| B4A-11 | B4A-08, B4A-09, B4A-10 | `e` bracketed by `[lo,hi]` and `decided_sign(lo,hi) != None` | `decided_sign(lo,hi) = SIGN(e)` | three-case order check: `hi<0`, else `lo>0`, else `lo=hi=0` | CHECKABLE (a2 stop-test soundness) |
| B4A-12 | B4A-03 | `merge(e)` is empty | `e = 0` and `BR(e) = 0` | substitute the empty-merge zero into the first branch of `bracket_sign` | CHECKABLE |
| B4A-13 | none | `SIGN(crit) = 0` | `acc_Kep(c) = accept` | substitute into the first branch of `acc_Kep` | CHECKABLE |
| B4A-14 | none | `SIGN(crit) != 0` | `acc_Kep(c) = reject` | substitute into the else-branch of `acc_Kep` | CHECKABLE |
| B4A-15 | none | any start `c` | `acc_GMPS(c) = open` | the function is constant `open` | CHECKABLE |
| B4A-16 | none | any start `c` | `acc_Floored(c) = open` | the function is constant `open` | CHECKABLE |
| B4A-17 | none | any start `c` | `acc_Tail(c) = open` | the function is constant `open` | CHECKABLE |
| B4A-18 | none | `QE = b`, `b in {True, False, None}` | `acc_K(c) = accept` if `b=True`, `reject` if `b=False`, `open` if `b=None` | substitute `b` into the three-case map `_atom_verdict` | CHECKABLE |
| B4A-19 | none | `SIGN(rho) = 0` and `SIGN(mu_u) >= 0` | `acc_S1(c) = accept` | substitute into the first branch of `acc_S1` | CHECKABLE |
| B4A-20 | none | not `(SIGN(rho)=0 and SIGN(mu_u)>=0)` and `BR(rho) = None` | `acc_S1(c) = open` | the first branch fails; substitute into the second branch | CHECKABLE |
| B4A-21 | none | not `(SIGN(rho)=0 and SIGN(mu_u)>=0)` and `BR(rho) != None` | `acc_S1(c) = reject` | both prior branches fail; read the final return | CHECKABLE |
| B4A-22 | none | `SIGN(moulton) = 0` | `acc_F3(c) = accept` | substitute into the first branch of `acc_F3` | CHECKABLE |
| B4A-23 | none | `SIGN(moulton) != 0` and `f3_open = None` | `acc_F3(c) = open` | first branch fails; substitute into the second branch | CHECKABLE |
| B4A-24 | none | `SIGN(moulton) != 0` and `f3_open != None` | `acc_F3(c) = reject` | first two branches fail; read the final return | CHECKABLE |
| B4A-25 | B4A-13..B4A-24 | B4A-13..B4A-24 partition the inputs of the seven tests | each `acc_f(c) in {accept,reject,open}` and `verdicts(c)` is a total map on `FAMILIES` | finite exhaustive case split over seven functions | CHECKABLE |
| B4A-26 | none | `v_1..v_7` in a three-element set; `admiss = OR_i [v_i=accept]` | `admiss` has exactly one boolean value | finite truth table of a seven-fold OR | CHECKED-P (`the_disjunction_is_total_and_single_valued_over_all_verdicts`) |
| B4A-27 | B4A-26 | `admiss = OR_i [v_i=accept]` | `admiss` is true iff some `v_i = accept` | truth table of a finite disjunction | CHECKABLE |
| B4A-28 | none | a disjunct is `open` on `x`; `open` maps to not-accept | that disjunct contributes false to `admiss(x)` | apply the stated convention to the disjunct | CHECKABLE |
| B4A-29 | none | fixed finite order `FAMILIES`; a verdict map `vm` | `route_from(vm) = DOWNSTREAM[f*][0]` for the least accepting `f*`, else `None` | inspect the loop; a linear order has a unique least accepting index | CHECKED-P (`the_disjunction_is_total_and_single_valued_over_all_verdicts`) |
| B4A-30 | B4A-29 | `route_from` as B4A-29 | `route_from(vm) = None` iff no `vm[f] = accept` | the `None` return is reached exactly when the loop finds no accept | CHECKABLE |
| B4A-31 | B4A-29, B4A-30 | `accepts` non-empty, `f*` the least accepting index | `route_from(vm)` is the single node `DOWNSTREAM[f*][0]` | `f*` is unique in a fixed finite order | CHECKABLE |
| B4A-32 | B4A-27, B4A-30 | `admiss` and `route_from` evaluated on the same `vm` | `admiss(vm)` true iff `route_from(vm) != None` | combine B4A-27 with B4A-30 | CHECKABLE |
| B4A-33 | none | `EMITS`, `DOWNSTREAM_HYP` the two literal tables | `EMITS[f] = DOWNSTREAM_HYP[f]` for all seven `f` | compare seven finite sets elementwise | CHECKED-P (`each_branch_emits_exactly_its_downstream_hypotheses`) |
| B4A-34 | none | `EMITS` table | every `EMITS[f]` is non-empty (sizes `4,4,3,4,3,3,3`) | count the elements of each of the seven sets | CHECKABLE |
| B4A-35 | none | `EMITS` table | the seven `EMITS[f]` are pairwise distinct | for each pair exhibit a name in one row and not the other | CHECKABLE |
| B4A-36 | none | `EMITS` table | the union of the seven rows has exactly 24 names | count distinct names: `4+4+3+4+3+3+3 = 24` with no repeat | CHECKED-P (`each_branch_emits_exactly_its_downstream_hypotheses`) |
| B4A-37 | none | `DOWNSTREAM` table; node set `N` | every `DOWNSTREAM[f]` is non-empty and a subset of `N` | finite membership check, seven rows | CHECKABLE |
| B4A-38 | B4A-29, B4A-37 | `f*` the least accepting family | the routed node `DOWNSTREAM[f*][0]` lies in `N` and is unique | take the first element of a non-empty finite tuple | CHECKABLE |
| B4A-39 | none | `NATIVE` table `family -> {rational, algebraic, semialgebraic}`; `CANON = {rational->tower, algebraic->tower, semialgebraic->tree}` | the composite `family -> {tower, tree}` is total on all seven families | finite function composition: check all seven inputs land in the codomain | CHECKABLE |
| B4A-40 | none | `in_D(c)` defined as `SIGN(E) <= 0` and `SIGN(E) in {-1,0,1}` | `c in D` iff `SIGN(c["E"]) in {-1, 0}` | substitute the definition; `1 <= 0` is false | CHECKABLE |
| B4A-41 | B4A-25 | `verdicts` total on every start | the procedure returns one verdict per family, each in `{accept,reject,open}`, for every start | instantiate the totality row B4A-25 | CHECKABLE |
| B4A-42 | B4A-40, B4A-41 | `c in D` | on `D` the procedure returns one verdict per family (definedness coverage) | restrict B4A-41 to the subset `D` | CHECKED-P (`the_procedure_is_total_on_D_definitions_reading`) |
| B4A-43 | B4A-27 | `admiss = OR_i [acc_i = accept]` | `admiss(x)` is true exactly when `x` is in the union of the seven accept-sets; no eighth test is read | definitional equality of a finite OR with membership in a finite union | CHECKED-P (`the_positive_branch_is_exactly_the_union_of_the_seven_accept_sets`) |

## Coverage of every case of the child's claim

| Case of the child's claim | Covered by | Status |
| --- | --- | --- |
| a3 merge: regroup equal radicals, drop zeros, empty merge, order | B4A-01 to B4A-04 | eligible finite regrouping |
| a2 bracket stop test: term bounds, sum, three decided cases | B4A-05 to B4A-12 | eligible conditional order algebra |
| a1/a2/a4 exact sign `sign_zero` | none | DROPPED (D1-D3, D6): radical independence, tower induction |
| a6 `qe_decide` | none | DROPPED (D4): cited Tarski-Seidenberg, `sorry` |
| Kepler test `crit = 0` | B4A-13, B4A-14 | eligible branch logic; `v*` DROPPED (D8) |
| GMPS test | B4A-15 (constant open) | eligible; the membership DROPPED (D9) |
| Floored test | B4A-16 (constant open) | eligible; `P(x0)` DROPPED (D10) |
| K test | B4A-18 (three-valued atom) | eligible; KAM boundary DROPPED (D12) |
| S1 test `rho = 0, mu >= u` | B4A-19 to B4A-21 | eligible branch logic; flow reading DROPPED (D17) |
| Tail test | B4A-17 (constant open) | eligible; `NB` DROPPED (D11) |
| F3 test `moulton = 0` | B4A-22 to B4A-24 | eligible branch logic; non-homothetic CP DROPPED (D13) |
| Each test three-valued / `verdicts` total | B4A-25 | eligible finite case split |
| `admiss` total and single-valued | B4A-26, B4A-27, B4A-28 | eligible finite OR |
| `route` first accept, at most one node | B4A-29 to B4A-32 | eligible finite order |
| forwarding table equality, non-empty, distinct, 24 names | B4A-33 to B4A-38 | eligible finite set algebra; the *right* sets DROPPED (D15) |
| class reconciliation bookkeeping | B4A-39 | eligible finite composition; homomorphism-on-sample DROPPED (D24) |
| definedness coverage of `D` | B4A-40 to B4A-42 | eligible; `D`'s interior DROPPED (D19) |
| acceptance coverage of `D` is false | none | DROPPED (D18-D21): identity theorem, interiors, samples |
| open disjuncts named | none | DROPPED (D23): named `sorry` |
| refuted raw statements | none | DROPPED (D22): not premises |
| primitive totality/termination | none | DROPPED (D5): program property, no chemlean semantics |

Every case of the child's sentence appears above; the eligible rows are the exact mechanical part
of each case, and every other part is in DROPPED with its reason. The only case with no eligible
row is acceptance coverage, which the child's own leaf settles as false and hands to `T3`.

## DROPPED (ineligible), with the exact reason

- **D1 -- a1 radical independence.** That merged distinct squarefree radicals are `Q`-independent,
  so a nonempty merge is nonzero. Field degree and the tower law, a cited standard fact, a named
  `sorry`. No chemlean field theory; ineligible.
- **D2 -- a2 zero-test completeness and termination.** The exact sign `sign_zero` returning `0`
  iff the merge is empty, and the loop separating a nonzero value. Rests on D1 and on the stop
  test's completeness; ineligible. Only its conditional order core survives (B4A-05 to B4A-12).
- **D3 -- a4 tower sign induction.** The sign carried up every nested quadratic extension. A
  structural induction over a tower type that chemlean does not have; named `sorry`; ineligible.
- **D4 -- a6 `qe_decide`.** Membership in a polynomial formula by Tarski-Seidenberg quantifier
  elimination. Cited textbook theorem, unread, named `sorry`. Ineligible; only the three-valued
  use of its output survives (B4A-18).
- **D5 -- primitive totality and termination.** That `merge`, `sign_zero`, `bracket_sign`,
  `qe_decide` are total and terminate on every input. This is a property of the Python programs,
  with no code-execution semantics in chemlean. Ineligible; the value-level implications are kept.
- **D6 -- exact sign of a tower element as a decision.** Any row that would conclude
  `SIGN(e)` from the element's coefficients rather than take it as a scalar hypothesis. Rests on
  D1-D3; ineligible.
- **D7 -- floor/`isqrt` correctness.** That `k = isqrt(r*scale*scale)` equals
  `floor(sqrt(r)*scale)`. An external library fact and a read-only join; ineligible. Only the
  conditional bracket arithmetic on the hypothesis `k/scale <= sqrt(r) <= (k+1)/scale` survives
  (B4A-05 to B4A-11).
- **D8 -- Kepler critical speed `v*` and `Rdot = v*`.** The accept condition is a flow limit and a
  P2-core object with no closed form, a named `sorry`, external analysis. Ineligible. Only the
  branch on the scalar residual `crit` survives (B4A-13, B4A-14).
- **D9 -- GMPS effective `Theta*`.** The uniform control `U`, symbol size `LS`, conjugacy `J5`,
  and the non-effective constant `C(i,j)`; no decision procedure from the published GMPS theorems.
  Cited source, open. Ineligible. Only the constant `open` placeholder survives (B4A-15).
- **D10 -- Floored `P(x0)`.** `P(x0)` is `Pi-1` and undecided; `H0(M_c)` and the Zariski-dense
  exceptional analogue are open. Recursion theory and open. Ineligible; only the constant `open`
  placeholder survives (B4A-16).
- **D11 -- Tail `NB(d,S1)`.** `NB` is `Pi-1` and semi-decidable, not decidable; the all-time spin
  floor is statement `P`. Open, cited Liouville/Painleve. Ineligible; only the constant `open`
  placeholder survives (B4A-17).
- **D12 -- K transcendentals.** Kind `(T),(S),(G)` membership and the KAM torus / invariant graph /
  stable manifold boundary. KAM, Fenichel, a-posteriori analysis, open. Ineligible; only the
  three-valued use of the kind-`(V)` atom survives (B4A-18).
- **D13 -- F3 non-homothetic completely parabolic CP.** A rational point of `W^s(N) \ {N}` or a
  proof none exists. Open; external dynamics. Ineligible; only the branch on `moulton` and
  `f3_open` survives (B4A-22 to B4A-24).
- **D14 -- `TERM_OF` rows: "the effective tests are terms over a1-a7, the open ones call none".**
  A read-only join (J1); no program checks that the leaf's test is this term. Ineligible.
- **D15 -- `EMITS`/`DOWNSTREAM_HYP` being *the right* sets.** That the emitted names equal the
  downstream node row is read from the family leaves and node rows (J1). Unproved read-only join.
  Only the finite set algebra on the two written tables survives (B4A-33 to B4A-38).
- **D16 -- J4 accept-condition = named membership set.** That each family's accept-condition is
  the Kepler-critical locus, the launch set, the central-configuration equations, or the
  `(V)`-variety. A read-only join. Ineligible.
- **D17 -- S1 flow identification.** That `rho`, `mu`, `theta_R`, `m4*`, `A_u` are the launch
  section objects, and the L2/L3 launch chain. Hand joins and ODE/IVT analysis. Ineligible; only
  the branch logic on the scalar residuals survives (B4A-19 to B4A-21).
- **D18 -- empty interior / identity theorem / finite unions lose interior.** That a nonzero
  real-analytic residual has a thin zero set and that a finite union of closed empty-interior sets
  has empty interior. External analysis (J-an); ineligible.
- **D19 -- `D` has interior.** Fix masses and positions and vary one velocity over an interval
  where `E < 0`. External analysis of an open set of starts; ineligible.
- **D20 -- sample evidence `GENERIC`, `KEPLER_CRITICAL`.** That a specific start is in `D` and
  accepted by no branch, or accepted and forwarded to `F1`. Numerical/instance evidence, not a
  general implication; ineligible.
- **D21 -- each accept-set is a proper subset.** That each defining function attains `0` and a
  nonzero value, so its zero set is proper. Sample evidence plus the identity theorem (D18);
  ineligible.
- **D22 -- refuted raw statements.** `d <= 2a`, the `S^-2` re-entry loss, "one order decides every
  launch", "the eight monomials are a basis", a7's reading (a), and the previous attempt's
  accept-clause. These are not premises (their truth or falsity is external); ineligible.
- **D23 -- the five named open disjuncts and the four inherited component `sorry`s.** Each is a
  named `sorry` with a cited or unread step (GMPS `Theta*`, Floored `P(x0)`, F3 CP, K boundary,
  Tail spin floor; a1, a4, a6, a5*). Ineligible.
- **D24 -- reconciliation commutes with the primitives.** The homomorphism claim, and the sample
  `sqrt(2) - sqrt(2) + 1 = 1`. One sample is numerical evidence and the general commutation needs
  the dropped a3 reduction (D1-D3). Only the finite `NATIVE`/`CANON` bookkeeping survives
  (B4A-39).
- **D25 -- `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral composition.** Ineligible by
  the round rule. Node `A` has no integral or trigonometric atom, so no eligible row imports them.
- **D26 -- any float, `Decimal`, seeded-random, grid or CSV computation.** Numerical evidence; it
  decides nothing. The program's grid check is an instance of the general order rows B4A-08 to
  B4A-11, which stand without it.
- **D27 -- cited sources.** GMPS (2207.14351), Chazy, McGehee, Herman, Pila-Wilkie, Fenichel,
  Tarski-Seidenberg, `CORE-c3-p2`, and the seven family leaves. Cited or read, not derived here;
  ineligible.
- **D28 -- unproved read-only joins.** J1 (component statements and term tables), J2 (a1-a7
  corrections), J3 (Chazy partition `X = B` disjoint-union `P` disjoint-union `O`), J4
  (accept-condition), J-an (analytic facts). Ineligible by the rule.

## Boundary

This is a mechanical decomposition, not a proof of the child or of `A`. It does not decide any
start, does not prove a family is nonempty or covering, and does not close `A`, `D` or `T3`. Every
eligible row is one exact finite implication; every piece that needs radical independence,
quantifier elimination, a cited source, a read join, external analysis, `A06`/`A15`/wave-integral
composition, or numerical evidence is named in DROPPED. No node closes; `strict_closed = false`.
