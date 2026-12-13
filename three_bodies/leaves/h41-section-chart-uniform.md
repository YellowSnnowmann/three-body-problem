# h41. The section chart and the return map, and what is uniform in d

Lemma `h41-section-chart-uniform`. It serves H41 of the [proof tree](../../LEAF_B.md)
and the first paragraph of [note 184](../notes/184-b-polar-band.md), section 3.
Checks: [h41-section-chart-uniform.chem.py](h41-section-chart-uniform.chem.py).

**Status: reduced. The statement as given is false in one clause.**
"All constants are uniform in d" fails for the physical return time.
Section 1 gives the corrected statement. The chart is uniform in d.
This version goes further than the first attempt:

* The force bounds (old S2) are now proved by hand, with explicit constants.
* The C^0 control of the whole return arc (old S5, all but its normal-form part)
  is proved by hand. So is transversality, with |Omega| <= C p^3 and C
  **independent of d**. The old bound was C p^3/d^2. It lost d^-2 because it took
  the largest R in the numerator and the smallest in the denominator.
* p0 depends on d in one place only. The outer orbit must stay closed over one
  arc, which needs p^4 <= c d.
* The C^8 comparison (old S4) is reduced. A comparison lemma for differentiated
  flows is proved by hand, and the derivative bookkeeping is written out. What is
  left is one named statement about the normal form, S4a. A family clause S6c
  goes with it.

## Sources, and joins made by reading

* [Note 95](../notes/95-b-forced-pair.md), sections 1 and 2 (lines 1 to 120). **Read.**
  I took the units, the definitions of q, Y, s, h, b, A, B, Psi, E, L and the exact
  identities 1/R = K(1+A.N)/H^2 and B = K^2(|A|^2-1)/(2H^2) from there. I rederived
  Newton's equations in these variables myself (section 3).
* [Note 183](../notes/183-b-polar-torque.md), sections 1 and 2. **Read.** Its normal form (1)
  is **not** rederived. Everything about the normal form goes into S4a.
* [Note 184](../notes/184-b-polar-band.md), sections 1 to 3 (lines 1 to 300). **Read.**
* [Note 185](../notes/185-b-shrinking-band.md), sections 3 and 4. **Read.** I used it only to
  check that d^(-3/2) period growth is already expected there (its (5)), and for the
  form of S4a.
* Notes [186](../notes/186-b-rational-returns.md) and [187](../notes/187-b-apsidal-reflection.md):
  **opening only.** Neither uses this lemma directly. Nothing here rests on them.
* [Note 52](../notes/52-b-averaging.md) and [note 89](../notes/89-b-binary-clock.md):
  **only quoted**, through notes 183 and 184. Nothing proved here rests on them.
* Kepler's laws, the area law, the mean of (1+e cos psi)^-2, the mean value inequality,
  Gronwall's inequality, the implicit function theorem. **Standard, not looked up.**
* Hartman, *Ordinary Differential Equations*, chapter V, for smooth dependence on initial data.
  **Quoted from memory, not read.** Section 6 gives its own proof of what is used.

Joins that no program checks:

* **J1.** Definitions of notes 95 and 183 (units, k, m, c, l, f, g, C, chi), as written.
* **J2.** The exact Kepler identities of note 95 section 2 and the area law.
* **J3.** The hand calculus of section 3: equations of motion, the mean value bound,
  the identity rho dB/dt = V . dPsi/dY, and the continuity argument. The chem file
  checks the algebra only.
* **J4.** The hand proof of the comparison lemma in section 6.
* **S4a** (named sorry). The normal form has a small remainder on the whole arc. See section 6.
* **S6c** (named sorry). The constants of S4a are the same over the family in (E, L).

## 1. The statement, corrected

The original asks for constants uniform in d, in |E+1/2| <= eta p^2 and in L, as p -> 0.

