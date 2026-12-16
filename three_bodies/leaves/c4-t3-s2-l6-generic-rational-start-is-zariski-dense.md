# A generic rational start has a Zariski-dense orbit (c4-t3, S2, lemma 6)

Serves core problem c4-t3 (T3), strategy S2. Program:
[c4-t3-s2-l6-generic-rational-start-is-zariski-dense.totum.py](c4-t3-s2-l6-generic-rational-start-is-zariski-dense.totum.py).

## Status

**proved-conditional (reviewed; Theorem 4 corrected).** Not unconditional, and the statement as given needs two corrections.

* The "iff" half is **proved** from the output of l1 to l3 (hypothesis A1, below).
* The "dense" half is **proved** from a density statement Dens(M) about rational points of the
  level. Dens is **proved for the spatial energy level** (parts D.2 to D.4 of the thin-sets leaf,
  with two hand joins). It is **not proved** for a level that also fixes the angular momentum, and
  not for the planar problem. Those are named sorries.

Corrections to the task sentence "rational starts off Z are dense in every spatial level":

1. It needs Dens for the level in question. Part D of the thin-sets leaf covers the
   **energy level** only. It never fixes the angular momentum L. A level M_c with c = (E, L) is a
   different object (section 5).
2. It needs Z(c) to have empty interior in M_c. That is not an extra fact if M_c is irreducible and
   Z(c) is proper. It is an extra fact if M_c is reducible (section 2).

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J1.** The orbit ideal of a rational start is generated over Q (section 3). Proof given there.
* **J2.** A proper real algebraic subset of an irreducible real variety V has empty interior in the
  regular locus of top dimension (an analytic function vanishing on an open piece of a connected
  analytic manifold vanishes on all of it, and a connected component of the top-dimensional regular
  locus is Zariski dense in an irreducible V). Standard, by reading. The thin-sets leaf uses the same
  fact as its J3.
* **J3.** Density of rational-distance rational starts on the spatial energy level. This is
  parts D.2, D.3, D.4 of the thin-sets leaf (read there), which rest on J5 and J4 of that leaf.
  I did not redo them.
* **J4.** Section 6, route (ii): a rank-3 point of L in each open piece of M_E°, and the submersion step. Route (i) needs irreducibility of M_E instead, also not shown.
* **J5.** The input A1: the statements of l1, l2, l3. **Those leaves do not exist in this
  worktree.** I know them only from the task text. Nothing below checks that l1 to l3 give A1.

| Source | Status |
| --- | --- |
| Thin-sets leaf `r2-g9-t3-rational-points-on-thin-sets.md`, Part D, and its J1 to J7 | **read** |
| Hasse-Minkowski (a positive definite rational form in 6 variables represents every positive rational) | **quoted, not read.** Used only through the thin-sets leaf, part D.4. |
| Bruns / Julliard-Tosel; Jouanolou, Hrushovski, Ghys | **not read.** They enter only through A1. Nothing here rests on a statement from them beyond A1. |
| Herman, ICM 1998 | not used here. |

A float run is not used for any claim. The program is exact.

## 0. Setting and the hypothesis

Rational masses. The lift of the level is a real algebraic set in coordinates (q, v, s) with
s_ij r_ij = 1, carrying a polynomial vector field D defined over Q (T2 leaf, section 5). Let the
classical integrals be the energy E and the angular momentum L (centre of mass and linear momentum
are removed by Jacobi coordinates). A **classical level** is M_c, c = (E, L), or M_E when L is not
fixed. A rational start has rational c.

For a start x, the orbit O(x) is the flow line on its maximal interval. **V_x** is the Zariski
closure of O(x) in the lift (real algebraic closure).

**Hypothesis A1** (the output the task assigns to l1 to l3, taken as given). For each rational c
there is a Zariski-closed set Z(c) in M_c such that

* (Z-i) Z(c) is defined over Q and is invariant under the flow;
* (Z-ii) Z(c) is proper, and has **empty interior** in the collision-free regular locus M_c° of
  M_c (this is the non-vacuity clause; if Z(c) = M_c the rest says nothing);
* (Z-iii) every x in M_c° off Z(c) has V_x = M_c.

If M_c is irreducible, (Z-ii) is "Z(c) is a proper subvariety" (J2). If M_c is reducible, A1 is read
component by component, the task's "recursively inside each component", and the lemma is stated for
each component C of M_c with C in place of M_c.

## 1. The iff

**Theorem 1.** Assume A1. For x in M_c° rational (or any x), V_x = M_c if and only if x is not
in Z(c).

