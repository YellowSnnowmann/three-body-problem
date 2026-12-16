# t3-negative-energy-zero-measure-exceptional-set

Serves node T3 of `LEAF_B.md`. Kind as given: new-math (computation).
Status: **refuted as stated, corrected statements proved (conditional on named sorries).**
Adversarial check: sound with fixes (wording only). One caveat: the resonant surfaces k.w = l of the
original text are a countable union of hyperplanes and do contain rational points; the refutation
concerns the Diophantine exceptional set, which is what a KAM verifier actually needs.
Program: `t3-negative-energy-zero-measure-exceptional-set.totum.py`
(`--sorries` lists 6 named sorries: 4 textbook or cited facts, 1 p2 hypothesis, 1 modelling hypothesis).

## Joins by reading, and sources

- J1. **Modelling join (no program checks it).** A "verifier family" is read as a *scheme*: a
  countable list of witnesses w, each with an acceptance set S_w in R^N (N is the number of
  real data in the input format) such that a rational x is accepted iff x is in S_w, and S_w
  is **semialgebraic** (a finite Boolean combination of polynomial signs). Reason: a witness is
  a finite program with exact rational arithmetic and exact sign tests (a1 to a4 of this
  folder), so it cuts R^N by finitely many polynomial signs. Interval enclosures of the flow
  are used only inside w, to decide whether *w* is valid, not whether *x* is in S_w. A
  invariant-set witness (t1-invariant-set-induction) has S_w = the set J_w, a box, polytope or
  ellipsoid. This is how I read the task's "V_j". It is a reading, not a theorem.
- J2. **There is no implemented verifier list in this repository.** I looked at LEAF_B.md, the
  leaf index and notes 9, 11, 13: the KAM route (note 9) is a hand plus one-orbit program, the polar band is subtree H
  (not worked here), the distance floor is the open node S. So "C = the union over all
  implemented verifiers" is an empty or undefined object. The task text calls it a
  computation; there is nothing to compute it from. This file works with the schemes of J1.
- J3. Note 9 (`notes/9-kam-for-leaf-b-on-b2.md`): **header and section 1 read.** It uses
  Figueras-Haro-Luque, Theorem 2.5, with n = 1 and tau = 1 and condition
  |k w - l| >= gamma / k. The paper itself: **not read by me** (note 9 says it read it).
- J4. Notes 11 and 13: **header and verdict read only.** Note 11: a fixed point of a return map
  is a thin set; no fixed-point theorem keeps a start that is merely near an orbit. Note 13:
  Hill stability is an outer wall for 8 of 195 starts and does not give J. Nothing below uses
  more than this.
- J5. [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md): **header and
  section 0 read.** Source of "Delta = 0 is a C^1 hypersurface" (hypothesis H16 there, a hand
  proof under review; global reading GL open).
- [r7-soft-exclusion-impossible](r7-soft-exclusion-impossible.md) section 2: read. Lemmas 1
  and 2 there (countable sets are null) are reused, not re-proved.
- Khinchin (badly approximable numbers are null), Schmidt subspace theorem, Pila-Wilkie,
  Tarski-Seidenberg, Sundman, Chazy, Marchal-Saari, Alekseev (oscillatory sets): **not read,
  named only.** Each use is a named sorry or an explicit remark.
- No float run is used.

## 0. What is wrong with the statement as given

1. **"Union of the underlying open families" is not what a certificate gives.** A certificate
   gives a *sound* set, not an iff. To get "C-complement contains a rational only if the
   exceptional set contains one", one needs completeness on each family (every rational point
   of U_j is accepted). That is an extra hypothesis (Comp). Section 2 proves the corrected
   implication under Comp, and shows it is a tautology that carries no information.
2. **"Each exceptional set is a countable union of real-algebraic or real-analytic
   subvarieties" is false** for the KAM-type verifier. Section 4 proves the exceptional set of
   the Diophantine condition is comeager, null (for tau = 2) and uncountable in dimension one.
   A countable union of proper analytic subvarieties of an interval is countable. For the
   hypothesis actually used in note 9 (tau = 1) the exceptional set has **full** measure.
3. **Exceptional sets of the verifier need not be null at all.** The set of data that no
   verified invariant circle encloses is open when it has an outermost circle, and it holds
   rational points (section 5).
