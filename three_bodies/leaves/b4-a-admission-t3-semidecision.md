# b4-a-admission-t3-semidecision: semidecidable, and decidable exactly when a computable separation exists

Node A (admission), residual **`a-admission-r35`** ("T3 semidecidability") of
[`B-NONH-AUDIT.md`](B-NONH-AUDIT.md) section 2 (`r32-r37`), and node T3 of
[`LEAF_B.md`](../../LEAF_B.md) through the kind-reduction chain. Kind: recursion theory,
with the impossibility calibrated and obstructed. Program:
[b4-a-admission-t3-semidecision.chem.py](b4-a-admission-t3-semidecision.chem.py).

**Status: reduced.** The recursion-theoretic spine is proved and it is *exact*: admission
(deciding the kind) is decidable **iff** `B`, `P`, `O` are each `Sigma_1 rel X` **iff** each
kind is computably separable from the other two (Theorem 1). The dovetail is a semidecision
(Theorem 2) and each witness is a finite exact check (Theorem 3). The impossibility is
characterised exactly (Theorem 4): admission is **undecidable iff at least one kind is not
`Sigma_1 rel X`**, and `(RED)` (or a `Pi_1`- / `Sigma_2`-hardness reduction) is a *sufficient*
condition. What is new in this pass:

* **The unconditional impossibility is for program inputs, not rational starts (Theorem 5).**
  For starts handed over as approximation programs, no method decides the kind on `X`. This is
  the genuine "it would give a halting machine" statement, and it *is* available; it comes from
  the notes' computable-input reduction, which keeps both branches inside `X`.
* **The precise obstruction (Theorem 6).** The program-input impossibility does **not** imply
  the rational-start impossibility. A method for rational starts need only be right on the
  countable set of fractions, and need not respect a program representation, so `¬Prog` gives no
  `¬Rat`. The exact rational statement stays open and is exactly `Sigma_2`-hardness /
  `Pi_1`-hardness / `(RED)`. This replaces the earlier "a decision method ... so none exists",
  which was true only under `(RED)` and is now shown to be unreachable from the computable-start
  facts.

Open and named: `(RED)`, the hardness alternatives, the coverage forms `L5'` and `H0(M_c)`,
and the hypotheses `H_S` and `H_X`. `strict_closed = false`.

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J1.** Rational starts and finite witnesses are coded by whole numbers by a fixed computable
  bijection, so "decidable", "r.e." and "computable" make sense on them. Textbook; not proved
  here.
* **J2.** Textbook recursion theory (Post): `Sigma_1 = r.e.`; `K` undecidable; r.e. and co-r.e.
  together imply decidable; a `Sigma_2`-complete set is not `Sigma_1`. Quoted; no text
  opened. Held as the `sorry` `textbook_recursion_theory`.
* **J3.** `X = B u P u O` for the **size-cut** definitions is logic, proved here as Proposition 0.
  The identification with the repository's kind words is **H_X**, a read join.
* **J4.** [t2-finite-checkability-of-witnesses](t2-finite-checkability-of-witnesses.md)
  Theorem 6: each verifier format halts on every `(x,w)` in at most an explicit `F(|x|,|w|)`
  exact rational operations, no limit evaluated. Read; conditional on its J2 (Taylor recurrence),
  J3 (Picard-Lindelof) and J4 (interval inclusion), named `sorry`s there.
* **J5.** [t2-dovetail-semidecision](t2-dovetail-semidecision.md) (i),(iii) and the runtime
  correction. Read; the schedule is re-proved here and exhausted in the program.
* **J6.** **Note 25** *read in full*: the computable-input reduction into `X` (bounded parameter
  `t_0*`, unbounded-return parameters `t_n`, both in `X`; a program computes `t(M)`). Its hand
  estimates use **note 23** (read in full), **note 24** (header and section 8 read; its Claim and
  the rationality caveat read), and **note 26** (header and sections 2, 4 read). Held as
  `program_input_impossibility`.
* **J7.** **Note 5** *read in full* (sections 1 to 4): the weaker general program-input flip
  (its Theorem 3) over an interval with one end *outside* `X`, and the class table (its
  Theorem 6). Used only for the comparison in Section 6, not for Theorem 5.
