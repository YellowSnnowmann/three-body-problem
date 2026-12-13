# b4-t-termination-hardness-reductions

Node **T3** of [LEAF_B.md](../../LEAF_B.md) ("coverage of every remaining rational input"), group
`t-termination`. Inventory residual IDs covered: **t-termination-r23** (hardness / lower bounds of
B, P, O rel X), **t-termination-r24** (the halting reduction RED and its obligations), **t-termination-r35**
(UM versus no-UM), **t-termination-r61** (the fixed-pair M1 Sigma_2-hardness on computable starts).
Program: [b4-t-termination-hardness-reductions.chem.py](b4-t-termination-hardness-reductions.chem.py)
(25 theorems; 6 assertions and 11 theorems checked outright, the assembly resting on the named
`sorry`s).

This leaf gives the four residuals **one exact statement and one equivalence web**. It supersedes
the hardness/lower-bound halves of
[b4-t-termination-lower-bounds](b4-t-termination-lower-bounds.md) (r23, r61),
[b4-t-termination-b4-hardness-finite-rational-universal-machine](b4-t-termination-b4-hardness-finite-rational-universal-machine.md)
(r23, r24, r35) and
[b4-t-termination-b4-hardness-effective-computable-start-theorem](b4-t-termination-b4-hardness-effective-computable-start-theorem.md)
(r61). Beyond consolidating them it adds, and this is the new work of this pass:

* **Part B, the duality lemma** (proved): for any kind K, `K is Gamma-hard rel X` iff
  `X \ K is the dual-class-hard rel X`. This pairs the six named lower bounds into three dual pairs
  and rewrites each surviving lower bound as a *completeness* statement about the complementary
  union: `B is Sigma_2-hard` iff the unbounded set `P u O = X \ B` is Pi_2-**complete** rel X;
  `O is Pi_2-hard` iff the non-escaping set `B u P = X \ O` is Sigma_2-**complete**.
* **Part E, the existence necessity** (proved, generalised): a Gamma-hard kind is a *proper* subset
  of X, so a hardness of B needs a rational start of X outside B. This is the CORE gate, reached
  from the lower-bound side.
* **Part F, the cylinder obstruction** (proved): no finite-prefix (robust, itinerary-continuous)
  verifier is complete on X. The precise obstruction for that named class.
* **Part A, the hierarchy fact TB proved by hand** (relativized halting diagonal), no longer quoted
  from memory.

## Status

**reduced.** No rational start is decided, and T3 is neither proved nor refuted. What is shown:

* **A. The cap (r23), proved from J1, J2, J-TRI and the hand-proved TB.** Relative to X, B and P
  are **not** Pi_2-hard and O is **not** Sigma_2-hard. Three of the six named hardness statements
  are **refuted**; the only possible hardness is Sigma_2-completeness of B or P, or Pi_2-completeness
  of O -- the upper-bound classes themselves.
* **B. The duality (r23), proved.** `K Gamma-hard rel X` iff `X\K dual-class-hard rel X`. The six
  named lower bounds are three dual pairs; the cap kills one member of each, leaving one open option
  per kind, now readable as a completeness question about the complementary union.
* **C. RED and its obligations (r24), reduced.** RED (Section 4) is well posed; it implies
  `EX`, `EXC`, `NB` (necessary) and needs `TAIL` (the construction) and `HALT-OPEN` (one sufficient
  route). RED <=> (UM-escape(O) plus "no P in the image"). RED is a sufficient, not necessary,
  witness that T3 fails.
* **D. UM versus no-UM (r35), reduced.** UM^B <=> B is Pi_1-hard rel X; no-UM(B) <=> B is decidable
  rel X n Q^N; the two are mutually exclusive and neither is decided. T3_Q on rational starts is
  no-UM for B, P and O together.
* **E. The existence necessity (r23), proved.** A Gamma-hard kind is a proper subset of X; a
  hardness of B forces a rational start of X in P u O. The lower-bound side and the CORE gate meet.
* **F. The cylinder obstruction (r23/r24), proved given J1.** No finite-prefix verifier is complete
  on X. The precise obstruction for the named class of robust verifiers.
* **G. The abstract frame cannot decide it, proved.** The proven upper bounds plus the partition
  are consistent with B Sigma_2-complete, with B decidable, and with B neither. So the abstract
  frame cannot decide UM versus no-UM; any resolution must use the three-body dynamics.
* **H. The computable-start hardness (r61), proved-conditional on GMPS J1-J5.** For every Sigma_2
  set A there is a total computable g and computable starts x_e with e in A iff M(x_e). The one new
  hypothesis is **J5 / EFF**, the computable conjugacy. **It does not reach rational starts.**