Proof. (<=) is (Z-iii). (=>) Let x lie in Z(c). Z(c) is invariant, so O(x) lies in Z(c).
Z(c) is Zariski closed, so V_x lies in Z(c). By (Z-ii), Z(c) differs from M_c, so V_x differs
from M_c. QED

Remark. The "only if" half uses nothing about l1 to l3 beyond (Z-i, Z-ii). It is the half that
makes "x is algebraically special" an exact notion rather than a one-way sufficient test.

## 2. Where the empty interior comes from

(Z-ii) cannot be dropped. A proper closed Z in a reducible M_c can contain a whole component, and
then Z has interior in M_c. Then a rational start in that component is off no useful Z, the
density statement fails for that component, and the correct statement is the one for the component.
When M_c is irreducible, J2 gives the empty interior from properness.

## 3. The finite exact test: V_x is defined over Q

**Theorem 2.** Let x be a rational start. The ideal I_x of polynomials (real coefficients) vanishing
on O(x) is generated by polynomials with rational coefficients. In particular V_x is a Q-defined
variety. (The number of Lie derivatives needed is not bounded here, so this gives no effective test
for V_x. Separately, since Z(c) is Q-defined by finitely many polynomials (Z-i), "x is in Z(c)" is
a finite exact test: evaluate those polynomials at x. That second fact is A1, not Theorem 2.)

Proof. For a polynomial P, t -> P(Phi_t x) is real analytic on an interval. It is zero iff all
its Taylor coefficients at t = 0 vanish, and the k-th one is (D^k P)(x)/k!. So P is in I_x iff
(D^k P)(x) = 0 for all k. D has rational coefficients and x is rational, so for polynomials of
degree at most d (monomial basis) P -> (D^k P)(x) is a linear map with rational matrix. The set of
P of degree at most d with all (D^k P)(x) = 0 is the common kernel of countably many rational
matrices, which equals the kernel of finitely many of them (rank stabilises, finite dimension). The
kernel of a rational matrix on R^N is spanned by rational vectors. So I_x in each degree is spanned
by Q-polynomials, hence I_x is generated by them (Hilbert basis). QED (J1)

The program computes the iterated Lie derivatives of xs along the rotation field exactly
(`iterated_lie_derivatives_at_a_rational_point_are_rational`, one instance of the rationality of
Lie derivatives at a rational point) and that the circle for the rotation
field is a Q-defined invariant variety. The general step is the proof above.

It was not stated in the task. It shows V_x is Q-defined for a rational start, which is the
natural form of "x is algebraically special". It is not used in Theorems 1, 3 or 4.

## 4. Density, given Dens

**Dens(M).** The set R(M) of rational starts of M° (rational q, v, s, all in the lift) is dense in
M° in the real topology.

**Theorem 3.** Assume A1 and Dens(M_c). Then the rational starts of M_c° off Z(c) are dense in
M_c°. Equivalently, the rational starts with V_x = M_c are dense in M_c°.

Proof. Let U be a non-empty open set of M_c°. Z(c) is closed with empty interior in M_c° (Z-ii), so
U' = U minus Z(c) is open and non-empty. By Dens, U' contains a point of R(M_c). That point is a
rational start off Z(c). By Theorem 1 it has V_x = M_c. QED

Plain words: the bad set is closed and thin, the rational starts are dense, and a dense set meets
every open set, in particular the open set left after cutting out the thin closed set.

## 5. What Dens is known for

**Energy level, spatial, three bodies.** Dens(M_E) holds by parts D.2 to D.4 of the thin-sets
leaf: rational energy forces rational mutual distances (Prop. D.1, needs a1, a named sorry there);
rational-distance triangles are dense in shape (Heron-type parametrisation, exact identities
checked there); rational rotations are dense in SO(3); for a rational-distance configuration the
velocities lie on an ellipsoid K(v) = E + U in six rational variables and Hasse-Minkowski gives a
rational point (**quoted, not read**), after which stereographic projection from it gives density on
the ellipsoid. So with the thin-sets leaf's J4 and J5 as hand joins, **Dens(M_E) holds, spatial**.

**What fails to carry over.** With L fixed too, the velocities for a fixed rational-distance q lie
on a **ternary** quadric: three linear conditions from L cut v to a 3-dimensional rational affine
space, and the energy gives one quadratic equation on it. Three variables is where Hasse-Minkowski
gives no automatic rational point. The program shows the model case: x^2 + y^2 + z^2 = 7 has no
rational solution (`three_squares_equal_seven_w_squared_has_no_primitive_solution_mod_8` and
`so_seven_is_not_a_sum_of_three_rational_squares`; residues mod 8, exact). So the fibre of a
fixed q may be empty of rational points. Density of R(M_c) then needs a dense set of rational-distance
q for which the fibre quadric (a quaternary form, once the right side is moved over) is isotropic at
every prime. At odd primes of good reduction this is automatic (Chevalley-Warning and Hensel). The
finitely many bad primes depend on q. I did not show a dense family of q that avoids every local
obstruction. **Dens(M_{E,L}) is a named sorry** (`density_with_fixed_angular_momentum`). I think it is
true. I have no proof.

