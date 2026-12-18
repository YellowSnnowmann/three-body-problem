# m1o-reentry-same-pair-gap-floor: same-pair re-entry

Node M1 of `LEAF_B.md`, kind textbook. Status: **refuted as stated, and
replaced by a sharp corrected statement**.

- The claimed loss d - C S^-2 is **false**. Theorem B gives planar launches
  whose gap on the inward leg falls below d - c S^-3/2, with c > 0 fixed and
  S -> infinity.
- The corrected floor d' = d - C S^-3/2 is **proved**, with explicit C and an
  explicit S_0 (Theorem A). It needs no lower bound on the eccentricity and no
  working floor. So the exponent 3/2 is sharp.
- The pair energy drifts by only O(S^-3) over a trip. This comes from an exact
  identity (section 2).
- "The inbound crossing gives a launch in K" is ill-posed. The next launch
  comes after the compact phase, which is node S2 (section 8).
- The C^1 bound of the map is a hand proof. The C^k closed form is a named
  sorry.

## Joins by reading and sources

- Read for this version: `LEAF_B.md`, the earlier version of these two files,
  and the totum specs `language.md`, `every-case.md` and `sorry.md`.
- **Notes 51, 49, 92, 125, 105 and 108 were not opened** in this version.
  Nothing below rests on them. The earlier version quoted 105 and 108. The one
  fact it took from there, r >= sigma/(kappa(1+e)), is re-derived in section 1.
  I cannot say whether the box of section 3 is "the re-entry box of note 51".
- Textbook facts, re-derived here and not read from a source: Jacobi
  equations, Kepler second moments, the secular spin rate of Lidov-Kozai type,
  and averaging along a periodic flow.
- HAND JOIN 1: equations of motion and Taylor bounds (section 1).
- HAND JOIN 2: the bootstrap and the radial energy arguments (sections 3, 4).
- HAND JOIN 3: the averaging lemma AV and the passage lemma PC (sections 5, 6).
  The constants of AV exist by compactness and are not computed.
- HAND JOIN 4: the C^1 estimate of section 7 (Gronwall, implicit functions).
- JOIN 5 (2026-12-18): sublemma 2 of section 9 is the named sorry
  `the_compact_phase_pair_identity` of
  [b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes](b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes.md),
  which `the_inbound_crossing_is_a_launch_of_the_next_trip` calls. Read: c2 takes its data B,
  conditions (a) to (d), S_0(B) and Theorem A from this leaf, so its inward re-entry box is the box
  of section 3, and it claims the next outward crossing has the same pair nearest, with a margin.
- The program checks the algebra only: 8 theorems pass; 3 named sorries are listed, one of
  them c2's (join 5).
- **Float run (evidence, not proof).** A DOP853 run with rtol 1e-12, for the
  family of Theorem B with equal masses 1, 1, 1, a0 = 1 and e0 = 1/2, at
  S = 25, 50, 100, 200. Script:
  `/tmp/claude-1000/s/537481961806/scratchpad/fl/run.py` (scratch, not kept).
  It gives Delta p * S^1.5 = -0.859, -0.847, -0.848, -0.849. The spin change
  over the leading-order prediction is 1.021, 1.000, 1.001, 1.001.
  |Delta I| * S^3 stays below 1.3. No proof uses these numbers.

## 1. Setting

G = 1. The pair is (i, j) and the third body is k. kappa = m_i + m_j,
mu = m_k, M0 = kappa + mu, alpha = m_j/kappa, beta = m_i/kappa.
m_red = m_i m_j/kappa and mu_o = kappa mu/M0.
q = x_j - x_i, u = q', r = |q|. Y = x_k - (pair centre), R = |Y|, N = Y/R.
g(w) = w/|w|^3.

    q'' = -kappa q/r^3 + F,   F = mu [g(Y - beta q) - g(Y + alpha q)],
    Y'' = -M0 [beta g(Y + alpha q) + alpha g(Y - beta q)].