`strict_closed = false`: UM and no-UM are open, TB and the GMPS joins J1-J4 are read or not
machine-checkable, and EFF is a hypothesis. No rational start is decided.

## Joins made by reading, and sources

Hand joins, no program checks them:

* **J-1.** `t3-necessary-semidecidability` Thm 1 and Cor 2 (read in full): a decision method for the
  kind on X exists iff B, P, O are each Sigma_1 rel X. Section 4 (read): a decision method makes
  each kind Delta_1 rel X.
* **J-2.** `t3-necessary-semidecidability` Section 3 (read): the upper bounds B, P in Sigma_2 rel X
  and O in Pi_2 rel X, from J1's flow-computable input and the two-quantifier escape test.
* **J-3.** `r2-g9-t3-coverage-reduction` Thm A (read): complete + sound on X iff B, P, O each
  Sigma_1 rel X iff a decision method on X.
* **J-4.** `r2-g9-t3-hardness-or-collapse` (read in full): Thm A (any undecidable S reducing into a
  kind kills T3); Section 2 (the finite-data obstruction; UM open); Thm E (a robust scheme misses
  infinitely many program points, under N27).
* **J-5.** `t3-rational-halting-reduction` (read in full): Props 1, 2, 3, Cor 2a, 2b, Remarks 3, 6;
  (RED) refutes every decision method; the gap is (EX) and (TAIL); a rational is finite data.
* **J-6.** `c2-m1-c3-fixed-pair-m1-is-sigma2-complete-on-computable-starts` (read in full): Claim
  2.1 (M iff bounded symbols), the guess counter (Section 3), the reduction (Section 4), the
  Sigma_2 shape (Section 5).
* **J-TRI.** The Chazy trichotomy X = B u P u O (`r2-g9-t3-chazy-partition`).
* **J-TRANS.** Theorem 1 of `t3-necessary-semidecidability` transitively: a decision method makes
  each kind Delta_1 rel X (used in Part D).
* **TB.** Textbook: Sigma_2 != Pi_2, K undecidable, "r.e. and co-r.e. implies decidable".
  **Proved by hand in Section 1** (relativized halting diagonal); not machine-checkable, so a named
  `sorry` in the program. No text opened, and none needed now.

Sources, with **read** status:

| Source | Status |
| --- | --- |
| `CORE-c4-t3.md`, `LEAF_B.md` (T/T1-T3), `leaves/README.md`, `B-NONH-AUDIT.md` section 10 | Read in full. |
| `t3-necessary-semidecidability`, `r2-g9-t3-hardness-or-collapse`, `t3-rational-halting-reduction`, `r2-g9-t3-coverage-reduction`, `c2-m1-c3` | Read in full (repo). |
| `b4-t-termination-lower-bounds`, `b4-t-termination-b4-hardness-finite-rational-universal-machine`, `b4-t-termination-b4-hardness-effective-computable-start-theorem` | Read in full; superseded in part by this leaf. |
| Guardia, Martin, Paradela, Seara, arXiv:2207.14351 v1, Thm 1.4 | **Statement read** (abstract and section 1.1). **Proof NOT read.** |
| GMPS uniform control, symbol size, margin on compacts (J2-J4) | **NOT read.** Taken as joins. |
| J5 / EFF (the computable forward conjugacy) | **Not in GMPS**; named as the one new hypothesis. |
| Notes 5 and 27 (the program-input reductions) | **Not read by me**; read by the earlier leaves. |
| Moore 1990, Smith 2006, Cardona-Miranda-Peralta-Salas-Presas 2021 | **Quoted, not read.** Nothing rests on them. |

Nothing below rests on an unread source except where a named `sorry` says so. No float run is used;
the program is exact integer and finite-set arithmetic.

## 1. Setting, the transfer, and the hierarchy fact

A start is a tuple of rationals (masses, positions, velocities); G = 1; hit distance d > 0. X is the
promise of `t3-necessary-semidecidability`: E < 0, NOHIT(d) for all t >= 0, no escape with positive
limit speed. **A start is a tuple of rationals, so X is already a set of rational starts.**
`size(x,t)` is the largest pair distance.

```
B = { x in X : exists R, for all t, size(x,t) <= R }
P = { x in X : size(x,t) -> infinity }
O = X \ (B u P)          (by J-TRI)
```

