# c1-c3: invariant tori cannot trap in the 4-dimensional launch section

Serves c1-drift, strategy C. Kind: proof of a corrected statement, conditional on one textbook
theorem and on the section facts that K5 also uses. Program:
`c1-c3-invariant-tori-cannot-trap-in-the-4D-section.chem.py` (7 theorems; 3 rest on named
`sorry`, 4 are shown: the dimension count, the planar count 12 to 4, and two finite toys).

**Status: proved-conditional (adversarial check: sound with fixes; see "Review notes" at the foot).** Every step below is shown by hand except the named ones:

* **J-HW** (not proved here): a closed set of dimension at most n-2 does not separate a
  region of R^n. Textbook.
* **J-SEC** (not proved here): the launch section is a smooth 4-manifold with a first return
  map that is injective, open and flux preserving, and its components are not compact. This is
  the join K5 uses for its Proposition N.
* **J-DIM** (shown by hand in section 3, not coded): the dimension of Cantor x T^2.

**The statement as given is ill-posed in one place, and I correct it.** "T is any closed union
of invariant 2-tori, Cantor families included" does not give dim T <= 2. A one-parameter arc
of tori has dimension 3, fills a hypersurface of L, and separates it. The bound dim T <= 2 is
a hypothesis on the index set of the tori (it must be zero-dimensional), not a consequence of
"union of tori". Section 3 states it that way and section 8 shows it holds for the KAM sets.

## Joins made by reading, and sources

Joins that no program checks:

* J-SEC, as above. Also: "the launch section L of this leaf is the Sigma' of K5", read
  from K5 section 2. K5's Sigma' is cut from the energy surface by R = S; I take it after the
  rotation reduction, so it has dimension 4, as `r2-g2-m1-planar-slow-reduction` section 2
  counts it (12, 8, 6, 5, 4). The program redoes this count only.
* J-TORI. An "invariant 2-torus of F in L" is the trace on L of an invariant 3-torus of the
  reduced flow that crosses L transversally. I use no other fact about tori in sections 3 to 7.
* J-PAR (section 8 only). The tori of a KAM family are indexed by their frequency direction
  through a homeomorphism onto a locally compact subset of an affine chart of the projective
  plane. This is the usual picture (Whitney smooth family, isoenergetic non-degeneracy). I do
  not prove it for the three-body problem.
* J-HW and J-DIM, as above.

Sources:

| Source | Status |
| --- | --- |
| `r2-g4-ledger-K5-invariant-set-closure-decidable.md`, Prop. N, Lemma N2, Cor. N3 | read (sections 1, 2, 5 to 8) |
| `r2-g2-m1-planar-slow-reduction.md`, section 2 (dimension count, F1) | read |
| `LEAF_B.md`, `leaves/README.md`, `ROUND2.md` | named by the task; only the parts on c1 used |
| Hurewicz and Wallman, *Dimension Theory* (1941), Thm IV 4 and Cor. 2 of Thm IV 3 | **quoted only** (web snippets: MathOverflow 255530, Math.SE). Not read. |
| Engelking, *Dimension Theory* (1978), Thm 1.8.12, 1.8.13, Problem 1.8.E(a), Cor. 1.8.11 | **quoted only** (text of the book in a search snippet, Warsaw/Amsterdam 1978 edition). Not read beyond the snippet. |
| Liouville, Poincare return map, invariance of domain, dimension of subsets and of T^2 | textbook, **not read**, used by name |

Nothing rests on a quoted source except the sorry J-HW. No float run.

## 1. Words

* L: the launch section, a smooth 4-manifold (J-SEC). F: the first return map on its open
  domain U in L. nu: the flux measure, positive on open sets. n = 4.
* "T closed": closed in L. "dim": covering dimension, equal to the small inductive dimension
  for separable metric spaces (Engelking, quoted).
* A closed set T *separates* a connected open set W if W minus T is not connected.
* A *region bounded by T* is a non-empty open set O in L with the frontier Fr O inside T.
* For k degrees of freedom the reduced section has dimension 2k-2 and a Lagrangian torus
  section has dimension k-1. For k = 3 (planar 3BP): 4 and 2.

## 2. The theorem to prove, in its corrected form

**Theorem C3.** Let L, F, nu be as in J-SEC (planar reduced 3BP, n = 4).

* **(A) Non-separation.** Let T be closed in L with dim T <= n-2 = 2. Then T separates no
  connected open set W of L.
