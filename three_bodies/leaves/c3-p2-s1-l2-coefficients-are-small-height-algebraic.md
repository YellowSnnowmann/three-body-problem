# c3-p2-s1-l2: are the ladder coefficients small-height algebraic numbers?

Serves strategy S1 (gap ladder) of core problem c3-p2. Kind: new-math.
Status: **proved-conditional**, in a corrected and sharper form. As posed, the claim is ill-posed
(section 1). The corrected claim, Theorem L2 (section 2), says that every coefficient lies in
Q(r0, sqrt(2K)), whatever k is. It is proved given three named steps. J-SCHEME is the averaging
theorem that S1 needs anyway. J-OUTER is a hand argument, given in section 6. HEIGHT is quoted,
and only the Weil-height form of the bound uses it.
The new idea is to **regularise before averaging** (section 4). In Levi-Civita or KS variables
the inner Kepler flow is a harmonic oscillator, and the tidal term is a polynomial. The
homological operator then has a minimal polynomial over Q[nu]. Every generator stays a
polynomial with coefficients in Q[nu, 1/nu]. No root of nu enters, no 1/r, and so no equation of
the centre. This settles the open step OBS3 of the previous attempt: it cannot affect any a_k.
Program: [the checks](c3-p2-s1-l2-coefficients-are-small-height-algebraic.chem.py)
(27 theorems, 3 resting on named sorries: J-SCHEME, J-OUTER, HEIGHT).

## Joins by reading, and sources

- Theorem D and the three-adic join, `p2-rational-start-diophantine.md`: **read** (sections 0 to 3)
  in the previous attempt. Its field Q(sqrt(2KS)) is the one used here.
- `p2-equality-is-stable-manifold.md` sections 3 to 5.3: **read** in the previous attempt.
- [c3-p2-s1-l1](c3-p2-s1-l1-critical-energy-expansion.md) sections 0, 1, 8 to 11: **read** this
  session. Its convention (D = S F(0), coefficients d_k, v eliminated on the critical shot) is
  used here. Its ring Q(m)[sqrt(2K), 1/nu] and its sorry CHART are discussed in section 5.
- [c3-p2-s1-l3](c3-p2-s1-l3-liouville-gap-ladder.md) section 0 and the source list: **read.** It
  uses this leaf's L2a, L2b and OBS3, for the effective form only.
- `r2-g5-p2-effective-dichotomy-at-fixed-S.md`, `a3-multiquad-reduction.md`,
  `a1-sqrt-independence.md`, `b_shot_orbit.py` (`planar_phase`): read in part in the previous
  attempt; not re-read. Only the constant 3/64 of `planar_phase` is used, as a check.
- Note 16 section 8: **not re-read** (only through the leaves above).
- Levi-Civita (1906) and Kustaanheimo-Stiefel (1965) regularisation, Stiefel-Scheifele (1971):
  **quoted from memory, not read.** Nothing rests on them. Every identity of the two lifts that
  is used is checked by the program (section 4.1).
- Lie-series averaging (Deprit, Hori; Arnold, Neishtadt): **not read.** Named only as the home of
  J-SCHEME, which is a sorry, not a citation.
- Weil heights (Bombieri-Gubler): **quoted from memory, not read.** Sorry HEIGHT. Used only for the
  Weil-height form of Corollary 7.2. The norm form (Proposition 7.1) does not use it.
- Lindemann's theorem: **quoted from memory.** Used only in a remark (section 5). Nothing rests on it.
- No web search was run. No paper was read this session.
- Hand joins, no program checks them:
  - (J-SCHEME) the regularised formal series is the asymptotic series of D = S F(0) at the
    critical shot (sorry, section 3);
  - (J-OUTER) the secular integrals along the outer parabola: no log, and the parity rule
    (sorry, section 6);
  - (J-REC) the recursion of section 4.3 uses only brackets, products, L0^(-1), Pi_0 and evaluation.
    This is the usual Deprit triangle, read off its definition, not re-derived;
  - (J-INV) the generators can be taken even (LC) or fibre-invariant (KS), section 4.4;
  - (J-MON) the monomial argument for torus invariants, section 4.4 (four lines, by hand).
- Float runs: none in this attempt. The previous attempt's leapfrog check of the mean tensor is
  superseded: the program now checks the closed form exactly at a start with rational r0.

## 0. Verdict

