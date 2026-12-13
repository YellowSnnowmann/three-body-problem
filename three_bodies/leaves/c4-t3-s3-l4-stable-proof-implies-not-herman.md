# c4-t3-s3-l4: a perturbation-stable proof, and what Herman's question leaves for a proof of membership

Serves core problem c4-t3, strategy S3 (coincidence route), lemma 4.
Program: [the checks](c4-t3-s3-l4-stable-proof-implies-not-herman.chem.py)
(`uv run chemlean FILE` passes with no error. `--sorries`: 12 theorems, 7 exact checks, 5 named sorries,
5 theorems resting on them. No float is used.)

## Status

**proved-conditional, with two corrections to the statement as posed.** Nothing here is `proved`.

* **Correction 1. "V_x = M" never holds.** M is the energy level. The angular momentum is a polynomial
  first integral (checked in the program for the Kepler lift), and it is not constant on M (also checked).
  So V_x, the Zariski closure of the orbit, always lies in a proper subvariety of M. The lemma as posed is
  true and empty. The right ambient set is the joint level W = {H = e, L = l} (section 1), and the right
  hypothesis is V_x = W. Everything below is stated for W.
* **Correction 2. "Every BV witness is stable" is true only under a strictness convention.** A witness may
  test a non-strict inequality at the start (x on the edge of a start box, or a barrier value equal to 0). Then x
  can sit on the boundary of the set the witness accepts, or that set can have empty interior (section 3).
  The fix is not to repair the claim, but to prove a stronger one that covers every case (Theorem 4):
  **under Herman, at a start with V_x = W, every semialgebraic acceptance set has local dimension at most
  dim W minus 2.** That kills the stable, the weakly stable and the codimension-one equality cases together.

What is proved by hand, from named joins:

* Theorem 1: every witness of the t2 formats has a semialgebraic acceptance set, stable at x under the
  strictness convention. (Join J-fmt.)
* Theorem 2: a stable proof at x gives a relatively open piece of V_x inside the answer set, and an open
  piece of W if V_x = W. (Point-set, short.)
* Corollary 3: under Herman and the right joins, no stable proof at a start with V_x = W, for B; for O and P with the
  extra premises named there.
* Theorem 4: the codimension-two statement above (needs J-SA, J-flow).
* Section 6 says exactly what a proof that works at such a start cannot be, and names what it could be.

Caveat on "under Herman". The hypothesis used is Herman's question **on the joint level W** (H_A), through J-W.
That is not a consequence of Herman's question on the energy level M: W has measure zero in M, so "Omega nowhere
dense in M" says nothing about Omega meet W inside W. Read every "under Herman" here as "under H_A".

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J-fmt.** The set of starts a t2 witness accepts is a semialgebraic set: a box cut by an invariant variety
  and by finitely many polynomial conditions on the start. Read from `t2` sections 1, 3, 4 (the checks of the
  chain, the barrier and the box graph depend on y only through "y in Y0 and in V0"). Sorry
  `acceptance_sets_of_the_t2_formats_are_semialgebraic`. Not true for the exact equality of format F_P (2b)
  at a later crossing state: that acceptance set is analytic, not semialgebraic (section 6).
* **J-SA.** Local dimension and stratification of semialgebraic sets; the Zariski closure of a semialgebraic
  set of dimension k has dimension k. Textbook (Bochnak, Coste, Roy, *Real Algebraic Geometry*). **Recalled, not
  read.** Sorry `semialgebraic_local_dimension_and_zariski_closure`.
* **J-flow.** Flow-box theorem, inverse function theorem, and analyticity of t -> f(Phi_t y) for a polynomial
  field. Textbook, **not read**. The two toy computations are checked in the program.
* **J-W.** On the regular part of W the flow keeps a measure that is positive on open sets and finite on
  compacts (disintegration of the Liouville measure over the regular values of (H, L)). Hand, **not shown**. It is
  what lets `c4-t3-s1-l1` run on W instead of M (l1 Remark 4 and Remark 5 say the same: without such a measure the
  lemma is false). Sorry `herman_on_the_joint_level_gives_empty_interior_of_the_answer_sets`.
* **J-H.** Herman, ICM 1998, section 7 (the Question): **quoted** from the c2 and c4 leaves, which had it from web
  snippets. **Not read.** Only the name of the question is used, and it enters only as the hypothesis H_A below.