* **J8.** [t3-necessary-semidecidability](t3-necessary-semidecidability.md) Theorem 1 and section
  3 class table. Read in full; its Theorem 1 is re-proved here as Theorem 1.
* **J9.** [t3-rational-halting-reduction](t3-rational-halting-reduction.md) section 6 cuts of
  `(RED)`. Read in full.
* **J10.** [t3-bounded-class-coverage-obstruction](t3-bounded-class-coverage-obstruction.md)
  Theorems 1 to 3 and [t3-negative-energy-zero-measure-exceptional-set](t3-negative-energy-zero-measure-exceptional-set.md)
  Propositions B, E, Theorem C, Corollary D. Read. (Section 9.)
* **J11.** [CORE-c4-t3](CORE-c4-t3.md) (read) and
  [r2-g9-t3-parabolic-witness-L5prime](r2-g9-t3-parabolic-witness-L5prime.md) (status and section
  0 read): the `L5'` / `H0(M_c)` coverage frames. The lifted-rational caveat is theirs.

| Source | Read status |
| --- | --- |
| `t3-necessary-semidecidability`, `t3-rational-halting-reduction`, `t3-bounded-class-coverage-obstruction`, `t3-negative-energy-zero-measure-exceptional-set` | read in full |
| `t2-dovetail-semidecision`, `t2-finite-checkability-of-witnesses` | read in full |
| notes `5`, `23`, `25` | read in full |
| note `24` (Claim, sections 1, 8), note `26` (sections 1, 2, 4) | read in part |
| `CORE-c4-t3`, `b4-a-admission-t3-coverage-or-hardness`, `B-NONH-AUDIT.md` §2, `LEAF_B.md`, `README.md`, `CONTINUE.md` | relevant sections read |
| McGehee, Robinson, Guardia-Martin-Paradela-Seara, Alekseev, Herman, Pila-Wilkie, Chazy, Brattka; Moore, Reif-Tygar-Yoshida, Smith 2006 | **quoted, not read**; named `sorry`s where load-bearing |

No float run is used. Every number in the program is an exact integer or `Fraction`.

## 0. What `r35` asked, and the honest answer

The residual asks for "necessary semidecidability and the halting obstruction exactly",
concluding that admission "is semidecidable at best" and that a decision method "would give a
halting machine, so none exists". The earlier pass proved the equivalence and the dovetail but
had to state "so none exists" as a conditional on `(RED)`. This pass separates three statements
that the wording runs together:

1. **Decidability is exactly three `Sigma_1` sets** (Theorem 1) — proved, both directions.
2. **No method exists for program inputs** (Theorem 5) — proved, unconditionally up to the
   notes' hand estimates. This is the only form of "so none exists" that is available.
3. **No method exists for rational starts** (Theorem 4, right side) — **open**, and equal to
   "some kind is not `Sigma_1 rel X`". The computable-start fact does not transfer (Theorem 6).

So "semidecidable at best" is half proved: admission **is** semidecidable (Theorems 2, 3); that
it is not *better* than semidecidable is the open statement, not a theorem. The previous
"so none exists" is not repeated here; instead the missing step is named exactly.

## 1. Setting

A *start* is a tuple of rationals (masses, positions, velocities), `G = 1`, hit distance
`d > 0` in `Q`. `size(x,t)` is the largest pair distance at time `t`. The promise set is

> `X` = starts with `E < 0`, `NOHIT(d)` for all `t >= 0`, and no escape with positive limit speed.

A method may do anything off `X`. The **size-cut kinds** are

* `B = { x in X : there is R in N with size(x,t) <= R for all t >= 0 }`;
* `P = { x in X : for all R in N there is T with size(x,t) >= R for all t >= T }`;
* `O = X \ (B u P)`.

**Proposition 0 (the size-cut partitions `X`; logic only).** `B`, `P`, `O` are pairwise disjoint
and cover `X`, and `O = { x in X : limsup_t size = infinity and liminf_t size < infinity }`.

