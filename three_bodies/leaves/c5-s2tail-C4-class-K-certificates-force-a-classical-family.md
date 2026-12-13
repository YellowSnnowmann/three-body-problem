# c5-s2tail-C4: class-K certificates force a homographic start

Serves node S2 (infinite compact tail), strategy C of `ROUND2.md` hard core 5.
Program: `c5-s2tail-C4-class-K-certificates-force-a-classical-family.chem.py`
(24 theorems: 10 exact checks pass, 8 named `sorry`s, 6 theorems rest on them).

**Status: proved conditionally (on C3\* and the joins). The wording needs one clarification.**

* **Reading of "asymmetric" (review note).** The repo uses "asymmetric" for "off the classical
  families" (leaf C5-a, section 1: `Fam` = collinear, mirror, homographic). Under that reading the
  task's sentence is *consistent*: its first sentence is Theorem 1 below, and the "Hence" follows.
  The example of section 4 is homographic, so it lies in `Fam` and does not refute it.
* **What the example does show (exact).** If "asymmetric" is read as "no permutation or reflection
  symmetry", the sentence is false: a rational start with three different masses, no symmetry, a
  floor and a size bound for all time, and a class-K certificate in exact mode with T = 0
  (section 4). It is an Euler homographic motion. So "asymmetric" must mean **non-homographic**
  (and off the other families). Read that way, nothing here is refuted.
