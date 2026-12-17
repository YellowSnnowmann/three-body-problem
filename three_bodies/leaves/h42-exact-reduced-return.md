# h42-exact-reduced-return: the reduced return map is exact

Leaf of H42 in [LEAF_B.md](../../LEAF_B.md), kind textbook. It makes
precise [note 184](../notes/184-b-polar-band.md), section 4, first
paragraph. Program: [h42-exact-reduced-return.totum.py](h42-exact-reduced-return.totum.py).

**Verdict: proved, conditional on the joins below, with one correction.**
The statement holds. The "single small lift" of the re-rotation angle in
note 184 is the wrong hypothesis, and the earlier version of this leaf
kept it as a join (old J3: "the angle does not wind on the longitude
loop"). It is not needed. The angle has a canonical real lift: the
total angle that the slice vector turns about L along the orbit segment.
That lift is a smooth function on the section with no smallness at all.
It exists as soon as the slice vector g keeps a nonzero part
perpendicular to L along each orbit segment from x to its return. For
the slice of note 184 (the spin triangle) that condition is |c| < 1,
with c = k.m, which holds with a wide margin on the band. So

    Phi*theta - theta = d( W - |l| psi^ )

on the whole chart, with W the action along the segment and psi^ the
lifted re-rotation angle. Every loop has zero period. Section 6 shows
the condition on g cannot be dropped in general: an orbit segment that
passes through {g perpendicular part = 0} can give a period of
2 pi |l| per crossing.

The totum file checks every piece of algebra. The three textbook facts
that were named `sorry` (section 8) are checked since 2026-12-17, in
components, with the reading of section 9. The program lists no `sorry`.

## Joins by reading (no program checks these)

- **J1 (units, note 95 section 1).** The physical flow is the
  Hamiltonian flow of H = eps + rho B - Psi for the form
  omega = d(u.dq + rho V.dY). Read: the definitions of q, u, Y, V, rho,
  L, E in note 95. That rho = mu2/mu1 for the Jacobi masses is checked
  in totum. Constant time factors do not matter here.
- **J2 (note 183 section 1).** The averaging change of variables Psi is
  symplectic and commutes with simultaneous rotation. Quoted from note
  183 ("every generator is invariant under simultaneous rotation", time-one
  maps). Not rechecked. The earlier version also needed the generators to
  be single valued. Section 5 removes that need.
- **J4 (reduction).** L = l is fixed and nonzero. This is the hand join
  of the task. Then rotation about n = l/|l| acts freely on {L = l}: a
  point fixed by a nontrivial rotation has all four vectors on the axis,
  so L = 0.
- **J5 (return).** The return time tau is smooth on the chart U and the
  section is transverse. Used only to define Phi. Quoted from note 184
  section 3 ("The return time is a transverse root").
- **J6 (the slice stays defined, replaces old J3).** Along every orbit
  segment from x in U to its return, the slice vector g has a nonzero
  part perpendicular to L. For g = spin s this is |c| < 1 (totum
  checks |s x L|^2 = rho^2 (|s|^2 |h|^2 - (s.h)^2)). Note 183 section 2
  gives c = sigma p + p^2 v + O(p^3) on the band and a change of
  O(p^3) within one circuit. So |c| < 1/2 for small p. Quoted, not
  rechecked; only the crude bound |c| < 1 is used, and |s|, |h| > 0.
- **J7 (segments stay in the domain of Psi).** For section 5 only: the
  orbit segments of one circuit stay in the domain where the averaging
  map is defined. Quoted from note 184 section 3 (the slow variables move
  O(p^3) per circuit).
- **K1, K2, L1 to L4, H1 to H5 (since 2026-12-17).** How the three
  checked textbook facts are read: section 9.

## Sources

- Notes 95, 183 (section 2), 184 (sections 3 and 4): read in this worktree.
- Cartan's formula L_X = d i_X + i_X d and the lifting of paths in the
  circle: textbook facts, cited from memory, not looked up. Since
  2026-12-17 the cases used here are checked (section 9), so nothing
  rests on the citation.
- Poincare-Cartan integral invariant, Arnold, *Mathematical Methods of
  Classical Mechanics*, chapter 9: **not re-read**. Nothing rests on it.
  Section 2 proves the needed statement from Cartan's formula.
- Momentum maps and reduction (for example Marsden-Weinstein): **not
  read**. Nothing rests on it; section 1 builds the quotient by a slice.
- Herman's theorem: not touched here.

## 1. Setting

Phase space P is R^12 with alpha = u.dq + rho V.dY, omega = d alpha.
Hamilton's equations use i_X omega = -dH. So q' = dH/du, u' = -dH/dq,
Y' = (1/rho) dH/dV, V' = -(1/rho) dH/dY.

Rotations R_s about n = l/|l| act on all four vectors. They preserve
alpha (totum: `a_fixed_rotation_keeps_the_primitive`) and H. Their
generator is J = n.L with L = q x u + rho Y x V. Its field X_J moves
each vector v to n x v, and

    alpha(X_J) = u.(n x q) + rho V.(n x Y) = J

(totum: `rotation_generator_pairs_to_angular_momentum`). On the level
L = l this is |l|.

**The slice.** Let g : P -> R^3 be smooth and equivariant,
g(Rx) = R g(x). Let D = {g - (g.n) n != 0}, an open rotation-invariant
set. On D let theta_g be the angle of that perpendicular part about n,
a smooth map to R/2piZ, with theta_g(R_s x) = theta_g(x) + s. Its
differential d theta_g is a smooth closed one-form on D. Put

    N = { L = l } intersect D intersect { theta_g = 0 }.

Each rotation orbit in {L = l} intersect D meets N exactly once (J4).
So N is a chart of the quotient. For note 184, g is the inner spin s:
"hold g fixed in space perpendicular to L" fixes the azimuth of the
spin triangle. Any equivariant g works below, if J6 holds for it.

**The section.** Let sigma be a rotation-invariant smooth function and

    S = N intersect { H = E } intersect { sigma = 0 }.

Let U in S be open and tau : U -> (0, infinity) smooth (J5), with
sigma(phi^tau(x) x) = 0, where phi^t is the flow of X_H. Write
Phi~(x) = phi^tau(x)(x). Then Phi~(x) lies in {L = l, H = E,
sigma = 0}. Its rotation orbit meets S once, at

    Phi(x) = R_{-theta_g(Phi~ x)} Phi~(x).

This is the first return map of the quotient flow: the flow commutes
with rotation, so it descends, and a point of the quotient is the same
as its representative on N. The primitive of the task is theta = alpha
restricted to U.

## 2. Claim A: the variable-time return

**Claim A.** On U,

    Phi~*alpha - alpha = dW,    W(x) = integral_0^tau(x) alpha(X_H)(phi^r x) dr.

W is the integral of u.dq + rho V.dY along the orbit segment. It is a
smooth single-valued function.

*Proof.* Cartan's formula gives

    d/ds (phi^s)* alpha = (phi^s)* ( i_X d alpha + d(alpha(X)) )
                        = (phi^s)* d( alpha(X) - H ).

The H term is (phi^s)* dH = d(H o phi^s) = dH, which is zero on U since
U lies in {H = E}. Integrating, (phi^s)* alpha - alpha = d_x a(x, s) on
U, with a(x, s) = integral_0^s alpha(X)(phi^r x) dr, d_x at fixed s.

Now set s = tau(x). By the chain rule for (x, s) -> phi^s(x),

    Phi~*alpha = [(phi^s)* alpha]_{s = tau} + alpha(X)(Phi~ x) d tau.

Also d[a(x, tau(x))] = d_x a + (da/ds) d tau, and da/ds at s = tau is
alpha(X)(Phi~ x). So Phi~*alpha - alpha = d_x a + alpha(X)(Phi~ x) d tau
= d[a(x, tau(x))] = dW. QED

The component algebra is `variable_time_chain_rule_leaves_an_exact_term`.

*Remark.* The Poincare-Cartan form alpha - H dt integrated over the same
segment gives W - E tau, which differs from W by an exact term. So this
is the Poincare-Cartan invariance on the level H = E, with the energy
endpoint term written out. Note 184 says "changes its integral around a
loop by zero". That is right for loops. The pointwise statement is dW,
not zero.

## 3. The lifted re-rotation angle

On D, put f = d theta_g(X_H), a smooth real function: the rate at which
the slice vector turns about n along the flow. Define

    psi^(x) = integral_0^tau(x) f(phi^r x) dr,    x in U.

It is defined when the segment {phi^r x : 0 <= r <= tau(x)} lies in D
(J6). It is smooth on U, since f, the flow and tau are smooth.

**Claim C.** psi^(x) = theta_g(Phi~ x) modulo 2 pi.

*Proof.* r -> theta_g(phi^r x) is a continuous path in the circle,
starting at 0 because x is on N. Its derivative is f(phi^r x). So
r -> integral_0^r f is its continuous real lift starting at 0, and at
r = tau the lift reduces mod 2 pi to theta_g(Phi~ x). QED

So Phi(x) = R_{-psi^(x)} Phi~(x), with psi^ a real smooth function.
There is no choice and no smallness. psi^ may be large; for g = s it is
the azimuth that the spin triangle turns about L in one circuit.

## 4. The theorem

**Claim B.** Let s : U -> R be smooth and G(x) = R_{s(x)} Phi~(x). Then

    G*alpha = Phi~*alpha + |l| ds.

*Proof.* The derivative of G along v is R_s (dPhi~ v) + X_J(G x) ds(v).
alpha of the first term at G x is alpha(dPhi~ v) at Phi~ x, because
rotation preserves alpha. alpha of the second is J(G x) ds(v) = |l| ds(v),
since J is conserved by the flow and by rotation, and J = |l| on U. QED

The component algebra is `rotating_a_point_keeps_the_primitive`,
`a_fixed_rotation_keeps_the_primitive` and
`rotation_back_subtracts_spin_times_the_lifted_angle`.

**Theorem (exact reduced return).** Under J1, J4, J5, J6, on U:

    Phi*theta - theta = dF,    F = W - |l| psi^.

So for every closed loop gamma in U, the integral of theta over
Phi(gamma) equals the integral over gamma.

*Proof.* Take s = -psi^ in Claim B: Phi*alpha = Phi~*alpha - |l| d psi^.
Subtract alpha and use Claim A. F is a single-valued smooth function, so
its differential has zero integral on every loop. QED

This is the statement of the task, read correctly: "add |L| times the
differential of the re-rotation angle" means: F carries -|l| times the
lifted angle psi^. The lift is the integral along the orbit, not a
"small" choice. In the wording of the task, the one-form theta restricted
to the band, and Phi is exact for it.

**What changes from the earlier version.** It said exactness holds if and
only if the circle-valued angle psi = theta_g o Phi~ has winding zero on
the longitude loop, and left that as join J3, with a sketch for g = s
using |psi| = O(p^4). Claim C shows psi always has the lift psi^ on U,
so its winding on any loop of U is zero. Equivalently: the map
(x, r) -> theta_g(phi^{r tau(x)} x), r in [0, 1], is a homotopy from the
constant 0 to psi. The earlier remark that "a different gauge g could
wind" is wrong as long as J6 holds for that g. The O(p^4) size of psi is
not needed.

## 5. The averaged chart

Note 184 works in the averaged variables (q', u', Y', V') of note 183,
with the primitive alpha' = u'.dq' + rho V'.dY'. Pulled back to P by the
averaging map Psi, this is a one-form Psi*alpha' on the domain V of Psi.

**There are two ways to see that the theorem holds for alpha'.**

*First way (verbatim).* By J2, Psi is symplectic and commutes with
rotation. Then L' = q' x u' + rho Y' x V' equals L o Psi^{-1}: both are
momentum maps for the same rotation action and the same form, so they
differ by a constant vector fixed by all rotations, which is zero. So in
the primed chart the rotation action, J, the slice and the section have
the same form, and alpha' is rotation-invariant with alpha'(X_J) = J.
The exact flow in that chart is the flow of H' = H o Psi^{-1} (averaged
part plus the remainder of note 183). Sections 1 to 4 use none of the
form of H. So the theorem holds in the primed chart with alpha'. The
slice g may be the averaged spin s'; it is equivariant because Psi is.

