# r2-g2-m1-planar-slow-reduction: planar slow reduction

Node M1 of `LEAF_B.md`, kind textbook. Status: **refuted as stated, and
replaced by a corrected statement that is proved up to named hand joins and
textbook `sorry`s**.

What is wrong with the statement as given:

- **F1.** The cross-section Sigma_S is 4-dimensional, not a 2-dimensional
  (G, g) annulus. The exact return map is a 4-dimensional symplectic map.
  A 2-dimensional map appears only for the normal form, at fixed L.
- **F2.** The hypothesis "u = I - E >= u_min > 0" cannot hold when S grows.
  A bound outer orbit has u <= C/S. The corrected hypothesis is on S R'^2.
- **F3.** The "return map" runs through the compact phase R < S, where the
  elimination of l is not available and L is not kept. Only the excursion
  map (outward crossing to inward crossing) is reduced.
- **F4.** "Exact area-preserving" is true of the truncated normal-form map,
  not of the true map. The true map has an error S^(-3(N+1)/2) at order N.
- **F5.** "Order S^-3" is true of the first generator. Each further step
  gains only S^(-3/2), the adiabatic ratio. This is the order count asked for.
- **F6.** G = sqrt(sigma) loses the sign of the spin, and (G, g) is singular
  at e = 0 and e = 1. The annulus needs e in [e_-, e_+] inside (0, 1) and
  the signed G.
- Part (b), reversibility, is **true** and proved exactly, for the excursion
  map. For the full return map it is a product of two involutions.

## Joins by reading and sources

- Read for this version: `LEAF_B.md`, `leaves/README.md`, sections 1 to 3 of
  `m1o-reentry-same-pair-gap-floor.md` (Jacobi equations, I' identity,
  Theorem A and its box, the average of the quadrupole), and
  `chemlean/docs/specs/language.md`.
- **Not read, only recalled:** Meyer-Marsden-Hall (reduction by symmetry),
  Arnold, Mathematical Methods of Classical Mechanics, ch. 8 (Poincare
  sections, normal forms, Delaunay variables). Nothing rests on them beyond
  the textbook facts named as `sorry` below. Each such fact is also proved
  in a few lines here where the proof is short.
- Neishtadt's exponentially small splitting is **recalled, not read**. It
  is used only to say that no exact 2-dimensional reduction should be
  expected (F4). Nothing is proved from it.
- HAND JOIN J-OC: the Lie-series order count with Cauchy estimates
  (section 6). Constants exist by compactness, not computed.
- HAND JOIN J-REV: the normal-form transformation commutes with the
  reversing symmetry (section 4).
- HAND JOIN J-RET: the normal form has one peak and returns (section 3).
- HAND JOIN J-RETRO: retrograde pairs by reflection (section 3).
- HAND JOIN J-SEC: the transport between the true section and the section
  of the new variables (section 5).
- The chem file checks algebra only: 16 theorems pass, 6 named `sorry`s
  (`--sorries` lists them: Meyer-Marsden, Poincare form, J-OC, J-REV, J-RET,
  J-RETRO).
- No float is used. No float run backs a claim.

## 1. Setting

Planar. G = 1. Masses m_i, m_j, m_k, with kap = m_i + m_j, mu = m_k,
M0 = kap + mu, alpha = m_j/kap, beta = m_i/kap, m_red = m_i m_j/kap,
mu_o = kap mu/M0. As in `m1o-reentry-same-pair-gap-floor`, q = x_j - x_i,
u = q', Y = x_k - centre of the pair, R = |Y|.

**Hamiltonian.** With p = m_red u and P = mu_o Y',

    H = |p|^2/(2 m_red) - m_red kap/r + |P|^2/(2 mu_o) - mu_o M0/R - m_red W2(q, Y),

where W2 = W - W(0, Y) is the tide of the md of `m1o-reentry` (section 1).
Checked in `jacobi_mass_algebra`: m_red/beta = m_j, m_red/alpha = m_i,
mu_o M0 = kap mu, so the monopole of -m_red W is exactly -mu_o M0/R and
Hamilton's equations give the Jacobi equations
q'' = -kap q/r^3 + grad_q W and Y'' = -M0 [beta g(Y + alpha q) + alpha g(Y - beta q)].
(HAND JOIN: the gradient step. It is the same computation as section 1 of
the m1o file.)

