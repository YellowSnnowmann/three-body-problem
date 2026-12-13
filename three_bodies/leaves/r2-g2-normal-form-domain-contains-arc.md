# R2 G2. What remains of S5: the normal-form domain contains the arc

Lemma `r2-g2-normal-form-domain-contains-arc`. Serves G2-H41chart (H41, H2).
Program: [r2-g2-normal-form-domain-contains-arc.chem.py](r2-g2-normal-form-domain-contains-arc.chem.py).
It checks the scalar steps only. `--sorries` lists five named sorries (N0, N1/N2, N3, Ch, H1).

**Status: proved-conditional.** Every step of the containment is shown by hand, given the
named inputs N0 to N3, Ch and H1 below. N0 is a demand on H21 that nothing in the repo
settles. Without N0 the statement has no content, so it is the main open join.
The statement of the task needs three corrections (section 1). One of them
(the Gronwall constant) also touches the bookkeeping of
[h41 section 6](h41-section-chart-uniform.md).

## Sources, and joins made by reading

* [h41-section-chart-uniform.md](h41-section-chart-uniform.md) sections 2, 3, 6. **Read.**
  I took from it: the arc facts (H0, H1, the continuity argument), the formulas R >= 1/(8p^2),
  H >= sqrt(K)/(2p), the outer drift rho |B - B0| <= C_B p^6, chi_1 <= 4 pi, and the shape of
  the normal-form field X (section 6). I did not redo its section 3.
* [h21-equivariant-normal-form.md](h21-equivariant-normal-form.md) sections 1, 3, 4. **Read.**
  Source of "Phi moves inner variables by O(p^6), scaled outer by O(p^7)", of the tube bounds
  and of the inverse. It states no domain in the variables (a, b, c, tau). That is N0.
* [note 184](../notes/184-b-polar-band.md) section 1. **Read.** For the band and for how t
  differs from the physical binding (section 1 below).
* Cauchy estimates for holomorphic maps, the contraction mapping theorem, Gronwall.
  **Standard, not looked up.**

Joins that no program checks:

* **H1.** The arc facts of h41 section 3, as above. Hand proved there, not here.
* **N0.** (Domain.) Phi_n is real analytic on the complex sigma-tube U_sigma(K) of the real
  set K of section 2, with sigma >= sigma_0 d^s, s a fixed number.
* **N1.** sup over U_sigma(K) of |Phi_n - id| <= eps := C p^6 d^(-a), in the scaled Cartesian
  coordinates xi = (q, u, Y', V') of h21 section 2, with p fixed for the family.
  (Needs J6 of h21, analyticity in p, for the L direction.)
* **N2.** The remainder field Z of the normal form is C^9 small on U_sigma(K):
  sup |Z|_{C^9} <= C_n(d) p^n. Z contains the clock mismatch. This is the original S4a.
* **N3.** The shape of the normal-form field in the chart zeta = (lambda, b), b = (theta, t, z):
  X = (omega(b), X_b(b)). It is free of lambda. |X_b|_{C^1} <= M_b(d), free of p.
  |d omega| <= M_o(d) p^(-3). Read from h41 section 6, not rederived.
* **Ch.** The chart zeta(xi) and its inverse are C^10 with constants free of p on the real
  neighbourhood of K. h41 (A) gives C^8 only.

## 1. The statement, corrected