*Second way (any two primitives give the same periods).* Let
c = Psi*alpha' - alpha on V. It is closed, since Psi is symplectic.
The map Phi : U -> S is homotopic to the inclusion of U through

    h_r(x) = R_{-psi^_r(x)} phi^{r tau(x)}(x),  r in [0, 1],

with psi^_r the lift of section 3 at time r tau(x). Each h_r(x) lies in
{L = l} intersect D. If these homotopies stay in V (J7), then
Phi*c - c is exact on U: for a loop gamma, the integrals of c over
Phi(gamma) and gamma differ by the integral of dc over the swept
cylinder, which is zero. So exactness for alpha and for alpha' are the
same statement. This needs only that Psi is symplectic. It does not need
single-valued generators. So the earlier join on single-valued
generators is dropped.

h_r is not a curve in S (sigma and the slice
equation hold only at r = 0, 1), but c is defined on all of V, so this
does not matter.

*Area.* Note 184 also uses omega on the section. omega is the same in
both charts, as Psi is symplectic. The graph error enters only through
the position of the graph. That is H42's other leaf.

## 6. Why J6 cannot simply be dropped (a sketch)

Let Sigma = {L = l, g perpendicular part = 0}. For g = s this is
{s parallel to L}, which is {c = +-1}. It is a codimension-two set in
{L = l}, and theta_g winds once around it.