* **Q_P.** Every orbit of kind P eventually enters the local stable hypersurface of parabolic infinity (t2 section
  5.1). **Quoted, not read.** Used only for kind P in Corollary 3 and Theorem 4(P).
* **(Zmeas).** The premise "mu(P_d) = 0" of `c4-t3-s1-l2` Corollary 4.3'. **Open, not known.** Used only for
  kind O. (S3 calls "Z" the special strata. To avoid the clash it is named (Zmeas) here, and the strata are called
  Z_V in section 1.)

Read in this session: `t2-finite-checkability-of-witnesses.md` (sections 0 to 5, in full), `c4-t3-s1-l1`
(sections 0 to 9), `c4-t3-s1-l2` (section 4), `c3-p2-s2-l5` (lines 60 to 175), `c1-c5` (sections 1 to 4), the
header of `a4-sign-tower.md`. I did not search the literature; nothing outside the repo is used beyond the
textbook facts above. The a1 to a4 leaves are used only as examples of "exact arithmetic on x" (section 6).

## 1. Setting, and why V_x = M has to be replaced

Fix masses, G = 1, a rational start x with energy e < 0. Work in the lifted polynomial coordinates of t2 (the
three gaps become variables s_ij = 1/r_ij, so the field X is polynomial; centre of mass at rest). Phi_t is its flow.

* **The orbit and V_x.** V_x is the Zariski closure of the forward orbit {Phi_t x : t >= 0}: the common zero set of
  all polynomials that vanish on it. (c3-p2-s2-l5 uses the smallest invariant variety. For a polynomial field the two agree, by the
  Taylor argument of Lemma 0 below. Here I only need the closure of the orbit, and it is defined for every x.)
* **Lemma 0 (invariant varieties contain V_x).** If V is a real algebraic set that is invariant (it contains
  the orbit of every y in V) and x is in V, then V_x is inside V. *Proof.* V contains the orbit of x and is Zariski closed.
  []
* **Lemma 0' (when a variety is invariant).** If I is an ideal of polynomials with X f in I for every f in I,
  then V(I) is invariant. *Proof.* Let y be in V(I), f in I. The function t -> f(Phi_t y) is real analytic. Its
  k-th Taylor coefficient at 0 is (X^k f)(y) / k! and X^k f is in I, so it vanishes. So f(Phi_t y) = 0 on the
  connected interval of existence. [] (J-flow.)
* **The joint level.** The energy E and the angular momentum vector L are polynomial first integrals.
  The program checks E and L_z on the planar Kepler lift, for all values (`the_energy_is_a_first_integral`,
  `the_angular_momentum_is_a_first_integral`). So V_x lies inside W(x) = {E = e, L = l} with l = L(x).
* **Correction 1.** M = {H = e} contains states of different angular momentum. The program has two states of
  the Kepler lift, on the distance constraint, with E = -1/2 and L_z = 1 and 0
  (`angular_momentum_is_not_constant_on_one_energy_level`). So W(x) is a proper subset of M and V_x is never M.
  In the lemma as posed ("a stable proof at x with V_x = M") the hypothesis is never met.
  The repo's earlier phrase "an accepted witness needs a proper invariant variety" (t2 Corollary 5.1) is
  met for free, by the integrals of motion, and says less than it seems to.
* **Z_V.** Put Z_V = { x : V_x is not W(x) }, the starts whose orbit lies in a proper invariant variety beyond the
  integrals. Whether a rational start has V_x = W(x) is not known (c3-p2-s2-l5 says the same). "Rational x off
  Z" in the S3 text is read as: rational x off Z_V, so V_x = W(x).
* **Smooth points.** Assume x is a smooth point of W(x) (a regular value of (H, L) and the orbit
  not in the collinear locus). Write n = dim W(x). J-W gives the measure on W.

**Answer sets.** For a in {B, O, P} let A_a be the set of starts in W whose final motion is a. Each A_a is
flow invariant in both directions where defined: if Phi_s z = y with s >= 0 then z is in A_a iff y is. (For B: the
segment of the orbit on [0, s] is compact, so it has a positive floor. For O and P the answer is a tail
property.) Let A be one of them, or their union.

**Hypothesis H_A.** A has empty interior in W.

