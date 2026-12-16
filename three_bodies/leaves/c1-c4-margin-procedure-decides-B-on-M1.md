# c1-c4: a margin procedure on M1 decides B with a strict floor

Serves core problem c1 (drift and a common margin), strategy C. Kind: reduction, with a corrected
statement. Program: [c1-c4-margin-procedure-decides-B-on-M1.totum.py](c1-c4-margin-procedure-decides-B-on-M1.totum.py)
(24 theorems; 10 rest on named sorries, listed by `--sorries`; the other 14 are exact finite checks).

## Status

**reduced.** The posed statement is not all true. What is proved (up to the named joins) is in
Theorems 1 to 4. Three claims in the posed text are too strong or ill-posed, and are corrected
in section 1. Two smaller statements are left open and named: **MOD** and **TD**. Nothing here
proves or refutes c1 for a rational start. No number was computed by a float run.

**New in this round (section 9): three barrier theorems.** The proofs of Theorems 1 to 4 use only
five soft properties of the flow (P1 to P5: scaling, mu upper semicomputable, size lower
semicomputable, hits r.e., the margin equivalence). Three abstract models satisfy all five:

* in model A, B_strict is undecidable (so c1 fails);
* in model B, B_strict is decidable but T_d is not (so TD fails while c1 holds);
* in model C, B_strict is decidable but no computable size bound exists (so MOD fails while c1 holds).

A trivial model with computable mu and size satisfies P1 to P5 and all three. So c1, TD and MOD are
each **independent of P1 to P5**. Any proof or refutation of any of them must use some property of
the Newtonian flow beyond P1 to P5. This is the sharp form of "c1 is not a soft estimate". It also
shows Theorem 4 and the MOD clause cannot be improved by soft arguments: c1 does not imply TD, and
does not imply MOD, without more dynamics. The models are not the flow. Whether the flow realises
model A, B or C on rational starts is exactly the Turing-embedding question UM of r2-g9.

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J-a2.** c1-a2: under NOHIT and E < 0, a common margin (u >= u_* at every turn, J >= j_* at every
  launch) holds iff the orbit is bounded with every gap above d (B_strict). It rests on DR with
  exponent 3/2 and on J-peri, both named sorries in c1-a2, and its constants (C, eta, S*) are said
  there to be "not computed here". Sorry `c1_a2_equivalence`.
* **J-scale.** The dilation s_lam(q, v) = (lam q, lam^(-1/2) v) maps mu to lam mu and keeps
  boundedness, the sign of E and the inner pair at each turn. By hand in c1-a4 section 2. For a
  rational start it stays rational when lam is the square of a rational. Sorry `dilation_law_in_the_flow`.
* **J-hit.** The set of starts with a gap below d at some time is r.e. From the F2 part of
  `general_theorem.totum.py`; I did not re-read that file. Sorry `hit_search_is_semidecision`.
* **J-class.** The class M1+ (section 0) is closed under dilation by rational squares. By hand,
  one line. Sorry `m1plus_closed_under_dilation`.
* **J-const.** The launch constants S*(delta) and eta are explicit (r2-g1 bootstrap). Named by
  reading, not re-checked. Sorry `explicit_constants_of_the_launch_margin`.
* **J-model.** The finite models in the program match the algorithms below by reading only.
* **J-halt.** The halting problem is undecidable (Turing 1936). Standard, not re-read. Used only in
  section 9. Sorry `halting_problem_is_undecidable`.
* **J-table.** In section 9 the program checks each reduction on halting times 1 to 24 and "never",
  and on eleven scales. That the algorithms are correct for every halting time is by hand (each
  is a few lines in section 9). The tables do not stand in for "every e".

Sources and read status:

| Source | Status |
| --- | --- |
| `c1-a2-uniform-margin-iff-bounded-with-strict-floor.totum.py` | read in full. |
| `c1-a2-...md` (appeared while I worked) | header, joins, sections 1 and 2 read (the corrected Lemma). Sections 3 onward **not read**. |
| `c1-a3-failure-set-is-O-P-or-tangency.md` | header, joins, summary table and section 1 start read. Its theorems are used only through that table (Remark 4c). **Quoted, not re-checked.** |
| `c1-c2-...horseshoe.md`, `c1-c3-...4D-section.md`, `c1-c5-...local-herman....md` (sibling leaves) | **headers and status lines only.** Named in section 8 as where the strategy-C impossibility claims live. Nothing here rests on them. |
| Turing 1936 (halting problem) | standard; **not re-read**. Only the statement is used, as J-halt. |
| `c1-a4-tangency-class-has-no-open-certificate.md` | read to section 3 (the scaling lemma and Theorem 1). |
| `t3-necessary-semidecidability.md` | read to section 3. Theorem 1 there (decision iff B, P, O each r.e.) is used by name. |
| `r2-g9-t3-hardness-or-collapse.md` | read in full. Theorems A and E, and the minimal statement UM, are used. |
| `t2-dovetail-semidecision.md` | read to (iii). Used as the dovetail. |
| `c2-m1-c4-rescope-node-m1.md` | read to Theorem 1. Gives the M1-hyp wording. |
| `LEAF_B.md`, `ROUND2.md` hard core list | read. |
| Moore, Smith, GMPS, Moser, Chazy | not read. Named only through the leaves above. Nothing rests on them. |

## 0. Setting

Rational masses, G, hit distance d fixed. A start is rational. Write mu(x) for the infimum of the
smallest gap over t >= 0, and:

* HIT: mu < d. T_d: bounded, global, mu = d. B_strict: bounded, global, mu > d. B = B_strict plus T_d.
* **M1+** is the class of starts with E < 0, no positive-speed escape, and the same inner pair at
  every turn that occurs before any hit. It contains the M1-hyp starts of c2-m1-c4 (those have no
  hit by promise). It also contains starts with finitely many turns, such as P. It is closed
  under J-scale. This is a promise class. Nobody can test membership.
* **Uniform margin** for x, as in the corrected Lemma of c1-a2 (section 1): RET(S) and (i)_S for
  one S >= S_0(j_*), that is u >= u_* at every far turn, J >= j_* at every launch through S, and every
  gap on every compact phase at least d + delta_c. (S_0 and j_* are tied: choose j_* first.) By J-a2
  this holds exactly when x is in B_strict (under E < 0, NOHIT, M1). Item 3 of c1-a2 section 1 says
  (i-c) is not implied by (i-a) and (i-b), so a procedure must output delta_c too.

## 1. The statement as posed, and what is wrong with it

The posed lemma: a procedure that halts on every rational start of M1 with (a) u_*, j_* and a
certificate valid for all n, or (b) a proof that no uniform margin exists, gives, with the dovetail,
a decision of B_strict against (O or P or T_d); conversely a decision of B against (O or P) plus a
decision of T_d gives such a procedure; so c1 is equivalent to the M1 restriction of the B/O/P
split and at least as hard as hard cores 3 to 5.

1. **"Certificate valid for all n" is undefined.** Two readings. (S): the procedure is correct, its
   outputs are true statements. (V): its output carries a finite check that is itself proved sound.
   In recursion theory they coincide (section 4, Theorem 2). They differ only in what a proof inside a
   formal system can show. The lemma is stated in reading (S).
2. **The dovetail and the escape search are not what decides B_strict.** A total procedure with
   outputs (a)/(b) already decides B_strict against the rest. The dovetail with the hit search
   enters in one place: to extend the domain from the no-hit starts to all starts of M1+ (a hit start
   makes the procedure run for ever, and the hit search halts). The escape search is not needed,
   because positive-speed escape is excluded in M1+ by promise. The dovetail never splits
   the rest into O, P, T_d. **The procedure does not decide O against P.**
