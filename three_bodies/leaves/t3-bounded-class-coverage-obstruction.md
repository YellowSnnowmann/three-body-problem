# t3: can finite certificates cover every bounded rational start?

Node T3, kind new-math. Status: **reduced**. The statement is ill-posed as
written and is split into a proved part and open parts (Section 6). One
real obstruction is proved by hand: no finite union of boxes is invariant
under the flow, so the "invariant set of finitely many validated boxes"
certificate in the statement certifies nothing. Whether B is r.e. is not
decided. Program: `t3-bounded-class-coverage-obstruction.chem.py`.

## Joins made by reading, and sources

- J1. Hand join. Liouville and the divergence theorem for a compact
  polyhedral set. Textbook. Sorry `liouville_and_divergence_theorem_for_polyhedral_sets`.
- J2. Hand join. A finite union of boxes with nonempty interior has a dense
  open set of regular boundary points. Textbook. Sorry `polyhedral_regular_boundary_points`.
- J3. Hand join. The collision-free set D of centre-of-mass configurations
  is open and connected (collision sets are subspaces of codimension at
  least 2) and the acceleration is real analytic on D. Sorry `collision_free_set_connected_analytic`.
- J4. Hand join. The four-case proof in Section 2. Not machine checked.
  Sorry `no_facet_has_zero_flux`. The program checks exact numbers used in
  case 4 and the need to remove the centre of mass, not the cases.
- J5. Hand join. Section 4, "open type": a finite validated computation on a
  start gives a condition that holds on an open set of real starts. This is
  a definition of the class studied, not a fact about all proofs.
- Sources. `three_bodies/leaves/t3-necessary-semidecidability.md` (read in
  full): Theorem 1, Section 3 class table, J1 to J3 there. `r2-g9-t3-coverage-reduction.md`
  (read, first 80 lines). `r2-g9-t3-flow-computable.md` (header read).
  `LEAF_B.md` and `leaves/README.md` (read). I did **not** open
  `notes/5`, `notes/27` or `notes/3`: what is said about them here is
  taken from the t3 leaves. Moore 1990, Smale, Gerver, Cubitt and
  Perez-Garcia and Wolf, Bruns, KAM and Nekhoroshev papers: named,
  **not read**, quoted from memory. Nothing in Sections 2 to 5 rests on them.
  Section 6 says where one would be needed.
- No float run is used.

## 0. What the statement says and what is wrong with it

The statement asks for a computable family of finite-witness certificates
such that every rational start in B has one, and says this is the same
as B being recursively enumerable. It asks (a) whether bounded orbits with
no invariant-torus neighbourhood certificate contain rational points, (b)
whether every finite witness must be a Sigma_1 semidecision of a Sigma_2
property, and (c) whether B is r.e.

Points to correct.

1. **B is a promise problem.** Starts are in X (E < 0, no hit, no escape
   with positive speed). The right statement is "B is r.e. relative to X"
   (t3-necessary Section 2). Off X a program may do anything. I use that
   everywhere. Also soundness is needed only on X (r2-g9-t3-coverage-reduction,
   Theorem B).
2. **Two readings.** (R1) any finite witness at all: B is r.e. rel X.
   (R2) the witness is an invariant set of finitely many boxes or a KAM
   neighbourhood. R2 is a sub-case of R1. The statement says "equivalent
   formulation" but R2 covering implies R1 only; R1 does not imply R2.
3. **(b) is not an obstruction.** "Sigma_1 semidecision of a Sigma_2
   property" is not impossible by its form. Many Sigma_2 sets are r.e.
   (every r.e. set is). Sigma_2 is an upper bound for B (t3-necessary
   Section 3). Only a hardness result would give an obstruction, and none
   is known for rational starts (t3-necessary Section 4).
4. **(a) is not established.** It claims rational points in the set of
   bounded orbits with no torus certificate. No bounded orbit of the
   exact three-body problem is known with a rational start and outside
   every torus family. Section 5 says exactly what is known and not.
