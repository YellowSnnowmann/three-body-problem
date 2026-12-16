# t3: can a rational start encode halting?

Lemma t3-rational-halting-reduction. Serves node T3 of `LEAF_B.md`
(kind: new-math, round 1, set aside). Status: **reduced**. The statement is
not proved and not refuted. It is cut down to named open pieces, and three
things that can be proved are proved (Props 1 to 3). Companion program:
[t3-rational-halting-reduction.totum.py](t3-rational-halting-reduction.totum.py).
Six `sorry`s there, listed in section 7.

## Joins made by reading, and sources

- J1. Hand join. For a rational start in X the orbit size at a rational
  time is a computable real, uniformly in the start. Same join as in
  [t3-necessary-semidecidability](t3-necessary-semidecidability.md).
  Sorry `flow_computable_on_X`. Props 2 and 3 use it. Prop 1 does not.
- H27. Hand join. The hand proof of note 27 sections 1 to 4: the graph
  tower and the two children per symbol. I took the statements. I did not
  re-derive any estimate of notes 23 to 26. Sorry `note27_tower`. Only
  the remarks in section 5 use it. No proposition does.
- AL. Alekseev: oscillatory motions have measure zero. Cited from memory,
  **not read**. Used only in Remark 5. Sorry `alekseev_measure_zero`.
- Sources and status:
  - `notes/27-b-return-codes.md`. **Read, whole file** (290 lines). The
    estimates inside it rest on notes 23 to 26, which I did **not read**.
  - `notes/5-is-there-a-method-for-every-start.md` sections 2b and 2c.
    **Read.** Section 4 (the table of Theorem 6) not reread here.
  - `leaves/t3-necessary-semidecidability.md` and its program.
    **Read, and run.** Its Theorem 1 is used as stated.
  - `LEAF_B.md` and `leaves/README.md`. **Read.**
  - Moore 1990, Guardia-Martin-Paradela-Seara, Miranda: named in note 5.
    **Not read.** Nothing rests on them.
- A task line says the sources include "notes 23-26 (not read)". Still
  true.

## 1. The statement, made precise

X: rational starts with E < 0, no hit, no positive-speed escape. B: size
bounded. O: size unbounded but returns below a bound again and again.
P: size tends to infinity, with limit speed 0, inside X.

**(RED)** There is a total computable f from Turing machine codes M to
rational starts f(M) = x_M, such that for every M: x_M is in X, and x_M
is in B if M halts, and x_M is in O if M does not halt.

Note the three demands that the task statement leaves half implicit.

1. x_M is in X for **every** M, not only for halting ones. A rational in a
   gap of the limit set escapes with positive speed or hits. That is
   outside X and counts as failure.
2. f is **total and halts**. So f(M) is a finite computation. It cannot
   wait for M to halt. See Remark 3.
3. "Any other pair of kinds yielding a computable separation" is covered
   by Prop 1 in the general form: two disjoint kind-sets S1, S2.

Corrected statement. The statement as written is well posed. I change one
word: "a computable separation" must read "a computable map with K to S1
and its complement to S2". Prop 1 then says the two kind-sets are not
separated by any computable set. That reading is the one that bears on
T3.

## 2. Prop 1: a reduction rules out every decision method

**Prop 1.** Let S1, S2 be disjoint subsets of the rational starts in X
(for example S1 = B, S2 = O). Suppose a total computable f has
f(M) in S1 if M halts and f(M) in S2 if not. Then:

(a) No computable set D of starts has S1 inside D and S2 disjoint from D.
(b) If S2 = O, then O is not r.e. relative to X (in the sense of the T3
    leaf: no r.e. set W has W meet X equal to O, on rationals).
(c) So there is no decision method for the kind on rational starts of X,
    and the T3 demand that O have finite certificates fails.

*Proof.* (a) If D were computable, then M is in K (halts) iff f(M) is in
D, a computable test. That decides halting. Contradiction.
(b) If W were r.e. with W meet X = O, then M is in the complement of K iff
f(M) is in W, because f(M) is in X. So the complement of K is r.e., and K
is r.e. too. K is then decidable. Contradiction.
(c) A decision method f_kind gives D = {x : f_kind(x) = B} by (a), and
gives the semi-decider "halt iff f_kind(x) = O" by (b). Both are
excluded. By Theorem 1 of the T3 leaf, a decision method needs B, P, O
each r.e. relative to X. O fails. ∎

No hypothesis is used. This holds for any reading of "rational start".
It is the formal version of "the reduction ends Leaf B in the negative for
exact rationals".

## 3. Prop 2: orbits of halting machines have no computable bound

**Prop 2** (uses J1). If (RED) holds, there is no total computable beta
with: for all M that halt, size(x_M, t) <= beta(M) for all t >= 0.

