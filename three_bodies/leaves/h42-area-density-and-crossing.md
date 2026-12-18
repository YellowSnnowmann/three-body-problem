# h42-area-density-and-crossing: the area form is positive, so curves meet their images

Leaf of H42 in [LEAF_B.md](../../LEAF_B.md), kind reduction. It makes precise
[note 184](../notes/184-b-polar-band.md), section 4, second and third
paragraphs. Program:
[h42-area-density-and-crossing.totum.py](h42-area-density-and-crossing.totum.py).
It builds on [h42-exact-reduced-return](h42-exact-reduced-return.md), which
shows the return is exact on loops when one integer (J3) is zero.

**Review note: exponent bookkeeping in section 2 corrected (three powers of p^(-c) per omega_w term, so n and J at least 5c + 6 + m); J4's constraint list was incomplete (four of six named) and is not recoverable from notes 183/184, so the d_lambda W bound rests on J2 and J4 as read.**

**Verdict: proved, conditional on the named joins J1 to J7 below.** Every
step from those joins to the conclusion is shown by hand: the pairing, the
error bookkeeping, injectivity of the graph map, the Stokes step, and the
reduction from continuous to smooth curves. The statement as worded needs
three corrections (section 1). The joins are facts about the chart and the
graph that note 184 and 183 assert and this leaf does not re-derive.

## Joins by reading (no program checks these)

- **J1 (Darboux split, note 183 section 1).** On the band there are
  coordinates (I, l, w) of the averaged chart, w in R^10, regular on the
  band (Poincare elements: near circular inner orbit, inner spin not
  retrograde), with omega = dI ^ dl + omega_w, where omega_w depends on w only
  and its entries are bounded by p^(-c) for a fixed c. I is the averaged
  inner action, l = 2 pi lambda the inner mean longitude, and
  t = (I - 1)/p^2. Read: note 183 (1) and the inner Kepler field in note 52.
  I did not re-derive the form in Poincare variables. The integer c must not
  depend on the averaging order n or the graph order J (J7).
- **J2 (which functions see l).** L, the slice function theta_g (g the
  averaged inner spin direction) and the outer phase sigma depend on
  (I, w) and not on l. The averaged energy is
  H' = H_0(I, w) + R(I, l, w), with R and l-derivatives of R bounded by
  K p^n for any fixed n (note 183 (1)). Not rechecked.
- **J3 (exactness).** The return Phi is exact on loops of the working band U:
  the integral of theta over Phi(c) equals that over c. This is the theorem
  of [h42-exact-reduced-return](h42-exact-reduced-return.md) with its join J3
  (winding of the re-rotation angle is zero on the longitude loop). Used as
  a hypothesis.
- **J4 (the section is a graph over (l, I)).** Constraint functions F (six
  of them, since S has dimension 6 in a 12-dimensional P; the original text
  listed only four: the fixed angular momentum |L| - L_0, theta_g, sigma and
  H' - E. The other two are not named in notes 183 and 184 and are not
  recorded here; **checked in review: not recoverable from the notes**). The
  matrix d_w F, taken on the w-components that are not z (a 6 x 6 block),
  is invertible with inverse bounded by p^(-c), so S is the set
  w = W(t, lambda, z), z in R^4, and d_z W, d_t W are bounded by p^(-c). Read
  from note 184 section 3; not rechecked. Transversality of the energy
  condition is d(rho B) = rho dB with rho > 0.
- **J5 (the invariant graph).** M = { z = h(t, lambda) } is a C^5 graph with
  |d_lambda h| <= K p^J for any prescribed J (J large with the order), and
  |d_t h| <= p^(-c). Note 184 section 3: "its difference from z_* is
  O(p^J) in C^5". The graph is invariant under the extended map, which equals
  the true Phi where t is in the working band.
- **J6 (shear form).** In the chart (lambda, r) of note 184 section 4,
  r = lambda_+ - lambda - n - gamma_0, the map of M is
  f(lambda, r) = (lambda + gamma_0 + r mod 1, r + phi(lambda, r)) on
  |r| <= 2, with the C^1 norm of phi at most 1/4 and the C^0 norm at most
  1/4. The chart (lambda, t) -> (lambda, r) has dr/dt of one fixed sign and
  never zero, and |r| <= 2 lies inside the working band. Note 184 says
  "C^4 norm of phi tends to zero" and "derivative of the angular increment
  with respect to t is of order p^(-3) and has fixed sign". Not rechecked.
