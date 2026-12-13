# r2-g9-t3: the parabolic witness, sublemma L5' of t2

Serves node T3 of [LEAF_B.md](../../LEAF_B.md) through
[t2-finite-checkability-of-witnesses](t2-finite-checkability-of-witnesses.md).
Program: [r2-g9-t3-parabolic-witness-L5prime.chem.py](r2-g9-t3-parabolic-witness-L5prime.chem.py).

## Status

**reduced.** L5' is not decided. It is cut into the pieces below. Three of them are shown
(Theorems 1 to 6 and Proposition 7, the later ones on the quoted facts Q_P and Q_T). The core question is
open and is stated in section 8 as two sharper questions.

What is shown, on Q_P and Q_T unless said otherwise:

1. **The statement of L5' in t2 is mis-quantified, and one count is mis-set** (section 0). Both
   are corrected here.
2. **The variety part of a witness always exists as a finite object** (Theorems 1 to 3).
   Every rational start x has a smallest invariant algebraic variety V_x through it, defined over Q,
   given by finitely many rational polynomials with a finite invariance certificate. So a
   finite witness for "the invariant variety" is never what is missing.
3. **What is missing is the dimension.** By t2 Theorem 5, a witness exists for x in P only
   if dim V_x <= n-3 and an open piece of V_x near x lies in P (Theorem 4).
4. **dim V_x >= 2 for every x in P** (Theorem 5). The orbit is never an algebraic curve.
   So a P witness variety has dimension between 2 and n-3.
5. **Almost no real start of kind P has a witness** (Theorem 6). All starts that have a
   witness lie in a countable union of algebraic varieties of dimension at most n-3, inside a
   stable manifold of dimension n-2. So for real starts the answer to the dichotomy is
   "most have none", but rational starts are a countable set and this does not reach them.
6. **The prior question** (section 7). The set of kind P is Zariski dense in the level
   (Proposition 7). So there is no polynomial equation that every start of kind P satisfies,
   and an f3-style arithmetic obstruction (a rational-point-free variety that must contain
   the set) cannot be built from the predicate P. Whether P has a rational point at all is
   **not decided**, and no measure or category argument can decide it (Lemma 8).

What is not shown: for a rational x in P, whether dim V_x <= n-3. Nor whether a rational x
in P exists.

## Joins made by reading, and sources

Hand joins (no program checks them):

* J1. t2 Theorems 5, 7, 8 and Corollary 5.1 are used as written there. I re-read their proofs.
  I did not re-derive J9 of t2 (real algebraic geometry: the singular set has smaller dimension).
* J2. Q_P and Q_T of t2 section 5.1 (quoted, not read). Used in Theorems 4, 6 and Prop 7. Theorem 5 needs J4 and J5 as well.
* J3. W^s is contained in kind P (the converse of Q_P). Named sorry. Used only in Prop 7.
* J4. A start of kind P has a limit binary with relative position converging, up to o(1),
  to a Kepler ellipse of eccentricity below 1. This is leaf r1 and p3, read in the index
  only. Used only in Theorem 5. Named sorry.
* J5. Bezout: an irreducible complex curve not inside a hyperplane meets it in at most
  deg points. Textbook. Named sorry.
* J6. Hilbert basis theorem, and that a descending chain of algebraic sets stops. Textbook.
  Named sorry.
* J7. The dimension convention (section 0): M is the level of **all** classical integrals of x
  (energy, momentum, centre of mass, angular momentum), and n-1 = dim M.

Sources.

| Source | Status |
| --- | --- |
| [t2-finite-checkability-of-witnesses.md](t2-finite-checkability-of-witnesses.md) (all of sections 5, 5.1, 8) | read |
| [README.md](README.md) of the leaves, [LEAF_B.md](../../LEAF_B.md) | read |
| [f3-no-rational-lagrange-cp.md](f3-no-rational-lagrange-cp.md) (status line in the index only) | index read. The mod-3 descent was not re-read. |
| McGehee 1973; Robinson 1984; Baldoma, Fontich, Martin | quoted, **not read**. Q_P. |
| Moeckel 2007; Guardia, Martin, Paradela, Seara 2022 | quoted, **not read**. Q_T. |
| Bruns 1887 and Painlevé on algebraic integrals of the three-body problem | quoted, **not read**. Used only in Remark 5.2. Nothing is proved from it. |
| Pila and Wilkie on rational points of definable sets | quoted, **not read**. Used only in a remark in section 7. |