1. **Uniform in d is false** for the physical return time T. Section 5 shows
   p^3 T / (2 pi) = Omega_0(t) (1 + o(1)) with Omega_0(t) = K (rho/(2t))^(3/2).
   On the band 2d <= t <= 6d this is at least c d^(-3/2), and its k-th t-derivative is
   of size d^(-3/2-k). So p^3 T is not bounded independently of d, and neither are its
   C^8 norms. Note 185 (5) says the same: the twist is of size p^-3 d^(-3/2).
   Note 184 writes O_d throughout, so it agrees. Only the one-line H41 statement is wrong.
2. **Uniform in eta needs eta <= d.** By note 184 section 1,
   t = -rho B/p^2 + (E+1/2)/p^2 + O_d(p^2). If eta is fixed and d -> 0, the offset
   is wider than the band.
3. **"Admissible L"** is one parameter: p = rho sqrt(K)/|L|. The direction of L is gauged out.

**Corrected lemma.** Fix the masses, with alpha != beta. Fix d in (0, d0], with
24 d <= rho K, and take |E+1/2| <= d p^2. Constants written c, C, c_k, C_k depend only
on the masses and k, unless a d is shown.

* **(A) Chart.** On the band d <= t <= 6d, with z in a fixed ball, (lambda, t, z) is a
  smooth chart of the reduced section. It and its inverse have C^8 norms at most C.
* **(B) Return.** There is c_B such that for 0 < p <= c_B min(1, d^(1/4)), every point of
  the section in the band has a first return. The return is a transverse root. Its
  chi-time lies in [2 pi/(1 + C p^3), 2 pi/(1 - C p^3)]. Over the arc, s, k, m, c, the
  inner energy and the inner eccentricity vector move by at most C p^3, and rho B moves
  by at most C p^6.
* **(C) Physical return time.** p^3 T = 2 pi Omega_0(t) + Rem, with
  c_0 d^(-3/2) <= Omega_0 <= C_0 d^(-3/2). The crude bound p^3 T <= C d^-2 holds for
  every p in (B). The C^8 size of Rem is O_d(p) (via S4a).
* **(D) Map.** For each N there is n(N) such that, if S4a holds at order n, the exact return
  map and the normal-form return map differ in C^8 by at most C_N d^(-B_N) p^N.

If one wants every constant free of d, rescale t = d s and use the chi clock of (B).

## 2. (A), the chart

Units, as in note 95: floor one, G(m1+m2) = 1. alpha, beta are the inner mass fractions,
nu = alpha beta, gamma = m3/(m1+m2), K = 1+gamma, lambda = gamma/nu, rho = lambda/K.

**The slice is a global gauge.** Use the frame of note 183: k = s/|s|, m = h/H,
c = k.m, l = sqrt(1-c^2), f = (k - c m)/l, g = m x f.

* f is a unit vector with f.m = 0, and i = (m - c k)/l has i.k = 0
  (`the_frame_vectors_are_orthonormal_to_k`).
* g is perpendicular to m and f, and k lies in span(f, m), so g.k = 0
  (`g_lies_in_the_inner_plane`). So g lies in the inner plane, and (i, g) is an
  orthonormal basis of that plane.
* L = |s| k + rho H m lies in span(k, m). So g is perpendicular to L.
* Where l > 0, rotation about L moves g. So it acts freely, and {g = g0} is a smooth
  slice that meets each orbit once. The quotient by rotation about L is this slice.

Dimensions: 12 - 3 (L) - 1 (E) - 1 (rotation) - 1 (section theta = 0) = 6. This matches
(lambda, t, u1, u2, phi, v).

**C and H.** C = (|L|^2 - 1)/(2 rho H) - rho H/2. So

    dC/dH = -(|L|^2-1)/(2 rho H^2) - rho/2  <=  -rho/2    when |L| >= 1

(`dC_dH_is_negative_and_at_least_half_rho`). The inverse is explicit: H = (S - C)/rho with
S^2 = C^2 + |L|^2 - 1 (`H_is_the_inverse_of_C_in_closed_form`). Its slope in C lies in
[-2/rho, 0] (`the_slope_of_H_in_C_is_between_minus_two_over_rho_and_zero`). In v the
slope is p^2 times this. So H is a C^8 function of v, and the bounds get better as p -> 0.

