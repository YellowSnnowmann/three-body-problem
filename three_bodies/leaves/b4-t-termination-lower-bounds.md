# b4-t-termination-lower-bounds

Node **T3** of [LEAF_B.md](../../LEAF_B.md) ("coverage of every remaining rational input"), group
`t-termination`. Inventory residual IDs covered: **t-termination-r23** (hardness / lower bounds of B,
P, O rel X) and **t-termination-r61** (the c2 fixed-pair M1 Sigma_2-hardness on computable starts).
Program: [b4-t-termination-lower-bounds.chem.py](b4-t-termination-lower-bounds.chem.py) (18 theorems;
7 checked outright, 10 named `sorry`s, the assembly resting on those).

This is the **second pass**. It supersedes the hardness halves of
[b4-t-termination-b4-hardness-finite-rational-universal-machine](b4-t-termination-b4-hardness-finite-rational-universal-machine.md)
(r23) and
[b4-t-termination-b4-hardness-effective-computable-start-theorem](b4-t-termination-b4-hardness-effective-computable-start-theorem.md)
(r61), and the first pass of this file. It does not repeat their reductions. It adds three things the
first pass lacked: (a) the cap with its **hierarchy step proved by hand, not quoted**; (b) a **proved
necessary condition** for any hardness of B; (c) a **precise obstruction for a named class of
verifiers** (finite-prefix / itinerant-continuous). It carries the r61 computable-start hardness
forward without re-deriving it.

## Status

**reduced.** No rational start is decided; T3 is neither proved nor refuted. What is shown:

* **A. The cap (Theorem 1, conditional on J1, J2, J-TRI).** Relative to X, B and P are **not**
  Pi_2-hard and O is **not** Sigma_2-hard. Three of the six hardness statements the lemma names are
  **refuted**. The only possible hardness is Sigma_2-completeness of B or P, or Pi_2-completeness of
  O -- the upper-bound classes themselves. The hierarchy step (Sigma_2 != Pi_2) is **proved by hand
  in section 1** (relativized halting diagonal), so Part A rests on no unread source.
* **A2. Both extremes are consistent (Theorem 2).** A model with B decidable and a model with B
  Sigma_2-complete both meet the upper bounds and the cap. So the three surviving hardnesses are
  genuinely **open**, not settled by the partition (matching `t3-necessary-semidecidability` section
  6).
* **C. A necessary condition for hardness (Theorem 3, proved).** If every rational start of X is in
  B (call this **RB**), then no undecidable set reduces into X to B, and in fact T3 **holds** on the
  rational input set (the answer is always B). Hence any hardness of B -- even plain undecidability,
  let alone Sigma_2-hardness -- **implies a rational start of X outside B** (in P u O). RB is open.
* **D. The cylinder obstruction (Theorem 4, proved given J1).** Every cylinder of the GMPS shift
  contains both a bounded and an unbounded itinerary, so the kind is not constant on any finite
  prefix. Hence no verifier that depends on finitely many symbols -- a finite-prefix,
  continuous-in-the-itinerary, or robust scheme -- can be complete. This is a **precise obstruction
  for a named class of verifiers** (the class the robust-certificate leaves build), and it needs only
  J1, not the unproved N27 of the earlier robust-scheme theorem.
* **B. The r61 computable-start hardness (carried, conditional on GMPS).** For every Sigma_2 set A
  there is a total computable g and computable starts x_e in X with e in A iff M(x_e); so M is
  Sigma_2-hard on computable starts. This does **not** reach rational starts (section 5).
* **Open, kept as named `sorry`s.** UM (section 6) and the three surviving hardnesses of Corollary 1.

`strict_closed = false`: UM is open, the three surviving hardnesses are open, and the r61 result rests
on the GMPS joins (read, not proved).

## Joins made by reading, and sources

Hand joins, no program checks them:

* **J-1.** `t3-necessary-semidecidability` Theorem 1, Corollary 2, section 4 (read in full): a decision
  method for the kind on X exists iff B, P, O are each Sigma_1 rel X, and then each is Delta_1 rel X.
* **J-2.** `t3-necessary-semidecidability` section 3 (read): the upper bounds B, P in Sigma_2 rel X and
  O in Pi_2 rel X, from J1 (flow computable) and J2 (the two-quantifier escape test).
* **J-3.** `r2-g9-t3-hardness-or-collapse` Theorem A (read in full): any undecidable S reducing into a
  kind kills T3; Sigma_2/Pi_2 hardness is more than is needed. Section 2 (read): the finite-data
  obstruction; UM open.
* **J-4.** `c2-m1-c3-fixed-pair-m1-is-sigma2-complete-on-computable-starts` (read in full): Claim 2.1
  (M iff bounded symbols), the guess counter, the reduction, the Sigma_2 shape.
* **TB.** Post / Kleene: Sigma_2 != Pi_2. **Proved by hand in section 1** (relativized halting
  diagonal). Not quoted from memory any more; no text opened, because no text is needed.
* **J-TRI.** The Chazy trichotomy X = B u P u O (`r2-g9-t3-chazy-partition`).

Sources, with read status:

| Source | Status |
| --- | --- |
| Guardia, Martin, Paradela, Seara, arXiv:2207.14351 v1, Thm 1.4 and the symbol paragraph | **Statement read** (abstract and section 1.1). **Proof NOT read.** |
| GMPS uniform control, symbol size, margin on compacts (S2-S4) | **NOT read.** |
| S5 (the computable forward conjugacy, EFF) | **Not in the paper**; the paper states existence only. |
| `r2-g9-t3-flow-computable` (turn radii computable, S6) | Read (header); proved-conditional there. |
| Post / Kleene hierarchy theorem | Classical; **proved by hand here**, no text opened. |
| notes/5, notes/27 | Read only as the earlier leaves report them; **not read here**. |
| Soare, *Recursively Enumerable Sets and Degrees* | Named for the hierarchy facts only. **Not opened.** Nothing rests on it. |