No float is used. Every number in the program is an exact Fraction. The program is a
two-body model of the orbit ideal. It proves no three-body fact.

## 0. Two corrections to the statement

**(a) The quantifier.** t2 states L5' as "is there a rational start x of kind P and an
invariant variety V ...". That is an existence question for a start, and it is not the one
T3 needs. T3 fails for P if and only if there is a rational x of kind P with no witness.
The two sharp questions are:

* **A (witness for all).** For every rational x of kind P, there is a witness.
* **B (a bad start).** There is a rational x of kind P with no witness.

A and B are the two sides of the dichotomy. Both are about nothing
unless kind P has a rational start. So **T3 fails for P only if two things hold:**
kind P has a rational point, and one of them has dim V_x >= n-2. The t2 sentence "T3 fails
for P for every format" quietly assumed the first. It is not known (section 7).

**(b) The level.** t2 section 5 says M is "the energy level", a real algebraic set of
dimension n-1. But the proofs of Theorems 7 and 8 need W_loc to be a hypersurface **of M**,
and Q_P holds in the level of all classical integrals (momentum, centre of mass, angular
momentum, energy), not in the energy level alone. In the bare energy level the angular
momentum l is a polynomial first integral, and every orbit of kind P lies in {l = l(x)}, which
is a proper invariant algebraic hypersurface of the energy level. That level set is not
excluded by Theorem 7 read there: W_loc is not a hypersurface of the energy level (it has codimension 2).
I fix **M = the level of all classical integrals at x**, an invariant real algebraic set defined
over Q (the values at rational x are rational), dim M = n-1, and I read t2 Theorems 5, 7, 8
in M. Then "codimension at least 2 in M" is the right requirement. Nothing else in t2
changes.

## 1. The orbit ideal and the smallest invariant variety

Setting: the lifted polynomial field y' = P(y) of t2 (J1 there), L the Lie derivative, rational
start x. The solution y(t) through x is real analytic on its interval of existence.

**Definition.** I(x) = { g in R[y] : g(y(t)) = 0 for all t } and V_x = zero set of I(x).

**Lemma 1.** g is in I(x) if and only if (L^k g)(x) = 0 for every k >= 0.

Proof. Because g(y(t)) is analytic and its Taylor coefficient of degree k at t = 0 is
(L^k g)(x)/k!, by the recurrence of t2 Claim 1.1. An analytic function on an interval that
has zero Taylor series at one point is zero. QED.

**Theorem 1 (smallest invariant variety).**

(a) I(x) is generated by polynomials with rational coefficients, and by finitely many.
(b) L I(x) is inside I(x), and V_x is flow invariant.
(c) Every flow invariant real algebraic set V that contains x contains V_x.
(d) The complex zero set of I(x) is the Zariski closure of the orbit. It is irreducible.

Proof. (a) In each degree <= D the condition of Lemma 1 is an infinite family of linear
conditions on the coefficients of g, with rational coefficients because (L^k m)(x) is rational for
each monomial m (x and the field are rational). Every finite subfamily has a rational
basis for its solution space, and the solution spaces decrease as the family grows. The
dimension is an integer so they stop. So I(x) in degree <= D has a rational basis. The
ideal is finitely generated by the Hilbert basis theorem (J6), and the generators can be
chosen rational because the ideal is the real span of a rational set.
(b) If g is in I(x) then g(y(t)) = 0, so differentiating, (Lg)(y(t)) = 0. V_x is invariant: with
generators g_i of I(x), L g_i = sum c_ij g_j with polynomial c_ij (because Lg_i is in I(x)). Along
any orbit u_i(t) = g_i(y(t)) obeys u' = C(t) u, a linear system, so u(0) = 0 gives u = 0.
(c) V is invariant, so the orbit through x lies in V, so every polynomial vanishing on V is
in I(x), so V_x is in V. (d) The complex statement follows because the linear conditions have real
coefficients, so the complex solution space is the complexification. If g1 g2 is in I(x) then
g1(y(t)) g2(y(t)) = 0 on an interval, and the ring of analytic functions on an interval has no
zero divisors, so g1 or g2 is in I(x). QED.

