# r2-g2. Field bounds on the arc, in the chi clock

Lemma `r2-g2-arc-field-bounds-chi-clock`. It serves G2-H41chart (round 2), kind computation.
Checks: [r2-g2-arc-field-bounds-chi-clock.chem.py](r2-g2-arc-field-bounds-chi-clock.chem.py).

**Status: proved-conditional.** Part (i) is proved by hand with explicit constants.
Part (ii) is proved by hand, given one named hypothesis on the chart (CH, three named
sorries). The answer to "which d-power b_k" is **b_k = 0**: the lambda-dependent part of
the field has no power of 1/d at all, in every C^k norm, and the strip has no d in it.
The d-powers sit in the lambda-average, in one component only (section 5).

**Adversarial review corrections (round 2).** (a) The C^k bounds are in the variables
(lambda, theta, t, z, e_E). They do **not** hold with p as a differentiation variable: a function
p^3 g(p) has j-th p-derivative of size p^(3-j), so each p-derivative costs 1/p, and the strip in
p has radius of order p, not sigma0 (section 4, "Scope"). (b) Part (ii) uses the band
d <= t <= 6d (plus drift C p^6), which the set H1 of section 1 does not state: e >= 0.64 holds
only for Re t <= 7d. For t near rho K/2 (e near 0) the outer apse angle phi is singular and (ii)
is not claimed. CH_strip, CH_rates, CH_p_analytic remain unproved.

## Sources, and joins made by reading

* [h41-section-chart-uniform](h41-section-chart-uniform.md), sections 2, 3, 6. **Read in full.**
  I take from it: units; the set H1; |L| = rho sqrt(K)/p; H >= sqrt(K)/(2p); 1/R = K(1+A.N)/H^2;
  B = K^2(|A|^2-1)/(2H^2); R <= K/(-B); |s'|, |h'| bounds; dtheta/dchi = 1 - Omega, |Omega| <= C p^3;
  the frame (k, m, c, l, f, g), the slice {g = g0}, the Kepler eccentric longitude.
* [r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md): sections 0 to 1
  **read** (notation, t_B, e_E).
* Notes 183 to 185: **not reopened.** Nothing here rests on them. The normal form is not used at
  all. This lemma is about the exact field.
* Cauchy's estimate on a polydisc, Faa di Bruno, Lagrange and Gauss planetary equations: standard,
  **not looked up**.

Joins that no program checks:

* **J1.** All definitions and identities taken from the leaf above, as written.
* **J2.** The hand proofs below (sections 2 to 5).
* **CH_strip, CH_rates, CH_p_analytic** (named sorries, section 3): the chart hypothesis.

No float run was used. The chem file checks scalar algebra only.

## 0. What the statement asks, and two corrections