*Proof.* Suppose beta exists. Then M halts iff for all rational t,
size(x_M, t) <= beta(M). (If M halts, x_M is in B, and beta bounds it.
If M does not halt, x_M is in O, size is unbounded, so some t has size
above beta(M).) By J1, "size(x_M, t) > b" is a Sigma_1 condition on
(M, t, b). So the right side is Pi_1 in M. Halting is Sigma_1. So K is
Sigma_1 and Pi_1, hence decidable. Contradiction. ∎

**Corollary 2a.** Under (RED), let L(M) be the bit length of x_M. It is
computable from M, since f is total computable. Then no computable beta
bounds the diameter of x_M, for halting M, by a function of L(M). So

    Dmax(L) = sup { diam of x : x in B, x rational, bit length <= L }

is not dominated by any computable function. (Because the set of such x
contains all f(M) with L(M) <= L, and the same argument applies with
beta(L(M)).)

**Corollary 2b (the testable form).** Call **(BND)** the statement: there
is a computable beta such that every rational x in B has diameter at most
beta(bit length of x). Then (BND) implies (RED) fails. And under (BND),
B is Pi_1 relative to X on rationals. (BND) is a quantitative rigidity
statement about bounded orbits. It is open. It is the natural way to prove
the negative for (RED).

The program models this in section 1 of the `.totum.py`: a toy family
whose bound is computable, and the run-both-sides procedure decides its
halting. The toy is a toy because it obeys the bound.

## 4. Prop 3: the shape of the reduction (what a candidate must satisfy)

**Prop 3** (uses J1). Under (RED):

(a) The set of x_M for non-halting M is an infinite computable family of
    rational points in O. In particular O meets the rationals of X.
    So **(EX)**: "some rational start in X is in O" is necessary.
(b) For halting M, boundedness of x_M is witnessed by "M halts in s
    steps", and no bound on the orbit is witnessed. So any B-certificate
    for the family x_M is an argument that halting forces boundedness
    **forever**, from the finite rational data and M alone.
(c) The class of B on rationals is Sigma_2 (J1, note 5 section 4). The
    family x_M gives a reduction of K, which is Sigma_1-complete. So (RED)
    asks for the lowest level of hardness. It does not ask for
    Sigma_2-completeness. Sigma_2-completeness for rational starts (every
    Sigma_2 predicate reduces to B on rationals) would imply (RED), by
    reducing the Sigma_1 predicate "M halts".

*Proof.* (a): non-halting gives x_M in O, and the map is computable and
M varies over infinitely many non-halting codes (padding). (b): shown by
the halting direction of Prop 2. (c): a halting predicate is a special
Sigma_2 predicate (add a vacuous universal quantifier). ∎

## 5. The "core obstruction" of the task, examined

The task asks if one dyadic grid can be chosen uniformly in k so that one
rational realises a whole infinite code. I find that this is **not** an
obstruction, and that the suggested negative alternative is not supported.

**Remark 1 (no length obstruction).** Note 27 section 5 gives an open
interval of length at least c^(k+1) 2^(-5 sum n_i) inside the cylinder of a
finite word. That is a lower bound for the existence of an interval. It is
not a bound on the cylinder of a given t. A single rational p/q lies in
every set of a nested sequence if it is the limit point, whatever the
lengths. So a rational whose code is infinite is not excluded by any
length. The only question is whether the limit point t_c of the nested
intervals of a code c is rational (or whether some other rational has a
code of the right kind).

**Remark 2 (no counting obstruction).** A rational t of bit length L has a
code c(t) computable by a program of length L + O(1). So the Kolmogorov
complexity of every prefix of c(t) is at most L + O(log k). The code
c_M that (RED) would need, n_k = k until M halts then 0, has prefixes of
complexity at most |M| + O(log k) too. The two bounds are consistent. The
information in the rational is as large as the information in M. A finite
object can describe a computable infinite code, as long as the **dynamics**
runs it.

**Remark 3 (the real obstruction: a machine, not a tape).** f(M) halts
after T_f(M) steps. From then on, the digits of x_M are fixed. If M halts
at a step s > T_f(M), nothing in f saw it. The orbit of x_M must itself
carry out the steps of M beyond T_f. Note 27's dynamics reads a code out
of the digits of a parameter (a shift). It does not rewrite a tape. This is
the first missing piece in note 5 section 2b. The program-input reduction
of note 27 avoids it, because the input program supplies the digits of t
one at a time, for ever. A rational has no such supply. So the task's
"one rational realises the whole code" is, in disguise, the demand that the
flow be a **universal machine**, seeded by finitely many bits.

**Remark 4 (shape of the set of codes, under H27).** Under H27, each symbol
n of a code selects a bounded number of children, each of length at most
B e u relative to the parent, with e = (eps u)^(3/2) and u = beta / 4^n.
If the number of children is at most A / e, the kept fraction is at most
A B u. That is at most 1/2 when A B beta <= 1/2. The `.totum.py` proves
this inequality. The count upper bound A is **not in note 27**, which
states only "at least". Sorry `count_upper_bound`. If it holds, the set
T(c) of parameters with a given trip-size sequence c has Lebesgue measure
zero, and is a perfect (Cantor) set since each step has two children.