Task statement: arc and segments stay in U_{sigma/2}, and the physical variables are C^9-close
to the normal-form variables with error C p^3 d^(-a'). Three corrections.

1. **The band.** The task and h41 (H0) say "t in [d, 6d]" and "-rho B >= d p^2" together,
   with |E+1/2| <= d p^2. Note 184 section 1 says -rho B/p^2 = t - (E+1/2)/p^2 + O_d(p^2).
   So t >= d only gives -rho B/p^2 >= 0, not >= d. The two agree if the band for t is
   [2d, 5d] (note 184 section 1 uses "traverses [2d, 5d]"). **Here the hypothesis is on the
   physical variable tau := -rho B/p^2 in [d, 6d] at the section point.** That is what
   h41 section 3 uses.
2. **The rate.** In scaled coordinates the error is C p^6 d^(-a), not p^3. The unscaled outer
   variables lose p^-2 (R = |Y'|/p^2) and the clock variable v = C/p loses p^-1. So every
   chart variable is within C p^5 d^(-a'), which is below C p^3 d^(-a').
3. **The Gronwall constant.** In h41 section 6 the comparison constant C_j(S, M) is
   an exponential in M, since the proof is Gronwall. The constant M is the C^1 norm of X. In
   (lambda, theta, t, z) it is of order p^-3 d^-2, so exp(M S) is exp(p^-3). The scaled
   system has M = O(d^(-B')), so exp(4 pi M) = exp(C d^(-B')), **not a power of 1/d**. The
   claim (D) "C_N d^(-B_N) p^N" must read **C_N(d) p^N** with C_N(d) allowed to grow
   faster than any power. Nothing downstream is lost, since p is taken small after d.
   Section 6 uses the triangular form N3 and avoids exp(p^-3) without scaling.

**Corrected lemma.** Fix masses with alpha != beta, d <= d0 with 24 d <= rho K, and n, m = 9.
Assume N0 to N3, Ch, H1. There are p0(d, n) > 0 and delta_A = delta_A(d) > 0 such that for
every section point with tau in [d, 6d], |a-1| <= 1/10, |b| <= 1/10, |c| <= 1/4, and every
p <= p0:

* **(i) Arc.** The whole exact arc, 0 <= chi <= chi_1, lies in K with real margin delta_A:
  its delta_A-neighbourhood is in K.
* **(ii) Tube.** On U_sigma(K) (sigma <= 1/200): r != 0, R != 0, the three body distances are
  nonzero, and 1 - e_in >= 1/2.
* **(iii) Inverse.** The inverse Phi_n^(-1) exists on the real sigma/2-neighbourhood of K,
  |Phi_n^(-1) - id| <= eps there, and it is real analytic.
* **(iv) Closeness.** For every chart function f in the list of section 5,
  |f o Phi^(-1) - f|_{C^9} <= C(d) p^5 on the real sigma/4-neighbourhood of K.
* **(v) Normal-form orbit.** The normal-form orbit from the same point exists up to chi_1, and
  both orbits and all segments between them stay in the (delta_A/4)-neighbourhood of the arc.
  This is the hypothesis "K1 with its delta-neighbourhood in U" of the comparison lemma.

## 2. The real set K, and the arc set A

Scaled coordinates: xi = (q, u, Y', V') with Y' = p^2 Y, V' = V/p. Then, with
s = q x u, b = u x s - q/r, 1/a = 2/r - |u|^2, c = k.m, k = s/|s|, m = Y' x V'/|Y' x V'|:

    R = |Y'|/p^2,    tau = -rho B/p^2 = rho (K/|Y'| - |V'|^2/2),    p H = |Y' x V'|.

All of these are analytic functions of xi alone (H = |Y x V| = |Y' x V'|/p). They are the
variables of the lemma. (J1: the formulas of note 95 and h41 section 3, as written there.)

**The arc set A.** From h41 section 3 (H1 and the continuity argument) every point of the arc has

    a in [4/5, 6/5], |b| <= 1/5, |c| <= 1/2, r in [1/2, 3/2], |u| <= 2,
    |s| <= 11/10, |Y'| >= 1/8, |V'| <= 4 sqrt(K), pH >= sqrt(K)/2,
    R <= 2 rho K/(d p^2), tau in [d/2, 13 d/2].

Here |u|^2 = 2/r - 1/a <= 4 and |V'|^2/2 <= K/|Y'| <= 8K follow from B <= 0. The last row:
h41 gives -rho B >= d p^2 - C_B p^6 >= d p^2/2 and the drift of rho B is at most C_B p^6, so tau
moves by at most C_B p^4 <= d/2 from [d, 6d] (condition 2 C_B p^4 <= d of h41).
The upper bound R <= 2 rho K/(d p^2) is the h41 bound R <= K/(-B). So |Y'| <= 2 rho K/d.

**The real set K.**

    K = { a in [7/10, 13/10],  |b| <= 3/10,  |c| <= 3/4,
          |Y'| >= 1/16,  tau in [d/4, 8d] }      (|L| fixed by the family).

It is compact: tau >= d/4 gives |Y'| <= 4 rho K/d, and |V'|^2/2 <= K/|Y'| <= 16 K.
On K: r lies in [a(1-|b|), a(1+|b|)], a subset of [0.49, 1.69], and l = sqrt(1-c^2) >= 0.66.
The chart is regular there: the Kepler contraction constant is e_in <= 3/10, and the outer
e^2 = 1 - 2t/(rho K) stays above 0.29 (t <= 8.5 d and 24 d <= rho K give 2 t/(rho K) <= 0.71).

**Why K and not a smaller set.** K is the smallest box that contains a margin around A in all
five variables. N0 asks H21 to cover it. If the section data are as in note 184
(|a-1| = O(p^2), |b| <= C d p^2, c = O(p)), the arc is in a much smaller near-circular set, and N0
only needs that. The proof below goes through with 1/10 replaced by a number nu and K by its
nu-version; I use fixed numbers to keep the arithmetic exact. The programme checks them.

## 3. Lemma A. The arc has a real margin inside K

**Claim.** There is delta_A = min(1/200, c_1 d) with c_1 depending on the masses only, such that if
xi is in A and |xi' - xi| <= delta_A (xi' real or complex), then xi' is in the interior of K
(real case), and in the complex case the same inequalities hold for the moduli.

**Proof, variable by variable.** Put delta = |xi' - xi| <= delta_A and use only the triangle
inequality on the formulas of section 2.

* **a.** |Delta(1/a)| <= |Delta(2/r)| + ||u'|^2 - |u|^2| <= 2 delta/(r r') + delta (2|u| + delta)
  with r >= 1/2, r' >= 1/2 - delta, |u| <= 2. For delta <= 1/200 this is below 0.061 (the programme gets 0.0604). Since
  1/a in [5/6, 5/4] on A, a' lies in [7/10, 13/10]. (`the_a_range_is_kept_under_a_small_real_move`.)
* **b.** |Delta s| <= delta (|u| + delta) + |q| delta <= 3.6 delta (|s| >= 0.87 on A). Then
  |Delta b| <= |Delta u||s'| + |u||Delta s| + |Delta(q/r)|, where the unit vector map has
  Lipschitz constant 2/r <= 4. With |s| <= 11/10 the sum is below 0.061 (programme: 0.0606) for delta <= 1/200,
  so |b'| <= 3/10. (`the_b_range_is_kept_under_a_small_real_move`.)
* **|Y'|.** |Y'| >= 1/8 - delta >= 1/16.
* **tau.** |Delta(K/|Y'|)| <= K delta/(|Y'||Y'_new|) <= 70 K delta, and
  ||V'|^2/2 - |V'_new|^2/2| <= delta (4 sqrt(K) + 1). So |Delta tau| <= rho delta (70 K + 4 sqrt(K) + 1).
  The margin of tau in K is d/4 below and 3d/2 above, so delta <= d/(4 rho (70 K + 4 sqrt(K) + 1))
  suffices.
* **c.** c = k.m. |Delta k| <= 2|Delta s|/|s| <= 9.3 delta (|s| >= 0.86). For m, put
  W = Y' x V'. |W| = pH >= sqrt(K)/2 on A. |Delta W| <= delta (|Y'| + |V'| + delta)
  <= delta (2 rho K/d + 4 sqrt(K) + 2) =: N. If N <= sqrt(K)/64 then |Delta m| <= 2 N/(|W| - N) <= 8N/sqrt(K) <= 1/8.
  So |Delta c| <= 9.3 delta + 1/8 <= 1/4 when delta <= 1/75. The condition N <= sqrt(K)/64 reads
  delta <= sqrt(K) d/(64 (2 rho K + 4 sqrt(K) + 2)) for d <= 1.
  So **c_1 comes from the c and tau margins; the dependence on d is one power.**
  (`the_c_and_tau_margins_hold_on_a_grid_of_masses` checks the arithmetic on a grid.)

Take delta_A the minimum of the four. QED.

**Corollary A.** The arc is in A, so its delta_A-neighbourhood is in K. (Also |Y'| <= 4 rho K/d
there, so K contains the arc with room.) This is claim (i), given H1.

**What it uses.** H1 (the arc is in A, which is h41 section 3, hand proved there) and nothing
about the normal form. The d-dependence of the margin is the factor R <= 2 rho K/(d p^2) that
makes |Y'| of order 1/d: the "unit" of c is not d-uniform, only of order d. That is a real loss.

## 4. Lemma B. The tube excludes e_in = 1, r = 0, R = 0

**Claim.** Let sigma <= 1/200 and xi in U_sigma(K) (complex, Hermitian distance sigma from a
real point of K). Then:

1. q.q is within 2 r sigma + sigma^2 <= 3.4 sigma of r^2 (r <= 1.69 on K), with r >= 0.49, so q.q != 0,
   the principal root r' has Re r' > 0 and |r' - r| <= 3.4 sigma/r <= 7 sigma. So **r = 0
   does not occur**: |r'| >= 0.49 - 0.01.
2. The estimates of Lemma A (a and b parts) hold with moduli, from points of K (r >= 0.49
   changes the constants by a few percent, shift below 0.07). They give |b.b|^(1/2) <= 3/10 + 0.07
   <= 0.4. So **1 - e_in >= 1/2**, with room
   (`one_minus_the_inner_eccentricity_is_at_least_a_half_on_the_tube`).
3. Let Y'_0 be real with |Y'_0| >= 1/16 and |Y' - Y'_0| <= sigma <= 1/200. Then
   |Y'.Y' - |Y'_0|^2| <= 2 |Y'_0| sigma + sigma^2, which is at most |Y'_0|^2/2 (the ratio is
   below 0.17). So Y'.Y' is near a positive real, its principal root has positive real part and is
   nonzero: **R != 0**.
4. The distances of body 3 to bodies 1 and 2 are |Y' + beta p^2 q|/p^2 and |Y' - alpha p^2 q|/p^2.
   Here p^2 |q| <= 2 p^2 <= 1/30 (alpha, beta < 1, |q| <= 2). The real vector has norm at least
   1/16 - 1/30 > 0.029. With w_0 the real vector, the relative shift of w.w is
   at most 2 sigma/|w_0| + sigma^2/|w_0|^2 <= 0.07 + 0.0012 < 1/2 for sigma <= 1/1000. So the
   principal root is nonzero with positive real part. **Take sigma <= 1/1000.**
   Then there is no body collision on the tube.
   Also R >= 2 r on the real set K (`the_outer_distance_is_at_least_twice_the_inner_one`):
   (1/16 - 1/200)/p^2 >= 3.45 >= 2 (13/10)^2 = 3.38 for p^2 <= 1/60.
   This is stronger than h41's p <= 1/5 (p^2 <= 1/25), which gives R >= 2r only on the arc set A
   where |Y'| >= 1/8.

QED. So sigma <= 1/1000 overall. The programme uses 1/200 for the a, b, r steps, which also
hold at 1/1000.

**Reading.** Item 2 with Lemma A says that the Kepler eccentric longitude F(lambda, kappa, eta) of
h41 section 2 is analytic on the tube: the contraction constant is |b| <= 0.4 and the derivative
polynomials in (1-e_in)^(-1) <= 2 are bounded by constants of k only. So the chart functions that
involve F are analytic on U_sigma(K) with |.| bounded. I use this only through Ch.

## 5. Lemma C. The inverse of Phi_n

Let g = Phi_n - id on U_sigma(K). By N1 |g| <= eps. Assume eps <= sigma/16 (condition P1, which
is p <= p0 for the C p^6 d^(-a) bound).

1. **Derivative.** For z in U_{sigma/2 + eps}(K) (eps <= sigma/16) the ball of radius
   sigma/2 - eps >= 7 sigma/16 around z is in U_sigma(K). For a unit vector v, w -> g(z + w v)
   is holomorphic for |w| < 7 sigma/16 and bounded by eps. Cauchy gives
   |Dg(z) v| <= 16 eps/(7 sigma) <= 1/7.
   (Review fix: this step first used U_{2 eps}(K), but y lies in U_{sigma/2}(K), not in U_{2 eps}(K).)
2. **Fixed point.** For y in U_{sigma/2}(K), the map T(x) = y - g(x) sends the closed ball
   B(y, eps) into itself, because |g| <= eps. By step 1 it is a 1/7-contraction there (the ball
   B(y, eps) is convex and lies in U_{sigma/2 + eps}(K)). So there is exactly one x* with x* + g(x*) = y,
   inside B(y, eps). Put Phi^(-1)(y) = x*. Then |Phi^(-1)(y) - y| = |g(x*)| <= eps.
3. **It is the inverse.** If Phi(x) = y with x in the domain, then x = y - g(x) so |x - y| <= eps,
   x is in B(y, eps) and equals x*. So x* is the true inverse (the composite of time -1 maps
   of h21 section 4.6, whichever way it is built).
4. **Real and analytic.** If y is real, the real ball is closed, mapped to itself (Phi is real on
   real points by N0) and the real fixed point equals x* by uniqueness. Analyticity: x* is the
   uniform limit of the iterates T^k(y), each holomorphic in y.
5. **Derivatives.** Put g~ = Phi^(-1) - id. It is holomorphic on U_{sigma/2}(K), |g~| <= eps.
   For real y in the sigma/4-neighbourhood of K take a polydisc of polyradius sigma/14: it lies in
   U_{sigma/2}(K), because 12^(1/2) (sigma/14) < sigma/4 (14^2 = 196 > 192 =
   16 * 12, `the_inverse_of_phi_is_a_contraction_fixed_point`). Cauchy gives

       |d^alpha g~(y)| <= alpha! eps (14/sigma)^|alpha|.

Claims (iii) are shown. **Used from the input:** N0, N1, N1's realness. Nothing else.

## 6. Lemma D. Closeness of the chart variables in C^9

Let f be any function in
F = { a, |b| vector b, r, c, tau, |Y'|, p^-1 C, lambda, theta, t, z, the frame (k, m, f, g) },
all taken as functions of xi. Each is p-independent, except C = O(1) which enters as v = C/p. By
Ch each is C^10 on the real sigma/2-neighbourhood of K with constants free of p (they depend
on d only through the sets, which is Ch's content).

**Claim.** |f o Phi^(-1) - f|_{C^9} <= C_9 |f|_{C^10} (1 + 14/sigma)^9 eps p^(-j_f) on the real
sigma/4-neighbourhood, with j_f in {0, 1} (j_f = 1 for v = C/p only).

**Proof.** f(y + g~(y)) - f(y) = integral over tau in [0,1] of Df(y + tau g~(y)) g~(y). Differentiate
up to order 9 by Leibniz and the chain rule (Faa di Bruno). In each term exactly one factor is a
derivative of g~, bounded by alpha! eps (14/sigma)^|alpha| (Lemma C, 5); the other factors are
derivatives of Df at the shifted point (at most 9, bounded by |f|_{C^10}) and derivatives of
y + tau g~(y) (the identity plus tau g~'), each bounded by 1 + 14 eps/sigma <= 2 and higher ones by
alpha! eps (14/sigma)^|alpha| <= alpha! (14/sigma)^|alpha|. The number of terms depends on 9 only.
QED. With eps = C p^6 d^(-a), sigma >= sigma_0 d^s: the error is

    C(d) p^(6 - j_f) d^(-a - 9 s - ...) <= C p^5 d^(-a').

So (iv) is shown with a' = a + 9 s + the d-exponent of |f|_{C^10} (Ch), and p^5 in place of the p^3
asked (no loss to the downstream use).

**Note on the unscaled variables.** R = |Y'|/p^2 and B = p^2 (...) change by C eps/p^2 = C p^4 d^(-a)
and C eps p^2 = C p^8 d^(-a), as quantities. Relatively they change by C p^6. Both are
below the C p^3 asked. The frame (k, m, f, g) is p-independent. The inner anomaly F and so lambda
have the contraction constant e_in <= 0.4 (Lemma B), so all their derivatives (polynomials in
(1-e_in)^(-1) <= 5/3) are bounded: Ch holds for them with k-dependent constants only.

## 7. Lemma E. The normal-form orbit stays inside, and the segments

**Set-up.** The exact orbit x(chi), 0 <= chi <= chi_1 <= 4 pi, lies in A (H1). Let
w(chi) = Phi^(-1)(x(chi)). By Lemma C it is within eps of x(chi). In the w coordinates the exact
field, in the clock chi_N of the normal form, is X + Z (N2: Z contains the clock mismatch and
the C^9 remainder of H21). The normal-form orbit w_N(chi) solves w_N' = X(w_N), w_N(0) = w(0).
Let e = w_N - w. Then e(0) = 0 and e' = X(w_N) - X(w) - Z(w).

**Choice.** delta_1 := delta_A/8. K1 := the closed 2 delta_1-neighbourhood of the arc in xi
coordinates. The delta-neighbourhood of K1 with delta = delta_A/2 is in the (3/4) delta_A
neighbourhood of the arc, which is in K by Lemma A. Also the arc set is in the chart domain Ch.
Write the chart distance in the product metric |lambda difference| + |b difference|, and
let Lam be the Lipschitz constants of zeta and zeta^(-1) on that region (Ch). Margins in the
chart: delta_b = delta_1/Lam and delta_l = delta_1/Lam. Require eps <= delta_1/Lam (P2), so
w(chi) is in K1 and the margins are not eaten.

**Triangular Gronwall.** Let chi* be the supremum of chi in [0, chi_1] with |e_b| <= delta_b and
|e_lambda| <= delta_l on [0, chi]. On [0, chi*]:

* The base: e_b' = X_b(b_N) - X_b(b_w) - Z_b(w). The segment from b_w to b_N is inside the margin
  ball, so |X_b(b_N) - X_b(b_w)| <= M_b |e_b| (N3). Hence |e_b| <= z chi e^(M_b chi) <= E_b :=
  4 pi z e^(4 pi M_b), z := sup |Z|_{C^0}.
* The phase: e_lambda' = omega(b_N) - omega(b_w) - Z_lambda, so |e_lambda| <= 4 pi (M_o p^-3 E_b + z) =: E_l.

N3 matters here. The base equation does not contain lambda (X free of lambda), so the large
Lipschitz constant p^-3 in the lambda row never enters an exponent. With the unscaled generic
bound M = max(M_b, M_o p^-3) the same Gronwall would give exp(4 pi M_o p^-3), which no power of p beats.
(That is the correction 3 of section 1.)

**Closing.** If E_b < delta_b and E_l < delta_l then chi* is not a supremum of a proper
subinterval: at chi* the strict inequalities hold, so by continuity they hold a little beyond, and
chi* = chi_1. Also the normal-form orbit exists on [0, chi_1]: it stays in K1, whose neighbourhood
is in K, where X is defined (N0), so it cannot blow up. The condition E_b, E_l small reads, by N2
with z <= C_n(d) p^n and the choice n >= 4:

    z <= min( delta_b/(32 e^(4 pi M_b)),  delta_l/(32 (16 M_o p^-3 e^(4 pi M_b) + 1)) ).

This holds for p <= p0(d, n), with n >= 4 (`the_continuity_argument_closes_when_gronwall_bounds_beat_the_margins`
checks the arithmetic on a grid). It is claim (v): both orbits, and every segment between
w(chi) and w_N(chi), stay in the delta_1-neighbourhood of the arc (plus eps). This is the
hypothesis of the comparison lemma of h41 section 6 with the K1 above and delta = delta_A/2, for
the C^k part. The C^k part needs C^(k+1) bounds of X on that neighbourhood (N3 at order 9, and
Ch at order 10).

## 8. Pooling, and p0

The smallness conditions on p are (all depend on d and n only through the constants):

* h41 (B): p <= p1, p <= 5 rho sqrt(K)/11, C_Omega p^3 <= 1/2, 2 C_B p^4 <= d, and **p^2 <= 1/60**
  (new, Lemma B: R >= 2 r on K, replaces h41's p <= 1/5 for the domain K).
* P1: eps = C p^6 d^(-a) <= sigma/16, eps <= sigma_0 d^s/16.
* P2: eps <= delta_1/Lam, with delta_1 = delta_A/8, delta_A = min(1/200, c_1 d).
* The Gronwall condition of section 7.

So p0(d, n) = min of finitely many expressions, each a positive power of d times a constant
(except the last, which has exp(-C d^(-B')) with B' of N3).

## 9. Answer

* **(i) Arc in K with margin delta_A = min(1/200, c_1 d).** Shown, given H1 (Lemma A).
* **(ii) Tube excludes e_in = 1, r = 0, R = 0, body collisions.** Shown, with room:
  1 - e_in >= 1/2, and p^2 <= 1/60 (Lemma B).
* **(iii) Inverse of Phi_n.** Shown from N0 and N1 alone (Lemma C), with the Cauchy factors.
* **(iv) C^9 closeness of the chart variables.** Shown given Ch. Error C(d) p^5 (v: p^5; others
  p^6), better than the asked p^3.
* **(v) Normal-form orbit and segments.** Shown given N0, N2, N3 and Ch (Lemma E), through a
  triangular Gronwall. The exponential constant is exp(C d^(-B')) and h41's
  "C_N d^(-B_N)" in (D) should be C_N(d).
* **Not shown.** N0 is the main gap. It says H21 gives the normal form on the tube of K, with
  sigma not shrinking faster than a power of d, and with N1's C^0 bound uniformly in p. h21 does
  not state its domain. H21 should be re-read for a statement in the variables of section 2,
  including the lower bound |Y'| >= 1/16 and the upper tau <= 8d (compact K is why the constants of
  the tube are finite). N3 (shape and p-free C^1 bound of X_b) and Ch (C^10, not C^8) are the
  other named inputs.
* **Float runs.** None. The programme checks scalar arithmetic only and proves no dynamics.

Run `uv run chemlean three_bodies/leaves/r2-g2-normal-form-domain-contains-arc.chem.py` (prints "not
finished (9 theorems; resting 1 on sorry)"). With `--sorries` it lists N0, N1/N2, N3, Ch and H1.
