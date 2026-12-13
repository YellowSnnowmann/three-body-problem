# r3-k6-herman-d-uniformity: what depends on d in the Herman step

Round 3 leaf, serves k6-herman, kind reduction. Program:
[r3-k6-herman-d-uniformity.chem.py](r3-k6-herman-d-uniformity.chem.py)
(45 theorems, none false, 7 named `sorry`, the rest exact arithmetic on `given` hypotheses).

**Verdict: reduced.** This is the second pass. The first pass (sections 1 to 5, kept) showed that
Herman's side adds no d: after one exact change of scale, the Herman step for band d is the step
for d = 1 with p^3 replaced by

    nu = p^3 d^(3/2).

It left one d-dependent budget, A*(theta + beta) <= (29/80) nu, on the *whole* t-drift theta.
It also left open whether the lam-free part of the drift needs that budget.

**New in this pass (section 6):** it does not. Two facts settle it.

1. Herman's hypothesis (3.54) has no sup of phi. The lam-free part of the drift enters the
   derivatives of phi with **no factor nu^-1** (two exact identities, checked).
2. Flux zero holds **uniformly in d**, with no twist and no bound on phi. In the t chart the flux is
   below one quantum as soon as 4 p^3 < s (a d-free number). Flux zero then forces the drift to
   vanish somewhere on every circle. So sup |tau^| <= (1/2) sup |d_lam tau^|. An elementary
   interpolation bounds the x-derivatives too.

So the **only** d-dependent requirement left is a budget on the **lam-dependent** part of the
scaled return map:

    ||d_lam tau^||_{C^3} + ||b^||_{C^5}  <=  eps* nu,

with eps* a d-free number. Beyond that it needs only d-free *boundedness* of the scaled drift in
C^5 (RD5) and the twist bound (T). Two exact area-preserving models (section 7) show that this
budget is necessary for (3.54) in this chart, up to the constant. So it is sharp in form. The
lam-free drift budget of the first pass is not needed. Its "constant-drift" obstruction is a
non-exact map, and flux zero excludes it.

This reduces "the relative drift hypothesis" of ROUND2 rank 2 (|e2| <= 1/(12 M), that is,
tau^ of size nu) to its lam-dependent part. That part is exactly the non-normalised remainder of
an averaging normal form, the natural exponentially small object. The open supply is now
SUP_lam, a strictly smaller statement than the first pass's SUP.

## Joins by reading, and sources

**Read** means opened in this worktree and followed. **Quoted** means repeated from another file;
nothing here checks it.

* **SC (scale covariance).** The proofs of h43 sections 3 and 4 and of
  r3-k6-herman-c4-estimates-explicit use p only through p^3 in the inverse chart and through one
  prefactor p^-3 in phi. In scaled form they are the same proofs with p^3 -> nu. **Read**, not
  rewritten line by line. Named `sorry`.
* **H.** Herman's theorem with (c1, C2) = (5.8, 0.081), threshold 29/80 at Gamma = 1/4, delta = 1.
  Hypothesis (3.54) is the max over derivative orders **1 <= i + j <= 4**: no sup of phi.
  **Read** in r2-g4-herman-statement-read (sections 1 to 2, the quoted statement and its fact (i)).
  Herman's proof: **not read** by me. Named `sorry`.
* **FZQ (flux quantum).** c(F; C) = -2 pi |l| w(C), w an integer, |l| = s/p with s = rho sqrt(K).
  The flux does not depend on the essential loop C. The invariant form on the graph is
  2 pi p^2 (1 + e) dt ^ dlam with 0 < 1 + e <= 2 on the band, for p below a bound **I assume to be
  uniform in d**. h42 gives |e| <= p^m with constants that may depend on d, so this uniformity is
  part of the join. The region between a circle {x = c}, c in [5/2, 9/2], and its image lies in
  the domain U of the defect identity. Source: r3-k6-herman-flux-zero-slice sections 2 and 3
  (**read in full**). Through it: r2-g4-exactness-period-join Claims 1 and 4, and
  h42-area-density (A) (**quoted**). Also Jordan and Stokes on the annulus (textbook, from
  memory). Named `sorry`.
* **SPLIT.** Composition and Leibniz bounds that turn the two identities of section 6.1 into C^3
  and C^4 bounds with constants A1, A2. These are explicit polynomials in (M^, 1/mu^), free of
  d and p, of the shape of the c4 leaf (169 (1 + M)^4 per composition). Hand, not evaluated.
  Named `sorry`.