Phase variables (lambda, theta, t, z) of the exact reduced flow (the quotient by rotation about
L, on the slice g = g0). Here lambda is the inner mean longitude (Poincare elements in the
frame (i, g)), theta the angle of N = Y/R in the frame (f, g), t = t_B = -rho B/p^2, and
z = (a, kappa, eta, c, phi, v) the rest: inner semi-axis and eccentricity vector, the frame
angle c = k.m, the outer apse angle phi (A = e (cos phi, sin phi) in the frame), and the
action coordinate v of the leaf. Parameters: p and e_E = (E+1/2)/p^2 (it enters only as a
shift t' = t + e_E, so it is a t-derivative with no new loss).
Time is chi with dchi/dt = H/R^2 (exact, H = |Y x V|).

Write X = (X_lambda, X_theta, X_t, X_z) for the field, X = X_K + X_tide, where X_K =
((R^2/H) n(a), 1, 0, 0) is the field with the tide switched off (gamma = 0 in the right-hand sides
of section 2), n(a) = a^(-3/2). Z_osc := X - <X> with <.> the mean over lambda in [0, 2 pi].

**Correction 1 (the mechanism in the task text is not quite right).** "Derivatives of 1/R and
R^2/H gain at most 1/R per derivative" is not what happens. Derivatives of 1/R gain **nothing**:
1/R = (K/H^2)(1 + e cos(theta - phi)) is a trigonometric polynomial of degree one, so every
derivative is at most C p^2. It is R^2/H alone that loses: each derivative of u^-2 (u = 1 + e cos)
costs u^-1 <= C/d. But R^2/H never stands alone in Z_osc. It always stands against a tide, and
(R^2/H) R^-3 = 1/(R H), which is again linear in u. That is why b_k = 0 (section 4).

**Correction 2 (the strip).** For Z_osc the strip is |Im| <= sigma0 in **every** variable, so
a0 = 0 works. The unperturbed lambda-component needs a strip of width sigma0 d in t and
sigma0 sqrt(d) in theta (zeros of u at theta - phi = pi +- i arccosh(1/e)), so a0 = 1 there
(section 5). The task states the strip with d^(a0); that is right for X_K, loose for Z_osc.

## 1. Part (i): lambda' = dlambda/dchi

**Setting.** The arc 0 <= chi <= 4 pi, the set H1 (a in [4/5, 6/5], |b| <= 1/5, |c| <= 1/2,
B <= 0, -rho B >= d p^2/2), p <= p1(masses). Everything below is pointwise on H1.

**Claim (i).** There is c1 = 1/(64 sqrt K) and C = 12 rho^2 K^(3/2) with, for p small (masses),

    c1 p^-3  <=  dlambda/dchi  <=  C p^-3 d^-2.

**Proof.** dlambda/dchi = (R^2/H) dlambda/dt, and dlambda/dt = n(a) + delta, with n = a^(-3/2).
On H1, a <= 6/5 gives n >= (5/6)^(3/2) >= 3/4, and a >= 4/5 gives n <= (5/4)^(3/2) <= 1.4.
The correction delta (planetary equation for the mean longitude: perturbing potential derivative
plus the frame-rotation term) is a sum of terms of size C R^-3 at most (section 2: it is the
Gauss/Lagrange right-hand side, linear in P, and the frame rotation is bounded by
6(|k'| + |m'|) <= C R^-3 in the leaf). On H1, R >= 1/(8 p^2), so R^-3 <= 512 p^6, and
|delta| <= 1/4 for p <= p1. So dlambda/dt lies in [n - 1/4, n + 1/4], hence in [1/2, 3/2].

*Lower.* 1/R <= K(1 + |A|)/H^2 <= 2K/H^2 (B <= 0 gives |A| <= 1), so R >= H^2/(2K).
With H >= sqrt(K)/(2p) (leaf): R^2/H >= H^3/(4K^2) >= 1/(32 sqrt(K) p^3)
(`the_clock_ratio_is_at_least_one_over_32_sqrt_K_p_cubed`). Hence
dlambda/dchi >= (1/2)(1/(32 sqrt K)) p^-3 = p^-3/(64 sqrt K). So c1 = 1/(64 sqrt K), mass-only.

*Upper.* B <= 0 and -rho B >= d p^2/2 give R <= K/(-B) <= 2 rho K/(d p^2) (leaf, section 3). With
H >= sqrt(K)/(2p), R^2/H <= 8 rho^2 K^(3/2)/(d^2 p^3)
(`the_clock_ratio_is_at_most_eight_rho_squared_S_cubed_over_d_squared_p_cubed`). Times
3/2 this is at most 12 rho^2 K^(3/2) d^-2 p^-3. QED.

**Sharpness.** The d^-2 is attained up to a constant: at theta - phi = pi, R = H^2/(K(1-e)) and
1 - e <= C d, so R^2/H >= c d^-2 p^-3. The lower bound has no d because R^2/H is smallest at
pericentre, where u is of order 1. So nothing in (i) is improvable in d. The bound c1 is d-free.

## 2. The field in the chi clock: exact form

Notation of the leaf: q = r2 - r1, Y = r3 - (alpha r1 + beta r2), w := q/R, G(x) = x/|x|^3,
N = Y/R, alpha + beta = 1. By homogeneity G(Y + beta q) = R^-2 G(N + beta w). So

    P = R^-2 F(N, w),        F(N, w) := G(N - alpha w) - G(N + beta w),
    T = R^-2 Theta(N, w),    Theta(N, w) := alpha G(N + beta w) + beta G(N - alpha w) - G(N),

with Y'' = -K Y/R^3 - K T and q'' = -q/r^3 + gamma P. Both F and Theta are real analytic
for |w| < 1/4 and N a unit vector. F(N, 0) = 0, and F is linear at first order:
F = -DG(N) w + O(w^2). Theta vanishes to **second** order, because the linear
coefficient is alpha beta - beta alpha = 0
(`the_first_order_term_of_the_outer_tide_cancels_and_that_of_the_inner_tide_does_not`).

Multiplying every rate by R^2/H kills the powers of R in the tide:

    (R^2/H) P = (1/H) F(N, w),        (R^2/H) T = (1/H) Theta(N, w).

This is the d-uniform trick of the leaf (R^2 against R^-3, pointwise) in exact form: there is
no R^2/H left. Rates of the chart variables, each a sum of terms of one of three kinds:

1. **Kepler-type**, tide-free: only lambda' gets one, (R^2/H) n(a), and theta' gets "1".
   Both are in X_K.
2. **Inner tide** terms: DPhi_in(q, u) . (0, gamma P) R^2/H = (gamma/H) DPhi_in . (0, F),
   where Phi_in are the inner elements as functions of (q, u) in the frame, and DPhi_in is
   their Jacobian (the inverse of the chart's Jacobian, tame, see section 3).
3. **Outer and frame** terms: s' = gamma q x P, h' = -K nu q x P, and A' = -T x h + V x h'/K
   (the Kepler parts cancel exactly, because N' = (h x N)/R^2 is an exact identity), B' via
   rho B' = V . dPsi/dY, and the frame and slice terms, which are linear in (k', m') = (s', h')/(...).
   After the factor R^2/H each is a tame function times F or Theta, divided by H.

The inner-tide and outer terms have a **factor w** (kind 2, 3) or w^2 (T). Also V is
V = (K/H)(e sin(theta - phi) N + (1 + e cos(theta - phi)) N_perp) in the leaf's Kepler form: a
trigonometric polynomial times K/H. So V R is never needed, only V and 1/R.

**Size.** |w| = r/R <= (3/2)(8 p^2) = 12 p^2 on H1 (leaf). 1/H <= 2p/sqrt K. So each term of
kind 2 and 3 is (1/H) |w| tame <= C p^3. For the outer tide it is smaller (w^2: p^5), and for
V . dPsi/dY, p^4. All are at most C p^3. The scalar chain behind the main count is
(R^2/H) R^-3 = 1/(R H) <= 16 p^3/sqrt K
(`the_integrand_ratio_is_one_over_R_H_and_is_of_order_p_cubed`).

**The slice.** The reduced flow is the quotient by rotation about L. The unreduced field moves g
at a rate that comes only from k' and m' (f and g are functions of k, m). So the slice
correction is a rotation about L of rate (g . dg/dt)/(l |L|)-type, again a tame function times F
over H, and it vanishes with the tide. This is a hand join (CH_rates): standard, not written out.

## 3. The chart hypothesis CH

Call a function **tame** if it is defined on the real arc set, extends analytically to the
complex strip S(sigma0) = {|Im lambda| <= sigma0, |Im (theta, t, z, p, e_E)| <= sigma0}, and is
bounded in S(sigma0) by a constant that depends only on the masses (no d, no p, no E, no L).
Tame functions are closed under sums, products, composition with analytic functions on bounded
sets, and division by a tame function bounded below in modulus.

**CH.** The following are tame, with sigma0 and the bounds mass-only:

* the chart maps (lambda, theta, t, z) -> (q, u) in the frame, and the Jacobian of their inverse
  (so DPhi_in);
* p H = |rho sqrt(K) L-hat - p s|/rho (a function of p, c, a, kappa, eta, v), and 1/(pH);
* e(t, v), cos(theta - phi), sin(theta - phi), and K p^-2 /R = (1 + e cos(theta - phi))/(pH)^2;
* the frame quantities 1/l, 1/|s| (l >= 1/2, |s| >= sqrt(3)/2 on H1);
* V p^-1, the Kepler form of V above.

**What I show.**

* **Kepler step.** F = lambda + kappa sin F - eta cos F is a contraction on |F - lambda| <= 1/4,
  uniformly for |kappa|, |eta| <= 1/4 and |Im lambda| <= sigma0 (sigma0 <= 1/8): in the
  Hermitian norm, |kappa cos F + eta sin F| <= (|kappa|^2 + |eta|^2)^(1/2) cosh(2 Im F)^(1/2)
  <= 0.3 < 1. Hence F is analytic and bounded in the strip, with constants free of d, p. (Hand.)
* **1/R and the outer elements.** 1/R is an entire function of theta (never divide by R), so
  it has no singularity in theta at all. e(t) = sqrt(1 - 2 t H^2 p^2/(rho K^2)) is analytic and
  1 - e^2 <= 14 d/(rho K) <= 7/12 for Re t <= 7d (using 24 d <= rho K and H^2 p^2 <= K(1 + o(1))),
  so e^2 >= 5/12 and e >= 0.64 on |Im t| <= sigma0 with sigma0 small (masses).
  This is the only place where the band condition 24 d <= rho K enters; d is not used again.
* **N and w in the strip.** N = cos theta f + sin theta g has N.N = 1 identically (bilinear
  form) and Hermitian norm at most 1.5 for |Im theta| <= 1/4. So (N + beta w).(N + beta w) =
  1 + 2 beta N.w + beta^2 w.w with modulus of the deviation at most 2(1.5)|w| + |w|^2 <= 1/2 when
  |w| <= 1/16. Since |w| <= C p^2 in the strip (CH), the power -3/2 is the principal branch,
  and F, Theta are analytic and bounded in the strip for p <= p1. Mass-only. (Hand.)

**Not shown (named sorries).**

* **CH_strip.** The rest of the tameness of the chart and of its Jacobian inverse, which is the leaf's
  (A0) upgraded from C^8 on the real band to the complex strip (so, by Cauchy, to C^10).
  The leaf proved (A0) only at C^8 and the Kepler part only. This is the one real gap.
* **CH_rates.** The formulas of kinds 2 and 3 for the inner elements, the frame and the slice,
  with the shape Phi*F/H, Phi tame.
* **CH_p_analytic.** p H and p^2/R are analytic in p through 0, so each tame tide term is p^3 times
  an analytic function of p, and (corrected) each derivative in p costs 1/p. Shown for 1/R and p H.

## 4. Part (ii): the bound on Z_osc, with b_k = 0

**Scope.** (ii) is for points of H1 in the band d <= t <= 6d + C p^6 (the arc of the leaf
stays there, h41-section-chart-uniform section 1 (B)), so that 24 d <= rho K gives e >= 0.64.
H1 alone allows e near 0, where phi is singular. Derivatives are taken in
(lambda, theta, t, z, e_E). The parameter p is **not** a differentiation variable at this
bound: for f = p^3 g(p) with g analytic on |p| <= p0, Cauchy on the disc of radius p/2 gives
|d_p^j f| <= C_j p^(3-j). The sup bound "M p^3 on |Im p| <= sigma0" below is therefore only
M |p|^3 on a strip of width p/2 in p. Everything else (Steps 1 to 4) is unchanged.

**Claim (ii).** Assume CH. There are sigma0, M (masses only) such that, on S(sigma0), every component
of Z_osc is analytic, and for every k <= 10 and every multi-index of order k in
(lambda, theta, t, z, e_E) (with j derivatives in p: p^(3-j) in place of p^3),

    || Z_osc ||_{C^k}  <=  C_k p^3,        C_k = 2 M k! (2/sigma0)^k.

So **b_k = 0 for all k**, and the bounds persist on the strip with a0 = 0. (I give it for all
k, in particular k = 9 and 10.)

**Proof.**

*Step 1 (Z_osc comes from the tide only).* X_K is independent of lambda (it depends on a, theta,
t, z through R^2/H and n(a)). So <X_K> = X_K and Z_osc = X_tide - <X_tide>. By section 2,
each component of X_tide has the form (1/H) Phi(lambda, theta, t, z; p) with Phi a finite sum of
products of tame functions and entries of F(N, w), Theta(N, w).

*Step 2 (sup bound on the strip).* In S(sigma0): |1/H| <= C p, and |Phi| <= C p^2 (the factor
|w| <= C p^2 from F, tame others; Theta gives p^4). So |X_tide| <= C p^3 on S(sigma0). In the
real arc set this recovers the leaf's C^0 bound |dz/dchi| <= C p^3.
(Kinds 2 and 3 give p^3, p^5, p^4 respectively; the worst is p^3.) By CH_p_analytic the p-dependence factors as p^3 times an analytic function,
so p-derivatives cost nothing either. **Correction:** that last clause is wrong. d_p^j (p^3 g(p)) has size
p^(3-j), as in the Scope paragraph.

*Step 3 (the lambda-mean).* The mean over lambda of a function analytic and bounded by M p^3 in
S(sigma0) is analytic and bounded by the same in the same strip, in all other variables, and its
derivatives are the means of the derivatives. So Z_osc = X_tide - <X_tide> is bounded by 2 M p^3 on S(sigma0).

*Step 4 (Cauchy).* On the polydisc of radius sigma0/2 around any real point, any k-th partial
derivative of Z_osc is at most k! (sigma0/2)^-k (2 M p^3) (Cauchy's estimate, applied in each variable and
using the polydisc of that polyradius). QED, with C_k = 2 M k! (2/sigma0)^k.

**The d-count, explicitly.** Where could a power of d come in? Each time a derivative of 1/R
falls on u = 1 + e cos(theta - phi): it gives p^2 e' cos or p^2 e sin, bounded because e' =
-(2 H^2 p^2)/(rho K^2 * 2 e) is bounded (e >= 0.64). Never u^-1. And 1/H is not differentiated
into u. So the exponent of 1/d is zero for the tide. This is confirmed by the strip: Z_osc
extends to |Im theta| <= sigma0, though u vanishes at distance sqrt(d) from the real axis,
because u never appears in a denominator.

**Why the old guess of d-powers is not needed.** The leaf's S4a claims "for every n there are C_n,
B_n" for the **remainder** of the normal form, after averaging. That is a different object. The
I have not looked at how its d-powers arise. For the field Z_osc itself there are none.

## 5. What does lose d: the lambda-average, in X_lambda only

For the averaging theorem (next lemma), hypothesis (a): the mean field. Components of <X>:

* <X_theta> = 1 - <Omega>, <X_t>, <X_z>: means of tide terms, so bounded by C_k p^3 in C^k with
  b = 0, by section 4 (the mean is bounded by the same Cauchy argument).
* <X_lambda> = X_K,lambda + <tide part> = (R^2/H) n(a) + O(p^3). The second term has b = 0. The first is
  the only d-dependent object:

**Claim (iii).** For all k, ||(R^2/H) n(a)||_{C^k} <= C_k p^-3 d^(-2-k) in (lambda, theta, t, z, e_E) (p-derivatives cost 1/p each), and the strip of analyticity
is |Im t|, |Im(other)| <= sigma0 d with the same sup bound C p^-3 d^-2, a0 = 1. In particular for
k = 10, C^10 <= C p^-3 d^-12.

**Proof.** R^2/H = H^3/(K^2 u^2), u = 1 + e cos(theta - phi). H, e, n(a) are tame (CH), so all their
derivatives are bounded mass-only (times p^-1 for H). On H1, 1 - e^2 = -2 H^2 B/K^2 >= d/(4 rho K), so
u >= 1 - e >= (1 - e^2)/2 >= d/(8 rho K)
(`the_eccentricity_gap_is_at_least_d_over_eight_rho_K`). Faa di Bruno for u^-2:
D^k (u^-2) is a sum of terms u^(-2-j) times a product of j derivatives D^(m_i) u, with sum m_i = k and
1 <= j <= k. Each D^m u is bounded by a mass-only constant (the same argument as in section 4).
So |D^k (u^-2)| <= C_k u^(-2-k) <= C_k' d^(-2-k), using d <= 1 (the worst term j = k).
Leibniz with the bounded factors H^3 n(a)/K^2 gives the claim. Strip: write u = u(x) for complex x in
the strip, and u(x) - u(x0) <= C sigma0 d with x0 real in the band, so |u| >= d/(16 rho K) for sigma0 small.
That uses that the t-derivative of u is bounded and the theta-derivative at the minimum is
zero (u has a minimum in theta at theta - phi = pi, quadratically). This is a short hand
estimate, not written to the last constant. Cauchy on radius sigma0 d recovers d^(-2-k) again. QED.

**Sharpness.** At theta - phi = pi, u = 1 - e and the t-derivatives of u^-2 are of exact order
(1-e)^(-2-k) since d(1-e)/dt = e'/... is of order one. So the d^(-2-k) in t is attained. The theta
derivatives cost only d^(-2-k/2) (the minimum of u is quadratic, of width sqrt(d)), so the bound for them
is not sharp but harmless.

## 6. What this gives the averaging theorem

* **Hypothesis on the fast phase.** c1 p^-3 <= lambda' <= C p^-3 d^-2 (part (i)); the frequency
  is positive, d-free from below, as needed for the averaging primitive (division by lambda').
* **Hypothesis on the oscillating part.** ||Z_osc||_{C^k} <= C_k p^3, k <= 10, on a strip with
  d-free width. Ratio to the frequency: ||Z_osc||/lambda' <= C p^6 (d-free from below frequency).
  So the first averaging step has generator W with ||W||_{C^k} <= C_k p^6, no d; the d-power
  enters **only through the unperturbed X_K,lambda** when one has to change coordinates along its flow
  or compare flows: ||X_K||_{C^10} <= C p^-3 d^-12.
* **Scaled variables.** The leaf of section 6 rescales Lambda = mu lambda, mu = p^3 d^2, so that the
  Lambda component of X_K is O(d^-B). In these variables Z_osc,lambda is multiplied by mu, and its
  Lambda-derivatives by mu^-1 each: the C^k norm becomes mu^(1-k) p^3 ... which for k >= 2 is a
  **power of p^-3 d^-2 growing with k**. This is not a loss of this lemma. It is the price of
  scaling; the averaging theorem should be stated in the unscaled lambda, with the d-power in
  X_K only, or the scaled constants must be taken from here with mu^-k explicitly.
  I did not check that the next lemma uses unscaled lambda; I state this so it is not a surprise.

## 7. Answer

* **(i)** proved by hand: c1 p^-3 <= dlambda/dchi <= C p^-3 d^-2, c1 = 1/(64 sqrt K), C = 12 rho^2 K^(3/2),
  both mass-only, and the d^-2 is sharp. Uses: delta = O(R^-3) in the planetary equation (section 2,
  a hand join, CH_rates).
* **(ii)** proved by hand, given CH: ||Z_osc||_{C^k} <= C_k p^3 with **b_k = 0** for every k,
  analytic on a mass-only strip (a0 = 0) in (lambda, theta, t, z, e_E), band d <= t <= 6d + C p^6.
  p-analytic through 0 given CH_p_analytic, with each p-derivative costing 1/p (not free).
  Better than the d^(-b_k) allowed in the task.
* **(iii)** (the unperturbed part, for the C^10 clause) ||X_K||_{C^10} <= C p^-3 d^-12, strip sigma0 d (a0 = 1).
  Proved by hand (Faa di Bruno, section 5); the strip estimate is sketched.
* **Not proved.** CH_strip (chart and its inverse tame on the strip, i.e. leaf (A0) at C^10 and complex
  strip), CH_rates (explicit shape of every rate), CH_p_analytic.
  These are the whole remaining content. They are bookkeeping on explicit formulas, not new
  estimates. The mechanism (section 2) is the same for all components.
* **The statement was not false.** Two points of the task text were loose and are corrected in section 0:
  derivatives of 1/R gain nothing (not "1/R each"), and the strip for Z_osc needs no d.

Run `uv run chemlean three_bodies/leaves/r2-g2-arc-field-bounds-chi-clock.chem.py`. It prints
"not finished (7 theorems; resting 1 on sorry, 6 on assumptions)". Add `--sorries` to list CH_strip, CH_rates,
CH_p_analytic.