* **Proved, conditional on C3\* (the task's "C3", open) and joins J1 to J7.** For L0 != 0: every
  class-K certificate set lies in the homographic set. So a start with a class-K certificate is
  homographic (Theorem 1). The converse holds with no open input (Theorem 2). So under C3\*,
  *class K certifies exactly the homographic starts*.
* **New consequences.** For L0 != 0 the classical list is only the homographic motions (section 2).
  A rational homographic state is Euler (collinear) with a rational ratio. Lagrange states are never
  rational. For masses (1, 2, 3) no rational Euler state exists (exact check). So under C3\*, for
  these masses **no rational start with L0 != 0 has a class-K certificate at all** (Corollary 3).
* **Sharper reduction (section 6).** C4 (corrected, for all starts) is *equivalent* to a statement
  CK about compact sets in the floored region only. CK splits as CK-fat and CK-thin. CK-fat follows
  from C3\* and J3, and also, separately, from Herman's question for the slice. CK-thin is strictly
  about compact invariant sets; its curve case is "a periodic orbit whose phase curve is
  semialgebraic is homographic".

The first attempt of this leaf proved a trichotomy and named an open C3'. That C3' is the C3\* of leaf
C3, which now exists. This attempt uses it as the hypothesis the task names, simplifies the proof
(no trichotomy is needed), and fixes two errors of the first attempt: the half turn with swap and
the third turn with cyclic permutation are not new families (both are homographic), and the
conclusion "classical" collapses to "homographic" when L0 != 0.

## Sources and joins

| Item | Status |
| --- | --- |
| `s2-compact-tail-omega-limit.md`, Theorem R | **read.** Its Liouville argument is J1. |
| `s2-tail-sufficient-invariant.md`, Proposition 7, Theorem 2 step 6 | **read.** Step 6 is J3 (rests on that leaf's joins J2 to J5). |
| leaf C1, sections 3 and 5 (Lemma T; Theorem 2: the families carry no trap) | **read.** Lemma T is J1; Theorem 2 is used for L0 = 0 only (section 7). |
| leaf C2, sections 1 to 7 (Theorems A, B; Q-C2) | **read.** Theorem A is the same mechanism as Step B below. |
| leaf C3, sections 1 to 9 (C3\*, Step Z, Lemma K, Moeckel link) | **read.** C3\* is the hypothesis. Step Z is J4. |
| leaf C5, sections 2 to 4 (spin of the families; entering is being) | **read.** Lemma 2 is J7. |
| Moeckel 2025 (partially rigid motions) | only as quoted in leaf C3 (abstract read there, not by me). Used only to say C3\* is hard. Nothing rests on it. |
| Herman, ICM 1998 | quoted by note 9 and by leaf C5, **not read.** Names an open question. Nothing rests on it. |
| Bochnak, Coste, Roy | **not read.** J2. |
| Euler's collinear solutions; Kepler's problem | textbook, **not read.** The Euler quintic is re-derived and checked in the program. |

Joins made by reading. No program checks them; each is a named `sorry`.

* **J1.** Liouville + the argument of Theorem R: for a compact forward-invariant A, the regular
  part A' = cl int A satisfies phi_t(A') = A' for all real t.
* **J2.** Semialgebraic dimension facts (BCR): dimension of a set equals that of its Zariski
  closure; a semialgebraic subset of the 6-manifold M with empty interior has dimension <= 5; a
  set of dimension <= 4 does not disconnect a ball of M; closure, interior, frontier are
  semialgebraic.
* **J3.** No connected component of M is compact off collisions (Theorem 2 step 6).
* **J4.** Step Z (section 3).
* **J5.** Kepler: a homographic motion with E0 < 0 and L0 != 0 is z(t) c with z on a Kepler
  ellipse; the radius stays between the apsis roots (the identity under it is checked).
* **J6.** An equilateral triangle in the plane has no rational vertices (section 5).
* **J7.** The homographic, collinear and mirror families are invariant both ways (uniqueness).

No float run is used anywhere.

## 1. Setting and class K

Planar, G = 1, positive rational masses, centre of mass at rest. Extended variables
(q, v, rho_ab) with rho_ab = 1/r_ab; the field X is polynomial (leaf C2, P1 to P3, checked there).
M = M_{E0,L0} = {E = E0, L = L0} with E0 < 0, a regular value: a smooth 6-manifold. Put
Fl = Fl(d, S1) = {all gaps >= d, diameter <= S1} in M, and R = R(d, S1) the set of points whose
forward orbit stays in Fl (the F_d of the task, with the size bound). NB(d, S1) for x0 means
x0 in R.

**Class-K certificate for x0.** A pair (A, T) with:

* K1. A in M is closed and semialgebraic in (q, v, rho), and A lies in Fl. (Compact follows.)
* K2. A is forward invariant: phi_t(A) in A for t >= 0. (Any proof of this is allowed.)
* K3. T >= 0, the flow of x0 is validated on [0, T] with the orbit in Fl, and phi_T(x0) is in A,
  by an enclosure box inside A (open mode) or by exact equations at a rational point (exact mode).

Then x0 is in R. Nothing else about the class is used, so all results hold for any class with
K1 to K3. A finite union of semialgebraic sets is semialgebraic, so the task's "finite unions" are
included.

**C3\* (leaf C3, open; the task's hypothesis C3).** Every irreducible real algebraic set Z of
dimension <= 5 that is flow invariant has its part in M inside Fam = collinear U mirror-isosceles
U homographic. C3\* implies Q-C2 of leaf C2 (no invariant hypersurface of M), since each family
has dimension <= 4 in M. C1 is not needed beyond what is reused.

## 2. For L0 != 0 the classical families are the homographic ones

* A reflection flips L (checked). Collinear data and mirror-isosceles data are fixed by a
  reflection, so they have L = 0 and miss M.
* An orientation-preserving symmetry is a rotation R composed with a permutation s of equal
  masses. If s is the identity and R != 1, its fixed set is total collision. If s is a swap,
  R^2 = 1, so R is the half turn and the third body sits at the centre: the fixed set is
  q3 = 0, q2 = -q1. The program checks that body 3 then feels no force and body 1 feels
  -(m/4 + m3) q1/|q1|^3: a Kepler problem. This is the symmetric **Euler homographic** motion.
  If s is a 3-cycle (equal masses), R^3 = 1 and the shape is equilateral: **Lagrange homographic**.
* So for L0 != 0, Fam cut with M is the homographic set H: states q_a = z c_a, v_a = w c_a with
  c one of the finitely many central configurations (three Euler orders, one Lagrange) and z, w
  complex. On M it has dimension 2 for each c (leaf C3 table).

The first attempt listed the half turn and the third turn as new families. That was wrong.

## 3. Step Z (J4, hand proof)

Let S be forward invariant. Let I be the ideal of polynomials in (q, v, rho) that vanish on S.
For f in I and x in S, f(phi_t x) = 0 for small t >= 0, so the right derivative at 0 is
(Xf)(x) = 0. So X I is in I. By Hilbert's basis theorem I = (f_1, ..., f_k), and
X f_i = sum_j c_ij f_j with polynomial c_ij. For p in Z(I), u_i(t) = f_i(phi_t p) solves the
linear system u' = C(t) u with u(0) = 0, so u = 0 on the whole interval of existence, in both
directions. So Z(I) is invariant both ways. Each irreducible component is invariant too: the
field X is tangent to Z(I) (X I is in I), I is a real radical ideal, and by Seidenberg's lemma a
derivation of a radical ideal over a field of characteristic 0 preserves each minimal prime of it,
which are the ideals of the components (Seidenberg 1967, **not read**, hand join inside J4). The
earlier argument "the flow permutes the components continuously" is not used, because phi_t is not
algebraic and need not respect a Zariski decomposition a priori. By J2,
dim Z(I) = dim S.

## 4. The literal wording is false: an exact example

Masses (19, 38, 230). Bodies on the real axis at 0, 1, 3, then centred (centre of mass 104/41).
Start z = 1, w = 5i: q_a = c_a, v_a = 5i c_a. All coordinates and all rho_ab are rational.

Checked exactly by the program:

1. **Central configuration.** Bodies at 0, 1, 1 + x are a CC iff the Euler quintic vanishes:
   (m1 + m2)x^5 + (3m1 + 2m2)x^4 + (3m1 + m2)x^3 - (m2 + 3m3)x^2 - (2m2 + 3m3)x - (m2 + m3) = 0.
   Derivation: a CC on a line is the same as "the points (c_i, a_i) are collinear" (the slope is
   then -U/I < 0 by Newton's third law and Euler's relation sum q . grad U = -U; hand). That
   condition times x^2 (1 + x)^2 is a polynomial of degree <= 5, linear in the masses. The program
   checks it equals minus the quintic, for the three unit mass vectors, at 7 values of x. That
   proves the identity. At x = 2 the quintic equals 104 m1 + 63 m2 - 19 m3, and for
   (19, 38, 230) it vanishes (checked). The accelerations are -lambda (c_i - cm) with lambda = 451/18,
   and lambda = U/I.
2. **Homographic reduction.** For q = z c, the Newton accelerations are -lambda z/|z|^3 c
   (checked at z = 1, 3 + 4i, (5 - 12i)/13). So q = z(t) c is a solution iff z'' = -lambda z/|z|^3.
3. **Kepler integrals.** e = |w|^2/2 - lambda s and l = Im(conj(z) w), with s = 1/|z|, are kept by
   the extended Kepler field, for any value of s (hand, two lines; checked at points).
4. **Bound, spinning, floored.** e = 25/2 - 451/18 < 0, l = 5. E0 = I e < 0 and L0 = I l != 0.
   The apsis quadratic e r^2 + lambda r - l^2/2 has roots 1 and 225/226. By Lagrange's identity
   (checked) e r^2 + lambda r - l^2/2 = (r r')^2/2 >= 0 along the motion, and e < 0, so
   225/226 <= |z(t)| <= 1 for all real t. The separations of the CC are 1, 2, 3. So every gap is
   >= 225/226 and the diameter is <= 3 **for all time**.
5. **No symmetry.** The masses differ, so no permutation acts; an isometry fixing three collinear
   points is the identity or the reflection in their line, which flips L != 0. Velocities are not
   along the line, so the state is not collinear-family; no two masses are equal, so it is in no
   mirror family. It is homographic.
6. **The certificate.** A = {q_a = z c_a, v_a = w c_a, rho_ab = s/|c_a - c_b|, s^2 |z|^2 = 1,
   s > 0, |w|^2/2 - lambda s = e0, Im(conj z w) = l0}. Polynomial equations with rational
   coefficients and one sign condition: semialgebraic. It is the homographic set of this CC on
   the fibre. It is forward invariant (items 2 and 3, J5), compact and inside Fl(225/226, 3)
   (item 4). Every equation holds exactly at the start (checked). So (A, 0) is a class-K
   certificate in exact mode.

So with d = 225/226 and S1 = 3 the task's "Hence" fails **if "asymmetric" only means "no symmetry"**
(it does not fail for "off the classical families", see the status note). **Other (d, S1).** For any rational
d, S1 with S1 > 3d, take z0 = S1/3 and w0 = i a with a rational, close to the circular speed
(lambda / z0)^(1/2). The apsis roots are z0 and a^2 z0^2 / (2 lambda - a^2 z0), which tends to
z0 > d as a tends to the circular speed; rational a are dense. (Hand; not in the program.) So the
counterexample is not tied to one regime, as long as S1/d > 3. This is for these masses, and it changes the fibre
(E0, L0) with (d, S1); on one fixed fibre only the homographic states of that fibre are available.

## 5. Theorem 1 (corrected C4, conditional on C3\*)

**Theorem 1.** Let L0 != 0, E0 < 0, (E0, L0) regular. Assume C3\* and J1 to J4, J7. If (A, T) is
a class-K certificate for x0, then A lies in the homographic set H. Hence phi_T(x0) and x0 are
homographic.

*Proof.*

* **Step A (fat part).** A' = cl int A is compact and forward invariant: phi_t maps int A to an
  open subset of A, so into int A, and closures follow. By J1, phi_t(A') = A' for all real t.
* **Step B (no fat part).** Suppose A' is not empty.
  * If its frontier dA' in M is empty, A' is open and closed: a union of components of M,
    compact and off collisions. J3 says no such component exists.
  * If dA' is not empty, take p in dA' and a small ball B around p. B meets int A' and M \ A'
    (else p would be interior, or p would not be in cl int A'). So B \ dA' is disconnected, and
    by J2 dim dA' = 5. dA' is invariant both ways (phi_t is a homeomorphism mapping A' onto A').
    By Step Z its Zariski closure has invariant irreducible components; dA' is covered by finitely
    many of them, so one, Z1, meets dA' in a set of dimension 5. dim Z1 = 5 <= 5, so C3\* applies:
    Z1 cut with M lies in Fam cut with M = H (section 2), of dimension 2. But it contains a
    5-dimensional set. Contradiction.
  * So A' is empty: A has empty interior in M.
* **Step C (thin part).** By J2, dim A <= 5. A is forward invariant, so by Step Z each irreducible
  component of its Zariski closure is invariant, of dimension <= 5. C3\* puts each component's
  part in M inside H. A is in M, so A lies in H.
* **Step D.** phi_T(x0) is in A, so it is homographic. H is invariant both ways (J7), so x0 is
  homographic. ("Entering after a certified time T" is the same as "being": leaf C5, Lemma 2.)
  QED.

No trichotomy and no robustness is needed: under C3\* the open mode and the exact mode end alike.

**Theorem 2 (converse; J5 only, no open input).** Every homographic state x0 with E0 < 0 and
L0 != 0 has a class-K certificate: the homographic set of its CC on its fibre, as in section 4,
item 6, with T = 0. Its floor and size bound are the apsis bounds times the least and largest
separation of the CC. If x0 is rational, the membership test is exact.

So under C3\*: **x0 (with L0 != 0) has a class-K certificate iff x0 is homographic.**

**Corollary 3 (rational starts).** A rational homographic state has rational positions
q_a = z c_a. A Lagrange state is an equilateral triangle, which has no rational vertices (J6:
the shoelace area A is rational, the squared side s^2 is rational, and A^2 = 3 s^4/16, so 3 would
be a rational square). So it is Euler, and the ratio x of its gaps is rational. Hence:

* the masses satisfy one of three linear relations, "the Euler quintic of that order has a
  positive rational root". This is a finite exact test (rational root theorem);
* for masses (1, 2, 3) the test fails for all three orders (checked; the quintics
  3x^5 + 7x^4 + 5x^3 - 11x^2 - 13x - 5 and its two siblings have no rational root);
* so, **under C3\***, for masses (1, 2, 3) **no rational start with L0 != 0 has a class-K
  certificate at all**, and D on the compact tail for those masses needs certificates outside K.

**Corollary 4 (the task's last sentence, corrected).** Let x0 be a rational start in R that is
not homographic. Under C3\*, x0 has no class-K certificate. So D for x0 on the compact tail needs
a certificate outside class K: one whose invariant set is not semialgebraic in (q, v, rho), for
example an analytic invariant torus through x0 (a posteriori KAM that passes exactly through a
rational point, leaf C5, section 5). The task's other branch, "int F_d not empty", does **not**
rescue class K: by Step B, under C3\* and J3, no compact invariant semialgebraic set with interior
lies in Fl, even if int R is not empty. (int R not empty would be a negative answer to Herman's
question for the slice, Proposition 7 of `s2-tail-sufficient-invariant`; the certificates it
would need are again non-semialgebraic.) This corrects the first attempt, which kept the robust
branch open as a way for class K to succeed.

## 6. A sharper reduction: what C4 needs exactly

Let **CK(d, S1)** be: every compact, forward-invariant, semialgebraic set in Fl(d, S1) lies in H.
Let **C4\*(d, S1)** be: every x0 with a class-K certificate for (d, S1) is homographic.

**Proposition 5.** C4\* and CK are equivalent (for every start, rational or not).

*Proof.* CK gives C4\* by Step D. If CK fails for a set A with a point y off H, then (A, 0)
certifies y (K3 in the abstract sense) and y is not homographic. QED.

Split CK into:

* **CK-fat:** no compact, invariant, semialgebraic set with non-empty interior lies in Fl.
* **CK-thin:** every compact, forward-invariant, semialgebraic set of dimension <= 5 in Fl lies in H.

**Proposition 6.** CK iff CK-fat and CK-thin (up to J1, J2).
*Proof.* (=>) H has dimension 2, so a set in H has no interior and CK-thin is a case of CK.
(<=) For A as in CK, A' = cl int A is compact and invariant (Step A, J1). CK-fat makes A' empty,
so dim A <= 5 (J2), and CK-thin applies. QED.

**Where each piece comes from.**

* CK-fat follows from C3\* + J3 (Step B). It also follows from **Herman for the slice**
  (int R(d, S1) empty), with no C3\*: a compact forward-invariant A in Fl lies in R, so int A is
  in int R. These are two independent routes. Neither is proved.
* CK-thin follows from C3\* (Step C). It needs C3\* only for subvarieties that are Zariski
  closures of compact forward-invariant sets in the floored region; non-compact invariant sets
  such as K_f of leaf C3 (where Moeckel's partially rigid problem lives) are not involved unless
  they carry such a compact set. So CK-thin is, as far as I can see, **strictly weaker than C3\***.
  I do not claim it is easier.
* **The curve case of CK-thin.** A compact invariant semialgebraic set of dimension 1 in Fl with
  no equilibria is a finite union of periodic orbits (each orbit is open in the curve, and the
  finitely many singular points would be equilibria). So CK-thin contains:
  *every periodic orbit of the planar three-body problem with E0 < 0, L0 != 0, gaps bounded below,
  whose phase curve is semialgebraic in (q, v, rho), is homographic.* I found no result on this
  in either direction. I did not search beyond the leaves; I claim nothing about its status.

**Target for any method that succeeds inside K.** A class-K certificate of a non-homographic start
(for any (d, S1)) is a counterexample to CK, hence (Proposition 6) either a compact invariant
semialgebraic set with interior in Fl, whose frontier gives an invariant algebraic hypersurface
of M (leaf C2, Theorem A), or a compact thin semialgebraic trap off H, whose Zariski closure is
a new invariant subvariety of M. Either would refute C3\*. Such a method would therefore make a
discovery about the three-body flow, not a computation.

## 7. L0 = 0

For L0 = 0, Steps A to C give A in Fam with L = 0, and leaf C1, Theorem 2 (read) shows that the
classical families carry no compact forward-invariant set in Fl when L0 = 0 (homographic motions
are homothetic and collide; the collinear and mirror families fall in). So under C3\* + J3, for
L0 = 0 **no start has a class-K certificate**. Not in the program; it rests on C1's Theorem 2.

## 8. What is shown and what is not

| Piece | Status |
| --- | --- |
| "Asymmetric" read as "no symmetry" is false | exact example (section 4), up to J5; not a refutation if "asymmetric" means off the families |
| For L0 != 0, Fam on M = homographic | proved: spin check, half-turn check, hand count of symmetries |
| Theorem 2: homographic, bound, spinning starts have class-K certificates | proved up to J5 |
| Theorem 1: class-K certificate forces homographic | **conditional on C3\***, J1 to J4, J7 |
| Corollary 3: masses (1, 2, 3) have no rational certified start with L0 != 0 | conditional on C3\*; the arithmetic is exact |
| Proposition 5, 6 (C4\* iff CK iff CK-fat and CK-thin) | proved by hand, up to J1, J2 |
| C3\*, CK-fat, CK-thin | **open** |

The task's "Hence no asymmetric rational start in F_d has a class-K certificate" should read:
**"Hence, under C3\*, no non-homographic start (rational or not) has a class-K certificate; for
L0 != 0 the rational homographic starts are Euler with a rational ratio, and for many rational
masses there are none."**

## 9. Sub-lemmas (program names)

Exact checks (all pass):

1. `the_euler_quintic_is_the_collinear_central_configuration_condition`
2. `masses_19_38_230_make_0_1_3_a_central_configuration`
3. `a_scaled_and_turned_central_configuration_feels_the_kepler_force`
4. `kepler_energy_and_spin_are_kept_whatever_the_value_of_s` (sample points; the identity is by hand)
5. `the_example_start_is_bound_spinning_floored_and_bounded`
6. `the_example_start_has_no_symmetry_and_is_off_the_mirror_families`
7. `the_certificate_equations_hold_exactly_at_the_start`
8. `masses_1_2_3_have_no_rational_euler_configuration`
9. `a_reflection_flips_spin_so_mirror_and_collinear_sets_carry_none`
10. `the_half_turn_with_swap_fixed_set_is_euler_homographic`

Named sorries (8): `J1_...` to `J7_...` (joins above) and
`C3_star_invariant_subvarieties_of_the_fibre_lie_in_the_classical_families` (open).

Resting on them (6): `no_fat_certificate_under_C3_star`,
`thin_certificates_lie_in_the_homographic_set_under_C3_star`,
`C4_corrected_a_class_K_certificate_forces_a_homographic_start`,
`every_bound_spinning_homographic_start_has_a_class_K_certificate` (J5 only),
`the_literal_wording_fails_an_asymmetric_rational_start_has_a_certificate` (J5 only),
`under_C3_star_masses_1_2_3_admit_no_certified_rational_start_with_spin`.

## 10. Checks run

```sh
uv run chemlean three_bodies/leaves/c5-s2tail-C4-class-K-certificates-force-a-classical-family.chem.py
uv run chemlean --sorries three_bodies/leaves/c5-s2tail-C4-class-K-certificates-force-a-classical-family.chem.py
```

The first reports "not finished (24 theorems; resting 14 on sorry)". The second lists the 8
sorries above. Not run: pytest, ruff, `--sorries` on `general_theorem.chem.py` (as instructed).
Nothing committed; no other file edited.