*Proof.* `B n P = empty`: a sequence bounded by `R` cannot tend to `infinity`. `x not in B` iff
`limsup size = infinity`. `x not in P` iff `exists R forall T exists t>=T size < R`, i.e.
`liminf size < infinity`. Hence `X \ (B u P)` is the stated intersection and `X = B u P u O`.
QED. No dynamics is used. **H_X** is the further statement that these size-cut kinds are the
repository's output kinds (bounded / zero-speed escape / unbounded returns); it is a read join
(t2-finite-checkability section (iv)), held as `H_X_answer_disjointness`.

`K` is **r.e. relative to `X`** (`Sigma_1 rel X`) if `K = X n W` for an r.e. set `W` of coded
starts; **`Pi_1 rel X`** if `X \ K` is `Sigma_1 rel X`; **`Delta_1 rel X`** if both; **decidable
relative to `X`** if `K = X n D` for a computable set `D`.

**Lemma 0 (`Sigma_1 rel X` = finite-witness scheme; J1, J2).** For `K` inside `X`, `K` is
`Sigma_1 rel X` iff there is a decidable `V(x,w)` with `K = { x in X : exists w V(x,w) }`.
*Proof.* If `K = X n W = X n range(e)`, take `V(x,w) := (e(w) = x)`. Conversely enumerate the
pairs with `V(x,w)`; the set of first coordinates is r.e. and meets `X` in `K`. QED.

A **decision method for the kind on `X`** is a program `f`, total on `X`, with `f(x)` the unique
`K in {B,P,O}` containing `x` (which exists by Proposition 0). **Admission** is the map
`x |-> kind(x)` on `X`; "admission is decidable" means a decision method exists. A **computable
separation** is a tuple `(D_B, D_P, D_O)` of computable sets of starts with `D_K n X = K` for
each kind; equivalently each kind is computably separated from the union of the other two.

## 2. Theorem 1: decidable = three `Sigma_1` sets = computable separation

**Theorem 1 (J1, J2; `H_X` for the words).** Assume `X = B u P u O`. The following are
equivalent:

1. there is a decision method `f` for the kind on `X`;
2. each of `B`, `P`, `O` is `Sigma_1 rel X`;
3. each of `B`, `P`, `O` is `Delta_1 rel X`;
4. there is a computable separation `(D_B, D_P, D_O)`.

Each construction is uniform in the others.

*Proof.* **(1 => 2).** Given `f`, for each kind `K` let `M_K`: on `x`, run `f(x)`; halt exactly
if the answer is `K`. For `x in X`, `f` halts with the kind, so `M_K` halts iff `x in K`. Hence
`K = X n {x : M_K halts}`, a `Sigma_1 rel X` set.

**(2 => 1).** Let `M_B, M_P, M_O` halt on `x in X` exactly for their kind. On input `x`, run
the three in lockstep (stage `s` runs each for `s` more steps). Since `x in X` lies in exactly
one kind and each machine halts exactly for its own kind, exactly one halts; the lockstep is
total on `X` and returns that kind.

**(2 => 3).** Fix `K`. Its complement in `X` is the union of the other two kinds, each
`Sigma_1 rel X`; `Sigma_1 rel X` is closed under finite union (interleave the two enumerations).
So `K` is `Pi_1 rel X` as well as `Sigma_1 rel X`, hence `Delta_1 rel X`. `(3 => 2)` is immediate.

**(2 => 4).** By (2) and (3), `K = X n D_K` for a computable `D_K`; take these. `(4 => 2)`
reverse the same: `D_K` computable makes `K = X n D_K` `Sigma_1 rel X`. QED.

**Corollary 1a (the collapse; the decidable-separation criterion).** A decision method forces
each kind from `Sigma_2` / `Sigma_2` / `Pi_2` down to `Delta_1 rel X`; contrapositively, **one**
kind that is not `Delta_1 rel X` kills the decision method, and (by Theorem 1) not `Sigma_1 rel
X` is the same thing. The `Sigma_2` / `Pi_2` bounds of [t3-necessary-semidecidability](t3-necessary-semidecidability.md)
section 3 (from its J1, uniform flow computability, and its J2, the two-quantifier escape test)
are exactly what a decision method collapses. The program exhausts both directions on all small
schemes and all small decision functions.