4. **"Zariski-dense rational points on an equality set" is mostly the wrong question**, and
   "show it is finite" is false as asked. Section 3 shows: with semialgebraic acceptance
   sets, a **finite** scheme covers the rational points of a nowhere dense fate F iff
   F-cap-Q is the rational trace of a semialgebraic set of empty interior. If F-cap-Q is
   Zariski dense, there is no finite scheme at all. A countable scheme always exists in
   principle; whether it exists as a *sound, checkable* one is the kind P question of
   t2-finite-checkability-of-witnesses (L5').
5. **The three families are not parallel.** Polar band H is excluded here. "Separatrix
   splitting zero-measure sets" is not an object of any file in the repo. "Equality sets for
   P2" is Delta = 0 of p2. "Distance-floor with margin u0" is node S, which is open.

## 1. Setting and the two lemmas that carry everything

Data space: X is an open subset of R^N. A rational start is a point of Q^N cap X. A fate is
a subset F of X (the set of data on which a given answer is the true one). A scheme for F is a
sequence of semialgebraic sets S_w, each **sound** for F: Q^N cap S_w is contained in F. It
**covers** F if Q^N cap F is contained in the union of the S_w. It is **finite** if there are
finitely many S_w.

**Lemma 1 (rational points are dense).** Q^N is dense in R^N. So a set S with nonempty
interior has rational points, and they are dense in the interior.

**Lemma 2 (semialgebraic dimension).** A semialgebraic S in R^N has nonempty interior iff its
dimension is N. If it has empty interior, its Zariski closure Z is a proper real-algebraic
set. (Standard real algebraic geometry. Sorry `semialgebraic_dimension`, textbook, not read.)

## 2. The reduction that is true, and why it is empty

**Proposition A.** Let U_j be open sets in X (the real families) and let verifier j accept
exactly Q^N cap U_j (Comp). Then Q^N cap X minus C equals Q^N cap (X minus the union of
the U_j). *Proof.* C = Q^N cap (union of U_j) by Comp. Take complements inside Q^N cap X. QED.

So "the complement of C holds a rational point only if the exceptional set E = X minus the
union of the U_j does" is true, and conversely. It says that C misses a rational iff E holds
one. It does not say where E is.

**Proposition B (what a full cover needs, and what it does not need).** Suppose all U_j are
open and C = Q^N cap X. Then E is closed in X and has empty interior (Lemma 1), and
E cap Q^N is empty. Nothing more follows. In particular E need not be null.

*Example (hand proof; the program only re-checks the partial sums for n up to 40 in exact arithmetic, which is a finite instance, not the universal statement).* In X = (0,1) list the rationals
q_1, q_2, ... Take U = the union of intervals of length eps / 2^n around q_n. Each interval is
semialgebraic and open. U contains every rational point of X. Its measure is at most
the sum of eps / 2^n, which is below eps, so E = X minus U has measure at least
1 - eps and is closed, nowhere dense, and has no rational point. So "the exceptional set
has measure zero" is **neither necessary nor sufficient** for coverage. With eps = 1/2, E
has measure at least 1/2.

Hence what must be shown about E is an arithmetic statement about rational points, which is
the content of [r7](r7-soft-exclusion-impossible.md): a measure, dimension or category
property of E cannot decide E cap Q^N. This file does not change that conclusion.

## 3. Equality sets: no finite scheme covers a Zariski-dense set of rational points

**Theorem C.** Let F be a fate set in X whose closure in X has empty interior (nowhere dense).
Let S be semialgebraic and sound for F. Then
(i) S has empty interior and its Zariski closure Z(S) is a proper real-algebraic set;
(ii) Q^N cap S is contained in Q^N cap Z(S).
*Proof.* (i) If S had interior, it contains a ball B. By Lemma 1, the rational points of B are
dense in B and by soundness lie in F. So the closure of F contains B, contradicting that F
is nowhere dense. So S has empty interior, and Lemma 2 gives Z(S) proper. (ii) is trivial. QED.

**Corollary D (no finite scheme for a Zariski-dense F cap Q).**
(a) If a finite scheme S_1, ..., S_m covers F, then F cap Q^N lies in the union of the proper
real-algebraic sets Z(S_i), and in fact equals Q^N cap (S_1 union ... union S_m) (soundness
gives the other inclusion). Conversely, if F cap Q^N equals Q^N cap T for a semialgebraic T of
empty interior, then T is a one-set finite scheme.
(b) So if F cap Q^N is Zariski dense in R^N, **no finite scheme covers F.**
*Proof.* (a) Cover by S_1..S_m gives F cap Q in union of Z(S_i). For the converse, T is sound
and covers. (b) A Zariski-dense set is in no finite union of proper algebraic sets. QED.

**What this says about P2.** Let W be the set Delta = 0 of p2 (fate P, zero-speed escape;
nowhere dense because it is a C^1 hypersurface in the local reading, hypothesis ND_P, from p2
H16, global GL open). Two cases:

* **W is a component of a real-algebraic hypersurface Z.** Then one algebraic equality
  certificate "P(x) = 0 for the polynomial P of Z, and x in the region" is a one-set finite
  scheme. It is sound only if every rational point of that component really is in fate P,
  which needs a proof that W *is* the component, not just that W is contained in it. Nothing in
  p2 shows W is algebraic. W is defined by an infinite-time limit (a stable manifold), and I
  see no reason it is algebraic; I cannot refute it.
* **W is not contained in any proper algebraic set** (the generic expectation for a
  transcendental analytic hypersurface). Then F cap Q^N is Zariski dense in R^N if and only
  if no proper algebraic set contains it. W cap Q^N could be empty, finite, or infinite
  and Zariski dense; **this file cannot say which**. If Zariski dense, Corollary D(b) says
  the "extra certificate type" cannot be a finite scheme of semialgebraic certificates, and
  the claimed finiteness is false.

What can be said about the size of W cap Q^N by a cited theorem: if a compact piece of W is
definable in an o-minimal structure, the Pila-Wilkie theorem bounds the rational points of
height at most T on its **transcendental part** by C_eps T^eps for every eps > 0 (sorry
`pila_wilkie`, not read). The infinite-time stable manifold is not known to be definable. So
no bound is claimed. The bound would only show W cap Q is sparse, which does not help cover it.

**Parametrised certificates.** A "finite" certificate type with a rational parameter, such as
an invariant box J_w with free rational corners, is a countable scheme by this definition. It
can cover a Zariski-dense set by moving a hypersurface through it. So "finite" must mean
"finitely many parameter-free programs", and only then does D(b) apply. With parameters the
claim "it is finite" must be replaced by "each rational point has a witness", which is the
t2 L5' question.

## 4. KAM-type families: the exceptional set of the Diophantine condition

Let omega vary in [0,1] (n = 1, the case of note 9, one area-preserving return map).
Dioph(gamma, tau) = { omega : |k omega - l| >= gamma k^(-tau) for all whole k >= 1, l }.

**Proposition E.**
(a) For fixed gamma and tau, Dioph(gamma, tau) is closed with empty interior, so its
complement (the exceptional set of one verified curve) is **open and dense**, and contains
every rational omega = l/k (take k omega - l = 0).
(b) For tau = 2, the set of omega in [0,1] lying in no Dioph(gamma, 2), gamma > 0, has
Lebesgue measure 0.
(c) The union over gamma = 1/m (any fixed tau) is meager. Its complement N_tau is
**comeager**, hence uncountable, and not contained in any countable union of proper analytic
subvarieties (in R^1 these are countable sets).
(d) For tau = 1 (the hypothesis of note 9, J3), Dioph(gamma, 1) for varying gamma is the set
of badly approximable numbers, which is **null** (Khinchin; sorry `ba_null`). So the
exceptional set of the verifier of note 9 has **full measure** in omega.

*Proof.* (a) Closed: it is an intersection over (k, l) of closed sets. Empty interior: every
rational is outside, and rationals are dense. (b) Fix gamma and tau = 2. For k >= 1 the set
{omega in [0,1] : |k omega - l| < gamma k^-2 for some l} is covered by at most k + 1
intervals of length 2 gamma k^-3. Its measure is at most 2 gamma (k + 1) k^-3 <= 4 gamma k^-2,
since k + 1 <= 2k. Summing, with 1/k^2 <= 1/(k-1) - 1/k for k >= 2 (so the sum is at most 2),
the bad set has measure at most 8 gamma. The set in (b) is inside the bad set for every gamma.
So it has measure at most inf of 8 gamma = 0. (c) A countable union of nowhere dense closed sets
is meager. The complement of a meager set in [0,1] is comeager, which is uncountable by
the Baire theorem (a countable set is meager, and [0,1] is not). A countable union of
closed nowhere dense sets cannot contain a comeager set (Baire). Countable sets are the
only proper analytic subvarieties of R^1. (d) Quoted. QED (a, b, c). (d) conditional on sorry.

**What this does and does not say.** Proposition E is about the *frequency* line. It refutes
the claim "the exceptional set is a countable union of analytic subvarieties" for the
Diophantine condition: in one dimension, it is uncountable. Generalisation to n >= 2 by Baire
works when the frequency map is a local homeomorphism (pull back a meager set), and the null
part for tau > n - 1 is standard (sorry `dioph_null_n`, hand join). I do not claim the three-body
frequency map has this property. It is the nondegeneracy hypothesis of KAM, and note 9 itself
says the twist is measured, not bounded.

Rational data and frequency: for a rational start the frequency omega(x) of the invariant
circle through it is in general **not** algebraic (it is a sum over Fourier modes). Whether
omega(x) for a rational x lies in a Diophantine class is an open number-theory question
(Schmidt would give it for algebraic omega with 1, omega independent over Q; not read; not
applicable if omega(x) is transcendental). I do not claim it.

## 5. Where the real exceptional set of a KAM verifier lies

A KAM wall verifier covers a rational start x only if x is **inside** a verified invariant
circle (note 9: "if the start is inside it, P never takes it out", read). The accepted set is the
union of interiors of verified circles, which is an open set U_KAM (use the rational inner
polygon of a curve, so the acceptance set is semialgebraic: J1). The exceptional set
E = X minus U_KAM is closed. Two facts, one proved here, one remark:

* **Proved.** If E has nonempty interior, it contains rational points (Lemma 1), none of which
  a wall can cover. Whether those points are in the bounded set B is the whole question.
  Bounded motion outside every invariant circle exists in the Sitnikov model (horseshoe
  orbits; Moser, **not read**, quoted via note o3 only as a model). Rational points on them are
  not shown to exist or not.
* **Remark.** In the 2D picture, E is the region outside the last circle and contains the
  chaotic zone. It is positive measure in any model with a last circle. It is not a
  subvariety. A different verifier (F, P, O witnesses) must cover its rational points.

So, for the KAM family, the corrected statement of T3 is not "an exceptional set of zero
measure contains no rational point", but: **every rational point of B lies inside some
verified wall, or has a witness of another kind.** That is a statement about the dynamics of
B, and no measure argument supplies it.

## 6. Distance floor with margin u0

Acceptance sets for "margin at least u0" with an invariant box J are semialgebraic by J1. By
Theorem C, each such set is sound for a nowhere dense fate F only if it lies in a proper
algebraic set, so a finite scheme of them covers F cap Q^N only if F cap Q^N lies in a proper
algebraic set. (A countable scheme is not limited this way.) The claim below that the floor
cannot reach P and O rests on the R and M equivalence of LEAF_B, which I did not re-check. The fates that the floor cannot reach are exactly
those where the margin is 0 in the limit: P (W above) and O (peaks diverge, turn margin
tends to 0 by the R and M equivalence in LEAF_B). So for the floor verifier the exceptional
set contains W and O. Their nowhere density is hypothesis ND_P (conditional on p2) and ND_O
(open; I do not know whether O has interior, and do not claim it).

The hit set H (data with a future pair collision) is not a countable union of real-algebraic
subvarieties of the data space. It is the stable set of the collision manifold, an analytic
immersed hypersurface after regularisation (Sundman; **not read**), flowed for all times. It
contains rational points (collinear starts at rest collide), and these are covered by F2 (a finite hit
witness; the repo's hit convention), not by the floor verifier. I do not claim a complete
description of H.

## 7. Result

1. As stated: **refuted.** Parts 2, 3, 4 of section 0.
2. Corrected statements proved:
   * Prop A and B: the reduction, and that measure zero is not the right property.
   * Theorem C and Corollary D: a finite scheme of semialgebraic certificates cannot cover a
     Zariski-dense set of rational points of a nowhere dense fate. This is the precise form of
     "the extra certificate type is finite" and shows it fails when Zariski density holds.
   * Prop E: the KAM exceptional set in frequency is open dense for fixed constants, null for
     tau = 2, comeager (so uncountable) for the union, and of full measure for tau = 1.
3. Not decided (named): whether W cap Q^N is empty, finite, or Zariski dense; whether W is
   algebraic; whether O is nowhere dense; the rational points on bounded non-wall orbits;
   the n >= 2 frequency statements.
4. The "first concrete uncovered family" asked for: none is produced. What is produced is the
   obstruction pattern: a rational point of F cap Q uncovered by every finite scheme needs
   F cap Q Zariski dense, and no such point or family is exhibited here.