1. **The statement is ill-posed in four places** (section 1). It is corrected in section 2.
2. **Theorem L2 (proved given J-SCHEME and J-OUTER).** Index by D = S F(0) as in l1, so
   D ~ sum_k d_k(x) S^(-k/2), and the lemma's a_k is d_k. For every rational start and every k,
   d_k(x) lies in Q(r0) if k is even, and in sqrt(2K) Q(r0) if k is odd. Here r0 = |q0| is the
   inner distance. Both roots are needed: the worked start has irrational d_4 (section 3), and
   d_7 carries sqrt(2K) (l1). The number of roots is **2 for every k**, and the degree is at most 4.
3. **The truncated defect** P_N = sum_{k <= N} d_k S^(-k/2) lies in Q(r0, sqrt(2KS)) for rational S.
   This is Theorem D's field with one more square root.
4. **Heights.** d_k(x) = R_k(x, r0) sqrt(2K)^(k mod 2), with R_k a rational function over Q, fixed
   for each k. Its denominator is a power of the inner energy nu0 times masses, which is never 0 on
   a bound orbit. So the numerators and denominators of the two rational coordinates of d_k are at
   most C_k H(x)^(e_k) (Proposition 7.1, elementary). The Weil form h(d_k) <= c_k (1 + log H(x))
   follows on HEIGHT. c_k is explicit only for d_4.
5. **OBS3 is settled.** The equation of the centre f0 - E0 never enters any d_k. The previous
   attempt's suspicion came from the Delaunay chart, where 1/r is built in (section 5).
6. **The circular case (old CIRC-ALL) is a corollary.** |A| = 0 forces r0 rational, so all even
   d_k are rational and all odd d_k are rational multiples of sqrt(2K). The same holds for any
   start with rational r0.

## 1. What is wrong with the statement as posed

1. **a_k is not defined until a convention is fixed.** Expanded in the data alone, odd k carry
   sqrt(2K). Expanded with the rational speed v kept, no root of 2K is needed, but then
   v = sqrt(2K/S)(1 + O(1/S)) is itself of order S^(-1/2). I use l1's convention: D = S F(0), v
   eliminated on the critical shot. The data are x = (masses, q0, u0, e0, b), all rational.
   b is the transverse outer data. The lemma's "a_k" is l1's d_k, and l1 shows the sum starts at
   k = 4 for D, not for F(0).
2. **"sqrt(r_in)" is a misprint.** The distance enters as r0 = sqrt(|q0|^2). The field is Q(r0).
3. **"m_k roots, degree 2^(m_k)".** The number of roots does not grow with k. Two suffice for all k:
   r0 and sqrt(2K). The previous attempt needed four (r0, tau = sqrt(kappa a), |h_in|, sqrt(2K)).
   Two of these were artefacts of the Delaunay chart (section 5).
4. **"a_4 rational when |A| is rational" is true but vacuous.** |A|^2 = alpha - (2 kappa h^2/q0) r0
   with alpha rational (previous attempt, Lemma 2.1, program). So |A| rational, or |A| = 0,
   forces r0 rational when the angular momentum h is not 0 (h = 0 is a collision orbit and is excluded;
   there |A|^2 = alpha does not involve r0). The useful statement is "d_k is rational, up to sqrt(2K), when r0 is
   rational". With r0 irrational, d_4 is irrational in general (section 3).

## 2. The corrected statement

**Theorem L2.** Assume J-SCHEME and J-OUTER. Let the masses, q0, u0 (the inner Jacobi state), the
outer direction e0 and the transverse data b be rational, with a bound inner orbit:
nu0 = kappa/r0 - |u0|^2/2 > 0, r0 = |q0|, kappa = m1 + m2. Let d_k(x) be the coefficients of the
asymptotic series of D = S F(0) at the critical shot. Then for every k:

1. d_k(x) = R_k(x, r0) * sqrt(2K)^(k mod 2), with R_k in Q(X, r0), a rational function over Q that
   depends on k only. Its denominator is a product of powers of nu0 and of the masses.
2. So d_k is in Q(r0) for even k and in sqrt(2K) Q(r0) for odd k. [Q(r0, sqrt(2K)) : Q] <= 4.
3. P_N(x, S) is in Q(r0, sqrt(2KS)) for rational S.
4. The two rational coordinates of R_k(x, r0) = alpha + beta r0 have numerators and denominators at
   most C_k H(x)^(e_k), for constants C_k, e_k that depend on k only (Proposition 7.1).

Parts 1 to 3 are sections 4 and 6. Part 4 is section 7.

## 3. The leading coefficient d_4 (from the previous attempt, kept)