Suppose a segment family crosses Sigma. Fix a loop gamma in U and let C
be the cylinder swept by h_r(gamma) in the quotient. omega vanishes on
C: C is tangent to X_H and to {H = E}, and omega(X_H, w) = -dH(w) = 0
for w tangent to the level (totum:
`hamiltonian_field_is_null_on_the_energy_level`). If C avoids Sigma,
Stokes on C with the primitive alpha restricted to N gives zero period,
which is the theorem again. If C meets Sigma transversally at k points
with signs, cut small discs around them. Near Sigma a different slice
g' is smooth, and alpha on N differs from alpha on N' by -|l| d theta_g,
which integrates to +-2 pi on a small loop around Sigma. So the period
of Phi*theta - theta on gamma is 2 pi |l| times the signed count of
crossings, up to an overall sign I did not fix.

This is a sketch, not a proof, and it is not used. It shows that the
correct hypothesis is J6 (the swept region avoids Sigma), not smallness
of the angle, and that in principle a nonzero period is possible if J6
fails. On the band, |c| = O(p), so Sigma is far away. This suggests a
second proof, not carried out here: the reduced flow is Hamiltonian on the
quotient, the quotient form has the primitive alpha|N on the region
swept by the segments, and the swept cylinders carry no area.

## 7. What this leaf shows, and what stays open

