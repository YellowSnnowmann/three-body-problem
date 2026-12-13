# r2-g4-exactness-period-join: hypothesis (b) is the winding join J3, and it is a flux

Round 2 leaf. It serves
[h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md),
hypothesis (b) of [r2-g4-stokes-intersection](r2-g4-stokes-intersection.md). Kind: reduction.
Program: [r2-g4-exactness-period-join.chem.py](r2-g4-exactness-period-join.chem.py).

**Verdict: proved-conditional.** Every step is shown by hand or by the program, from the
joins below. The statement is true, with two corrections (section 7). In short:

1. For an area-preserving embedding F of the annulus, the number c(F) of the task is a
   *flux*: it is the same for every essential curve C, and it does not depend on the primitive.
2. For the orbit-space return map, c(F) = -2 pi |l| w, where w is the winding number of the
   re-rotation angle on a longitude loop. So (b) holds **iff** J3 of h42 holds (w = 0).
3. J3 is true when the slice vector keeps a nonzero part perpendicular to L along the orbit
   segments that start on one longitude loop C (this is J6 of h42). Then w = 0 by a
   homotopy, and c(F) = 0. If J6 fails, c(F) may be nonzero.
4. A nonzero flux really kills the intersection property: a toy map (section 6) shows this.
5. The old worry "(a) F*omega = omega may fail" does not arise. (a) holds for the return map
   with no condition on J6 (section 3).

Nothing here shows that J6 holds on the actual band. That is quoted from a sibling leaf
(see the joins). So the Herman step still rests on J6 and on the joins of h42.

## Joins made by reading, and sources

Status: **read** means I opened it in this worktree and followed it; **quoted** means I
repeat a claim of another file and nothing here checks it.

- **Theorem and Claims A, B, C of
  [h42-exact-reduced-return](h42-exact-reduced-return.md): read**, sections 1 to 5, with their
  proofs. Claims A and B are used in the form below (they are restated and their proofs
  are reproved in short in section 3, for the circle-valued angle, because the h42 text
  states Claim B only for a real-valued s). Its joins are inherited:
  - **J1** (units, Hamiltonian flow of H for omega = d(u.dq + rho V.dY), note 95 s1): quoted.
  - **J2** (the averaging map is symplectic and commutes with rotation, note 183 s1): quoted.
  - **J4** (L = l fixed, nonzero, so rotation acts freely on {L = l}): shown there.
  - **J5** (the return time tau is smooth on U and the section is transverse, note 184 s3): quoted.
  - **J6** (the slice vector has a nonzero perpendicular part along the segments): see below.
- **J6 as |c| < 1 along the segments.**
  [r2-g3-slice-not-parallel-to-L-along-segments](r2-g3-slice-not-parallel-to-L-along-segments.md):
  **read the head** (verdict, joins G1 to G5, J-chart), **not the proof body.** It gives
  |c| <= 1/2 along every segment from the band, resting on its own joins G1 to G5 (quoted from
  notes 183, 184, 89 (3); note 89 (3) unread). I take its conclusion as hypothesis **(C)**.
- **(B)** the closed strip |r| <= 3/2 of M lies in U, so F = Phi there (in the sense
  of [r2-g3-exact-return-on-graph-loops](r2-g3-exact-return-on-graph-loops.md), **read**).
  Quoted from there; it names (B) as a join by reading.
- **M is Phi-invariant and Phi|M in the chart (lambda, r) has the form of the lemma.** Note 184
  section 4, quoted. This leaf does not use the form of the first component of F.
- **Note 184 section 4, first paragraph: read** (the primitive u.dq + rho V.dY, the exactness
  sentence, and the "single small lift" sentence that h42 corrects).
- [r2-g4-stokes-intersection](r2-g4-stokes-intersection.md): **read**, in full. It states (b) and
  uses it in step 4.
- **Textbook, from memory, not looked up:** de Rham: a closed one-form has the same period
  on homologous loops; H_1 of the annulus is Z, detected by the winding number in lambda; the
  winding number of a map from a circle to a circle is a homotopy invariant; Stokes on a
  2-chain.
- **Herman 1983: not read.** The claim that a twist map with nonzero flux has no
  intersection property is proved here by the toy map of section 6, which needs no
  citation. Lazzarini-Marco-Sauzin 1507.02050 section 3.6: read through h43 only as a statement,
  and its norm condition (1 <= i+j <= 4, no zeroth order term) is **quoted** from
  [h43](h43-herman-hypotheses-and-separation.md). Nothing in sections 1 to 5 rests on either.
- No float run is used.

Checked by the program: the period algebra, the equivalence c = 0 iff w = 0, and the toy
map. Three theorems are `sorry`, named in section 8.