Note 183 uses |s| = 1 in C, and the exact relation is
|L|^2 = |s|^2 + rho^2 H^2 + 2 rho |s| H c. So c and v differ by O(p) in v. That changes v
only by a smooth function of the other coordinates. (J1.)

**|A| from E.** At fixed H, -rho B = rho K (1-e^2) p^2/2 (1 + O(p)). The chart needs |A|
bounded away from 0. On the band e^2 = 1 - 2t/(rho K) >= 1/2, and 1 - e^2 >= 4d/(rho K),
when 24 d <= rho K (`the_band_keeps_the_outer_eccentricity_inside_zero_one`). So
e = sqrt(1 - 2t/(rho K)) and its t-derivatives are bounded uniformly in d, as the root's
argument stays in [1/2, 1]. Then (X, Y1) = |A| (cos phi, sin phi) is smooth.

**The inner longitude.** Use Poincare elements in the basis (i, g): kappa = e_in cos varpi,
eta = e_in sin varpi, with e_in = |b|. The eccentric longitude F solves

    lambda = F - kappa sin F + eta cos F.

* dlambda/dF = 1 - (kappa cos F + eta sin F) >= 1 - e_in
  (`kepler_derivative_is_at_least_one_minus_e`, from the Lagrange identity
  `the_lagrange_identity_for_the_eccentric_longitude`).
* So F(lambda, kappa, eta) is smooth for e_in < 1, including e_in = 0, where varpi is not
  defined. It is the fixed point of F = lambda + kappa sin F - eta cos F, a contraction
  with constant e_in. By induction its k-th derivative is a polynomial in (1-e_in)^-1 of
  degree at most 2k-1. For e_in <= 1/2 all are bounded by constants depending only on k.
  (Hand, standard.)

**(A) holds** with constants free of d, given that the chart variables are the normal-form
ones and that these are C^9-close to the physical ones. That closeness is in S4a.

## 3. The arc between two sections: force bounds and C^0 control

This section replaces the old joins S2 and S5 (C^0 part). Everything here is exact, with no
averaging and no normal form.

**Equations of motion.** Let q = r2 - r1, Y = r3 - (alpha r1 + beta r2), and G(x) = x/|x|^3.
Then r3 - r2 = Y - alpha q and r3 - r1 = Y + beta q. With Gm1 = alpha, Gm2 = beta, Gm3 = gamma:

    q'' = -q/r^3 + gamma P,        P = G(Y - alpha q) - G(Y + beta q),
    Y'' = -K [alpha G(Y + beta q) + beta G(Y - alpha q)].

Hence, with s = q x u and h = Y x V,

    s' = gamma q x P,       h' = -K nu q x P,       so rho h' = -s'.

For h' use Y x G(Y + beta q) = -beta q x G(Y + beta q) and Y x G(Y - alpha q) = alpha q x G(Y - alpha q).
This agrees with the conservation of L = s + rho h.

**The potential.** Psi = lambda [alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R] gives
dPsi/dq = gamma P and dPsi/dY = lambda [G(Y) - alpha G(Y + beta q) - beta G(Y - alpha q)].
From the equations above,

    eps' = u . dPsi/dq,       rho B' = V . dPsi/dY.

So E = eps + rho B - Psi is conserved, a check on the signs.

**Mean value bounds.** DG(x) v = (v - 3 (e.v) e)/|x|^3, e = x/|x|. Its norm is at most
2/|x|^3 (`the_tidal_gradient_has_operator_norm_at_most_two`). The segment from Y + beta q to
Y - alpha q has length r and stays at distance at least R - r from 0. With R >= 2r and
(R - r)^3 >= R^3/8 (`the_separation_cubed_is_at_least_an_eighth`):

    |P| <= 2 r/(R-r)^3 <= 16 r/R^3,   |s'| <= 16 gamma r^2/R^3,   |h'| <= 16 K nu r^2/R^3.