Nothing below rests on an unread source except where a named `sorry` says so. No float run is used;
the program is exact integer and finite-set arithmetic. This leaf does **not** depend on the H fleet:
it uses the GMPS joins S1-S7 (a separate fleet's obligation), not H; the scarcity gate `H0(M_c)` of
`CORE-c4-t3.md` is referenced only as an interface, owned by the c4/H fleet.

## 1. Setting; the transfer lemma; the cap

A start is a tuple of rationals (masses, positions, velocities); G = 1; hit distance d > 0. X is the
promise of `t3-necessary-semidecidability`: E < 0, NOHIT(d) for all t >= 0, no escape with positive
limit speed. **A start is a tuple of rationals, so X is already a set of rational starts** -- there is
no larger "real" X below. `size(x,t)` is the largest pair distance.

```
B = { x in X : exists R, for all t, size(x,t) <= R }
P = { x in X : size(x,t) -> infinity }
O = X \ (B u P)          (by J-TRI)
```

For a class Gamma (= Sigma_2 or Pi_2), "**K in Gamma rel X**" means K = X n K~ with K~ in Gamma. A set
S of whole numbers **reduces into X to K** if there is a total computable f : N -> X (necessarily
rational-valued, since X is a set of rational starts) with n in S iff f(n) in K. K is **Gamma-hard
rel X** if every S in Gamma reduces into X to K.

**Upper bounds (J-2).** B in Sigma_2 rel X, P in Sigma_2 rel X, O in Pi_2 rel X.

**Lemma 1 (class transfer).** If S reduces into X to K and K in Sigma_2 rel X (or Pi_2 rel X), then
S in Sigma_2 (or Pi_2).

*Proof.* K = X n K~, K~ in Sigma_2. Since f(n) in X, f(n) in K iff f(n) in K~, a Sigma_2 predicate of
n because f is computable and K~ is Sigma_2. And n in S iff that predicate. The Pi_2 case is the
same. ∎ (Program: `a_reduction_into_x_inherits_the_class_of_its_target`, finite pullback model.)

**Lemma 2 (Sigma_2 != Pi_2).** *Proof.* The halting set K = {e : phi_e(e) down} is r.e. and not
decidable; a set both r.e. and co-r.e. is decidable; so K is Sigma_1 but not Pi_1, and Sigma_1 != Pi_1.
Relativize to the oracle O' = the halting set: K^{O'} = {e : phi_e^{O'}(e) down} is Sigma_2 (r.e. in
O') and not decidable in O'. If K^{O'} were Pi_2 = Pi_1^{O'}, it would be co-r.e. in O', hence
decidable in O', contradicting the relativized diagonal. So K^{O'} is Sigma_2 and not Pi_2, and
Sigma_2 != Pi_2. ∎ (Shown by hand; the finite models in the program cannot witness it, since the
hierarchy collapses on finite structures.)

**Theorem 1 (cap).** Assume J1, J2, J-TRI. Relative to X: (a) B is not Pi_2-hard; (b) P is not
Pi_2-hard; (c) O is not Sigma_2-hard.

*Proof.* (a) Suppose B is Pi_2-hard. Let S0 be Pi_2-complete. Then S0 reduces into X to B (S0 in
Pi_2), so by Lemma 1 (B in Sigma_2 rel X) S0 in Sigma_2. But every Pi_2 set T satisfies T <=_m S0,
hence T in Sigma_2; so Pi_2 is contained in Sigma_2. And if Pi_2 is contained in Sigma_2 then
Sigma_2 = Pi_2: for T in Sigma_2, T's complement is in Pi_2, hence in Sigma_2, so T is in Pi_2; thus
Sigma_2 is contained in Pi_2 too. This contradicts Lemma 2. (b) The same with P~ for B~. (c) Suppose O
is Sigma_2-hard. Let S0 be Sigma_2-complete; S0 reduces into X to O, so by Lemma 1 (O in Pi_2 rel X)
S0 in Pi_2; then every Sigma_2 set reduces to S0 in Pi_2, so Sigma_2 is contained in Pi_2, and (as
above) Sigma_2 = Pi_2, contradicting Lemma 2. ∎ (Program:
`no_sigma2_degree_is_pi2_hard_and_no_pi2_degree_is_sigma2_hard`, a finite many-one degree model.)

**Corollary 1 (the only possible hardness).** By the upper bounds: if B is Sigma_2-hard it is
Sigma_2-**complete** rel X (and still not Pi_2-hard); likewise P; if O is Pi_2-hard it is
Pi_2-**complete** rel X. So the hardness statements rel X the lemma could conceivably prove are
exactly "B is Sigma_2-complete rel X", "P is Sigma_2-complete rel X", "O is Pi_2-complete rel X", and
weaker Sigma_1-hardness. **No kind can carry a lower bound above its upper-bound class, and the dual
level is refuted.** This is the exact sense of the lemma's "no lower bound better than the known
upper bounds".

**Remark (hardness at the top is more than T3 needs).** By J-1 and J-3, T3 fails iff *some* kind is not
Sigma_1 rel X; any **undecidable** S reducing into a kind already kills T3. So the operational target
is Sigma_1-hardness, strictly weaker than the Sigma_2/Pi_2 questions.

## 2. Both extremes are consistent

**Theorem 2.** There are finite many-one degree pictures, both satisfying the upper bounds and the cap,
one in which B is decidable and one in which B is Sigma_2-complete. Hence the abstract data
(partition, class bounds, cap) do **not** decide whether the surviving hardnesses hold. *Program:
`the_cap_leaves_both_extremes_consistent`.*

This is the finite shadow of `t3-necessary-semidecidability` section 6: three sets on N meeting the
constraints can range from all-decidable to B Sigma_2-complete. It says the openness of the three
surviving hardnesses is genuine, not an artefact of missing effort in the abstract setting.

## 3. A necessary condition for any hardness of B

Call **RB** the statement *X = B* ("every rational start of X is bounded"; since X is a set of rational
starts, this is just X contained in B).

**Theorem 3.** If some undecidable S reduces into X to B, then not RB; indeed X contains a start of
P u O.

*Proof.* Let f reduce S into X to B, and suppose RB. Then f(n) in X = B for every n, so "n in S iff
f(n) in B" holds for all n only if S = N. But N is decidable, and S was undecidable. Contradiction. So
not RB: some x in X has x not in B, i.e. x in P u O (J-TRI). ∎ (Program:
`hardness_for_b_forces_a_rational_start_outside_b`.)

**Corollary 2 (RB would settle T3 on the rational inputs).** If RB, then X = B, and the constant
program "answer B" is a correct total decision method on X: the B branch, and with it T3 (for the B
input set), is closed, and no undecidable set reduces to B. So **any hardness of B implies Not RB**,
and the whole lower-bound question for B is governed by the question *whether X contains an
oscillatory or escaping rational start*. The converse does not hold (Not RB is existence, not a
reduction), so this is a necessary condition, not an equivalence. It is the same rational-start
existence question `CORE-c4-t3.md` section 6 names as the single most promising next step, stated here
from the lower-bound side.

**Remark.** Theorem 3 needs only "f lands in X" and "X is B" (resp. not B). The same argument gives:
hardness of P needs a rational start of X outside P (in B u O); hardness of O needs one outside O.
The B version is the strong one, because P u O is the thin, hard-to-produce side.

## 4. The cylinder obstruction for a named class of verifiers

**The GMPS set.** By J1 (GMPS Thm 1.4): for m0 != m1 there is an invariant set X of P^M, homeomorphic
to N^Z x T, on which P^M is conjugate to (w, th) -> (sigma w, th + f(w)). A set homeomorphic to N^Z
with P^M conjugate to the shift **is** the full shift, so every finite word extends in every way; the
N^Z factor is the full shift. (This is the reading the repo leaves use: `c2-m1-c3` section 5.2 relies
on the same full-shift property. If J1 were only a subshift, the two continuations would have to be
exhibited inside the subshift.) On X the kind is a function of the **forward itinerary** w_{>=0}
alone: B iff sup_n w_n < infinity (bounded symbols), and P u O iff sup_n w_n = infinity (unbounded
symbols).

**Theorem 4.** Every cylinder [u] (points of X whose forward itinerary begins with a fixed finite word
u) contains both a point of B and a point of P u O. Hence the kind is not constant on any cylinder, and
no verifier whose accept/reject decision depends on finitely many itinerary symbols of x is complete on
X.

*Proof.* X ~ N^Z is the full shift, so for any finite forward word u both continuations occur: u
followed by the constant word 1 (bounded, so a B point) and u followed by 1,2,3,... (unbounded, so a
P u O point). A verifier reading only the first k symbols returns the same answer on all points of the
cylinder determined by those k symbols; since the cylinder holds points of both kinds, the verifier errs
on one of them. So it is not sound-and-complete. ∎ (Program:
`no_finite_prefix_decides_the_bounded_kind`, finite model of the two continuations in every cylinder.)

**What this is.** It is a **precise obstruction for the named class of finite-prefix (itinerary-
continuous, or robust) verifiers** -- answer shape (iii) of the coverage question. It is the
unconditional counterpart of `r2-g9-t3-hardness-or-collapse` Theorem E: E needed N27 (unproved notes);
Theorem 4 needs only J1, and it is about the verifier's dependence on the itinerary rather than on a
ball in phase space.

**What this is not.** It does **not** obstruct a *reduction*. A reduction picks one rational start per
instance; the obstruction is about verifiers that must answer correctly on a whole cylinder at once. So
Theorem 4 sharpens the *completeness* side (any T3 answer must use exact arithmetic, not finitely many
symbols) and is silent on hardness. It also does not contradict `c2-m1-a3`: both kinds do occur in X;
they just are not separable by a finite prefix.

## 5. The r61 computable-start hardness, carried, and the correction to the finite-data obstruction

**Carried result (conditional on GMPS S1-S6 and the guess lemma).** Fix rational masses m0 != m1,
m2 > 0. Let M(x) be the fixed-pair property with a common margin. By `c2-m1-c3` Claim 2.1, on X,
M(x) iff sup_n w_n < infinity. The recursion theory (the guess counter of section 3.1) gives, for
every Sigma_2 set A of whole numbers, a total computable sequence w^e with A = {e : w^e bounded}; the
effective forward conjugacy S5 turns it into computable starts x_e = h(w^e, 0) in X, so

```
e in A   iff   M(x_e).
```

So M is Sigma_2-**hard** on computable starts, and Sigma_2-complete on the promise set with S6. The
program carries the counter and the faithful-reduction models as evidence
(`the_counter_steps_by_zero_or_one_and_is_bounded_iff_a_witness_exists`,
`a_faithful_counter_reduction_tracks_a_sigma2_set`); the dynamics rests on the named GMPS `sorry`s.
Consistent with Part A: M is Sigma_2 rel X, so by the general form of the cap M is not Pi_2-hard; the
computable-start hardness attains the top of the range the cap permits.

**The correction.** The first pass called its obstruction "**FD**: a finite rational cannot hold the
witness bit". That is **imprecise**. A rational start is finite, but a finite rational **can** encode an
arbitrary machine code: the finiteness of the data blocks nothing by itself. What the known
constructions actually do (the *tape lemma*: notes 5 and 27, read only through the earlier leaves) is
**transmit an itinerary**: the machine's program or oracle is the infinite input tape, and the flow
only **shifts** along it. A shift reads data; it does not run a machine. To get a rational-start lower
bound one needs the flow to **simulate** an arbitrary machine from finite rational data -- a genuine
universal machine inside the Newtonian three-body flow -- which is strictly stronger than every known
symbolic-dynamics embedding. So the correct obstruction is not "finite data cannot hold a bit" but
"**no known embedding makes the flow compute**". This is the precise statement of the residual.

**Remark.** Section 5's M-hardness is on the **computable** (Cantor-type, non-rational) starts of the
GMPS regime. The starts x_e are not rational, so nothing here settles X. Whether a rational start lies
in X at all is the open question S1/S3 of `r2-g9-t3-rational-points-on-thin-sets` (the gate `H0(M_c)`
of CORE-c4-t3); Theorem 3 shows the lower-bound side needs exactly an existence statement of this kind.

## 6. The residual, made precise

The three surviving hardnesses of Corollary 1 all need the same missing object:

> **UM.** There are fixed masses (or a computable family) and a total computable map M -> x_M from
> Turing-machine codes to starts x_M in X with x_M in B iff M never halts (or its Sigma_2 form into B
> or P).

UM is precisely the statement that the three-body flow **simulates** (is Turing-complete on) an
arbitrary machine from finite rational data -- the flow running a machine, not merely transmitting a
tape. It is Sigma_1-hardness (more than enough for T3). It is open: no source supplies it, and the
known embeddings are transmission, not simulation. By Theorem 3, UM implies Not RB (a rational start
outside B exists); so the lower-bound side and the existence side meet at the same gate. UM and the
three surviving hardnesses are the named `sorry`s; none is decided here.

## 7. The program, exactly

`uv run chemlean` on the program checks (exact arithmetic, no float):

* **A** a finite many-one degree model (`cap_scan`): on every picture with `sig`, `pi` incomparable and
  the kinds below their upper class, no degree below `sig` is pi-hard and none below `pi` is sig-hard;
  the classes are downward closed; B can be Sigma_2-complete while staying not pi-hard.
* **A2** `cap_extremes`: B decidable and B Sigma_2-complete both consistent with the upper bounds and
  the cap.
* **B** the transfer lemma with a finite pullback model (`class_pullback`).
* **C** the necessary condition (`rb_model`): a promise entirely in B gives preimage = the whole index
  set.
* **D** the cylinder obstruction (`cylinder_obstruction`): the two continuations exist in every
  cylinder.
* **F** the r61 counter and faithful-reduction models, carried as evidence.

## 8. Checks

Run in `worktrees/leaf-b-leaves`:

```sh
uv run chemlean three_bodies/leaves/b4-t-termination-lower-bounds.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-t-termination-lower-bounds.chem.py
uv run ruff check three_bodies/leaves/b4-t-termination-lower-bounds.chem.py
uv run ruff format --check three_bodies/leaves/b4-t-termination-lower-bounds.chem.py
```

`chemlean` exits 0 and reports `not finished (6 assertions, 18 theorems; resting 11 on sorry)`.
`--sorries` exits 0 and lists exactly **10** named sorries, each naming a source or an open step:

* `size_is_computable_so_b_is_sigma2_rel_x` (J1),
* `the_pair_escape_test_puts_p_in_sigma2_rel_x` (J2),
* `hierarchy_is_strict_so_sigma2_differs_from_pi2` (TB; classical, hand proof in section 1),
* `chazy_trichotomy_on_x` (J-TRI),
* `gmps_theorem_1_4_skew_shift` (GMPS 1.4),
* `gmps_uniform_control_symbol_size_and_margin` (GMPS S2-S4),
* `effective_forward_conjugacy` (S5 / EFF),
* `turn_radii_computable` (S6 / RCOMP),
* `guess_sequence_lemma` (r61 recursion theory; hand proof),
* `um_the_flow_simulates_machines_from_finite_rational_data` (UM; open).

`ruff check` and `ruff format --check` are clean. No float literal appears. **7 of the 18 theorems are
checked with no `sorry`** and rest on nothing: the cap model, both-extremes consistency, the transfer
lemma, the necessary condition, the cylinder obstruction, the counter, and the faithful-reduction
model. No `sorry` stands for a step shown elsewhere in this file; each names a step that is not shown.
Nothing outside this leaf changed; the sorry list of `general_theorem.chem.py` is unchanged. No pytest
or `general_theorem` run was made (the final judge's).

## 9. Verdict

**reduced, strict_closed = false.**

* Part A is **proved conditional on J1, J2, J-TRI** (and Lemma 2 is proved outright, by hand): rel X, B
  and P are not Pi_2-hard and O is not Sigma_2-hard. Three of six hardness statements **refuted**; the
  other three (Sigma_2-completeness of B or P, Pi_2-completeness of O) are the only possibilities and
  are **open**.
* Parts A2, C, D are **proved** (C, D conditional only on J1/J2/J-TRI): the surviving hardnesses are
  genuinely open (A2); hardness of B needs a rational start of X outside B (C); no finite-prefix
  verifier is complete (D).
* Part B (r61) is **proved-conditional** on GMPS S1-S6 and the guess lemma; it does **not** reach
  rational starts. Its first-pass obstruction is **corrected** (transmission, not finiteness, is the
  block).
* T3 is neither proved nor refuted. UM and the three surviving hardnesses stay open, which is the
  honest answer to the lemma as posed.

In one line: the lemma's first half is answered by a cap (half refuted, half open), sharpened by a
proved necessary condition and a named-class obstruction; its second half is resolved on computable
starts conditional on GMPS -- and, as the task warns, that resolution does not settle rational starts.