**Corollary 1b (two is not enough).** If only `B` and `P` are `Sigma_1 rel X`, then
`O = X \ (B u P)` is co-r.e. rel `X` and the dovetail runs for ever on a start of `O`. A scheme
covering two kinds is not T3. The program models it (`two_semideciders_leave_the_third_kind_churning`).

**Remark (relative, not absolute).** The theorem uses `K = X n W`; the programs may do anything
off `X`. Absolute r.e.-ness inside all rational tuples is strictly stronger and is not needed
([t3-necessary-semidecidability](t3-necessary-semidecidability.md) section 5,
[r2-g9-t3-coverage-reduction](r2-g9-t3-coverage-reduction.md) Theorem B, read).

## 3. Theorem 2: the dovetail is a semidecision (T2)

Fix a finite list `V_1, ..., V_n` of verifiers, each a machine on pairs `(x,w)` with answer
`a_j in {B,P,O}`. `V_j` **accepts** `(x,w)` if it halts in its accepting state; `t_j(x,w)` is
the acceptance time, `infinity` if none; `|w|` is the code length of `w`. Define `D(x)`: for
`s = 1, 2, ...`; for `j = 1..min(n,s)`; for each witness `w` with `|w| <= s` in shortlex order;
run `V_j(x,w)` for `s` steps; on acceptance return `(j,w)` and halt.

**Theorem 2 (J2, J5).** (a) `D(x)` halts iff some `V_j` accepts some `(x,w)`; it returns an
accepted pair, at stage exactly `s* = min { max(j,|w|,t_j(x,w)) : V_j accepts (x,w) }`.
(b) If every verifier that accepts at `x` is **sound** (its answer is the true kind of `x`;
hypothesis **H_S**) then any halting answer of `D` is the kind of `x`. (c) If in addition the
answers are pairwise disjoint at `x` (**H_X**) then every accepted pair at `x` gives the same
answer and `D`'s answer is scan-order independent. (d) `D` is total on `X` **iff** every `x in X`
has an accepted witness; under H_S and H_X this is exactly completeness, and then `D` is a
decision method.

*Proof.* (a) Stage `s` tests exactly the triples with `j <= s`, `|w| <= s`, for `s` steps, so it
finds a pair iff its cost is `<= s`. If some pair accepts at finite `t`, stage `max(j,|w|,t)`
finds it; conversely `D` halts only by finding an accepted pair. No pair has cost `< s*`, so
nothing is found before `s*` and a pair of cost `s*` is found at `s*`. (b) The returned pair was
seen to accept; H_S gives its answer is the kind. (c) Two accepted pairs give two true answers by
(b); H_X says the true answer is unique. (d) `D` total means every `x in X` halts, i.e. has an
accepted witness; given completeness (a) gives a halt and (b) correctness. QED.

**Remarks.** (i) *No branch waits for a failed search*: a looping or rejecting verifier is cut
off each stage and never delays an accepting one; the halt stage is exactly `s*`. Finite model:
`a_looping_verifier_does_not_delay_a_later_one`. (ii) *Runtime correction*: the earlier claim
that the runtime is bounded by a function of the shortest witness length alone is **false**; the
acceptance time enters through `s*` (two tables with the same empty shortest witness halt at
stages 1 and 3; `runtime_is_not_a_function_of_witness_length_alone`). (iii) (a) is
unconditional; (b) needs H_S; (c) needs H_S and H_X; (d) is the T3/coverage statement, open.

## 4. Theorem 3: a witness is checked in finitely many exact operations (T2)

**Lemma 3.1 (bounded simulation is decidable; J2).** For any machine `V` and finite data
`(x,w,s)`, "`V(x,w)` accepts within `s` steps" is a decidable, total predicate in the codes of
`V, x, w, s`. *Proof.* Simulate for `s` steps and inspect the final state. QED.

**Lemma 3.2 (formats are finite exact checks; J4, read).** For each format `F_B, F_P, F_O` of
[t2-finite-checkability-of-witnesses](t2-finite-checkability-of-witnesses.md), `V(x,w)` is a
finite sequence of rational comparisons, interval products, polynomial identity checks, exact
`LDL^T` factorisations and box inclusions, halting in at most `F(|x|,|w|)` exact operations,
with no limit evaluated.