For dPsi/dY, expand at Y to second order. The first-order terms cancel, as
alpha beta - beta alpha = 0. The third derivative of 1/|x| has norm at most 24/|x|^4
(crude: 15 + 9). So

    |dPsi/dY| <= lambda nu r^2 12/(R-r)^4 <= 192 gamma r^2/R^4.

**The working set.** At a section point assume (H0):

    a in [9/10, 11/10],  |b| <= 1/10,  |c| <= 1/4,  -rho B >= d p^2,  p <= p1.

These follow in the band from note 184 section 1 (a = 1 + O(p^2), |b| <= C d p^2, c = O(p))
for small p. They are what H41 is handed, not what it must prove. Along the arc, call the
**enlarged set** (H1): a in [4/5, 6/5], |b| <= 1/5, |c| <= 1/2, B <= 0. On (H1):

* r lies in [a(1-|b|), a(1+|b|)], a subset of [1/2, 3/2]. Also |u|^2 = 2(eps + 1/r) <= 4,
  and |s|^2 = a(1-|b|^2) lies in [3/4, 6/5].
* rho H = |L - s| >= rho sqrt(K)/p - |s|. So H >= sqrt(K)/(2p) when p <= 5 rho sqrt(K)/11.
* B <= 0 gives |A| <= 1, so 1/R <= K(1+|A|)/H^2 <= 8 p^2 and 1/(R H) <= 16 p^3/sqrt(K)
  (`the_inverse_lengths_are_of_order_p`). Then R >= 1/(8p^2) >= 3 >= 2r for p <= 1/5.
* l >= sqrt(3)/2 >= 1/2.

**Transversality, uniform in d.** N = Y/R = x f + y g, as N is normal to m. The exact
identity dN/dt = (h x N)/R^2 and a short computation
(`the_section_angle_obeys_the_exact_rate_law`) give

    dtheta/dt = H/R^2 - g . df/dt,     so    dtheta/dchi = 1 - Omega,   Omega = (R^2/H) g . df/dt.

Next |df/dt| <= 6 (|k'| + |m'|) when |c| <= 1/2
(`the_frame_rate_is_at_most_six_times_the_direction_rates`), with |k'| <= |s'|/|s| and
|m'| <= |h'|/H. Put the pieces together
(`the_frame_angle_rate_is_of_order_p_cubed_uniformly_in_d`):

    |Omega| <= 6912 (gamma + K nu/sqrt(K)) p^3 / sqrt(K) =: C_Omega p^3.

The point is that Omega is a pointwise ratio. The factor R^2 from the clock meets R^-3
from the tide at the same instant, leaving 1/(R H). This is O(p^3) at pericentre and
smaller elsewhere. The first attempt bounded R^2 by its largest value and R^-3 by its
largest value separately, and so lost d^-2.

**Drift over one arc.** The chi-length of the arc is at most 4 pi when |Omega| <= 1/2.
Each of s, k, m, c, eps and b has a rate at most M/R^3, with M depending only on the masses:

* eps' = u . dPsi/dq gives |eps'| <= 16 gamma |u| r/R^3.
* b = u x s - q/r gives b' = gamma P x s + u x s', so |b'| <= gamma |P| (|s| + |u| r).
* k' and m' are bounded as above, and |c'| <= |k'| + |m'|.

And dt = (R^2/H) dchi, so the integral of R^-3 dt over the arc is the integral of dchi/(R H),
which is at most 4 pi 16 p^3/sqrt(K). Hence each moves by at most 32 pi M p^3/sqrt(K)
(`a_rate_of_order_R_to_minus_three_moves_by_order_p_cubed`). For the outer binding,
rho |B - B0| is at most the integral of |V| |dPsi/dY| dt. With |V| <= 4 sqrt(K) p
(`the_outer_speed_is_of_order_p`, from B <= 0) this gives

    rho |B - B0| <= 4 pi * 221184 gamma p^6 =: C_B p^6

