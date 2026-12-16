# c3-p2-s1-l1. The critical-shot energy expansion

Serves node P2 of `LEAF_B.md`, strategy S1 (gap ladder). Kind: new-math.
Status: **reduced.** The lemma as posed is wrong in four places (section 0). The corrected
statement (section 1) is proved from H16, J5 to J9 and one named sorry, NF_N (the remainder bound
of a finite-order normal form). A second sorry, CHART, covers the regularity of the coefficients
at zero inner eccentricity. Everything else is shown, by hand or by the program.
Program: [the checks](c3-p2-s1-l1-critical-energy-expansion.totum.py)
(25 theorems, 2 named sorries: NF_N, CHART).

## Joins by reading, and sources

- [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md): **read in full,** this
  session. Sections 5.2 (circle action), 6.1 (F', Q), 7 (Proposition D) are used. H16 and J1 to
  J9 are its hypotheses and joins, and they are mine too.
- [p2-rational-start-diophantine](p2-rational-start-diophantine.md): **read** sections 0 to 4
  (Proposition W, Theorem D, the F = 0 case). Sections 5 and later only skimmed.
- `b_shot_orbit.py` (`planar_phase`, the 3/64 and 27/128): **read.** Used as a check, not a source.
- r1-parabolic-asymptotics (time law, convergence of the inner elements): **not opened.** Used
  only through the statements quoted in the stable-manifold leaf (J2). The existence of the limit
  of the inner energy at infinity is that join.
- GMPS 2207.14351 (beyond-all-orders phase remainder): **not read, not even an excerpt.** Nothing
  here rests on it. This lemma does not need it: the remainder is polynomially small, which is
  all the ladder uses. No exponentially small claim is made.
- Classical averaging and Lie-series normal forms (Arnold, Neishtadt, Giorgilli): **not read.**
  Named only as where NF_N lives. NF_N is a sorry, not a citation.
- Hand joins no program checks:
  - (J1) to (J9) of the stable-manifold leaf, as stated there;
  - (K1) the energy identity of section 2 on the critical shot: the limit of the inner energy
    at infinity exists (J2) and the coupling tends to 0;
  - (K2) the formal Lie-series construction of section 5 (closure of the class, the field of
    coefficients). Hand proof, small, but unchecked beyond the scalar identities;
  - (K3) the order table of section 6 (exponents), checked as arithmetic only;
  - (K4) the shapes of the first inner-phase term (section 4), checked against `planar_phase` and
    against float shots (section 7).
- The program checks: F' = 2V.T; the mass identity m3 mu_in / mu_out = K mu_in / m; the exact orbit
  mean of q q for three eccentricities and its polynomial form in spin and Laplace vector; the
  closed form of the leading coefficient; the circular 1:3 numbers 9/16, +3/64, 27/128; the
  Jacobian cancellation; the antiderivative step; the order table; the log bookkeeping.
- Float runs (section 7) are evidence only. They are not in the program.

## 0. What is wrong with the lemma as posed

Write F(0) = R'^2 + |h|^2/R^2 - 2K/R at the section, as in the lemma. Write D = S F(0), the
quantity called F in p2-rational-start-diophantine (D = S w - 2K, with w = |V|^2).

1. **The index is off by two.** Proposition D of the stable-manifold leaf gives F(0) = O(S^-3). So
   in F(0) = sum a_k S^(-k/2) the coefficients a_4 and a_5 are zero, and the first one is a_6. The
   sum starting at k = 4 is correct for **D = S F(0)**, not for F(0). "a_4 is the averaged
   quadrupole work" is true for D. For F(0) it is false (a_4 = 0).
2. **The sign.** The critical value is **+3/64** S^-2 in e0 = S v^2/12 - 1, not -3/64. In
   `planar_phase` the critical e0 is `3/64 / S^2` (the code subtracts it: `mean = e0 - 3/64/S^2`).
   Physically the in-plane quadrupole adds attraction, so the start with e0 = 0 returns, and the
   critical speed is a little larger than sqrt(2K/S). The program checks 9/16 for D and
   (9/16)/12 = 3/64. Float shots agree (section 7).
3. **The coefficients are not in Q(m1,m2,m3).** Two irrationalities enter: sqrt(2K) (through
   v = R'(0) = sqrt(2K/S)(1 + ...), so odd powers of S^(-1/2)) and 1/nu = a^(3/2)/sqrt(m) (from
   dividing by the inner frequency in each integration by parts). The ring is
   Q(m1,m2,m3)[sqrt(2K), 1/nu], with nu^2 a^3 = m. For the circular 1:3 binary nu = 2, but
   sqrt(2K) = sqrt(12) is not rational. The first two coefficients (d_4 and d_6 below) are in
   Q(m) with no root at all.
4. **Polynomial in cos E0, sin E0 is chart-bound.** The eccentric anomaly is undefined at
   ecc = 0. The coefficients are rational (not polynomial) in the inner invariants, with powers
   of ecc and |s| in the denominator (they come from dE/dG). They are real analytic functions of
   the Cartesian inner state wherever the circle action is free (J5). That regularity is the sorry
   CHART.
5. **v is not a free coordinate.** On the critical shot v^2 = 2K/S - |b|^2/S^2 + F(0) is fixed by
   the data and S. If x contained v, the expansion would be ambiguous (F(0) is itself a
   polynomial in x). The coefficients depend on d = (y, e, b) and the masses only. v is
   eliminated by the formula above.
6. (Not an error, a warning.) "No log S": true for the coefficients of F(0). The inner **phase**
   along the shot does drift like log R (section 6), and the proof must keep that out of F(0).

## 1. The corrected statement

**Lemma L1 (corrected).** Assume H16 and J1 to J9 of the stable-manifold leaf, and NF_N. Let
d = (y, e, b) be in the compact family, S >= S0, and the shot critical (v = v*(d; S)). Let
mu = m1 m2 / m, K = m + m3. For every N >= 4:

    S F(0) = sum_{k=4}^{N} d_k(d) S^(-k/2) + rho_N,   |rho_N| <= C_N S^(-(N+1)/2),

and then F(0) = (1/S) sum d_k S^(-k/2) + O(S^(-(N+3)/2)). Moreover:

- (a) d_5 = 0. The nonzero indices that occur are k = 4, 6, 7, 8, 9, 10, ... (section 6).
- (b) **d_4 = (K mu / m) <3 (q.e)^2 - q^2>** where < > is the mean over the inner Kepler orbit:

      d_4 = (K mu a^2 / (2 m)) [ 1 - 6 |A|^2 - 3 (s.e)^2 / (m a) + 15 (A.e)^2 ],

  with a the semi-major axis, s the spin q x u, A the Laplace vector (|A| = ecc), e the outward
  unit vector at the section, m = m1 + m2. All inside Q(m1,m2,m3)(a, s, A, e). d_4 does not
  depend on the inner phase. For the circular 1:3 binary in its plane d_4 = 9/16, which is +3/64
  in e0 units.
- (c) The inner phase enters first at d_7, and only through boundary terms at t = 0: cos and sin
  of multiples of the initial angle, divided by powers of nu. For the circular 1:3 binary
  d_7 S^(-7/2) = (81/32) x y v S^-3 (in D = S F units, v = R'(0)), which is 27/128 x y v S^-3 in
  e0 units, the value in `planar_phase`.
- (d) Each d_k is a polynomial in the components of e, b, in cos and sin of integer multiples of
  the initial eccentric anomaly (ecc > 0 chart), and in a, a^-1, ecc, |s|^-1, and nu^-1, with
  coefficients in Q(m1,m2,m3)[sqrt(2K)]. After eliminating v, the powers of sqrt(2K) that occur
  are bounded by k. Bounded degree: each d_k is an algebraic number of degree at most
  2^3 over the field of the rational start's invariants. (Hand, K2.)
- (e) **No log S** in any d_k.

Part (e) and the shape of (d) are shown in section 5. Part (b) is section 3. Part (c) is section 4.
The existence of rho_N with that size is NF_N (section 2).

## 2. The route: energy conservation, not integration along the orbit

The plan in the task integrates F' along the parabola. That works but is heavy. A shorter route
gives the same series with fewer places for error.

Write the Jacobi Hamiltonian H = E_in + (mu_out/2) F + W, where E_in = mu (|u|^2/2 - m/r) is the
inner Kepler energy, mu_out = m m3 / K, F is the lemma's F, and

    W = -m3 sum_i m_i (1/|Y + beta_i q| - 1/R),  beta_1 = m2/m, beta_2 = -m1/m.

H is conserved. On the critical shot F tends to 0 and W tends to 0, and E_in tends to a limit
E_in(inf) (J2, join K1). So, **exactly**,

    F(0) = (2 / mu_out) [ E_in(inf) - E_in(0) - W(0) ].        (2.1)

W(0) is an explicit function of the section data. The whole question is how far E_in(inf) is
from E_in(0). Two facts:

- With frozen inner orbit, the averaged coupling is a potential of Y. Its work along any outer
  path is a potential difference: V.D^2g[Q] = -d(Phi_Q)/dt with Phi_Q = (3 x.Qx - |x|^2 tr Q)/|x|^5.
  So the orbit integral of F' needs no outer time law, and the rotation of e and the factor
  R' drop out. This is why half-integer powers do not come from the quadrupole average.
- E_in(inf) - E_in(0) is the change of the inner action. Under a finite Lie-series average over
  the inner Kepler angle, the transformed action L-bar is conserved up to a remainder. L-bar(0)
  differs from L(y0) by explicit boundary terms at t = 0 (the generating functions, evaluated at
  the section). L-bar(inf) = L(inf) because the coupling vanishes.

**NF_N (sorry).** For each N there are near-identity canonical maps, built from the circle action
of J5 (smooth, free where s != 0), after which the inner angle is absent from H up to a remainder
whose angular derivative integrates along the critical shot to at most C_N S^(-(N+1)/2),
uniformly on the compact family. The small parameter is the ratio of the outer rate to nu, namely
R'/(R nu) ~ S^(-3/2), which only improves for larger R. The inputs are H16 (a), R >= c tau^(2/3),
and bounds on the derivatives of W, which are homogeneous: |D^n g| <= c_n |x|^-(n+2). This is
standard averaging with one fast angle, finite order, no resonance (only one inner frequency,
bounded below). It is not written out, and the statement used here is stronger than the usual
finite-time one: the horizon is infinite. It is closed by decay of the coupling. That is why it is
a sorry. It is not a proof that the infinite-horizon version holds.

So the lemma reduces to NF_N plus the explicit evaluation of (2.1), done next.

## 3. The leading coefficient (part b)

Expand W in multipoles, with Taylor remainder O(R^-(n+2)) after degree n (J2 of the diophantine
leaf, generalised by homogeneity). The dipole cancels, and sum m_i beta_i^2 = mu. The quadrupole is

    W_2 = -(m3 mu / 2) (3 (q.e)^2 - q^2) / R^3.

Drop E_in(inf) - E_in(0) at leading order (it is the oscillating part, smaller by S^(-3/2), section 4;
the mean part is zero, because the averaged potential does not involve the inner mean anomaly).
Then (2.1) gives F(0) = (m3 mu / mu_out) (3 (q.e)^2 - q^2) S^-3, and averaging the inner motion
the same way gives

    F(0) = (K mu / m) <3 (q.e)^2 - q^2> S^-3 + ...,

since m3 mu / mu_out = K mu / m (program). It agrees with the orbit-integral route: the direct
integral of F' = 2V.T along the outward ray gives the same, with the same (K mu/m).

**The orbit mean.** For a Kepler ellipse (exact in the program for ecc = 3/5, 5/13, 8/17)
<x^2> = a^2 (1 + 4 ecc^2) / 2 along the major axis, <y^2> = a^2 (1 - ecc^2)/2, <xy> = 0, so

    <q q> = (a^2 / 2) [ (1 - ecc^2) I - s s / (m a) + 5 A A ],

using |s|^2 = m a (1 - ecc^2). It is polynomial in s and A. Then

    3 e<qq>e - tr<qq> = (a^2 / 2) [ 1 - 6 ecc^2 - 3 (s.e)^2/(m a) + 15 (A.e)^2 ]

(program, as an identity in unknowns). This is d_4. Special cases: in the plane along the major
axis it gives (a^2/2)(1 + 9 ecc^2), checked exactly. Circular, in the plane: (K mu / m)(a^2/2) =
6 (3/4)/4 /2 = 9/16, and (9/16) / (2K) = 3/64, positive.

For a circular orbit seen from the pole, (s.e)^2 = m a (|s|^2 = m a), the bracket is 1 - 3 = -2,
so d_4 < 0: the polar start needs a *smaller* speed. The sign of d_4 depends on the orientation.
Where d_4 = 0 (the "magic angle" cancellation of the diophantine leaf, a codimension one set of d)
the next terms decide. That is exactly where the ladder has to go on.

## 4. The first inner-phase term (part c)

Write the oscillating part of the quadrupole for a circular orbit of radius r in its plane: the part
of 3 (q.e)^2 - q^2 with zero mean is 3 (r^2/2) cos(2 (theta - phi)), theta the inner angle, phi the
direction of e. The radial tidal force is T_R = -(K mu / (2m)) e.D^2g[q,q], and
e.D^2g[q,q] = 3 R^-4 (3 (q.e)^2 - q^2) (homogeneity, Euler's relation). So

    F^osc(0) = -int 2 R' T_R^osc dt = (K mu / m) (9 r^2 / 2) int R' R^-4 cos(Psi) dt,  Psi = 2 theta - 2 phi.

One integration by parts, Psi' = 2 nu + small, boundary term at t = 0 only (the one at infinity
is zero, A = R' R^-4 -> 0):

    int A cos Psi dt = -A(0) sin(Psi_0) / (2 nu) + int (A'/(2 nu)) sin Psi dt.

The remainder integral is smaller by A'/(nu A) ~ R'/(R nu) ~ S^(-3/2). With theta_0 = 0,
sin Psi_0 = -sin 2 phi_0 = -2 x y, and A(0) = v S^-4:

    F^osc(0) = (K mu / m) (9 r^2/2) (x y v S^-4) / nu.

For the 1:3 binary (K mu / m = 9/8, r = 1, nu = 2): (81/32) x y v S^-4 in F, so
(81/32) x y v S^-3 in S F, and 27/128 x y v S^-3 in e0 (all checked in the program). This is the
`27/128 * x * y * speed / S**3` of `planar_phase`, derived here independently from the physics
(sign included, see section 7). The order is S^(-9/2) in F(0): gain 3/2 over the leading term. The
V_perp part of V contributes with b/S, one factor S^(-1/2) smaller, at S^-5 (section 6).

This is the content of "inner phase enters only as boundary terms at t = 0." For the exact
statement at all orders one needs the Lie series (section 5), whose generating functions are
those boundary terms, evaluated at the section.

## 5. The formal series: closure, field, and no log (parts d and e)

This section is the hand proof (K2). It does not use NF_N, only algebra.

**The class.** Use inner action-angle variables (L, G, H; M, g, h), M the mean anomaly. Let C be
the functions polynomial in cos E and sin E (E the eccentric anomaly, E - ecc sin E = M), with
coefficients rational in (L, G, H, cos g, sin g, ...), polynomial in e, 1/R, V.

1. **Tidal terms are in C.** W_n is a polynomial in q (degree n), and q is linear in cos E, sin E
   (q = a (cos E - ecc) A-hat + a sqrt(1 - ecc^2) sin E B-hat). Outer dependence is polynomial in
   e and 1/R. Coefficients (beta_i sums) are in Q(m1,m2,m3).
2. **Mean over M of an element of C is in the coefficient ring.** dM = (1 - ecc cos E) dE, and the
   mean over E of cos^i sin^j is a rational number (program).
3. **Antiderivative.** If f in C has zero mean over M, then int f dM = P(cos E, sin E) + c E where
   c is the M-mean of f. Subtracting c M and using M = E - ecc sin E, the bare E cancels and leaves
   c ecc sin E (program: `the_antiderivative_of_a_polynomial_has_no_bare_E_term`). So the
   zero-mean antiderivative is in C. No true anomaly and no bare E appear. The homological
   equation nu d chi / dM = -(W - W-bar) is solved inside C. One division by nu per step.
4. **Brackets.** For chi, phi in C the bracket in the pair (L, M) is
   (chi_E phi_L - chi_L phi_E) / D with D = 1 - ecc cos E: the dependence of E on L at fixed M
   cancels (program, Jacobian identity). The pair (G, g) has one dE/dG = sin E / D times a
   coefficient. So a bracket gives at most one power of 1/D, and one power of 1/D cancels
   exactly against dM = D dE in the next antiderivative. A bracket with H_out has no inner
   derivative at fixed M and no 1/D. So every integrand that gets integrated again lies in C
   over one 1/D, and the antiderivative returns to C. **The class is closed at every order.** A
   second power of 1/D would give the true anomaly f and a transcendental coefficient
   (f - M is not algebraic over the state). The cancellation in item 4 is what keeps it out.
   This is the one place a wrong sign or a missed term would break algebraicity, so it is the
   step a reviewer should check first.
5. **The ring.** The operations used are: products, Taylor in beta_i q / R, the bracket
   (derivatives in L, G, H, Y, P), division by j nu(L) (j a nonzero integer), division by
   integers, and V = R' e + (b/R) e-perp with R' = sqrt(2K/S - ...). So the coefficients lie in
   Q(m1,m2,m3)[sqrt(2K), 1/nu] over the invariants. Division by ecc and |s| comes only from
   dE/dG and from converting (G, g) to (A, s) (the chart issue, CHART).
6. **Solving for v.** (2.1) has F(0) on the left and, through the section momentum, on the right
   at order S^-9/2 and later only. Substituting v^2 = 2K/S - |b|^2/S^2 + F(0) and iterating once
   per order gives a unique formal series. The implicit dependence costs nothing at the orders
   shown.
7. **No log.** In this route F(0) is the value of an explicit finite sum at the section. No
   integral over R is taken. So no log S can come from d_k. (Program: the integrals that do appear
   have exponents -5/2 and -3/2, never -1.) A logarithm appears in the phase, not in F(0):
   theta' - nu(b_inf) ~ nu'(b) (b - b_inf) ~ R^(-3/2), dt ~ R^(1/2) dR, exponent -1, so
   theta(t) has a log R. The phase enters F(0) only through e^(i j theta) at t = 0, whose modulus
   is 1, and through the remainder, bounded by absolute values (NF_N).

Parts (d) and (e) of L1 follow, formally. The size of what is dropped is NF_N.

## 6. Order table (part a)

k is the index in S^(-k/2), for F(0) (add nothing; for S F(0) subtract 2).

| source | k in F(0) | k in S F(0) |
| --- | --- | --- |
| multipole n of W: R^-(n+1), n = 2, 3, 4, ... | 6, 8, 10, ... | 4, 6, 8, ... |
| first Lie bracket with H_out (outer derivative, factor R'/(R nu)) | 9, 12, ... | 7, 10, ... |
| same, with V_perp = b/S in place of R' | 10, 13, ... | 8, 11, ... |
| second-order inner brackets {chi_1, W} (S^-6) | 12 | 10 |
| shift of v by F(0) and b^2/S^2 | 10 and up | 8 and up |

The multipole averages of odd n vanish for a circular orbit and not otherwise. So the circular 1:3
binary has e0 = 3/64 S^-2 + (27/128) x y v S^-3 + O(S^-4): the same pattern as `planar_phase`,
whose error bound is 10^15 / S^4. The index 7 in F(0) (5 in S F) is empty (program). Hence d_5 = 0.
The index in S F counted from 4, in steps of 1/2, has a nonzero entry at 4, 6, 7, 8, ...

## 7. Evidence from float shots (not proof)

These were float runs, double precision, DOP853 with rtol 1e-13, full three-body Jacobi equations,
masses 1, 3, 2. A script in the session scratch area; not part of the repository. Shoot the speed
v until F = |V|^2 - 2K/R is 0 at R1 = 10 S (secant), then add back the predicted tail
d_4 R1^-3 (0.1 percent). Numbers are S^3 F(0). All are float estimates.

- Circular 1:3 binary, in the plane, e at +45 degrees and -45 degrees (x y = +1/2, -1/2):
  S = 40: 0.57958 and 0.54556. S = 80: 0.56859 and 0.55645. Mean: 0.56257 and 0.56252.
  Prediction d_4/... = 9/16 = 0.5625. Difference, predicted (81/32) v / S: 0.03466 (S = 40),
  0.012254 (S = 80). Measured 0.03402 and 0.012142. Ratios 0.9815 and 0.9909: the miss halves
  when S doubles, as an S^-1 relative correction should.
- Eccentric inclined inner orbit (a = 1, ecc^2 = 0.16, s.e and A.e both nonzero, b != 0),
  prediction from the closed form of part (b): 1.26257. Measured 1.28238 (S = 40), 1.27188
  (S = 80). Ratio 1.0157 and 1.0074. Again the miss halves: octupole at relative S^-1.

These support the sign, the factor K mu / m, the closed form in s and A, the 27/128 coefficient and
the claim that no S^-7/2 term sits between them. They do not test NF_N, or the claims about the
ring.

## 8. What this does for the S1 ladder

- **Keeps.** For a rational section state, the truncated defect P_N = S F(0) - sum_{k<=N} d_k S^(-k/2)
  is an algebraic number in a field of bounded degree (part d). The Liouville step can run. It
  needs a height bound for each d_k, not given here.
- **Changes.** The ring is not Q(m). It contains sqrt(2K) and 1/nu. When 2K S is a rational square
  the odd-order terms can be rational, and the stable-manifold leaf's remark about the exceptions
  of Theorem D holds at every order.
- **Needs a decision before the next rung.** d_4 can vanish on a codimension one set of d (for
  example (s.e)^2 = m a / 3 ... for circular inner orbits: 1 - 3 (s.e)^2/(m a) = 0). At such d
  the ladder goes on to d_6 (octupole, zero for circular), d_7 (phase terms). A rational start
  lying on all the zero sets is not excluded here.
- **Does not change.** Later outward legs after a return (GL) and the heights there remain open.

## 9. Verdict

| Part of the lemma | Verdict |
| --- | --- |
| F(0) = sum_{k=4}^N a_k S^(-k/2) + rho_N for the lemma's F | **Wrong index.** Holds for S F(0). For F(0) the sum starts at k = 6 |
| a_4 reproduces -3/64 | **Wrong sign and units.** +3/64 in e0, 9/16 in S F |
| coefficients polynomial over Q(m) | **False.** Need sqrt(2K) and 1/nu; rational in ecc, |s| in the chart |
| polynomial in cos E0, sin E0 | **True in the ecc > 0 chart** (formal, section 5). Across ecc = 0: sorry CHART |
| a_4 = averaged quadrupole work | **Shown** (section 3), closed form given |
| phase enters only by boundary terms at t = 0 | **Shown formally** (sections 4, 5); first at S F order 7 |
| no log S | **Shown** (section 5.7); the phase itself has a log R drift |
| remainder C_N S^(-(N+1)/2) | **Reduced to NF_N** |
| exponentially small remainder | not claimed, not needed |

## 10. The sorries

`uv run totum --sorries three_bodies/leaves/c3-p2-s1-l1-critical-energy-expansion.totum.py` lists:

- `the_normal_form_exists_with_a_remainder_that_is_integrable_along_the_critical_shot` (NF_N);
- `the_coefficients_are_regular_across_zero_inner_eccentricity` (CHART).

Not run: ruff, pytest, `general_theorem.totum.py --sorries` (the task forbids the full suite).

## 11. What is left

1. NF_N: write the finite-order normal form with an integrable remainder on the infinite horizon.
   The cleanest start is the Hamiltonian form of section 2, where the remainder enters dL-bar/dt only.
2. CHART: coefficients as analytic functions of (q0, u0) across ecc = 0.
3. Review of the bracket-closure step (section 5, item 4). If a 1/D^2 survives, f - M enters and the
   S1 ladder has transcendental rungs.
4. Height bounds for each d_k from a rational start (needed by the Liouville step, not done).
5. d_4 = 0 sets and the next rung there.