* **(B) Tori.** Let T be a closed union of invariant 2-tori that is homeomorphic to a subset of
  Cantor x T^2 (any number of tori). Then dim T <= 2, so (A) applies. (A zero-dimensional index
  set alone gives this only if the family is a product family, or the decomposition into tori is
  upper semicontinuous and Hurewicz's theorem on closed maps applies; neither is proved here.
  The hypothesis of (B) is the product embedding itself.)
* **(C) No region bounded by tori.** Let T be as in (A) and W connected open in L. If O is a
  region bounded by T, then O meets W only in a dense subset of W or not at all: either
  O intersect W is empty or W is inside the closure of O.
* **(D) Mixed with robust boxes (new, extends K5 Prop. N).** Let I be a compact subset of U
  with F(I) inside I. Then F maps the frontier of I into the frontier of I. No frontier point
  of I has a robust image (an enclosure inside the interior of I).
* **(E) Combined.** Let I be as in (D) with non-empty interior. Let Lambda be a component of L
  that meets the interior of I. Then the set B = Fr(int I) intersect Lambda is non-empty, closed,
  inside I, separates Lambda, and **dim B >= 3**. So Fr I is not inside any closed set of
  dimension at most 2, in particular not inside a union of tori of the kind in (B).

The proofs are in sections 3 to 7. Section 9 lists which exact invariant objects remain.

## 3. (B) The dimension of a zero-dimensional family of 2-tori

**Proposition 1.** Let C be a compact metrizable space of dimension 0 and M = T^2. Then
dim (C x M) <= 2. Any subspace of a separable metric space has dimension at most that of
the space (Hurewicz-Wallman, quoted). So any T homeomorphic to a subset of C x T^2 has
dim T <= 2. A zero-dimensional separable metric space embeds in the Cantor set (textbook), so
"T inside Cantor x T^2" is the same as "T is a trivial family over a zero-dimensional index set".
The implication from a zero-dimensional index set alone is not shown (see (B)).

*Proof (hand; J-DIM).* The covering dimension of T^2 is 2 (textbook): every finite open cover
of T^2 has an open refinement in which each point lies in at most 3 sets. Let U be an open
cover of C x M.

1. Fix c in C. For each m in M take a member of U containing (c,m) and a box A_m x B_m inside
   it, with A_m open in C and B_m open in M. Finitely many B_{m_1}, ..., B_{m_r} cover M.
2. Put A = the intersection of the A_{m_i}. It is open and contains c. C has a base of clopen
   sets, so there is a clopen N_c with c in N_c inside A. Then each N_c x B_{m_i} lies in a
   member of U.
3. Refine {B_{m_i}} to an open cover V_c of M of order at most 3. Each N_c x V, V in V_c, lies
   in a member of U.
4. C is compact: c_1, ..., c_s have N_{c_j} covering C. Put N'_j = N_{c_j} minus the earlier
   ones. These are clopen, disjoint, and cover C.