* **RD5 (hypothesis).** sup |tau^| <= 1/2, and sup |d_x^k tau^| <= K for k = 1..5 on
  I = [5/2, 9/2], uniformly in d. Bounded, not small. Named `sorry`. Not extracted from the notes.
* **SUP_lam (open).** ||d_lam tau^||_{C^3} + ||b^||_{C^5} <= C_R (p d)^-B exp(-b0/p^3) on the d
  range, with b^ the lam-mean-free part of W^, graph error included. Note 185 (6) gives this shape
  for the whole return-map error. That I **read in part** (sections 1, 4, first half of 5).
  b0, B, C_R are **not extracted**. Named `sorry`.
* **EXP.** e^u >= u^(k+1)/(k+1)! for u >= 0. Textbook. Named `sorry`.
* **TAY.** Taylor with the Lagrange remainder, one-sided. Shown by hand in section 6.3. Only its
  arithmetic is in the program.
* **Model constants.** Omega0(t) = K (rho/(2t))^(3/2), K and rho free of d (h43 R2, note 185 (5)).
  Read there, not re-derived.
* **Sources read in full:** h43-herman-normal-form.md, r3-k6-herman-flux-zero-slice.md,
  r3-k6-herman-c4-estimates-explicit.md (sections 0 to 1, and 4 in the first pass),
  r3-k6-herman-constants-rewrite.md and r3-k2-graph-decision-relative-hypothesis.md (first pass).
  **Read in part:** ROUND2.md (G3, G4, G6c, ranked list), r2-g3-shear-chart-c1-small.md
  (sections 1 to 6), r2-g4-herman-statement-read.md (statement and facts),
  r3-k6-herman-intersection-property-on-band.md (head, section 1),
  r2-g2-joint-regime-d-equals-p-to-s.md (sections 0 to 7, first pass). **Not read:** note 184
  directly, Herman's proof, notes 52 and 122. Nothing rests on an unread source except through
  the named joins.
* No float run is used.

## 1. The task, restated

Herman's constants are absolute. The d-dependence is in (a) the p0(d) with ||phi|| <= 29/80 on
A_1, (b) the window width, (c) the C_N of R1 to R3. Prove p0(d) for fixed d, and p0(s) for
d >= p^s or under the relative drift hypothesis, or name the failure.

## 2. The change of scale (exact; first pass)

Put x = t/d in [2,5], W^(lam, x) = d^(3/2) p^3 omega~(lam, d x), tau^ = tau/d, nu = p^3 d^(3/2).
Then omega~ = W^/nu and r = W^/nu - n - gamma0. The model twist is

    Omega^(x) = d^(3/2) Omega0(d x) = G x^(-3/2),   G = K (rho/2)^(3/2),

with no d (`the_twist_profile_is_homogeneous...`, `the_derivative_of_the_scaled_profile_is_d_free`).
On [2,5]: m^ = min |Omega^'| > 3G/112, M^0 = ||Omega^||_{C^5} < 13G/2
(`the_twist_constants_in_the_scaled_band`). Write W^ = a^(x) + b^(lam, x), where **a^ is the
lam-mean of W^ and b^ has lam-mean zero** (this pass fixes the split this way). The inverse chart
has d_r^k T^ = nu^k (d_s^k U^) (`the_inverse_chart_gains_nu...`). Under SC the h43 chain runs on
(lam, x, W^, tau^, nu).

## 3. Item (b), the window (first pass, unchanged)

The window |r| <= 2 has half-width 4 nu/mu^ in x (mu^ = m^/2). It lies in [3,4] iff
nu <= m^/16 (`the_window_fits_exactly...`). In t the half-width is 4 p^3 d^(5/2)/mu^. The task's
"p^3 << d" is wrong. The condition is p^3 d^(3/2) <= m^/16, which for d <= 1 follows from
p^3 <= 3G/1792. Counterexample to the task's form: d = 1/100, p^3 = 10 d, G = 1 gives
nu = 10^-4 < 3/1792 (`p_cubed_much_larger_than_d...`).

## 4. The twist hypothesis (T) and I2 (first pass, unchanged)

(T): |W^_x| >= mu^ and ||W^||_{C^5} <= M^ on T x [2,5]. It holds if |a^ - Omega^|_{C^5} + beta
<= m^/4. The twist error is the dispute I2. If it is O(p^4 + p^2 d), (T) holds for p <= p_T, a
d-free number. If it is O(p^4/d), only d >= p^s with s < 4 is covered, and nothing on the
exponential range (`a_twist_error_p4_over_d_...`, two theorems). I2 enters only here.

