# c2-m1-c1: a certifying set with interior is non-wandering

Serves node M1 of `LEAF_B.md`, strategy C (structural impossibility), part (1).
Program: `c2-m1-c1-certifying-set-with-interior-is-nonwandering.chem.py`
(`uv run chemlean FILE`, then `--sorries`: 11 theorems, 8 rest on a named `sorry`; the 3 toy
checks are exact and pass).

**Status: proved-conditional, with two corrections to the statement.** (Adversarial check: sound-with-fixes. The proof of the Lemma and of Poincare was re-checked step by step. Fixed: a circular argument in Proposition 3.1, an ambiguous definition of sound in section 5, and the E >= 0 remark, now proved by hand.)
The lemma as written is true, and its proof is short. It rests on Liouville's theorem
(recalled, not read; a named `sorry`). Poincare recurrence is proved by hand below. But the
step "hence a set (a)-(d) for M1 has interior" does not follow from the lemma as written.
Two gaps are closed in sections 3 to 5, and two limits are stated in section 7.

## Joins made by reading, and sources

| Item | Status |
| --- | --- |
| Liouville's theorem for the 3-body flow on a regular energy level (J-L) | textbook, recalled, **not read**. Named `sorry`. `fact_volume_is_kept.chem.py` shows kicks and drifts keep volume (read in part, header only); its own joins stay. |
| Level has no critical point (J-R) | hand, shown in section 1. |
| Poincare recurrence (J-P) | textbook, **not read**. A full hand proof is in section 2, so nothing rests on the textbook. |
| Baire category theorem (J-B), flow box theorem (J-F) | textbook, recalled, **not read**. Named `sorry`s. |
| Time change keeps Liouville measure up to density (J-T) | hand, section 6. |
| Herman, ICM 1998, section 7.3 (Doc. Math. Extra Vol. ICM II, 797-808) | **read in part, via web search snippets** of the EMS Press and Documenta text (the Question, in 7.3, is quoted verbatim below). The full paper was not read. Nothing rests on it beyond naming the question. |
| Albouy, Cabral, Santos, *Some problems on the classical N-body problem*, Problem 7; Clarke, Fejoz, Guardia, *Why are inner planets not inclined?* | **quoted** from search snippets only. Used once, to confirm that the question is still called wide open. Nothing rests on them. |
| `the_end_state.chem.py`, `what_j_has_to_be` and the tree (lines 1 to 110, 205 to 235) | read. The shape of the certificate J (A, B, C) is taken from there. |
| `s2-tail-sufficient-invariant.md` Propositions 6, 7 | read. Proposition 7 is the special case J = R. Section 3 here extends it. |
| `LEAF_B.md`, `ROUND2.md` (top) | read. |

No float run is used. The hand joins that no program checks: J-L, J-R, J-P, J-B, J-F, J-T, and
the reading of M1 as a certificate (section 3).

## 0. Setting

Spatial 3-body problem, G = 1, masses m1, m2, m3 > 0, centre of mass at 0. Phase space P is the
set of (q, p) with no collision, of dimension 12. H is the energy. Fix E. The level
N = H^-1(E) is a manifold of dimension 11 (section 1). The flow phi_t is the 3-body flow; it is
partial: phi_t(y) may fail to exist if the orbit has a hit in finite time. mu is the Liouville
measure of N, the one induced by the volume form of P and dH. Here:

* `gap(y)` is the least of the three distances, `diam(y)` the largest.
* A set J in N is **forward invariant** if phi_t(J) is defined and inside J for all t >= 0.
* A point x of N is **non-wandering** if for every neighbourhood U of x and every T there
  is t > T with phi_t(U) meeting U (where phi_t is defined). The non-wandering set Omega is closed.

## 1. Facts used about mu

**(F1) mu is smooth and positive.** In the coordinates of P, mu has a smooth positive density
on N. So mu(open set of N) > 0, and mu(compact) < infinity.