**Theorem 3.** Given J4, acceptance by any format is a decidable finite check; the dovetail `D`
of Theorem 2 is a program and every returned witness is checked in finitely many exact rational
operations. The *soundness* of a format is separate (H_S, Section 3); Theorem 3 supplies only
the checking half. The repository supplies no implemented verifier list; the semidecision is
over any fixed decidable and sound list, and T3 is exactly the demand that some such list be
complete. QED. The program models the schedule exhaustion.

## 5. Theorem 4: the exact characterisation of the impossibility, and the `(RED)` route

**Theorem 4 (J1, J2; unconditional).** Admission on rational starts of `X` is **undecidable iff
at least one of `B`, `P`, `O` is not `Sigma_1 rel X`**. Equivalently: no decision method exists
iff the classes of `B`, `P`, `O` do not all collapse to `Delta_1 rel X`.

*Proof.* Immediate from Theorem 1: "decidable" is `(1)`, "all three `Sigma_1`" is `(2)`, and
`(1) <=> (2)`. Negate. QED. This is the exact statement `r35` wanted; what it leaves is the
*dynamical* question whether the right side holds, which no recursion theory can answer.

**Sufficient conditions (each gives undecidability).**

* **Proposition 4.1 (`(RED)` kills every decision method; J2).** Suppose `f` is total
  computable with `f(n) in X` for every `n`, and for every `n`: `n in K` iff `f(n) in B`, and
  `n not in K` iff `f(n) in O`. Then (a) no computable set `D` has `B` inside `D` and `O`
  disjoint from `D`; (b) `O` is not `Sigma_1 rel X`; (c) no decision method exists.
  *Proof.* (a) If `D` were computable, `n in K` iff `f(n) in D`: for `n in K`, `f(n) in B` inside
  `D`; for `n not in K`, `f(n) in O` disjoint from `D`. This decides halting. (b) If `O = X n W`
  with `W` r.e., then `n not in K` iff `f(n) in O` iff `f(n) in W` (using `f(n) in X`), so `co-K`
  is r.e.; with `K` r.e. this decides `K`. (c) A decision method `g` makes `n |-> (g(f(n)) = B)`
  total computable on all codes (`f(n) in X`, so `g(f(n))` halts) and equal to the halting
  predicate `n in K`: contradiction. QED. (c) is the direct composition; it is the same map that
  (a) would extract, stated so that no set has to be computed off `X`.
* **Proposition 4.2 (hardness; J2).** If `co-H` reduces into a kind (`Pi_1`-hardness) or a
  `Sigma_2`-complete set reduces into a kind, that kind is not `Sigma_1 rel X`, so Theorem 4
  gives undecidability. *Proof.* A `Sigma_1 rel X` kind would make the reducing set r.e. /
  `Sigma_1`, contradicting `co-H` not r.e. / a `Sigma_2`-complete set not `Sigma_1`. QED.

**All three of `(RED)`, `Pi_1`-hardness and `Sigma_2`-hardness are open.**
[t3-rational-halting-reduction](t3-rational-halting-reduction.md) section 6 cuts `(RED)` to
**(EX)** a rational `O` start; **(EXC)** an infinite computable set of them; **(NB)** the maximal
diameter of bounded rational starts is not computable; **(TAIL)** the flow is a universal machine
seeded by finite rational data; **(HALT-OPEN)** halting machines map to a certified open target
of `B`; none is proved. `Pi_1`- and `Sigma_2`-hardness are the S4 route of
[t3-bounded-class-coverage-obstruction](t3-bounded-class-coverage-obstruction.md) and Theorem 3 of
[b4-a-admission-t3-coverage-or-hardness](b4-a-admission-t3-coverage-or-hardness.md). The program
holds them as `RED_halting_reduction` and `RHO_unconditional_hardness`. So **Theorem 4's
characterisation is proved and its right side is open**; no unconditional impossibility for
rational starts is available from these facts.

## 6. Theorem 5: the unconditional impossibility is for program inputs, and it holds