**Remark 5 (O is a null set, under AL).** If oscillatory motions form a
null set (Alekseev, cited from memory, not read), then O has empty
interior. Then (EX) asks for a rational point on a **nowhere dense null
set**. The easy side is B: bounded motions (for example inside a region of
Hill-type stability, if that is open and certified) can be reached by
rational points inside an open set. So a reduction can send **halting M to
an open target**. It cannot send non-halting M to an open target. The
non-halting side needs a rational in a closed, null set that is the limit of
the nested intervals of the running code. This is where the argument
stops. Nothing known puts a rational there, or keeps it out.

**Remark 6 (the proposed negative alternative).** The task suggests that
"every rational start's code is eventually periodic or computable by a
bounded-precision method" would give T3 coverage. I find:

- The second disjunct is empty. By J1 the code of every rational start in
  X is computable (each symbol is read at a strict inequality, which is
  r.e.). Computable codes do not give a decision: boundedness of a
  computable sequence is Sigma_2-complete over programs.
- The first disjunct has no support. The doubling-map picture (rationals
  are the eventually periodic points) does not apply: the return map is
  built from Kepler flows, with square roots and trigonometric functions.
  It does not map rationals to rationals. An exactly periodic rational
  orbit would be a Diophantine miracle. A reason in either direction is
  missing. This matches note 5 section 2b, point 2.
- What would give T3 coverage is (BND) of Cor 2b, or an effective
  certificate theory for rational starts. Not "eventually periodic".

## 6. The statement cut into smaller precise statements

Each of these is a precise statement, and none is proved here.

* **(EX)** Some rational start in X is in O. Necessary for (RED).
  Open. Note 5 section 2b: "we know no reason why one of them should be
  rational, or why none should be."
* **(EXC)** There is an infinite computable set of rational starts in O.
  Necessary for (RED) by Prop 3(a). A computable infinite subset of (EX).
* **(NB)** Dmax of Cor 2a is not dominated by a computable function.
  Necessary for (RED). Its negation is (BND), which gives the negative
  side of T3 and kills (RED).
* **(TAIL)** For every M, a rational x_M can be computed in finite time such
  that the flow itself runs M from the data in x_M. Needs a machine, not a
  tape (Remark 3). In terms of a conjugacy h from the limit set to
  N^N: the real reduction c_M = (k until halt, then 0) gives a computable
  real t_M = h^-1(c_M). (RED) needs a **rational** with the same kind.
  Boundedness and unboundedness are both dense in every cylinder, so
  rational approximation of t_M does not help (this density is read from
  the full shift of note 5 section 2c, not re-proved).
* **(HALT-OPEN)** Halting machines map to an open target of B certified by
  a theorem (a stability region with exact rational boundary). Needed for
  the simplest route and not checked. I did not find one in the repository.

Equivalent forms of (RED), not just consequences: (RED) is exactly the
claim that K is many-one reducible to B on rational starts of X, with the
complement of K reducing to O. No weaker hypothesis suffices. No stronger
one is known.

What this does and does not do for the Leaf B tree: **T3 coverage by a
proof is not available from this lemma, and neither is impossibility.**
The node T keeps both aims. The lemma shows which single question
separates them: is there a rational start on the unbounded-return limit
set, and can one be programmed? If (BND) is proved, T aims at a proof.
If (RED) is proved, T ends in a theorem of impossibility.

## 7. What the program checks, and the sorries

The program runs. `uv run totum three_bodies/leaves/t3-rational-halting-reduction.totum.py`
says: not finished (9 theorems; resting 6 on sorry, 1 on assumptions).
The "1 on assumptions" is `retained_fraction_at_most_half`, whose
`given` is the hypothesis A B u <= 1/2.

Proved by the program: the toy model of Prop 2 (not the proof of Prop 2),
the retained-fraction inequality, and the finite product check.

`--sorries` lists six:

1. `flow_computable_on_X`: J1.
2. `note27_tower`: H27.
3. `count_upper_bound`: the missing upper bound A in note 27.
4. `alekseev_measure_zero`: AL, not read.
5. `rational_point_on_the_limit_set`: (EX), the core open statement.
6. `programmable_rational_tails`: (TAIL), the other core open statement.

Sorries 5 and 6 stand for **every case** and are not replaced by cases.
Props 1 to 3 are proved by hand and are not in the program, except the
toy shape of Prop 2. Prop 1 needs no hypothesis. Props 2 and 3 need J1.

## 8. Verdict

Status: **reduced**. Not proved, not refuted. The statement (RED) is well
posed. Its "core obstruction" is not an obstruction in the form asked
(Remarks 1 and 2). The true gap is (EX) and (TAIL). A float run was not
used anywhere in this file.