5. The family {N'_j x V : V in V_c_j} covers C x M, refines U, and has order at most 3: a
   point (c, m) has one j, and then at most 3 sets V contain m.

So every open cover has an open refinement of order at most 3: dim <= 2. QED.

Remark. Without zero-dimensionality the bound fails. If the index set contains an arc, T
contains arc x T^2 of dimension 3. This is the correction of the task statement.

## 4. (A) The theorem on manifolds from the theorem on R^n

**J-HW.** If T is closed in R^n and dim T <= n-2 then R^n minus T is connected. (Hurewicz-
Wallman Thm IV 4; Engelking 1.8.13. Quoted, not read. Named `sorry` in the program.) Also
(Engelking 1.8.11, quoted): a subset of R^n has dimension n only if it has interior, so a set of
dimension at most n-1 has empty interior.

**Proposition 2 (shown, from J-HW).** Let L be a manifold of dimension n, T closed in L with
dim T <= n-2, W a connected open set of L. Then W minus T is connected.

*Proof.* Suppose W minus T = A union B with A, B open, disjoint, non-empty.

1. T has dimension at most n-2 < n, so T has empty interior. (Open sets of an n-manifold have
   dimension n.)
2. For x in W choose a chart ball V_x in W, open, homeomorphic to R^n. T intersect V_x is closed
   in V_x with dimension at most n-2 (subspace theorem). By J-HW, V_x minus T is connected.
   So V_x minus T lies wholly in A or wholly in B.
3. Let A* be the set of x in W with V_x minus T in A. Let B* be defined likewise. Every x is in
   A* or B*, not both (V_x minus T is not empty, as T has empty interior).
4. A* is open. Let x in A*, y in V_x. The set V_y intersect V_x is open and non-empty, so by
   step 1 it is not inside T, so V_y minus T meets V_x minus T, which is inside A. V_y minus T is
   connected, so it lies in A, so y is in A*. The same for B*.
5. W is connected and is the disjoint union of two open sets A*, B*. Each is non-empty: A
   contains some a, and V_a minus T is connected and contains a, so a is in A*. Same for B.
   Contradiction. QED.

This is (A). The step from R^n to a manifold is by hand and short; Engelking's 1.8.E(a) states
it for regions of R^n (quoted).

## 5. (C) A region bounded by tori is empty or dense

*Proof.* Let O be a region bounded by T, W connected open in L, and suppose O meets W. Put
O_W = O intersect W and Q = W minus the closure of O.

1. W minus T is the union of O_W minus T and Q minus T, and of Fr(O) intersect W minus T,
   which is empty since Fr O is inside T. The first two are open and disjoint.
2. By (A), W minus T is connected, so one of the two is empty.
3. O_W minus T is not empty: O_W is open and non-empty, T has empty interior.
4. So Q minus T is empty: Q is open and inside T, so Q is empty.
5. So W is inside the closure of O. QED.

In words: a region bounded by a set of dimension at most 2 can contain a point of W only if it
fills W up to a nowhere dense set. It cannot exclude a non-empty open piece of W. Its
complement has no interior inside W.

**Reading for c1.** A certificate "x lies in a region bounded by invariant tori" would have to
keep out of its region the starts at which the margin fails. If those starts have interior
somewhere in W (for instance an open set of escape starts), (C) says no such region exists
that touches W. If the failing starts are nowhere dense but dense in W, the region O (open,
disjoint from them) is empty. Whether failing starts of either kind exist in L is **not shown
here**: it is the content of `c2-m1-a4`, `c2-m1-a3`, `c2-m1-b5` and is outside this leaf.

## 6. (D) The mixed case: robust at one boundary point is impossible

This extends K5 Proposition N. K5 shows: no compact I with F(I) inside int I. The argument
below shows more: it needs only F(I) inside I, and rules out a robust image at any one frontier
point.

**Proposition N'.** Let I be a compact subset of the open domain U with F(I) inside I (nu(I) is
finite). Assume F is injective, open (a local diffeomorphism) and keeps nu on Borel sets of U
(J-SEC, same hand join J4 as K5). Then:

1. int I is inside F(I).
2. No point b of Fr I has F(b) in int I.
3. So F(Fr I) is inside Fr I.

*Proof.*

1. F(I) is compact, so closed. The set int I minus F(I) is open. nu(I minus F(I)) =
   nu(I) - nu(F(I)) = 0, because F is injective and keeps nu and F(I) is inside I. An open set
   of measure zero is empty. So int I is inside F(I).
2. Suppose b in Fr I = I minus int I has F(b) in int I. F is continuous, so a neighbourhood N of
   b inside U has F(N) inside int I. b is not an interior point of I, so N has a point w outside
   I. F(w) is in int I, so by step 1 F(w) = F(i) for some i in I. i is not w (w is not in I).
   F is injective: contradiction.
3. F(Fr I) is inside F(I), inside I, and by step 2 misses int I. QED.

Finite toy in the program: an injective self map with F(I) inside I has F(I) = I (exhaustive,
5 points), which is step 1 with counting measure.

Meaning. A certificate that lists boxes, tests F on each, and accepts when the enclosure of
F(box) lies inside the union of boxes with a margin, tests the interior of I only. At a frontier
point the enclosure ball of positive radius would have to leave I, or touch the frontier. So at
every frontier point the image is on the frontier, exactly. This is the form of K5's remark
"tight on the boundary", now proved for all frontier points, not only when F(I) is in int I.

## 7. (E) The combined statement

*Proof of (E).* Let I be as in (D), int I non-empty, and Lambda a component of L meeting int I.

1. Lambda is a connected open set of L (L is locally connected).
2. Lambda is not compact: this is K5 Lemma N2 (every component of Sigma' is noncompact; hand
   join J4 there, J-SEC here). I is compact, so Lambda is not inside I.
3. int I intersect Lambda is open, non-empty, and not all of Lambda, so, by connectedness it
   is not closed in Lambda. Its frontier in Lambda, B = Fr(int I) intersect Lambda, is not empty.
   B is closed in Lambda, and B is inside Fr(int I), inside I.
4. Lambda minus B is the union of int I intersect Lambda and Lambda minus the closure of int I.
   Both are open, disjoint. The first is non-empty by hypothesis. The second is non-empty as
   the closure of int I is inside I, and Lambda is not inside I. So B separates Lambda.