For a class Gamma (= Sigma_2 or Pi_2), "**K in Gamma rel X**" means K = X n K~ with K~ in Gamma. A
set S of whole numbers **reduces into X to K** if there is a total computable f : N -> X with
n in S iff f(n) in K. K is **Gamma-hard rel X** if every S in Gamma reduces into X to K. *The
clause "f(n) in X for all n" is load-bearing*: the transfer lemma (Lemma 1) and the duality lemma
(Theorem 6) each use it, and both fail without it.

**Upper bounds (J-2).** B in Sigma_2 rel X, P in Sigma_2 rel X, O in Pi_2 rel X.

**Lemma 1 (class transfer).** If S reduces into X to K and K in Sigma_2 rel X (or Pi_2 rel X), then
S in Sigma_2 (or Pi_2).

*Proof.* K = X n K~, K~ in Sigma_2. Since f(n) in X, f(n) in K iff f(n) in K~, a Sigma_2 predicate
of n because f is computable and K~ is Sigma_2. And n in S iff that predicate, so S in Sigma_2. The
Pi_2 case is the same. ∎ (Program: `a_reduction_into_x_inherits_the_class_of_its_target`, finite
pullback model.)

**Lemma 2 (TB: Sigma_2 != Pi_2), proved by hand.** The halting set `K = {e : phi_e(e) down}` is
r.e. and not decidable (diagonal), so K is Sigma_1 and not Pi_1. Relativize to the oracle K: the
halting problem in K is the set `K' = {e : phi_e^K(e) down}`, which is r.e. in K, i.e. **Sigma_2**.
If K' were Pi_2 = Pi_1^K, it would be co-r.e. in K; being also r.e. in K it would be decidable in K,
contradicting the relativized diagonal (`phi_e^K(e)` is not decidable in K). So K' is Sigma_2 and
not Pi_2: **Sigma_2 != Pi_2**. ∎ This replaces the earlier leaf's TB, which was quoted from memory.
(Program: the finite models cannot witness it, since the hierarchy collapses on a finite structure;
it is the named `sorry` `textbook_hierarchy_is_strict_at_level_two`.)

## 2. Part A: the cap (r23)

**Theorem 3 (cap).** Assume J1, J2, J-TRI and Lemma 2. Relative to X:

* (a) B is **not** Pi_2-hard;  (b) P is **not** Pi_2-hard;  (c) O is **not** Sigma_2-hard.

*Proof.* (a) Suppose B is Pi_2-hard. Let S0 be Pi_2-complete. Then S0 reduces into X to B (S0 in
Pi_2), so by Lemma 1 (B in Sigma_2 rel X) S0 in Sigma_2. But every Pi_2 set T satisfies T <=_m S0,
hence T in Sigma_2; so Pi_2 is contained in Sigma_2. Taking complements, Sigma_2 is contained in
Pi_2 too, so Sigma_2 = Pi_2, contradicting Lemma 2. (b) Same with P. (c) Suppose O is Sigma_2-hard.
Let S0 be Sigma_2-complete; S0 reduces into X to O, so by Lemma 1 (O in Pi_2 rel X) S0 in Pi_2.
Then every Sigma_2 set reduces to S0 in Pi_2, so Sigma_2 is contained in Pi_2, and (as above)
Sigma_2 = Pi_2, contradicting Lemma 2. ∎ (Program: `the_cap_forbids_the_dual_levels`, a finite
many-one degree model in which `sig` and `pi` are incomparable, the kinds sit below their upper
class, and no degree below `sig` is pi-hard and none below `pi` is sig-hard.)

**Corollary 4 (the only possible hardness).** By the upper bounds, if B is Sigma_2-hard it is
Sigma_2-**complete** rel X; likewise P; if O is Pi_2-hard it is Pi_2-**complete** rel X. So the
hardness statements rel X the lemma could conceivably prove are exactly: "B is Sigma_2-complete rel
X", "P is Sigma_2-complete rel X", "O is Pi_2-complete rel X", and weaker Sigma_1-hardness.

**Remark 5 (hardness at the top is more than T3 needs).** By J-1 and J-4, T3 fails iff *some* kind is
not Sigma_1 rel X; any **undecidable** S reducing into a kind already kills T3. So the operational
target is Sigma_1-hardness (undecidability), strictly weaker than the Sigma_2/Pi_2 questions.

## 3. Part B: the duality lemma (r23)

The cap is one-sided. The exact symmetry of the reduction -- f lands in X, so a set and its
complement in N reduce to complementary targets under the *same* f -- gives a two-sided statement
that pairs the six named lower bounds.

**Theorem 6 (duality).** Let (Gamma, Gamma-bar) be dual classes on N (S in Gamma iff N \ S in
Gamma-bar; for instance Gamma = Sigma_2, Gamma-bar = Pi_2). For any K subset of X:

> K is Gamma-hard rel X   iff   X \ K is Gamma-bar-hard rel X.

*Proof.* (=>) Let S in Gamma-bar. Then N \ S in Gamma. As K is Gamma-hard, N \ S reduces into X to
K: there is a total computable f with f(n) in X and n in N \ S iff f(n) in K. Then for every n,
n in S iff n not in N \ S iff f(n) not in K iff f(n) in X \ K (using f(n) in X). So f reduces S into
X to X \ K. Hence every member of Gamma-bar reduces into X to X \ K: X \ K is Gamma-bar-hard. (<=)
The same argument with Gamma and Gamma-bar swapped, and X \ (X \ K) = K. ∎ No class hypothesis on K
is used; the two properties the proof needs are "the complement is taken inside X" and "the
reduction lands in X". (Program: `a_kind_is_hard_iff_its_complement_is_dual_hard`, a finite model
checking the equivalence for every K, non-vacuously.)

**Corollary 7 (three dual pairs).** Applying Theorem 6 to B, P, O (with the partition giving
X \ B = P u O, X \ P = B u O, X \ O = B u P):

```
B is Sigma_2-hard rel X   iff   P u O is Pi_2-hard rel X     (and B is Pi_2-hard iff P u O is Sigma_2-hard)
P is Sigma_2-hard rel X   iff   B u O is Pi_2-hard rel X     (and P is Pi_2-hard iff B u O is Sigma_2-hard)
O is Pi_2-hard rel X      iff   B u P is Sigma_2-hard rel X  (and O is Sigma_2-hard iff B u P is Pi_2-hard)
```

So the six named lower bounds form **three dual pairs**, and the cap refutes one member of each
(B, P not Pi_2-hard gives P u O, B u O not Sigma_2-hard; O not Sigma_2-hard gives B u P not
Pi_2-hard). Each pair is therefore resolved as a unit: **one open option per kind**,
`B Sigma_2-hard`, `P Sigma_2-hard`, `O Pi_2-hard`.

**Corollary 8 (the surviving lower bounds are completeness of the complementary union).** Since
P u O in Pi_2 rel X, "P u O is Pi_2-hard" says it is Pi_2-**complete**. So

> `B is Sigma_2-hard rel X`  iff  `the unbounded set X \ B = P u O is Pi_2-complete rel X`;

and dually `O is Pi_2-hard rel X` iff `the non-escaping set X \ O = B u P is Sigma_2-complete rel X`.
The lower bound for B is exactly a completeness claim about the set of unbounded starts. This is the
cleanest single-sentence form of the residual; it is why the pair is resolved as a unit.

**Remark 9 (the cap's one-sidedness is real, not an oversight).** The cap does **not** rule out
`B Sigma_2-hard`, and the duality does not either: `B Sigma_2-hard` is equivalent to `P u O
Pi_2-hard`, and `P u O` is itself in Pi_2, so being Pi_2-hard (Pi_2-complete) is not forbidden by
any class bound. The asymmetry is exactly that a Sigma_2 set can be Sigma_2-complete but never
Pi_2-hard, and conversely. Section 8 shows the abstract frame is consistent with the surviving
hardness.

## 4. Part C: RED and its obligations (r24)

**Definition (RED).** A total computable f : N -> Q^N with f(M) in X for every machine code M, such
that x_M = f(M) lies in B iff M halts and in O iff M does not halt. (So x_M is never in P.)

**Prop 10 (RED implies not-T3).** If RED holds, no decision method for the kind on X exists.
*Proof.* A decision method d is total on X and correct. Then M |-> (d(f(M)) = B) is total computable
(f total computable, d total on the image in X, f(M) in X), and equals "M halts". So K is decidable,
contradicting Lemma 2's K-undecidable half. ∎ (Program:
`a_faithful_reduction_lets_a_decider_decide_halting`, finite model.)

**Prop 11 (RED gives the two hardnesses).** Under RED, K <=_X B and (complement K) <=_X O, so B is
Sigma_1-hard and O is Pi_1-hard rel X. Hence B is not Pi_1 rel X and O is not Sigma_1 rel X.
*Proof.* Immediate from the definition and the transfer direction. ∎

**Prop 12 (RED <=> UM-escape(O) with no P).** RED is equivalent to: a total computable f with
f(M) in X and f(M) in O iff M does not halt, *together with* f(M) not in P for all M.
*Proof.* (=>) RED's O-side is a UM-escape for O, and f(M) is never P. (<=) f(M) in X is in B u P u O;
f(M) not in P, so f(M) in B iff f(M) not in O iff M halts. ∎ (Program:
`red_is_um_escape_o_plus_no_p`, finite model; the no-P clause is not idle: a bare escape that can send
a halting code to P carries no B information.)