**(F2) N is regular.** dH = 0 needs p = 0 and grad U(q) = 0, where U > 0 is the potential
(H = |p|^2-part - U). U is homogeneous of degree -1 in q, so q . grad U = -U != 0 (Euler).
So grad U != 0 everywhere on P. The same holds for every E, not only E < 0. This is J-R, shown.

**(F3) Liouville (J-L, named sorry).** If D_t is the open set where phi_t exists, phi_t is a
diffeomorphism of D_t onto its image, keeping the symplectic volume and H. So mu(phi_t(A)) = mu(A)
for every Borel A in D_t. Recalled, not read.

## 2. The lemma, as stated

**Lemma.** Fix E. Let J be a compact subset of N, forward invariant, with `gap >= d` on J.
Then:

1. phi_t is defined on J for all t >= 0 (forward complete on J).
2. mu(J) < infinity and mu(J \ phi_t(J)) = 0 for all t >= 0.
3. mu-almost every point of J is recurrent: it is a limit of phi_{n}(y) along n -> infinity.
4. If int J is not empty, every point of int J is non-wandering. Hence Omega has non-empty
   interior in N, and Omega is not nowhere dense in N.

*Proof.*

**Step 1.** Let y be in J. Its maximal forward orbit stays in J, which is compact in P (gap >= d
puts J inside P; compact means closed and bounded in P). A maximal solution that stays in a
compact set exists for all t >= 0 (escape lemma). So phi_t(y) is defined. [The hypothesis
"gap >= d" is only there so that J is a subset of P; a compact subset of P has it for some d.]

**Step 2.** J is compact, so mu(J) < infinity by F1. J lies in D_t, so by F3, mu(phi_t(J)) =
mu(J). phi_t(J) is compact, hence Borel, and lies in J. So mu(J \ phi_t(J)) = mu(J) - mu(phi_t(J))
= 0. This uses mu(J) finite.

**Step 3 (Poincare, shown).** Let T = phi_1 restricted to J. It maps J into J, is injective, keeps
mu on Borel sets (step 2 with F3), and mu(J) is finite. Let A be Borel in J with mu(A) > 0. Put
A_inf = the set of points y in A with T^n(y) in A for infinitely many n.

Claim: mu(A \ A_inf) = 0. Let B_k = the union over n >= k of T^-n(A) (preimages in J). B_0
contains B_1 contains B_2 ... and T^-1(B_k) = B_{k+1}. T keeps mu, so mu(B_{k+1}) = mu(B_k).
All B_k lie in J, of finite measure, so mu(B_0 \ B_k) = mu(B_0) - mu(B_k) = 0 for all k. The set
A_inf is A intersect (the intersection of all B_k). Each y in A lies in B_0 (take n = 0). So
mu(A \ A_inf) <= mu(B_0 \ intersection of B_k) = 0 (countable union of null sets). []

Now take a countable base (U_i) of the topology of N (N is a manifold). For each i with
mu(U_i intersect J) > 0, let A = U_i intersect J. The union G of the null sets A \ A_inf
is null. If y in J is outside G and U_i is a base set round y with mu(U_i intersect J) > 0,
then T^n(y) is in U_i for infinitely many n. This is recurrence (3) for every y in J outside G
whose every base neighbourhood has positive J-measure (the support of mu on J). The set of J-points
with a base neighbourhood of J-measure 0 is covered by countably many null sets, so it is null.
So almost every y in J is recurrent. []

**Step 4.** Let x be in int J and U a neighbourhood of x, shrunk to be open and inside int J.
By F1, mu(U) > 0. Let T0 be given. By step 3 with A = U, there is a point y in U and n > T0 with
T^n(y) in U, so phi_n(U) meets U. So x is non-wandering. So int J is in Omega. Omega is closed
in N; so Omega has non-empty interior, hence it is not nowhere dense (a closed set is nowhere dense
exactly when its interior is empty). []