5. By Proposition 2 applied to Lambda (contrapositive), dim B >= n-1 = 3. (B is closed in
   Lambda, and Lambda is open in L, so B is closed in the manifold Lambda.)
6. B is inside Fr I (a point of Fr(int I) in I is not in int I). So Fr I contains a closed set
   of dimension at least 3. A closed set of dimension at most 2 cannot contain B (monotone).
   By (D), F(Fr I) is inside Fr I. QED.

Engelking 1.8.12 (quoted) is the stronger form for R^n: the frontier of a non-empty open set
that is not dense has dimension exactly n-1. So the bound 3 is sharp for the frontier.

## 8. Why the hypothesis of (B) holds for KAM sets (hand, J-PAR)

This section explains why the dimension hypothesis is the right one. It is not used in (A) to
(E).

**Proposition 3.** Let P be a set of invariant 3-tori of the reduced flow, each carrying a flow
with rationally independent frequencies (a dense orbit). Suppose the frequency direction
[w1 : w2 : w3], taken in the chart w3 = 1, maps P homeomorphically onto a subset D of the plane
(J-PAR), with P locally compact. Then dim P = 0, so (B) applies to the union T of the tori of
the section.

*Proof.* Take x = (a, b) and y = (a', b') in D, different, and C a connected subset of D that
contains both. The vectors (a, b, 1), (a', b', 1) are linearly independent. So the open cone
of k in R^3 with k . (a,b,1) > 0 > k . (a',b',1) is non-empty and open, so it contains an
integer vector k. For every point (a'',b'') of D the number k . (a'',b'',1) is not 0, because
the frequencies are rationally independent. That function is continuous on the connected set C,
never zero, and takes both signs. Contradiction. So D has no connected subset with two points:
it is totally disconnected. A totally disconnected, locally compact, separable metric space has
dimension 0 (textbook). QED.

Notes.

* This is the arithmetic form of the picture "resonance lines are dense, so the set of
  non-resonant tori is a Cantor-like set". It uses only rational independence, not a
  Diophantine bound.
* So the index set of a KAM family has dimension 0 and the union of its tori in L has
  dimension at most 2. It can have positive measure, and still has empty interior and cannot
  bound anything in L.
* It does not cover resonant tori, tori of periodic orbits, or lower-dimensional tori. The
  closure of a set of such tori can add one-parameter families. This is where dimension 3
  could come back. I do not claim it does or does not.

## 9. What exact invariant objects remain possible

After (A) to (E), for the planar reduced problem with n = 4, a *compact, F-forward-invariant
region I with non-empty interior* has a frontier that is:

1. **forward invariant**, F(Fr I) inside Fr I, with no enclosure margin at any frontier
   point (Prop. N'); and
2. **of dimension at least 3** at the part that separates int I from the rest of its component
   (Theorem C3 (E)).

So the remaining objects are:

* **R1. Codimension-1 invariant sets.** A closed F-forward-invariant set of dimension 3 (one
  dimension below L), for example a level set of a first integral, an invariant hypersurface, a
  stable or unstable manifold of codimension 1 closed up into a frontier, or a lamination
  of invariant 3-dimensional leaves. For the asymmetric planar problem I know of none
  (no first integral beyond J and E; the isosceles subspace is not asymmetric). Their existence
  or non-existence is not shown here.
* **R2. The start on a compact invariant set.** The start x itself lies on an invariant torus,
  a periodic orbit or another compact invariant set K in L (dimension at most 2 is allowed, no
  interior). The orbit then stays in a compact set of L, so the gap floor, the diameter and the
  margin are uniform for x (compactness; same Z and C content as K5 section 4). This gives a
  margin for **one** start, which is a set of measure zero and nowhere dense. It gives nothing
  for an open set of starts, and nothing for a rational start unless the invariant set is
  produced by an exact certificate.
* **R3. Non-compact or non-returning parts.** Prop. N' needs I compact inside U (every point
  of I returns). A tail (an orbit that never launches again) has no return map, and K5's
  tail boxes C4 live outside the hypothesis. A certificate with a tail part is not excluded.
  It does not give an invariant set for an orbit that returns for ever (K5 section 6).

Not remaining: a **compact** region I with non-empty interior, F(I) inside I, whose frontier lies
in tori of the kind in (B), with or without robust boxes inside it. Note what is not excluded:
a non-compact open set O with Fr O in T always exists (take L minus T), and by (C) it is dense.
It is excluded as a certificate only because it must also keep out the failing starts and be
forward invariant; that needs the failing starts to be shown to exist (S-W), which is not done.

**Where the same count works and where it fails.**

