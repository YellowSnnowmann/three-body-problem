# Rational points on thin sets (T3, round 2, g9)

Serves node T3 of [LEAF_B.md](../../LEAF_B.md), kind new-math. Program:
[r2-g9-t3-rational-points-on-thin-sets.totum.py](r2-g9-t3-rational-points-on-thin-sets.totum.py).

## Status

**reduced.** Not proved, not refuted. The task asked two things. I answer both in a precise form.

1. "Can a measure-zero exceptional set contain every rational point of an open piece?"
   **No** for the exceptional set of any box-and-variety verifier (Theorem B). The sentence in
   LEAF_B, T3 row, "exceptional sets of zero measure can contain every rational point", is true
   only for a set that is not the complement of such an accepted set, or for a piece that is not
   open. It needs this correction.
2. "Can a measure-zero exceptional set contain a Zariski-dense set of rational starts?"
   **Yes in a model** (Theorem C, proved). **For the three-body flow it is open**, and it is
   exactly the dynamical statement S1 and the coverage statement S3 below.

The complementary claim "for every rational x some box-with-variety certificate exists" is
**false in the abstract frame** (Theorem C), and is **not decided for the three-body flow**.

## Joins made by reading, and sources

Hand joins (no program checks them):

* J1. Galois step in part C (g over Q vanishing on a line of irrational direction through a rational
  point vanishes on the conjugate line). Proof given in part C.
* J2. A polynomial in two variables vanishing on a k by k grid with k above its degree is zero.
* J3. Three facts of measure and topology used in Theorem B: a diffeomorphism sends a null set
  to a null set; a proper real algebraic subset of a connected analytic manifold is null in it;
  an open set of full measure in an open set U is dense in U.
* J4. Hasse-Minkowski, used only in part D for rational velocities. **Quoted, not read.**
* J5. Rational points of a sphere are dense (stereographic projection from a rational point).
  Rational rotations are dense in SO(3) (Euler-Rodrigues parameters). Standard, by reading.
* J6. The frame of Theorem 5 of the T2 leaf is taken as stated there. I did not re-audit it.
  Axiom OC below is the form of it that I use.
* J7. Square roots of distinct squarefree integers are independent over Q. This is the leaf
  [a1-sqrt-independence](a1-sqrt-independence.md), proved by hand there. It is the named
  `sorry` `sqrt_independence_from_a1` in the program.

| Source | Status |
| --- | --- |
| LEAF_B.md, T3 row and tree | read |
| t2-finite-checkability-of-witnesses.md, Theorem 5, section 5 setting, Corollary 5.1, header | read |
| t2 leaf, Theorems 7 to 9 (P and O branches) | statements read, proofs not re-audited |
| a1-sqrt-independence.md | statement read (cited by name in the other leaves) |
| Gorodetski and Kaloshin 2012 | **quoted, not read.** Only the sentence "Kolmogorov's measure question for oscillatory motion is open" is used, and nothing rests on it. |
| Pila and Wilkie 2006 (rational points on transcendental parts of definable sets) | **quoted, not read.** Used only in remark E.2. |
| Marchal and Saari, Hill stability; KAM for the planetary problem (Arnold, Fejoz) | **quoted, not read.** Used only in remark E.1. |
| Serre, A Course in Arithmetic (Hasse-Minkowski) | **quoted, not read.** J4. |

A float run is not used for any claim. The program is exact.

## 0. What is claimed, in plain words

The T2 leaf says (Theorem 5): a finite check that accepts a start x with answer a gives a full
box Y and an invariant real algebraic variety V (maybe the whole level) such that the whole
set of starts that reach Y inside V has answer a. T3 asks for more: that **every** rational
start has such a check. A statement "true for almost every start" does not give this, since
the rational starts are a countable, hence null, set. This leaf asks: what is the exact
distance between "almost every" and "every rational"?

Results.

* **Theorem A** (what a certificate asks of x). Acceptance of x forces a topological
  condition N(x) on the answer set near x. It is a necessary condition for T3.