Check: a_i = m_j q/r^3 + mu g(Y + alpha q), a_j = -m_i q/r^3 + mu g(Y - beta q),
a_k = -m_i g(Y + alpha q) - m_j g(Y - beta q), and Y'' = a_k - (m_i a_i + m_j a_j)/kappa.
Total angular momentum: J = m_red s + mu_o Y x Y'.

**Potential form.** F = grad_q W with
W = mu [1/(beta |Y - beta q|) + 1/(alpha |Y + alpha q|)].
W has no term linear in q. Its quadratic part is
W2quad = (mu/2)(3 (q.N)^2 - r^2)/R^3. Write W2 = W - W(0, Y).

**Taylor bounds.** D^2(1/|w|) has norm 2/|w|^3 (eigenvalues 1, 1, -2; checked
in the earlier version). The third derivative is
3(delta_ij w_k + delta_ik w_j + delta_jk w_i)/|w|^5 - 15 w_i w_j w_k/|w|^7,
so its norm is at most 24/|w|^4. Fix theta in (0, 1), r+ = (1 - theta) S, and
assume R >= S and r <= r+. Then every point between Y + alpha q and Y - beta q
has norm >= theta R. Hence

- (F) |F| <= 2 mu r/(theta R)^3;
- (W) |W2| <= mu r^2/(theta R)^3 and |grad_Y W2| <= 12 mu r^2/(theta R)^4;
- (O) |grad_q W - grad_q W2quad| <= 12 mu r^2/(theta R)^4;
- (E) |Y'' + M0 Y/R^3| <= 4 M0 alpha beta r/(theta R)^3 =: eps1 R^-3.
  Proof of (E), added by review: the first-order terms of
  beta g(Y + alpha q) + alpha g(Y - beta q) cancel, so the error is at most
  12 M0 alpha beta r^2/(theta R)^4, which is <= (E) when r <= theta R/3. That holds
  under condition (b) below, which forces S >= 64 a0, so r+/(theta S) <= 1/15.
  (Condition (a) alone does not give it.)

**Kepler elements.** I = |u|^2/2 - kappa/r, s = q x u, sigma = |s|^2,
A = u x s/kappa - q/r, e = |A|. Exact identities (checked in the chem file):
|A|^2 = 1 + 2 I sigma/kappa^2 and A.q = sigma/kappa - r. So
sigma = kappa (r + A.q), and kappa r (1 - e) <= sigma <= kappa r (1 + e). If I < 0
and e < 1:

    p(t) := kappa (1 - e)/(2|I|) <= r(t) <= kappa (1 + e)/(2|I|).      (P)

These hold for the perturbed motion, at every time. They are algebraic.

## 2. Rates of the elements

- I' = u.F. **Exact:** since F = grad_q W2,
  I' = d/dt W2 - grad_Y W2 . Y'. So over [0, t]
  I(t) - I(0) = W2(t) - W2(0) - integral grad_Y W2 . Y'.
- s' = q x F. No such identity. This is where the loss comes from.
- A' = (F x s + u x (q x F))/kappa. The Kepler part vanishes (checked).
  Since |s| <= r|u| and r|u| <= sqrt(2 kappa r) when I < 0:
  |A'| <= 2 sqrt(2 kappa r) |F|/kappa.

The bound on A' needs no floor on r and no lower bound on e. This replaces
the earlier "Lemma P" route, which lost a factor 1/e.

## 3. Theorem A: the corrected floor (proved)

**Data B.** Masses; the launch pair state with I0 < 0, e0 < 1,
a0 = kappa/(2|I0|), p0 = a0(1 - e0); the total angular momentum J; and the
section S. Put r+ = 4 a0 and

    H_B = (|J| + m_red sqrt(2 kappa a0))/mu_o.

**Conditions on S.**

- (a) S >= 8 a0. Then theta >= 1/2.
- (b) S >= 2 (H_B^2 + 32 M0 a0)/M0. Then gamma >= M0/2 below.
- (c) De < (1 - e0)/2, where
  De := (4096 sqrt2/3) mu a0^(3/2) (kappa M0)^(-1/2) S^(-3/2).