## 5. First-pass budget, and the explicit p0 (kept; sharpened in section 6)

The first pass proved: under (T), (W) nu <= m^/16, and (E) A*(theta + beta) <= (29/80) nu, the
full C^4 norm of phi, sup included, is <= 29/80. Here theta = ||tau^||_{C^4}
(`the_phi_bound_has_one_power_of_nu_inverse`). It gave p0 for fixed d, for a power-law supply
C_N d^-(b0 + b1 N) p^N on d >= p^s (covered iff s b1 < 1), and for supply (6) on
d >= exp(-a/p^3) (covered iff c = b0 - a(B + 3/2) > 0). Those theorems stay in the program. Section
6 replaces (E) by the split budget (E*), and section 8 restates every p0 with it.

## 6. The split budget (new)

### 6.1 Where nu^-1 really sits: two exact identities

On the strip, with t-chart T = T(lam, r) and tau o = tau^(lam, T),

    phi = g + h2,
    g  = nu^-1 [a^(T + tau o) - a^(T)],
    h2 = nu^-1 [b^(lam+, T + tau o) - b^(lam, T)],    lam+ = lam + gamma0 + r.

The inverse chart gives T_r W^_x = nu and T_lam W^_x = -b^_lam. Put a1 = a^'(T + tau o),
a0 = a^'(T). Then, exactly:

    d_r g   = (a1 (1 + tau^_x) - a0) / W^_x                                   (no nu^-1)
    nu d_lam g = a1 tau^_lam - (b^_lam / W^_x) (a1 (1 + tau^_x) - a0).

(`the_r_derivative_of_the_drift_part_has_no_nu`,
`the_lambda_derivative_of_the_drift_part_sees_only_tau_lambda_and_b_lambda`.) Both right sides
are smooth functions H1(lam, x), H2(lam, x) evaluated at x = T(lam, r). So, by SPLIT, with
t4 = ||tau^||_{C^4}, tl = ||d_lam tau^||_{C^3}, be = ||b^||_{C^5} (all on T x I):

    max over 1 <= i + j <= 4 of |d_r^i d_lam^j phi|  <=  A1 t4 + A2 (tl + be)/nu.

The first term has no nu. A lam-free drift tau^ = m(x) gives tl = 0, H2 = O(be t4), and only
an O(t4) contribution. Every derivative of order >= 1 is a derivative of order <= 3 of d_r phi
or d_lam phi, so the sup of phi itself never appears. That is why (3.54) does not see the
lam-free drift at the scale nu.

**Split lemma.** If A2 >= 4, A1 t4 <= 29/160 and A2 (tl + be) <= (29/160) nu, then (3.54) holds
at 29/80 and be <= nu/20 (the strip entry of h43)
(`the_split_budget_gives_the_herman_threshold`).

### 6.2 Flux zero, uniformly in d, and the sup of the drift

**Lemma FZ.** Assume FZQ, sup |tau^| <= 1/2, d <= 1 and 4 p^3 < s. Then the flux is zero.

*Proof.* Take C = {x = 7/2}. F(C) = {(lam + omega~, 7/2 + tau^)} lies in |x - 7/2| <= 1/2, inside
the band. F is an embedding, and its first coordinate lifts with degree 1, so F(C) is a simple
essential curve. The lower regions of C and F(C) differ inside the strip |t - 7d/2| <= d/2. Its
dt dlam area is d. With density 2 pi p^2 (1 + e) <= 4 pi p^2 this gives |flux| <= 4 pi p^2 d. In
the program the bound is 8 pi p^2 d D0 with D0 = 1/2. The quantum is 2 pi s/p. So
|w| <= 2 p^3 d/s < 1, w = 0, and the flux is 0
(`the_flux_is_below_one_quantum_in_the_t_chart`). QED.

This proof uses no twist and no bound on phi. The flux-zero-slice leaf's Proof 1 needed both,
because it measured the area in the r chart with |phi| <= 1/4. Measured in t, the shift is the
drift itself, of size at most d, against a density of order p^2. The threshold (s/4)^(1/3) is
free of d.