The program shows the shape of this for the planar two-body field (lifted, five variables).
For two rational starts it computes the degree <= 2 part by exact Gaussian elimination from the
exact Taylor series of the orbit. The dimension drops with K = 0, 1, 2, ... from 20 and stops at
12 for K >= 8, and is the same for both starts. The stopped space contains E - e0, l - l0
and the linear relation w + (2/3) s - 7/6 = 0 (the hodograph is a circle). These are `the_orbit_ideal_basis_...`
and `..._holds_the_classical_integrals_...`. The stop is evidence, the proof is Theorem 2.

**Theorem 2 (the rank loci).** For D and j, the set S(D,j) of starts y of M with dim of I(y) in
degree <= D at least j is a real algebraic set, flow invariant, defined over Q. Two starts on
one orbit have the same I, so the same ranks.

Proof. Let K_k(y) be the dimension of the space of g of degree <= D with (L^i g)(y) = 0 for
i <= k. It is the number of monomials minus the rank of a matrix whose entries are polynomials
in y. So {K_k >= j} is defined by the vanishing of minors, an algebraic set over Q. These
sets decrease in k. A descending chain of algebraic sets stops (J6), at k_0(D,j), the same for
all y. And I(y) in degree <= D has dimension K_{k_0}(y). Invariance: I(y) depends on the orbit. QED.

**Corollary 2.1 (generic points of V_x).** The set G of y in V_x with I(y) = I(x) is the
complement in V_x of a countable union of proper algebraic subsets of V_x. So V_y = V_x for
generic y in V_x.

Proof. If I(y) is bigger than I(x), then some degree D has I(y) bigger than I(x) in degree <= D,
so y is in S(D, j_D + 1) with j_D = dim I(x) in degree <= D. The point x itself is not in that set, so
it cuts V_x in a proper algebraic subset. Take the union over D. QED.

**Theorem 3 (the finite witness of the variety part).** Let x be rational. Then there is a finite
list of rational data, G = (g_1..g_r) and a cofactor matrix (c_ij), such that the identities
L g_i = sum_j c_ij g_j are polynomial identities over Q, g_i(x) = 0 holds by exact evaluation, and
the zero set of G is V_x. Checking the list is a finite number of rational operations. Whether the zero set of G has
dimension <= n-3 is read off by a Gröbner computation, and is **semi-decidable in the upward direction
only**: a certificate that dim V_x <= n-3 is a finite list G that is found by a search over
all finite lists. A certificate that dim V_x >= n-2 is not a finite object (it says no short list
of g_i exists, a Pi-1 statement about infinitely many g).

Proof. The first part is Theorem 1(a),(b). The last sentence is the usual shape of the two sides (the search
for G is a search of a countable set of finite strings, each checked in finite time). QED.

So the "witness for the invariant variety" exists for every rational start. In particular the
answer to "does there exist a finite witness format" is **yes for the variety part, and for every x**.
The part that depends on x being of kind P is the dimension and the P-certificate inside V_x.

## 2. A necessary condition for a P witness