- (d) DI < kappa/(4 a0), where
  DI := mu a0^2 S^-3 (2304 + 16384 H_B M0^(-1/2) S^(-1/2)).

S_0(B) is the least S with (a) to (d). Each is explicit and holds for all
large S. The arithmetic is checked in `explicit_constants_of_theorem_a`.

**Theorem A.** Let x be a launch of pair (i, j) at R = S, R' > 0, with data B
and S >= S_0(B). Let the trip end at the first return to R = S. Then at every
time of the trip:

1. |I - I0| <= DI and |e - e0| <= |A - A0| <= De;
2. r <= kappa(1 + e)/(2|I|) < 4 a0 = r+, and the pair stays nearest;
3. r >= d' := kappa(1 - e0 - De)/(2(|I0| + DI)), and
   **p0 - d' <= a0 De + 2 a0^2 DI/kappa = O(S^-3/2).**

So if the launch is safe in the sense p0 >= d, all gaps stay >= d - C S^-3/2
with C = (4096 sqrt2/3) mu a0^(5/2) (kappa M0)^(-1/2) + o(1). The third-body
gaps are at least R - r >= S/2 > r. Item 3 is checked in
`pericentre_floor_loss_is_linear_in_the_drifts`.

**Proof.** Bootstrap on (B1) r <= r+, (B2) |I| >= |I0|/2, (B3) e <= (1 + e0)/2.
They hold at t = 0. Let T be the last time up to which they hold.

*Outer leg.* Under (B2), sigma = kappa^2 (1 - e^2)/(2|I|) <= 2 kappa a0, so
mu_o h <= |J| + m_red |s| gives h <= H_B, where h = |Y x Y'|. With
R'' = N.Y'' + h^2/R^3 and (E), eps1 <= 32 M0 a0 for theta >= 1/2. So
R'' <= -gamma/R^2 with gamma = M0 - (H_B^2 + eps1)/S >= M0/2 by (b).
Put phi = R'^2/2 - gamma/R. Then phi' = R'(R'' + gamma/R^2). So phi falls
while R' > 0 and rises while R' < 0. Every critical point of R is a strict
maximum, so there is one peak M. For t <= T on the outward leg,
phi(t) >= phi(T) >= -gamma/R(T). On the inward leg, phi(t) >= phi(peak) = -gamma/M.
In both cases |R'| >= sqrt(2 gamma (1/R - 1/M_T)) with M_T >= R on [0, T]. So

    L_T := integral_0^T R^-3 dt <= (8 sqrt2/(3 sqrt gamma)) S^-3/2 <= (16/(3 sqrt M0)) S^-3/2,

by the closed form of the earlier version (x = 1/R - 1/M_T, x = y^2). Also
integral R^-4 |R'| dt <= 2 integral_S^inf R^-4 dR = (2/3) S^-3.

*Drifts.* By section 2, (F) and (B1):
|A(t) - A0| <= 4 mu sqrt(2/kappa) r+^(3/2) theta^-3 L_T <= De.
By the exact identity, (W), and |Y'| <= |R'| + h/R:
|I(t) - I0| <= 2 mu r+^2/(theta S)^3 + 12 mu r+^2 theta^-4 ((2/3) S^-3 + H_B S^-2 L_T) <= DI.

*Closing.* By (c), e <= e0 + De < (1 + e0)/2: (B3) holds strictly. By (d),
|I| > |I0|/2: (B2) holds strictly. Then by (P),
r <= kappa(1 + e)/(2|I|) < kappa (3 + e0)/(2 |I0|) <= 4 a0: (B1) holds
strictly. By continuity T is the end of the trip. Item 3 follows from (P)
with e <= e0 + De and |I| <= |I0| + DI. QED