The stronger, available statement is about starts handed over as **approximation programs**
(Type-2). This is the setting of note 5 sections 1 to 2a and of note 25.

**Theorem 5 (J6, note 25; hand proof read, not machine-checked).** There are rational masses and
a rational level (energy and angular momentum) and a one-parameter family of rational starts
`t |-> x_t` on that level, computable in `t`, such that:

* a computable parameter `t_0*` gives a start of kind `B` (no hit, `E < 0`, no escape);
* there are computable parameters `t_n` giving starts of kind `O` (unbounded returns, every
  distance staying above `1/1000`, all in `X`), arbitrary close to `t_0*`;
* for every machine `M` the map `M |-> x(M)`, where `x(M) = x_{t(M)}` and the parameter is
  `t(M) = t_0*` if `M` never halts and `t(M) = t_n` if `M` first halts at step `n`, is a
  **program** computing a start in `X`, with `x(M) in O` iff `M` halts.

Hence **no program-input method decides the kind on `X`**: composing it with `M |-> x(M)` would
decide `K` (J2). *Proof.* The construction is note 25: section 1 makes the bounded parameter and
the discrete family of unbounded-return parameters on one level with the physical invariants
fixed; sections 2 to 3 the nested choices and the approximation program (`run M for j+2 steps`).
Both branches are checked in `X` (no hit, no positive-speed escape). The composition is the
transfer of Proposition 4.1. QED.

This is the honest reading of "it would give a halting machine": the halting machine exists for
starts given as programs. Note 5 Theorem 3 (weaker, general) gives the same over an interval
whose one end leaves `X`; note 25 is the version that stays in `X`. The program records the
transfers (`a_decision_method_composed_with_the_reduction_decides_the_reduced_set`) and the join
as `program_input_impossibility`.

## 7. Theorem 6: the precise obstruction -- the impossibility does not transfer to rationals

Let **Prog** be "a method on program inputs decides the kind on `X`" and **Rat** the same for
rational starts. `Prog => Rat`: a program-input method restricted to (constant programs for)
rational starts is a rational method. The converse is the content of the lemma's target.

**Theorem 6 (non-transfer; elementary, self-contained).** `Rat => Prog` is **false** in general;
moreover `not Prog` does **not** imply `not Rat`. *Proof.* Consider a promised kind that is `B`
at every rational point and `O` at every irrational point of a connected piece. The constant
function `x |-> B` is a rational-start method, correct and computable. But no Type-2 machine
decides this kind: deciding it is deciding rationality, and any program-input method must be
continuous on a connected piece, hence constant there, hence wrong on one side (the flip argument
of note 5 Theorem 2). So a function can be computable on the rationals while not being a
program-input method. In particular `not Prog` gives no `not Rat`. QED.

**Consequence for this lemma.** Theorem 5 is a genuine impossibility, but it is an impossibility
about program inputs; it does **not** settle rational starts. The rational statement is exactly
Theorem 4's right side, "some kind is not `Sigma_1 rel X`", which remains open. The gap between
the two is a real, named arithmetic step, not a technicality:

* note 24 (Claim, read): "There also exist computable parameters giving bounded motions. We have
  **no proof that any bounded parameter is rational**"; its rational parameters give *escape*
  (outside `X`), not the `O` kind;
* note 25 section 3 (read): "... does **not** give such a reduction with ordinary fractions as
  the input. The missing step for Leaf B remains an **arithmetic** one on this family";