* For A = B: H_B follows from Herman's question on W. If U open in W lies in B, then `c4-t3-s1-l1` Corollary 2 (on W,
  by J-W) puts U inside the non-wandering set. So an open piece of B is a non-empty open piece of Omega, against
  "Omega nowhere dense". This is `c4-t3-s1-l1` Corollary 3 transferred to W. It rests on J-W and J-H.
* For A = O: `c4-t3-s1-l2` Corollary 4.3' gives it from Herman and (Zmeas).
* For A = P: t2 Theorem 8 gives it from Q_P, no Herman needed.

## 2. Definitions

A **scheme** is a rule that takes a finite datum d and a start y and says yes or no. It is **sound for A**
if yes(d, y) implies y in A. Its **acceptance set** for d is S(d) = { y in W : yes(d, y) }. A **proof of x in A**
is a datum d with x in S(d).

* d is **stable at x** if x is in the interior of S(d) relative to V_x (so V_x near x lies in S(d)).
* d is **weakly stable at x** if S(d) has a non-empty interior relative to V_x and x is in the closure of that interior.
* d is **semialgebraic** if S(d) is a semialgebraic set (J-SA).

"The same proof applies to every x' near x in V_x" is the first definition: x' near x and in V_x gives yes(d, x').
Why V_x and not W: a proof can use identities that hold on V and are false off it, so it can only be reused on V_x.

**Strictness convention (SC).** The yes-test on y at the start is a finite conjunction of: (i) strict polynomial
inequalities p(y) > 0, (ii) polynomial equalities q(y) = 0 that are identities on an invariant variety V
through x (Darboux or first integral type, section 3), and (iii) membership of y in the interior of a start box.
Non-strict versions of (i) and (iii) are allowed only if they are not binding at x (strict at x).

## 3. Theorem 1: the t2 witnesses

**Theorem 1.** Assume J-fmt. Let d be a witness of F_B, F_P (with P2 of kind (a)) or F_O, with checks D1 to D4'
(t2 section 3). Then S(d) = Y0 meet V0 meet C, where Y0 is the start box, V0 is M or an invariant variety given by
Darboux identities checked in d, and C is cut out by finitely many polynomial conditions on y at the start. S(d) is
semialgebraic, and sound. If d satisfies SC and x is in the interior of Y0, then d is stable at x.

*Proof.* In each check of t2 sections 1 to 4, the data are boxes and polynomials in d, and the test reads y only
through (a) y in Y0, (b) the identities that put y on V0, and (c) exact conditions at the start (the sign
test A, a barrier g_i(y) >= 0 when the tail starts at y itself). The chain steps (P), (E) of t2 Theorem 1 and the
box inclusions are conditions on boxes. They do not depend on y in Y0, and by interval inclusion
(the program checks monotonicity exhaustively: `a_smaller_start_box_gives_a_smaller_product_box`) they stay true
for any smaller start box. So S(d) is as stated: semialgebraic, as every condition is polynomial. Soundness is
t2 Theorems 1, 3, 4 and D2, stated there for every point of the box or variety. Under SC and x in the interior
of Y0, the set S(d) is, near x, V0 meet an open set. V0 is invariant and contains x, so it contains V_x (Lemma 0),
and S(d) meet V_x contains a relative neighbourhood of x in V_x. []

(This is t2 Theorem 5, restated with the acceptance set instead of the pre-image of the end box, which is
all that a stability statement can use: the true pre-image Phi_t^{-1}(Y1 meet V0) is larger but is not a set the
verifier tests.)

**Where SC fails (so the claim "every BV witness is stable" is false as stated).**

* x on the edge of Y0, for instance a coordinate of x equal to an endpoint of its interval. Then S(d) is a closed
  box and x is on its boundary. d is weakly stable, not stable.
* A non-strict barrier g >= 0 with g = -h^2 accepts exactly {h = 0} (`minus_a_square_is_nonnegative_exactly_when_it_is_zero`).
  This is an equality in disguise. If h is the angular momentum minus its value it is V0, fine. If h is not
  a first integral, S(d) has empty interior in V_x; d is not even weakly stable.

Both are covered by Theorem 4.

## 4. Theorem 2: a stable proof gives an open piece