* **Theorem B** (the measure gap is smaller than LEAF_B says). If the exceptional set has
  measure zero in an open piece U, accepted rational starts are dense in U. So not every
  rational point of U is exceptional.
* **Theorem C** (the gap is real). A flow with the same frame, a closed nowhere dense null
  invariant set S, and a Zariski-dense set of rational points of S that no certificate accepts.
* **Part D** (rational starts at fixed rational energy). Every such start has rational
  mutual distances. Rational-distance starts are dense in the energy level, up to two named
  joins.
* **Part F**: three smaller statements S1, S2, S3 that together are equivalent to T3 on
  rational points.

## A. The frame

**Setting (from T2, section 5).** Fix rational masses and a rational energy E < 0. Lift to
the polynomial field on (q, v, s) with s_ij = 1/r_ij. The level M of the lift is a real
algebraic set of dimension n - 1. Work in one connected component of its smooth part, and in
the collision-free region, so that M is a connected analytic manifold and the flow
Phi_t is a homeomorphism between open sets (T2, section 5). The answer a(x) is invariant:
a(Phi_t x) = a(x). A_a = {x : a(x) = a}.

**Rational start.** A start with rational positions, velocities. Masses and E rational.
On the lift the coordinates s_ij are then also rational (part D proves that this is forced).

**A box-and-variety scheme** for (M, Phi, a) is a **countable** family C of triples (t, Y, V),
each an exact finite object, with:

* t rational time, Y a closed rational box with **non-empty interior**, and
  V in a countable family 𝒱 of proper real algebraic invariant subsets of M, each defined by
  polynomials with rational coefficients, or V = M;
* (Soundness, from T2 Theorem 5(a)) for some answer a, the set
  T(c) = Phi_t^{-1}(Y ∩ V) lies in A_a.