d_4 = 2 c Qbar, c = K mu/(2m), Qbar = 3 e0.<qq>.e0 - tr<qq>, with the orbit mean
<qq> = (a^2/2) [(1 - e^2) I - h h/(kappa a) + 5 A A/kappa^2]. (This is l1's d_4.) It is in Q(r0).
The program checks:

- masses 1, 3, 2, circular orbit of radius 1, e0 in the plane: d_4 = 9/16, and 9/16/12 = 3/64, the
  constant of `planar_phase`;
- the worked start q0 = (1,1,0), u0 = (0,1,0), e0 = (3/5, 4/5, 0), masses 1, 3, 2:
  d_4 = 210573/76880 + (4113/19220) sqrt 2. This is irrational, a root of
  6150400 t^2 - 33691680 t + 45577161;
- **new:** at the start q0 = (3,4) (so r0 = 5), u0 = (1/2, 1), kappa = 4, e0 = (3/5, 4/5), the
  regularised mean Pi_0(r Q)/Pi_0(r) of section 4 equals the closed form Qbar exactly. The orbit
  mean formula (the old hand join J-MEAN) is thus checked by exact algebra at one start, and it
  comes out of a computation that has no Delaunay variables in it.

## 4. The missing idea: regularise, then average

### 4.1 The regularised Hamiltonian

Planar case: Levi-Civita. Write q = w^2 as complex numbers, and lift canonically:
p_j = sum_i u_i dq_i/dw_j, which is p = 2 conj(w) u. Then r = |q| = |w|^2 and |p|^2 = 4 r |u|^2
(program: `levi_civita_lift_is_canonical_...`). Spatial case: Kustaanheimo-Stiefel,
q = L(w) w with the 4 x 4 KS matrix, p = 2 L(w)^T u. Then |q| = |w|^2, |p|^2 = 4 |w|^2 |u|^2,
dq_i/dw_j = 2 L_ij, and the bilinear w4 p1 - w3 p2 + w2 p3 - w1 p4 vanishes (program:
`kustaanheimo_stiefel_lift_...`).

Write the total energy H = H_in(q, u) + H_out(Y, V) + Phi(q, Y) as in l1 (unit inner reduced mass
for brevity; the masses only rescale rational constants). On H = E, multiply by r and change the
time, dt = r ds:

    Gamma = r (H - E) = |p|^2/8 - kappa + nu r + r Phi,   nu := H_out(Y, V) - E.

Here nu is a function of the outer (slow) variables. At s = 0 it is nu0 = -(H_in(0) + Phi(0)), so
it is the negative inner energy up to a tidal correction. The tidal term is
Phi = sum_n c_n R^-(n+1) |q|^n P_n(qhat . e). Since P_n has the parity of n, |q|^n P_n(qhat . e) is a
polynomial in q. In the regularised variables r Phi is a **polynomial in w** with coefficients
rational in the outer variables (Y, R, the masses).

The fast part is Gamma_0 = |p|^2/8 + nu |w|^2 - kappa, an isotropic harmonic oscillator with
frequency omega, omega^2 = nu/2. The outer variables move slowly: dY/ds = r V/M_out with
V = O(S^(-1/2)), and dV/ds = O(R^-2).

### 4.2 The homological operator over Q[nu]

Let L0 f = {f, Gamma_0} with nu frozen. On (w, p) it is the derivation w_i -> p_i/4,
p_i -> -2 nu w_i. Its matrix on each space of homogeneous polynomials has entries in Q[nu].

**Lemma 4.1 (program for d <= 8 planar, d <= 4 spatial; hand for every d).** On homogeneous
polynomials of degree d,

    M_d(L0) = 0,   M_d(T) = T^[d even] * prod_{k = d, d-2, ..., k > 0} (T^2 + k^2 nu/2).

*Proof.* Over C the linear forms split into eigenvectors of L0 with eigenvalues +i omega and
-i omega. A monomial of degree d in them has eigenvalue i(2j - d) omega for some j in 0..d. So
L0 is diagonalisable with exactly these eigenvalues, and M_d is the product of (T - lambda) over
the distinct ones. Pairing +k and -k gives T^2 + k^2 omega^2 = T^2 + k^2 nu/2, which is in Q[nu][T].
QED. The program checks M_d(L0) f = 0 on every monomial for the stated d. It also checks that the
check is sharp: dropping a factor, or using k^2 nu in place of k^2 nu/2, makes it fail.

**Corollary 4.2 (program).** Write M_d(T) = T N(T) (N = M_d if d is odd). N(0) is a nonzero monomial
in nu. Put Pi_0 = N(L0)/N(0) and G(T) = (N(0) - N(T))/(N(0) T), a polynomial. Then

    L0 G(L0) = 1 - Pi_0,   L0 Pi_0 = 0  (Pi_0 = 0 for odd d).

So the mean part Pi_0 g and a solution chi = G(L0) g of L0 chi = g - Pi_0 g are **polynomials in
(w, p) with coefficients in Q[nu, 1/nu]** (and in whatever g's coefficients lie in). The program
does this for the quadrupole tidal term g = r Q(w^2): chi has 32 monomials, with nu powers from
-3 to -1, and it checks L0 chi = g - Pi_0 g and L0 Pi_0 g = 0 exactly. It also checks
Pi_0 r = (|p|^2/8 + nu |w|^2)/(2 nu), which is a on Gamma = 0: the s-mean of r is the semi-major axis.

Only omega^2 = nu/2 enters, never omega. This is the point: the frequency, which is
sqrt(kappa/a^3) in physical time and brings tau = sqrt(kappa a) and 1/n in the Delaunay chart, does
not appear.

### 4.3 The recursion stays in the ring

Let A be the ring of polynomials in (w, p) whose coefficients are rational functions over Q of the
slow variables (Y, V, R, and nu as a function of them), with denominators powers of R, nu and the
masses. Then:

- Gamma_0 - (the frozen oscillator part) and r Phi are in A;
- the bracket of two elements of A is in A: the fast part differentiates in (w, p), the slow part
  differentiates rational functions of (Y, V) and multiplies by polynomials in w;
- Pi_0 and G(L0) map A to A, by Corollary 4.2, with nu frozen at the point where it is used;
- products, sums and rational constants stay in A.

The Deprit (Lie-triangle) recursion uses only these operations (J-REC). So every generator chi_j,
every mean term, and the value at s = 0 of the transformed outer energy are in A. Evaluation at
the start gives polynomials in (w0, p0) with coefficients in Q(masses)(S, e0, b, rho, nu0), where
rho = R'(0).

### 4.4 Descent to the physical state

w0 itself is not in any small field: for q0 = (1, 1) it is sqrt(1 + i). The next step removes it.

- **Planar.** Gamma is even under (w, p) -> (-w, -p), and L0, Pi_0, G(L0) commute with this map.
  So all generators can be taken even (J-INV). The ten quadratic monomials w_i w_j, w_i p_j, p_i p_j
  are polynomials in q, u and r with rational coefficients. For example
  w1 p1 = (r + q1) u1 + q2 u2 (program: `every_even_quadratic_...`, all ten). So every even element
  of A, at s = 0, is a polynomial over Q in (q0, u0, r0) times coefficients in the slow field.
- **Spatial.** The KS fibre acts by z -> e^(i theta) z on z1 = w1 + i w4, z2 = w2 - i w3, and the same
  on p. Gamma is invariant, so L0, Pi_0, G(L0) commute with it, and the generators can be taken
  invariant (J-INV). On the constraint set p = 2 L(w)^T u, and the lift is equivariant:
  L(J w)^T u = J L(w)^T u, and the fibre fixes q (program, infinitesimal form). So an invariant
  polynomial in (w, p) becomes a polynomial in u whose coefficients are invariant polynomials in w.
  For the weight-one circle action on C^2, invariant polynomials are sums of monomials
  z^a conj(z)^b with |a| = |b|. Each is a product of the z_i conj(z_j) (pair the factors one by
  one: J-MON). These four are (r + q1)/2, (r - q1)/2, (q2 + i q3)/2 and its conjugate (program).
  So again we get a polynomial over Q in (q0, u0, r0).

**Proposition 4.3.** Assume J-SCHEME, J-REC, J-INV. The boundary contribution to the series of D at
s = 0 is, order by order, a polynomial over Q in (q0, u0, r0) with coefficients in
Q(masses)(S, e0, b, rho, nu0). Here nu0 = -(H_in(0) + Phi(0)) is in Q(r0)(S): H_in(0) is in Q(r0),
and Phi(0) is a polynomial in q0 over Q(S). Expanded in 1/S, 1/nu0 has coefficients in Q(r0),
because H_in(0) != 0 on a bound orbit. So these lie in Q(r0)(S, rho), read as series in 1/S.

## 5. Why the Delaunay route stalled, and what happens to OBS3

In the previous attempt the averaging was over the mean anomaly l, in Delaunay variables. There
d_l = r^-1 d_E, the velocity carries 1/r, and integrals of P(E)/r^j dl can produce
int dE/r = f/sqrt(1 - e^2): the equation of the centre. At the second Lie level the 1/r^2 terms
cancel. At the third level they need not. That was OBS3.

In the regularised chart none of this can happen. The fast flow is linear, the perturbation is a
polynomial, and the homological operator is inverted by a polynomial in itself (Corollary 4.2).
The asymptotic coefficients d_k(x) are unique numbers, and J-SCHEME says the regularised scheme
computes them. So whatever the Delaunay scheme writes at level 3, its total d_k lies in
Q(r0, sqrt(2K)). Remark (uses Lindemann, quoted; nothing rests on it): if the Delaunay scheme writes
d_k = alpha + c (f0 - E0) with alpha and c algebraic, then c = 0 whenever f0 != E0. The f-term of a
single generator can be a feature of the chart. Its total contribution to d_k vanishes.

**The same argument removes two other artefacts of the l-chart.**

- l1's ring has 1/nu_mean = a^(3/2)/sqrt(kappa) and the previous attempt had tau = sqrt(kappa a)
  and |h_in|. In Cartesian form the mean motion is absorbed by the velocity. For example, on a
  circular orbit u = n(-y, x), and (x^2 - y^2)/n = (x u_y + y u_x)/n^2, with n^2 = kappa/a^3 in Q(r0).
  Proposition 4.3 shows this is general: only nu0 = kappa/(2a) enters.
- l1's sorry CHART (regularity across zero eccentricity): in the regularised chart the coefficients
  are polynomials in (q0, u0, r0) over Q(nu0, slow data), so they are real analytic wherever
  r0 > 0 and nu0 > 0. This removes CHART **formally**, given J-SCHEME in this chart. I did not edit l1.

## 6. The secular part, parity, and no logs (J-OUTER, hand)

Let F' be the field Q(r0)((1/S)) and sigma = sqrt(2KS). Then F'' = F' + sigma F' is a field, since
sigma^2 = 2KS is in F'. I claim the series of D lies in F''. Then the coefficient of S^(-k/2) is in
Q(r0) for even k and in sqrt(2K) Q(r0) for odd k, because sigma S^(-n) = sqrt(2K) S^(1/2 - n).

1. **Boundary terms.** By Proposition 4.3 they lie in Q(r0)(S, rho). The critical condition gives
   rho^2 = 2K/S - |b|^2/S^2 + F(0), and F(0) = O(S^-3) (l1). Solving order by order,
   rho = (sigma/S)(1 + series in 1/S over Q(r0)), which is in F''. So the boundary terms are in F''.
2. **Secular terms.** The averaged system (Pi_0 parts) is autonomous in the slow variables and the
   inner invariants (h_in, A, which are quadratic in (w, p) and so in Q(r0)). Along it, every slow
   quantity X has dX/dt = O(R^-3) or faster, or is the outer Kepler part, which is integrated
   exactly through the energy (l1, section 2). With dt = dR/R' and
   R' = sqrt(2K/R) (1 + series in 1/R over F''), each rate dX/dR is a series in R^(-1/2) whose
   terms decay at least like R^(-3/2). Its even part is in Q(r0)((1/R)) and its odd part is
   sqrt(2KR) times such a series.
3. **No logs.** int_S^inf R^(-m/2) dR = S^(1 - m/2)/(m/2 - 1) for m >= 3, so no exponent -1 occurs and
   no log S appears. The odd part gives sqrt(2K) S^(1/2 - n)/(n - 1/2) = sigma S^(-n)/(n - 1/2). So
   the integral is in F'' (program: the exponent bookkeeping, `odd_powers_...`). Products and
   further integrals (Picard steps) keep the decay at least R^(-3/2), so the rule repeats.
4. **The phase never enters the secular part.** Only Pi_0 parts drive the slow flow. The inner phase
   drifts like log R (l1, section 6), but it enters D only through the boundary terms at s = 0,
   which are polynomials in (q0, u0, r0). There is no s = infinity boundary term, because the
   generators carry R^-3 or P = O(R^(-1/2)) factors and vanish there.

What is not checked: that each rate indeed decays like R^(-3/2) at worst, term by term, in the full
averaged system. This is the hand part of J-OUTER. It is the same count as l1's part (e), "no log S",
redone in the regularised chart.

## 7. Heights

**Proposition 7.1 (elementary, given L2 part 1).** Fix k. Write R_k = P_k/Q_k with P_k, Q_k in
Z[X, r0], where Q_k is a product of powers of nu0 and of masses (L2 part 1). Let H(x) be the
largest absolute value of a numerator or denominator of the rational data, and n the number of
data. Then R_k(x, r0) = alpha + beta r0 with alpha, beta rational, and the numerators and
denominators of alpha and beta are at most C_k H(x)^(e_k), with C_k and e_k depending only on k.

*Proof.* Reduce P_k(x, r0) with r0^2 = |q0|^2 (written q0 below, a rational) to the form P' + P'' r0, with P', P'' in Z[X]. Do the same
for Q_k. Multiply both by the conjugate Q' - Q'' r0. The new denominator is the norm
Q'^2 - Q''^2 q0, a polynomial in x over Z. It is not 0, since nu0 != 0 and the masses are not 0. Its
degree and the size of its coefficients depend only on k. Clear the denominators of the data: each
datum is a/b with |a|, |b| <= H, so a polynomial of degree D with integer coefficients of total size
B, at x, is an integer over (common denominator)^D, of size at most B H^(nD). The same bound holds
for P', P''. QED.

This is the form a Liouville step uses. It is what l3's section 1 calls the norm proof. For
gamma = alpha + beta r0 != 0 with r0 irrational, gamma * conj(gamma) = alpha^2 - beta^2 q0 is a
nonzero rational with a bounded denominator. So |gamma| >= 1/(den * |conj(gamma)|). For d_4 at the
worked start the program checks that the trace and the norm have denominators dividing the leading
coefficient 6150400 of the integer polynomial.

**Corollary 7.2 (on HEIGHT).** h(d_k(x)) <= c_k (1 + log H(x)) for the absolute logarithmic Weil
height, with c_k = e_k + log C_k + (1/2) log 2K + O(1). For d_4 at the worked start,
h(d_4) <= (1/2) log(6150400 + 33691680 + 45577161) < 10.1 (Mahler-measure bound, HEIGHT). A general
explicit c_k needs the degree of R_k, which is not computed for k > 4.

## 8. What S1 may now use

- **Every rung has an algebraic truncated gap P_N, of bounded degree, for every rational start whose
  last outward leg is the first one.** (P_N is the N-term truncation of the asymptotic series of D.
  The true gap differs from it by a remainder O(S^(-(N+1)/2)) that this leaf does not control. That
  remainder bound is part of J-SCHEME. So P_N is not the gap itself.) Conditional on J-SCHEME and J-OUTER, P_N is in Q(r0, sqrt(2KS)) for every
  N, and its coordinates have polynomial height (Proposition 7.1). This replaces "rungs 4 to 18
  only" and the Baker-type step of the previous attempt. Neither is needed.
- **Theorem D's integer floor becomes a norm over a field of degree at most 4.** For r0 rational
  it is Theorem D's own field Q(sqrt(2KS)).
- **For l3.** Its use of L2a, L2b and OBS3 (for the effective form) can be replaced by Theorem L2.
  The effective threshold then needs only C_k and e_k of Proposition 7.1.
- **For l1.** Its ring can be shrunk from Q(m)[sqrt(2K), 1/nu] to Q(r0)[sqrt(2K)], and CHART is
  removed formally (section 5). I edited neither file.
- **Not changed.** J-SCHEME is the same kind of statement as l1's NF_N, and it is still open: the
  remainder bound on the infinite horizon. Starts whose last outward leg comes after a return
  (GL) are not touched. Theorem L2 says nothing about whether any rational start has Delta = 0.
  It says only that every finite rung is a polynomial identity over a field of degree at most 4.

## 9. Summary of what is open

`uv run chemlean --sorries` on the program lists exactly three:

- `the_regularised_lie_series_is_the_asymptotic_series_of_the_critical_energy` (J-SCHEME);
- `the_secular_integrals_along_the_outer_parabola_stay_in_the_field_without_logs` (J-OUTER);
- `height_of_sums_products_and_inverses` (HEIGHT, Weil form only).

The previous attempt's sorries OBS3, CIRC-ALL and DEG-k are gone. OBS3 cannot affect any d_k
(section 5). CIRC-ALL is a corollary (section 0, item 6). DEG-k is replaced by Proposition 7.1,
which needs only that R_k is fixed for each k, not how its degree grows.

The hand joins J-REC, J-INV and J-MON are listed at the top. Not run:
`general_theorem.chem.py --sorries` (no file outside this pair was touched), ruff, pytest.