**Theorem 4 (necessary condition N(x)).** Assume Q_P and Q_T. Let x in P be rational. If some
witness of the covered formats (t2 D1 to D4') is accepted for x, then:

(N1) dim V_x <= n-3, and
(N2) there is a neighbourhood U of x in V_x with U contained in A_P.

Proof. By t2 Theorem 5(b), the witness gives a Q-defined invariant variety V0 through x such that x is
in the relative interior of A_P inside V0. By t2 Corollary 5.1 and Theorems 7 and 8, V0 is proper in M and is
not a hypersurface carrying an open piece of A_P, so dim V0 <= n-3 near x (read in the level M of
section 0(b)). V_x is inside V0 by Theorem 1(c), which gives (N1). A neighbourhood of x in V0 is in A_P, and
intersecting with V_x gives (N2). QED.

The converse is not claimed. N(x) says that a witness may exist. Acceptance also needs a finite barrier and
a tail certificate on V_x (t2 F_P), which is T3 for the particular x.

**Remark 4.1 (what N2 asks).** N2 says that every orbit in V_x near x is of kind P. If dim V_x = d, V_x
near x is a union of orbits that depend on d-1 parameters. By Theorem 5, d >= 2.
So a witness for x forces a family of orbits of kind P of dimension at least one, all lying on one algebraic variety.
This is the exact content of "exact equality needs an invariant variety". An isolated rational P-orbit with
nothing algebraic around it has no witness.

## 3. The orbit of kind P is not an algebraic curve

**Theorem 5.** Assume J4 and J5. For every x of kind P (rational or not), dim V_x >= 2.

Proof. Suppose dim V_x = 1. Then the Zariski closure C of the orbit (complex) is an irreducible curve
(Theorem 1(d)). Take for the binary in the limit its plane (in the planar problem, the plane
of motion), and a non-zero vector a in that plane. Let f(t) = a . q_12(t), a linear function of the
coordinates of the start, so f = 0 is a hyperplane H of the ambient space. By J4,
q_12(t) = K(t) + o(1) where K is a Kepler ellipse (eccentricity below 1) with the focus at the origin. The
function a . K takes values of both signs, of size at least some delta > 0 at its extremes, every
period. For large t the o(1) is below delta, so f changes sign in every period, and by the intermediate
value theorem it has infinitely many zeros t_1 < t_2 < ... going to infinity. At t_k the far body radius R(t_k)
tends to infinity, so the points y(t_k) are pairwise distinct for large k. They are in C intersected with H.
The curve C is not inside H, because f is not identically 0 (it changes sign infinitely often with
nonzero values). By Bezout (J5), C meets H in at most deg C points. Infinitely many is more. Contradiction.
The dimension of the real points at a generic orbit point equals the complex dimension, since the generic
point of the orbit is a smooth point of the irreducible C defined over R. QED.

So the orbit through x is never itself an algebraic curve. A witness variety is a surface or
bigger. (This kills the cheapest candidate, V = the algebraic curve of one orbit, which would
be the two-body situation of the program, where the orbit is a conic and dim V_x = 1.)

**Corollary 5.1.** Under Q_P, Q_T and J4, J5, a witness for a start of kind P has 2 <= dim V_x <= n-3.
In particular a witness is impossible if n <= 4, and if n >= 5 the window is not empty.

**Remark 5.2 (what the window needs, conditional and not used).** If the lifted form of the Bruns and
Painlevé theorem holds (every algebraic first integral is a function of the classical ones; quoted, not read),
then for x outside a proper algebraic invariant set, I(x) in each degree is the ideal of the
classical level, so V_x = M for such x (via the rational Plücker functions of the kernel, which are
rational first integrals). Then dim V_x <= n-3 happens only for x in the countable union of the proper
algebraic invariant sets S(D,j) of Theorem 2. This would say N(x) is a condition of the shape
"x lies on a Q-variety of codimension >= 1". I do not use it. Theorem 6 gives a weaker but unconditional
version.

## 4. Almost every real start of kind P has no witness

**Theorem 6.** Assume Q_P and Q_T. Let N be the set of starts x in A_P for which some accepted
witness of the covered formats exists. Then N is contained in a countable union of real algebraic
sets of dimension at most n-3. In particular N has measure zero for the surface measure of the
stable manifold W^s, whose pieces have dimension n-2.

Proof. A witness is a finite string of rational data (t2 section 4), so there are countably many. Each
accepted witness defines one invariant Q-variety V0 (t2 Theorem 5), and its accepted starts form a subset of
V0 with a relative open part of V0 inside A_P near each accepted start. By t2 Theorems 7 and 8 (read in the level M
of section 0(b)), dim V0 near such a start is at most n-3, so replace V0 by its components of dimension at most n-3 that meet A_P in a relatively open set. Each such
component has zero (n-2)-dimensional Hausdorff measure. W^s is a countable union of (n-2)-dimensional embedded
pieces (Q_P). QED.

So the dichotomy as asked is settled **for real starts**: if A means "every x in P has a witness", A is
false, and by a wide margin. The real starts with a witness are a null set in P. But the task asks about
**rational** x, a countable set. A null set can contain all of P-intersect-Q, and also none. Theorem 6 says
nothing about it. It does show what a proof of A would have to be: it would have to show that every
rational point of W^s falls into the thin set N.

## 5. Why rational points are not reached by what is shown

For the rational question there are three independent facts, none of which settles it.

**Lemma 8 (soft arguments cannot decide).** Let Gamma be a real analytic hypersurface of R^n. Then (i) for
almost every translation tau, (Gamma + tau) has no rational point, and (ii) the set of tau for which
(Gamma + tau) has a rational point is dense.

Proof. (i) The set of bad tau is the union over q in Q^n of q - Gamma, a countable union of null sets.
(ii) Fix g in Gamma. Every tau of the form q - g with q rational is bad, and these are dense. QED.

So an argument that uses only that W^s is a hypersurface, measure zero, or Baire-meagre gives neither
"P has no rational point" nor "P has a rational point". Both are consistent with every fact above.

## 6. The group of symmetries gives nothing new

Rational rotations (3-4-5 type matrices) and rational time and length rescalings map rational
starts to rational starts and kind P to kind P. They map V_x to the image variety and do not change
dim V_x. So they can neither create nor remove a witness. (Hand remark. No program.)

## 7. The prior question: is P empty on rational starts, by an arithmetic obstruction?

**Proposition 7 (no polynomial equation holds on all of P).** Assume Q_P, Q_T and J3 (W^s is inside P).
Then the real Zariski closure of A_P in M is all of M. That is: if g is a polynomial and g = 0 on
every start of kind P, then g = 0 on M.

Proof. Take Z = the Zariski closure of W^s in M, I = its ideal. Then I is closed under L: for g in I
and t >= 0 the function g o Phi_t vanishes on W^s because Phi_t maps W^s into W^s, and
differentiating at t = 0, Lg vanishes on W^s. As in Theorem 1(b), Z is flow invariant. Suppose dim Z <= n-2. W_loc is a
connected analytic hypersurface of M inside Z, so a piece of W_loc is open in an (n-2)-dimensional
component of Z. By Q_T there are sheets S_m of W^s, pairwise disjoint from a disk D of W_loc, converging to
D. Pick a point p of D that is a smooth point of Z (the singular set and the components of lower dimension have
dimension at most n-3, so they miss an open dense subset of D). Near p, Z is a smooth hypersurface equal to D. The
sheets S_m are in Z and pass close to p, so they lie in D near p. That contradicts S_m disjoint from D. So dim Z = n-1.
QED. (This is the argument of t2 Theorem 7 with V0 replaced by Z. It has the same quoted base.)

**Consequence for an arithmetic obstruction.** The method of
[f3-no-rational-lagrange-cp](f3-no-rational-lagrange-cp.md) is: a property of the start
(a central configuration) forces polynomial equations, and those have no rational solution, by
a congruence argument. For P there are no such equations: by Proposition 7 the condition
x in P implies no non-trivial polynomial relation among the coordinates of x. The set P is carved out by
a transcendental condition (an infinite-time limit). So an f3-style obstruction **cannot be built from x in P
alone**. (It could in principle come from some other source.) This shows the stable manifold is not
"an algebraic set with possibly no rational point". It is a Zariski-dense analytic hypersurface.

**Whether P has a rational point is open.** Two remarks, neither a proof.

* Lemma 8: no measure or category argument decides it.
* Pila and Wilkie (quoted, not read) say that the transcendental part of a set definable in the
  restricted analytic field has few rational points of bounded height, of order H to the power epsilon. The stable manifold is a
  countable union of such pieces with accumulating sheets, which is not obviously definable, so
  I do not apply it. If it applied it would say rational points of P are rare, which is consistent with
  both an empty and a non-empty set.

**Corrected statement of the prior question.** "P has no rational point" is not implied by any
arithmetic obstruction available from the predicate. It is an open question that I do not settle.
Conditional on it being false (some rational x in P), the T3 question of section 0(a) is the one that matters.

## 8. The decision, stated as two sharper questions

I cannot prove A or B. What is proved reduces the dichotomy to the following, in the level M of section 0(b).

* **Q1.** Does P have a rational point? Open (section 7). If not, T3 holds vacuously for P, and L5' is vacuous.
* **Q2.** For a rational x in P, is dim V_x <= n-3, with V_x near x inside P? By Theorem 4, A implies
  Q2 for every rational x of P. Conversely Q2 plus finite barrier certificates gives a witness (the last part
  is T3 for the particular x, not shown). By Corollary 5.1 and Theorem 6, Q2 asks that every rational point
  of W^s lies on a Q-variety of dimension between 2 and n-3 which is a union of P-orbits near x.

What decides it against A: a single rational x in P with dim V_x >= n-2. That is the exact condition for "B".
What decides it for A: a proof that every rational point of W^s has such a variety, which I do not see how to
get and which looks unlikely on the evidence of Theorem 6, since a rational point of W^s with no structure
would be an unexplained coincidence, and Theorem 6 says structure is thin.

**The corrected conclusion for T3.** Under Q_P, Q_T (and the sublemmas J3 to J5):

* T3 fails for kind P, for the formats D1 to D4', **as a statement about real starts**: most real
  starts of kind P are not covered (Theorem 6).
* T3 fails for kind P, for those formats, **on rational starts**, iff kind P has a rational point with
  dim V_x >= n-2. Unknown.
* The finite witness for the invariant variety exists for every rational start (Theorem 3). So T3 for P, if it
  fails, fails on dimension, not on finiteness.

## 9. Open pieces, each precise

* **R1.** Q1: a rational start of kind P in the level M. (Named sorry `a_rational_start_of_kind_p_exists`.)
* **R2.** For every rational x in P, dim V_x <= n-3. (This is A, minus the barrier.) Equivalently,
  the Zariski closure of every rational orbit in W^s is a thin variety.
* **R3.** The converse direction of Theorem 4: from N(x) to an accepted witness (barrier on V_x). T3 for P.
* **R4.** J3 (W^s inside P), J4 (limit binary with o(1) error), Q_P, Q_T: quoted or not shown.
* **R5.** Whether dim V_x >= 3 for every x in P (Theorem 5 gives only 2). A sharper count would shrink the
  window n-3 minus 2 and possibly empty it for small n (planar: n-1 = 6 gives dim V_x in {2,3}
  only; not checked, as the planar dimension of M with rotation is a hand count).

## 10. What the program checks, and its sorries

`uv run chemlean` on the program: 10 theorems, 7 rest on named sorries, 3 are shown.
`--sorries` lists: the Hilbert basis and Noetherian steps (J6), the limit binary of kind P (J4), Bezout (J5),
Q_P, Q_T, J3, and `a_rational_start_of_kind_p_exists`.

The three shown theorems are about the two-body model: the stopped dimension of the degree <= 2 orbit
ideal, the three relations inside it, and the Darboux relation g' = -2 s^2 (x u + y w) g. The test
suite, ruff and the general theorem check were not run, as instructed. No float is used.