- **J7 (powers do not depend on the order).** The numbers c in J1 and J4 are
  fixed by the chart and the band. They do not grow with n (averaging order)
  or J (graph order). Note 184 says "all coordinate costs ... at worst fixed
  powers of p^-1". Same claim here; it is the "fixed inverse powers" of the
  task and is read, not shown.

## Sources

- Notes 183, 184, 95, 52: read in this worktree.
- [h42-exact-reduced-return](h42-exact-reduced-return.md): read.
- Herman's intersection property after Birkhoff, quoted in Lazzarini, Marco
  and Sauzin, section 3.6 (arXiv 1507.02050): **statement only quoted, not
  read here.** Nothing below rests on it. Section 1 proves the property
  that H43 needs for the map of the strip. Whether their theorem is stated
  for curves in a strip with images in a larger strip, as used here, is not
  checked (J8 in section 7).
- Stokes' theorem, Jordan-Schoenflies, simplicial approximation (general
  position), homology of the annulus: textbook, **used from memory, not
  re-read.**

## 1. The statement, corrected

The task wording is "for Phi every continuous essential Jordan curve in the
band meets its image". As worded it is ill-posed, and it needs three changes.

1. **Curves live on M, not on the section.** The section S has dimension 6. A
   curve and its image are one-dimensional. Nothing forces two curves in a
   6-manifold to meet, and area does not help there. The statement is about
   the two-dimensional invariant graph M, where an essential curve and its
   image are both curves on a surface.
2. **The images must stay in the strip.** The extended map is not exact
   outside the band. So the claim is for curves in the strip |r| <= 1 whose
   images lie in |r| < 2, inside the band. This is enough because no area
   statement outside is used (section 5).
3. **The map must be an embedding homotopic to the identity.** An embedding of
   an annulus into itself can be null-homotopic; its curves need not be
   essential. J6 gives homotopic to the identity (the first coordinate lifts
   to lambda + gamma_0 + r with a single-valued lift).

**Lemma (H42, corrected).** Assume J1 to J7. Then, for p small and any fixed
d:

- **(A) density.** On M restricted to the working band,
  omega|_M = 2 pi p^2 (1 + e) dt ^ dlambda with |e| <= p^m for any prescribed
  m, uniformly. In particular omega|_M is nowhere zero, with one fixed sign
  in (lambda, r).
- **(B) crossing.** Let f be the map of M and Sigma_a = T x (-a, a) in the
  chart (lambda, r) of J6. If gamma is a continuous Jordan curve in
  T x [-1, 1] that is not null-homologous, then gamma meets f(gamma).

Part (A) is section 3. Part (B) is sections 4 to 6.

## 2. The pairing, exactly

Let alpha = u.dq + rho V.dY, omega = d alpha. By J1,
omega = dI ^ dl + omega_w. The inner Kepler flow advances l at rate I^(-3)
and the Hamiltonian field of the Kepler energy -1/(2 I^2) is I^(-3) d/dl.
Let lambda = l/(2 pi). Then d/dlambda = 2 pi d/dl is 2 pi I^3 times that
field, as in note 184. The coordinate t has dI = p^2 dt.

**Pairing on the tangent frame of S.** By J4, S is the image of
(t, lambda, z) -> (I, l, w) = (1 + p^2 t, 2 pi lambda, W(t, lambda, z)). Its
coordinate vectors, in the (I, l, w) splitting, are

    e_t = (p^2, 0, d_t W),   e_l = (0, 2 pi, d_lambda W),   e_z = (0, 0, d_z W).

Then dI ^ dl (e_t, e_l) = p^2 * 2 pi - 0 * 0 = 2 pi p^2 (totum, first
theorem). Also dI ^ dl (e_z, e_l) = 0 and dI ^ dl (e_t, e_z) = 0 since e_z has
no I or l component. So

    omega(e_t, e_l) = 2 pi p^2 + omega_w(d_t W, d_lambda W),
    omega(e_z, e_l) = omega_w(d_z W, d_lambda W),
    omega(e_t, e_z) = omega_w(d_t W, d_z W),
    omega(e_z, e_z') = omega_w(d_z W, d_z' W).