(`the_outer_binding_moves_by_order_p_six_in_one_revolution`). The direct bound
|eps'| = O(R^-3) would give only p^3, which is too weak against the margin d p^2. The
identity rho B' = V . dPsi/dY, with one more power of R, is what makes it work.

**The continuity argument.** Let chi* be the supremum of the chi in [0, chi_1] up to which
(H1) holds and theta < 2 pi. On [0, chi*], each of a, |b|, c moves by at most C p^3, which
is less than the gap between (H0) and (H1) once p <= p2. And -rho B >= d p^2 - C_B p^6 >= d p^2/2
once 2 C_B p^4 <= d (`the_outer_orbit_stays_closed_over_the_arc`). So (H1) holds with
room to spare at chi*, and by continuity a little beyond. Hence (H1) holds until theta = 2 pi.

**Existence and transversality of the return.** On the arc -B >= d p^2/(2 rho) > 0. So
|A| < 1 and R <= K/(-B) <= 2 rho K/(d p^2), and dchi/dt = H/R^2 is bounded below. Thus chi
grows without bound in finite time. dtheta/dchi = 1 - Omega lies in [1 - C_Omega p^3, 1 + C_Omega p^3].
So theta reaches 2 pi at a unique chi_1 in [2 pi/(1 + C_Omega p^3), 2 pi/(1 - C_Omega p^3)]
(`the_chi_clock_return_is_two_pi_up_to_the_frame_rate`). It is a transverse root, since
dtheta/dchi >= 1/2. The flow is real analytic on the arc, as there is no collision
(r >= 1/2, R >= 2r). By the implicit function theorem chi_1 is a real analytic function
of the starting point.

**The smallness conditions.** p <= p1, p <= 1/5, p <= 5 rho sqrt(K)/11, C_Omega p^3 <= 1/2,
p <= p2, and 2 C_B p^4 <= d. All but the last depend only on the masses. So
p0 = c_B min(1, d^(1/4)). This proves (B).

**Why d^(1/4) is a feature of this route.** The d-dependence comes only from asking that
the orbit stay bound over one arc with the crude drift p^6 of rho B. Note 185 claims a much
smaller drift (exponentially small, its (6)) after normal form. With that, the condition
becomes vacuous. I do not use it.

## 4. What sections 2 and 3 settle

* Old **S2** (force bounds): proved, with |s'| <= 16 gamma r^2/R^3 and |h'| <= 16 K nu r^2/R^3.
  Only R >= 2r is needed, and that holds on the arc.
* Old **S5**, C^0 part: proved. The arc stays in (H1), with explicit drift.
  What remains of S5 is that the normal form's domain contains the arc. That is in S4a.
* Old **S6**, C^0 part: automatic. Every constant in sections 2 and 3 depends only on the
  masses and on (H0), which does not mention E or L beyond the band. The C^9 part is S6c.
* Transversality is d-uniform. The first attempt's p0 ~ d^(2/3) was an artefact.

## 5. (C), the physical return time

T is the integral from 0 to chi_1 of (R^2/H) dchi. In the Kepler limit

    T = (Q^2/H) * 2 pi/(1-e^2)^(3/2),

by the area law: the integral of dtheta/(1 + e cos theta)^2 over a circle is
2 pi/(1-e^2)^(3/2). Put Q = 1/p^2, H^2 = K/p^2 and 1 - e^2 = 2t/(rho K). The chem theorem
`the_return_time_in_physical_units_is_two_pi_omega_zero` checks the cleared identity. It
gives p^3 T/(2 pi) -> Omega_0(t) = K (rho/(2t))^(3/2), the formula of note 184 section 3.