5. **The impossibility outcome needs the right reduction.** "A reduction
   from the halting problem" is the wrong target. Halting is Sigma_1-hard,
   which does not stop B from being r.e. To show B is not r.e. one needs
   a computable map e to x_e of rational starts in X with
   x_e in B if and only if machine e never halts (Pi_1-hardness), or
   Sigma_2-hardness of B rel X. See Section 6, statement S4.

## 1. The reformulation (proved, from the repo)

Let X, B, P, O be as in t3-necessary. B is r.e. rel X if and only if there
is a decidable V(x, w) such that, for x in X, x is in B exactly when some w
has V(x, w) (t3-necessary Section 2; Theorem A of the coverage leaf). So
"a computable family of finite-witness certificates, sound on X and
complete on B" and "B r.e. rel X" are the same thing. This is by recursion
theory alone, with no dynamics. No new work here.

Consequence stated once: if B is not r.e. rel X, no decision method for the
kind exists (t3-necessary Theorem 1), and T3 and D are impossible
on the promise. If B is r.e. but P or O is not, the same follows.

## 2. Theorem 1: a finite union of boxes is never flow-invariant

**Setting.** Three bodies in R^d, d = 2 or 3, masses m_i > 0, G = 1. Remove
the centre of mass: V = { q in (R^d)^3 : sum m_i q_i = 0 }, dimension n = 3d - d
(n = 4 planar, 6 spatial). Phase space is V x V, positions q and velocities v.
D is the open set of q in V with all q_i distinct. The field is
F(q, v) = (v, a(q)) with a_i(q) = sum over j != i of m_j (q_j - q_i)/|q_j - q_i|^3.
Note a(q) is in V because sum m_i a_i = 0 (the program checks this at a
sample configuration). It is homogeneous of degree -2 in q and real
analytic on D. D is connected (J3).

A *box* is a product of intervals in any fixed linear coordinates on V x V.
A *polytope facet* lies in a hyperplane H = { (q, v) : alpha(q) + beta(v) = c },
with (alpha, beta) a nonzero pair of linear forms on V. Boxes are the case
where each facet normal is one coordinate.

**Theorem 1.** Let P be a finite union of closed boxes with nonempty
interior and P inside D x V. Then P is not forward invariant: there is a
point p in P and a time t > 0 with phi_t(p) outside P. This holds for
every choice of linear coordinates, and for every finite union of polytopes.

*Proof.*

Step 1 (flux sign). Let p be a regular boundary point of P, in the
relative interior of a facet with outward normal n (J2). If F(p).n > 0 then
phi_t(p) is outside the half-space for small t > 0, so outside P. So forward
invariance gives F.n <= 0 at every regular boundary point.

Step 2 (flux sum). F is smooth near P, P is compact, and div F = 0 because
a does not depend on v (J1). The divergence theorem on the polyhedral set P
gives the integral over the boundary of F.n equal to the integral over P of
div F, which is 0. The integrand is <= 0 by Step 1, so F.n = 0 almost
everywhere on the boundary. It is continuous on each facet piece, so
F.n = 0 on every regular facet piece W, which is a nonempty relatively open
subset of one hyperplane H.

Step 3 (no hyperplane piece has zero flux). The facet normal is the pair
(alpha, beta). Applied to F = (v, a(q)) it gives the flux
f(q, v) = alpha(v) + beta(a(q)). We show f is not zero on any nonempty relatively open W in H. Four cases.

Case 1. beta = 0, so alpha is not 0. Then H is { alpha(q) = c } and f = alpha(v).
The velocity v is free on W, so f takes nonzero values. Contradiction.

Case 2. beta is not 0 and alpha is not a multiple of beta. There is a
vector w in V with beta(w) = 0 and alpha(w) not 0 (otherwise the kernel of
beta is in the kernel of alpha, and alpha is a multiple of beta). Move v to
v + s w for small s. The point stays in H because beta(w) = 0 and q is
unchanged. a(q) is unchanged. f changes by s alpha(w), which is not 0.
Contradiction.