H is real analytic where the pair is bound (I < 0), 0 < e < 1 and
R > (1 + e) a/theta for some theta < 1.

J = m_red s_z + mu_o (Y x Y')_z and E = H are exact first integrals.

## 2. The cross-section, the box, and what is wrong with u >= u_min

**Dimension count** (`dimension_count_of_the_section`). The phase space is
8-dimensional. Fixing J and dividing by rotations removes 2. Fixing E removes
1. The section R = S removes 1. So Sigma_S is **4-dimensional**.
Coordinates on it are the Delaunay variables of the pair and the angle of the
eccentricity vector against Y: (L, l, G, g'). Here L = m_red sqrt(kap a),
G = m_red s_z, l is the mean anomaly, g' = arg A - arg Y. The outer body is
fixed by R = S, by E, and by J: its angular momentum is Theta = J - G, and
P_R^2 follows from E. So the statement "(G, g) annulus" is wrong in
dimension. This is **F1**.

**F2.** At R = S the energy reads

    E = m_red I + K_out - mu_o M0/S - m_red W2,   K_out >= 0.

So m_red I - E = mu_o M0/S - K_out + m_red W2 <= mu_o M0/S + |m_red W2|
(`pair_minus_total_energy_is_at_most_muo_M0_over_S_plus_tide`). The tide is
O(S^-3). Hence S (m_red I - E) is bounded as S grows, in any units. A bound
outer orbit that reaches R = S has outer energy -u with u <= C/S. The
hypothesis "u >= u_min > 0, S >= S_0" has **no members** for S large. This is
not a small slip: the box of the statement is empty uniformly in S (for one
fixed S a small u_min is allowed, but no u_min independent of S works). Also,
at fixed E the same identity forces m_red I = E + O(1/S), so on Sigma_S the
range of L is O(1/S) wide (the dimension count is unchanged). Omega ~ S^(3/2)
then still varies by ~S^(1/2) >> 2 pi over Sigma_S, so the resonance remark of
section 6 holds with this smaller range. (Added by review.)

**Corrected hypothesis (K).** Put c = S R'^2 at the crossing.

- Pair: I in [-I_+, -I_-] inside (-infinity, 0) and e in [e_-, e_+] inside
  (0, 1), and G > 0 (prograde). Retrograde pairs are the mirror image by the
  plane reflection (HAND JOIN J-RETRO).
- Outer: c in [c_-, c_+] with 0 < c_- <= c_+ < M0.
- J and E in a compact set, with the bound H_B on h of Theorem A.
- S >= S_0, where S_0 is the S_0(B) of Theorem A of the m1o file, enlarged
  if the constants below need it.

Consequences, all from section 3 of the m1o file. The peak obeys
1/M >= (1/S)(1 - c/(2 gamma)) >= (1/S)(1 - c/M0) with gamma >= M0/2
(`peak_and_trip_scale_when_s_times_rprime_squared_is_in_a_compact_interval`
checks the arithmetic), so M <= S M0/(M0 - c_+). The trip time obeys
t* <= pi M^(3/2)/sqrt(2 gamma) <= C_K S^(3/2). The crossing is transversal:
|R'| >= sqrt(c_-) S^(-1/2).

The lower bound c_- keeps R' off zero at the section. The upper bound c_+
keeps the peak at distance comparable to S. Without them the section is
tangent or the trip leaves every compact set.

**F6.** The pair state variables G = sqrt(sigma) (unsigned), g (unsigned
against which frame) lose information. With G = m_red s_z signed, (G, g')
are canonical coordinates on {e_- <= e <= e_+}: an annulus. At e = 0 the
angle g is undefined (the annulus becomes a disc in Poincare variables). At
e = 1, G = 0 and the pair collides. Both are outside the box.

## 3. The reduced phase space and the excursion map

**Reduction.** Use Delaunay (L, l, G, g) for the pair and polar
(R, P_R, Theta, phi) for the outer body. Put g' = g - phi and J = G + Theta.
Then (g', G) and (phi, J) are canonical pairs
(`reduction_by_rotation_is_canonical` checks all six brackets). Since phi
does not occur in H, J is cyclic. Fixing J and dropping phi gives the
6-dimensional reduced space with coordinates (L, l, G, g', R, P_R) and form

    omega = dL^dl + dG^dg' + dP_R^dR.                                  (1)

This is Meyer-Marsden reduction by SO(2), written out by hand for the plane
(the general theorem is the `sorry` `meyer_marsden_reduction_planar`). On
the section {R = S} the form (1) restricts to dL^dl + dG^dg', since dR = 0.
Call the two sections Sigma^+ (P_R > 0) and Sigma^- (P_R < 0).

**Excursion map.** P: Sigma^+ -> Sigma^-, the first return of the flow to
R = S. Theorem A of the m1o file shows R has exactly one critical point on
the trip, a maximum, so the return is on Sigma^-. The map is defined on the
box (K). It preserves J and E by construction.

**Lemma 3.1 (the section form is preserved).** P preserves omega restricted
to the sections, so dL^dl + dG^dg'.

*Proof.* On the energy level Sigma_E, the form omega_E = omega|Sigma_E has
the flow field X_H in its kernel (i_X omega = -dH = 0 there). The flow
preserves omega: L_X omega = d(i_X omega) = -ddH = 0. A map that transports
points along the flow from one transversal section to another preserves the
restriction of omega_E to the sections. QED (textbook, Arnold ch. 8,
recalled; the lemma above is the full proof. The `sorry`
`poincare_map_preserves_the_induced_form` stands for it.)

So the **exact** excursion map P is a symplectic map between two
4-dimensional sections. It is not a map of a 2-dimensional annulus, and L is
not exactly kept.

## 4. Part (b): exact reversibility

Let M = diag(1, -1) (reflection of the plane). Define

    rho (q, u, Y, Y') = (M q, -M u, M Y, -M Y').

**Lemma 4.1.** (i) H o rho = H, J o rho = J. (ii) rho maps solutions to
solutions: rho o phi_t = phi_{-t} o rho. (iii) rho maps R = S, R' > 0 to
R = S, R' < 0, and swaps Sigma^+ and Sigma^-. (iv) In the slow variables

    rho (L, l, G, g', R, P_R) = (L, -l, G, -g', R, -P_R),

and rho is anti-symplectic: rho* omega = -omega.

*Proof.* (i) H has squares of momenta, and distances only in the potential.
Both are invariant under M and under u -> -u. For the angular momentum the
cross product of M q and -M u is -det(M) q x u = q x u. So s is unchanged and
J is unchanged (this is why the reflection is needed: time reversal alone
flips s and J). (ii) is the usual reversibility of Newtonian equations
composed with an isometry. (iii) is clear: R is unchanged, R' changes sign.
(iv) I and s are unchanged, so L and G are. Computing in the plane,
A = u x s/kap - q/r with u x (s e_z) = s (u_y, -u_x). Then the A of the
image is M A. These facts are checked exactly on rational points in
`reversing_symmetry_fixes_J_energy_and_spin_and_reflects_the_eccentricity_vector`.
Since Y goes to M Y, arg A - arg Y goes to -(arg A - arg Y): g' -> -g'.
At pericentre q is parallel to A. The image has q' = M q parallel to
A' = M A, so it is again at pericentre (`pericentre_state_is_fixed_by_rho_so_mean_anomaly_changes_sign`).
By (ii) applied to the Kepler flow, l -> -l. Reading (1): each of dl, dg',
dP_R changes sign. QED

**Corollary 4.2.** rho P rho = P^-1 as maps Sigma^- -> Sigma^+. That is, P
is reversible. *Proof.* Let P(x) = y, so y = phi_T(x) is the first return.
Then phi_T(rho y) = rho phi_{-T}(y) = rho x by (ii), and the first return of
rho y is at the same T, because the times at which R = S along the orbit of
rho y are the negatives of those of the orbit of y. So P(rho y) = rho x, and
rho P rho y = x = P^-1 y. QED. This is exact, with no hypothesis beyond (K).

**Product of involutions (the return map).** Let C be the flow map from
Sigma^- to the next outward crossing Sigma^+ (through the compact phase,
node S2), where defined. The same proof gives rho C rho = C^-1. Then
F = C P satisfies: both rho P: Sigma^+ -> Sigma^+ and C rho: Sigma^+ -> Sigma^+
are involutions, and F = (C rho)(rho P). So F is **reversible** and
**symplectic**: it is a product of two anti-symplectic involutions.
This is the exact meaning of "reversible under (q, u, Y, Y') -> (q, -u, Y, -Y')
composed with orientation reversal". Part (b) holds as stated, with this
reading: the reversing map swaps the two sections, so for a map of one
section it is a product of two involutions and not a single one.

## 5. Part (a): the slow reduction, corrected

**The first-order effective Hamiltonian.** Average the tide over the Kepler
orbit of the pair. With the second moments of the Kepler ellipse
(`second_moments_of_a_kepler_orbit`: <x^2> = 1/2 + 2 e^2, <y^2> = (1 - e^2)/2,
<xy> = 0, with a = 1) the quadrupole part of W2 is
(mu/(2 R^3)) (3 (q.N)^2 - r^2), N = Y/R. Its mean is

    <W2quad> = (mu a^2/(2 R^3)) (1/2 - 3 e^2 + (15/2) e^2 cos^2 g'),

checked in `averaged_quadrupole_in_slow_variables`. Its mean over g' is
(mu a^2/(2 R^3)) (2 + 3 e^2)/4, the standard double-averaged coplanar
quadrupole. Here a = L^2/(m_red^2 kap) and e^2 = 1 - G^2/L^2. The first-order
reduced Hamiltonian, with L as a parameter, is

    K_1 = H_K(L) + P_R^2/(2 mu_o) + (J - G)^2/(2 mu_o R^2) - mu_o M0/R - m_red <W2>.    (2)

Here H_K(L) = -m_red^3 kap^2/(2 L^2) is the Kepler energy m_red I, with
I = -kap/(2a). The octupole average is O(R^-4) and does not vanish for
unequal masses. It lies in the remainder of (2) at order S^-4.

**Theorem R (corrected part (a)).** Assume (K) and fix N >= 1. There are
S_N and C_N, depending only on masses and the box, such that for S >= S_N:

1. **Normal form.** There is a symplectic map psi_N of the reduced space,
   defined on {R >= 3S/4} intersected with the box, with
   |psi_N - id| <= C_N S^-3, such that H o psi_N^-1 = H_K(L) + K_N + Rem_N
   with K_N independent of l, K_N = K_1 + O(S^-3 delta), and
   |Rem_N|_{C^1} <= C_N S^(-3 - 3N/2). Here delta = S^(-3/2).
2. **Reduced 2-dimensional maps.** For each value of L, the Hamiltonian
   H_K(L) + K_N has L exactly conserved and l cyclic. On the level
   {E = const} it is a 2 degree-of-freedom Hamiltonian in (G, g', R, P_R).
   Its Poincare map Phi_{N,L}: A^+ -> A^-, between the sections {R = S,
   P_R > 0} and {R = S, P_R < 0} in the new variables, is **exactly**
   area-preserving for dG^dg'. Each A^+- is an annulus {G in a compact
   interval} x T (e in [e_-, e_+]).
3. **Closeness to the true map.** Up to the transport of section 5 below,
   P = psi_N^-1 o (Phi_{N,L}, L, l -> l + Omega_N) o psi_N + O(S^(-3(N+1)/2)),
   in the sup norm and in C^1. In particular L varies along the true
   excursion by O(S^-3) (generator) and the pair
   (G, g) varies by O(S^(-3/2)), which are the drifts DI and De of
   Theorem A. Note g' = g - phi also carries the outer swept angle, which is
   O(S^(-1/2)) (section 8), so g' itself moves by more than g. At N = 1 the remainder displacement is S^-3.
4. **Symmetry.** psi_N commutes with rho. So Phi_{N,L} is exactly reversible:
   rho_2 Phi rho_2 = Phi^-1 with rho_2 (G, g') = (G, -g'), and the
   l-shift satisfies Omega_N o rho = Omega_N.

*What is NOT claimed.* The true P is not exactly a product of a 2D map and
a twist. The remainder is generally not zero. The reduction exists "to any
finite order" and no more: for the full flow the remainder is typically
exponentially small and not zero (Neishtadt, recalled not read). So the
statement "the maps are exact area-preserving maps of the reduced annulus"
is replaced by "the N-th order normal-form maps are exact, and the true maps
are within S^(-3(N+1)/2) of them".

**Proof of item 2.** L-conservation is the cyclicity of l (Noether). The
flow of a 2-degree-of-freedom Hamiltonian at fixed energy has Poincare maps
between transversal sections preserving the restricted form (Lemma 3.1).
The form on {R = const} is dG^dg'. The existence of the first return is
J-RET: the radial equation R'' <= -gamma/R^2 of Theorem A holds for the
normal form up to O(S^-4) relative change, so the single-peak argument
repeats. (HAND JOIN J-RET, not written out.)

**Proof of item 3: the section transport (J-SEC).** The section {R = S} of
the true system is not the section {R~ = S} of the new variables, since
psi_N moves R by at most C S^-3. Let Sigma~ = psi_N^-1 {R~ = S}. The flow
transports Sigma^+ to Sigma~^+ in time at most C S^-3/|R'| <= C S^(-5/2)
and preserves the restricted form (Lemma 3.1). Then psi_N is symplectic and
carries Sigma~ to {R~ = S}, preserving the restricted form. So the map
Sigma^+ -> A^+ x (L, l) is symplectic for the section forms, and (G, g')
stay coordinates of size S^-3 apart from those of the true section. This is
why the 2D annulus is the new-variable annulus, and not Sigma_S itself.

## 6. The S-uniform order count (the new content)

The aim is to show that the elimination of l exists to any order **with
constants independent of S**, and to say what the order is.

**Scales.** Let eps = S^-3 be the size of the tide m_red W2 and of its
gradient in the box. Let delta = S^(-3/2). On the trip R in [S, M] with
M <= C S, so |R'| <= C S^(-1/2), |R'/R| <= C delta. The inner frequency
n(L) = dH_K/dL is bounded above and **below** on the box (I in a compact
subset of (-infinity, 0)). The outer frequency is of order delta, much
smaller.

**One step.** Write H = H_K(L) + H_out + eps V. The generator chi_1 solves
n(L) d_l chi_1 = V - <V>_l. The solution exists and is eps in size, because
the only denominator is n(L), which is bounded below, and V is a trigonometric
series in l with analytic coefficients (Cauchy estimates give the
coefficients of the Fourier modes decaying geometrically in the strip).
The new terms are

- {eps V, chi_1}: size eps^2 = S^-6;
- {H_out, chi_1}: the outer Hamiltonian acts through R' d_R chi_1 and
  (J - G)/(mu_o R^2) d_{g'} chi_1. The first is eps (R'/R) = eps delta, and
  the second is eps S^-2, smaller than eps delta.

The l-dependent part of the new terms is then removed by chi_2, of size
eps delta (dividing by n again), and so on. **Each step multiplies the size
by delta = S^(-3/2), not by eps = S^-3.** (The self-brackets give the
smaller factor eps = delta^2 and are never the leading ones.)

So after N steps:

- the transformation is a product of Lie maps with generators
  eps, eps delta, ..., eps delta^(N-1), of sizes S^-3, S^(-9/2), ...; so
  |psi_N - id| <= C eps = C S^-3 (the "order S^-3" of the statement is
  right for the transformation, as a whole);
- the oscillatory remainder in the Hamiltonian is of size eps delta^N =
  S^(-3 - 3N/2).

The trip lasts T <= C S^(3/2) = C/delta. So its effect on a slow variable
is at most T eps delta^N = C eps delta^(N-1) = C S^(-3 - 3(N-1)/2) =
C S^(-3(N+1)/2). The exponent bookkeeping is
`exponents_of_the_lie_series_count`. At N = 0 this is S^(-3/2), the drift
of (G, g') in Theorem A. At N = 1 it is S^-3. The generator size S^-3 is the
size of the drift DI of I in Theorem A, which agrees: DI = O(S^-3) is the
difference between I and the conserved L~.

**Uniformity.** Cauchy estimates lose a factor of (1 + k)/(rho) per step for
a strip of width rho shared among N steps. For fixed N this is a constant.
The domain {R >= 3S/4} is where all of H, the generators and their
derivatives obey the bounds of (F), (W), (O), (E) of section 1 of the m1o
file with theta >= 1/4 (the m1o proofs used theta >= 1/2; the constants
change by powers of 2 only). For R > S the bounds improve like R^-3 and
R^-4, so the worst case is the section itself. All constants depend on the
box and the masses, not on S. This is HAND JOIN J-OC. The Cauchy estimate
and the geometric decay of the series are held as the `sorry`
`lie_series_order_count_with_cauchy_estimates`. I did not compute the constants.

**Why a map reduction would fail but the flow reduction does not.** The
true map, written in (L, l), rotates l by Omega ~ n T ~ S^(3/2), so
l -> l + Omega(L). Eliminating l from the **map** needs the
denominators e^(i k Omega) - 1 to be bounded away from 0. As L varies over a
compact set, Omega moves over an interval of length ~ S^(3/2) and passes
through all resonances 2 pi Z/k. So an elimination for the map is not
available. The elimination for the **flow** above has no small divisors:
its only denominator is k n(L) with k != 0. The flow reduction is the
correct one. The statement's phrase "the fast phase l is eliminated by a
symplectic change of variables of order S^-3" is correct only for the flow.

## 7. What is not reduced: the compact phase

F3 in detail. M1 asks for the same pair to come back. The third body goes
out to M, returns to R = S and then enters R < S. For h bounded (the box of
Theorem A) its outer pericentre is of order h^2/M0, which is O(1), so the
third body passes through the **compact phase**. There H is not a small
perturbation of H_K + H_out. The map C of section 4 changes L by an amount
that nobody has bounded. So:

- The excursion map P is reduced (Theorem R).
- The full return F = C P is **not** reduced. L is not kept by C, and C is not
  near the identity. The 2-dimensional annulus is not an invariant set of F.
  The claim "the return/launch maps considered in M1 are exact area-preserving
  maps of the reduced annulus" has no support for F.
- The regime where the outer orbit stays hierarchical all along (h^2 of order
  S, so a full outer Kepler ellipse) is a different regime. It is not the
  one of M1 launches, and Theorem A does not cover it (condition (b) of the
  m1o file fails when h^2 is of order S).

Consequence for the next leaves: twist and KAM arguments on a 2-dimensional
annulus are available for the **half-maps** Phi_{N,L} only. Invariant circles
of F would need C to be near an L-preserving map, which is the content of S2.
It is **not** proved here, and the abstract class A of
`m1o-no-summable-shortcut` is **not** replaced by a class where the signs of
d_n are coupled, except for the part of d_n produced by P. The sign
coupling by reversibility is in section 8.

## 8. The reduced map and its symmetries, for use by the next leaves

Hypotheses: (K). Fix N >= 1 and L.

**Data.** Annuli A^+ and A^- = {(G, g')}, with G in a compact interval and
g' mod 2 pi. Form dG^dg' on both.

**Reduced Hamiltonian.** By (2),
K_N = P_R^2/(2 mu_o) + (J - G)^2/(2 mu_o R^2) - mu_o M0/R
- m_red <W2>(L, G, g', R) + O(S^-3 delta) (up to a constant H_K(L)).

**Reduced map.** Phi_{N,L}: A^+ -> A^-, the Poincare map of K_N at energy
E - H_K(L), from {R = S, P_R > 0} to {R = S, P_R < 0}. Exactly area-
preserving. Exactly reversible: rho_2 Phi rho_2 = Phi^-1, where rho_2 (G, g')
= (G, -g') is an anti-symplectic involution carrying A^+ to A^-.

**Sizes** (hand estimates from the equations of (2); items (i) and (ii) are
not proved here, and no later leaf may rest on them without a proof):

1. (G, g') change along the trip by two sources. The *outer swept angle*
   Delta phi = integral of (J - G)/(mu_o R^2) dt = integral of h R^-2 dt,
   with h <= H_B. Over a trip of length S^(3/2) at R of order S this is
   O(S^-1/2). It shifts g' by -Delta phi and depends on G through
   J - G. This is the twist candidate, of size S^(-1/2).
2. The *secular quadrupole kick* in G is
   Delta G = -(15/4) m_red mu a^2 e^2 integral sin(2 g'(t)) R^-3 dt =
   O(S^(-3/2)), where g'(t) = g'_0 - (phi(t) - phi_0).

Because Delta phi is only O(S^-1/2), g'(t) stays within O(S^-1/2) of g'_0,
so Delta G is, to leading order, -(15/4) m_red mu a^2 e^2 sin(2 g'_0) L_R with
L_R = integral R^-3 dt = O(S^(-3/2)) (the same L as in Theorem A and Lemma L
of the m1o file, where it is shown to have exact order S^(-3/2)). In the
reduced map the (hand, not proved here) leading terms are

    G_1 = G_0 - k(G_0, L) sin(2 g'_0) S^(-3/2) + ...,
    g'_1 = g'_0 - Delta phi(G_0) + O(S^(-3/2)),

with k = (15/4) m_red mu a^2 e^2 S^(3/2) L_R, which is positive for
0 < e < 1 and bounded above and below on the box (by Lemma L and Theorem A
of the m1o file). So the map is a shift of g' by a function of G, of
size S^(-1/2), plus a kick in G of size S^(-3/2). The twist coefficient is the derivative of
Delta phi in G, which is of order S^-1/2. Its non-vanishing is NOT shown
here.

**Symmetry content.** Under rho_2 the leading kick -k sin(2 g'_0) is odd
in g'_0, as reversibility requires. It vanishes on g'_0 in {0, pi/2, pi,
3 pi/2}. Those sets are the fixed points of rho_2 (g' = 0, pi) and the
points of rho_2 with a half-turn (g' = pi/2, 3 pi/2). Where the next leaves
use "reversibility cancellation", this is the first-order place it enters.
That use is not proved here.

## 9. Corrected statement, in one place

Assume (K) and N >= 1. Then:

(a') the exact excursion map P: Sigma^+ -> Sigma^- is a symplectic map of
4-dimensional sections with form dL^dl + dG^dg'. For S >= S_N it is
S^(-3(N+1)/2) close, after a symplectic change of order S^-3 and a
section transport of order S^(-5/2) in time, to the map
(L, l, G, g') -> (L, l + Omega_N, Phi_{N,L}(G, g')), where each
Phi_{N,L} is exactly area-preserving. No claim is made for the return F.

(b') P is exactly reversible: rho P rho = P^-1. The same rho makes
F = C P a product of two involutions. The normal form and Phi_{N,L} are
exactly reversible too (J-REV).

(c) The statement's hypothesis "u >= u_min > 0" is replaced by
c_- <= S R'^2 <= c_+ < M0, with e in [e_-, e_+] in (0, 1) and G > 0.

## 10. What stays open

0. (Review.) In item 3 of Theorem R the l-shift Omega_N must be a function of
   (L, G, g') from the generating function of the time map, not of L alone,
   for the product map to be symplectic in 4 dimensions. Not worked out.

1. The Cauchy-estimate constants of J-OC are not computed.
2. J-REV, J-RET, J-SEC and J-RETRO are hand steps.
3. The compact phase map C. Nothing is said about how it moves L.
4. The twist coefficient of Phi_{N,L} and the size of k. Section 8 gives
   hand sizes only.
5. Exponentially small splitting between the stable and unstable sets
   (L is not exactly constant for the true flow). Not bounded.
6. The spatial problem is not covered.

## Not done here

Full tests, ruff, and `--sorries` on `general_theorem.chem.py` were not
run. No other file was edited.
