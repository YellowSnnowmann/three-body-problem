# c4-t3-s3-l1: the collapse off the special strata

Serves core problem c4-t3 (T3), strategy S3, lemma 1. Program:
[c4-t3-s3-l1-collapse-off-strata.totum.py](c4-t3-s3-l1-collapse-off-strata.totum.py).
`uv run totum FILE` reports 23 theorems, 9 resting on a named sorry. `--sorries` lists 9: five
reading joins (J-F, J-L5'/J-Q, J-G, J-M, J-D) and four open statements (C3, A1, C5, and the frame
question of C6).

This is the second pass. The first pass (same file names, now replaced) said the forward
direction "is not derivable" and left six statements C1 to C6. It did not have the S2 lemmas,
which are now in the worktree. With them, two of its open statements go away and one more is
sharpened. Section 7 says which.

## Status

**proved-conditional, for a corrected statement (review: definition of X fixed, rational-lift restriction added, section 8 item 9).** The statement as posed is ill-posed in three
places. Each has a fix, and with the fixes the lemma is an exact equivalence.

| Part of the task | Verdict |
| --- | --- |
| "smallest standard stratum" | Must be the **intrinsic** stratum V_x, the Q-Zariski closure of the orbit (L5' Theorem 1). With a fixed list of "standard" strata the forward direction is not a theorem (model in section 3). With V_x it is exact (Theorem 2). |
| "off Z(c), D is decided by dovetailing F1 and F2" | **True** (Theorems 1, 2), with Z(c) = Z_all, the union of all proper invariant Q-subvarieties of the level. No extra premise. S2's hypothesis A1 is needed only to make Z(c) a closed, proper set. Conditional on F1, F2 (read). |
| "recursively in each stratum where the hypothesis holds" | **True** (Corollary 2.1). But the hypothesis **fails** on some strata: the rational start x* of the central stratum lies in X and is dense in its own orbit curve. So the recursion cannot be run on all strata. |
| "T3-BV with Herman on all strata implies the hypothesis" | **Premise false as worded**: Herman's condition is false on the central, homographic and Sitnikov strata (S1-l4, read). **Per stratum, true** (Theorem 3): T3-BV and Her(W) give H0(W). |
| T3-BV in the bare box-and-variety frame | **The converse is false-or-empty there** (Theorem 4). A box can touch the level at one point, and then a "certificate" just says x is in A_a. So T3-BV must be read with acceptance in the relative interior (axiom OC-rel), as T3-rat of the thin-sets leaf is. |

The exact form (Theorem 5): for each Q-irreducible invariant stratum W with Her(W),

    dovetail total on D(W)   <=>   H0(W)   <=>   T3-rat holds on D(W),

where D(W) is the set of rational starts with V_x = W. At the top, W = M_c and D(M_c) = rational
starts off Z(c). So the "No" branch of S3 is exactly H0(M_c), and that is the one arithmetic
statement left. It is open (C3). Nothing here decides it.

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J-F.** F1 and F2 of LEAF_B: the hit search and the positive-speed escape search are sound and
  halt under their event; after an escape the clearance is decided. Read in
  `general_theorem.totum.py` (top, `a_later_hit_is_decided_too`). Not re-proved. Sorry
  `hit_and_escape_searches_are_sigma1`.
* **J-conv.** "Hit" is the event the F2 search reports. If "hit" were "distance at most d", the
  tangency class (minimum exactly d) is a hit no search sees, and X must be read with it. I read X
  as the strict one. See `c1-a3-failure-set-is-O-P-or-tangency.md` (header read).
* **J-L5'.** L5' Theorem 1 and Corollary 2.1, through `c4-t3-s2-l3` section 2 (read): V_x exists, is
  invariant and Q-irreducible, and Z_all = {y : V_y is not M}. Section 2 below re-proves the part
  used, by hand. Noetherian property and "closure of an invariant set is invariant" are textbook.
* **J-Q.** `c4-t3-s2-l6` Theorem 2 (read, with its proof): for a rational point and a Q-defined
  field, the real ideal of the orbit is spanned by Q-polynomials. The program checks one instance.
* **J-A1.** Hypothesis A1 of `c4-t3-s2-l6` (read): a closed, Q-defined, invariant, proper Z(c)
  with V_x = M_c off it. It is the output of S2-l1 to l3. Those leaves reduce it to open
  statements (L1-fibre of l1, density of bad parameters of l2, finiteness O of l3). Not proved.
* **J-S1l4.** `c4-t3-s1-l4` Theorems 4, 5 and the table of its section 7 (read): Herman's
  condition is false on the central, homographic and Sitnikov-type strata, and each meets X at a
  rational start. Used only in section 4.1, to show the task's "all strata" premise is false.
* **J-G.** Gordan's alternative (a linear subspace T meets the closed orthant of sign pattern
  sigma only at 0 iff some a orthogonal to T has sigma_i a_i > 0 for all i). Textbook, from memory.
  Used in Theorem 4. The program checks one planar instance.