Case 3. alpha = k beta with k not 0, beta not 0. In H, beta(v) = c0 - k beta(q),
so f = k (c0 - k beta(q)) + beta(a(q)). The point q ranges over an open set
of V on W. So g(q) = beta(a(q)) - k^2 beta(q) + k c0 vanishes on an open set,
hence on all of D (analytic, D connected, J3). Take q0 in D with
beta(q0) not 0. Along q = s q0 with s large, a(s q0) = s^-2 a(q0), so
g = s^-2 beta(a(q0)) - k^2 s beta(q0) + k c0, which tends to infinity in
absolute value. Contradiction.

Case 4. alpha = 0, beta not 0. H is { beta(v) = c0 }, q is free on W, and
f = beta(a(q)) vanishes on an open set of q, hence on D. Extend beta to
all of (R^d)^3 as beta(x) = sum b_i . x_i and put w_i = b_i / m_i. Since beta is
not 0 on V, the w_i are not all equal (all equal would make b_i = m_i w0 and
beta zero on V). Since a_i = -(1/m_i) dU/dq_i for the potential
U = - sum over pairs of m_i m_j / r_ij, we get beta(a(q)) = -dU(q)[w]. So
dU(q)[w] = 0 on D: U is constant along every line q + t w inside D.
For q off the finitely many bad lines the whole line lies in D. Let the
fixed pairs be those with w_i = w_j and the moving pairs the others, which
are a nonempty set. As t goes to infinity the moving terms of U go to 0
and the fixed terms do not change. So U(q) equals the sum of the fixed terms,
i.e. the sum over moving pairs of m_i m_j / r_ij(q) is 0. Each term is
positive. Contradiction. (The program checks the positivity of that sum
at a Pythagorean sample for each way of splitting the three bodies.)

Step 4. P has a regular boundary point, so Step 2 gives a facet piece W with
zero flux, contradicting Step 3. ∎

**Remarks.**

* The reduction to V is needed. In unreduced coordinates the face
  v_cm = c has zero flux, since sum m_i a_i = 0. That face is invariant,
  and that is the only reason a box in unreduced coordinates might be
  invariant: it is not bounded in the other directions. The program
  checks the exact momentum balance at one configuration.
* The same argument gives no *compact trapping region with strictly inward
  flux*, in any smooth coordinates: the flux integral is 0 (Step 2) but
  would be negative. That is just Liouville.
* The flow also preserves E and the angular momentum. Invariant sets in the
  energy-momentum slice are a different matter. A box in the slice
  would have to be taken with respect to the induced measure on the
  slice. Theorem 1 does not cover boxes drawn in the slice. This is S3
  in Section 6.

**What it says about the statement.** Read literally, certificates that
are "invariant sets of finitely many validated boxes" never exist, for any
start, in the full phase space, in any linear coordinates. So under R2 as
worded the answer to "does every rational start in B have a certificate"
is: no, none has one. That does not say B is not r.e. It says R2 as worded
is the wrong certificate class. Real computer-assisted proofs of
boundedness use integrals (the energy surface, as in
`m0-confinement-bound`), or invariant tori, not box invariants.

## 3. Theorem 2: for a time-T map, into itself means onto

**Proposition 2.** Let phi be a volume-preserving homeomorphism of R^N (the
time-T map phi_T of a Hamiltonian flow), and P a compact set that is the
closure of its interior. If phi(P) is inside P then phi(P) = P. If phi(P) is
inside the interior of P, P is empty.

*Proof.* P minus phi(P) is relatively open in P. Any nonempty relatively
open subset of a closure-of-interior set contains an open subset of R^N,
so has positive volume. But vol(phi(P)) = vol(P). So P minus phi(P) is
empty. For the second claim, phi(P) is compact and contained in the open
set int P, and equals P up to a null set, so it equals P as above. Then
P is inside int P. P is nonempty and bounded: a bounded set cannot lie in
its own interior. ∎ (The program checks the finite model: a bijection of
a finite set that maps P into P maps it onto P.)