Shown by hand, from J1, J4, J5, J6, using the three textbook facts of
section 8 (checked since 2026-12-17 in the cases used, section 9):

1. Claim A: Phi~*alpha - alpha = dW.
2. Claim C: the re-rotation angle has the real lift psi^, the integral
   of the turning rate of g along the segment.
3. Claim B and the Theorem: Phi*theta - theta = d(W - |l| psi^), so every
   loop has zero period.
4. Section 5: the same holds for the averaged primitive alpha', under J2
   (and J7 for the second way). Single-valued generators are not needed.

Not shown here (named):

- J6 is quoted from note 183 (|c| = O(p) on the band, O(p^3) change per
  circuit). Only |c| < 1 and |s|, |h| > 0 are used.
- J2, J5, J7 are quoted from notes 183 and 184.
- Section 6 is a sketch and is not used.

**What this changes in note 184, section 4.** The sentence "This angle
has a single small lift because the normals change little in one
circuit" should read: *this angle has the real lift psi^, the angle that
the spin triangle turns about L along the orbit, defined because the
spin never becomes parallel to L there (|c| < 1).* No smallness is used.
The sentence on variable-time flows is right for loops; the pointwise
identity is Phi~*alpha - alpha = dW. For the invariant graph M inside U,
every loop gamma in M has the same integral of theta over gamma and
over Phi(gamma), since M is a subset of U.

**Not claimed.** That the area density is nonzero, that the Stokes
contradiction then works, or that Herman's theorem applies. Those are
the other leaves of H42 and H43.

## 8. Checks run

    uv run totum three_bodies/leaves/h42-exact-reduced-return.totum.py
    uv run totum --sorries three_bodies/leaves/h42-exact-reduced-return.totum.py

Result before 2026-12-17: no false claim; "not finished (12 theorems;
resting 4 on sorry, 9 on assumptions)". The `--sorries` run listed three
gaps, all textbook facts that totum could not state as such (section 9
checks each in the case used):

1. `cartan_step`: Cartan's formula d/ds (phi^s)*alpha =
   (phi^s)*(i_X d alpha + d(alpha(X))) for a smooth flow.
2. `lifted_angle_lands_on_the_slice`: a continuous path in the circle
   has a unique continuous real lift from a given start.
3. `averaged_primitive_gives_the_same_periods`: for a closed form c on a
   domain holding a homotopy from the inclusion to Phi, Phi*c - c is
   exact (homotopy invariance of de Rham periods).