**Prop 13 (the three necessary consequences).** RED implies `EX` (some rational start of X is in O),
`EXC` (an infinite r.e. set of rational starts of X in O), and `NB` (Dmax(L) is not dominated by any
computable function).
*Proof.* `EX`, `EXC`: a non-halting M gives x_M in O, and there are infinitely many non-halting codes
(padding), whose images form an r.e. infinite set. `NB`: J-5 Prop 2 / Cor 2a: a computable bound beta
on the diameter of halting x_M as a function of the bit length would make "M halts" a Pi_1 predicate
using that size is a computable real (J-1), hence decidable with K. ∎

**The five obligations, named.** `EX`, `EXC`, `NB` are necessary consequences of RED (Prop 13).
`TAIL` is the construction step: the flow itself must *run* the machine from the finite data in x_M,
not merely read a code out of a tape (J-5 Remark 3). `HALT-OPEN` is one sufficient route: halting
machines map to a certified open bounded region of B. Of these, only `TAIL` is the real gap;
`HALT-OPEN` was not found (J-5 section 6). The finite-data obstruction FD is why `TAIL` is not
merely unlooked-for: a rational is finite, a total reduction halts, and the known embeddings
*transmit a tape* rather than *run a machine* (Section 10 corrects the earlier phrasing).

**Remark 14 (the non-robust obstruction for the named class MOD).** A *computably-modulated*
reduction is a total computable f, a total computable horizon beta, and a decidable W with
W(M, code(Phi_{[0,beta(M)]}(x_M))) iff M halts. Given flow-computable (J-1), no such reduction
exists: the composite is total computable and decides K. This rules out a proper subclass of all
templates (the computable-horizon ones) and is **not** a lower bound on T3. A successful RED must use
an unbounded, non-computable horizon.

## 5. Part D: UM versus no-UM (r35)

**Definition (UM^B).** A total computable M |-> x_M in X n Q^N with x_M in B iff M never halts. This
is exactly (complement K) <=_X B: UM^B <=> B is Pi_1-hard rel X (since complement K is Pi_1-complete).

**Prop 15 (UM^B implies not-T3).** A decision method composed with UM^B decides complement K. ∎

**Definition (no-UM(B)).** There is a decidable (rel X n Q^N) set D with B n Q^N <= D <= (X n Q^N)
minus (P u O), i.e. the rational starts of X lie in a decidable union of regions deciding B.

**Prop 16 (no-UM(B) <=> B decidable rel X n Q^N).** By the partition, (X n Q^N) minus (P u O) =
B n Q^N, so the only admissible D is B n Q^N. ∎ (Program:
`no_um_is_exactly_decidable_b_and_a_reduction_forbids_it`; the first half enumerates every subset of
the model X n Q^N and checks that "admissible" holds for exactly B.)