* [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 2 (read): "M1 is `Sigma_2`-hard on computable starts
  but rational starts are uncovered".

So the previous file's route (a reduction `M |-> x_M` into **rational** starts) is exactly the
missing arithmetic statement, and the computable-start impossibility cannot replace it. This is
the precise obstruction: **to settle the lemma for rational starts one must exhibit a rational
start of kind `O` (and a computable infinite family, `(EX)`/`(EXC)`), or exhibit the flow as a
universal machine on finite rational data (`TAIL`) -- none of which the notes supply.** The
program models the logic of the non-transfer on a finite promise
(`a_rational_part_method_need_not_be_a_program_method`).

## 8. Completeness is the open coverage statement

By Theorems 1, 2(d), 4: T3; each kind `Sigma_1 rel X`; every `x in X` has a finite witness of
its kind; `D` is total on `X`; admission is decidable -- are the same. **This is open.** Two
named frames pin it (J11).

**The P branch (`L5'`).** The quoted theorems **Q_P** (a P orbit enters the local stable set of
parabolic infinity, a real analytic hypersurface of the level) and **Q_T** (transverse homoclinic)
are **not read**. Under them, t2 Theorem 5 (box-and-variety dichotomy), Theorem 7 and Corollary
5.1 give: an accepted P witness uses an invariant real algebraic variety `V_0` through `x`, of
codimension at least 2 in the level, with `V_0` near `x` inside the stable manifold `W^s`.
**`L5'`** asks whether such a `V_0` exists through some rational `P` start; open. If Q_P, Q_T
hold and `L5'` fails, no P witness of the t2 class exists for any rational P start -- provided a
rational P start exists, which is itself open. So `L5'` is a *necessary* condition for the P
branch, not sufficient.

**Off the standard strata (`H0(M_c)`).** Let `M_c` be the level of all classical integrals.
**`H0(M_c)`**: no rational start of `X` has its orbit Zariski-dense in `M_c`. Under `Her(M_c)`
(reduced Herman on the level) and the relative openness condition `OC-rel`,
[CORE-c4-t3](CORE-c4-t3.md) records the exact equivalence: T3-BV total on rational starts iff
`H0(M_c)` iff the hit-or-escape dovetail is total off the strata. Open. Caveat (CORE-c4-t3
section 4.3): the equivalence is for **lifted-rational** starts (all mutual distances rational);
`X n Q^N` is larger and includes starts with irrational distances, which no leaf in that frame
covers. So `H0(M_c)` is the exact statement **in that frame**, not for all rational starts.

**Conclusion.** In the language of the decidable-separation frontier, admission is decidable iff
a computable separation exists iff the three kinds collapse to `Delta_1 rel X` (Theorem 1). It is
open; within the two known frames it is exactly `L5'` (P) and `H0(M_c)` (off the strata). T3 must
also satisfy H_S (soundness) and H_X (disjointness); without H_X a sound verifier could certify a
second "true" answer, and without H_S the returned answer need not be the kind.

## 9. Two corrections carried from `r35`

**(a) The coverage obstruction is ill-posed as worded** (J10).
[t3-bounded-class-coverage-obstruction](t3-bounded-class-coverage-obstruction.md) proves, with
the divergence theorem and the analyticity of the acceleration off collisions: Theorem 1, no
finite union of closed boxes (or polytopes) with nonempty interior is forward invariant for the
flow, in any linear coordinates; Theorem 3, an "open-type" scheme (interval arithmetic with
strict inequalities) certifies only the interior of the real bounded set `B_R`. Hence the earlier
certificate class "invariant set of finitely many validated boxes" is **empty for every start**:
the question "does every rational start in `B` have a box certificate" is ill-posed (the answer
is no, and it says nothing about `B` being r.e.). The corrected open statements are S3 to S6 of
that leaf.

**(b) The negative-energy zero-measure claim is refuted** (J10).
[t3-negative-energy-zero-measure-exceptional-set](t3-negative-energy-zero-measure-exceptional-set.md)
refutes "an exceptional set of zero measure cannot contain every rational point": its Proposition
B builds an exceptional set containing every rational point with complement of measure at least
`1/2`, or null with no rational point; measure zero is neither necessary nor sufficient. Its
Theorem C and Corollary D: a finite scheme of semialgebraic certificates cannot cover a
Zariski-dense set of rational points of a nowhere-dense fate. The corrected sentence (also in
[b4-a-admission-t3-coverage-or-hardness](b4-a-admission-t3-coverage-or-hardness.md) section 7):

> Exceptional sets of zero measure can contain every rational point of a **non-open** piece, but
> not of an open piece; and a closed nowhere-dense null invariant set can carry a Zariski-dense
> set of rational starts that no box-and-variety scheme accepts.

## 10. What `r35` now resolves, and what stays open

1. **"Only necessity is proved."** Fixed: Theorem 1 proves the full equivalence, in the exact
   relative-to-`X` form, with the constructive dovetail and the separation form. The program
   exhausts both directions on small finite models.
2. **"The halting reduction is reduced not proved."** Resolved exactly: an unconditionally
   proved impossibility is available **for program inputs** (Theorem 5); the **rational** version
   is exactly `Sigma_2`-hardness / `Pi_1`-hardness / `(RED)`, all open (Theorem 4), and the
   computable-start facts do not transfer (Theorem 6, with the arithmetic step named). The
   unconditional rational assertion is refused as unproved.
3. **"The coverage obstruction is ill-posed as stated."** Corrected (Section 9a): box invariance
   is vacuous, open-type schemes certify only `int B_R`, the precise open statements are S3 to S6.
4. **"The negative-energy zero-measure set was refuted."** Carried and corrected (Section 9b).

**Net.** Admission is **semidecidable** (certificate existence is r.e.; Theorems 2, 3). It is
**decidable iff a computable separation exists iff coverage holds** (Theorem 1 with Theorem 2(d)),
which is open; within the known frames coverage is exactly `L5'` (P) and `H0(M_c)` (off the
strata). The obstruction that would make the separation fail is `Sigma_2`-hardness of a kind or
a `co-H` reduction (Theorem 4, Prop 4.2), not "halting alone": the computable-start reduction is
unconditional (Theorem 5) but says nothing about rationals (Theorem 6). `H_S`, `H_X` and the
`(RED)`-route are named. **`strict_closed = false`.**

## 11. The program, its sorries, and the checks run

`uv run chemlean three_bodies/leaves/b4-a-admission-t3-semidecision.chem.py` prints:

    not finished (22 theorems; resting 10 on sorry)

`uv run chemlean --sorries ...` lists exactly these ten, in order:

1. `textbook_recursion_theory` -- J2 (Post). Quoted; no text opened.
2. `flow_size_computable_on_X` -- J4 of t3-necessary (the `Sigma_2` class table); not used by
   Theorems 1 to 4.
3. `H_X_answer_disjointness` -- disjointness of the answers for the repository's kind words;
   read, not proved.
4. `H_S_verifier_soundness` -- t1 soundness of the verifier list.
5. `RED_halting_reduction` -- `(RED)`: open.
6. `program_input_impossibility` -- Theorem 5 (note 25's hand reduction into `X`; hand estimates,
   not machine-checked).
7. `RHO_unconditional_hardness` -- `Pi_1`- or `Sigma_2`-hardness of a kind: open.
8. `L5prime_P_witness_existence` -- `L5'`: open.
9. `H0_Mc_no_zariski_dense_rational_orbit` -- `H0(M_c)`: open.
10. `T3_coverage_on_X` -- completeness: open; its named forms in the known frames are `L5'` and
    `H0(M_c)`.

The twelve non-sorry theorems are finite exact exhaustions or logical transfers; they are
evidence for the hand proofs, not a replacement, and none is a statement about the flow. No
`sorry` is discharged by cases. A float run is not used. `ruff check` and `ruff format --check`
pass on the program. The full suite, `pytest` and `general_theorem.chem.py --sorries` were not
run; no file outside the two assigned paths was changed.

## 12. Verdict

**Status: reduced.** Proved by hand: Theorem 1 (the equivalence, the separation form, both
directions), Theorem 2 (the dovetail semidecision and the runtime correction), Theorem 3 (finite
checkability), Theorem 4 (the exact undecidability characterisation, and the `(RED)` /
hardness sufficient conditions), Theorem 5 (the unconditional impossibility for program inputs),
Theorem 6 (the non-transfer obstruction), Proposition 0, and the corrections of Section 9. Open
and named: the rational-start statement (exactly some kind not `Sigma_1 rel X`), `(RED)` and the
hardness alternatives, `L5'`, `H0(M_c)`, `H_S`, `H_X`. The admission predicate is semidecidable;
its decidability is exactly the existence of a computable separation, which is the open coverage
question, and no unconditional impossibility for rational starts is available. `strict_closed =
false`.