**The d-dependence.** `the_physical_return_time_is_not_bounded_uniformly_in_d` shows
Omega_0^2 1728 d^3 >= K^2 rho^3 for t <= 6d. So Omega_0 >= K rho^(3/2) d^(-3/2)/sqrt(1728),
which tends to infinity as d -> 0. `the_t_derivative_grows_one_power_of_one_over_d_faster`
shows |Omega_0'| >= Omega_0/(4d). Each further t-derivative costs another factor of order 1/d.
So the C^8 norm of p^3 T on the band is of order d^(-3/2-8). This **refutes the uniform-in-d
clause**.

It is not a defect of the proof route. The outer ellipse has apocentre about p^-2/d, so its
period grows like d^(-3/2). The secular rates are per chi-revolution, which is why the angular
integrals in notes 183 and 184 stay uniform in d. Later estimates should be stated in that
clock.

**Crude C^0 bound, from section 3 alone.** R <= 2 rho K/(d p^2), H >= sqrt(K)/(2p) and
chi_1 <= 4 pi give T <= 4 pi (2 rho K)^2 (2p/sqrt(K))/(d^2 p^4). So p^3 T <= C d^-2 for every
p allowed in (B). The sharp size d^(-3/2) needs the limit above.

**Remainder.** p^3 T - 2 pi Omega_0(t) is small in C^8 only through S4a and section 6.

## 6. (D): the comparison lemma, and what S4a must give

**Set-up in the chi clock.** Use the phase variables (lambda, theta, t, z) and chi as time.
The normal-form field X (note 183 (1) with the remainder dropped) has:

* lambda' = omega(theta, t, z), free of lambda. It has size up to p^-3 d^-2, because
  R^2/H <= C p^-3 d^-2.
* theta' = 1 - Omega(theta, t, z), t' = 0, and z' = g(theta, t, z), all free of lambda.

The exact field is X + Z. The return maps are the first hits of theta = 2 pi.

**S4a (named sorry).** For every n there are C_n, B_n such that on a neighbourhood of the
arc, in (lambda, theta, t, z), ||Z||_{C^9} <= C_n d^(-B_n) p^n. The change of coordinates
to the physical variables is C^9-close to the identity, with errors that go to 0 with p,
and with the same kind of constants. Also ||X||_{C^10} <= C d^(-B) after the scaling below.
Note 183 section 1 asserts the first part for fixed d. Note 185 section 3 asserts the
d-dependence through t = 0 in another chart. I have not checked either.

