# c4-t3-s1-l1: an open set of bounded, floored states is non-wandering

Serves core problem c4-t3, strategy S1 (Herman reduction), lemma 1.
Program: [c4-t3-s1-l1-bounded-interior-is-nonwandering.chem.py](c4-t3-s1-l1-bounded-interior-is-nonwandering.chem.py)
(`uv run chemlean FILE` passes. `--sorries` lists 8 named sorries, and 9 theorems rest on them; 3 exact toy checks pass).

## Status

**proved-conditional.** The claim is true as stated, and a bit more is true. Every step is
written out by hand below. What is not shown is textbook: Liouville's theorem, Baire's theorem,
and the basic facts of ODE flows (J-L, J-B, J-F). Those are named `sorry`s. Poincare recurrence is
not used as a quoted result: a three-line pigeonhole proof replaces it (section 4).

Three remarks on the task text.

* **R1. "A piece with interior" is too weak.** Baire gives a dense open part W of U on which the
  diameter bound is uniform. Since Omega is closed, W in Omega gives all of U in Omega. So the
  claim "U lies in Omega" is proved in full, not on a piece (section 5).
* **R2. Poincare recurrence is not needed in its a.e. form.** An open set W of positive measure
  inside a compact forward invariant set returns to itself at arbitrarily late integer times. That
  is the pigeonhole principle plus injectivity (section 4).
* **R3. The floor d is used only to make F_R compact.** With a floor that depends on the
  start, the same proof works: Baire runs over the pair (1/d, R) (Corollary 2, section 7).

What the lemma does **not** reach: the kind O (the diameter is unbounded along the orbit, so no
compact piece exists); the kind P (see t2); an open set inside a proper invariant variety V, where
the statement is false in general (section 8). It also says nothing about the rational start itself
being non-wandering or not in B.

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J-L.** Liouville. On the level M = {H = e} (centre of mass at rest at the origin) the flow
  Phi_t is a diffeomorphism of its open domain D_t onto an open image, and keeps the Liouville
  measure mu = (volume form) / dH. Textbook, recalled, **not read.** Named `sorry`
  `liouville_keeps_the_measure_of_the_level`. For the time change, mu / phi (J-H).
* **J-F.** ODE facts for the smooth field X_H on the open set P of positive gaps. The set of
  (t, y) where the solution exists is open, Phi is continuous there, each Phi_t is injective, and a
  forward solution that stays in a compact subset of P exists for all t >= 0 (escape lemma).
  Textbook, **not read.**