**The re-entry box.** At the inbound crossing: R = S, R' < 0,
R'^2 >= 2 gamma (1/S - 1/M), |I - I0| <= DI, |A - A0| <= De, h <= H_B, and
|Y'| is fixed by the total energy up to O(S^-3). The box depends only on B.
The peak obeys 1/M >= 1/S - R'(0)^2/(2 gamma). The trip time obeys
t* <= pi M^(3/2)/sqrt(2 gamma), from
integral_0^M dR/sqrt(1/R - 1/M) = (pi/2) M^(3/2) (put R = M sin^2).

## 4. Why S^-2 cannot hold: the size of L

The loss in Theorem A is driven by L = integral R^-3 dt. L is of exact order
S^-3/2 whenever the trip reaches 2S.

**Lemma L.** Put Gamma = M0 + eps1/S. Launch radially with R'(0)^2 = Gamma/S.
Then M >= 2S and L >= S^-3/2/(8 sqrt Gamma).

*Proof.* R'' >= -M0/R^2 - eps1/R^3 >= -Gamma/R^2. So psi = R'^2/2 - Gamma/R rises
while R' > 0 and falls while R' < 0. On the outward leg psi >= psi(0) = -Gamma/(2S),
so the peak has -Gamma/M >= -Gamma/(2S), i.e. M >= 2S. On the outward leg R' falls
(R'' < 0), so R' <= sqrt(Gamma/S); the time in [S, 2S] is >= S^(3/2)/sqrt Gamma.
On the inward leg psi <= psi(peak), so R'^2 <= 2 Gamma/S on [S, 2S]; that time is
>= S^(3/2)/sqrt(2 Gamma). So L >= (2S)^-3 S^(3/2)/sqrt Gamma. QED

The trip returns when gamma > Gamma/2 (true for large S), as phi(0) < 0.

## 5. The secular spin rate

**Kepler moments.** For a Kepler ellipse with frame P (to pericentre), Q,
n = P x Q, the time mean of q q^T is

    M2 = a^2 [ (1/2 + 2 e^2) P P^T + ((1 - e^2)/2) Q Q^T ].

*Proof.* x = a(cos E - e), y = b sin E, dt is proportional to (1 - e cos E) dE.
Each integrand is a trigonometric polynomial of degree <= 3 in E. The mean of
e^(ikE) over E = 0, pi/2, pi, 3pi/2 is 0 for 0 < |k| < 4. So the 4-point mean
is exact. It is computed with e unknown in
`kepler_second_moments_by_exact_quadrature`.

**Spin rate.** The quadrupole part of s' is
q x grad_q W2quad = 3 mu (q.N)(q x N)/R^3. Its mean over the inner orbit is
3 mu ((M2 N) x N)/R^3, and

    n . ((M2 N) x N) = (5/2) a^2 e^2 (N.P)(N.Q).

This is checked as a polynomial identity (`secular_spin_rate_projection`). It
is the planar part of the Lidov-Kozai rate. It vanishes for a circular orbit.

**Lemma AV (averaging; hand join 3).** Let Z be a compact set of pair states
with I < 0 and sigma > 0. Near Z the Kepler flow phi_t is periodic with
period T(I) = 2 pi kappa (-2I)^(-3/2), smooth in the state. Let f = q q^T,
f_bar(z) = (1/T) integral_0^T f(phi_t z) dt and
G(z) = (1/T) integral_0^T t (f(phi_t z) - f_bar(z)) dt. Then G and f_bar are
smooth near Z, and along the Kepler field X_K G = f - f_bar, X_K f_bar = 0.
(Differentiate G(phi_s z) in s and integrate by parts.) Along the true motion
z' = X_K + (0, F). So for any weight w(t),

    integral w (f - f_bar) dt = [w G] - integral w' G dt - integral w (D_u G . F) dt,
    f_bar(z(t)) - f_bar(z(0)) = integral (D_u f_bar . F) dt.

With C_Z = sup over Z of |G|, |D_u G|, |D_u f_bar|, and w = N N^T R^-3, so that
|w'| <= 3 |R'| R^-4 + 2 h R^-5: the first line is O(C_Z S^-3). The second is
O(C_Z L) = O(S^-3/2), and it enters multiplied by integral |w| = L, so O(S^-3).
C_Z exists by compactness. It is not computed.