**Scaling.** Put Lambda = mu lambda with mu = p^3 d^2. In (Lambda, theta, t, z) the field X has
C^10 norm at most C d^(-B'). The Lambda component is mu omega, and its t-derivatives cost
powers of 1/d only (note 185 section 4: W >= c d). The remainder Z has Lambda component
mu Z_lambda, and each Lambda-derivative is mu^-1 times a lambda-derivative. So
||Z~||_{C^k} <= mu^-k ||Z||_{C^k} for mu <= 1.

**Comparison lemma (hand, J4).** Let X and Y = X + Z be C^(k+1) and C^k fields on an open set U
in R^m. Let K0 be compact. Suppose both flows from K0 stay, for s in [0, S], in a compact set
K1 whose delta-neighbourhood lies in U, together with the segments joining them. Let
M = max over j <= k+1 of sup_K1 |D^j X|, and z_j = sup_K1 |D^j Z| for j <= k, with every z_j <= 1.
Then for j <= k,

    sup_K0 |D^j (psi_s - phi_s)| <= C_j(S, M) max_{i <= j} z_i.

Proof. For j = 0 put e = psi - phi. Then e' = X(psi) - X(phi) + Z(psi), so
|e'| <= M |e| + z_0, and Gronwall gives |e| <= z_0 S e^(MS). For j >= 1 differentiate the flow
equation j times in the initial point. By the chain rule (Faa di Bruno),

    (D^j phi)' = DX(phi) D^j phi + Sum Q_j(D^2X(phi), ..., D^jX(phi); D phi, ..., D^(j-1) phi),

where Q_j is a fixed polynomial, linear in the D^iX and of bounded degree in the lower
derivatives. The same holds for psi with X + Z in place of X. First, by induction on j and
Gronwall, |D^i phi| and |D^i psi| are at most C_i(S, M) for i <= k. Subtract the two equations.
E_j = D^j psi - D^j phi then satisfies

    E_j' = DX(phi) E_j + [DX(psi) - DX(phi)] D^j psi + (difference of the Q_j) + (terms with D^i Z(psi)).

The second term is at most M |e| C_j. The difference of the Q_j is at most a constant times
(max_{i<j} |E_i| + |e|), because each D^iX is M-Lipschitz on K1 for i <= k. The last term is at
most a constant times max_{i<=j} z_i. Gronwall and the induction hypothesis give the claim.
The return time is the root of theta(chi) = 2 pi, with dtheta/dchi >= 1/2 for both fields.
By the implicit function theorem and the chain rule, the difference of the return times
and of the return maps is bounded in C^k by C_k(S, M) max_{i<=k} z_i too. QED.

**Bookkeeping.** Apply the lemma in scaled variables with S = 4 pi, k = 8. The scaled return
maps differ in C^8 by at most C d^(-B'') mu^-8 p^n. Go back to lambda. The lambda component
is divided by mu, and each lambda-derivative gains a factor mu. So the unscaled C^8
difference is at most C d^(-B'') mu^-9 p^n = C d^(-B''-18) p^(n-27). Choose n = N + 27. This is
(D). It is the count "three powers per derivative" of note 184, made exact. The 27 is crude
but harmless, since n is free.

**What (D) gives for the original claim.** The normal-form return map is
(lambda, t, z) -> (lambda + omega_ret(t, z), t, Z(t, z)), with p^3 omega_ret = Omega_0(t)(1 + o(1))
in C^8 and with constants O_d. So the exact return time and map are C^8 with
"p^-3 times a bounded C^8 function", where bounded means bounded by C d^(-B). It does not
mean bounded uniformly in d. That is the corrected (C) and (D).

**S6c (named sorry).** The constants in S4a are the same for every (E, L) with
|E+1/2| <= d p^2. Note 183 builds its canonical change on phase space before E and L are fixed,
and the change is rotation equivariant. If that holds, S6c follows. This is a statement about
reading note 183, and I have not rederived it.

## 7. What later leaves should do

The graph transform, the area form and Herman's theorem (H42 and H43) should be stated in the chi
clock, or in s = t/d, or with explicit powers of 1/d. Note 184 writes O_d and takes p small
after d. That is consistent with this lemma. Note 185 section 4 rescales by j = t/d and
p^3 d^(3/2). That is also consistent. A downstream claim that uses "uniform in d" for the
physical twist would be wrong, by section 5.

## 8. Answer

* The statement as given is **false** in the clause "uniform in d", for the physical return time.
  Corrected statement in section 1.
* (A), the chart: shown by hand, with constants free of d, apart from S4a.
* (B), the return: **shown by hand**, with no normal form. Transversality has |Omega| <= C p^3
  and C free of d. p0 = c min(1, d^(1/4)), from closedness of the outer orbit only.
* The force bounds (old S2) and the C^0 control of the arc (old S5 without its normal-form part):
  **shown by hand**, with the algebra checked in chemlean.
* (C), the return time: main term and its d-growth shown. Crude bound p^3 T <= C d^-2 shown.
  The C^8 remainder rests on S4a.
* (D), the C^8 comparison: reduced to S4a by a hand comparison lemma and exact bookkeeping
  (n = N + 27).
* **Not proved.** It rests on two named sorries: **S4a** (the normal form's remainder is O(d^-B p^n)
  in C^9 on the whole arc, in the chi clock, with near-identity coordinate change) and **S6c**
  (the same constants over the family in E, L).
* No float run was used. The chem file checks algebra only. It proves no dynamics.

Run `uv run chemlean three_bodies/leaves/h41-section-chart-uniform.chem.py`. It prints
"not finished (25 theorems; resting 1 on sorry, 23 on assumptions)". Add `--sorries` to list
S4a and S6c.