* **J-B.** Baire. A manifold, and so an open subset of one, is a Baire space. Textbook, **not read.**
* **J-R.** M is a manifold and mu has a smooth positive density. Shown in section 1 by hand
  (Euler's identity). The identity itself is checked at two rational points by the program.
* **J-H.** Herman's time change. H_e = phi_e (H - e) with phi_e smooth and positive on P and
  going to 0 at collisions, as I read it in the c2 leaf. I did not read the definition in
  Herman's paper. Used only in section 6.
* **J-D.** Definitions. "Bounded" means sup of the diameter over t >= 0 is finite. "Floor"
  means every gap is at least d for all t >= 0. J3 of the t3 leaf (at most or less than) is not
  settled here. With "less than" read d as a slightly smaller number. Nothing changes.

Sources.

| Source | Status |
| --- | --- |
| LEAF_B.md; leaves/README.md; leaves/ROUND2.md (hard-core list) | read |
| c2-m1-c1-certifying-set-with-interior-is-nonwandering.md, sections 0 to 6 | read. Sections 1 and 6 are re-used. Its proof of Poincare is not used. |
| r2-g9-t3-bounded-certificate-boundary.md, J4, Propositions 1 and 2 | read. J4 (bounded speeds) is re-proved in section 1. |
| t2-finite-checkability-of-witnesses.md, Theorem 5 and Corollary 5.1 | read (headers and statements). Used in section 9 only. |
| Poincare recurrence, Liouville, Baire, escape lemma | textbook, **not read.** Poincare is replaced by section 4. |
| Herman, ICM 1998, section 7 (Question in 7.3) | **quoted** from the c2 leaf, which had it from web search snippets. The paper was not read. Nothing rests on it beyond naming the question. |

No float run is used. Where the program is exact it is a toy check of a hand step.

## 0. Setting

Spatial three bodies, masses m1, m2, m3 > 0 (any positive reals; rational is not needed),
G = 1. P is the set of (q, p) with centre of mass 0, total momentum 0, and all three gaps positive.
H = T + V where T is the kinetic energy and V = -U, U = sum_{i<j} m_i m_j / |q_i - q_j|. Fix
e < 0. M = {H = e} inside P. gap(y) is the least gap, diam(y) the largest. X is the Hamiltonian
field, Phi_t its flow, D the open set of (t, y) where the solution exists.

For fixed d > 0 define

    B_d = { y in M : Phi_t(y) exists for all t >= 0, gap(Phi_t y) >= d for all t >= 0,
                     and sup_t diam(Phi_t y) < infinity }.

The existence for all t >= 0 is part of the definition. It need not be taken from Painleve.

A point x of M is **non-wandering** if for every open neighbourhood V of x in M and every T there is
t > T and a point y in V with (t, y) in D and Phi_t(y) in V. Omega is the set of them.

## 1. Facts about the level

**(F1) The level is regular.** dH = 0 needs p = 0 and grad U = 0. U is homogeneous of degree -1
in q, so by Euler q . grad U = -U < 0 on P, hence grad U != 0. (The program checks the identity
exactly at two rational collinear states, and that grad U is not 0 there.) So M is an
embedded submanifold and mu has a smooth positive density. Therefore **mu(W) > 0 for every
non-empty open W in M, and mu(K) < infinity for every compact K in M.**

**(F2) The compact set K_{d,R}.** For d > 0 and R > 0 put
K_{d,R} = { y in M : gap(y) >= d, diam(y) <= R }.
It is compact. Proof: positions are bounded by R (the centre of mass is 0). On M,
T = e + U <= e + (m1 m2 + m1 m3 + m2 m3) / d, so the momenta are bounded (this is J4 of the t3 leaf).
The conditions gap >= d, diam <= R, H = e are closed in the ambient space, and gap >= d keeps the set
inside P. A closed bounded subset of a Euclidean space is compact. []

## 2. The pieces F_R

For R in N put

    F_R = { y in M : Phi_t(y) exists, and lies in K_{d,R}, for every t >= 0 }.

**Lemma A.** (a) B_d is the union of F_R over R in N. (b) Each F_R is forward invariant:
Phi_s(F_R) is inside F_R for s >= 0. (c) F_R is compact. (d) F_R is inside D_t for every t >= 0,
so Phi_t is defined on all of F_R.

*Proof.* (a) A point of B_d has all gaps >= d and sup diam < infinity along its orbit. Take R an
integer above the sup. The reverse inclusion is the definition. (b) and (d) are the definitions:
the orbit of Phi_s(y) is the tail of the orbit of y. (c) F_R is inside the compact K_{d,R}, so it is
enough to show it is closed. Let y_k in F_R converge to y in M. y is in K_{d,R} since that set is
closed. Let tau in (0, infinity] be the forward maximal time of y. For every t < tau, the point
(t, y) is in D, and D is open and Phi continuous (J-F), so for large k (t, y_k) is in D and Phi_t(y_k)
converges to Phi_t(y). Each Phi_t(y_k) is in K_{d,R}, which is closed, so Phi_t(y) is in K_{d,R}.
If tau were finite, then Phi_t(y), for t in [0, tau), would be a forward solution that stays in the
compact K_{d,R}, which is inside P, and the escape lemma (J-F) says it then exists beyond tau. That is a
contradiction. So tau = infinity and y is in F_R. []

This is where the floor is used. Without gap >= d, F_R is not inside P-compact, and neither
completeness nor closedness holds.

## 3. Baire

**Lemma B.** Let U be open in M with U inside B_d. Let W be the union over R in N of the interior
(in M) of F_R intersected with U. Then W is open in M and dense in U.

*Proof.* By Lemma A (a), U is the union of the sets F_R intersected with U, each closed in U (F_R is
compact in the Hausdorff space M, so closed in M). U is an open subset of a manifold, hence a Baire
space (J-B). In a Baire space, if a countable union of closed sets covers the space, then the union
of their interiors is dense. The interior of F_R intersected with U inside U is the interior of F_R
intersected with U inside M, since U is open. Each is open in M. []

(Here, and only here, the passage from "bounded orbit" to "uniformly bounded on an open set"
happens. The uniform bound is on W, not on all of U.)

## 4. An open subset of F_R is non-wandering

**Lemma C.** Let W be a non-empty open subset of M inside F_R. Then W is inside Omega.

*Proof.* Let x be in W, V an open neighbourhood of x in M, and T > 0. Put W' = V intersected with W.
It is open, non-empty, and inside F_R. Choose an integer n0 > T. Write S = Phi_{n0}. By Lemma A (d) S
is defined on F_R, and S(F_R) is inside F_R by (b). Let c = mu(W') > 0 (F1) and L = mu(F_R) < infinity.

*Measure.* S is the restriction of Phi_{n0} to an open set D_{n0}, a diffeomorphism onto an
open image that keeps mu (J-L). So, for every k >= 0, S^k(W') = Phi_{k n0}(W') is a Borel set
(a diffeomorphic image of an open set; it is open), inside F_R, and mu(S^k(W')) = c.

*Pigeonhole.* Choose an integer m with m c > L, that is m + 1 sets S^0(W'), ..., S^m(W'). Their
total measure is (m+1) c > L = mu(F_R) >= mu(union). So they cannot be pairwise disjoint (if they were,
the measure of the union would be the sum). Take 0 <= j < i <= m with S^j(W') meeting S^i(W').
So there are a, b in W' with S^j(a) = S^i(b) = S^j(S^{i-j}(b)). Phi_{j n0} is injective (J-F),
so a = S^{i-j}(b) = Phi_{(i-j) n0}(b). Let t = (i-j) n0. Then t >= n0 > T, b is in W' (inside V),
Phi_t(b) = a is in W' (inside V). So x is non-wandering. []

Poincare recurrence is the same argument sharpened to almost every point. The lemma needs only
this pigeonhole form. The program checks the finite analogue exhaustively (all permutations
of 6 points, every power step n0, every non-empty subset): section 1 of the program.

## 5. The claim

**Theorem 1 (the lemma c4-t3-s1-l1).** Fix masses and e < 0, d > 0. If U is open in M and U is
inside B_d, then U is inside Omega. In particular Omega has non-empty interior in M if
B_d does.

*Proof.* Lemma B gives W open and dense in U. Lemma C applied to the open sets (interior of F_R)
intersected with U shows every point of W is in Omega. Omega is closed in M: let x_k in Omega converge
to x, V an open neighbourhood of x and T given. For large k, V is an open neighbourhood of x_k. So there
are t > T and y in V with Phi_t(y) in V. So x is in Omega. Hence the closure of W in M is inside
Omega, and U is inside that closure (W dense in U). []

## 6. Herman's time change

Herman's flow Psi is the flow of the field phi X, where phi > 0 is smooth on P (J-H), on the level M.
On M the Hamiltonian field of H_e = phi (H - e) is phi X_H, since H - e vanishes there. Its orbits are those
of Phi, run at the rate phi. Its Liouville measure is mu_phi = mu / phi (since dH_e = phi dH on M).

**Theorem 1'.** The statement of Theorem 1 holds for Psi in place of Phi, for the same B_d and the same
U. In particular U lies in the non-wandering set Omega_Psi.

*Proof.* The sets B_d, F_R are unions of orbits and are defined by conditions on the orbit as a
set, so they are the same for Psi and Phi. On K_{d,R} (compact in P) phi is continuous, positive,
so bounded between constants 0 < phi_min <= phi_max. A forward orbit of Phi that stays in K_{d,R}
is traversed by Psi with speed at least phi_min and at most phi_max times that of Phi. So the
Psi-orbit exists for all s >= 0, and stays inside K_{d,R}. Thus Lemma A holds for Psi (closedness is
shown the same way, using the continuity of Psi on its open domain). mu_phi(F_R) is at most
mu(F_R) / phi_min, finite. mu_phi has a positive density, so open sets have positive mass. Psi
keeps mu_phi (J-L applied to H_e, a smooth Hamiltonian on P). Lemma B does not involve the flow. Lemma C and
Theorem 1 run word for word with mu_phi and Psi. []

Note for the reading: the choice phi going to 0 at collisions does not enter. The proof only needs phi
positive and continuous on the compact K_{d,R}. So the same holds for any positive time change.

## 7. Corollaries

**Corollary 2 (no fixed floor).** Let B = the union over d > 0 of B_d, the set of M-states that are
bounded, and whose orbit keeps some positive floor. If U is open in M and inside B, then U is in Omega.
*Proof.* Write U as the union over (n, R) of U intersected with F_{R}^{(1/n)}, where the superscript
marks the floor d = 1/n. Each is closed in U and the pair index is countable. Lemma B's argument is
unchanged (Baire over pairs), Lemmas A and C are applied at d = 1/n. []

**Corollary 3 (conditional on the Herman question).** If Herman's Question has the answer yes
for the level M (Omega is nowhere dense in M, that is, since Omega is closed, Omega has empty interior), then
B has empty interior in M, and so does every B_d. Conversely, a non-empty open subset of B would
answer the Question negatively. (The Question as quoted: "Is for every e the non wandering set of
the Hamiltonian flow of H_e on H_e^-1(0) nowhere dense in H_e^-1(0)?" Quoted, not read. Its level may be larger than M (it may add collision states where phi = 0; J-H, unread). Only
that M is open in it is used: then U open in M is open in it, orbits from M stay in M, and the
claim holds. Omega here is Omega_Psi of Theorem 1'.)

## 8. What fails inside an invariant variety

The task asks to use the lemma "on each invariant Q-variety a scheme uses". The proof needs more
than the lemma as stated.

**Remark 4 (hypotheses transferred to V).** Let V be an invariant subset of M that is a
manifold (or a locally closed set that is Baire), with a measure nu such that (i) nu is kept by the flow
restricted to V, (ii) nu is finite on compacts, (iii) nu is positive on non-empty relatively open sets of V.
Then Theorem 1 holds for U relatively open in V and inside B_d, by the same proof with V in place of M
(the proof of Lemma A uses that V is closed in the ambient set, so take V closed in P, or replace V
by its closure and note U is inside it). Without (i) to (iii) the statement is false:

**Toy (hand, outside three bodies).** The pendulum H = p^2/2 - cos q on the cylinder, and V =
{H = 1}, the separatrix, which is algebraic in (p, cos q, sin q) and invariant. An open arc of V away
from the saddle consists of orbits that stay in a compact set for all t >= 0 (the analogue of B_d here), but each of
its points is wandering in V (it goes to the saddle in forward time and never returns near its start). The restricted flow has no invariant measure positive on opens and finite on compacts
(the time measure dt along an arc is invariant but infinite near the saddle; and if an arc A has
measure c > 0, the disjoint arcs Phi_n(A), n in N, all have measure c inside the compact V). So "open in B inside V" does not give "in Omega_V".

So in S1 the sentence "Herman on each invariant Q-variety the scheme uses" is not enough. What is
needed is the conjunction: (Herman's Question on V) **and** V carries an invariant measure positive on opens.
For V = M (the level) the second part is Liouville and holds. For a proper algebraic V it
holds when V is a symplectic submanifold (the isosceles or Euler subsystems of equal masses are
such, if that is the case, by hand, not checked here), and in other cases it must be shown. This is a
**precise sub-statement for the next lemma**: S1-L2, the measure on each invariant variety of
a scheme. It is not proved here.

**Remark 5 (rotation reduction).** M is not divided by rotations. If one reduces by SO(3) or SO(2)
(planar), the reduced space is a manifold only off the collinear states, and the measure of the
reduced level is the Marsden-Weinstein one. The statements in M give those in the reduced
space: the quotient map is open, continuous, and sends B_d, Omega to the sets of the reduced
flow, so a reduced open set inside B_d lifts to an open set of M inside B_d, whose image is
in Omega. So the quotient adds nothing. The reverse direction (reduced Herman implies M Herman) is
not claimed.

## 9. What this gives to S1, and what it leaves

By t2 Theorem 5 and Corollary 5.1 (read as statements): a BV witness for the kind B at x with V = M
needs x in the interior of B inside M. By Corollary 2, int B is inside Omega, so if the Herman
question is answered yes on M, no start x with V = M is accepted by a BV witness of kind B.
Equivalently: **a B-complete scheme at a start whose hull is all of M would give a negative answer to
Herman's question.** This is the B half of the conditional obstruction.

Not obtained, as named leaves for S1 to carry on.

* **S1-L2.** The invariant measure on each proper invariant variety V used by a scheme (Remark 4).
  Without it the V-relative lemma is false.
* **S1-L3.** The kind O. Orbits with unbounded diameter do not lie in a compact piece. The proof of
  Lemma C needs a finite invariant measure. A different argument is needed (Lemma C does not extend: a set
  of states whose orbits go to infinity and return infinitely often has no compact forward invariant piece;
  Poincare recurrence on a non-compact set of infinite measure is not available).
* **S1-L4.** The kind P is separate: t2 Theorem 8 gives empty interior under Q_P, Q_T (not read).
* **S1-L5.** Section 6 uses the definition of phi in J-H. Reading Herman's paper for it and
  for the exact form of the Question is the open reading join.

The lemma c4-t3-s1-l1 itself is closed under the textbook joins J-L, J-B, J-F.