**Lemma (a zero on every circle).** Under FZ, for every c in I = [5/2, 9/2], tau^(., c) has a
zero. *Proof.* If tau^(., c) > 0 everywhere, F(C_c) lies in {x > c}. The region between C_c and
F(C_c) is then a nonempty open set with positive density, so the flux is positive
(`a_one_signed_increment_has_nonzero_flux`). This contradicts FZ. The same holds for < 0. The
region lies in [2,5] since sup |tau^| <= 1/2. QED. A 1-periodic function with a zero and slope at
most L is at most L/2 (`a_periodic_function_with_a_zero_is_bounded_by_half_its_slope`). Hence

    sup over T x I of |tau^|  <=  (1/2) sup |d_lam tau^|  <=  tl/2.                 (S0)

The same argument in the r chart (density a > 0, r monotone in t on the whole band under (T))
gives sup |phi(., c)| <= (1/2) sup |d_lam phi| <= 29/160 on A_1. So F(A_1) stays in |r| < 2 and
in the chart. That is the C^0 control that (3.54) leaves out.

**The constant drift of the first pass.** b^ = 0, tau^ = theta0 > 0 has flux 2 pi p^2 d theta0,
which is not 0 and is below one quantum (`a_constant_drift_is_not_exact`). So the real map is never
of that form. The first pass's bound theta0 <= 29 nu/(80 mu) is true for that model, but the model
is not admissible.

### 6.3 The x-derivatives of the drift, by interpolation

Pure x-derivatives of tau^ are not controlled by tl. They follow from (S0) and RD5.