* **J-Her.** Her(W) is my topological form of "Herman on W". S1-l4 section 1 shows Herman's Q(S)
  implies its Q_fl(S), the B part. That P and O have empty interior is T2 Theorems 7, 9
  (conditional, quoted there). Her(W) is a **hypothesis** of the converse, not a result.
* **J-D.** In the model of section 6, the Q-density of the orbit through a rational point under the
  direction (1, sqrt 2): thin-sets leaf, Theorem C (iii), step 1 (read). Sorry
  `galois_step_from_thin_sets_leaf`.
* **J-M.** Countable subadditivity of Lebesgue measure. Textbook. Sorry `countable_subadditivity`.

| Source | Status |
| --- | --- |
| LEAF_B.md (F1, F2, T3 row) | read |
| `r2-g9-t3-rational-points-on-thin-sets.md`, parts A, B, F, H (frame, OC, Theorem A, T3-rat) | read |
| `t2-finite-checkability-of-witnesses.md`, Theorem 5 and Corollary 5.1 | read |
| `c4-t3-s2-l3` (status, section 2, Theorem 1), `c4-t3-s2-l6` (status, A1, Theorems 1, 2) | read |
| `c4-t3-s2-l1`, `c4-t3-s2-l2`, `c4-t3-s2-l4`, `c4-t3-s2-l5` | status and joins read |
| `c4-t3-s1-l4` (verdict, definitions, section 6, table) | read |
| `c4-t3-s1-l3` (Theorem 3 and its "Reading") | read |
| `general_theorem.totum.py` (top, `a_later_hit_is_decided_too`) | read |
| Herman ICM 1998; Arnold-Fejoz KAM | **quoted** (in S1 leaves and the task). Not read. Nothing rests on them. |

No float run is used. The program is exact.

## 1. Setting and definitions

Fix rational masses, G and the hit distance d. Work in the lift of T2 section 5: coordinates
y = (q, v, s), s_ij r_ij = 1, a polynomial field L with rational coefficients. A level M_c is the
lifted level of the classical integrals at rational c. A *rational start* is a point of M_c with
rational coordinates (as in S2-l6: q, v and s rational). E < 0 throughout.

* **Hit(x), Esc(x)** as in F1, F2. **X** = all starts of the level (rational or not) with neither;
  **X*** = X n (rational starts) only. Her(W) and the answer sets A_a (a in {B, P, O}, defined only
  on X, so A_a lies inside X) are about X, not X*. (The first draft of this paragraph said X was
  the rational starts only. Then Her would be trivially true, since a countable set has empty
  interior, and step 3 of Theorem 3 would not follow. Corrected in review.) H0 is about X*.
  "Rational start" means a rational point of the lift: q, v and s rational, so all r_ij rational.
  That is a proper subset of the starts in Q^N (see section 8, item 9).
* **Invariant Q-subvariety.** A Q-defined real algebraic W with L I(W) inside I(W), where I(W) is
  its ideal over Q. Equivalently (on the collision-free part) orbits through W stay in W.
* **V_x.** The zero set of I(x) = {f in Q[y] : f(Phi_t x) = 0 for all t}. It is the smallest
  invariant Q-subvariety holding x (section 2).