The fourth theorem resting on sorry, `reduced_return_is_exact`, rests on
items 1 and 2 only. The algebra checked by totum: the rotation
generator pairs to J; a fixed rotation keeps alpha; the rotating pair
picks up J ds; omega(X_H, w) = -dH(w) with the weight rho; the
variable-time chain rule leaves exactly W_v; the rotation back subtracts
|l| times the lift; |s x L|^2 = rho^2 (|s|^2 |h|^2 - (s.h)^2); and
rho = mu2/mu1.

Not run: ruff, the full test suite, and `--sorries` on
`general_theorem.totum.py` (the task said not to run the first two, and
this leaf is not linked from it).

## 9. The three textbook facts, checked (2026-12-17)

Now (totum 0.6.0): "ok (17 theorems; resting 5 on the trig circle, 14 on
assumptions)". No `sorry` is listed. Each fact is written in components,
in the case this leaf uses, and is read as follows (joins by reading).

1. **Cartan's formula** (`cartan_formula_for_the_primitive_along_a_hamiltonian_flow`).
   For alpha = u.dq + rho V.dY on R^12 and the flow of X_H, the rate of
   alpha(w) = u.wq + rho V.wY, with w carried by the flow, is
   d alpha(X, w) + d(alpha(X))(w). All parts (the point, w, the first and
   second derivatives of H) are free unknowns, so it holds for every H,
   and in the primed chart of section 5. K1: ((phi^s)*alpha)(v) is alpha
   at phi^s(x) applied to w = D phi^s(x) v; the point moves by Hamilton's
   equations (J1) and w by the variational equation w' = DX w (mixed
   partials of the smooth flow commute), whose q and Y parts are D(H_u) w
   and D(H_V) w / rho. K2: (phi^s)*(i_X d alpha + d(alpha(X))) applied to
   v is that form at phi^s(x) applied to w, and d(alpha(X))(w) is the
   change of alpha(X) = u.H_u + V.H_V when the point moves at w.
2. **The lift** (`a_start_on_the_slice_stays_matched`, by `lift_angle`,
   totum's ADR 49; it rests on the trig circle). A point (gx, gz) that
   moves at any rate and stays off 0 keeps gx = e cos(turn),
   gz = e sin(turn) if it does so at the start, where turn moves at
   (gx gz' - gz gx')/(gx^2 + gz^2). L1: in a fixed frame of the plane
   across n = l/|l| (n is kept: J4), theta_g(y) is the angle a, mod 2 pi,
   with g_perp(y) = |g_perp(y)| (cos a, sin a). L2: along the segment
   (gx, gz) is C^1 and stays off 0 (J6). L3: f = d theta_g(X_H) is that
   rate, so turn = integral_0^r f, which is psi^ at r = tau. L4: x is on
   N, so the start match holds with turn = 0. So psi^ = theta_g(Phi~ x)
   mod 2 pi: Claim C. That the lift is unique is not used.
3. **Homotopy invariance** (`the_difference_of_the_two_primitives_is_closed`,
   `a_closed_form_changes_along_a_homotopy_by_a_differential`). First,
   d(Psi*alpha')(v, w) = omega'(DPsi v, DPsi w) and d alpha(v, w) =
   omega(v, w) for constant vectors v, w of R^12, so with J2 dc = 0 for
   c = Psi*alpha' - alpha. Second, for a closed one-form c on R^12
   (S_ij = d_j c_i symmetric), d/dr ((h_r)*c)(v) = d_v (c(dh_r/dr) at h_r).
   H1: h_r of section 5 is smooth in (r, x), h_0 = id, h_1 = Phi, and it
   stays in V (J7). H2: along r the point moves at a = dh_r/dr and
   w = D h_r v at b; along v the point moves at w and a at the same b
   (mixed partials commute); c changes at S a and S w (chain rule); c is
   closed exactly when S is symmetric. H3: integrating over 0 <= r <= 1
   (everything is smooth on [0, 1] x U, so d_v passes under the
   integral) gives Phi*c - c = dK, K = integral_0^1 c(dh_r/dr) dr. H4: for
   constant v, w, d beta(v, w) = v[beta(w)] - w[beta(v)]; for
   beta = Psi*alpha', the parts of DPsi w change along v at
   D^2 Psi(v, w), symmetric in v and w. H5: Phi*(Psi*alpha') -
   Psi*alpha' = (Phi*alpha - alpha) + (Phi*c - c) = d(F + K), and back.