| k (dof, reduced) | dim L = 2k-2 | Lagrangian torus section k-1 | codimension | can a zero-dim family separate? |
| --- | --- | --- | --- | --- |
| 1 | 0 | 0 | 0 | no section (a point) |
| 2 | 2 | 1 (invariant circle) | 1 | **yes**: this is strategy B, KAM circles bound |
| 3 (planar 3BP) | 4 | 2 | 2 | **no** (theorem above) |
| 4 (spatial 3BP, my count 12 - 3 - 1 = 8, section 6) | 6 | 3 | 3 | no, a fortiori |

The program checks the first four columns for k = 1 to 12: separation by dimension happens
exactly for k <= 2. The spatial row is by hand and uses J-TORI with a count of dimensions that
I did not check against a source.

## 10. What this does and does not say about c1

* It does: remove the two KAM-type routes to a common margin for an open set of asymmetric
  planar starts, namely "trap between invariant tori" and "trap with robust boxes". The first
  is excluded by dimension (C) only under the extra assumption that the failing starts have
  interior in W (S-W, not shown); for compact forward-invariant I it is excluded by (E). The
  second is excluded by volume (D).
* It does not show the margin fails for any start. It does not touch the oscillatory
  starts of c2 (they are about which orbits have no margin). It does not exclude mechanisms
  other than a compact trapping region with frontier of the kinds above: a recurrence
  argument, a cancellation over trips, a monotone quantity along the orbit, or an exact
  invariant set of dimension 3 (R1) are not touched.
* It does not exclude that a measure-zero set of starts, such as the invariant tori
  themselves, has a margin. R2 says it has one when it lies on a compact invariant set.
* It does not remove the need for rational data: for rational starts R2 is not decidable by
  this method, and I know no rational start on an invariant torus of the asymmetric problem.
* Arnold diffusion is not mentioned in the argument and not assumed. The non-separation is
  topological and holds for each fixed T.

## Review notes (adversarial check)

Checked step by step: Prop. 1 (tube lemma and order 3), Prop. 2 (chart gluing), (C), Prop. N',
(E), Prop. 3 (cone argument with an integer vector), the dimension counts, and K5 Prop. N and
Lemma N2. No false step found. Corrections made above: (1) "index set zero-dimensional" is not
equivalent to "T inside Cantor x T^2"; the hypothesis of (B) is the product embedding. (2) "No
region bounded by tori" was overstated: L minus T is such a region; the true claim is about
compact forward-invariant I (E), or about regions that must avoid failing starts (C). (3) Remark:
(E) uses only that I is compact with non-empty interior and that components are noncompact; it
does not use F(I) inside I. Only (D) uses invariance. (4) J-TORI: the trace of a 3-torus on L is a
closed surface that is a 2-torus only when it is a global cross-section; any compact surface
family has dimension 2 too, so (B) is unaffected, but Prop. 1 is then applied to surfaces.
(5) J-PAR must include that the family is a homeomorphic image of P x T^2 (Whitney smooth
parametrisation), not only that the frequency direction indexes it. Still joined by reading, not
proved: J-HW, J-SEC, J-DIM (in the program), J-TORI, J-PAR, and the noncompactness N2 (a path
shrinking the pair gap at fixed energy; read in K5, plausible, not independently re-derived).

## 11. Smaller statements still open

* **S-R1.** Does the reduced planar 3BP section L (asymmetric, E < 0) have a closed
  F-invariant set of dimension 3 separating a non-empty open set? (One known way to get one is
  a first integral beyond J and E, which would contradict Bruns and Poincare in the form for
  the 3BP, quoted only, not read. A proof for this case is not given here.)
* **S-PAR.** Prove J-PAR for the three-body problem, or replace it by a weaker statement.
* **S-CLOSURE.** For a closed set T that is the closure of KAM tori, is dim T <= 2? Section 8
  covers the tori with independent frequencies only.
* **S-W.** Which starts have a margin failure with interior? (Needed to apply (C) to
  c1 as a statement about specific starts.)
* **S-SPATIAL.** The same count for the spatial reduced problem with J-SEC checked.

## 12. Checks

```
uv run chemlean three_bodies/leaves/c1-c3-invariant-tori-cannot-trap-in-the-4D-section.chem.py
uv run chemlean --sorries three_bodies/leaves/c1-c3-invariant-tori-cannot-trap-in-the-4D-section.chem.py
```

The first reports: 7 theorems, resting 3 on sorry. The second lists the three: the theorem on
R^n (J-HW), the section facts (J-SEC), and the product dimension (J-DIM; its hand proof is
section 3 above). The program shows the dimension count, the planar count 12 to 4, and two
finite toys of the volume step.