* **Z_all(W)** for a Q-irreducible invariant W: the union of all proper invariant Q-subvarieties
  of W. **D(W)** = rational starts of W off Z_all(W).
* **H0(W):** X* meets D(W) in nothing. This is the task's hypothesis at the stratum W.
* **Her(W):** X n W has empty interior in W (relative topology, regular collision-free part).
* **Certificates** (thin-sets leaf, part A): c = (t, Y, V), t rational, Y a closed rational box with
  non-empty interior in the ambient coordinates, V an invariant Q-subvariety or the level. *Sound*
  when T(c) = Phi_t^{-1}(Y n V) lies in one answer set. *Accepts* x when Phi_t(x) is in Y n V.
* **OC-rel:** acceptance counts only when Phi_t(x) lies in the interior of Y n V **relative to V**.
  T3-rat of the thin-sets leaf (part F) asks exactly this: x in int_V(A_a n V) with a certificate.
* **T3-BV(W):** every x in X* n D(W) is accepted by a sound certificate, under OC-rel.

## 2. The intrinsic strata

**Lemma 2.1.** (a) I(x) is a prime ideal, closed under L. So V_x is an invariant, Q-irreducible
subvariety holding x. (b) An invariant Q-subvariety W holds x iff it holds V_x. (c) For a
Q-irreducible invariant W holding x: V_x = W iff x is off Z_all(W). (d) Each rational start lies in
exactly one D(W), namely W = V_x.

*Proof.* (a) For f in Q[y], g(t) = f(Phi_t x) is real analytic on the orbit's interval, with
g^(k)(0) = (L^k f)(x). If f is in I(x), g = 0, so g' = (Lf)(Phi_t x) = 0 for all t: Lf is in I(x).
If fh is in I(x), the product of two analytic functions on an interval is zero, so one is zero:
f or h is in I(x). The orbit lies in V_x and x does. (b) If W holds x and f is in I(W), then
(L^k f)(x) = 0 for every k, since L^k f is in I(W). So g has zero Taylor series at 0, g = 0, and f is
in I(x). So I(W) lies in I(x), and W holds V_x. The other way is trivial. (c) If V_x = W and x were
in a proper invariant W' of W, then W' holds V_x = W by (b), a contradiction. If V_x is not W, then
V_x is proper in W (by (b)) and holds x, so x is in Z_all(W). (d) By (a) and (c). QED

This is L5' Theorem 1(c) and Corollary 2.1 (J-L5'), re-proved for the part used. Two remarks.

* **Q and R agree here.** The first pass said the R-closure of an orbit can be smaller than its
  Q-closure, citing an orbit of direction (1, sqrt 2). That field is not Q-defined. For the lifted
  three-body field (rational coefficients) and a rational point, the real orbit ideal is spanned by
  Q-polynomials (J-Q). So "Zariski dense" has one meaning at rational starts. The program checks
  the rotation field at (3/5, 4/5): the degree-2 part of the orbit ideal is spanned by
  x^2 + y^2 - 1. (For a start whose s is irrational, the Q-closure is the union of the Galois
  conjugate closures, S2-l4 correction 1. Such starts are not rational lifted points.)
* **A1 is a statement about Z_all.** Suppose A1 (J-A1) holds with a set Z(c). Then Z(c) = Z_all(M_c)
  on the regular part. Indeed Z(c) is a proper invariant Q-set, so it lies in Z_all; and a point of
  a proper invariant W has V_x inside W (Lemma 2.1 b), so V_x is not M_c, so it is in Z(c) by (Z-iii).
  So A1 says exactly: Z_all(M_c) is Zariski closed and proper. By S2-l3 Theorem 1 (read) that is:
  M_c has finitely many maximal proper invariant subvarieties.

## 3. Why a fixed list of strata does not work