By J2 the four constraint functions apart from H' do not see l, and the
l-derivative of H' - E is the l-derivative of R, which is O(p^n). Differentiate
the solution of F(I, l, W) = 0 in l:
d_lambda W = - 2 pi F_w^(-1) d_l F, and only the last entry of d_l F is not
zero. By J4 this gives |d_lambda W| <= K p^(n - c). By J1 and J4 the entries of
omega_w and the other derivatives of W are at most p^(-c). So

    |omega(e_t, e_l) - 2 pi p^2| <= K p^(n - 3c),
    |omega(e_z, e_l)| <= K p^(n - 3c),
    |omega(e_t, e_z)|, |omega(e_z, e_z')| <= K p^(-3c).

(Each is omega_w, at most p^(-c), applied to two vectors: p^(-c) times the two
sizes. An earlier draft counted only two factors of p^(-c); corrected in
review. Here "L" in the constraints is the fixed angular momentum, so d_l of
the constraints is zero except for H'.)

The first is the claim that d_t and d_lambda pair to exactly 2 pi p^2: with
the angle-free graph all the correction sits in the remainder.

**Pairing on the graph.** M is z = h(t, lambda). Its tangent vectors are
E_t = e_t + (d_t h) e_z and E_l = e_l + (d_lambda h) e_z. Bilinear expansion
with an antisymmetric form (totum, second theorem) gives

    omega(E_t, E_l) = omega(e_t, e_l) + (d_lambda h).omega(e_t, e_z)
                     + (d_t h).omega(e_z, e_l)
                     + sum_{ij} (d_t h)_i (d_lambda h)_j omega(e_zi, e_zj).

With J5: |d_lambda h| <= K p^J, |d_t h| <= p^(-c), the terms after the first
are bounded by K p^(J - 3c), K p^(n - 4c), K p^(J - 4c) in turn. Choose n and J
at least 5c + 6 + m (the orders in J1 and J5 are free, and c does not grow
with them by J7). Then

    omega(E_t, E_l) = 2 pi p^2 (1 + e),    |e| <= p^m.

This is (A) in (t, lambda). The result holds on the working band uniformly
since every bound in J1 to J5 is uniform there. Note what was not needed: the
angle-free graph z_*(t) of note 184 has d_t z_* of size p^(-c) at worst, and it
enters only through the term (d_t h) omega(e_z, e_l), which is tiny because
omega(e_z, e_l) is O(p^n): d_z does not move I or l, and the l-dependence of
the constraints is O(p^n). So the argument does not need to compute
z_*. It also does not need the density to be near 2 pi p^2; positivity
is the only property used in section 5.

**Change to (lambda, r).** By J6, dt ^ dlambda = (dt/dr) dr ^ dlambda off the
lambda direction, with dt/dr of one fixed sign and never 0. So in (lambda, r) the
density is nonzero and has one sign.

**Scalar check (totum).** An error of size at most a tenth of the main term
keeps main + err positive and below 11/10 of the main term (third theorem).
An error K p^4 or smaller, K at most 10, is at most p^2/10 of the main
term when p^2 <= 1/100 (fourth theorem; with m larger it is smaller still).

## 3. What the density gives and does not give

The area on M of a set B in the working band is the integral of omega, which is
of order p^2 times the (lambda, t) area. Only its **sign** enters the
crossing argument. So the exact value 2 pi p^2 is not needed for H42. It is
what the Birkhoff-Herman theorems need if they are applied with a quantitative
twist condition, which H43 should check separately: the twist is d(lambda_+)/dt
of order p^(-3) in lambda per unit t, against a density of order p^2.

## 4. The graph map is an embedding homotopic to the identity

Take J6: f(lambda, r) = (lambda + gamma_0 + r, r + phi) on T x [-2, 2], with
phi 1-periodic in lambda, |phi| <= 1/4, and Lipschitz constant e <= 1/4 for
the circle-and-line metric (J6 gives C^1 norm at most 1/4).

**Injective.** Let f(x) = f(y). Take the representative Dl in [-1/2, 1/2] of
lambda - lambda', and Dr = r - r'. Write m = |Dl|, n = |Dr|. The second
coordinates give n <= e (m + n). Totum, fifth theorem: 3n <= m and
m + n < 1. The first coordinates give Dl + Dr in Z. As |Dl + Dr| <= m + n < 1,
it is 0 (integer of size below one, a named sorry). So n = m, and the second
inequality gives n <= e * 2n <= n/2. So n = 0 (totum, sixth theorem), and
m = 0. Hence f is injective. Its derivative is [[1, 1], [phi_l, 1 + phi_r]],
determinant 1 + phi_r - phi_l >= 1/2, so f is a smooth embedding on the
strip.

**Images stay in the strip.** If |r| <= 3/2 then |r + phi| <= 7/4 < 2. So
f(T x [-3/2, 3/2]) lies in Sigma_2.

**Homotopic to the identity.** The first coordinate of f lifts to
lambda~ + gamma_0 + r, which is lambda~ plus a real-valued function. So the
degree of the first coordinate along any loop c is unchanged by f. Since
H_1(Sigma_2) = Z is read by that degree, f_* = id on H_1. For a loop c in
Sigma_{3/2}, the class of f(c) in H_1(Sigma_2) equals that of c.

## 5. The smooth case (Stokes)

**Claim.** Let gamma be a smooth simple closed curve in T x [-5/4, 5/4] with
nonzero class k in H_1(Sigma_2) = Z, and suppose f(gamma) is disjoint from
gamma. This is a contradiction.

*Proof.* Put delta = f(gamma), a smooth simple closed curve in Sigma_2 (section 4;
embedding), oriented as the image of gamma. By section 4 its class is k, also
nonzero. Both curves lie in Sigma_2, where omega|_M has one sign by (A).

*Step 1. They cobound an annulus.* Regard Sigma_2 inside the sphere minus
the two points N and S (the ends). The curve gamma is smooth and simple, so it
splits the sphere into two discs D_N and D_S (Jordan-Schoenflies, textbook).
Both contain a puncture: if D_N had none, gamma would bound a disc in Sigma_2
and have class 0. Now delta is connected and misses gamma, so it lies in one
disc; say D_N, the other case is the same with N and S swapped. Then delta splits the
sphere into discs E_N and E_S. The set D_S misses delta and contains S, so D_S
lies in E_S, and so does gamma. Let A be the closure of D_N intersected with
E_S. It is a compact surface with boundary gamma union delta and with no
puncture (N is in E_N and S is in D_S, not in D_N), so A lies in Sigma_2.
By Schoenflies it is an annulus. (Totum has no curves; this step is the
named sorry `essential_curves_that_do_not_meet_cobound_an_annulus`.)

*Step 2. Signs.* The boundary chain of A, with the orientation from the surface, is
eps_1 gamma + eps_2 delta with eps_i = +-1. It is null in H_1(Sigma_2) since A is
a chain in Sigma_2. So (eps_1 + eps_2) k = 0 and eps_2 = - eps_1, that is
the boundary is eps (gamma - delta).

*Step 3. Stokes.* With theta = alpha restricted to M, d theta = omega|_M.
So

    integral over A of omega  =  eps (integral over gamma of theta
                                       - integral over delta of theta).

By J3, applied to the loop gamma in the working band, the two integrals on
the right are equal: delta = f(gamma) = Phi(gamma) because gamma lies in the
band where the extended map is Phi, and Phi preserves the integral of theta
on loops. So the right side is zero.

*Step 4. Positivity.* By (A) the form omega|_M has a fixed sign and no zero
on A, and A has an open interior. So the integral over A is not zero.
Contradiction. QED

**What was and was not used.** The extension of the map outside the band is
not area preserving. It never enters: gamma is in the band, so
f(gamma) = Phi(gamma) is the genuine image, and the only integral compared
is over the two curves. The annulus A lies in Sigma_2, where omega|_M has a
sign by (A); it does not need f to preserve omega on A. Preserving the
integral of theta on loops of the band is all that is used, and it implies
f^* omega = omega there.

## 6. The continuous case

**Claim.** Let gamma be a continuous Jordan curve in T x [-1, 1] with
nonzero class k. If f(gamma) is disjoint from gamma, there is a smooth simple
closed curve gamma' in T x (-5/4, 5/4), of nonzero class, with f(gamma')
disjoint from gamma'.

*Proof.* Let eps = distance between the compact sets gamma and f(gamma) in
the flat metric of T x R; it is positive. The map f is uniformly continuous on
T x [-3/2, 3/2]. Choose eta < min(eps/3, 1/4) such that points within eta
have images within eps/3. Put V = the eta-neighbourhood of gamma. Then V lies
in T x (-5/4, 5/4) and f(V) lies in the eps/3 neighbourhood of f(gamma).

If gamma' lies in V, then gamma' is within eta of gamma and f(gamma') is within
eps/3 of f(gamma). So the distance between gamma' and f(gamma') is at least
eps - eta - eps/3 > 0: they are disjoint. It remains to find gamma'.

*Existence of gamma' in V.* The loop gamma lies in V and has class k.

1. **Polygon in general position.** Lift to the strip R x [-5/4, 5/4]. Cut gamma
   into pieces of diameter below eta/2, and join the cut points by straight
   segments. This gives a closed polygon P in V (each segment lies within eta/2
   of its end point), homotopic to gamma in V by the straight-line homotopy.
   Move the vertices a little, in V, so that P has finitely many
   self-crossings, all transversal double points not at a vertex. This
   keeps the homotopy class. So [P] = k.
2. **Split at crossings.** If P has a crossing, P(s) = P(s') with s < s', then
   P is the sum of the closed polygons P_1 = P on [s, s'] and P_2 = the rest. Then
   [P] = [P_1] + [P_2] in H_1. Each has fewer crossing pairs than P, because a
   crossing pair of P_1 is one of P and (s, s') is not one of its own pairs.
   Repeat. After finitely many splits P is a sum of simple closed polygons
   with total class k.
3. **A component is essential.** The classes add to k != 0, so at least one
   simple closed polygon Q has class not zero. It lies in V.
4. **Round the corners.** Q is simple, so non-adjacent edges are at a positive
   distance. Replace the neighbourhood of each corner, within a disc small enough
   to stay in V and to miss the other edges, by a smooth arc. This gives a smooth
   simple closed curve gamma' in V isotopic to Q, of the same class.

This is the "polygon in general position, essential simple component, round
corners" of note 184. The point the note leaves out is why a component is
essential: splitting adds classes. QED

**Conclusion of (B).** If gamma is a continuous Jordan curve in T x [-1, 1]
with nonzero class and f(gamma) misses gamma, the Claim in this section gives
a smooth essential gamma' with f(gamma') missing gamma'. Section 5 says that
is impossible. So gamma meets f(gamma). Note that gamma' is simple and
f(gamma') is simple because f is injective (section 4), which section 5 used.

## 7. What this leaf shows and what stays open

Shown by hand, in full, from J1 to J7:

1. (A): omega|_M = 2 pi p^2 (1 + O(p^m)) dt ^ dlambda for any prescribed m,
   uniformly on the working band. The two pieces the task named are done: the
   pairing is computed with the graph error o(p^2), and the coordinate costs
   are the fixed power p^(-c) of J1/J4/J7.
2. Section 4: the graph map is an embedding homotopic to the identity.
3. (B): every essential Jordan curve in the strip |r| <= 1 meets its
   image, for continuous curves, without using area preservation outside the
   band.

Not shown (named, not hidden):

- **J1 to J7** as listed. J7 is the one most worth a second look: if the power
  c depended on the averaging order, (A) would fail as stated. Note 184
  asserts it. This leaf does not check it.
- **J3** carries over from h42-exact-reduced-return: it is a hypothesis that
  the winding of the re-rotation angle along the longitude loop is 0.
- **J8 (Herman's theorem as stated).** (B) is the property "curves in a strip
  meet images in a bigger strip". The theorem in the cited reference may be
  stated for exact twist maps of the whole annulus. The step from (B) to
  that theorem's hypothesis is not checked here; it belongs to H43 together
  with the twist condition and the Diophantine property of gamma_0.
- Textbook topology used from memory: Jordan-Schoenflies, general
  position, Stokes. Named `sorry` in the totum file.

**What this changes in note 184.** The sentence "Thus every simple essential
curve of a smaller band must meet its image" should read: every essential
Jordan curve **on the invariant graph**, in the strip |r| <= 1, meets its
image, for the genuine return map, under the hypotheses above. The sentence
"all coordinate costs are fixed powers" is hypothesis J7.

**Not claimed.** That Herman's theorem applies (J8), that the graph exists
(H41), that exactness holds (J3, the other H42 leaf), or that twist and
Diophantine conditions hold (H43).

## 8. Checks run

    uv run totum three_bodies/leaves/h42-area-density-and-crossing.totum.py
    uv run totum --sorries three_bodies/leaves/h42-area-density-and-crossing.totum.py

The first reports no false claim. The second lists four gaps: an integer of
size below one is zero, the annulus between two disjoint essential curves,
Stokes with exactness, and the polygon reduction. All four are shown by hand
above; they are `sorry` because totum has no integers as a type, no curves
and no differential forms. Since 2026-12-17 the leaf
[h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md)
calls the last three for the same textbook steps of its own (its joins W1
and W2), so each of them stands for both leaves. Of the theorem at line 106,
h43 takes only the Stokes identity.