3. **"Equivalent to the M1 restriction of the B/O/P split" is false as written.** The split asks
   for B, P and O each decidable (t3 Theorem 1). c1 gives only B_strict. The split would give B, so
   B_strict only with T_d (Theorem 4). The right statement is Theorem 3 and its remark.
4. **The margin must be the one with the floor.** c1-a3 (its table) says the turn margin u alone does
   not fail on T_d, so T_d is outside its failure set. The posed list "O or P or T_d" matches the
   floor-augmented margin of c1-a2 only. For u alone see Remark 4c.
5. **"At least as hard as hard cores 3 to 5 restricted to M1" is not shown, and is not what is
   true.** Deciding B_strict does not decide P with equality (core 3), and M1+ has no compact tail
   in the sense of S2 (core 5, which is the case of no far excursion). What is true is in section 6.
6. **"u_*, j_* explicit" is stronger than decision.** Theorem 3 computes j_* and the floor gap from a
   decision. u_* needs a computable bound on sup size. That is MOD, open (section 5).

## 2. Theorem 1 (a margin procedure is a decision)

Let Pi be a program with these outputs on every start of M1+ with no hit: (a) "uniform margin", or
(b) "no uniform margin", each correct (reading S). Assume J-a2, J-hit, J-class.

**Theorem 1.** There is a program Dec, total on all of M1+, with Dec(x) = yes iff x is in B_strict.

*Proof.* Run Pi(x) and the hit search on x side by side, one step each in turn. If x has a hit
the search halts: answer no. If x has no hit, Pi halts and its output (a) or (b) is correct. By
J-a2, (a) means B_strict: answer yes. (b) means not B_strict: answer no. If the start hits, Pi may
not halt, but the hit search does, so the loop ends in every case. A start both hit and not hit
does not occur, so no conflict. The answer is correct in each case. QED.

No escape search is run: M1+ excludes positive-speed escape by promise. Under a promise that
drops it, add the escape search to the loop. It is r.e. by F2, and the same proof holds.

**Theorem 2 (converse, and the dovetail).** For a class closed under J-scale, the following are
equivalent: (1) a procedure Pi as in Theorem 1. (2) B_strict is decidable relative to M1+. (3) B_strict
and its complement are both r.e. relative to M1+.

*Proof.* (1) gives (2) by Theorem 1. (2) gives (1): output (a) if Dec says yes, (b) if no. (2) gives
(3): the program "run Dec, halt on yes" and the same on no. (3) gives (2) by the dovetail of T2:
run both searches alternately; the two sets partition M1+, so exactly one halts, and it names the
answer. The program checks this on every table of shape 5 x 5 (`both_sides_semidecidable_gives_a_decision`,
`a_total_procedure_gives_both_searches`). QED

So reading (S) and reading (V) of c1 coincide up to what a formal proof can show. This also says
what (V) would need: the complement of B_strict must be r.e. in M1+. That complement contains T_d,
P with equality, and O (section 6).

## 3. Theorem 3 (what a decision computes: the floor, and j_*)

Assume Dec as in Theorem 1, and J-scale. Dilate by lam = 4^j, j any integer (square of 2^j, so
the start stays rational).

**Theorem 3a (the floor is computable on bounded starts).** For a bounded start x with no hit,
Dec(s_lam x) = yes iff lam mu(x) > d. So the answers to Dec on dilates form a cut in lam at
d / mu(x). Bisection on lam brackets mu(x) to any precision, with calls of Dec only.

*Proof.* By J-scale mu(s_lam x) = lam mu(x) and s_lam x is bounded. It is in B_strict iff its floor
exceeds d. The cut is monotone in lam. A bracket [lam_no, lam_yes] of the cut gives
mu in [d / lam_yes, d / lam_no). Both ends are found by walking j up and down, which halts
because mu is positive and finite. The program checks the bracket on 119 floors
(`dilation_brackets_the_floor`). For a dilate that hits (lam mu < d), the answer is "no" from Dec,
which is why Dec must be total on hits (Theorem 1). QED