**What step 4 says about "every point of J".** The lemma does not say every point of J is
non-wandering, and it does not say J is backward invariant. Only a null set of J can be
missing from phi_t(J); it can be non-empty.

**Remark (E < 0 is not used).** The proof works for every E. For E >= 0 there are no
such J with interior (Herman 7.3, as quoted: by the Lagrange-Jacobi identity, a point whose
orbit is defined for all time is wandering when e >= 0). Hand check (not from the snippet): with I = sum m_i |q_i|^2 and centre of mass 0, I'' = 2E + 2T. For E >= 0 this is >= 2E, and for E = 0 it is 2T = 2U >= c/S on diam <= S, so I'' is bounded below by a positive constant on any compact J. Then I is unbounded along a forward orbit, which contradicts diam <= S. So for E >= 0 there is no non-empty J with the hypotheses at all; the Lemma is vacuous there. (Lagrange-Jacobi, recalled, not read.)

**Remark (the hypotheses matter).** On the half line {0, 1, 2, ...} with T x = x + 1, J is
forward invariant, J \ T(J) = {0} has measure 1, and nothing returns. The program checks a window
of it. Finite measure is what fails (a non-compact J). For compact J it cannot fail.

## 3. First gap: the M1 certificate is not forward invariant under the flow

LEAF_B and `the_end_state` define a certificate J by three things:

* A: x0 is in J.
* B: from each y in J the motion reaches its next turn beyond S1, and is in J there (or never
  passes S1 again).
* C: in J at a turn, E_pair >= E + e and all three distances >= d.

So J is not asked to be phi_t-invariant. Its turn states are carried to turn states by the
turn map. The lemma applies to a flow-invariant set. Here is the bridge.

**Hypothesis (Cert).** (hand join of reading, from `the_end_state`: A, B, C give, for every y in J,
STAY and NOHIT for all t >= 0 with the margin e fixed on J.) There are S and d, the same for all
y in J, such that for all y in J and t >= 0: `diam(phi_t(y)) <= S` and `gap(phi_t(y)) >= d`.
(From the margin e at each turn one gets the bound S = B/e on the turn radii, B as in
`the_end_state`: the repo's `a_pair_that_keeps_back_holds_the_third`, read as stated there, not
re-proved. The floor d between turns is the content of S1 and S2, separate nodes. It is a hypothesis
of M1, not a result.)

**Proposition 3.1.** Under Cert, let K be the closure in N of the union over t >= 0 of phi_t(J).
Then K is compact, forward invariant, and `gap >= d` and `diam <= S` on K. So the Lemma applies
to K, and every point of int K is non-wandering.

*Proof.* The region C_{S,d} = {y in N : gap >= d, diam <= S} is closed in N. It is bounded
in P: positions are bounded by S (centre of mass at 0); momenta are bounded because
|p|^2-part = E + U <= E + (sum of m_i m_j)/d. A closed bounded subset of the finite-dimensional
manifold, away from collisions, is compact. The union of the orbits lies in C_{S,d}, so
K lies in C_{S,d}, and is compact. For forward invariance: let z be in K, z = lim y_k with y_k in
the union, and let [0, s*) be the maximal forward interval of z. For s < s*, phi_s is continuous at
z (D_s is open and contains z), and phi_s(y_k) is in the union, so phi_s(z) = lim phi_s(y_k) is in
K, hence in the closed set C_{S,d}. So the orbit of z stays in the compact C_{S,d} on [0, s*), and
by the escape lemma s* = infinity. So phi_s(z) is defined and in K for all s >= 0. [] (The order
matters: existence comes from the limit on [0, s*), not from an assumed D_s containing K.)