**Naming note (added in review).** "J3 of h42" in this leaf means the *old* J3 of h42, the
join "the re-rotation angle has no winding on the longitude loop". The current h42 no
longer lists it as a join: it replaced it by J6, which implies it (h42 Claim C; Claim 5
below is the same homotopy on one loop). So (b) iff old J3 iff w = 0, and J6 on one loop
suffices. Review found no other defect in sections 1 to 6; the toy map and the period
algebra were rechecked.

## 1. Setting and the statement

Let A = T x R, T = R/Z, and Omega' = T x [-3/2, 3/2], Omega = T x [-2, 2]. Let alpha be a
C^1 one-form on Omega, omega = d alpha, and F : Omega' -> Omega a C^1 embedding of the form
of the lemma, homotopic to a map that sends each circle {r = const} once around (this
holds: first component lambda + gamma + r). Let C, C' be simple closed C^1 curves in Omega'
with winding +1 in lambda, oriented by growing lambda. Put

    c(F; C) = integral over F(C) of alpha  -  integral over C of alpha
            = integral over C of beta,     beta = F*alpha - alpha.

(b) of r2-g4-stokes-intersection says c(F; C) = 0 for all such C.

## 2. c(F; C) does not depend on C, nor on alpha (needs only F*omega = omega)

**Claim 1.** If F*omega = omega on Omega' (hypothesis (a)), then beta is closed, and
c(F; C) = c(F; C') for all C, C' as above. Call it c(F).

*Proof.* d beta = F* d alpha - d alpha = F*omega - omega = 0. A closed form has the same
period on homologous loops. H_1 of the annulus Omega' is Z, and the class of a loop is its
winding number in lambda. Both C and C' wind +1, so they are homologous (the curves need not be
disjoint, since homology classes need no disjointness; this is the same as Stokes on the
annulus between them when they are disjoint, and a 2-chain argument otherwise). QED

**Claim 2.** c(F) does not depend on the primitive. If alpha' = alpha + kappa with kappa closed
on Omega, the change in c is the period of F*kappa - kappa on C. F is homotopic to an
embedding that sends C to a curve homologous to C (winding +1 again), so F_*[C] = [C] in H_1,
the period of F*kappa on C equals that of kappa on F(C), which equals that of kappa on C. The
change is 0. (`a_closed_one_form_added_to_the_primitive_does_not_change_the_flux`.)

**Meaning.** By Stokes on a 2-chain B with boundary F(C) - C, c(F) is the integral of omega
over B (the signed area swept from C to F(C)): the flux of the map across the annulus.

**Claim 3 (necessity).** If F has an invariant essential curve C = F(C) (as sets, winding
+1, same orientation), then c(F) = 0. Indeed the two integrals are over the same oriented
curve. So Herman's conclusion forces (b): (b) is not an artefact of the proof.

## 3. The defect form of the orbit-space return, with no condition on J6

Notation is that of h42, section 1: N = {L = l} intersect D intersect {theta_g = 0}, the slice
section S = N intersect {H = E} intersect {sigma = 0}, Phi~(x) = phi^{tau(x)}(x),
Phi(x) = R_{-psi(x)} Phi~(x) with psi(x) = theta_g(Phi~(x)) mod 2 pi, a **circle-valued**
function on U. theta = alpha restricted to S. For this we need Phi~(U) inside D (so that theta_g
is defined at the endpoint). This is part of the definition of Phi in h42 (join J5: Phi~(x) is
in the domain D of the slice), and I take it as such.

**Claim A (h42, reproved, only the flow).** On U, Phi~*alpha - alpha = dW, with
W(x) = integral over 0 <= r <= tau(x) of alpha(X_H)(phi^r x) dr, smooth single valued. This
uses H = E on U, Cartan's formula, and the chain rule. It does not use D.

**Claim B' (rotating back by a circle-valued angle).** Let s : U -> R/2 pi Z be smooth and
G(x) = R_{s(x)} Phi~(x). Then G*alpha = Phi~*alpha + |l| ds, where ds is the well-defined
closed one-form of s.

*Proof.* R_s depends on s mod 2 pi, and the formula of h42 Claim B is local: the derivative
of G along v is R_s (dPhi~ v) + X_J(G x) ds(v). Rotation keeps alpha, and alpha(X_J) = J = |l|
on U (h42 section 1). Both statements are local in x, and ds is a global one-form even if s is
only circle-valued. QED

Take s = -psi. Then

    Phi*theta - theta = dW - |l| d psi        on U.                          (1)

Here dpsi is closed (it is locally the differential of a real function) but need not be
exact. Hence:

**Claim 4.** On U (J1, J2, J4, J5 only):
(i) F*omega = omega, which is hypothesis (a). Apply d to (1): d(dW) = 0, d(dpsi) = 0.
(ii) For every loop C in U, with F = Phi restricted to M (chart), and |l| from J4,

    c(F; C) = integral over C of (Phi*theta - theta) = -|l| (integral over C of d psi)
            = -2 pi |l| w(C),       w(C) = winding number of psi o C : C -> R/2 pi Z.

The W term has period zero: W is a single valued function (`period_of_the_defect_is_minus_two_pi_l_times_the_winding`).
(iii) Since |l| > 0 (J4): c(F; C) = 0 iff w(C) = 0
(`flux_vanishes_exactly_when_the_winding_vanishes`), and w(C) >= 1 gives c(F; C) <= -2 pi |l| < 0
(`a_nonzero_winding_gives_a_nonzero_flux`). Signs depend on the orientation of C and on
the sign convention of the Hamilton equations; zero versus nonzero does not.

So (b) of the Stokes lemma, for the orbit-space return map, is **equivalent** to the winding
statement J3 of h42 (the re-rotation angle has no winding on a longitude loop). This is
the reduction asked for. It is an equivalence, not just an implication, and J6 is not
needed to state it. The h42 text said the same in words ("if and only if the
circle-valued angle has winding zero") before its correction.

## 4. When the winding is zero

**Claim 5.** Let C be a loop in U such that, for every x on C, the whole orbit segment
{phi^t x : 0 <= t <= tau(x)} lies in D (that is, the slice vector g keeps a nonzero
perpendicular part along it; J6 of h42 on C only). Then w(C) = 0, so c(F; C) = 0, so
c(F) = 0 and (b) holds for every C in Omega' whose class is the longitude (by Claim 1).

*Proof.* Define H(x, t) = theta_g(phi^{t tau(x)} x) in R/2 pi Z for x in C, 0 <= t <= 1. This is
continuous, since the flow and tau are smooth and the point stays in D. At t = 0 it equals
theta_g(x) = 0 (x is in N). At t = 1 it equals theta_g(Phi~ x) = psi(x). So psi o C is
homotopic as a map C -> circle to the constant 0, and a circle-to-circle map homotopic to a
constant has winding zero (homotopy invariance; `the_circle_valued_angle_has_zero_winding...`,
a `sorry`: textbook). QED

This is the argument of h42 Claim C, applied to one loop instead of the whole of U, and it
shows the reduction: only a **one-dimensional** family of orbit segments needs J6, namely
those from the loop C, not an open set of U. Because c(F) is the same for all C (Claim 1), one
loop with J6 is enough. The longitude loop of M itself serves, if its segments lie in D.

**On the actual orbit-space return map.** By hypothesis (C) (the slice bound |c| < 1/2
along all segments from the band, from the sibling leaf), the segments from any point of
the band lie in D, for g = s the spin. Then Claim 5 applies to every loop of the band,
and **c(F) = 0 on the band.** So (b) holds, **conditional on** J1, J2, J4, J5, (B) and (C).
The relation to the "most likely to fail" assessment: it does not fail through the winding
once (C) holds. The risk is carried by (C) and by J2, J5, which are quoted.

## 5. Where the flux can come from if J6 fails

If a segment from a point of C meets Sigma = {g perpendicular part = 0} (codimension 2 in
{L = l}, where theta_g winds once around it), the homotopy of Claim 5 is not defined, and w(C)
can be nonzero. By (1), c(F) = -2 pi |l| w is then a nonzero multiple of 2 pi |l|. Equivalent
form: c(F) = integral of omega_red over a 2-chain B of the **reduced** space S_Q with
boundary F(C) - C. B lies in S_Q (the quotient section), not in the chart N_g, which omits
Sigma. Two such chains differ by a 2-cycle of S_Q, and omega_red can have nonzero integral on
it. This is the "sphere around Sigma" and matches the sketch of section 6 of h42. It shows
c(F) can **depend on the slice g** when g is allowed to fail J6; that only
happens when the swept region meets Sigma. For g = s on the band it does not, by (C).

I do not give an example of the actual three-body flow with nonzero flux, and I do not
claim that one exists. This section only says how c can be nonzero in principle.

## 6. A nonzero flux kills the intersection property (toy map)

Let gamma be real, epsilon != 0 and 0 < |epsilon| <= 1/2, and

    F(lambda, r) = (lambda + gamma + r, r + epsilon),   alpha = r d lambda,   omega = dr ^ d lambda.

- F is a smooth embedding of the form of the lemma with phi = epsilon. All the derivatives
  of phi of order 1 to 4 are zero and |phi| <= 1/2, so any norm condition of the type
  "max over 1 <= i+j <= 4" of the derivatives of phi (as quoted in h43 for Herman) is satisfied
  by any smallness.
- Jacobian [[1, 1], [0, 1]] has determinant 1: F*omega = omega, (a) holds.
- For C = {r = r0}: F(C) = {r = r0 + epsilon}, disjoint from C. The integrals of alpha over C
  and F(C) are r0 and r0 + epsilon. So c(F) = epsilon != 0 (Claim 1 says the same for every
  C). (`a_shear_with_constant_shift_preserves_area_and_has_flux_epsilon`.)
- There is no invariant essential circle, and (b) fails. So F*omega = omega does
  **not** imply (b), and the Stokes step of r2-g4-stokes-intersection is the place where it matters.
  The lemma "(b) cannot be dropped" of that leaf (item 6) is made concrete here.

So whether a given return map has flux zero is a real condition.

## 7. Corrections to the task and to neighbouring leaves

1. **(a) is not a separate issue.** r2-g4-stokes-intersection says "(a), F*omega = omega, is not
   used". True for that lemma, and it is also true for the orbit-space return map unconditionally
   (Claim 4(i)). The only thing missing for the Herman step is (b), and (b) is a flux
   (Claim 4(ii)). The task's "F*omega = omega" in the statement of this leaf is needed only
   to make c independent of C (Claim 1); for the return map it holds.
2. **"c(F) = 0 iff J3 of h42"** is correct as an equivalence, with the proviso that
   J3 means "winding of psi on the longitude" and that the sign of omega and orientation do not
   matter. What it does not say is that the winding is zero: that needs J6 (Claim 5). The
   statement in the README that exactness (J3) is "likely to fail" is reduced to: (C), J2 and J5.
3. **Another small point.** The lemma of r2-g4-stokes-intersection takes alpha defined on |r| <= 2
   and C in |r| <= 3/2. The equality c(F) = 0 here needs C in U, so C in |r| <= 3/2 is
   covered by (B). I do not claim c(F) = 0 for the **extension** of F beyond the working band
   (it is not the return map; the extension of r2-g3-exact-return... says exactness
   there is not claimed).
4. **c(F) depends on the chart only through orientation.** Replacing the chart by an
   area-preserving diffeomorphism of the annulus homotopic to the identity does not change it.
   If the chart reverses lambda, c changes sign. Zero versus nonzero is invariant.

## 8. What is shown, and what is not

Shown by hand (from the joins of the head):

1. Claim 1, 2, 3: c is a flux, independent of C and of alpha, and necessary for Herman's
   conclusion.
2. Claim 4: Phi*theta - theta = dW - |l| d psi on U; so (a) holds, and c = -2 pi |l| w, so
   (b) iff w = 0 iff J3.
3. Claim 5: w = 0 if the segments from one loop stay in D; so c(F) = 0 on the band under (C).
4. The toy map: nonzero flux, no intersection.

Not shown:

- J1, J2, J4 (shown in h42), J5 (return smooth, transverse), (B), and (C): inherited joins.
  (C) comes from a leaf whose proof I did not read.
- Whether the actual three-body flow can fail J6 in some part of the band: not claimed.
- Claim 1 uses de Rham homology invariance of periods; Claim 5 uses homotopy invariance of the
  winding number. Both textbook.
- Herman's theorem is not touched. That the intersection property **implies** the hypotheses
  of Herman's theorem as quoted is another leaf.

## 9. Checks run

    uv run chemlean three_bodies/leaves/r2-g4-exactness-period-join.chem.py
    uv run chemlean --sorries three_bodies/leaves/r2-g4-exactness-period-join.chem.py

Result: no false claim; "not finished (8 theorems; resting 3 on sorry, 5 on assumptions)".
The three `sorry`, all textbook facts about forms and winding that chemlean cannot state:

1. `the_defect_form_is_closed_whenever_the_return_preserves_omega`: d^2 = 0 and naturality of d.
2. `a_closed_one_form_has_equal_periods_on_homologous_loops`: homology invariance and
   H_1(annulus) = Z.
3. `the_circle_valued_angle_has_zero_winding_when_the_segments_stay_in_the_slice_domain`:
   homotopy invariance of the winding number.

Checked: the period algebra c = -2 pi |l| w; the equivalence c = 0 iff w = 0 for |l| > 0;
w >= 1 gives c < 0; the period of F*kappa - kappa vanishes when F_* = id on H_1; the toy
map has determinant 1 and flux epsilon with F(C) disjoint from C.
Not run: ruff, the full test suite, `--sorries` on `general_theorem.chem.py` (this leaf is not
linked from it).