**Theorem 3b (delta halts exactly on B_strict).** For a bounded x, the search "find a rational
delta > 0 with a lower bracket of mu above d + delta" halts iff x is in B_strict, and then
delta <= mu(x) - d.

*Proof.* If mu > d the lower bracket tends to mu, so it passes d. If mu <= d the lower bracket
never exceeds mu. (Checked: `the_search_for_a_gap_above_d_halts_exactly_on_strict_starts`.) QED

**Corollary 3c (j_*).** On B_strict, take delta from 3b. By c1-a2 `a_gap_above_d_gives_a_margin`
applied at delta/2, with a_hi = G m_i m_j / e, kappa = G (m_i + m_j),
j_* = kappa (delta/2)^2 / a_hi, for launches at radius S >= S*(delta). The constants S*, eta,
C are explicit by J-const. So j_* is computed from Dec. (The program checks only the monotone
arithmetic: `margin_numbers_are_monotone_in_the_inputs`.)

**Remark 3d (why bounded and mu are computed together).** Dec on dilates cannot tell a bounded
x whose floor is huge from an unbounded one, so the walk in 3a needs x bounded. Dec(x) = yes
already says it. For a start with Dec = no, the walk may not halt. That is fine: j_* is only
asked on B_strict.

## 4. Theorem 4 (B against T_d)

**Theorem 4.** Assume Dec as in Theorem 1. Then B is decidable relative to M1+ iff T_d is.
More exactly: with a program for T_d, B is decided as follows. If Dec(x) = yes, then x in B. If
Dec(s_4 x) = no, then x is not in B. Otherwise x is in B iff x is in T_d.

*Proof.* Dec(x) = yes gives B_strict, inside B. If x is in B then mu >= d, so s_4 x has floor
4 mu > d and is bounded: Dec(s_4 x) = yes. So Dec(s_4 x) = no gives x not in B. Otherwise x is
bounded (Dec(s_4 x) = yes), mu > d/4, and Dec(x) = no, so mu <= d. Then mu < d is HIT and mu = d is T_d.
So x is in B iff x is in T_d. Conversely with B decided, T_d = B minus B_strict is decided by Dec.
(Both directions are checked in the model by `b_is_decided_exactly_when_td_is`.) QED

**Remark 4a.** Dec alone cannot separate T_d from a hit just below d. In the model two starts with
mu = d and mu = d - 1/8 answer alike on every dilate up to lam = 1 (`dec_alone_cannot_tell_td_from_a_hit_just_below_d`).
Equality is a separate fact. This is **TD** (section 5).

**Remark 4c (the u-margin alone).** If c1-a3's table is right (quoted, not checked), the u-margin with
RET fails exactly on O and P, and T_d has it. Then a total (a)/(b) procedure for that weaker
margin is a decision of B against O and P, with no TD needed, by the same proof as Theorem 1 with B
for B_strict. So the posed lemma holds in this form with T_d moved into B. In that form the
statement is: c1 for the u-margin is exactly the M1+ restriction of "B decidable". It still says
nothing about P against O.

**Remark 4b (converse of the posed lemma).** A decision of B (against O and P, and no hit) plus a decision of T_d
gives Dec: B_strict = B minus T_d. So "decision of B against (O or P) plus T_d" gives the
procedure Pi in reading (S) without numbers. With B decided but T_d only r.e., B_strict is r.e. and
its complement is not shown r.e. (it contains T_d). That is the case where c1 may fail while B is
decidable. The posed text says "plus a decision of T_d". That is needed, and is the TD of section 5.

## 5. What is not shown: MOD and TD

**MOD.** On B_strict inside M1+, an upper bound for sup size(x, t) is computable from x.