Use. A "covering" or "trapping" certificate in which interval arithmetic
checks that an enclosure of phi_T(P) lies *strictly* inside the boxes P
cannot succeed. A non-strict check succeeds only if phi_T(P) = P
exactly, and interval enclosures do not give exact equality. So for the time-T
map too, box covering of a set with interior is not available. The
continuous-time hypothesis in Theorem 1 matters for tiny cases: the harmonic
oscillator has a square that is invariant for the quarter-turn map
(program, exact rational check) and not for the flow. Whether some T gives
a box with phi_T(P) = P for three bodies is not decided here (S3).

## 4. Theorem 3: open-type certificates certify only the interior of B

Say a certificate scheme is **open type** if each witness w certifies
a set S_w of *real* starts that is open and for which "w checks" is sound
for all of S_w: every orbit from S_w is regular and bounded for all
t >= 0. This is what a finite validated computation with interval
arithmetic and strict inequalities gives (J5). Let B_R be the set of real
starts whose orbit exists and is bounded for all t >= 0, and let int B_R be
its interior, the set of starts having a neighbourhood all of whose orbits
exist and are bounded. 

**Theorem 3.** For an open-type scheme, the set of certified starts is a
subset of int B_R. Hence it is complete on the rational points of B only if
every rational start in B lies in int B_R.

*Proof.* S_w is open and inside B_R by soundness, so inside the interior
of B_R. The union over w is inside int B_R. ∎

Two remarks. (i) The condition "x is in int B_R" is itself of the form
"there is a ball and a bound R such that for all y in the ball and all t,
size(y, t) <= R", i.e. Sigma_2 over a Pi_1 matrix, the same shape as B.
Open type removes the point-hardness but not the "for all time" quantifier.
(ii) Compactness does not turn the time quantifier into a finite one: the
set of orbits for t in [0, T] is a finite computation for each T, and
the claim for all T needs an invariance argument. By Theorem 1, a boxes-
only invariance argument is impossible. So an open-type witness must
prove boundedness for all time from integrals, from a Lyapunov-type
function whose level sets are not boxes, or from a normal form with an
exact remainder. Each of these is a statement about an invariant
hypersurface of the flow. No finite description of such a hypersurface
bounding a region with interior is known to me for three bodies in the
non-integrable region (S3). Bruns' theorem on algebraic integrals is
the nearest result I know. I have not read it and nothing rests on it.

## 5. The obstruction analysis (a), (b) and what is known

**(a) Rational points with no neighbourhood certificate.**
By Theorem 3 these are exactly the rational points of B outside int B_R.
What is not shown:

* That B minus int B_R contains any rational point. Real points exist
  only if some bounded orbit has arbitrarily close unbounded neighbours.
  I did not prove the existence of any such real point for the full
  three-body problem. In the Sitnikov problem and in restricted problems
  such points exist by symbolic dynamics (Alekseev, Moser: named, **not read**).
  A rational point of such a set is a further Diophantine question: a
  Cantor-like or measure-zero set can contain every rational point or none.
  The repository already contains a theorem of the second kind for the P
  side: "nullness cannot exclude rational starts" (`r7-soft-exclusion-impossible`,
  listed in the index; I did not open it).
* The "chaotic sea" and "Arnold diffusion" cases need positive-measure
  chaos and diffusing orbits for the exact problem. Neither is a theorem
  here. For the reduced planar problem the invariant tori have dimension 3
  in a 5-dimensional energy surface and do not separate, which is why
  KAM alone never confines a nearby orbit. That statement is quoted
  from memory, not read, and nothing rests on it.
* KAM witnesses are not open type. The torus is a closed null set. A finite
  validated computation can prove that a torus exists within a small tube
  of an approximate torus. It does not prove that a given rational start
  lies on it. Membership of a point in the Cantor set of tori is a
  condition for all steps of the iteration, shaped like Pi_1. I believe
  (not proved) that this makes "x is on a KAM torus" not Sigma_1 in general.
  This is the reason the statement's "KAM-type neighbourhoods" cannot be
  taken as a certificate of an individual rational point either.