## 6. Theorem B: the loss S^-3/2 is attained (refutation)

**Family.** Planar motion. Fix masses, a0 > 0 and e0 in (0, 1). Fix the
direction N0. Put the pair at pericentre, p0 = a0(1 - e0), with
P.N0 = 3/5 and Q.N0 = -4/5. Launch the third body radially:
Y = S N0, Y' = sqrt(Gamma/S) N0. Take d = p0. Then the launch is safe and the
floor is tight. J = m_red s0 does not depend on S. E tends to m_red I0. So the
level stays in a compact set. (To hold E exactly fixed, let a0 depend on S.
Then a0(S) converges and the constants stay bounded. Hand remark.)

**Theorem B.** For this family there are c_* > 0 and S_1 with: for S >= S_1,
some time t on the inward leg has

    r(t) <= d - c_* S^(-3/2),    c_* = (9/40) mu a0^2 e0 |s0| / (kappa sqrt Gamma),

where |s0| = sqrt(kappa a0 (1 - e0^2)). So for every C, the claim
"all gaps >= d - C S^-2" fails once S is large. Theorem A holds for this family
for S >= S_0(B), so its trip stays in a compact Z of Lemma AV.

*Proof.*

1. *Spin change.* s' = q x grad_q W2. Split it into the quadrupole part and a
   remainder. By (O) the remainder integrates to at most
   12 mu r+^3 theta^-4 S^-1 L = O(S^-5/2).
2. Write the quadrupole part as a bilinear form in f = q q^T and w = N N^T R^-3.
   By Lemma AV it equals the same form in f_bar(z0) and
   Q_out := integral N N^T R^-3 dt, up to O(S^-3).
3. *N barely turns.* J = m_red s0 at launch, so mu_o h(t) = m_red |s(t) - s0|
   <= m_red (2 mu r+^2 theta^-3) L = O(S^-3/2). The turning rate is h/R^2 and
   integral R^-2 dt <= 4 S^(-1/2)/sqrt(2 gamma). So |N - N0| = O(S^-2) and
   Q_out = L N0 N0^T + O(S^-7/2).
4. By section 5, Delta s = (15/2) mu a0^2 e0^2 (P.N0)(Q.N0) L + O(S^-5/2)
   = -(18/5) mu a0^2 e0^2 L + O(S^-5/2). The constant is checked in
   `counterexample_orientation_constant`.
5. *Pericentre.* p is a smooth function of (sigma, I) near (sigma0, I0) when
   0 < e0 < 1, with dp/dsigma = 1/(2 kappa e0). With Delta sigma = 2|s0| Delta s
   + O(S^-3) and |Delta I| = O(S^-3):
   p(t*) - p0 = |s0| Delta s/(kappa e0) + O(S^-3)
   = -(18/5) mu a0^2 e0 |s0| L/kappa + O(S^-5/2).
   With Lemma L, L >= S^-3/2/(8 sqrt Gamma), so (18/5)/8 = 9/20 = 2 x (9/40) and this is
   <= -2 c_* S^(-3/2) + O(S^-5/2). (An earlier draft wrote c_* = 9/20, which
   made this step off by a factor 2 and step 7 false. Corrected by review.)
6. **Lemma PC (passage; hand join 3).** Let phi_q be the polar angle of q and
   phi_A that of A. phi_q' = s/r^2 >= omega_lo > 0 on Z. Since e >= e0/2 on
   the trip, |phi_A'| <= |A'|/e = O(S^-3). In the window [t* - 4 pi/omega_lo, t*]
   the true anomaly phi_q - phi_A passes a multiple of 2 pi. There
   sigma = kappa r (1 + e), so r = p exactly. Near R = S the rates of I and A are
   O(S^-3). So p at that time is within O(S^-3) of p(t*). The window lies in the
   inward leg, which lasts at least S^(3/2)/sqrt(2 Gamma).