* Why it is needed: u_* = c B_min / D_max (c1-a2, `a_bounded_orbit_gives_the_common_turn_margin`,
  with c = 275/686 from c2-m1-a1). Dec gives mu, not D_max.
* Why Dec does not give it: sup size is always lower semicomputable (size > D' is a Sigma_1 event).
  An upper bound is a Pi_1 test. J-scale moves mu against d but leaves D untouched. There is no
  second threshold to compare D with.
* Relation: explicit (a) gives MOD, because R <= r + B_max/u_* and r <= P/e (c1-a2,
  `a_common_turn_margin_bounds_the_turn_radius`, `a_radius_bound_gives_the_diameter_bound`). So
  **explicit (a) iff Dec plus MOD.** MOD is open here. I do not know whether it follows from Dec.

**TD.** T_d is decidable within M1+. Equivalently, for a bounded x: "mu(x) = d" against "mu(x) < d" is
decidable. By c1-a4 no open certificate exists, so a certificate must be exact. Either T_d has no
rational point in M1+ (then the empty program decides it, with no proof needed) or an equality
test is. Neither is shown. This is the same family of problem as hard core 3, equality in P2,
and is not claimed to follow from it.

## 6. What c1 is, relatively

1. **c1(S), without numbers, is the decision of B_strict on M1+** (Theorem 2). With TD it is the
   decision of B on M1+ (Theorem 4). Without TD, B decided is weaker: B_strict is r.e. only.
2. **It is only the B half of the fate split.** P and O are not touched. Given c1 and
   Theorem 1 of t3, the full decision side of T3 on M1+ would additionally need P and O decided
   (one of them, given B and the partition, if the third is the rest). So c1 does not give the split.
3. **Relative hardness that is true.** By r2-g9 Theorem A, if any undecidable set reduces to B_strict
   in M1+ by a computable map into rational starts, c1 fails. The minimal such hypothesis is UM
   (r2-g9 section 2). Nothing known shows UM. So the c1 side of the statement "no uniform margin
   exists for some start" could be refuted only by a Turing embedding with a finite rational start.
   That is a precise statement, and I do not claim it is plausible or implausible.
4. **Robustness.** r2-g9 Theorem E (conditional on its N27, which I did not verify) says no scheme of
   open balls with a computable modulus can cover B_strict on all programmed starts. It carries over
   to c1(V): a certificate for (a) from a robust open test is excluded in that case.
   Only exact reasoning (algebraic equality of radicals, a1 to a4) remains.
5. **Reading (V) of (b).** A certificate for "no uniform margin" must certify the complement of
   B_strict in M1+. That complement contains T_d (needs TD), P with exact zero-speed equality (hard
   core 3, only the union with O and T_d need be certified, not P alone), and O, which t3
   puts in Pi_2 alone. So (V)(b) is not weaker than a T3 certificate scheme for the union of P, O, T_d on M1+.
   This is where the posed "at least as hard as cores 3 to 5" has a true part: (V) needs core 4
   (coverage) on that union. It needs core 3 only through the union, and does not need core 5.

## 7. The corrected lemma

**Lemma c1-c4 (corrected).** Assume J-a2, J-scale, J-hit, J-class. On M1+:

1. A total correct (a)/(b) procedure (reading S, no numbers) exists iff B_strict is decidable
   (Theorems 1, 2). Also iff B_strict and its complement are both r.e.
2. Given it, the floor mu(x) and a margin j_* are computable on B_strict (Theorem 3).
3. Given it, B is decidable iff T_d is (Theorem 4).
4. Explicit u_* is equivalent to adding MOD (section 5).
5. It does not decide P against O, and does not touch hard core 5 (section 6).
6. If any undecidable set reduces to B_strict on rational M1+ starts, no such procedure exists
   (r2-g9 Theorem A).
7. None of c1, TD, MOD, "c1 implies TD", "c1 implies MOD" follows from the soft properties P1 to P5
   that Theorems 1 to 4 use (Theorems 5 to 7, Corollary 8, with J-halt).

The posed claim (an equivalence with the M1 restriction of the B/O/P split, and at least the hardness
of hard cores 3 to 5) is replaced by 1 to 6.

## 8. Strategy C beyond this lemma (not proved here)

The strategy also asked for impossibility of certificate kinds that read finitely many trips, robust
enclosures, and unions of invariant tori. This file proves none of these. What it does show for the
program is Theorem 2: because (S) and (V) coincide, **a certificate that "reads finitely many trips" cannot be
complete unless it decides B_strict by an invariant**. A finite-trip rule is a Sigma_1 test on an
r.e. set of finite prefixes. Complete means every B_strict start passes. Sound means every start
that passes is in B_strict. The hard thing is the second half (a finite prefix says nothing
about trip n + 1 without an invariant). I do not prove it cannot be done.

The sibling leaves c1-c2 (finite-horizon rules near a horseshoe), c1-c3 (invariant tori in the 4D
section) and c1-c5 (open certificates and Herman's question) take up those claims. I read only their
headers and status lines. Section 9 adds a different kind of barrier: it rules out soft
proofs of c1, not kinds of certificate.

## 9. Barriers: c1, TD and MOD are independent of the soft properties

### 9a. The soft properties

Theorems 1 to 4 use the flow only through these. Each holds on M1+ by the joins named at the top.

* **P1 (scaling).** For each start x and each lam = 4^j there is a start s_lam x in the class with
  mu(s_lam x) = lam mu(x), the same boundedness, and size(s_lam x) = lam size(x). (J-scale, J-class.)
* **P2.** mu is upper semicomputable: a program lists rationals decreasing to mu(x). (Each finite
  enclosure of the gaps on [0, T] gives an upper bound of the infimum.)
* **P3.** sup size is lower semicomputable. (Same reason, from below.)
* **P4.** The hit set {mu < d} is r.e. (J-hit. It follows from P2.)
* **P5.** "Uniform margin" is the same as B_strict. (J-a2. In a model this is a definition.)

A **model** is a computable family of starts with values mu and size that obey P1 to P5. Programs
may run the start's own code, as the dovetail runs the flow.

### 9b. The three models

Index the starts by pairs (e, lam): e a program, lam = 4^j or another positive rational. All are
bounded. Write k(e) for the step at which e halts, or "never".

* **Model A.** m(e) = d + 2^(-k) if e halts at step k, else d. mu(e, lam) = lam m(e).
* **Model B.** m(e) = d - 2^(-k) if e halts at step k, else d. mu(e, lam) = lam m(e).
* **Model C.** mu(e, lam) = 2 d lam. size(e, lam) = lam (1 + k) if e halts at step k, else lam.

In A and B, size(e, lam) = lam. Each obeys P1 by construction and P5 by definition.

**P2 and P4.** In A, after n steps without a halt the upper bound is d + 2^(-n). It is at least m(e)
and decreases to it (if e halts later at k > n, m = d + 2^(-k) < d + 2^(-n)). In B the upper bound
is d until a halt is seen, then d - 2^(-k). In C, mu is computable. The hit set is r.e. from
these upper bounds. **P3.** In A and B size is computable. In C the lower bound is lam until a
halt is seen, then lam (1 + k). (Checked on the table: `model_A_satisfies_the_soft_axioms`,
`model_C_dec_is_computed_and_size_is_lower_semicomputable`.)

### 9c. The theorems

**Theorem 5 (c1 is not a consequence of P1 to P5).** In model A, B_strict is not decidable.

*Proof.* At lam = 1, (e, 1) is in B_strict iff m(e) > d iff e halts. A decision of B_strict would
decide halting, against J-halt. (`in_model_A_dec_at_scale_one_is_the_halting_set`.) QED

**Theorem 6 (TD is not a consequence of c1 and P1 to P5).** In model B, B_strict is decidable and
T_d is not.

*Proof.* Decision. If lam <= 1, then lam m <= lam d <= d: answer no. If lam > 1, find the least K
with lam (d - 2^(-K)) > d. It exists because lam > 1. Run e for K steps. If e halted at k <= K,
answer whether lam (d - 2^(-k)) > d. Otherwise m > d - 2^(-K), so lam m > d: answer yes. Each case
is correct. (`model_B_dec_is_computed_and_correct`.) T_d: (e, 1) has mu = d iff e never halts. A
decision of T_d decides halting. (`in_model_B_td_at_scale_one_is_the_non_halting_set`.) QED

By Theorem 4, B is then also undecidable in model B. So in the presence of P1 to P5 only, "c1
holds" and "B is decidable" are different statements. Remark 4a was a single instance. This is the
general form.

**Theorem 7 (MOD is not a consequence of c1 and P1 to P5).** In model C, B_strict is decidable
and there is no computable upper bound on size over B_strict.

*Proof.* (e, lam) is in B_strict iff 2 d lam > d iff lam > 1/2: decidable. Suppose a program
gives N(e) >= size(e, 1) for every e. Then e halts iff it halts within N(e) - 1 steps, because
halting at k gives size 1 + k <= N(e). That decides halting, against J-halt.
(`in_model_C_a_size_bound_decides_halting`.) QED

**Corollary 8 (independence).** The trivial model (mu = 2 d lam, size = lam, both computable)
obeys P1 to P5 and has c1, TD and MOD all true. With Theorems 5 to 7: **none of c1, TD, MOD, nor
the implications c1 => TD and c1 => MOD, follows from P1 to P5.** These are all the properties of
the flow that Theorems 1 to 4 and the dovetail use.

### 9d. What this means for the program

1. **No drift-free soft argument closes c1.** A proof of c1 must use a property of the flow that
   model A lacks. In model A the floor sits at d for ever on the non-halting codes, with the
   approach to d hidden. In the flow the analogue is a start whose floor equals d (T_d) or is
   approached by later near-misses. (This reading is an interpretation, not a theorem.) So the property needed is a **modulus for how fast the
   floor is reached**, which is the drift problem itself in another form. This is a sharper
   version of correction 5 and of section 6.
2. **The negative side needs an embedding.** A refutation of c1 on rational starts must
   realise model A (or some undecidable set) inside the flow on M1+. That is the statement UM of
   r2-g9, specialised: a computable map e -> rational start x_e in M1+ with x_e in B_strict iff e
   halts. Nothing known gives it. Known Turing-complete constructions (if any exist for Newtonian
   gravity) are not cited here; I did not search for them and nothing rests on them.
3. **Symmetry does not give MOD.** With masses fixed, the symmetries of the problem that keep a
   rational start rational are rotations by rational angles of a rational cosine and sine,
   translations, boosts, time reversal, and the dilation s_lam. All of them keep size/mu fixed.
   So no argument that only moves x by symmetries and calls Dec can bound size. This is a hand
   remark, not a theorem: it lists symmetries I know of, and I do not prove there are no others.
4. **Where effort should go.** The barriers say c1, TD and MOD each need a fact about Newtonian
   dynamics that is not a scaling or semicomputability fact. For strategy B (restricted verifiers)
   this is good news: on a subclass where such a fact is known (the isosceles leaves c1-b1 to
   c1-b6 by their titles), the reductions of Theorems 1 to 4 apply as they are.

## 10. Which hand joins remain

1. J-a2 (c1-a2 with DR and J-peri).
2. J-scale, J-class, J-hit.
3. J-const (explicit constants).
4. MOD and TD, open.
5. The two models in the program (starts as pairs, Dec as an oracle) are not the flow.
6. J-halt and J-table (section 9).
7. `general_theorem.totum.py` is not touched. Its `--sorries` run was started but not waited for.