**Corollary 3.2 (the maximal certificate).** Let R_{S,d} be the set of y in N whose whole forward
orbit stays in C_{S,d}. Then R_{S,d} is compact and forward invariant, and every J with Cert is
in R_{S,d}. So int J is in int R_{S,d}, which is in Omega. *Proof.* R_{S,d} is closed in N
because it is the intersection over t of the closed sets {y in C_{S,d} : phi_t(y) in C_{S,d}} and
phi_t is continuous on a neighbourhood of C_{S,d}; the rest is Proposition 3.1 with J = R. []
(This is `s2-tail-sufficient-invariant.md` Proposition 7, extended to any J with Cert.)

So **the right statement to ask of an M1 certificate is about R_{S,d}**: M1 holds on an open set
of starts for some S, d exactly when int R_{S,d} is non-empty, and then Omega has interior.

## 4. Second gap: J of turn states has no interior in N

The set of turn states lies in the section Sigma = {R' = 0, R >= S1} of N, which has dimension
10. A subset J of Sigma has no interior in N. So "J has interior" must mean interior relative to
Sigma, and then the Lemma needs a flow box.

**Proposition 4.1.** Let J be a set of turn states with Cert, and suppose J contains a set W that
is open in Sigma, with R'' < 0 on W (the far body is at a strict maximum of R; this is the
transversality of the flow to Sigma, a hand join: R'' < 0 is "a turn is a strict apocentre", true
for a Kepler-like outer leg with eccentricity > 0 and not for a circular outer leg). Then K
(Proposition 3.1) has non-empty interior in N, and Omega does too.

*Proof.* The flow is transversal to W (R'' != 0), so the map (z, t) -> phi_t(z) from
W x (0, eps) to N is a smooth injective immersion for a small eps (flow box, J-F, named
sorry), hence an open map, with open image V in N. Each point of V is phi_t(z), t >= 0, z in J, so V is in K. []

Where there is no strict maximum (R'' = 0 on W) a circular outer leg gives a turn with no
transversality. This is the exact edge; the hypothesis R'' < 0 is stated, not proved.

## 5. Corollary: no sound open verifier accepts a start (the point of the lemma)

This extends `no_wall_is_crossed_one_way_only`. A verifier is **open** if whenever it accepts x0,
it accepts every point of some neighbourhood of x0 (true of any finite test by strict
inequalities, or by interval arithmetic with margins; it fails for a test of equality). It is
**sound** if every accepted point has STAY and NOHIT, read as: there are S and d > 0, which may depend on the point, with diam <= S and gap >= d for all t >= 0 (NOHIT as in `b_oneenergy`, a fixed floor d; bare "no collision ever" would NOT do, since an orbit can avoid collision and still have inf gap = 0, and then it is in no R_{n,1/n}).

**Corollary 5.1.** If a sound open verifier accepts some start, then N contains a non-empty open
set of non-wandering points: Omega has interior.

*Proof.* The accepted neighbourhood contains a closed ball B in N with non-empty interior. Every
y in B has STAY and NOHIT, so y is in R_{n, 1/n} for some n (n above S and 1/d). So B is the
countable union over n of the closed sets B intersect R_{n, 1/n}. B is a complete metric space,
so by Baire (J-B, named sorry) one of these sets has non-empty interior in B, hence in N. Corollary 3.2
and the Lemma give the conclusion. [] (No uniform S, d across the box is needed. Baire gives it
on a smaller box.)

So **an open verifier that accepts any start would answer Herman's question negatively.**

**Herman's Question (7.3, as quoted in snippets, not read in full):** "Is for every e the non
wandering set of the Hamiltonian flow of H_e on H_e^-1(0) nowhere dense in H_e^-1(0)?" Here H_e
is the reparametrised Hamiltonian that makes the flow complete.

## 6. The flow of the question is a time change of this one

Herman works with H_e = phi_e (H - e), with phi_e > 0 smooth outside collisions. On the level
H = e, the Hamiltonian field of H_e is phi_e X_H (since (H - e) vanishes there). So the orbits are
those of X_H, run at the rate phi_e. Its Liouville measure is mu / phi_e (the level of H_e is
the level of H, dH_e = phi_e dH there). Take J compact in N with gap >= d. On J,
phi_e is bounded above and below by positive constants. J is forward invariant for the new flow
(same orbits), the new flow is forward complete on J (Step 1 again), and mu / phi_e is a finite
measure positive on open sets. The Lemma, with this measure, shows that int J is in the non-wandering
set of the reparametrised flow. [] So the conclusion is in Herman's own flow, not only in the original one.

## 7. What this does and does not say

**It says:** a certificate of M1 that is open (an interior in the section, or a verifier that
accepts a box) would be an open set of non-wandering points in the energy level. By Corollary 5.1
and section 6, that is a negative answer to the question quoted in 7.3. As far as the snippets
say, the question is open (Clarke, Fejoz, Guardia call it "wide open"; snippet only). A nowhere
dense Omega is the expected answer (Herman's "no topological stability"), but nothing here
proves it. So the open-certificate route to M1 is at least as hard as an open conjecture
and, by Herman's expectation, probably empty.

**It does not say:**

1. **Positive measure certificates are not excluded.** The Lemma concerns interior. A
   forward invariant compact J of positive measure and empty interior (a fat Cantor set of KAM
   tori) is consistent with the Lemma: almost every point of it is recurrent, and that is
   what one expects. The announced Arnold result (snippet only, **quoted**, not read) says the
   bounded orbits have positive measure for masses in an open set; it does not give interior.
   So the open-certificate result says nothing on a KAM-type certificate.
2. **The question is for the level of energy, not of (E, L).** If J lies in a level of fixed
   angular momentum L (planar, or after reduction by rotation), its interior is
   relative to that smaller manifold, and the Lemma only shows Omega has interior inside
   it. The proof goes through on the symplectically reduced level at (E, L) when that level is
   regular (no relative equilibrium at that (E, L): central configurations, J2 of
   `s2-tail-sufficient-invariant`, named there, textbook, not read). The conclusion is Birkhoff's
   version of the question (the version of Albouy et al. Problem 7, quoted from a snippet),
   not Herman's for the full level. For a symplectic invariant submanifold (the planar problem, a
   fixed-point set of a symmetry), the same: the open set is open only in the submanifold.
   This is why subtree H (polar band) and the symmetric families are not contradicted.

**What is left unsaid by the Lemma and still open:** whether any exact rational start lies in the
thin sets (KAM tori, a lower-dimensional invariant set) that are not open. That is
strategy C parts (2) and (3), not this leaf.

## 8. Sorries, by name

1. `liouville_keeps_the_measure_of_the_level` (J-L). Textbook.
2. `the_level_has_no_critical_point` (J-R). Shown by hand in F2; not coded.
3. `poincare_recurrence_for_an_injective_measure_keeping_map_of_finite_measure` (J-P). Shown by
   hand in section 2 step 3; the program has the finite toy only.
4. `the_forward_orbit_closure_of_a_certificate_is_compact_and_forward_invariant`. Hand, section 3.
5. `an_open_piece_of_the_turn_section_gives_an_open_set_of_the_level` (J-F). Needs R'' < 0.
6. `a_sound_open_verifier_forces_a_closed_piece_with_interior` (J-B). Textbook Baire.
7. `the_time_change_of_herman_keeps_the_conclusion` (J-T). Hand, section 6.
8. `the_statement_of_the_lemma`. Waits on 1 and 3 (and the toys, which pass).

The statement as asked is **true** (the Lemma, in section 2), with `E < 0` and "mu finite" both
automatic. The inference "if a set (a)-(d) for M1 has interior, Omega has interior" is
**true only after** Cert (a uniform S, d from A, B, C and S1/S2, section 3) and, for a set of turn
states, the transversality R'' < 0 (section 4). The inference to "a negative answer to Herman" holds
for the energy level and an interior in it (sections 6 and 7).