**(b) the quantifier shape.** Corrected in Section 0, point 3. What
holds: any witness for "x in B" must prove an infinite-time statement,
and so must contain or invoke an invariance argument. Theorem 1 says the
argument cannot be a box.

**(c) is B r.e. rel X?** Open. I can neither prove nor refute it.
No Sigma_2-hardness or Pi_1-hardness of B on rational starts is
known (t3-necessary Section 4), and no general enumeration scheme
for B is known. A positive answer would need a finite certificate for
every bounded rational start including those in B minus int B_R if any;
Theorem 3 says that part cannot be of open type, so it would have to use
exactness of the start (stable manifolds, special symmetry, algebraic
facts). A negative answer would need S4.

## 6. Smaller precise statements the question reduces to

* **S1 (proved, hand, J1 to J4).** No finite union of closed boxes (or
  polytopes) with nonempty interior in D x V, in any linear coordinates, is
  forward invariant for the three-body flow. Theorem 1.
* **S2 (proved, hand).** A time-T map of the flow cannot have a box set
  with phi_T(P) strictly inside P; into-itself means onto. Proposition 2.
* **S3 (open).** (i) Is there a time T and a finite union of boxes
  in the (E, L) slice, or in any coordinates, with phi_T(P) = P exactly,
  proved by a finite computation, for a set containing a non-integrable
  orbit? (ii) Is there a compact set K with interior in an energy-momentum
  slice, bounded by finitely many semialgebraic invariant hypersurfaces
  (Darboux hypersurfaces), containing a given rational orbit, other than
  the Hill-region-type sets from E and L? A "no" to both makes every
  open-type witness an integral-based argument.
* **S4 (open, the impossibility route).** A computable map e to x_e of
  rational starts in X with x_e in B if and only if machine e never halts
  (Pi_1-hardness), or Sigma_2-hardness of B rel X. Either gives
  T3 impossible. Halting alone (Sigma_1-hardness of some kind) does not.
  Both this and its negation are open. The literature on
  undecidability in dynamics (Moore, Smale, Gerver, Cubitt and others)
  is named and **not read**; the gap for rational starts of the exact
  three-body problem, as the t3 leaves record, is that those results
  are about other systems or about real parameters.
* **S5 (open).** The dynamical question of (a): is there a rational start
  in B outside int B_R? It is the exact condition under which every
  open-type scheme fails to be complete.
* **S6 (open, Sigma_1 on interior).** Is the set int B_R intersected
  with the rationals r.e.? By Theorem 3 this is the best an open-type scheme
  could give, and it again asks for a finite invariance proof.

## 7. Answer

The statement as posed is ill-posed in three places (promise X, two
readings of "certificate", and "reduction from halting"). Corrected:

> B is r.e. relative to X if and only if there is a computable
> scheme, sound on X and complete on B, of finite witnesses. No
> scheme whose witnesses are invariant finite unions of boxes exists,
> since none such set exists (Theorem 1), and no open-type scheme can
> cover a rational start of B outside the interior of the real bounded set
> (Theorem 3). Whether B is r.e. rel X is open; the impossibility
> outcome of T3 needs S4, the possibility outcome needs a
> proof-of-boundedness scheme that is not box-invariant, and neither is
> available.

Status: **reduced**. Proved by hand: Theorem 1, Proposition 2, Theorem 3, with
the textbook joins J1 to J3 and the case analysis J4 as named sorries.
`--sorries` lists exactly four: J1, J2, J3, J4.

## 8. Checks run

* `uv run chemlean three_bodies/leaves/t3-bounded-class-coverage-obstruction.chem.py`:
  10 theorems, 4 resting on a `sorry`, none false.
* `--sorries` lists the four in the header: the divergence theorem, the
  polyhedral regular points, the connectedness and analyticity of D, and
  the four-case flux proof.