**Theorem 2.** Let d be a sound proof of x in A, stable at x. Let S = S(d) be of the form V meet O, with V an
invariant real algebraic set containing x and O open in the ambient space (this is what (i) to (iii) of SC give).
Then S meet V_x is open in V_x, contains x, and lies in A. If V_x = W, then A contains a neighbourhood of x in W.

*Proof.* V contains V_x (Lemma 0). So S meet V_x = O meet V_x, open in V_x. It lies in S, so in A by soundness.
If V_x = W it is an open neighbourhood of x in W. []

The statement is almost a tautology. The weight is in what it excludes (Corollary 3) and in what SC has to
say about V (Lemma 0): the conclusion is an open piece of V_x, **not** of V, and V_x can be much smaller
than the variety the witness names.

## 5. Corollary 3: the lemma, in the corrected form

**Corollary 3 (the lemma c4-t3-s3-l4).** Assume J-W, and H_A for A = B (Herman on W), resp. A = O (Herman on W and
(Zmeas)), resp. A = P (Q_P). Let x be a rational start with V_x = W(x), smooth point of W. Then no proof of
x in A is stable at x, and no proof is weakly stable at x with the interior piece inside V_x.
So **under Herman, any rational x off Z_V that lies in X must have a proof that is not stable at x.**

*Proof.* A stable proof gives a neighbourhood of x in W inside A (Theorem 2, V_x = W). That is an interior point
of A. H_A says A has no interior. A weakly stable proof gives a non-empty open piece of V_x = W inside A:
same contradiction. []

Remark (the three kinds). For P, Corollary 3 does not need Herman: it is t2 Theorem 8 and rests on Q_P (not read).
For O it needs (Zmeas), which is unknown. For B it is the Herman question. If the answer to Herman's question on W is
"no" (some open set of B), then a stable proof can only exist at a point of int B (Theorem 2). The converse
(a stable proof at every point of int B) holds only for a scheme that is complete on open sets, which is not shown here.
Theorem 1 of `c1-c5` ("an open certificate accepts x iff x is in the interior of the accepted set") is the same kind of
point-set statement.

## 6. Theorem 4: the codimension-two form, and what a non-stable proof is

The corrections of section 3 show that "stable or not" is the wrong cut. The right cut is the dimension of the
acceptance set at x.

**Theorem 4.** Let A be flow invariant and satisfy H_A. Let x be in A, a smooth point of W with V_x = W, n = dim W.
Let S be a semialgebraic set with x in S and S meet W inside A. Then the local dimension of S meet W at x is at
most n - 2.

*Proof.* Put S' = S meet W, a semialgebraic subset of the manifold W near x. Suppose the local dimension at x is k >= n - 1.
By J-SA there is a connected smooth analytic stratum N of S' of dimension k, with x in its closure (shrink to the
smooth part of W).

*Case k = n.* N is open in W, inside A, against H_A.

*Case k = n - 1, X transversal at some point p of N.* The map F(m, t) = Phi_t(m), m in N, |t| small, has
derivative T_pN + R X(p) = T_pW at (p, 0). By the inverse function theorem its image contains an open set of
W. Each Phi_t(m) is in A (flow invariance in both directions where defined) so A has interior. Against H_A.
(The toy: `a_transversal_slice_sweeps_an_open_set_in_the_rotation_toy`.)

*Case k = n - 1, X tangent to N everywhere.* Let I = the ideal of all polynomials vanishing on N and Y' = V(I) its
Zariski closure. For f in I, the derivative of f along curves in N is zero, and X is tangent to N,
so X f vanishes on N, so X f is in I. By Lemma 0', Y' is invariant. By J-SA dim Y' = n - 1. x is in the
closure of N, so x is in Y' (Zariski closed sets are closed). By Lemma 0, V_x is inside Y'. But V_x = W, of dimension n.
Contradiction. (The toy: `a_tangent_hypersurface_has_an_ideal_closed_under_the_field`.) []

**What this says about the S3 dichotomy.** In the "Yes" branch (a rational point of X off Z_V), the proof that places x
in X cannot be one of the following:

1. a stable or weakly stable proof (Theorem 4 with k = n);
2. a proof whose acceptance set contains a hypersurface piece through the closure point x, such as one with
   an equality that is not an identity of a variety V in section 2 (k = n - 1, semialgebraic);
3. in particular, any semialgebraic scheme (chains, barriers, box graphs, Sturm-decided inequalities, exact
   radical towers) has, at such an x, acceptance sets of codimension at least 2.