If "standard strata" means a fixed list (planar, collinear, isosceles, homographic of S2-l4) and Z
is their union, the forward direction needs one more premise: no rational X start off Z has V_x a
proper non-standard stratum (N' of the first pass). The first pass gave a frame model: R^3 with
flow (x + t, y + sqrt 2 t, z), X = {z in a fat Cantor set holding 0}. In it no rational start is
dense in R^3, yet (0, 0, 0) is in X and off the (empty) standard Z.

With the intrinsic strata that model is no counterexample. z is a first integral (L z = 0,
checked), so every plane z = z0 is a proper invariant Q-subvariety. Then Z_all(R^3) is all of R^3,
"off Z" is empty, and the collapse off Z holds vacuously. The model is exactly a failure of A1
(a rational first integral gives a dense family of invariant strata, S2-l3 Theorem 2). So N' is
not a new arithmetic statement. It is the S2 question "is Z_all(M_c) the union of the listed
strata", a statement about algebraic invariant sets (C4 in section 7).

## 4. The collapse (forward direction)

**Theorem 1 (dovetail).** Assume J-F. On a rational start x, run the hit search and the escape
search in turn, one step each; when one halts, output its fate (after an escape, the clearance
decides "escape" or "hit"). Then it halts on x iff x is not in X, and when it halts the answer is
right. So for any set S of rational starts: the dovetail is total on S iff S misses X.

*Proof.* Soundness of both searches gives correctness. If x is in X neither event happens and
neither search halts. If x is not in X, x is in Hit or Esc, and that search halts (and the
clearance test after an escape). QED (finite model in the program; the search facts are J-F.)

**Theorem 2 (collapse off Z).** Let W be a Q-irreducible invariant stratum (for instance M_c, when
it is Q-irreducible). Then

    H0(W)  <=>  the dovetail is total on the rational starts of W off Z_all(W).

In particular, for W = M_c and Z(c) = Z_all(M_c): if no X start is Zariski dense in its smallest
stratum **among those that lie off Z(c)**, D is decided on every rational start off Z(c), by the
dovetail alone. Under A1, Z(c) is the closed set of S2.

*Proof.* D(W) is the set of rational starts of W off Z_all(W) (definition) and is the set of those
with V_x = W (Lemma 2.1 c). Theorem 1 with S = D(W). QED

Note that membership in Z(c) is **not** needed. The dovetail halts with the right answer on every
start off Z(c), and is right whenever it halts anywhere. To combine it with a search inside Z(c) one
needs "x in Z(c)" to be decidable: under A1 it is (evaluate finitely many Q-polynomials at x).

**Corollary 2.1 (recursion).** For each Q-irreducible invariant W with H0(W), the dovetail is total
on D(W). The rational starts split as the disjoint union of the D(W) (Lemma 2.1 d). So the dovetail
is total on all rational starts iff H0(W) holds for every W, iff X* is empty.

**4.1. The recursion cannot run on all strata.** X* is not empty, and H0 fails on some strata.
Take the rational start x* of the central stratum of S1-l4 (J-S1l4): it is in X (a Kepler ellipse
with a floor). Its orbit is periodic, so its orbit closure is a curve, and V_{x*} is that algebraic
curve (Kepler orbits are cut out by the energy, angular momentum and Laplace-Runge-Lenz integrals,
all polynomial in the lift). So x* is in X* n D(V_{x*}), and H0(V_{x*}) fails. The same holds on the
homographic strata and on the Sitnikov-type stratum. On these strata Her is false too (X n W is
open in W). That is why these starts can and do have open certificates relative to W.

So the honest recursion is: run the dovetail **and** the certificate search in parallel. It is total
iff every start of X* has a certificate (T3-rat). The dovetail alone suffices on D(W) iff H0(W).

## 5. The converse

**Theorem 3 (per stratum).** Let W be a Q-irreducible invariant stratum with Her(W). If x in X* has
V_x = W, then no sound certificate accepts x under OC-rel. Hence T3-BV(W) and Her(W) give H0(W).

*Proof.* Let c = (t, Y, V) be sound and accept x with y = Phi_t(x) in int_V(Y n V).

1. V holds x, so V holds V_x = W (Lemma 2.1 b).
2. There is an open set O of V with y in O inside Y n V. Phi_t maps an open neighbourhood of x in W
   homeomorphically onto an open neighbourhood of y in W (W is invariant, the flow is a local group).
   So U = Phi_t^{-1}(O n W), taken in that neighbourhood, is open in W and holds x.
3. For z in U, Phi_t(z) is in O, inside Y n V. So z is in T(c), inside A_a, inside X (a is B, P or
   O: x itself is in T(c) and in X, so a is not hit or escape).
4. So U is a non-empty open set of W inside X. This contradicts Her(W). QED

The program checks the topological core (steps 2 to 4) on a finite topology.

**The task's wording "Herman on all strata".** By J-S1l4, Her fails on the central, homographic and
Sitnikov strata. So "Her on all strata" is false and the converse as worded is empty. Per stratum,
Theorem 3 is the correct form, and the strata where it applies are exactly those where Her holds.
Whether Her(M_c) holds is Herman's question (planar or spatial), open.

**Theorem 4 (without OC-rel the converse fails or is empty).** Let V be the level M_c, or any
invariant Q-subvariety, and x a rational regular point of V. Suppose the tangent space T of V at x
contains no coordinate axis. Then there is a rational box Y with non-empty interior and x at a
corner such that Y n V = {x}. So c = (0, Y, V) is a sound certificate (with the true answer a(x))
that accepts x, at the boundary of Y.

*Proof.* T is a proper subspace (dim V < number of ambient coordinates, since the lift has 3
equations s_ij r_ij = 1 and the level more). T^perp is not inside any coordinate hyperplane
{u_i = 0}, because T^perp inside {u_i = 0} means e_i in T. A vector space over R is not a finite union
of proper subspaces, so T^perp holds a vector a with every a_i non-zero. Let sigma_i = sign(a_i).
For u in the closed orthant K of sign pattern sigma, a.u >= alpha |u|_1 with alpha = min |a_i| > 0.
Near x, V is a graph over T: a point of V is x + u with a.u = O(|u|^2). So for |u| small and
u in K, a.u >= alpha |u| and a.u <= C |u|^2 force u = 0. Take Y = x + delta (box of K), delta rational
and small, inside a ball where V is a graph and closed. Then Y n V = {x}. Soundness: T(c) = {x}, and x
is in A_{a(x)}. QED (Gordan's alternative J-G is the same fact; the program checks the circle
x^2 + y^2 = 1 at (3/5, 4/5) with Y = [3/5, 7/10] x [4/5, 9/10], by an exact identity.)

So in the bare frame (acceptance anywhere in Y n V), every rational start with a generic tangent
space has a "certificate", sound and trivially so. Then "T3-BV" is true at such starts for free, and
"T3-BV and Her(W) imply H0(W)" can hold only when H0(W) already holds. The bare frame does not
express finite checkability: axiom OC (Y has non-empty interior) does not stop Y n V being one point.
This is the gap C6 of the first pass. It is **not an open mathematical question**. It is a defect
of the frame, and the fix is OC-rel. Under OC-rel, Theorem 3 needs nothing more.

Whether the actual T2 formats satisfy OC-rel is a question about those formats (thin-sets leaf,
H.2). T2 Theorem 5(b) gives it when Phi_t(x) is in int Y and the checks are made on a full box; a
format whose checks hold only on Y n V with Phi_t(x) on a face would not. Named sorry
`t2_formats_accept_in_the_relative_interior`.

## 6. The equivalence, and why soft arguments do not settle it

**Theorem 5.** Let W be a Q-irreducible invariant stratum with Her(W). Then

    (i) dovetail total on D(W)   <=>   (ii) H0(W)   <=>   (iii) T3-BV(W).

*Proof.* (i) <=> (ii) is Theorem 2. (ii) => (iii): D(W) n X* is empty, so T3-BV(W) holds
vacuously. (iii) => (ii) is Theorem 3. QED

At the top, W = M_c: under Her(M_c) (Herman), **T3 on the rational starts off Z(c) is the same as the
collapse off Z(c), and both are H0(M_c).** This is the equivalence the task asked for. The Yes
branch (H0 fails) means a rational start x in X, Zariski dense in M_c, that no open certificate
accepts: "x is in X" is a true Pi_1 statement with no OC-rel certificate.

**Proposition 6 (soft arguments cannot decide H0).** There are two Q-free models with the same soft
properties (closed, nowhere dense, positive measure, invariant X, Her true), one with X* empty and
one with a rational start in X whose orbit is Q-dense.

*Model* (kept from the first pass). R^2, flow x + t (1, r), r = sqrt 2, p(x) = y - r x constant on
orbits. Enumerate Q + rQ as q_1, q_2, ... and remove from [0, 1] the open interval of half-length
2^-n / 8 around q_n. The rest P_no is closed, has measure at least 3/4 (J-M), and empty interior.
X = p^{-1}(P_no) holds no rational point. P_yes = P_no plus {0}: same soft properties, and (0, 0) is a
rational point in X with a Q-dense orbit (J-D). Theorem 3 then forbids any OC-rel certificate for it.

The field of this model is not Q-defined. It is a model of the frame (thin-sets leaf part A), not of
the three-body flow, and it shows only that closedness, measure and Her do not decide H0. With a
Q-defined field the same shape is open: no example and no proof.

## 7. What is left, as strictly smaller statements

Compared with the first pass (C1 to C6):

* **C1 (proved):** Theorems 1, 2 and Corollary 2.1. Conditional on J-F.
* **C2 (proved):** Theorem 3 under OC-rel, and Theorem 5. Her(W) is a hypothesis.
* **C3 (open, the arithmetic core):** H0(M_c) for the planar and spatial levels. Equivalently, under
  Herman: T3 on rational starts off Z(c). Proposition 6 shows the frame does not decide it. Sorry
  `arithmetic_core_H0_of_the_level_OPEN`.
* **C4 (no longer arithmetic):** N' is gone once the strata are intrinsic (Theorem 2). What is left
  is S2's A1: Z_all(M_c) is closed and proper (finitely many maximal invariant subvarieties). It is
  needed only to make "off Z(c)" a non-empty Zariski-open set and Z(c) decidable, not for the logic
  of Theorem 2. Open, reduced in S2-l1 to l3. Sorry `A1_Z_all_is_closed_and_proper_OPEN`.
* **C5 (open):** Her(M_c), Herman's question on the level (J-Her). Sorry `herman_on_the_level_OPEN`.
  On the strata where it is false (S1-l4) it is not needed: Theorem 5 does not apply there, and
  open certificates exist.
* **C6 (resolved as a frame defect):** Theorem 4. The bare frame makes the converse false or empty.
  With OC-rel nothing is left. Left as a question about formats only:
  `t2_formats_accept_in_the_relative_interior`.

So the core of c4-t3 along S3 is now one statement, C3, with C5 as the condition under which C3 is
the same as T3 off Z(c). The first pass's claim that the core is two arithmetic statements is
withdrawn: its second one, C4, was an artefact of a non-intrinsic list of strata.

## 8. What is not shown

1. C3 and C5 (open), A1 (open, S2). F1 and F2 are read, not re-proved.
2. That M_c is Q-irreducible. If it is not, apply everything to each Q-irreducible invariant
   component (Lemma 2.1 works for any W).
3. J-conv: the tangency class of the hit distance.
4. That V_{x*} is a curve is argued in section 4.1 from Kepler's integrals, by hand. Not checked.
5. Theorem 4 is shown for a regular point with no coordinate axis tangent. I did not check this
   condition at a three-body start. The circle instance is checked.
6. Models (section 3, Proposition 6) are of the frame, not of the three-body flow.
7. E >= 0 starts are outside this lemma.
9. "Rational start" here is a rational point of the lift (all r_ij rational). A start in Q^N with an
   irrational r_ij is not covered, and the task's X n Q^N is larger. For such starts the Q-closure is
   a union of Galois conjugates (S2-l4) and Lemma 2.1 is not applied. Also, step 2 of Theorem 3 takes
   U open in W; if x lies on a singular or lower-dimensional piece of W, Her(W) (stated on the
   regular part) may not apply. Not checked.
8. Not run: the full test suite, `--sorries` on `general_theorem.totum.py`. Ruff was run on this
   program only. No other file edited. No commit.