7. So r(t) <= d - 2 c_* S^-3/2 + O(S^-5/2) <= d - c_* S^-3/2 for large S. QED

The float run of the header agrees with step 5 to within 2 percent at S = 25
and 0.1 percent at S >= 50. The step-5 coefficient for that run is 0.849.
This is evidence only.

**Remarks.**

- The sign of Delta s is the sign of (P.N0)(Q.N0). The opposite orientation
  gains spin. So per-trip losses can cancel over trips. That is a question
  about many trips (node M1 and `m1o-no-summable-shortcut`).
- For e0 = 0 the leading term vanishes. Then the loss may be smaller. That is
  not claimed.
- Theorem A needs no e_min. Theorem B needs e0 > 0 and is a family, not all of K.

## 7. Launch to re-entry map: C^1 bound (hand join 4)

Let K_ret be the launches of Theorem A with peak M <= M_max and
1/S - 1/M >= rho^2/(2 gamma). Then R'(t*)^2 >= rho^2 at the crossing. On the
trip all distances are >= d' (Theorem A). So the field F3 of the three-body
problem is smooth there, with |D^j F3| <= c_j(masses) d'^(-(j+2)).
Let Lam bound |D F3|. Gronwall gives |D phi_t| <= exp(Lam t). The crossing time
tau solves R(phi_tau x) = S. The implicit function theorem gives
|D tau| <= |grad R| exp(Lam t*)/rho. So Phi(x) = phi_tau(x) (x) has

    |D Phi| <= exp(Lam t*) (1 + |F3| |grad R|/rho),   t* <= pi M_max^(3/2)/sqrt(2 gamma).

For C^k, each implicit differentiation divides by rho again. The variational
equations of order j give polynomials in |D^i F3|, i <= j, times
exp(j Lam t). The closed form is a named sorry (`c_k_bounds_...`).

These constants are of size exp(c d'^-3 M_max^(3/2)). They show continuity,
not contraction. Note that the slow variables are much better: Theorem A
bounds I, A and h directly, with no exponential. A Kepler-shear bound of the
fast phase (linear in t, not exponential) is not shown.

## 8. What the lemma cannot give: the next launch

The inbound crossing has R' < 0. A launch of the next trip is an outward
crossing of R = S. Between them the third body is inside S. There the tide
is not small, and the pair can change. No estimate of this lemma reaches that
state. That is node S2. So "T maps into K" does not follow here.

**Corrected statement.** The lemma gives the map Phi: K_ret -> re-entry box
of section 3, with:

- the same pair, the same Jacobi variables (q, u, Y, Y');
- |I - I0| <= DI = O(S^-3), |A - A0| <= De = O(S^-3/2);
- spin slack sigma_in >= sigma0 - O(S^-3/2), and this order is sharp
  (Theorem B);
- the transversality R'(t*)^2 >= 2 gamma (1/S - 1/M) and the trip time bound.

S2 must take this box to the next outward crossing with the same pair nearest
and a common margin. The per-trip loss of exact order S^-3/2 must then be
controlled over all trips. A sum of absolute bounds diverges, as LEAF_B
warns.

## 9. Sublemmas left

1. `c_k_bounds_of_the_launch_to_reentry_map`: closed form of the C^k
   recursion for the flow and the crossing time, and a Kepler-shear bound in
   place of exp(Lam t*).
2. `the_inbound_crossing_is_a_launch_of_the_next_trip`: S2, the compact phase
   from the inbound crossing to the next outward crossing, same pair nearest,
   with a margin. Since 2026-12-18 it calls c2's `the_compact_phase_pair_identity`,
   which states this for the same box (join 5).
3. `per_trip_losses_combine_to_a_common_margin`: cancellation of the per-trip
   spin drifts of exact order S^-3/2 (see `m1o-no-summable-shortcut`).
4. Explicit values of the constant C_Z of Lemma AV. They are needed only to
   make S_1 of Theorem B explicit. The refutation does not need them.