Codimension two is possible. A rational x lies on many Q-varieties of any codimension, and a countable family of
codimension-two sets can cover all rational points. So Theorem 4 does not prove that no scheme covers X on rational
points. It says that such a scheme must accept x only through conditions on x that are "thin" (two independent
equations that are not invariant), i.e. exact arithmetic on x, as in a1 to a4 (heights, radical identities).
Whether that can be sound for B is open. I do not claim it cannot.

**Not covered (so the theorem does not overreach).**

* **Non-semialgebraic acceptance sets.** The step dim Y' = dim N needs J-SA. For an analytic hypersurface N
  the Zariski closure can be all of W. The stable manifold of parabolic infinity W_loc is exactly such an invariant
  analytic hypersurface inside A_P (t2 section 5.1). So for kind P, F_P (2b) (equality at a later crossing state) has
  an acceptance set that is not semialgebraic, and Theorem 4 does not bar it. This is the open L5' of t2 in other words.
* **Infinitely many open conditions.** A KAM-type proof that x is in a Cantor set of positive measure checks
  |k . omega(x)| >= gamma |k|^(-tau) for every k. Each is open, the intersection is not. A finite verifier
  could check infinitely many of them only by a single argument about the exact number (a Diophantine property of
  algebraic numbers, for example). That is a non-semialgebraic acceptance set of empty interior and positive
  measure, which Theorem 4 does not touch. This is a remark on what "a new kind of exact arithmetic proof" could be;
  nothing is proved about whether such a thing exists. The liouville-gap leaf (`c3-p2-s1-l3`) is the nearest repo item. **Not read in this session.**
* **Starts with V_x smaller than W.** Not covered. Then the whole analysis moves to V_x, and needs a
  measure on V_x (J-W for V_x, l1 Remark 4). This is the S1-L2 gap of `c4-t3-s1-l1`.
* **A semialgebraic S with x not smooth in W.** Not covered.

## 7. Does the corrected claim answer the task's "why"?

The task says this "fixes what T3-gen would need to invent once BV is ruled out" and "is a precise statement
of what a semidecision for B on rational starts cannot be". The answer, from the above:

* A semidecision for B on rational starts off Z_V cannot be given by a scheme whose acceptance sets are
  semialgebraic of codimension at most one at the accepted point (Theorem 4), under Herman on W.
* Whether it can be given by a scheme with codimension-two acceptance sets, by an analytic one, or by an
  infinite family of open conditions, is not decided here.
* It also cannot be said "BV is ruled out" without Herman on W and J-W. The statement is conditional on a
  problem that is open (Herman) and that goes the other way if the answer is no.

## 8. Sublemmas left, in order of how much they would change the picture

1. **L-W.** J-W: write the invariant measure on W and check the three conditions of `c4-t3-s1-l1` Remark 4
   (flow keeps it, finite on compacts, positive on opens), and the compactness of the sets F_R in W. Without it
   Herman on W is not tied to the proved lemmas. Hand, short, not done.
2. **L-fmt.** Make J-fmt a program: a type for witnesses and a function from a witness to its acceptance set as a
   Boolean combination of polynomial conditions, with a proof that the verifier of t2 agrees with it.
3. **L-V.** Replace V_x = W by the case V_x a proper subvariety of W, with an invariant measure on it
   (l1 Remark 4). This decides whether Theorem 4 holds at starts in Z_V, where P-witnesses live.
4. **L-an.** Extend Theorem 4 to subanalytic acceptance sets and say exactly when an invariant analytic
   hypersurface in A is possible for B or O (for P it is W_loc).
5. **L-Z.** Whether a rational start with V_x = W(x) exists. If none exists (all rational starts lie in Z_V), the
   S3 "Yes" branch is empty and the dichotomy collapses to Z_V, which is a different problem.

## 9. What is shown and what is not

Shown by the program: the two integrals, non-constancy of L_z on the level, the disguised equality, interval
monotonicity, the two toy facts for the flow-box and the tangent ideal. Shown by hand with named joins: Lemmas 0 and 0',
Theorems 1, 2, 4, Corollary 3. Not shown: J-fmt, J-SA, J-flow, J-W, Herman (H_B), Q_P, (Zmeas), anything about
whether a rational start with V_x = W exists. A float run is not used anywhere.