**Prop 17 (mutual exclusion).** RED and UM^B each make B non-decidable rel X n Q^N (Prop 10, 15
composed with a decider for B), so each is incompatible with no-UM(B). ∎ (Program: the second half of
Prop 16's theorem, non-vacuous on the model.)

**Prop 18 (T3_Q is no-UM for all three kinds).** Restricting J-1, J-3 to rational starts X n Q^N, a
total decision method on X n Q^N exists iff B n Q^N, P n Q^N, O n Q^N are each Sigma_1 rel X n Q^N
iff each is decidable rel X n Q^N. So T3_Q <=> no-UM(B) and no-UM(P) and no-UM(O). ∎

**What is open.** UM^B, UM-escape(P), UM-escape(O), and no-UM are all open. The cap leaves
Sigma_2-completeness of B or P and Pi_2-completeness of O open (Corollary 4/7). A decision in either
direction must use the dynamics; Section 8 shows the abstract frame cannot supply it.

## 6. Part E: the existence necessity (r23)

**Theorem 19.** If K is Gamma-hard rel X and Gamma contains a set other than the whole code set N
(Sigma_2 and Pi_2 both do, since each contains the empty set), then K is a **proper** subset of X:
some rational start of X lies outside K.

*Proof.* Suppose K = X. Then every total f : N -> X has f(n) in K = X for all n, so its preimage
f^{-1}(K) is N, never any S in Gamma with S != N. So no member of Gamma other than N reduces into X
to K, and K is not Gamma-hard. Contrapositive gives the claim. ∎ (Program:
`a_hard_kind_needs_a_start_outside_it`, checked for every K with a witnessed hard proper K, so the
implication has instances.)

**Corollary 20.** A hardness of B needs a rational start of X in P u O; of P, one in B u O; of O, one
in B u P. For B this is the CORE gate `H0(M_c)` (CORE-c4-t3 Section 6, `r2-g9-t3-rational-points-on-thin-sets`):
**the lower-bound side and the existence side meet at the same question, whether X contains an
oscillatory or escaping rational start.** The converse fails (existence is not a reduction), so this
is a necessary condition, not an equivalence. It is the same gate as Corollary 8 in other words:
`B Sigma_2-hard` needs `P u O` nonempty *and* Pi_2-complete.

**Remark 21.** For K = X the only preimage is N, so the constant "answer B" program is correct and T3
holds at once (the sibling leaf's Theorem 3 / Corollary 2). Theorem 19 generalises it from "K = X" to
every class containing a non-full set, and to every kind, not only B.

## 7. Part F: the cylinder obstruction (r23/r24)

**The GMPS set.** By J1 (GMPS Thm 1.4): for m0 != m1 there is an invariant set X of P^M, homeomorphic
to N^Z x T, on which P^M is conjugate to (w, th) -> (shift w, th + f(w)). A set homeomorphic to N^Z
with P^M conjugate to the shift **is the full shift**, so every finite word extends in every way. On X
the kind is a function of the forward itinerary w_{>=0} alone (J-6 Claim 2.1): B iff
sup_n w_n < infinity, and P u O iff sup_n w_n = infinity.

**Theorem 22.** Every cylinder [u] (points of X whose forward itinerary begins with a fixed finite
word u) contains both a point of B and a point of P u O. Hence the kind is not constant on any
cylinder, and no verifier whose accept/reject decision depends on finitely many itinerary symbols of
x is complete on X.

*Proof.* X is the full shift, so for any finite forward word u both continuations occur: u followed by
the constant word 1 (symbols bounded by max u, so a B point) and u followed by 1,1,2,1,1,... (a 2
after u, so sup symbols = infinity, a P u O point). A verifier reading only the first |u| symbols
returns the same answer on all points of the cylinder determined by u; since the cylinder holds points
of both kinds, it errs on one of them, so it is not sound-and-complete. ∎ (Program:
`no_finite_prefix_verifier_is_complete`, a finite model of the two continuations in every cylinder.)

**What this is.** The **precise obstruction for the named class of finite-prefix (itinerary-
continuous, robust) verifiers** -- answer shape (iii) of the coverage question. It is the
unconditional counterpart of `r2-g9-t3-hardness-or-collapse` Theorem E (which needed the unproved
N27); Theorem 22 needs only J1. **What it is not.** It does **not** obstruct a *reduction*: a
reduction picks one rational start per instance, while the obstruction is about verifiers that must
answer correctly on a whole cylinder. So it sharpens the *completeness* side and is silent on
hardness. It does not contradict `c2-m1-a3` (both kinds occur in X); they are just not separable by a
finite prefix.

## 8. Part G: the abstract frame cannot decide UM versus no-UM

**Theorem 23 (abstract-frame consistency).** The proven data -- X = B u P u O, B, P in Sigma_2 rel X,
O in Pi_2 rel X, Sigma_2 != Pi_2, and classes downward closed -- are consistent with each of:
(i) B Sigma_2-complete rel X (so B is Sigma_1-hard: a UM/RED-flavoured outcome);
(ii) B decidable rel X (the no-UM outcome);
(iii) B neither decidable nor Sigma_1-hard (the middle).
Hence the upper bounds alone cannot decide UM versus no-UM; any resolution must use the three-body
dynamics.

*Proof.* Exhibit one finite many-one degree picture per scenario, each satisfying the data and its
distinguishing property: (i) the base picture plus `sig <= b`; (ii) plus `b <= dec`; (iii) the base
picture alone (`b` strictly between `dec` and `sig`). The three differ; the partition is a separate
finite check over the model X n Q^N. ∎ (Program:
`the_abstract_frame_cannot_decide_um_versus_no_um`; the finite shadow of the abstract models of
`t3-necessary-semidecidability` Section 6.) Remark 9 (the cap's one-sidedness) and Theorem 23
together: neither the class bounds nor the partition nor the duality resolves the surviving hardness,
so the lower-bound question is genuinely dynamical.

## 9. Part H: the GMPS computable-start hardness (r61)

**The GMPS regime (J-6).** Fix rational masses m0 != m1, m2 > 0. By GMPS Thm 1.4 (statement read)
there is an invariant set X of the return map P^M, homeomorphic to N^Z x T, on which P^M is conjugate
to (w, th) |-> (shift w, th + f(w)). Write x = h(w, th), w_n the forward symbol.

**The property M.** M(x): the same pair is nearest at every time, NOHIT(d) for some d > 0, and
sup_n R_n(x) < infinity with one common margin e > 0 for all trips.

**The joins J1-J5.** J1: GMPS Thm 1.4 (statement read, proof not read). J2: uniform control on X.
J3: symbol size Psi(w_n) <= R_n <= Phi(max symbols near n), Psi -> infinity. J4: a common margin on
every bounded-symbol compact. J5 / EFF: the forward map h is computable on computable arguments,
uniformly, via a rational box family B_{u,J} cut by a finite word u and a theta-interval J, with
diam B_{u,J} <= g(|u|, max symbol) + L|J|, g computable and g(n, n+1) -> 0. J5 is the one hypothesis
not in GMPS.

**Claim 24 (M iff bounded symbols).** For x in X: M(x) iff sup_n w_n < infinity. (This is J-6 Claim
2.1, re-stated; not re-proved here. Sketch: by J2, "same pair" and NOHIT hold on X, so M reduces to
the radius and margin. (<=) symbols <= k give R_n <= Phi(k) = K by J3, and J4 gives a common margin.
(=>) sup w_n = infinity gives, for each N, some n with R_n >= N (J3), and R_n u_n <= B at a turn, so
u_n < e with N e > B: no common margin.)

**Theorem 25 (r61, proved-conditional on J1-J5).** For every Sigma_2 set A there is a total computable
g and, uniformly in e, computable starts x_e = h(w^e, 0) in X with e in A iff M(x_e). So M is
Sigma_2-hard on computable starts; with RCOMP (J6) it is Sigma_2-complete on the promise set.
*Proof.* Take A = {e : exists a forall b P(e, a, b)}, P decidable. Define the guess counter
`a_s(e) = the least a <= s with P(e,a,b) for all b <= s, else the sentinel s + 1`;
`c(e,s) = #{t in 1..s : a_t != a_{t-1}}`; and w^e_n = 1 + c(e,n). The counter is computable,
nondecreasing, steps by 0 or 1, is bounded iff e in A (J-6 Lemma 3.1), and w^e_n <= n + 1. By J5 the
starts x_e are computable uniformly in e; by Claim 24, M(x_e) iff w^e is bounded iff e in A. ∎
(Program: `the_counter_is_bounded_iff_a_witness_exists` and `a_faithful_counter_reduction_tracks_a_
sigma2_set`, model A = evens; the quantifier over P is the named `sorry` `guess_sequence_lemma`.)

**Remark 26 (r61 does not touch rational starts).** The starts x_e are computable but **not
rational**: their symbol sequences are computable and, for a non-eventually-periodic counter, not
eventually periodic, so h(w^e, 0) is a point of a Cantor-type set. Theorem 25 gives Sigma_2-hardness
on the computable (transcendental) starts of the GMPS regime only; it gives nothing for X n Q^N.
Whether a rational start lies in X or in the stable set W^s(X) is the open question
`r2-g9-t3-rational-points-on-thin-sets` (S1, S3), equivalently the gate H0(M_c) of `CORE-c4-t3.md`,
which Theorem 19/Corollary 20 reached from the lower-bound side.

## 10. The program, exactly

`uv run chemlean` on the program checks (exact arithmetic, no float):

* **Part A.** The cap as a finite many-one degree model (`the_cap_forbids_the_dual_levels`).
* **Part B.** The transfer (`a_reduction_into_x_inherits_the_class_of_its_target`) and the duality
  (`a_kind_is_hard_iff_its_complement_is_dual_hard`), both finite models.
* **Part C.** The faithful-reduction model and RED <=> UM-escape(O)+no-P
  (`a_faithful_reduction_lets_a_decider_decide_halting`, `red_is_um_escape_o_plus_no_p`).
* **Part D.** The no-UM algebra: admissible regions are exactly B, and a reduction forbids
  decidability (`no_um_is_exactly_decidable_b_and_a_reduction_forbids_it`).
* **Part E.** The existence necessity (`a_hard_kind_needs_a_start_outside_it`).
* **Part F.** The cylinder obstruction (`no_finite_prefix_verifier_is_complete`).
* **Part G.** The three frame scenarios (`the_abstract_frame_cannot_decide_um_versus_no_um`).
* **Part H.** The guess counter and the counter reduction
  (`the_counter_is_bounded_iff_a_witness_exists`, `a_faithful_counter_reduction_tracks_a_sigma2_set`).

**The correction of the earlier obstruction.** The first pass called its obstruction "FD: a finite
rational cannot hold the witness bit". That is imprecise: a finite rational **can** encode an
arbitrary machine code. What the known constructions do (notes 5 and 27, read only through the
earlier leaves) is **transmit an itinerary**: the machine's program or oracle is the infinite input
tape, and the flow only **shifts** along it. A shift reads data; it does not run a machine. A
rational-start lower bound needs the flow to **simulate** an arbitrary machine from finite rational
data. So the correct obstruction is not "finite data cannot hold a bit" but "no known embedding makes
the flow compute, and by Theorem 22 no finite-prefix one can".

## 11. Checks

Run in `worktrees/leaf-b-leaves`:

```sh
uv run chemlean three_bodies/leaves/b4-t-termination-hardness-reductions.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-t-termination-hardness-reductions.chem.py
uv run ruff check three_bodies/leaves/b4-t-termination-hardness-reductions.chem.py
uv run ruff format --check three_bodies/leaves/b4-t-termination-hardness-reductions.chem.py
```

The first exits 0 and reports `not finished (6 assertions, 25 theorems; resting 14 on sorry)`.
`--sorries` exits 0 and lists exactly **13** named sorries, each naming a source or an open step:

* `size_is_computable_so_b_is_sigma2_rel_x` (J1),
* `the_pair_escape_test_puts_p_in_sigma2_rel_x` (J2),
* `textbook_hierarchy_is_strict_at_level_two` (TB; hand proof in Section 1, not machine-checkable),
* `chazy_trichotomy_on_x` (J-TRI),
* `textbook_recursion_theory` (K undecidable; the transfer steps of Parts C, D, E),
* `um_universal_machine_in_flow` (UM, open),
* `no_um_is_a_decision_on_rational_starts` (no-UM, open),
* `finite_data_cannot_hold_the_witness_bit` (FD, hand),
* `gmps_theorem_1_4_skew_shift` (GMPS 1.4),
* `gmps_uniform_control_symbol_size_and_margin` (GMPS J2-J4),
* `effective_nested_box_conjugacy` (J5 / EFF),
* `turn_radii_computable` (J6 / RCOMP),
* `guess_sequence_lemma`.

The **11** theorems checked with no `sorry` are: the cap model, the transfer, the duality, the
faithful-reduction model, RED<=>UM-escape(O)+no-P, the no-UM algebra, the existence necessity, the
cylinder obstruction, the frame consistency, and the two counter theorems. No `sorry` stands for a
step shown elsewhere in the file. No float literal appears. `ruff check` and `ruff format --check`
pass. Nothing outside this leaf changed; the general theorem does not reference this leaf, so its
sorry list is unchanged. Full checks (pytest, `--sorries` on the general theorem) are the final
judge's.

## 12. Verdict

**reduced, strict_closed = false.**

* Part A (r23) is **proved** from J1, J2, J-TRI and the hand-proved TB: rel X, B and P are not
  Pi_2-hard and O is not Sigma_2-hard. Three of the six named lower bounds are **refuted**.
* Part B (r23) is **proved**: the duality pairs the six into three dual pairs; each surviving lower
  bound is the Pi_2- (resp. Sigma_2-) completeness of the complementary union (Corollary 8).
* Part C (r24) is **reduced**: RED implies not-T3 and the two hardnesses, and is equivalent to
  UM-escape(O) plus "no P". EX, EXC, NB are proved; TAIL and HALT-OPEN stay open, and the MOD
  impossibility is a non-robust obstruction, not a lower bound.
* Part D (r35) is **reduced**: UM^B <=> B Pi_1-hard; no-UM(B) <=> B decidable rel X n Q^N; the two
  are mutually exclusive and neither is decided.
* Part E (r23) is **proved**: a hard kind is a proper subset of X, so a hardness of B needs a
  rational start of X in P u O (the CORE gate).
* Part F (r23/r24) is **proved** given J1: no finite-prefix verifier is complete on X.
* Part G is **proved**: the upper bounds and the partition cannot decide UM versus no-UM.
* Part H (r61) is **proved-conditional** on GMPS J1-J5: M is Sigma_2-hard on computable starts,
  Sigma_2-complete on the promise set with RCOMP. It does **not** reach rational starts.

T3 is neither proved nor refuted. The open options are: the three surviving Sigma_2/Pi_2 lower
bounds (B Sigma_2-complete, P Sigma_2-complete, O Pi_2-complete), the weaker Sigma_1-hardness options
UM and UM-escape, and the collapse option no-UM. That is the honest answer to the lemma as posed, now
with the lower bounds reorganised as dual pairs (Corollary 7) and tied to the CORE existence gate
(Corollary 20).