**Axiom OC (open conditions).** Y has non-empty interior. This is what T2 Theorem 5 calls a
full box. It holds for every check in the list there, because each infinite-time part is
discharged by a strict inequality or an identity on a box (T2 Theorems 1, 3, 4, D2 to D4').
It is the reason a single exact point is not a box. I take it as an axiom, with J6.

The accepted set is Acc = union of T(c) over c in C. The exceptional set is X = M \ Acc.

Write Acc° for the union of Phi_t^{-1}(int Y) over the c in C with V = M. It is open, and
Acc° is contained in Acc.

## B. Theorem A and Theorem B

**Theorem A (necessary condition).** Let c = (t, Y, V) accept x with answer a, and suppose
Phi_t(x) lies in int Y. Then x lies in the interior, relative to V, of A_a ∩ V. If x is on
the boundary of the box (Phi_t(x) in ∂Y) nothing is claimed.

Proof. T2 Theorem 5(b). QED (quoted from the T2 leaf, J6).

**Theorem B.** Assume the frame of part A. Let U be a non-empty open subset of M such that
U contains a dense set of rational starts. If the exceptional set X has Lebesgue measure zero in
U, then Acc° ∩ U is open and dense in U. In particular a dense set of rational starts of U
is accepted, by a certificate with V = M. So **X does not contain every rational start of U.**

Proof.

1. Acc is contained in Acc° ∪ B ∪ N, where
   B = union over c of Phi_t^{-1}(∂Y) and N = union over c with V ≠ M of V.
   Indeed a point of T(c) with V = M is either in Phi_t^{-1}(int Y) or in Phi_t^{-1}(∂Y). A point
   of T(c) with V proper is in V.
2. The family C is countable. Each ∂Y is a finite union of faces of a box, so it is null
   in M and a null set is sent to a null set by the homeomorphism Phi_t^{-1} (it is a
   diffeomorphism, as the flow of a polynomial field). So B is null. Each V is a proper real
   algebraic subset of the connected analytic manifold M. A polynomial that vanishes on a
   non-empty open piece of M vanishes on all of M by analyticity. So V ∩ M is null (zero
   set of a non-trivial analytic function). So N is null. (J3.)
3. |U| = |Acc ∩ U| since |X ∩ U| = 0. So |Acc° ∩ U| >= |U| - |B| - |N| = |U|.
4. An open set of full measure in U is dense in U (its complement in U is closed and null,
   so has empty interior). So Acc° ∩ U is dense in U, and it is open.
5. The rational starts of U are dense in U. So each open piece of Acc° ∩ U contains a rational
   start, and a rational start in Acc° is in Acc. QED

**Corollary B.1 (correction of the LEAF_B sentence).** The set X is contained in the **closed** set
F = M \ Acc°. A closed set that contains the rational points of an open piece (dense) contains
the piece. If X contained all rational starts of an open piece U, then U lies in F, so
Acc° ∩ U = empty, so |Acc ∩ U| = 0 by steps 1 and 2, so X has full measure in U. So:

> X cannot be null and contain all rational starts of an open piece. The two properties
> "X null in U" and "X contains all rationals of U" are incompatible, for U open
> with dense rationals.

**What remains true.** For a **non-open** piece, for example the rational starts of a
countable set, a null X can contain all of them. For example the rational starts that lie on a
single orbit. So "T3 by almost every start" fails at the level of **individual** rational
starts that sit inside the closed set F, which is nowhere dense when X is null.

**Corollary B.2 (what T3 needs).** If X is null in U, the exceptional rational starts lie in
F ∩ U, a closed null (hence nowhere dense) set, and also outside every V in 𝒱 that accepts
them. T3 for rational starts says: every rational start x in F lies in some T(c) with V proper.

## C. The abstract frame does not give coverage (Theorem C)

**Model.** M = R^2, flow Phi_t(x) = x + t w with w = (1, r), r = sqrt 2. (A polynomial field,
constant.) Let p(x) = x2 - r x1. Then p(Phi_t x) = p(x) (program: `p_is_constant_along_the_flow_...`).

**The set.** Let C be the Cantor set of numbers sum_{k>=1} d_k 5^(-k), d_k in {0, 4}. It lies in [0,1].
At level k it is covered by 2^k intervals of length 5^(-k). The rational numbers with finite
base-5 expansions with digits 0 and 4 are in C, so C contains infinitely many rationals.
Let P = p(C x C) and S = p^(-1)(P). Let a(x) = 1 for x in S, 0 otherwise. Both A_1 = S and
A_0 = M \ S are invariant.

**Theorem C.** In this model:
(i) S is closed, invariant, nowhere dense, and has Lebesgue measure zero.
(ii) S contains the set Q^2 ∩ (C x C), which is Zariski dense in R^2.
(iii) No box-and-variety scheme (part A) accepts any x in S. So X contains S, and
X ∩ Q^2 contains a Zariski-dense set.
(iv) For a suitable scheme X = S exactly: X is null and does not contain every rational point
of any open piece. (Consistent with Theorem B.)

Proof.

(i) *Measure of P.* C x C is covered by 4^k squares of side 5^(-k). The map p is a linear form
with |p(y) - p(y')| <= (1 + r) max(|y1 - y1'|, |y2 - y2'|) <= (5/2) 5^(-k) on a square
(1 + sqrt 2 < 5/2). So P is covered by 4^k intervals of length at most (5/2) 5^(-k), and its
measure is at most (5/2)(4/5)^k for every k. By the binomial bound
5^k >= 4^k + k 4^(k-1) (named sorry for the general k; checked to k = 200 by program),
(4/5)^k <= 4/(4+k). So the measure is 0. P is compact (continuous image of a compact set)
and null, so it has empty interior. The map p: R^2 -> R is open and surjective, so S = p^(-1)(P)
is closed with empty interior (an open set inside S would have an open image inside P).
By Fubini over the lines p = const, S has measure zero (each line is mapped to a point;
use the linear change of variables (p, y1), which has determinant 1).

(ii) C x C contains the k by k grid of the finite expansions of length <= m, for every m, which
has 2^m by 2^m points. A polynomial in two variables that vanishes on a grid with more than its
degree in each side is zero (J2). So the closure is the plane. All its points are rational. So
Q^2 ∩ (C x C) is Zariski dense.

(iii) Let x be in S and Q^2 (x1 and x2 rational). Suppose c = (t, Y, V) accepts x, that is
Phi_t(x) lies in Y ∩ V and T(c) lies in A_a.

*Step 1: V = M.* First, V is invariant and Phi_t(x) lies in V, so x lies in V (the flow is a
group). Let g be a polynomial over Q that vanishes on V. Since x is in V and V is invariant,
g(x + s w) = 0 for every real s. Write g(x + s w) = sum_k (alpha_k + beta_k r) s^k with alpha_k,
beta_k rational (x is rational and the coefficients of g are rational). It is the zero polynomial
in s, so for each k, alpha_k + beta_k r = 0, so alpha_k = beta_k = 0 (r is irrational, J7 case
n = 1, or elementary). Then alpha_k - beta_k r = 0 too, so g(x + s w') = 0 for all s, w' = (1, -r).
(J1.) Hence V contains the line x + R w'. V is invariant, so V contains x + s w' + t w for all
s, t. Since w, w' are independent (program: `the_conjugate_direction_is_not_parallel_to_w`), V is
the whole plane. So V = M. (This is the only place where 𝒱 is restricted to rational
coefficients.)

*Step 2: contradiction.* Since V = M, T(c) = Phi_t^{-1}(Y) and Y has non-empty interior (OC). If a = 1
then Y lies in S, since Phi_t maps S onto S. But S has empty interior, a contradiction. If a = 0
then Y lies in the complement of S, but Phi_t(x) lies in Y ∩ S. A contradiction. So no certificate
accepts x. QED (iii).

(iv) The scheme was not specified outside S, so X may be larger than S. Add to C every
(0, Y, M) with Y a rational box inside M \ S (a countable family, sound for a = 0). Then
Acc contains M \ S, because M \ S is open and every point of it lies in the interior of such a
box. So X = S exactly, which is null, and by (iii) it contains all of Q^2 ∩ (C x C). An open
piece U has rational points outside S, as Theorem B says. QED

**What Theorem C shows, and what it does not.**

* It shows that nothing in the frame (soundness, countable certificates, open boxes, rational
  invariant varieties) rules out a null exceptional set that contains a Zariski-dense set
  of rational starts. This answers the "construct" half of the task **in the model**.
* It does **not** construct such starts for the three-body flow. That needs a closed nowhere
  dense null invariant set of M whose points have no neighbourhood of constant answer, and which
  contains a Zariski-dense set of rational starts. Part E says why nothing known gives one.
* The Cantor-like set of the task ("Chazy classification attained only on a nowhere dense Cantor
  set") is exactly S. In the model, the rational points in S are not covered, but the rational
  points outside S are, and they are dense (Theorem B).

## D. Rational starts at a fixed rational energy

Here the arithmetic is needed, because T2 section 5 puts the start on the energy level with E exact.

**Proposition D.1.** If masses, positions and velocities are rational and the energy
E = K - U (U = sum_{i<j} m_i m_j / r_ij) is rational, then every r_ij is rational.

Proof. K is rational, so U is rational. Each r_ij = sqrt(q_ij) with q_ij rational and positive.
Write q_ij = d_ij f_ij^2 with d_ij squarefree and f_ij rational. Then m_i m_j / r_ij =
(m_i m_j / (d_ij f_ij)) sqrt(d_ij), a positive rational times sqrt(d_ij). Group the terms by d.
U = sum_d (c_d) sqrt(d), with c_d > 0 for every d that occurs, c_d a sum of positive rationals.
By a1 (J7), the numbers sqrt(d), d squarefree, are linearly independent over Q. U is rational
means the coefficient of every sqrt(d) with d > 1 is zero. But c_d > 0. So only d = 1 occurs. QED
(named sorry `sqrt_independence_from_a1` in the program).

So the rational starts of the level are the rational-distance starts. **The set is thin in
the lift**: it is not an open subset of M. It is a subset where three more equations
(r_ij rational) hold. This is the reason Theorem B needs the hypothesis "U contains a dense
set of rational starts", and I now check what is shown.

**Proposition D.2 (rational-distance triangles, dense shapes).** Let t, u be rational. Put

    D  = (1 + t^2)(1 + u^2),     SA = 2t(1 + u^2),   CA = (1 - t^2)(1 + u^2),
    SB = 2u(1 + t^2),            CB = (1 - u^2)(1 + t^2),
    a = SA D,  b = SB D,  c = SA CB + CA SB.

The triangle with vertices P1 = (0,0), P2 = (c, 0), P3 = (SB CA, SB SA) has rational
coordinates and sides |P1 P3| = b, |P2 P3| = a, |P1 P2| = c, all rational. Program:
`the_third_vertex_has_distance_b_from_the_first`, `the_third_vertex_has_distance_a_from_the_second`
(exact polynomial identities in t, u). The angles are A, B with tan(A/2) = t, tan(B/2) = u.
The map (t, u) -> shape is onto an open set of shapes and the rational pairs are dense
(arctan of a rational is dense mod pi). So shapes of rational-distance triangles in Q^2 are
dense. (Heronian triangles. Read, not looked up.)

**Proposition D.3 (positions).** Rational scale, a rational rotation of Q^3 (J5: dense in
SO(3)) carrying the plane of the triangle to any rational plane, and a rational translation
give rational-distance configurations of three bodies in Q^3. By D.2 these are dense in the
set of configurations. (The centre of mass is rational since the masses are.) **Hand join,
J5.**

**Proposition D.4 (velocities, hand join J4).** In Jacobi coordinates the kinetic form
is K = (1/2)(mu_1 |u_1|^2 + mu_2 |u_2|^2) with rational positive mu_1, mu_2, and u_1, u_2 in Q^3. The
level condition is K = E + U, and E + U is rational and, for the open set of configurations with
E + U > 0, positive. A positive definite rational form in 6 variables represents every positive
rational (Hasse-Minkowski: local representability is automatic for 6 >= 5 variables,
**quoted, not read**). The quadric K = E + U then has a rational point, and a quadric with a
rational point has dense rational points (stereographic projection, J5). So **rational starts of
the level M are dense in M**, given D.3 and D.4. In the planar problem there are only 4 free
velocity variables, and local representability can fail, so **this density is not claimed for the
planar problem**.

This is the named sublemma S2 (it is a hand join, not a program fact). Without it Theorem B
says nothing, because "all rationals of U" could be the empty set.

## E. Why nothing known gives the exceptional rational starts

Remarks, none of them used above.

**E.1 What the dynamics could supply (quoted, not read).** KAM tori give a positive-measure
set K of bounded orbits. Hill stability criteria (Marchal and Saari) give open sets with a
distance floor. Hyperbolic escape gives open sets (T2 leaf, B and the classification).
If a class has positive measure and each of its points is a limit of points of another class,
then the points of that class lie in F, and F has positive measure. Then X has positive
measure and "T3 by a.e." fails already for a.e. start, not only for the rational ones.
Whether this happens is the oscillatory and KAM boundary question. Gorodetski-Kaloshin
(quoted, not read) concern the measure of oscillatory motions. I use nothing from them.

**E.2 Rational points and non-algebraic invariant sets (quoted, not read).** A closed null
nowhere dense set F that is not algebraic can have few rational points. For a transcendental
analytic piece of an invariant manifold (the stable set of parabolic infinity, T2 Q_P,
or a KAM torus) a count of Pila and Wilkie type says rational points of height <= H number
O(H^epsilon), quoted. So "every rational point of an open piece of an invariant manifold N" is
a sparse set when N is not an algebraic variety. When N **is** an invariant rational variety
(planar, collinear, isosceles-symmetric cases, or integral level sets), Theorem B holds with M
replaced by N (the same proof, N a connected analytic manifold, certificates inside N).
For general masses the known invariant algebraic varieties are the integral levels, the planar
set and the collinear set. Whether others exist is not shown.

**E.3 Orbits that cannot be accepted.** By T2 Theorem 7 (conditional on Q_P, Q_T, not read),
the set of kind P has empty interior, so a rational P start lies in F. If it exists, it is accepted
only through an invariant variety of codimension >= 2 (T2 sublemma L5'). So the complementary
claim for **all** rational x implies L5' whenever a rational P start exists. Likewise a
rational O start lies in F by T2 Theorem 9.

## F. The strictly smaller statements

T3, restricted to rational starts and to this class of verifier, is equivalent to the
conjunction of S1, S2, S3 below in the following sense. S1 and S2 are the conditions under
which Theorem B can say anything; S3 is the coverage.

* **S1 (dynamical).** Let G = union over answers a of int(A_a), taken in M. Is G dense in M?
  (Equivalently: no open piece of M carries no answer set with interior.) **Open.**
  - If S1 fails on an open piece U, then U lies in F (no answer set has interior in U), so
    Acc° ∩ U is empty, and Acc ∩ U is within B ∪ N, which is null (steps 1 and 2 of the proof
    of Theorem B). A rational start of U is accepted only if it is in a boundary set of
    a box or in a proper rational invariant variety. T3 then holds for the rational starts of
    U only if every one lies in such a set. A countable union of null sets can contain
    all rational starts, so this is not excluded by measure, and it is not shown.
  - If S1 holds, F = M \ G is closed nowhere dense and the exceptional rational starts lie in it.
* **S2 (arithmetic).** Rational-distance rational starts at the exact rational energy E are
  dense in M. **Reduced to two hand joins** (D.3, D.4). The three-dimensional case only.
* **S3 (coverage).** For each rational start x in int(A_a) (relative to M or some V),
  some certificate of the T2 formats accepts x. This is the statement that the format list
  is complete for **interior** points. It is **not proved** for any answer. For answers B and
  escape it is partly addressed by other leaves (distance floor, barrier). For P and O the
  interior is empty (T2 Theorems 7, 9, conditional), so only the variety clause could accept.
  - **S3'.** For each rational x in F (a rational point of the boundary set F),
    some V in 𝒱 passes through x with x in int_V(A_a ∩ V). **Open**, and not implied by any
    measure statement.

The correct statement of T3 for rational starts in this frame is therefore:

> **T3-rat.** For every rational start x of M, either (S3) x lies in the interior of its
> answer set and a finite certificate exists, or (S3') x lies on an invariant rational
> variety V in which the answer is locally constant at x, and a finite certificate exists.

Theorem A shows the necessity of the topological part. Theorem B shows it cannot be replaced
by a measure statement. Theorem C shows the frame alone does not give it.

## G. What this means for LEAF_B

* The sentence in the T3 row should read: "A measure-zero exceptional set cannot contain every
  rational start of an open piece (Theorem B), but it can contain a Zariski-dense set of
  rational starts of a closed nowhere dense invariant set F, and the certificate frame
  does not exclude this (Theorem C)."
* Results valid for almost every start (KAM, positive-measure stability, generic hyperbolicity)
  give no coverage of any given rational start. The reason is exact. A rational start in the
  closed set F needs a proper rational invariant variety through it (S3'), and these are
  countably many sets of codimension >= 1, so null.
* In the three-body problem, T3-rat is **open**. No step above proves or refutes it.

## H. What is not shown

1. S1, S2, S3, S3'. Each is named in the program's `what_is_left_is_open`.
2. The frame (part A, axiom OC) is a reading of T2 Theorem 5. A verifier that accepts a point
   without an open condition is not covered. In particular a certificate for a **single exact
   rational start** (a radical tower) is excluded by OC, as in T2's remark after Theorem 5.
   Whether OC can be lifted, for example by exact tests that use the algebraic structure of x
   (not of a box), is **not shown** and would change Theorem C (iii).
3. Theorem C is a model with a constant field, not the three-body flow. It does not use the
   Kepler structure. It uses only the frame.
4. The program checks the exact identities of parts C and D and the counting bound up to
   k = 200. The general binomial bound and the independence of square roots are named sorries.
5. Not run: the full test suite, ruff, and the general-theorem check. No other file was edited.