**Planar problem.** Only four velocity variables, local solvability can fail at 2 and at primes
dividing the data. Not claimed (the thin-sets leaf says the same). Named sorry.

## 6. A version that needs only the energy level (uniform Z)

Dens at fixed L is not needed if Z varies algebraically with c.

**A1-unif.** There is a Zariski-closed Q-defined set Z~ in the energy level M_E (lift, all L
together), with Z~ intersected with M_c equal to Z(c) for each rational c, and Z(c) proper for
some c (so Z~ is not all of M_E).

**Theorem 4.** Assume A1, A1-unif, Dens(M_E) (spatial: section 5), and either

* (i) M_E is irreducible (as a real algebraic variety), or
* (ii) for every rational c' in the image of L on M_E°, Z(c') has empty interior in M_c'°.

Then the rational starts of M_E° with V_x = M_{c(x)} are dense in M_E°. Here c(x) = (E, L(x)).

Proof. Claim: Z~ has empty interior in M_E°. Under (i), Z~ is a proper closed algebraic subset of an
irreducible variety (proper because Z(c) is proper for some c), so J2 gives the claim. Under (ii),
suppose Z~ contains a non-empty open W of M_E°. Let w in W be a point where L: M_E° -> R^3 has
rank 3 (J4: needs such a point in W. Rank 3 holds off a closed analytic set; that this set has
empty interior is **not shown here**, it needs a rank-3 point in every component, which fails
only if L is degenerate on a whole component). Then L is a submersion near w, so L(W) contains an
open set of R^3, and it contains a rational c'. W meets M_c' in a non-empty set open in M_c'.
That set lies in Z~ and so in Z(c'), contradicting (ii). So the claim holds. Then M_E° minus Z~ is
open and dense. Dens(M_E) puts a rational start in each non-empty open piece of it. Such x is
rational with rational c(x), off Z(c(x)), so by Theorem 1 V_x = M_{c(x)}. QED

Correction made in review: the earlier text asked for (Z-ii) only for c' "near" one regular c. That
does not follow: W is arbitrary, so c' = L(w) can be far from c. Route (i) avoids the issue. Route
(ii) needs (Z-ii) at all rational c' in the image, and a rank-3 point in W. Irreducibility of the
lifted M_E is not shown here either.

So the **honest dependency is**: A1 and its uniformity, plus Dens for the level, plus irreducibility
of M_E or (Z-ii) at every rational c' (and a rank-3 point of L in each open piece). The lemma holds for
the energy level with no arithmetic gap beyond J3.

## 7. What this closes, and what it does not

* It closes the **algebraic half** of the S1 obstruction in the following exact sense. Granting
  A1: rational starts with a Zariski-dense orbit in M_c exist in every open piece of M_c° (or of
  M_E°, spatial, under A1-unif). So the algebraic half of "rational starts are special" fails: the
  special set Z(c) is thin.
* It does **not** say any such start lies in X, the exceptional set of T3. That is S3.
* It does **not** prove A1. A1 is the content of l1 to l3. If A1 fails for some c, the lemma
  fails for that c, and nothing here is a replacement.
* The statement "Z(c) has empty interior" (Z-ii) was added by me. A hypothesis that gave only
  (Z-i) and (Z-iii) would be satisfied by Z = M_c.
* Zariski density in M_c says nothing about topological density or recurrence. A Zariski-dense
  orbit can be an escape orbit or bounded away from collision; see c4-t3-s1-l1 and l2.

## 8. What is not shown

1. A1: l1 to l3. Not in this worktree. Assumed.
2. Dens(M_{E,L}), spatial, and Dens for the planar problem. Named sorries in the program.
3. Hasse-Minkowski, quoted, not read. Used only through the thin-sets leaf (J3).
4. The uniformity A1-unif (section 6), and either irreducibility of the lifted M_E or (Z-ii) at every rational c' (review correction: not only near one c).
5. Theorem 2 treats real-analytic orbits on the maximal interval. For orbits that end in collision
   the ideal is defined from the same interval and the argument is unchanged. Not re-audited for
   the lift at s -> infinity.
6. Not run: the full test suite, ruff, the general-theorem check (`--sorries` was run on this
   leaf only: 3 named sorries). No other file was edited.