**TAY (hand).** Let f be C^2 on I = [5/2, 9/2] and 0 < h <= 1/2. For x in I take x' = x + h if
x <= 7/2, else x' = x - h. Then x' is in I. Taylor: f(x') = f(x) + (x' - x) f'(x) +
(1/2)(x' - x)^2 f''(xi), so h |f'(x)| <= 2 sup|f| + (h^2/2) sup|f''|. Hence
|f'(x)| <= 2 sup|f|/h + h sup|f''|/2 (`taylor_step_bounds_the_first_derivative`).

**Interpolation.** Let M_k = sup over T x I of |d_x^k tau^|. Apply TAY to d_x^(k-1) tau^ at
fixed lam. Then M_k <= 2 M_(k-1)/h + h M_(k+1)/2. Fix Y in (0, 1/2] with M_0 <= Y^16, and put
u_k = Y^(16/2^k), so u_k^2 = u_(k-1) and u_k <= 1/2. Use h = u_k and M_(k+1) <= K (RD5). By
induction M_k <= c_k u_k (`one_interpolation_step`), with c_0 = 1 and c_k = 2 c_(k-1) + K/2.
So c_1..c_4 = 2 + K/2, 4 + 3K/2, 8 + 7K/2, 16 + 15K/2, sum 30 + 13K
(`the_interpolation_constants`). Since u_k <= Y for k <= 4,

    M_1 + M_2 + M_3 + M_4  <=  (30 + 13 K) Y.

**C^4 norm.** In the recursive norm of the c4 leaf, ||tau^||_{C^4} is a sum over ordered
derivative strings of length <= 4. The strings with at least one lam number 1 + 3 + 7 + 15 = 26,
and each is <= tl. So, with (S0) and tl <= Y^16 <= Y,

    t4  <=  tl/2 + (30 + 13K) Y + 26 tl  <=  (57 + 13 K) Y
(`the_c4_norm_of_the_drift_is_slaved_to_theta_lambda`).

### 6.4 The theorem

Let Y = 29/(160 A1 (57 + 13 K)) (so Y <= 1/2 for A1 >= 1) and

    eps* = min( 29/(160 A2),  Y^16 ).

**Theorem D\* (given SC, H, FZQ, SPLIT).** Fix 0 < p <= 1, 0 < d <= 1. Assume (T),
(W) nu <= m^/16, 4 p^3 < s, RD5, and

    (E*)   tl + be <= eps* nu.

Then:

* (3.54) holds on A_1 at the threshold 29/80. The strip of h43 lies in the window [3d, 4d].
* The flux is zero and the essential circle intersection property holds. The latter is by
  r3-k6-herman-intersection-property-on-band, whose hypothesis (iii) |phi| <= 1/2 is now given by
  section 6.2.
* sup |phi| <= 29/160 on A_1.

*Proof.* Lemma FZ needs sup |tau^| <= 1/2 (RD5) and 4 p^3 < s. Then (S0) gives
M_0 <= tl/2 <= eps* nu <= Y^16. Section 6.3 gives A1 t4 <= A1 (57 + 13K) Y = 29/160, and (E*)
gives A2 (tl + be) <= (29/160) nu (`the_single_budget_constant_covers_both_halves`). Then the
split lemma applies. QED.

**What changed against (E).** (E) asked theta = ||tau^||_{C^4} <~ nu: the whole drift. (E*) asks
it only of d_lam tau^. The lam-mean of the drift needs RD5 (bounded) and nothing else. Its sup is
forced small by flux zero; its x-derivatives by interpolation.

## 7. The nu budget on the lam-dependent part is necessary (in this chart)

Two exact area-preserving models with flux zero show that (E*) is the right form.

1. **Kicked twist.** First x -> x + eps sin(2 pi lam), then lam -> lam + a^(x)/nu. Both preserve
   dlam ^ dx and have zero flux. In the chart y = Y(r) solves a^(y) = nu (r + n + gamma0), and
   phi = nu^-1 [a^(Y + eps sin 2 pi(lam + gamma0 + r)) - a^(Y)]. Where lam + gamma0 + r is an
   integer, |d_lam phi| = 2 pi eps a^'(Y)/nu >= 2 pi eps mu^/nu. So (3.54) at 29/80 forces
   eps <= 29 nu/(160 pi mu^) (`a_kicked_twist_needs_its_kick_below_nu`). Here tl ~ 2 pi eps.
2. **A wave in the twist.** W^ = a^(x) + b0 sin(2 pi lam), tau^ = 0. Then
   phi = nu^-1 b0 [sin 2 pi(lam + gamma0 + r) - sin 2 pi lam]. At r = 1/2 - gamma0 (in A_1,
   since 3/5 < gamma0 < 7/10) and lam = 0, |d_lam phi| = 4 pi b0/nu. So b0 <= 29 nu/(320 pi)
   (`a_lambda_wave_in_the_twist_needs_its_size_below_nu`).

These are necessary for **Herman's hypothesis in this chart**, not for the existence of invariant
curves. A different normalisation could do better. Read with section 6, they show the budget has
the right form: nu-small exactly on the lam-dependent part, with no condition at scale nu on the
lam-mean.

## 8. Item (a) and (c): p0, with the split supply

Write p_W = (3G/1792)^(1/3) (window), p_F = (s/4)^(1/3) (flux), p_T (twist, I2). The first two
are free of d.

**Fixed d.** R1 to R3 give tl + be <= C^lam_4(d) p^4 (scaled), and tau = O(p^N) gives RD5 with
K = 1 for p <= p_K(d). Then

    p0(d) = min( 1, p_W, p_F, p_T(d), p_K(d), eps* d^(3/2) / C^lam_4(d) )

(`fixed_d_p0_closes_with_n_equal_four`, read with A = 1/eps* and 29/80 -> 1). Only the
lam-dependent constant C^lam_4(d) and d^(3/2) carry d. RD5 enters through p_K and K.

**Power law on d >= p^s.** Supply tl + be <= C_N d^-(b0 + b1 N) p^N. The exponent arithmetic of
section 5 is unchanged: covered iff s b1 < 1, with N > (3 + s b0 + 3s/2)/(1 - s b1). Then

    p0(s) = min( 1, p_W, p_F, p_T, eps*/C_N )

when the p-exponent is >= 1 (`power_law_p0_when_the_exponent_is_at_least_one`). RD5 is needed
with K free of d.

**Exponential range, exp(-a/p^3) <= d <= 1, under SUP_lam.** Put y = p^-3,
c = b0 - a(B + 3/2), Q = C_R/eps*, and an integer k >= (B + 3)/3. If c > 0,

    p0 = min( 1, p_W, p_F, p_T, ( c^(k+1) / (Q (k+1)!) )^(1/3) )

(`the_exponential_budget_exponent`, `the_exponential_budget_p0_for_k_equal_three` for k = 3,
EXP). J does not enter. H64's choice a(B + J + 10) < b0 implies c > 0 when the graph-inflated
exponent is <= B + J + 17/2 (`the_condition_of_h64_implies_the_condition_here`). This is the
explicit p0 as a function of (b0, B, a, C_R, G, s, K, A1, A2) asked for. A1 and A2 are the
SPLIT constants, explicit polynomials in G not evaluated here.

**The relative drift hypothesis of ROUND2 rank 2, corrected.** ROUND2 (G3) asks |e2| <= 1/(12 M),
that is |tau^| <~ nu (M ~ 1/nu). Sections 6 and 7 show the Herman step needs only:

* (RD-lam) ||d_lam tau^||_{C^3} + ||b^||_{C^5} <= eps* nu, which is necessary in form (section 7);
* (RD5) the scaled drift bounded in C^5, uniformly in d.

The C^0 claim of the shear chart (|phi| <= 1/4, J6 of h42) also follows, from FZ, (RD-lam) and
(T) (section 6.2, sup |phi| <= 29/160). I did not recheck the G3 counterexample (eps sin 2 pi lam
in e2). It is lam-dependent, so it is consistent with (RD-lam), and the kicked twist is its exact
version.

## 9. What fails, exactly

1. **The lam-dependent part is not o(nu).** For a power-law supply: s b1 >= 1 (then every
   p-exponent is <= -(3 + s b0 + 3s/2) < 0, `the_budget_can_be_met_iff...`). On the exponential
   range: any supply that is a pure power K p^J of p (it is above nu = p^3 exp(-3a/(2p^3)) for
   small p), or c <= 0. Section 7 shows that this failure is real for (3.54) in this chart, not
   an artefact of the bound. This replaces the task's "C_N grows faster than d^-N". The exact
   threshold is d^-(b0 + b1 N) with s b1 >= 1, and it concerns only the lam-dependent constants.
2. **I2.** If the twist error is O(p^4/d), (T) fails below d ~ p^4 (section 4).
3. **RD5.** If the scaled drift has x-derivatives that grow as d -> 0 (the drift varies on t
   scales much smaller than d), interpolation fails. The lam-mean is not the issue; its x-profile
   is.
4. **No longer a failure:** the lam-free drift at scale nu (first pass, item 3). It is excluded by
   flux zero for the sup, and it is irrelevant to (3.54) for the derivatives.

## 10. Answer to the three items

* (a) p0(d) exists for fixed d and is explicit (section 8). d enters through d^(3/2), the
  lam-dependent constant C^lam_4(d), and p_T(d), p_K(d).
* (b) Not "p^3 << d". The condition is p^3 d^(3/2) <= m^/16 (section 3).
* (c) The whole d-dependent demand on the normal form is (RD-lam): the lam-dependent part of
  the scaled return map below eps* nu. For d >= p^s it holds iff s b1 < 1 in form (D'). On
  exp(-a/p^3) <= d, it holds iff b0 > a(B + 3/2) under SUP_lam, with p0 explicit. The lam-mean of
  the drift needs only RD5. Herman adds nothing.

## 11. What is left, smaller and precise

1. **SUP_lam**: for the lam-dependent part only, the exponents (b0, B) and C_R of note 185 (6),
   graph gap loss included (ROUND2 G6c S4). This is strictly smaller than the first pass's SUP,
   which also bounded the lam-mean of the drift.
2. **RD5**: the scaled drift bounded in C^5 on I, uniformly in d (a relative drift bound in
   derivative form, at size O(1), not nu).
3. **FZQ uniform in d**: the density bound 0 < 1 + e <= 2 and the defect identity on the band,
   for p below a d-free bound. h42 states |e| <= p^m with constants that may depend on d.
4. **SPLIT** and **SC**: mechanical, hand. A1, A2 not evaluated.
5. **I2** (twist error), only through (T).
6. **H** (Herman's theorem) and the topology of the intersection-property leaf, as before.

## 12. What the program checks

`--sorries` lists seven: SC, H, EXP, FZQ, SPLIT, RD5, SUP_lam. All other theorems are exact
arithmetic: the scaling identities, the window, the twist constants, the two derivative
identities of section 6.1, the split budget, the flux below one quantum, the zero-on-each-circle
step, the non-exactness of the constant drift, the Taylor step and the interpolation recursion,
the single constant eps*, the two necessity models, and the exponent bookkeeping for p0. Each rests on
`given` hypotheses that are the joins above. pi appears as an unknown P > 3.

    uv run chemlean three_bodies/leaves/r3-k6-herman-d-uniformity.chem.py
    uv run chemlean --sorries three_bodies/leaves/r3-k6-herman-d-uniformity.chem.py

Result: "not finished (45 theorems; resting 8 on sorry, 33 on assumptions)". The eighth is the
collecting theorem. Not run: ruff, the full suite, `--sorries` on `general_theorem.chem.py`
(this leaf is not linked from it). No other file was edited.
